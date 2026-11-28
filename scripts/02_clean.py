"""Step 2: clean the raw NBA data into one CSV per table.

Reads  data/raw/*.csv and data/manual/teams_manual.csv
Writes data/clean/{arena,team,coach,player,game,statline}.csv

The column order of every CSV must match the column order of
the matching CREATE TABLE in schema.ddl, because data.sql loads them with
\\COPY. If the schema changes, change the COLS lists below.

    python scripts/02_clean.py
"""
import math

import pandas as pd

from config import CLEAN, KEEP, MANUAL, RAW

CLEAN.mkdir(parents=True, exist_ok=True)

# Column order for each table. Must match schema.ddl exactly.
COLS = {
    "arena":    ["arena_id", "name", "city", "capacity"],
    "team":     ["team_id", "name", "city", "arena_id"],
    "coach":    ["coach_id", "name", "years_experience", "team_id"],
    "player":   ["player_id", "name", "dob", "position", "team_id"],
    "game":     ["game_id", "game_date", "arena_id", "home_team_id",
                 "away_team_id", "home_score", "away_score"],
    "statline": ["player_id", "game_id", "minutes", "points", "rebounds",
                 "assists", "three_made", "three_attempted"],
}
notes = []  # what we changed, printed at the end (use these in the presentation)
# Summary of all the data cleaned 


def save(name, df):
    """Keep only this table's columns, in schema order, and write the CSV."""
    df[COLS[name]].to_csv(CLEAN / f"{name}.csv", index=False)
    print(f"  {name}.csv: {len(df)} rows")


# ------------------------------------------------------------------ 1. load
team_games = pd.read_csv(RAW / "team_games.csv")
player_games = pd.read_csv(RAW / "player_games.csv")
player_info = pd.read_csv(RAW / "player_info.csv")
manual = pd.read_csv(MANUAL / "teams_manual.csv")

# Stop early if the hand-entered file still has blanks.
missing = manual[manual.isna().any(axis=1)]["abbreviation"].tolist()
if missing:
    raise SystemExit(f"Fill in data/manual/teams_manual.csv first. Missing: {missing}")

# ------------------------------------------------------------------ 2. arena
# Arenas aren't in the NBA data, so they come from the manual file.
# We number them 1, 2, 3, ... ourselves.
manual = manual.reset_index(drop=True)
manual["arena_id"] = manual.index + 1
arena = pd.DataFrame({
    "arena_id": manual["arena_id"],
    "name": manual["arena_name"],
    "city": manual["arena_city"],
    "capacity": manual["arena_capacity"].astype(int),
})
save("arena", arena)

# ------------------------------------------------------------------ 3. team
# Use NBA.com's own TEAM_ID as our key, so it matches the game logs.
nba_ids = (team_games[["TEAM_ABBREVIATION", "TEAM_ID"]]
           .drop_duplicates()
           .rename(columns={"TEAM_ABBREVIATION": "abbreviation", "TEAM_ID": "team_id"}))
team = manual.merge(nba_ids, on="abbreviation", how="left")
if team["team_id"].isna().any():
    bad = team.loc[team["team_id"].isna(), "abbreviation"].tolist()
    raise SystemExit(f"These abbreviations aren't in the game log: {bad}")
team["team_id"] = team["team_id"].astype(int)
team["name"] = team["team_name"]
save("team", team)
id_to_arena = dict(zip(team["team_id"], team["arena_id"]))   # team -> its home arena

# ------------------------------------------------------------------ 4. coach
# Also from the manual file; numbered 1, 2, 3, ...
coach = pd.DataFrame({
    "coach_id": range(1, len(team) + 1),
    "name": team["coach_name"],
    "years_experience": team["coach_years_experience"].astype(int),
    "team_id": team["team_id"],
})
save("coach", coach)

# ------------------------------------------------------------------ 5. game
# Each game appears twice in the team log (once per team).
# Keep a game only if BOTH teams are among our teams.
total_games = team_games["GAME_ID"].nunique()
both_kept = team_games["TEAM_ABBREVIATION"].isin(KEEP).groupby(team_games["GAME_ID"]).all()
kept_ids = both_kept[both_kept].index
tg = team_games[team_games["GAME_ID"].isin(kept_ids)]
notes.append(f"Kept {len(kept_ids)} of {total_games} games (only games between our teams).")

