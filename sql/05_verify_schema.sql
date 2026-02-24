-- ============================================================================
-- Script 5 : Vérification du schéma
-- ============================================================================
-- Description : Vérifier que toutes les tables, FK et index sont créés
-- ============================================================================

USE football_data;

-- ----------------------------------------------------------------------------
-- Afficher toutes les tables
-- ----------------------------------------------------------------------------
SELECT '=== TABLES CRÉÉES ===' AS info;
SHOW TABLES;

-- ----------------------------------------------------------------------------
-- Vérifier le nombre de colonnes par table
-- ----------------------------------------------------------------------------
SELECT '=== NOMBRE DE COLONNES PAR TABLE ===' AS info;
SELECT 
    TABLE_NAME,
    COUNT(*) AS nombre_colonnes
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_SCHEMA = 'football_data'
GROUP BY TABLE_NAME
ORDER BY TABLE_NAME;

-- ----------------------------------------------------------------------------
-- Vérifier les clés étrangères
-- ----------------------------------------------------------------------------
SELECT '=== CLÉS ÉTRANGÈRES ===' AS info;
SELECT 
    CONSTRAINT_NAME,
    TABLE_NAME,
    REFERENCED_TABLE_NAME
FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE
WHERE TABLE_SCHEMA = 'football_data'
AND REFERENCED_TABLE_NAME IS NOT NULL
ORDER BY TABLE_NAME;

-- ----------------------------------------------------------------------------
-- Vérifier les index
-- ----------------------------------------------------------------------------
SELECT '=== INDEX CRÉÉS ===' AS info;
SELECT 
    TABLE_NAME,
    INDEX_NAME,
    COLUMN_NAME
FROM INFORMATION_SCHEMA.STATISTICS
WHERE TABLE_SCHEMA = 'football_data'
AND INDEX_NAME != 'PRIMARY'
ORDER BY TABLE_NAME, INDEX_NAME;

-- ----------------------------------------------------------------------------
-- Vérifier que les tables sont vides
-- ----------------------------------------------------------------------------
SELECT '=== NOMBRE DE LIGNES PAR TABLE ===' AS info;
SELECT 'competitions' AS table_name, COUNT(*) AS nb_lignes FROM competitions
UNION ALL
SELECT 'clubs', COUNT(*) FROM clubs
UNION ALL
SELECT 'players', COUNT(*) FROM players
UNION ALL
SELECT 'player_valuations', COUNT(*) FROM player_valuations
UNION ALL
SELECT 'player_seasons', COUNT(*) FROM player_seasons;

-- ============================================================================
-- Message final
-- ============================================================================
SELECT 'Schéma de la base de données vérifié avec succès !' AS message;
