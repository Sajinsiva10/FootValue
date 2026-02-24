-- ============================================================================
-- REQUÊTE 5 : Joueurs sous-évalués (meilleur ratio performances/valeur)
-- ============================================================================
-- Description : Joueurs avec le meilleur rapport buts+passes / valeur marchande
-- Usage : Identifier les bonnes affaires du marché (saison 2023-2024)
-- ============================================================================


SELECT 
    ps.name,
    ps.season,
    ps.age_in_season,
    ps.position_category,
    ps.club_name,
    ps.goals,
    ps.assists,
    ps.goals_per_90,
    ps.market_value_end,
    ROUND((ps.goals + ps.assists) / (ps.market_value_end / 1000000), 2) as perf_per_million
FROM player_seasons ps
WHERE ps.season = '2023-2024'
AND ps.market_value_end > 0
AND ps.market_value_end < 50000000  -- Moins de 50M€
AND (ps.goals + ps.assists) >= 15   -- Au moins 15 buts+passes
ORDER BY perf_per_million DESC
LIMIT 10;
