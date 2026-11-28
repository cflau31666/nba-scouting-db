"""Step 3: generate synthetic scouts and scouting reports.

Real scouting reports aren't public, so we make believable ones:
  - each scout works for one of our 10 teams
  - each report is by a random scout about a real player
  - rating is based on the player's real scoring:
        rating = clip(floor(avg_points / 3) + noise, 1, 10),  noise in {-1, 0, 1}
  - NUM_UNSCOUTED players get no reports at all (so q3's outer join has 0s)

Writes data/clean/scout.csv and data/clean/report.csv

    python scripts/03_generate_scouting.py
"""
import random
from datetime import date, timedelta

import pandas as pd

from config import CLEAN, NUM_REPORTS, NUM_SCOUTS, NUM_UNSCOUTED, SEED

random.seed(SEED)

team = pd.read_csv(CLEAN / "team.csv")
player = pd.read_csv(CLEAN / "player.csv")
statline = pd.read_csv(CLEAN / "statline.csv")

# ------------------------------------------------------------------ scouts
# Made-up people, each working for one of our real teams.
first = ["Alex", "Jordan", "Sam", "Taylor", "Morgan", "Casey", "Riley", "Jamie",
         "Avery", "Quinn", "Drew", "Parker", "Reese", "Cameron", "Skyler"]
last = ["Lee", "Patel", "Nguyen", "Garcia", "Kim", "Chen", "Wong", "Singh",
        "Brown", "Martin", "Lopez", "Clarke", "Davis", "Ali", "Moore"]
team_ids = team["team_id"].tolist()

scouts = []
for sid in range(1, NUM_SCOUTS + 1):                         # scout IDs 1, 2, 3, ...
    scouts.append({
        "scout_id": sid,
        "name": f"{random.choice(first)} {random.choice(last)}",
        "email": f"scout{sid}@league.com",                    # unique -> UNIQUE(email) holds
        "team_id": team_ids[(sid - 1) % len(team_ids)],       # spread evenly across teams
    })
scout = pd.DataFrame(scouts)
scout[["scout_id", "name", "email", "team_id"]].to_csv(CLEAN / "scout.csv", index=False)

# ------------------------------------------------------------------ reports
# Each player's real average points, used to make ratings believable.
avg_pts = statline.groupby("player_id")["points"].mean()

# Shuffle the players; the first NUM_UNSCOUTED never get a report (for q3).
all_ids = player["player_id"].tolist()
random.shuffle(all_ids)
scouted = all_ids[NUM_UNSCOUTED:]

notes_by_band = {
    "high": ["Elite scorer, can create his own shot", "Go-to option late in games",
             "Efficient from all three levels"],
    "mid": ["Solid rotation player", "Reliable spot-up shooter",
            "Good effort, inconsistent finishing"],
    "low": ["Limited offensive role", "Needs to improve shooting",
            "Defensive specialist, little scoring"],
}
start = date(2025, 10, 21)                                    # around the season's start

reports = []
for rid in range(1, NUM_REPORTS + 1):                         # report IDs 1, 2, 3, ...
    pid = random.choice(scouted)                              # a real player
    rating = int(avg_pts.get(pid, 0) // 3) + random.choice([-1, 0, 1])
    rating = max(1, min(10, rating))                          # keep it between 1 and 10
    band = "high" if rating >= 7 else "mid" if rating >= 4 else "low"
    reports.append({
        "report_id": rid,
        "scout_id": random.randint(1, NUM_SCOUTS),            # one of the scouts above
        "player_id": pid,
        "report_date": start + timedelta(days=random.randint(0, 150)),
        "rating": rating,
        "notes": random.choice(notes_by_band[band]),
    })
report = pd.DataFrame(reports)
report.to_csv(CLEAN / "report.csv", index=False)

print(f"  scout.csv: {len(scout)} rows")
print(f"  report.csv: {len(report)} rows")
print(f"  players with no reports: {len(set(all_ids) - set(report['player_id']))}")