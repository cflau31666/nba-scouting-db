-- Q1: Best 3-point shooters
-- Find all players who attempted at least 50 three-point shots
-- across all their games in the dataset and made more than 40%
-- of their attempts. Report each player's name, team, total
-- three-pointers made, total three-point attempts, and shooting
-- percentage.
-- Order by shooting percentage from highest to lowest.
-- Shooting percentages are rounded to one decimal place for display.
-- Filtering and ordering use unrounded values.
--
-- Required feature covered: HAVING
-- Tables: Player, Team, StatLine

SET search_path TO NBALeague;

SELECT Player.name AS player_name,
       Team.name AS team,
       SUM(three_made) AS three_pointers_made,
       SUM(three_attempted) AS three_point_attempts,
       ROUND(((100.0 * SUM(three_made)) / NULLIF(SUM(three_attempted), 0)), 1) AS shooting_percentage
FROM Player
JOIN Team ON Player.team_id = Team.team_id
JOIN StatLine ON Player.player_id = StatLine.player_id
GROUP BY Player.player_id, Team.name
HAVING SUM(three_attempted) >= 50 AND (100.0 * SUM(three_made)) / NULLIF(SUM(three_attempted), 0) > 40
ORDER BY (100.0 * SUM(three_made)) / NULLIF(SUM(three_attempted), 0) DESC;