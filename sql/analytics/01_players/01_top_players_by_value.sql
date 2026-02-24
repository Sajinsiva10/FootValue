-- ============================================================================
-- REQUÊTE 1 : Top 10 joueurs par valeur marchande
-- ============================================================================
-- Description : Classement des joueurs les plus chers du marché actuel
-- Usage : Identifier les stars du football mondial
-- ============================================================================


SELECT 
    name,
    age,
    position_category,
    country_of_citizenship,
    current_club_name,
    market_value_in_eur,
    highest_market_value_in_eur
FROM players
ORDER BY market_value_in_eur DESC
LIMIT 10;
