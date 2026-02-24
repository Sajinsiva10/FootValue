"""
Script de chargement des données nettoyées dans MySQL
"""
import pandas as pd
from sqlalchemy import create_engine, text
import os
import logging

# Configuration du logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def load_to_mysql():
    """Charge les données nettoyées dans MySQL"""
    
    logger.info("="*70)
    logger.info("CHARGEMENT DANS MYSQL")
    logger.info("="*70)
    
    try:
        # ====================================================================
        # 1. CONNEXION À MYSQL
        # ====================================================================
        logger.info("\n🔌 Connexion à MySQL...")
        
        # Récupérer les variables d'environnement
        mysql_host = os.getenv('MYSQL_HOST', 'host.docker.internal')
        mysql_port = os.getenv('MYSQL_PORT', '3307')
        mysql_user = os.getenv('MYSQL_USER', 'root')
        mysql_password = os.getenv('MYSQL_PASSWORD')
        mysql_database = os.getenv('MYSQL_DATABASE', 'football_data')
        
        # Créer la connexion
        connection_string = (
            f"mysql+pymysql://{mysql_user}:{mysql_password}"
            f"@{mysql_host}:{mysql_port}/{mysql_database}"
        )
        
        engine = create_engine(connection_string)
        
        # Tester la connexion
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            logger.info("    Connexion MySQL établie")
        
        # ====================================================================
        # 2. CHARGEMENT DES TABLES 
        # ====================================================================
        
        # Ordre : tables sans FK d'abord, puis tables avec FK
        tables = [
            # Table 1 : COMPETITIONS (pas de FK)
            {
                'name': 'competitions',
                'file': '/opt/airflow/data/cleaned/competitions_clean.csv',
                'truncate': True
            },
            # Table 2 : CLUBS (FK vers competitions)
            {
                'name': 'clubs',
                'file': '/opt/airflow/data/cleaned/clubs_clean.csv',
                'truncate': True
            },
            # Table 3 : PLAYERS (FK vers clubs)
            {
                'name': 'players',
                'file': '/opt/airflow/data/cleaned/players_clean.csv',
                'truncate': True
            },
            # Table 4 : PLAYER_VALUATIONS (FK vers players et clubs)
            {
                'name': 'player_valuations',
                'file': '/opt/airflow/data/cleaned/player_valuations_clean.csv',
                'truncate': True
            },
            # Table 5 : PLAYER_SEASONS (FK vers players, clubs, competitions)
            {
                'name': 'player_seasons',
                'file': '/opt/airflow/data/cleaned/player_seasons.csv',
                'truncate': True
            }
        ]
        
        # Charger chaque table
        for table_config in tables:
            table_name = table_config['name']
            csv_path = table_config['file']
            
            logger.info(f"\n Chargement de la table '{table_name}'")
            
            # Charger le CSV
            logger.info(f"   Lecture du fichier {os.path.basename(csv_path)}")
            df = pd.read_csv(csv_path)

            # 🔹 Ne garder que les colonnes existantes dans MySQL
            if table_name == 'clubs':
                allowed_columns = [
                    'club_id', 'club_code', 'name', 'domestic_competition_id',
                    'stadium_name', 'stadium_seats', 'squad_size', 'average_age',
                    'foreigners_number', 'foreigners_percentage', 'national_team_players',
                    'net_transfer_record', 'last_season', 'total_squad_value', 
                    'avg_player_value', 'player_count'
                ]
                df = df[allowed_columns]

            elif table_name == 'players':
                allowed_columns = [
                    'player_id', 'first_name', 'last_name', 'name', 'player_code',
                    'date_of_birth', 'age', 'country_of_birth', 'city_of_birth',
                    'country_of_citizenship', 'continent', 'position', 'sub_position',
                    'position_category', 'foot', 'height_in_cm', 'current_club_id',
                    'current_club_name', 'current_club_domestic_competition_id',
                    'contract_expiration_date', 'agent_name', 'market_value_in_eur',
                    'highest_market_value_in_eur', 'age_category', 'value_per_age',
                    'value_ratio', 'last_season'
                ]
                df = df[allowed_columns]

            elif table_name == 'competitions':
                allowed_columns = [
                    'competition_id', 'competition_code', 'name', 'sub_type', 'type',
                    'country_id', 'country_name', 'domestic_league_code', 'confederation',
                    'is_major_national_league'
                ]
                df = df[allowed_columns]

            elif table_name == 'player_valuations':
                allowed_columns = [
                    'player_id', 'date', 'market_value_in_eur',
                    'current_club_name', 'current_club_id', 'player_club_domestic_competition_id'
                ]
                df = df[allowed_columns]

                # -----------------------------
                # Vérification FK clubs pour player_valuations
                # -----------------------------
                if table_name == 'player_valuations':
                    logger.info("    Vérification des clubs existants pour respecter la FK...")
                    # Récupérer tous les club_id existants
                    existing_clubs_df = pd.read_sql("SELECT club_id FROM clubs", engine)
                    existing_clubs_set = set(existing_clubs_df['club_id'])

                    # Remplacer les IDs de clubs inexistants par NULL
                    missing_clubs = df.loc[~df['current_club_id'].isin(existing_clubs_set), 'current_club_id'].unique()
                    if len(missing_clubs) > 0:
                        logger.warning(f" Clubs manquants dans player_valuations : {missing_clubs}")
                        df.loc[~df['current_club_id'].isin(existing_clubs_set), 'current_club_id'] = None
                        logger.info(f"   {len(missing_clubs)} clubs remplacés par NULL pour respecter la FK")

            elif table_name == 'player_seasons':
                allowed_columns = [
                    'player_id', 'name', 'season', 'age_in_season',
                    'position_category', 'country_of_citizenship', 'continent', 'foot', 'height_in_cm',
                    'club_id', 'club_name', 'competition_id',
                    'matches_played', 'minutes_played', 'minutes_per_match',
                    'goals', 'assists', 'goals_per_90', 'assists_per_90', 'goals_assists_per_90',
                    'yellow_cards', 'red_cards', 'cards_per_match',
                    'market_value_start', 'market_value_end', 'market_value_change', 'market_value_change_pct'
                ]
                df = df[allowed_columns]

                # -----------------------------
                #  Vérification des FK joueurs
                # -----------------------------
                logger.info("   🔍 Vérification des FK pour player_seasons...")
                
                # Récupérer tous les player_id existants
                existing_players_df = pd.read_sql("SELECT player_id FROM players", engine)
                existing_players = set(existing_players_df['player_id'])

                # Supprimer les lignes où player_id n'existe pas
                df_before = len(df)
                df = df[df['player_id'].isin(existing_players)]
                logger.info(f"   ⚠️ {df_before - len(df)} lignes supprimées car player_id inexistant")

                # -----------------------------
                # Vérification des FK clubs
                # -----------------------------
                existing_clubs_df = pd.read_sql("SELECT club_id FROM clubs", engine)
                existing_clubs = set(existing_clubs_df['club_id'])
                missing_clubs = df.loc[~df['club_id'].isin(existing_clubs), 'club_id'].unique()
                if len(missing_clubs) > 0:
                    logger.warning(f"⚠️ Clubs manquants : {missing_clubs}")
                    df.loc[~df['club_id'].isin(existing_clubs), 'club_id'] = None

                # -----------------------------
                # Vérification des FK competitions
                # -----------------------------
                existing_comp_df = pd.read_sql("SELECT competition_id FROM competitions", engine)
                existing_comp = set(existing_comp_df['competition_id'])
                missing_comps = df.loc[~df['competition_id'].isin(existing_comp), 'competition_id'].unique()
                if len(missing_comps) > 0:
                    logger.warning(f" Compétitions manquantes : {missing_comps}")
                    df.loc[~df['competition_id'].isin(existing_comp), 'competition_id'] = None

            logger.info(f"       {len(df):,} lignes chargées du CSV")



            
            # Vider la table (TRUNCATE)
            if table_config['truncate']:
                logger.info(f"     Vidage de la table '{table_name}'")
                with engine.begin() as conn:  # begin() gère commit automatiquement
                    conn.execute(text("SET FOREIGN_KEY_CHECKS = 0"))
                    conn.execute(text(f"TRUNCATE TABLE {table_name}"))
                    conn.execute(text("SET FOREIGN_KEY_CHECKS = 1"))
            logger.info(f"       Table vidée")
            
            # Charger les nouvelles données
            logger.info(f"   Insertion des données dans MySQL...")
            df.to_sql(
                table_name,
                engine,
                if_exists='append',
                index=False,
                chunksize=5000,  # Charger par lots de 5000 lignes
                method='multi'    # Optimisation pour MySQL
            )
            logger.info(f"       {len(df):,} lignes insérées dans '{table_name}'")
        
        # ====================================================================
        # 3. VÉRIFICATION FINALE
        # ====================================================================
        logger.info("\nVérification du chargement...")
        
        with engine.connect() as conn:
            for table_config in tables:
                table_name = table_config['name']
                result = conn.execute(text(f"SELECT COUNT(*) FROM {table_name}"))
                count = result.scalar()
                logger.info(f"    {table_name:25s} : {count:>7,} lignes")
        
        logger.info("\n" + "="*70)
        logger.info(" CHARGEMENT MYSQL TERMINÉ AVEC SUCCÈS")
        logger.info("="*70)
        
    except Exception as e:
        logger.exception(f" ERREUR PENDANT LE CHARGEMENT MYSQL : {e}")
        raise
    finally:
        # Fermer la connexion
        if 'engine' in locals():
            engine.dispose()
            logger.info("   Connexion MySQL fermée")

if __name__ == "__main__":
    try:
        logger.info(" Démarrage du script de chargement MySQL")
        load_to_mysql()
        logger.info(" Script terminé avec succès")
    except Exception as e:
        logger.exception(" Échec du script")
        raise