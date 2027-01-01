import sqlite3

def get_connection():
    conn = sqlite3.connect('movies.db')
    return conn

def init_db():
    conn = sqlite3.connect('movies.db')
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS movies  (
              id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
              title TEXT,
              year TEXT,
              watched BOOLEAN
              )
              """)
    conn.commit()
    conn.close()