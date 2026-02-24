-- ============================================================================
-- Script 2 : Création des tables
-- ============================================================================
-- Ordre : tables sans FK en premier, puis tables avec FK
-- ============================================================================

USE football_data;

-- ----------------------------------------------------------------------------
-- TABLE 1 : COMPETITIONS (table de dimension - aucune FK)
-- ----------------------------------------------------------------------------
CREATE TABLE competitions (
    competition_id VARCHAR(10) PRIMARY KEY,
    competition_code VARCHAR(100),
    name VARCHAR(150) NOT NULL,
    sub_type VARCHAR(50),
    type VARCHAR(50),
    country_id INT,
    country_name VARCHAR(50),
    domestic_league_code VARCHAR(10),
    confederation VARCHAR(20),
    is_major_national_league BOOLEAN DEFAULT FALSE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;


-- ----------------------------------------------------------------------------
-- TABLE 2 : CLUBS (table de dimension - FK vers competitions)
-- ----------------------------------------------------------------------------
CREATE TABLE clubs (
    club_id INT PRIMARY KEY,
    club_code VARCHAR(100),
    name VARCHAR(150) NOT NULL,
    domestic_competition_id VARCHAR(10),
    stadium_name VARCHAR(150),
    stadium_seats INT,
    squad_size INT,
    average_age DECIMAL(4,2),
    foreigners_number INT,
    foreigners_percentage DECIMAL(5,2),
    national_team_players INT,
    net_transfer_record VARCHAR(50),
    last_season INT,
    total_squad_value DECIMAL(15,2) DEFAULT 0,
    avg_player_value DECIMAL(12,2) DEFAULT 0,
    player_count INT DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;


-- ----------------------------------------------------------------------------
-- TABLE 3 : PLAYERS (table de dimension - FK vers clubs)
-- ----------------------------------------------------------------------------
CREATE TABLE players (
    player_id INT PRIMARY KEY,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    name VARCHAR(150) NOT NULL,
    player_code VARCHAR(100),
    date_of_birth DATE,
    age INT,
    country_of_birth VARCHAR(50),
    city_of_birth VARCHAR(100),
    country_of_citizenship VARCHAR(50),
    continent VARCHAR(30),
    position VARCHAR(50),
    sub_position VARCHAR(50),
    position_category VARCHAR(30),
    foot VARCHAR(20),
    height_in_cm DECIMAL(5,2),
    current_club_id INT,
    current_club_name VARCHAR(150),
    current_club_domestic_competition_id VARCHAR(10),
    contract_expiration_date DATE,
    agent_name VARCHAR(150),
    market_value_in_eur DECIMAL(12,2),
    highest_market_value_in_eur DECIMAL(12,2),
    age_category VARCHAR(20),
    value_per_age DECIMAL(12,2),
    value_ratio DECIMAL(6,2),
    last_season INT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;


-- ----------------------------------------------------------------------------
-- TABLE 4 : PLAYER_VALUATIONS (table de faits - FK vers players et clubs)
-- ----------------------------------------------------------------------------
CREATE TABLE player_valuations (
    valuation_id INT AUTO_INCREMENT PRIMARY KEY,
    player_id INT NOT NULL,
    date DATE NOT NULL,
    market_value_in_eur DECIMAL(12,2) NOT NULL,
    current_club_name VARCHAR(150),
    current_club_id INT,
    player_club_domestic_competition_id VARCHAR(10)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;


-- ----------------------------------------------------------------------------
-- TABLE 5 : PLAYER_SEASONS (table de faits dénormalisée - optimisée analyse)
-- ----------------------------------------------------------------------------
CREATE TABLE player_seasons (
    season_id INT AUTO_INCREMENT PRIMARY KEY,
    player_id INT NOT NULL,
    name VARCHAR(150) NOT NULL,
    season VARCHAR(10) NOT NULL,
    age_in_season INT,

    -- Infos joueur (dénormalisées volontairement)
    position_category VARCHAR(30),
    country_of_citizenship VARCHAR(50),
    continent VARCHAR(30),
    foot VARCHAR(20),
    height_in_cm DECIMAL(5,2),

    -- Club et compétition
    club_id INT,
    club_name VARCHAR(150),
    competition_id VARCHAR(10),

    -- Stats de performance
    matches_played INT DEFAULT 0,
    minutes_played INT DEFAULT 0,
    minutes_per_match DECIMAL(5,2) DEFAULT 0,
    goals INT DEFAULT 0,
    assists INT DEFAULT 0,
    goals_per_90 DECIMAL(5,2) DEFAULT 0,
    assists_per_90 DECIMAL(5,2) DEFAULT 0,
    goals_assists_per_90 DECIMAL(5,2) DEFAULT 0,
    yellow_cards INT DEFAULT 0,
    red_cards INT DEFAULT 0,
    cards_per_match DECIMAL(5,2) DEFAULT 0,

    -- Valeur marchande
    market_value_start DECIMAL(12,2),
    market_value_end DECIMAL(12,2),
    market_value_change DECIMAL(12,2),
    market_value_change_pct DECIMAL(10,2),

    -- Contrainte unique : un joueur ne peut avoir qu'une ligne par saison
    UNIQUE KEY unique_player_season (player_id, season)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================================================
-- Afficher confirmation
-- ============================================================================
SELECT 'Toutes les tables ont été créées avec succès !' AS message;
