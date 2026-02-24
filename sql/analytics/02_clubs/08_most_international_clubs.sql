-- ============================================================================
-- REQUÊTE 8 : Clubs avec le plus de joueurs internationaux
-- ============================================================================
-- Description : Clubs avec la plus grande diversité de nationalités
-- Usage : Identifier les clubs les plus cosmopolites
-- ============================================================================


SELECT 
    p.current_club_name as club_name,
    c.domestic_competition_id as ligue,
    COUNT(DISTINCT p.country_of_citizenship) as nb_nationalites,
    COUNT(*) as total_joueurs,
    ROUND(COUNT(DISTINCT p.country_of_citizenship) / COUNT(*) * 100, 1) as diversite_pct,
    c.foreigners_percentage,
    SUM(p.market_value_in_eur) as valeur_totale
FROM players p
JOIN clubs c ON p.current_club_id = c.club_id
GROUP BY p.current_club_name, c.domestic_competition_id, c.foreigners_percentage
HAVING COUNT(*) >= 20
ORDER BY nb_nationalites DESC
LIMIT 10;
