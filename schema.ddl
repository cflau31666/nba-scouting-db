-- CSC343 A3: NBA
-- Schema for the database described in our domain description and ER.pdf.

-- Could not enforce:
--   1. A player's stat line must be for a game that their team played in
--      (home or away). This needs a trigger or assertion.
--   2. Every team has exactly one head coach. Coach.team_id is UNIQUE, so a
--      team has at most one coach, but enforcing "at least one" would need a
--      circular foreign key between Team and Coach.
--   3. Every player who participated in a game must have a stat
--      line for that game. The schema cannot independently
--      determine whether a player participated if their stat
--      line is missing.
--
--
-- Did not enforce:
--
--
-- Extra constraints:
--   1. An arena's seating capacity must be greater than 0.
--   2. A coach's years of experience must be non-negative.
--   3. Home and away team scores must be non-negative.

-- Assumptions:
--   1. Players and coaches do not change teams; the data covers one season. (2025-2026)
--   2. All games in our dataset are played at the home team's
--      designated arena. No neutral-venue games are included,
--      although the schema supports them.

drop schema if exists NBALeague cascade;
create schema NBALeague;
set search_path to NBALeague;

-- IMPORTANT: column ORDER in each table must match the CSV files in
-- data/clean/ (see COLS in scripts/02_clean.py), because data.sql loads
-- them with \COPY. Tables are listed in foreign-key order.

-- An arena where a team plays its home games.
CREATE TABLE Arena (
    -- columns, in this order: arena_id, name, city, capacity
    arena_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT NOT NULL,
    capacity INTEGER NOT NULL CHECK (capacity > 0)

);

-- A team in the league. No two teams share an arena.
CREATE TABLE Team (
    -- columns, in this order: team_id, name, city, arena_id
    team_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT NOT NULL,
    arena_id INTEGER NOT NULL UNIQUE,
    foreign key (arena_id) references Arena(arena_id)
);

-- A team's head coach. Each team has one head coach.
CREATE TABLE Coach (
    -- columns, in this order: coach_id, name, years_experience, team_id
    coach_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    years_experience INTEGER NOT NULL CHECK (years_experience >= 0),
    team_id INTEGER NOT NULL UNIQUE,
    foreign key (team_id) references Team(team_id)
);

-- A player. Each player belongs to exactly one team.
CREATE TABLE Player (
    -- columns, in this order: player_id, name, dob, position, team_id
    player_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    dob DATE NOT NULL,
    position TEXT NOT NULL,
    team_id INTEGER NOT NULL,
    foreign key (team_id) references Team(team_id)
);

-- A scout, who works for exactly one team. Emails are unique.
CREATE TABLE Scout (
    -- columns, in this order: scout_id, name, email, team_id
    scout_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    team_id INTEGER NOT NULL,
    foreign key (team_id) references Team(team_id)
);

-- A game between two different teams (home and away) at one arena.
-- No two games at the same arena on the same date.
CREATE TABLE Game (
    -- columns, in this order: game_id, game_date, arena_id, home_team_id,
    --                         away_team_id, home_score, away_score
    game_id INTEGER PRIMARY KEY,
    game_date DATE NOT NULL,
    arena_id INTEGER NOT NULL,
    home_team_id INTEGER NOT NULL,
    away_team_id INTEGER NOT NULL,
    home_score INTEGER NOT NULL CHECK (home_score >= 0),
    away_score INTEGER NOT NULL CHECK (away_score >= 0),
    foreign key (arena_id) references Arena(arena_id),
    foreign key (home_team_id) references Team(team_id),
    foreign key (away_team_id) references Team(team_id),
    UNIQUE (arena_id, game_date),
    CHECK (away_team_id <> home_team_id)
);

-- A player's stats in one game. At most one stat line per player per game.
CREATE TABLE StatLine (
    -- columns, in this order: player_id, game_id, minutes, points, rebounds,
    --                         assists, three_made, three_attempted
    player_id INTEGER,
    game_id INTEGER,
    minutes INTEGER NOT NULL CHECK (minutes > 0),
    points INTEGER NOT NULL CHECK (points >= 0),
    rebounds INTEGER NOT NULL CHECK (rebounds >= 0),
    assists INTEGER NOT NULL CHECK (assists >= 0),
    three_made INTEGER NOT NULL CHECK (three_made >= 0),
    three_attempted INTEGER NOT NULL CHECK (three_attempted >= 0),
    PRIMARY KEY (player_id, game_id),
    CHECK (three_attempted >= three_made),
    foreign key (player_id) references Player(player_id),
    foreign key (game_id) references Game(game_id)

);

-- A scouting report written by one scout about one player.
CREATE TABLE Report (
    -- columns, in this order: report_id, scout_id, player_id, report_date,
    --                         rating, notes
    report_id INTEGER PRIMARY KEY,
    scout_id INTEGER NOT NULL,
    player_id INTEGER NOT NULL,
    report_date DATE NOT NULL,
    rating INTEGER NOT NULL,
    notes TEXT NOT NULL,
    foreign key (scout_id) references Scout(scout_id),
    foreign key (player_id) references Player(player_id),
    CHECK (rating >= 1 AND rating <= 10)
);
