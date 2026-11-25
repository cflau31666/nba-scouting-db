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