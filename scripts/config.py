"""Shared settings for the data pipeline. Edit these first."""
from pathlib import Path

# Season to pull from NBA.com
SEASON = "2025-26"

# The 10 teams we keep (NBA abbreviations). Only games where BOTH teams
# are in this set are kept, so every foreign key points at a real team.
KEEP = {"TOR", "BOS", "NYK", "LAL", "GSW", "MIA", "DEN", "OKC", "CHA", "PHI"}

# Folders
ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
MANUAL = ROOT / "data" / "manual"
CLEAN = ROOT / "data" / "clean"

# Scouting data generator settings
SEED = 343            # fixed seed so the generated data is the same every run
NUM_SCOUTS = 15
NUM_REPORTS = 400
NUM_UNSCOUTED = 20    # players guaranteed to have no reports (needed for q3)
