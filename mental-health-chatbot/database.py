"""
Data Storage Module
SQLite for conversation history
"""

import sqlite3
from datetime import datetime
from contextlib import contextmanager

DB_PATH = "chat_history.db"


@contextmanager
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db():
    """Create tables if they don't exist."""
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                role TEXT NOT NULL,
                message TEXT NOT NULL,
                emotion TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_message(session_id: str, role: str, message: str, emotion: str = None):
    """Save a single message to conversation history."""
    with get_db() as conn:
        conn.execute(
            "INSERT INTO conversations (session_id, role, message, emotion) VALUES (?, ?, ?, ?)",
            (session_id, role, message, emotion)
        )


def get_conversation_history(session_id: str, limit: int = 50):
    """Get recent messages for a session."""
    with get_db() as conn:
        cursor = conn.execute(
            """SELECT role, message, emotion, created_at 
               FROM conversations 
               WHERE session_id = ? 
               ORDER BY created_at DESC 
               LIMIT ?""",
            (session_id, limit)
        )
        rows = cursor.fetchall()
    return [dict(row) for row in reversed(rows)]
