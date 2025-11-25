# tests/test_user_repo.py
import sqlite3
from app.user_repo import UserRepo

def test_create_user():
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)")
    repo = UserRepo(conn)

    repo.create_user("Alice")
    assert repo.get_user_by_name("Alice") is not None

    conn.close()

def test_create_two_users():
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)")
    repo = UserRepo(conn)

    repo.create_user("Alice")
    repo.create_user("Bob")
    assert repo.get_user_by_name("Bob") is not None

    conn.close()
