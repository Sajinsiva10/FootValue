-- ============================================================================
-- REQUÊTE 10 : Comparaison détaillée Top 5 ligues européennes
-- ============================================================================
-- Description : Statistiques complètes des 5 principales ligues
-- Usage : Benchmark des championnats européens majeurs
-- ============================================================================


SELECT 
    c.domestic_competition_id as ligue,
    comp.name as nom_ligue,
    COUNT(DISTINCT c.club_id) as nb_clubs,
    COUNT(DISTINCT p.player_id) as nb_joueurs,
    ROUND(AVG(p.market_value_in_eur), 0) as valeur_moyenne_joueur,
    SUM(p.market_value_in_eur) as valeur_totale_joueurs,
    ROUND(AVG(p.age), 1) as age_moyen_joueurs,
    COUNT(DISTINCT p.country_of_citizenship) as nb_nationalites
FROM clubs c
JOIN competitions comp ON c.domestic_competition_id = comp.competition_id
JOIN players p ON p.current_club_id = c.club_id
WHERE c.domestic_competition_id IN ('GB1', 'ES1', 'IT1', 'L1', 'FR1')
GROUP BY c.domestic_competition_id, comp.name
ORDER BY valeur_totale_joueurs DESC;
