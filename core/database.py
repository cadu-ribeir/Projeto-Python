import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return psycopg.connect(
        host=os.getenv("DBHOST"),
        port=os.getenv("DBPORT"),
        dbname=os.getenv("DBDATABASE"),
        user=os.getenv("DBUSER"),
        password=os.getenv("DBSENHA"),
        sslmode="require"
    )