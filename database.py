import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

conn = psycopg2.connect(os.getenv("DATABASE_URL"))
conn.autocommit = True

def create_tables():
    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id SERIAL PRIMARY KEY,
                user_id BIGINT,
                role VARCHAR(20),
                content TEXT,
                created_at TIMESTAMP DEFAULT NOW()
            );
        """)

def save_message(user_id, role, content):
    with conn.cursor() as cur:
        cur.execute(
            """
            INSERT INTO messages (user_id, role, content)
            VALUES (%s, %s, %s)
            """,
            (user_id, role, content)
        )

def get_message(user_id, limit=10):
    with conn.cursor() as cur:
        cur.execute(
            """
            SELECT role, content
            FROM messages 
            WHERE user_id = %s
            ORDER BY created_at DESC
            LIMIT %s 
            """,
            (user_id, limit)
        )

        messages = cur.fetchall()

    messages.reverse()

    return messages 
