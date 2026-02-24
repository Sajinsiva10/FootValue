-- ============================================================================
-- REQUÊTE 7 : Clubs avec le meilleur ROI (valeur moyenne par joueur)
-- ============================================================================
-- Description : Clubs avec la plus forte valeur moyenne par joueur
-- Usage : Identifier les clubs avec les effectifs les plus qualitatifs
-- ============================================================================


SELECT 
    c.name as club_name,
    c.domestic_competition_id as ligue,
    c.player_count,
    c.total_squad_value,
    ROUND(c.avg_player_value, 0) as valeur_moyenne_joueur,
    ROUND(c.average_age, 1) as age_moyen
FROM clubs c
WHERE c.player_count >= 20  -- Au moins 20 joueurs
AND c.avg_player_value > 0
ORDER BY c.avg_player_value DESC
LIMIT 10;
