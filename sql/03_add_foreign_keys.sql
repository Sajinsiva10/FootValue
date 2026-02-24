-- ============================================================================
-- Script 3 : Ajout des clés étrangères (Foreign Keys)
-- ============================================================================
-- Description : Création des relations entre les tables
-- ============================================================================

USE football_data;

-- ----------------------------------------------------------------------------
-- FK 1 : clubs.domestic_competition_id → competitions.competition_id
-- ----------------------------------------------------------------------------
ALTER TABLE clubs
ADD CONSTRAINT fk_clubs_competition
FOREIGN KEY (domestic_competition_id) 
REFERENCES competitions(competition_id)
ON DELETE SET NULL
ON UPDATE CASCADE;

-- ----------------------------------------------------------------------------
-- FK 2 : players.current_club_id → clubs.club_id
-- ----------------------------------------------------------------------------
ALTER TABLE players
ADD CONSTRAINT fk_players_club
FOREIGN KEY (current_club_id) 
REFERENCES clubs(club_id)
ON DELETE SET NULL
ON UPDATE CASCADE;

-- ----------------------------------------------------------------------------
-- FK 3 : player_valuations.player_id → players.player_id
-- ----------------------------------------------------------------------------
ALTER TABLE player_valuations
ADD CONSTRAINT fk_valuations_player
FOREIGN KEY (player_id) 
REFERENCES players(player_id)
ON DELETE CASCADE
ON UPDATE CASCADE;

-- ----------------------------------------------------------------------------
-- FK 4 : player_valuations.current_club_id → clubs.club_id
-- ----------------------------------------------------------------------------
ALTER TABLE player_valuations
ADD CONSTRAINT fk_valuations_club
FOREIGN KEY (current_club_id) 
REFERENCES clubs(club_id)
ON DELETE SET NULL
ON UPDATE CASCADE;

-- ----------------------------------------------------------------------------
-- FK 5 : player_seasons.player_id → players.player_id
-- ----------------------------------------------------------------------------
ALTER TABLE player_seasons
ADD CONSTRAINT fk_seasons_player
FOREIGN KEY (player_id) 
REFERENCES players(player_id)
ON DELETE CASCADE
ON UPDATE CASCADE;

-- ----------------------------------------------------------------------------
-- FK 6 : player_seasons.club_id → clubs.club_id
-- ----------------------------------------------------------------------------
ALTER TABLE player_seasons
ADD CONSTRAINT fk_seasons_club
FOREIGN KEY (club_id) 
REFERENCES clubs(club_id)
ON DELETE SET NULL
ON UPDATE CASCADE;

-- ----------------------------------------------------------------------------
-- FK 7 : player_seasons.competition_id → competitions.competition_id
-- ----------------------------------------------------------------------------
ALTER TABLE player_seasons
ADD CONSTRAINT fk_seasons_competition
FOREIGN KEY (competition_id) 
REFERENCES competitions(competition_id)
ON DELETE SET NULL
ON UPDATE CASCADE;

-- ============================================================================
-- Afficher confirmation
-- ============================================================================
SELECT 'Toutes les clés étrangères ont été créées avec succès !' AS message;
SELECT '7 relations FK établies entre les tables.' AS info;
