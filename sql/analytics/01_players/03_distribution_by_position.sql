-- ============================================================================
-- REQUÊTE 3 : Distribution des joueurs par position
-- ============================================================================
-- Description : Statistiques par poste (nombre, valeur moyenne, âge)
-- Usage : Analyse du marché par position
-- ============================================================================


SELECT 
    position_category,
    COUNT(*) as nombre_joueurs,
    ROUND(AVG(market_value_in_eur), 0) as valeur_moyenne,
    ROUND(AVG(age), 1) as age_moyen,
    MAX(market_value_in_eur) as valeur_max
FROM players
WHERE position_category != 'Unknown'
GROUP BY position_category
ORDER BY nombre_joueurs DESC;
