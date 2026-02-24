"""
Script de nettoyage des données Football
Reprend EXACTEMENT le code du notebook 01_exploration_data.ipynb
Version optimisée pour Airflow avec logging
"""
import pandas as pd
import numpy as np
import os
import logging
from datetime import datetime

# Configuration du logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def clean_all_data():
    """Nettoie tous les fichiers CSV selon le notebook 01"""
    
    logger.info("="*70)
    logger.info("DÉBUT DU NETTOYAGE DES DONNÉES")
    logger.info("="*70)
    
    # Créer le dossier cleaned si nécessaire
    cleaned_path = '/opt/airflow/data/cleaned'
    os.makedirs(cleaned_path, exist_ok=True)
    
    try:
        # ====================================================================
        # 1. PLAYERS
        # ====================================================================
        logger.info("\nNettoyage PLAYERS...")
        df_players = pd.read_csv('/opt/airflow/data/raw/players.csv')
        logger.info(f"   Avant nettoyage : {len(df_players):,} joueurs")
        
        # Créer une copie pour le nettoyage
        df_players_clean = df_players.copy()
        
        # 1. Supprimer les joueurs SANS valeur marchande
        logger.info("    Suppression des joueurs sans valeur marchande...")
        before = len(df_players_clean)
        df_players_clean = df_players_clean[df_players_clean['market_value_in_eur'].notna()]
        removed = before - len(df_players_clean)
        logger.info(f"      {removed:,} joueurs supprimés")
        
        # 2. Filtrer les joueurs avec taille aberrante
        logger.info("    Suppression des joueurs avec taille aberrante...")
        before = len(df_players_clean)
        df_players_clean = df_players_clean[(df_players_clean['height_in_cm'].isna()) | (df_players_clean['height_in_cm'] >= 150)]
        removed = before - len(df_players_clean)
        logger.info(f"      {removed:,} joueurs supprimés")
        
        # 3. Calculer l'âge et filtrer
        logger.info("   Filtrage des joueurs par âge (16-45 ans)...")
        df_players_clean['date_of_birth_temp'] = pd.to_datetime(df_players_clean['date_of_birth'], errors='coerce')
        df_players_clean['age'] = (pd.Timestamp.now() - df_players_clean['date_of_birth_temp']).dt.days / 365.25
        before = len(df_players_clean)
        df_players_clean = df_players_clean[(df_players_clean['age'] >= 16) & (df_players_clean['age'] <= 45)]
        removed = before - len(df_players_clean)
        logger.info(f"       {removed:,} joueurs supprimés")
        df_players_clean.drop('date_of_birth_temp', axis=1, inplace=True)
        
        # 4. Gestion des valeurs manquantes
        logger.info("   Gestion des valeurs manquantes...")
        df_players_clean = df_players_clean.copy()
        mean_height = df_players_clean['height_in_cm'].mean()
        df_players_clean['height_in_cm'] = df_players_clean['height_in_cm'].fillna(mean_height)
        df_players_clean['foot'] = df_players_clean['foot'].fillna('Unknown')
        df_players_clean['country_of_citizenship'] = df_players_clean['country_of_citizenship'].fillna('Unknown')
        df_players_clean['sub_position'] = df_players_clean['sub_position'].fillna(df_players_clean['position'])
        df_players_clean['first_name'] = df_players_clean['first_name'].fillna(df_players_clean['name'])
        logger.info("       Valeurs manquantes gérées")
        
        # 5. Standardisation des nationalités
        logger.info("   Standardisation des nationalités...")
        country_mapping = {
            'Korea, South': 'South Korea',
            'Korea, North': 'North Korea',
            'Cote d\'Ivoire': 'Côte d\'Ivoire',
            'Bosnia-Herzegovina': 'Bosnia and Herzegovina',
            'Cape Verde Islands': 'Cape Verde',
            'Congo DR': 'Democratic Republic of the Congo',
        }
        df_players_clean['country_of_citizenship'] = df_players_clean['country_of_citizenship'].replace(country_mapping)
        logger.info("      Nationalités standardisées")
        
        # 6. Catégorie d'âge
        logger.info("    Création de la catégorie d'âge...")
        def categorize_age(age):
            if age < 23:
                return 'Young'
            elif age <= 30:
                return 'Prime'
            else:
                return 'Veteran'
        df_players_clean['age_category'] = df_players_clean['age'].apply(categorize_age)
        
        # Valeur par âge
        df_players_clean['value_per_age'] = df_players_clean['market_value_in_eur'] / df_players_clean['age']
        
        # Ratio valeur actuelle / max
        df_players_clean['value_ratio'] = (df_players_clean['market_value_in_eur'] / df_players_clean['highest_market_value_in_eur']) * 100
        df_players_clean['value_ratio'] = df_players_clean['value_ratio'].fillna(100)
        logger.info("       Colonnes enrichies créées")
        
        # 7. Continent
        logger.info("    Création de la colonne 'Continent'...")
        continent_mapping = {
            # Europe
            'Spain': 'Europe', 'Italy': 'Europe', 'France': 'Europe', 'England': 'Europe',
            'Germany': 'Europe', 'Netherlands': 'Europe', 'Portugal': 'Europe', 'Belgium': 'Europe',
            'Russia': 'Europe', 'Ukraine': 'Europe', 'Turkey': 'Europe', 'Greece': 'Europe',
            'Poland': 'Europe', 'Croatia': 'Europe', 'Serbia': 'Europe', 'Romania': 'Europe',
            'Czech Republic': 'Europe', 'Switzerland': 'Europe', 'Austria': 'Europe', 'Sweden': 'Europe',
            'Denmark': 'Europe', 'Norway': 'Europe', 'Scotland': 'Europe', 'Wales': 'Europe',
            'Ireland': 'Europe', 'Northern Ireland': 'Europe', 'Hungary': 'Europe', 'Slovakia': 'Europe',
            'Bulgaria': 'Europe', 'Bosnia and Herzegovina': 'Europe', 'Slovenia': 'Europe',
            # South America
            'Brazil': 'South America', 'Argentina': 'South America', 'Uruguay': 'South America',
            'Colombia': 'South America', 'Chile': 'South America', 'Paraguay': 'South America',
            # North America
            'Mexico': 'North America', 'United States': 'North America', 'Canada': 'North America',
            # Africa
            'Nigeria': 'Africa', 'Senegal': 'Africa', 'Côte d\'Ivoire': 'Africa', 'Ghana': 'Africa',
            'Cameroon': 'Africa', 'Egypt': 'Africa', 'Algeria': 'Africa', 'Morocco': 'Africa',
            # Asia
            'Japan': 'Asia', 'South Korea': 'Asia', 'Iran': 'Asia', 'Saudi Arabia': 'Asia',
            'Australia': 'Asia', 'China': 'Asia',
        }
        df_players_clean['continent'] = df_players_clean['country_of_citizenship'].map(continent_mapping).fillna('Other')
        logger.info("      Continent créé")
        
        # 8. Position category
        logger.info("    Standardisation des positions...")
        position_mapping = {
            'Centre-Forward': 'Forward', 'Left Winger': 'Forward', 'Right Winger': 'Forward',
            'Second Striker': 'Forward', 'Attack': 'Forward',
            'Central Midfield': 'Midfielder', 'Defensive Midfield': 'Midfielder',
            'Attacking Midfield': 'Midfielder', 'Left Midfield': 'Midfielder', 'Right Midfield': 'Midfielder',
            'midfield': 'Midfielder',
            'Centre-Back': 'Defender', 'Left-Back': 'Defender', 'Right-Back': 'Defender',
            'Defender': 'Defender',
            'Goalkeeper': 'Goalkeeper',
        }
        df_players_clean['position_category'] = df_players_clean['sub_position'].map(position_mapping)
        df_players_clean['position_category'] = df_players_clean['position_category'].fillna(df_players_clean['position'])
        df_players_clean['position_category'] = df_players_clean['position_category'].replace('Missing', 'Unknown')
        logger.info("       Positions standardisées")
        
        # Sauvegarder
        df_players_clean.to_csv(f'{cleaned_path}/players_clean.csv', index=False)
        logger.info(f"    {len(df_players_clean):,} joueurs nettoyés et sauvegardés")
        
        # ====================================================================
        # 2. CLUBS
        # ====================================================================
        logger.info("\n Nettoyage CLUBS...")
        df_clubs = pd.read_csv('/opt/airflow/data/raw/clubs.csv')
        logger.info(f"    Chargé : {len(df_clubs):,} clubs")
        
        df_clubs_clean = df_clubs.copy()
        
        # Supprimer colonnes vides
        df_clubs_clean.drop(['total_market_value', 'coach_name'], axis=1, inplace=True, errors='ignore')
        
        # Remplir valeurs manquantes
        df_clubs_clean['average_age'] = df_clubs_clean['average_age'].fillna(df_clubs_clean['average_age'].mean())
        df_clubs_clean['foreigners_percentage'] = df_clubs_clean['foreigners_percentage'].fillna(0)
        
        # Calculer valeur totale par club
        club_values = df_players_clean.groupby('current_club_id')['market_value_in_eur'].agg(['sum', 'mean', 'count'])
        club_values.columns = ['total_squad_value', 'avg_player_value', 'player_count']
        club_values = club_values.reset_index()
        
        df_clubs_clean = df_clubs_clean.merge(club_values, left_on='club_id', right_on='current_club_id', how='left')
        df_clubs_clean.drop('current_club_id', axis=1, inplace=True)
        df_clubs_clean['total_squad_value'] = df_clubs_clean['total_squad_value'].fillna(0)
        df_clubs_clean['avg_player_value'] = df_clubs_clean['avg_player_value'].fillna(0)
        df_clubs_clean['player_count'] = df_clubs_clean['player_count'].fillna(0)
        
        df_clubs_clean.to_csv(f'{cleaned_path}/clubs_clean.csv', index=False)
        logger.info(f"    {len(df_clubs_clean):,} clubs nettoyés et sauvegardés")
        
        # ====================================================================
        # 3. COMPETITIONS
        # ====================================================================
        logger.info("\nNettoyage COMPETITIONS...")
        df_competitions = pd.read_csv('/opt/airflow/data/raw/competitions.csv')
        logger.info(f"    Chargé : {len(df_competitions):,} compétitions")
        
        df_competitions_clean = df_competitions.copy()
        df_competitions_clean.drop('url', axis=1, inplace=True, errors='ignore')
        
        df_competitions_clean.to_csv(f'{cleaned_path}/competitions_clean.csv', index=False)
        logger.info(f"    {len(df_competitions_clean):,} compétitions nettoyées et sauvegardées")
        
        # ====================================================================
        # 4. PLAYER_VALUATIONS
        # ====================================================================
        logger.info("\n Nettoyage PLAYER_VALUATIONS...")
        df_valuations = pd.read_csv('/opt/airflow/data/raw/player_valuations.csv')
        logger.info(f"   Chargé : {len(df_valuations):,} valorisations")
        
        df_valuations_clean = df_valuations.copy()
        
        # Convertir dates
        df_valuations_clean['date'] = pd.to_datetime(df_valuations_clean['date'], errors='coerce')
        df_valuations_clean = df_valuations_clean[df_valuations_clean['date'].notna()]
        
        # Filtrer valeurs > 0
        df_valuations_clean = df_valuations_clean[df_valuations_clean['market_value_in_eur'] > 0]
        
        # Garder seulement joueurs nettoyés
        valid_player_ids = df_players_clean['player_id'].unique()
        df_valuations_clean = df_valuations_clean[df_valuations_clean['player_id'].isin(valid_player_ids)]
        
        # Supprimer doublons
        df_valuations_clean = df_valuations_clean.drop_duplicates(subset=['player_id', 'date'], keep='first')
        
        df_valuations_clean.to_csv(f'{cleaned_path}/player_valuations_clean.csv', index=False)
        logger.info(f"    {len(df_valuations_clean):,} valorisations nettoyées et sauvegardées")
        
        # ====================================================================
        # 5. PLAYER_SEASONS (CRÉATION)
        # ====================================================================
        logger.info("\n Création PLAYER_SEASONS...")
        
        # Charger appearances
        df_appearances = pd.read_csv('/opt/airflow/data/raw/appearances.csv')
        logger.info(f"    Appearances chargé : {len(df_appearances):,} lignes")
        
        # Nettoyer appearances
        df_appearances_clean = df_appearances.copy()
        df_appearances_clean['date'] = pd.to_datetime(df_appearances_clean['date'], errors='coerce')
        df_appearances_clean = df_appearances_clean[df_appearances_clean['date'].notna()]
        df_appearances_clean = df_appearances_clean[df_appearances_clean['player_id'].isin(valid_player_ids)]
        
        logger.info(f"    Après nettoyage : {len(df_appearances_clean):,} apparitions")

        #  Créer la colonne 'season' depuis la date
        def get_season(date):
            year = date.year
            month = date.month
            if month >= 7:
                return f"{year}-{year+1}"
            else:
                return f"{year-1}-{year}"

        df_appearances_clean['season'] = df_appearances_clean['date'].apply(get_season)
        logger.info(f"    Colonne 'season' créée")
        
        # Agrégation par joueur et saison
        player_seasons = df_appearances_clean.groupby(['player_id', 'season']).agg({
            'appearance_id': 'count',
            'minutes_played': 'sum',
            'goals': 'sum',
            'assists': 'sum',
            'yellow_cards': 'sum',
            'red_cards': 'sum',
            'player_club_id': lambda x: x.mode()[0] if len(x.mode()) > 0 else x.iloc[0],
            'competition_id': lambda x: x.mode()[0] if len(x.mode()) > 0 else x.iloc[0]
        }).reset_index()
        
        player_seasons.columns = [
            'player_id', 'season', 'matches_played', 'minutes_played', 
            'goals', 'assists', 'yellow_cards', 'red_cards', 'club_id', 'competition_id'
        ]
        
        logger.info(f"   Agrégation terminée : {len(player_seasons):,} lignes")
        
        # Métriques avancées
        player_seasons['goals_per_90'] = (player_seasons['goals'] / player_seasons['minutes_played'] * 90).round(2)
        player_seasons['assists_per_90'] = (player_seasons['assists'] / player_seasons['minutes_played'] * 90).round(2)
        player_seasons['goals_assists_per_90'] = (player_seasons['goals_per_90'] + player_seasons['assists_per_90']).round(2)
        player_seasons['goals_per_90'].replace([float('inf'), -float('inf')], 0, inplace=True)
        player_seasons['assists_per_90'].replace([float('inf'), -float('inf')], 0, inplace=True)
        player_seasons['goals_assists_per_90'].replace([float('inf'), -float('inf')], 0, inplace=True)
        player_seasons.fillna(0, inplace=True)
        
        player_seasons['minutes_per_match'] = (player_seasons['minutes_played'] / player_seasons['matches_played']).round(0).astype(int)
        player_seasons['cards_per_match'] = ((player_seasons['yellow_cards'] + player_seasons['red_cards']) / player_seasons['matches_played']).round(2)
        
        logger.info("    Métriques calculées")
        
        # Valeurs marchandes par saison
        player_seasons['season_start_year'] = player_seasons['season'].str[:4].astype(int)
        player_seasons['season_end_year'] = player_seasons['season'].str[5:].astype(int)
        
        df_valuations_clean['year'] = df_valuations_clean['date'].dt.year
        
        def get_closest_value(player_id, year, df_val):
            player_vals = df_val[df_val['player_id'] == player_id]
            if len(player_vals) == 0:
                return None
            player_vals['year_diff'] = abs(player_vals['year'] - year)
            closest = player_vals.nsmallest(1, 'year_diff')
            if len(closest) > 0:
                return closest.iloc[0]['market_value_in_eur']
            return None
        
        logger.info("    Calcul des valeurs marchandes (peut prendre 1-2 min)...")
        player_seasons['market_value_start'] = player_seasons.apply(
            lambda row: get_closest_value(row['player_id'], row['season_start_year'], df_valuations_clean), axis=1
        )
        player_seasons['market_value_end'] = player_seasons.apply(
            lambda row: get_closest_value(row['player_id'], row['season_end_year'], df_valuations_clean), axis=1
        )
        
        # Évolution de valeur
        player_seasons['market_value_change'] = player_seasons['market_value_end'] - player_seasons['market_value_start']
        player_seasons['market_value_change_pct'] = ((player_seasons['market_value_change'] / player_seasons['market_value_start']) * 100).round(2)
        player_seasons['market_value_change_pct'] = player_seasons['market_value_change_pct'].replace([float('inf'), -float('inf')], 0).fillna(0)
        
        logger.info("    Valeurs marchandes ajoutées")
        
        # Enrichissement avec infos joueurs
        player_info = df_players_clean[['player_id', 'name', 'date_of_birth', 'position_category', 
                                        'country_of_citizenship', 'continent', 'foot', 'height_in_cm']].copy()
        
        player_seasons_enriched = player_seasons.merge(player_info, on='player_id', how='left')
        
        # Âge en saison
        player_seasons_enriched['date_of_birth'] = pd.to_datetime(player_seasons_enriched['date_of_birth'])
        player_seasons_enriched['age_in_season'] = player_seasons_enriched['season_start_year'] - player_seasons_enriched['date_of_birth'].dt.year
        
        # Noms des clubs
        club_names = df_clubs_clean[['club_id', 'name']].copy()
        club_names.columns = ['club_id', 'club_name']
        player_seasons_enriched = player_seasons_enriched.merge(club_names, on='club_id', how='left')
        
        # Nettoyer colonnes temporaires
        columns_to_drop = ['season_start_year', 'season_end_year', 'date_of_birth']
        player_seasons_final = player_seasons_enriched.drop(columns_to_drop, axis=1)
        
        # Réorganiser colonnes
        column_order = [
            'player_id', 'name', 'season', 'age_in_season',
            'position_category', 'country_of_citizenship', 'continent', 'foot', 'height_in_cm',
            'club_id', 'club_name', 'competition_id',
            'matches_played', 'minutes_played', 'minutes_per_match',
            'goals', 'assists', 'goals_per_90', 'assists_per_90', 'goals_assists_per_90',
            'yellow_cards', 'red_cards', 'cards_per_match',
            'market_value_start', 'market_value_end', 'market_value_change', 'market_value_change_pct'
        ]
        player_seasons_final = player_seasons_final[column_order]
        
        #  SÉCURITÉ : Supprimer les doublons (player_id + season doit être unique)
        logger.info("    Vérification des doublons player_id + season...")
        before_dedup = len(player_seasons_final)
        player_seasons_final = player_seasons_final.drop_duplicates(subset=['player_id', 'season'], keep='first')
        removed_dups = before_dedup - len(player_seasons_final)
        if removed_dups > 0:
            logger.warning(f"      {removed_dups} doublons supprimés")
        
        player_seasons_final.to_csv(f'{cleaned_path}/player_seasons.csv', index=False)
        logger.info(f"    {len(player_seasons_final):,} saisons créées et sauvegardées")
        
        logger.info("\n" + "="*70)
        logger.info(" NETTOYAGE TERMINÉ AVEC SUCCÈS")
        logger.info("="*70)
        logger.info(f"\n Fichiers créés :")
        logger.info(f"    players_clean.csv : {len(df_players_clean):,} lignes")
        logger.info(f"   clubs_clean.csv : {len(df_clubs_clean):,} lignes")
        logger.info(f"    competitions_clean.csv : {len(df_competitions_clean):,} lignes")
        logger.info(f"    player_valuations_clean.csv : {len(df_valuations_clean):,} lignes")
        logger.info(f"    player_seasons.csv : {len(player_seasons_final):,} lignes")
        
    except Exception as e:
        logger.exception(f" ERREUR PENDANT LE NETTOYAGE : {e}")
        raise

if __name__ == "__main__":
    try:
        logger.info(" Démarrage du script de nettoyage")
        clean_all_data()
        logger.info(" Script terminé avec succès")
    except Exception as e:
        logger.exception(" Échec du script")
        raise