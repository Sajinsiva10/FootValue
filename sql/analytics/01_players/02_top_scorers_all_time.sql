-- ============================================================================
-- REQUÊTE 2 : Top 10 buteurs toutes saisons confondues
-- ============================================================================
-- Description : Classement des meilleurs buteurs sur l'ensemble des saisons
-- Usage : Identifier les attaquants les plus prolifiques
-- ============================================================================


SELECT 
    name,
    COUNT(DISTINCT season) as nb_saisons,
    SUM(goals) as total_buts,
    SUM(assists) as total_passes,
    ROUND(AVG(goals_per_90), 2) as avg_goals_per_90,
    SUM(matches_played) as total_matchs
FROM player_seasons
GROUP BY player_id, name
HAVING SUM(goals) > 0
ORDER BY total_buts DESC
LIMIT 10;
