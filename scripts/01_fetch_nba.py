"""Step 1: download raw NBA data with nba_api.

Saves to data/raw/:
  team_games.csv    one row per team per game (scores, matchup)
  player_games.csv  one row per player per game (box score)
  player_info.csv   date of birth + position for players on our 10 teams

Run on your laptop (NBA.com sometimes blocks cloud servers):
    python scripts/01_fetch_nba.py
"""
import time

import pandas as pd
from nba_api.stats.endpoints import commonplayerinfo, leaguegamelog

from config import KEEP, RAW, SEASON
