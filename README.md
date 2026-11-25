# CSC343 A3: NBA League Database

A relational database for one NBA season: teams, arenas, coaches, players,
games, per-game player stats, and (synthetic) scouting reports.

## Why we built this

NBA front offices make roster decisions from two kinds of information: hard
numbers (how a player actually performs game to game) and scouting opinions
(what scouts see and report). This project brings both into one relational
database so a team can ask questions like:

- **Who are the most reliable 3-point shooters?** Not just the highest
  percentage, but players who keep it up over real volume.
- **Who scores consistently?** Players who score above the league average
  with little game-to-game variation, not just a few big nights.
- **Who are we overlooking?** Players our scouts haven't reported on yet.

We built it for CSC343 (Introduction to Databases) at the University of
Toronto, where the goal was to take a domain from an English description all
the way to a working database: an ER model, a relational schema with
constraints, a populated instance, and SQL queries that answer real questions.

We chose basketball because we wanted to work with real, messy data rather
than made-up examples. The team, game and player stats come from the 2025-26
NBA season via NBA.com, cleaned and reshaped with pandas to fit a schema we
designed first. Scouting reports aren't public, so we generated realistic ones
whose ratings are based on each player's real scoring.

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

## Checklist
- [ ] schema.ddl imports with no errors
- [ ] data.sql loads with no constraint errors (submit data/clean/ too)
- [ ] q1, q2, q3 each return 10+ rows
- [ ] slides.pdf
- [ ] Two timed run-throughs under 20 minutes
