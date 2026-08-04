import psycopg2
from config.config import DB_CONFIG


def get_connection():
    connection=psycopg2.connect(**DB_CONFIG)
    return connection