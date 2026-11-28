"""Step 1: download raw NBA data with nba_api.

Saves to data/raw/:
  team_games.csv    one row per team per game (scores, matchup)
  player_games.csv  one row per player per game (box score)
  player_info.csv   date of birth + position for players on our 10 teams

"""
import time

import pandas as pd
from nba_api.stats.endpoints import commonplayerinfo, leaguegamelog

from config import KEEP, RAW, SEASON

RAW.mkdir(parents=True, exist_ok=True) #create folder


def game_log(kind):
    """kind = 'T' for team rows, 'P' for player rows."""
    return leaguegamelog.LeagueGameLog(
        season=SEASON,
        player_or_team_abbreviation=kind,
        season_type_all_star="Regular Season",
        timeout=60,
    ).get_data_frames()[0]


print("Fetching team game log...")
teams = game_log("T")
teams.to_csv(RAW / "team_games.csv", index=False)
print(f"  {len(teams)} rows")

time.sleep(1)
print("Fetching player game log...")
players = game_log("P")
players.to_csv(RAW / "player_games.csv", index=False)
print(f"  {len(players)} rows")

# Date of birth and position are not in the game log, so look them up
# one player at a time (only players who played for our 10 teams).
ids = players.loc[players["TEAM_ABBREVIATION"].isin(KEEP), "PLAYER_ID"].unique()
print(f"Fetching bio info for {len(ids)} players (about 1 per second)...")
rows = []
for i, pid in enumerate(ids, 1):
    try:
        info = commonplayerinfo.CommonPlayerInfo(player_id=pid, timeout=60).get_data_frames()[0]
        rows.append(info[["PERSON_ID", "DISPLAY_FIRST_LAST", "BIRTHDATE", "POSITION"]])
    except Exception as e:  # keep going if one request fails
        print(f"  failed for {pid}: {e}")
    if i % 25 == 0:
        print(f"  {i}/{len(ids)}")
    time.sleep(0.8)

pd.concat(rows).to_csv(RAW / "player_info.csv", index=False)
print("Done. Raw files are in data/raw/")