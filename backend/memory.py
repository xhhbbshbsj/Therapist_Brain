import sqlite3
from datetime import datetime
import os

DB_FILE = "therapist_memory.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS interactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            emotion TEXT,
            ai_response TEXT
        )
    ''')
    conn.commit()
    conn.close()

def log_interaction(emotion: str, ai_response: str):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute(
        "INSERT INTO interactions (timestamp, emotion, ai_response) VALUES (?, ?, ?)",
        (timestamp, emotion, ai_response)
    )
    conn.commit()
    conn.close()

def get_history():
    """Retrieves the last 10 session records for the dashboard."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT timestamp, emotion, ai_response FROM interactions ORDER BY id DESC LIMIT 10"
    )
    rows = cursor.fetchall()
    conn.close()
    
    # Convert list of tuples to list of dictionaries for clean JSON response
    return [
        {"timestamp": row[0], "emotion": row[1], "ai_response": row[2]} 
        for row in rows
    ]

init_db()