# MATCHUP is 'TOR vs. BOS' for the home team and 'BOS @ TOR' for the away team.
home = tg[tg["MATCHUP"].str.contains(" vs. ")]
away = tg[tg["MATCHUP"].str.contains(" @ ")]
both = home.merge(away, on="GAME_ID", suffixes=("_home", "_away"))
game = pd.DataFrame({
    "game_id": both["GAME_ID"].astype(int),
    "game_date": pd.to_datetime(both["GAME_DATE_home"]).dt.date,
    "home_team_id": both["TEAM_ID_home"],
    "away_team_id": both["TEAM_ID_away"],
    "home_score": both["PTS_home"].astype(int),
    "away_score": both["PTS_away"].astype(int),
})
notes.append("Split MATCHUP into home and away teams (one Game row per game).")

# Assumption: every game is played at the home team's arena (the data has no
# venue column, so neutral-site games are recorded at the home team's arena).
game["arena_id"] = game["home_team_id"].map(id_to_arena)
notes.append("Game arena = home team's arena (no venue data; neutral sites treated as home).")

# Domain rule: no two games at the same arena on the same date.
clash = game.duplicated(["arena_id", "game_date"])
if clash.any():
    notes.append(f"Dropped {clash.sum()} games that clashed on arena + date.")
    game = game[~clash]
save("game", game)

# ------------------------------------------------------------------ 6. statline
pg = player_games.copy()
pg["game_id"] = pg["GAME_ID"].astype(int)
pg = pg[pg["game_id"].isin(game["game_id"])]      # only games we kept
statline = pd.DataFrame({
    "player_id": pg["PLAYER_ID"],
    "game_id": pg["game_id"],
    "minutes": pg["MIN"],
    "points": pg["PTS"],
    "rebounds": pg["REB"],
    "assists": pg["AST"],
    "three_made": pg["FG3M"],
    "three_attempted": pg["FG3A"],
    "team_id": pg["TEAM_ID"],    # needed for the player step, not saved
})
before = len(statline)
statline = statline.dropna(subset=COLS["statline"])                   # no NULLs
statline["minutes"] = statline["minutes"].apply(math.ceil)            # round UP: 0.3 -> 1
statline = statline[statline["minutes"] > 0]                          # CHECK (minutes > 0)
statline = statline[statline["three_made"] <= statline["three_attempted"]]
statline = statline.drop_duplicates(["player_id", "game_id"])         # one per player per game
notes.append(f"Dropped {before - len(statline)} stat lines (missing values, 0 minutes, or invalid).")

# ------------------------------------------------------------------ 7. player
# A player traded between two of our teams appears under both.
# Our design says one team per player: use the team with the most games.
main_team = (statline.groupby(["player_id", "team_id"]).size()
             .reset_index(name="games")
             .sort_values("games", ascending=False)
             .drop_duplicates("player_id"))
traded = (statline.groupby("player_id")["team_id"].nunique() > 1).sum()
notes.append(f"{traded} players played for 2+ of our teams; each assigned to their main team.")

info = player_info.rename(columns={"PERSON_ID": "player_id", "DISPLAY_FIRST_LAST": "name",
                                   "BIRTHDATE": "dob", "POSITION": "position"})
player = main_team.merge(info, on="player_id", how="inner")
player["dob"] = pd.to_datetime(player["dob"]).dt.date                 # drop the T00:00:00
player["position"] = player["position"].fillna("Unknown").replace("", "Unknown")

no_info = len(main_team) - len(player)
if no_info:
    notes.append(f"Dropped {no_info} players with no bio info, and their stat lines.")
statline = statline[statline["player_id"].isin(player["player_id"])]  # every FK must exist
save("player", player)
save("statline", statline)

# ------------------------------------------------------------------ notes
print("\nCleaning notes:")
for line in notes:
    print(" -", line)