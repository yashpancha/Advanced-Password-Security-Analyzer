
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("history.db")


def create_table():
    connection = sqlite3.connect(DB_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS analysis_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            score INTEGER,
            strength TEXT,
            risk_level TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_analysis(score, strength, risk_level):
    connection = sqlite3.connect(DB_PATH)

    connection.execute(
        """
        INSERT INTO analysis_history (score, strength, risk_level)
        VALUES (?, ?, ?)
        """,
        (score, strength, risk_level)
    )

    connection.commit()
    connection.close()


def get_history():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    rows = connection.execute(
        "SELECT * FROM analysis_history ORDER BY id DESC"
    ).fetchall()

    connection.close()
    return rows
