-- ============================================================================
-- REQUÊTE 4 : Top 10 jeunes talents (<23 ans)
-- ============================================================================
-- Description : Meilleurs jeunes joueurs par valeur marchande
-- Usage : Identifier les futures stars du football
-- ============================================================================


SELECT 
    name,
    age,
    position_category,
    country_of_citizenship,
    current_club_name,
    market_value_in_eur,
    ROUND((market_value_in_eur / age), 0) as value_per_age
FROM players
WHERE age < 23
ORDER BY market_value_in_eur DESC
LIMIT 10;
