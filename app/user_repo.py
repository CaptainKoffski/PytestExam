# app/user_repo.py

class UserRepo:

    def __init__(self, conn):
        self.conn = conn

    def create_schema(self):
        cursor = self.conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE
            )
            """
        )
        self.conn.commit()

    def create_user(self, name: str):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO users (name) VALUES (?)",
            (name,)
        )
        self.conn.commit()

    def get_user_by_name(self, name: str):
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT id, name FROM users WHERE name = ?",
            (name,)
        )
        row = cursor.fetchone()
        if row is None:
            return None
        return {"id": row[0], "name": row[1]}

    def list_users(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, name FROM users ORDER BY id")
        return [{"id": row[0], "name": row[1]} for row in cursor.fetchall()]
