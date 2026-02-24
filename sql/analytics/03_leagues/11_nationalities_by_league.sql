-- ============================================================================
-- REQUÊTE 11 : Top 10 nationalités les plus représentées par ligue
-- ============================================================================
-- Description : Distribution des nationalités dans une ligue (exemple: PL)
-- Usage : Analyser la diversité d'un championnat
-- Note : Modifier 'GB1' pour analyser d'autres ligues (ES1, IT1, L1, FR1)
-- ============================================================================


SELECT 
    p.country_of_citizenship as nationalite,
    COUNT(*) as nb_joueurs,
    ROUND(AVG(p.market_value_in_eur), 0) as valeur_moyenne,
    SUM(p.market_value_in_eur) as valeur_totale
FROM players p
JOIN clubs c ON p.current_club_id = c.club_id
WHERE c.domestic_competition_id = 'GB1'  -- Premier League
GROUP BY p.country_of_citizenship
ORDER BY nb_joueurs DESC
LIMIT 10;
