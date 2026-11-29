-- Q3: Overlooked scorers
-- For every player with at least 10 games who averaged at least 15 points,
-- report their name, team, games played, average points and number of
-- scouting reports, keeping only players with at most 1 report (including
-- players with none). Order by fewest reports, then highest scoring.
-- Tables: StatLine, Player, Team, Report

set search_path to NBALeague;

DROP VIEW IF EXISTS Scoring CASCADE;

CREATE VIEW Scoring AS
SELECT player_id, COUNT(*) AS games, AVG(points) AS ppg
FROM StatLine
GROUP BY player_id
HAVING COUNT(*) >= 10 AND AVG(points) >= 15;

SELECT p.name AS player,
       t.name AS team,
       s.games,
       ROUND(s.ppg, 1) AS ppg,
       COUNT(r.report_id) AS num_reports
FROM Scoring s
JOIN Player p ON s.player_id = p.player_id
JOIN Team t ON p.team_id = t.team_id
LEFT JOIN Report r ON s.player_id = r.player_id
GROUP BY p.player_id, p.name, t.name, s.games, s.ppg
HAVING COUNT(r.report_id) <= 1
ORDER BY num_reports, ppg DESC, p.name;