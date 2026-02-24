"""
DAG Airflow - Pipeline ETL Football
Automatisation hebdomadaire : Kaggle → Nettoyage → MySQL
Exécution : Chaque lundi à 8h00
"""
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys
import logging

# Ajouter le dossier scripts au PATH
sys.path.append('/opt/airflow/scripts')

# Import des fonctions de nos scripts
from download_kaggle import download_kaggle_dataset
from clean_data import clean_all_data
from load_mysql import load_to_mysql

# Configuration du logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ============================================================================
# CONFIGURATION DU DAG
# ============================================================================

# Arguments par défaut
default_args = {
    'owner': 'sajin',
    'depends_on_past': False,
    'start_date': datetime(2026, 2, 22),  # Date de début
    'email': ['sajinsiva10@gmail.com'],
    'email_on_failure': True,             # Pas d'email pour l'instant
    'email_on_success': False, 
    'email_on_retry': False,
    'retries': 2,                          # 2 tentatives en cas d'échec
    'retry_delay': timedelta(minutes=5),   # Attendre 5 min entre les tentatives
}

# Définition du DAG
dag = DAG(
    'football_etl_pipeline',
    default_args=default_args,
    description='Pipeline ETL Football - Mise à jour hebdomadaire depuis Kaggle',
    schedule_interval='0 23 * * *',  
    catchup=False,                   # Ne pas exécuter les dates passées
    tags=['football', 'etl', 'kaggle', 'mysql'],
)

# ============================================================================
# DÉFINITION DES TÂCHES
# ============================================================================

# TÂCHE 1 : Télécharger depuis Kaggle
task_download = PythonOperator(
    task_id='download_kaggle_data',
    python_callable=download_kaggle_dataset,
    dag=dag,
)

# TÂCHE 2 : Nettoyer les données
task_clean = PythonOperator(
    task_id='clean_data',
    python_callable=clean_all_data,
    dag=dag,
)

# TÂCHE 3 : Charger dans MySQL
task_load = PythonOperator(
    task_id='load_to_mysql',
    python_callable=load_to_mysql,
    dag=dag,
)

# TÂCHE 4 : Envoyer un email de confirmation
from airflow.operators.email import EmailOperator

task_notify = EmailOperator(
    task_id='send_success_email',
    to='sajinsiva10@gmail.com',  
    subject='✅ Football ETL - Mise à jour réussie le {{ ds }}',
    html_content='''
    <div style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto;">
        <h2 style="color: #2e7d32;">🎉 Pipeline Football ETL - Succès</h2>
        
        <p>La mise à jour hebdomadaire s'est terminée avec succès !</p>
        
        <h3>📊 Détails de l'exécution :</h3>
        <ul>
            <li><strong>Date d'exécution :</strong> {{ ds }}</li>
            <li><strong>Statut :</strong> ✅ Succès</li>
            <li><strong>Prochaine exécution :</strong> {{ next_ds }}</li>
        </ul>
        
        <h3>✅ Tâches complétées :</h3>
        <ol>
            <li>Téléchargement depuis Kaggle</li>
            <li>Nettoyage des données</li>
            <li>Chargement dans MySQL</li>
        </ol>
        
        <h3>📊 Tables mises à jour :</h3>
        <ul>
            <li>competitions</li>
            <li>clubs</li>
            <li>players</li>
            <li>player_valuations</li>
            <li>player_seasons</li>
        </ul>
        
        <p style="margin-top: 20px; padding: 15px; background-color: #e3f2fd; border-left: 4px solid #2196f3;">
            💡 <strong>Action requise :</strong> Les dashboards Power BI peuvent maintenant être rafraîchis.
        </p>
        
        <hr style="margin: 20px 0; border: none; border-top: 1px solid #ccc;">
        
        <p style="color: #666; font-size: 12px;">
            Ceci est un message automatique généré par Airflow.<br>
            Pipeline ETL Football - Projet Data Engineering
        </p>
    </div>
    ''',
    dag=dag,
)
# ============================================================================
# ORDRE D'EXÉCUTION (WORKFLOW)
# ============================================================================

# Le symbole >> signifie "puis"
# Ordre : Download → Clean → Load → Success
task_download >> task_clean >> task_load >> task_notify

