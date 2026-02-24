"""
Script de téléchargement du dataset Football depuis Kaggle
"""
import os
from kaggle.api.kaggle_api_extended import KaggleApi

def download_kaggle_dataset():
    """Télécharge le dataset Football depuis Kaggle"""
    
    print("\n" + "="*70)
    print("TÉLÉCHARGEMENT DEPUIS KAGGLE")
    print("="*70)
    
    try:
        # Initialiser l'API Kaggle
        api = KaggleApi()
        api.authenticate()
        
        print("\nAuthentification Kaggle réussie")
        
        # Créer le dossier si nécessaire
        raw_path = '/opt/airflow/data/raw'
        os.makedirs(raw_path, exist_ok=True)
        
        # Télécharger le dataset
        print("\nTéléchargement en cours...")
        api.dataset_download_files(
            'davidcariboo/player-scores',
            path=raw_path,
            unzip=True
        )
        
        print("\nTéléchargement terminé")
        
        # Lister les fichiers téléchargés
        files = os.listdir(raw_path)
        print(f"\nFichiers téléchargés : {len(files)}")
        for f in files:
            print(f"   - {f}")
        
        print("\n" + "="*70)
        
    except Exception as e:
        print(f"\n ERREUR : {e}")
        raise

if __name__ == "__main__":
    download_kaggle_dataset()