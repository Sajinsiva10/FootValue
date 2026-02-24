-- ============================================================================
-- Script 1 : Création de la base de données
-- ============================================================================
-- Projet : Pipeline ETL Football Data
-- Description : Création de la base de données football_data
-- ============================================================================

-- Supprimer la base si elle existe déjà (ATTENTION en production !)
DROP DATABASE IF EXISTS football_data;

-- Créer la base de données avec encodage UTF-8
CREATE DATABASE football_data 
    CHARACTER SET utf8mb4 
    COLLATE utf8mb4_unicode_ci;

-- Sélectionner la base de données
USE football_data;

-- Afficher confirmation
SELECT 'Base de données football_data créée avec succès !' AS message;
