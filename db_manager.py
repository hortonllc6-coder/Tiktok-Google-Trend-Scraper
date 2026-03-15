import sqlite3

class DBManager:
    def __init__(self, db_name):
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS trends (
            id INTEGER PRIMARY KEY,
            trend_name TEXT NOT NULL,
            trend_value INTEGER NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )' )
        self.connection.commit()

    def insert_trend(self, trend_name, trend_value):
        self.cursor.execute('''INSERT INTO trends (trend_name, trend_value)
                              VALUES (?, ?)''', (trend_name, trend_value))
        self.connection.commit()

    def fetch_trends(self):
        self.cursor.execute('SELECT * FROM trends')
        return self.cursor.fetchall()

    def close(self):
        self.connection.close()