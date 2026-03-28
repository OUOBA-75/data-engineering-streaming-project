\# Plateforme Temps Réel de Traitement des Transactions Bancaires  

\*\*Streaming Data Engineering Project (Kafka + PostgreSQL + API + Data Warehouse)\*\*



\---



\##  Objectif du projet



Ce projet consiste à concevoir et implémenter une \*\*architecture complète de Data Engineering en temps réel\*\*, simulant un système bancaire capable de :



\-  Recevoir des transactions en continu (streaming)

\-  Transformer les données en temps réel

\-  Stocker les données dans une base PostgreSQL

\-  Construire un Data Warehouse optimisé

\-  Créer des datamarts métiers (finance, risque)

\-  Exposer les données via une API REST sécurisée

\-  Assurer la qualité des données et les tests

\-  Mettre en place un système de logging



\---



\## Architecture globale

SOURCE (simulateur transactions)

↓

KAFKA (Streaming temps réel)

↓

CONSUMER Python (ETL temps réel)

↓

POSTGRESQL (Stockage)

↓

DATA WAREHOUSE

↓

DATAMARTS (Finance / Risque)

↓

API REST (Flask)

↓

UTILISATEURS / BI



\## Structure du projet





data\_engineering\_project2/

│

├── producer/

│ └── producer.py # Génération des données temps réel (Kafka)

│

├── consumer/

│ └── consumer.py # Consommation + ETL + insertion PostgreSQL

│

├── database/

│ └── db.py # Connexion PostgreSQL

│

├── api/

│ └── app.py # API REST sécurisée

│

├── sql/

│ └── warehouse.sql # Data Warehouse + Datamarts

│

├── tests/

│ └── test\_pipeline.py # Tests unitaires

│

├── docker/

│ └── docker-compose.yml # Kafka + Zookeeper + PostgreSQL

│

├── logs/

│ └── pipeline.log # Logs du pipeline

│

└── README.md





\---



\## ⚙️ Technologies utilisées



\- \*\*Python\*\* (ETL, API)

\- \*\*Apache Kafka\*\* (Streaming)

\- \*\*PostgreSQL\*\* (Stockage \& Data Warehouse)

\- \*\*Docker\*\* (Orchestration des services)

\- \*\*Flask\*\* (API REST)

\- \*\*Pytest\*\* (Tests)

\- \*\*Logging\*\* (Suivi des traitements)



\---



\## MODULE 1 : Simulation temps réel (Kafka Producer)



\- Génération continue de transactions bancaires  

\- Envoi vers le topic Kafka `transactions`  



Exemple de données :



```json

{

&#x20; "compte\_id": 123,

&#x20; "montant": 2500.75,

&#x20; "type": "depot"

}







\##  MODULE 2 : Consumer + ETL temps réel

Lecture des données depuis Kafka

Transformation métier :

type\_flux (crédit/débit)

détection fraude (montant > 4000)

Validation des données



MODULE 3 : Stockage PostgreSQL

Connexion via psycopg2

Insertion automatique dans la table transactions\_stream

Stockage en temps réel des données transformées



MODULE 4 : Data Warehouse \& Datamarts

&#x20;Data Warehouse

Table : dw\_transactions

Ajout des dimensions temporelles :

date

mois

année





&#x20;Datamart Finance

Volume total des transactions

Nombre de transactions

Montant moyen

SELECT date, COUNT(\*), SUM(montant), AVG(montant)

FROM dw\_transactions

GROUP BY date;



⚠️ Datamart Risque

Détection des transactions suspectes

SELECT \*

FROM dw\_transactions

WHERE fraude = TRUE;



&#x20;Optimisation

Index sur :

compte\_id

date





MODULE 5 : API REST



Endpoints disponibles :



/transactions → toutes les transactions

/fraude → transactions suspectes

/stats → statistiques

/secure-transactions → accès sécurisé



🔐 Sécurité API

Mise en place d'une clé API



&#x20;MODULE 6 : Qualité des données

Vérification des valeurs nulles

Détection d’anomalies (fraude)

Nettoyage en temps réel





&#x20;MODULE 7 : Tests

Tests unitaires avec pytest

Vérification logique métier

Validation des transformations

pytest



&#x20;MODULE 8 : Logging

Journalisation des traitements dans pipeline.log



Exemple :



2026-03-27 22:00:01 - INFO - Stocké : {...}





&#x20;Exécution du projet

1\. Lancer Docker

docker-compose up



2\. Lancer le producer

python producer/producer.py



3\. Lancer le consumer

python consumer/consumer.py



4\. Lancer l’API

python api/app.py



5\. Tester l’API



&#x20;http://127.0.0.1:5000



&#x20;Compétences démontrées

Architecture Data Engineering complète

Streaming temps réel avec Kafka

ETL dynamique en Python

Modélisation Data Warehouse

Création de datamarts métiers

Développement d’API REST

Gestion de la qualité des données

Sécurisation des accès

Tests et logging

Utilisation de Docker



Points forts du projet

✔️ Pipeline temps réel complet

✔️ Architecture proche des environnements bancaires

✔️ Gestion des données sensibles (fraude)

✔️ Automatisation du traitement

✔️ Exposition des données via API

✔️ Code structuré et modulaire



Perspectives d’amélioration

Intégration Apache Spark (Big Data)

Mise en place Airflow pour orchestration avancée

Authentification JWT pour API

Monitoring avancé (Prometheus/Grafana)





👤 Auteur



OUOBA Djandjoa

Ingénieur Statisticien Économiste | Data Engineer





