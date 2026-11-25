# CSC343 A3: NBA League Database

A relational database for one NBA season: teams, arenas, coaches, players,
games, per-game player stats, and (synthetic) scouting reports.

## Folder layout

```
nba-a3/
├── ER.pdf                  ER diagram (submit)
├── schema.ddl              CREATE TABLE statements (submit)
├── data.sql                loads data/clean/*.csv with \COPY (submit)
├── q1.sql  q2.sql  q3.sql  the three queries (submit)
├── slides/                 slides.pdf goes here (submit)
├── data/
│   ├── raw/                downloaded from NBA.com (step 1)
│   ├── manual/             hand-entered: arenas + coaches for our 10 teams
│   └── clean/              one CSV per table, ready for \COPY (steps 2-3)
├── scripts/
│   ├── config.py               season, the 10 teams, folders, generator settings
│   ├── 01_fetch_nba.py         download game logs + player bios (nba_api)
│   ├── 02_clean.py             reshape raw data into our tables
│   └── 03_generate_scouting.py synthetic scouts + reports
└── requirements.txt
```



## Checklist b
- [ ] schema.ddl imports with no errors
- [ ] data.sql loads with no constraint errors (submit data/clean/ too)
- [ ] q1, q2, q3 each return 10+ rows
- [ ] slides.pdf
- [ ] Two timed run-throughs under 20 minutes
