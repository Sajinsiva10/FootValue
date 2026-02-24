-- ============================================================================
-- REQUÊTE 13 : Top 10 plus fortes progressions de valeur sur une saison
-- ============================================================================
-- Description : Joueurs ayant le plus progressé en valeur marchande
-- Usage : Identifier les révélations et explosions de carrière
-- ============================================================================


SELECT 
    name,
    season,
    age_in_season,
    position_category,
    club_name,
    goals,
    assists,
    market_value_start,
    market_value_end,
    market_value_change,
    market_value_change_pct
FROM player_seasons
WHERE market_value_change > 0
ORDER BY market_value_change DESC
LIMIT 10;
