import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from kafka import KafkaConsumer
import json
from database.db import get_connection

print("⏳ Connexion Kafka...")

consumer = KafkaConsumer(
    'transactions',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

print("🚀 Consumer actif...")

# Connexion PostgreSQL
conn = get_connection()
cursor = conn.cursor()

for message in consumer:
    data = message.value

    # =========================
    # QUALITÉ DES DONNÉES
    # =========================
    if data["montant"] is None:
        continue

    # =========================
    # TRANSFORMATION
    # =========================
    if data["type"] == "depot":
        data["type_flux"] = "credit"
    else:
        data["type_flux"] = "debit"

    data["fraude"] = True if abs(data["montant"]) > 4000 else False

    # =========================

    # =========================
# QUALITÉ DES DONNÉES
# =========================

# Valeur manquante
if data.get("montant") is None:
    continue

# Type incorrect
if not isinstance(data["montant"], (int, float)):
    continue

# Montant aberrant (ex: > 1 million)
if abs(data["montant"]) > 1000000:
    continue
    # INSERTION DANS POSTGRESQL
    # =========================
    cursor.execute("""
        INSERT INTO transactions_stream 
        (compte_id, montant, type, type_flux, fraude)
        VALUES (%s, %s, %s, %s, %s)
    """, (
        data["compte_id"],
        data["montant"],
        data["type"],
        data["type_flux"],
        data["fraude"]
    ))

    conn.commit()

    print("💾 Stocké :", data)