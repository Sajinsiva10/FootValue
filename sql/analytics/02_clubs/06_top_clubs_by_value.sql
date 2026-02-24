-- ============================================================================
-- REQUÊTE 6 : Top 10 clubs par valeur totale de l'effectif
-- ============================================================================
-- Description : Classement des clubs les plus riches par valeur d'effectif
-- Usage : Identifier les clubs avec les effectifs les plus chers
-- ============================================================================


SELECT 
    c.name as club_name,
    c.domestic_competition_id as ligue,
    c.total_squad_value,
    c.player_count,
    ROUND(c.avg_player_value, 0) as valeur_moyenne_joueur,
    c.foreigners_percentage,
    ROUND(c.average_age, 1) as age_moyen
FROM clubs c
ORDER BY c.total_squad_value DESC
LIMIT 10;
