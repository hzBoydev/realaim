import sqlite3
from datetime import datetime
from typing import List, Tuple

class Database:
    def __init__(self, db_name: str = "realaim_leaderboard.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self) -> None:
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS leaderboard (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                score INTEGER,
                accuracy REAL,
                max_combo INTEGER,
                avg_reaction_ms INTEGER,
                date_played TEXT
            )
        ''')
        self.conn.commit()

    def insert_score(self, name: str, score: int, accuracy: float, max_combo: int, avg_reaction_ms: int) -> None:
        date_str = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.cursor.execute('''
            INSERT INTO leaderboard (name, score, accuracy, max_combo, avg_reaction_ms, date_played)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (name, score, accuracy, max_combo, avg_reaction_ms, date_str))
        self.conn.commit()

    def get_top_scores(self, limit: int = 5) -> List[Tuple]:
        self.cursor.execute('''
            SELECT name, score, accuracy, max_combo, avg_reaction_ms, date_played 
            FROM leaderboard 
            ORDER BY score DESC 
            LIMIT ?
        ''', (limit,))
        return self.cursor.fetchall()

    def close(self) -> None:
        self.conn.close()