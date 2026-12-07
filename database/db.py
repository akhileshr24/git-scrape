
import sqlite3


def get_connection():
    conn = sqlite3.connect("github.db")
    conn.row_factory = sqlite3.Row
    return conn


def create_table():

    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS repositories (
            repo_id INTEGER PRIMARY KEY,
            repo_name TEXT NOT NULL,
            owner TEXT,
            description TEXT,
            language TEXT,
            stars INTEGER,
            forks INTEGER,
            repo_url TEXT,
            search_topic TEXT
        )
    """)

    conn.commit()
    conn.close()
