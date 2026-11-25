-- CSC343 A3: NBA
-- Schema for the database described in our domain description and ER.pdf.

-- Could not enforce:
--   1. A player's stat line must be for a game that their team played in
--      (home or away). This needs a trigger or assertion.
--   2. Every team has exactly one head coach. Coach.team_id is UNIQUE, so a
--      team has at most one coach, but enforcing "at least one" would need a
--      circular foreign key between Team and Coach.
--   TODO: add any others you find while writing the tables.
--
-- Did not enforce:
--   TODO (constraints we chose not to enforce, and why)
--
-- Extra constraints:
--   TODO (constraints beyond the domain description, e.g. minutes >= 0)
--
-- Assumptions:
--   1. Players and coaches do not change teams; the data covers one season. (2025-2026)

drop schema if exists NBALeague cascade;
create schema NBALeague;
set search_path to NBALeague;

-- IMPORTANT: column ORDER in each table must match the CSV files in
-- data/clean/ (see COLS in scripts/02_clean.py), because data.sql loads
-- them with \COPY. Tables are listed in foreign-key order.

-- An arena where a team plays its home games.
CREATE TABLE Arena (
    -- columns, in this order: arena_id, name, city, capacity
    -- TODO
);

-- A team in the league. No two teams share an arena.
CREATE TABLE Team (
    -- columns, in this order: team_id, name, city, arena_id
    -- TODO
);

-- A team's head coach. Each team has one head coach.
CREATE TABLE Coach (
    -- columns, in this order: coach_id, name, years_experience, team_id
    -- TODO
);

-- A player. Each player belongs to exactly one team.
CREATE TABLE Player (
    -- columns, in this order: player_id, name, dob, position, team_id
    -- TODO
);

-- A scout, who works for exactly one team. Emails are unique.
CREATE TABLE Scout (
    -- columns, in this order: scout_id, name, email, team_id
    -- TODO
);

-- A game between two different teams (home and away) at one arena.
-- No two games at the same arena on the same date.
CREATE TABLE Game (
    -- columns, in this order: game_id, game_date, arena_id, home_team_id,
    --                         away_team_id, home_score, away_score
    -- TODO
);

-- A player's stats in one game. At most one stat line per player per game.
CREATE TABLE StatLine (
    -- columns, in this order: player_id, game_id, minutes, points, rebounds,
    --                         assists, three_made, three_attempted
    -- TODO
);

-- A scouting report written by one scout about one player.
CREATE TABLE Report (
    -- columns, in this order: report_id, scout_id, player_id, report_date,
    --                         rating, notes
    -- TODO
);
