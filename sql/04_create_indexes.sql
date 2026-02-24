-- ============================================================================
-- Script 4 : Création des index
-- ============================================================================
-- Description : Optimisation des performances pour les requêtes analytiques
-- ============================================================================

USE football_data;

-- ----------------------------------------------------------------------------
-- INDEX sur PLAYERS
-- ----------------------------------------------------------------------------
CREATE INDEX idx_players_country ON players(country_of_citizenship);
CREATE INDEX idx_players_position ON players(position_category);
CREATE INDEX idx_players_club ON players(current_club_id);
CREATE INDEX idx_players_continent ON players(continent);

-- ----------------------------------------------------------------------------
-- INDEX sur PLAYER_VALUATIONS
-- ----------------------------------------------------------------------------
CREATE INDEX idx_valuations_player ON player_valuations(player_id);
CREATE INDEX idx_valuations_date ON player_valuations(date);
CREATE INDEX idx_valuations_player_date ON player_valuations(player_id, date);

-- ----------------------------------------------------------------------------
-- INDEX sur PLAYER_SEASONS
-- ----------------------------------------------------------------------------
CREATE INDEX idx_seasons_player ON player_seasons(player_id);
CREATE INDEX idx_seasons_season ON player_seasons(season);
CREATE INDEX idx_seasons_player_season ON player_seasons(player_id, season);
CREATE INDEX idx_seasons_club ON player_seasons(club_id);
CREATE INDEX idx_seasons_competition ON player_seasons(competition_id);
CREATE INDEX idx_seasons_goals ON player_seasons(goals);
CREATE INDEX idx_seasons_assists ON player_seasons(assists);

-- ----------------------------------------------------------------------------
-- INDEX sur CLUBS
-- ----------------------------------------------------------------------------
CREATE INDEX idx_clubs_competition ON clubs(domestic_competition_id);

-- ============================================================================
-- Afficher confirmation
-- ============================================================================
SELECT 'Tous les index ont été créés avec succès !' AS message;
SELECT '15 index créés pour optimiser les performances.' AS info;
