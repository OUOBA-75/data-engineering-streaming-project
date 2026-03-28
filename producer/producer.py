from kafka import KafkaProducer
import json
import time
import random

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

print("🚀 Envoi des transactions en temps réel...")

while True:
    transaction = {
        "compte_id": random.randint(1, 1000),
        "montant": round(random.uniform(-5000, 5000), 2),
        "type": random.choice(["depot", "retrait"])
    }

    producer.send("transactions", transaction)
    print("Envoyé :", transaction)

    time.sleep(1)