-- Q2: Consistent scorers
-- Consider only games in which a player played at least 10 minutes.
-- Find all players who played at least 10 qualifying games,
-- averaged more points than the league-wide average across
-- qualifying stat lines, and had a standard deviation of points
-- under 5. Report each player's name, number of qualifying games,
-- average points, and standard deviation of points.
-- Order by standard deviation from lowest to highest.
--
-- Required feature covered: subquery (league average)
-- Tables: Player, StatLine

set search_path to NBALeague;
SELECT name, count(*) AS GamesPlayed, ROUND(AVG(points), 2) AS AveragePoints, ROUND(STDDEV(points), 2) AS StandardDeviationOfPoints
FROM Player JOIN StatLine ON Player.player_id = StatLine.player_id
WHERE minutes >= 10
GROUP BY Player.player_id
HAVING count(*) >= 10 AND STDDEV(points) < 5 AND AVG(points) >
       (
           SELECT AVG(points)
           FROM StatLine
           WHERE minutes >= 10
           )
ORDER BY StandardDeviationOfPoints;