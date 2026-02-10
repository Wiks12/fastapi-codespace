import psycopg2

def get_db_connection():
    return psycopg2.connect(
        host="ep-little-sun-ajc1c1to-pooler.c-3.us-east-2.aws.neon.tech",
        port="5432",
        user="neondb_owner",
        password="npg_z02ImrLUhfEi",
        dbname="neondb"
    )