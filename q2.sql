-- Q2: Consistent scorers
-- Consider only games in which a player played at least 10 minutes.
-- Find all players who played at least 10 qualifying games,
-- averaged more points than the average across all qualifying
-- stat lines in the dataset, and had a standard deviation of
-- points under 7. Report each player's name, number of qualifying
-- games, average points, and standard deviation of points.
-- Order by standard deviation from lowest to highest.
-- Statistical results are rounded to one decimal place for display.
-- Filtering and ordering use unrounded values.
--
-- Required feature covered: subquery (average points)
-- Tables: Player, StatLine

SET search_path to NBALeague;
SELECT name AS player_name,
       count(*) AS games_played,
       ROUND(AVG(points), 1) AS average_points,
       ROUND(STDDEV(points), 1) AS points_stddev
FROM Player JOIN StatLine ON Player.player_id = StatLine.player_id
WHERE minutes >= 10
GROUP BY Player.player_id
HAVING count(*) >= 10 AND STDDEV(points) < 7 AND AVG(points) >
       (
           SELECT AVG(points)
           FROM StatLine
           WHERE minutes >= 10
           )
ORDER BY STDDEV(points) ASC;