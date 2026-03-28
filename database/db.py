import psycopg2

def get_connection():
    conn = psycopg2.connect(
        host="localhost",
        database="banque_stream",
        user="user",
        password="password",
        port=5432
    )
    return conn