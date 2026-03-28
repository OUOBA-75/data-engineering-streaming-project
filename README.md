\#  Plateforme Temps Réel de Traitement des Transactions Bancaires



\*\*Streaming Data Engineering Project (Kafka + PostgreSQL + API + Data Warehouse)\*\*



\---



\##  Objectif du projet



Ce projet consiste à concevoir et implémenter une \*\*architecture complète de Data Engineering en temps réel\*\*, simulant un système bancaire capable de :



\* Recevoir des transactions en continu (streaming)

\* Transformer les données en temps réel

\* Stocker les données dans une base PostgreSQL

\* Construire un Data Warehouse optimisé

\* Créer des datamarts métiers (finance, risque)

\* Exposer les données via une API REST sécurisée

\* Assurer la qualité des données et les tests

\* Mettre en place un système de logging



\---



\##  Architecture globale



```

SOURCE (simulateur transactions)

&#x20;       ↓

KAFKA (Streaming temps réel)

&#x20;       ↓

CONSUMER Python (ETL temps réel)

&#x20;       ↓

POSTGRESQL (Stockage)

&#x20;       ↓

DATA WAREHOUSE

&#x20;       ↓

DATAMARTS (Finance / Risque)

&#x20;       ↓

API REST (Flask)

&#x20;       ↓

UTILISATEURS / BI

```



\---



\##  Structure du projet



```

data\_engineering\_project2/

│

├── producer/          # Génération temps réel (Kafka)

├── consumer/          # ETL + insertion PostgreSQL

├── database/          # Connexion DB

├── api/               # API REST

├── sql/               # Data Warehouse \& Datamarts

├── tests/             # Tests unitaires

├── docker/            # Kafka + PostgreSQL

├── logs/              # Logs pipeline

└── README.md

```



\---



\##  Technologies utilisées



\* Python (Kafka, ETL, API)

\* Apache Kafka (Streaming)

\* PostgreSQL (Stockage \& Data Warehouse)

\* Docker (Orchestration)

\* Flask (API REST)

\* Pytest (Tests)

\* Logging



\---



\##  Modules du projet



\### 1. Streaming (Kafka Producer)



\* Simulation de transactions en temps réel

\* Envoi continu vers Kafka



\### 2. Consumer + ETL temps réel



\* Lecture depuis Kafka

\* Transformation métier :



&#x20; \* type\_flux (crédit/débit)

&#x20; \* détection fraude (> 4000)

\* Validation des données



\### 3. Stockage PostgreSQL



\* Insertion automatique dans `transactions\_stream`

\* Persistance des données transformées



\### 4. Data Warehouse \& Datamarts



\* Table : `dw\_transactions`

\* Ajout dimensions temporelles (date, mois, année)



\*\*Datamart Finance :\*\*



```sql

SELECT date, COUNT(\*), SUM(montant), AVG(montant)

FROM dw\_transactions

GROUP BY date;

```



\*\*Datamart Risque :\*\*



```sql

SELECT \*

FROM dw\_transactions

WHERE fraude = TRUE;

```



\* Optimisation avec index (compte\_id, date)



\### 5. API REST



\* `/transactions`

\* `/fraude`

\* `/stats`

\* `/secure-transactions`



\### 6. Qualité des données



\* Vérification valeurs nulles

\* Détection anomalies



\### 7. Tests



\* Tests unitaires avec pytest



\### 8. Logging



\* Suivi des traitements dans `pipeline.log`



\---



\##  Exécution du projet



```bash

docker-compose up

python producer/producer.py

python consumer/consumer.py

python api/app.py

```



&#x20;API disponible sur : http://127.0.0.1:5000



\---



\##  Compétences démontrées



\* Data Engineering temps réel

\* Streaming avec Kafka

\* ETL dynamique Python

\* Data Warehouse \& Datamarts

\* API REST

\* Qualité des données

\* Docker \& architecture distribuée



\---



\##  Points forts



\* Pipeline temps réel complet

\* Architecture proche des systèmes bancaires

\* Détection de fraude

\* Automatisation et modularité



\---



\##  Perspectives



\* Apache Spark (Big Data)

\* Airflow (orchestration)

\* Authentification JWT

\* Monitoring (Prometheus / Grafana)



\---



\## 👤 Auteur



OUOBA Djandjoa

Ingénieur Statisticien Économiste | Data Scientist | Data Engineer | Big Data





