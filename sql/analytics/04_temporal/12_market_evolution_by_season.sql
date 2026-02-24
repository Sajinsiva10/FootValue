-- ============================================================================
-- REQUÊTE 12 : Évolution du marché des transferts par saison
-- ============================================================================
-- Description : Tendances du marché saison après saison (2012-2026)
-- Usage : Analyser l'inflation du marché des transferts
-- ============================================================================


SELECT 
    season,
    COUNT(DISTINCT player_id) as nb_joueurs,
    ROUND(AVG(market_value_end), 0) as valeur_moyenne,
    ROUND(AVG(market_value_change), 0) as evolution_moyenne,
    SUM(goals) as total_buts,
    SUM(assists) as total_passes,
    ROUND(AVG(goals_per_90), 2) as avg_goals_per_90
FROM player_seasons
GROUP BY season
ORDER BY season;
