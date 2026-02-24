-- ============================================================================
-- REQUÊTE 15 : Corrélation entre performances et valeur marchande
-- ============================================================================
-- Description : Rapport entre contributions (buts+passes) et valeur marchande
-- Usage : Identifier les joueurs au meilleur rapport performances/prix
-- ============================================================================


SELECT 
    name,
    position_category,
    club_name,
    goals,
    assists,
    goals + assists as total_contributions,
    market_value_end,
    ROUND((goals + assists) * 1000000 / NULLIF(market_value_end, 0), 2) as contribution_per_million
FROM player_seasons
WHERE season = '2023-2024'
AND market_value_end > 10000000  -- Plus de 10M€
AND (goals + assists) >= 20  -- Au moins 20 contributions
ORDER BY contribution_per_million DESC
LIMIT 15;
