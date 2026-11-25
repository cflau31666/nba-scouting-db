"""Step 2: clean the raw NBA data into one CSV per table.

Reads  data/raw/*.csv and data/manual/teams_manual.csv
Writes data/clean/{arena,team,coach,player,game,statline}.csv

IMPORTANT: the column order of every CSV must match the column order of
the matching CREATE TABLE in schema.ddl, because data.sql loads them with
\\COPY. If the schema changes, change the COLS lists below.

    python scripts/02_clean.py
"""
import pandas as pd

from config import CLEAN, KEEP, MANUAL, RAW

