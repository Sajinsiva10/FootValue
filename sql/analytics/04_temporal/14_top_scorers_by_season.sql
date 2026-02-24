
-- ============================================================================
-- REQUÊTE 14 : Top 5 buteurs par saison
-- ============================================================================
-- Description : Classement des meilleurs buteurs saison par saison
-- Usage : Modifier la saison dans le WHERE pour voir les top scorers
-- ============================================================================

SELECT 
    name,
    club_name,
    goals,
    assists,
    matches_played,
    goals_per_90
FROM player_seasons
WHERE season = '2023-2024'  -- Modifier la saison ici
AND goals > 0
ORDER BY goals DESC
LIMIT 5;
