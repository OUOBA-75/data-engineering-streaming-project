from flask import Flask, jsonify
import psycopg2

app = Flask(__name__)

def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="banque_stream",
        user="user",
        password="password",
        port=5432
    )

# =========================
# 1. Transactions récentes
# =========================
@app.route("/transactions/recent")
def recent_transactions():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM dw_transactions
        ORDER BY timestamp DESC
        LIMIT 10
    """)

    rows = cursor.fetchall()
    conn.close()

    return jsonify(rows)

# =========================
# 2. Fraude
# =========================
@app.route("/fraude")
def fraude():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM datamart_risque
        LIMIT 10
    """)

    rows = cursor.fetchall()
    conn.close()

    return jsonify(rows)

# =========================
# 3. Statistiques
# =========================
@app.route("/stats")
def stats():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM datamart_finance
    """)

    rows = cursor.fetchall()
    conn.close()

    return jsonify(rows)

# =========================
# HOME
# =========================
@app.route("/")
def home():
    return "API Data Engineering opérationnelle 🚀"

if __name__ == "__main__":
    app.run(debug=True)