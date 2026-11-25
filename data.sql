-- CSC343 A3: NBA League
-- Loads the cleaned CSV files into the schema.
-- Run AFTER schema.ddl, from the project folder:
--     \i schema.ddl
--     \i data.sql
-- Tables are loaded in foreign-key order.

set search_path to NBALeague;

\COPY Arena    FROM 'data/clean/arena.csv'    WITH CSV HEADER
\COPY Team     FROM 'data/clean/team.csv'     WITH CSV HEADER
\COPY Coach    FROM 'data/clean/coach.csv'    WITH CSV HEADER
\COPY Player   FROM 'data/clean/player.csv'   WITH CSV HEADER
\COPY Scout    FROM 'data/clean/scout.csv'    WITH CSV HEADER
\COPY Game     FROM 'data/clean/game.csv'     WITH CSV HEADER
\COPY StatLine FROM 'data/clean/statline.csv' WITH CSV HEADER
\COPY Report   FROM 'data/clean/report.csv'   WITH CSV HEADER
