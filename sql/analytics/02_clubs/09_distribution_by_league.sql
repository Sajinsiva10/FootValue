-- ============================================================================
-- REQUÊTE 9 : Distribution des clubs par ligue (Top 5 européennes)
-- ============================================================================
-- Description : Statistiques des clubs par championnat
-- Usage : Comparer les principales ligues européennes
-- ============================================================================


SELECT 
    c.domestic_competition_id as ligue,
    comp.name as nom_competition,
    COUNT(*) as nb_clubs,
    ROUND(AVG(c.total_squad_value), 0) as valeur_moyenne_club,
    SUM(c.total_squad_value) as valeur_totale_ligue,
    ROUND(AVG(c.average_age), 1) as age_moyen,
    ROUND(AVG(c.foreigners_percentage), 1) as pct_etrangers_moyen
FROM clubs c
JOIN competitions comp ON c.domestic_competition_id = comp.competition_id
WHERE c.domestic_competition_id IN ('GB1', 'ES1', 'IT1', 'L1', 'FR1')
GROUP BY c.domestic_competition_id, comp.name
ORDER BY valeur_totale_ligue DESC;
