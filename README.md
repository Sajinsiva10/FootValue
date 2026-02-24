⚽ Pipeline ETL & Modélisation Analytique – Marché du Football
📌 Présentation

Projet de Data Analytics Engineering visant à transformer des données brutes issues de l’API Kaggle en un modèle analytique structuré et exploitable pour la Business Intelligence.

Le pipeline automatise :

  L’ingestion des données

  Leur transformation et enrichissement

  La modélisation relationnelle optimisée pour l’analyse

  L’alimentation de dashboards Power BI

📊 551 216 lignes traitées
🧠 Modèle relationnel optimisé pour l’analyse
📈 6 dashboards interactifs
⏰ Pipeline automatisé quotidiennement (23h UTC)

🎯 Objectif métier

Fournir un modèle de données fiable permettant de :

  Analyser l’évolution du marché des joueurs

  Comparer les performances économiques des clubs

  Étudier les tendances de valorisation

  Identifier les dynamiques par ligue

🏗️ Architecture Data

  Kaggle API → Python (Transformation & Feature Engineering) → MySQL (Modèle analytique) → Power BI

  Orchestration via Apache Airflow
  Conteneurisation via Docker

🔄 Pipeline analytique
1️⃣ Ingestion des données

  Extraction automatisée via API Kaggle

  Centralisation des données brutes

2️⃣ Transformation & Feature Engineering

  Nettoyage avancé

  Normalisation des colonnes

  Gestion des valeurs manquantes

  Création de variables analytiques

  Contrôle d’intégrité référentielle

3️⃣ Modélisation analytique

Conception d’un schéma relationnel optimisé pour la BI :

  Séparation des entités métiers (joueurs, clubs, compétitions)

  Table d’historique des valorisations

  Table saisonnière pour analyse temporelle

  Indexation pour requêtes analytiques performantes

🗄️ Modèle de données

Base MySQL composée de 5 tables :

  Table	Rôle analytique
  competitions	Référentiel compétitions
  clubs	Référentiel clubs
  players	Entité principale joueurs
  player_valuations	Historique des valeurs marchandes
  player_seasons	Performance par saison
  Caractéristiques techniques

  7 clés étrangères (intégrité métier)

  15 index (optimisation des requêtes analytiques)

  Modèle structuré pour requêtage BI

📊 Couche Business Intelligence

Les données alimentent 6 dashboards Power BI :

  Vue d’ensemble du marché

  Analyse des 5 grandes ligues

  Analyse individuelle joueur

  Analyse club

  Comparaison multi-joueurs

  Tendances temporelles du marché

Utilisation de :

  DAX pour les mesures analytiques

  Modèle relationnel optimisé pour les visualisations

