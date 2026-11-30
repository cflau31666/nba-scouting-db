# NBA Scouting Database

A PostgreSQL database that combines real 2025-26 NBA game data with scouting
reports, built to answer one question: **which players should we scout next?**

**Built with:** PostgreSQL · SQL · Python · pandas · nba_api

**Authors:** Cheuk Fung Lau, Ashir Ahmed

## Why we built this

NBA front offices make roster decisions from two kinds of information: hard
numbers (how a player actually performs game to game) and scouting opinions
(what scouts see and report). This project brings both into one relational
database so a team can ask questions like:

- **Who are the most reliable 3-point shooters?** Not just the highest
  percentage, but players who keep it up over real volume.
- **Who scores consistently?** Players who score above the league average
  with little game-to-game variation, not just a few big nights.
- **Who are we overlooking?** Strong scorers our scouts have barely reported on.

We built it for CSC343 (Introduction to Databases) at the University of
Toronto, where the goal was to take a domain from an English description all
the way to a working database: an ER model, a relational schema with
constraints, a populated instance, and SQL queries that answer real questions.

We chose basketball because we wanted to work with real, messy data rather
than made-up examples. Scouting reports aren't public, so we generated
realistic ones whose ratings are based on each player's real scoring.

## The data

| Table | Rows | Source |
|---|---|---|
| Team, Arena, Coach | 10 each | NBA.com team IDs + hand-entered arenas and coaches |
| Player | 191 | NBA.com |
| Game | 129 | NBA.com (games between our 10 teams) |
| StatLine | 2,802 | NBA.com per-game box scores |
| Scout | 15 | Synthetic |
| Report | 400 | Synthetic (ratings derived from real scoring) |

**Cleaning steps:**
- Kept only games where both teams are among our 10 (129 of 1,230)
- Split NBA.com's matchup text ("TOR vs. BOS") into home and away team keys
- Recorded each game at the home team's arena (the source has no venue data)
- Dropped 11 invalid stat lines (missing values, 0 minutes, or invalid)
- Assigned 5 mid-season traded players to the team they played most games for

## What we practised

- **Data modelling:** turning domain rules into an ER diagram with
  cardinality constraints, and deciding what should be an entity, a
  relationship or an attribute
- **Schema design:** translating the ER model into SQL tables, enforcing as
  many rules as possible with keys and CHECK constraints, and documenting the
  rest
- **Data engineering:** pulling data from an API, filtering it to a
  consistent subset, and cleaning it so it satisfies every constraint
- **SQL:** aggregation, HAVING, subqueries and outer joins

## How to run

```bash
pip install -r requirements.txt
cd scripts
python3 01_fetch_nba.py          # download raw data from NBA.com (a few minutes)
python3 02_clean.py              # reshape it into our tables
python3 03_generate_scouting.py  # generate scouts and reports
```

Then, from the project folder, in `psql`:

```sql
\i schema.ddl
\i data.sql
\i q1.sql
```

## Project layout

```
nba-scouting-db/
├── ER.pdf                  ER diagram
├── schema.ddl              CREATE TABLE statements and documented constraints
├── data.sql                loads data/clean/*.csv with \COPY
├── q1.sql  q2.sql  q3.sql  the three queries
├── slides/                 presentation slides
├── data/
│   ├── raw/                downloaded from NBA.com
│   ├── manual/             hand-entered arenas and coaches for our 10 teams
│   └── clean/              one CSV per table, ready for \COPY
├── scripts/
│   ├── config.py               season, teams, folders, generator settings
│   ├── 01_fetch_nba.py         download game logs + player bios (nba_api)
│   ├── 02_clean.py             reshape raw data into our tables
│   └── 03_generate_scouting.py synthetic scouts + reports
└── requirements.txt
```
