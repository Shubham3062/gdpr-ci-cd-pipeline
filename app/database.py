import psycopg2
import os

DB_HOST = os.getenv("DB_HOST", "host.docker.internal")
DB_NAME = "gdpr_db"
DB_USER = "postgres"
DB_PASSWORD = "SuperSecret123"

def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )
