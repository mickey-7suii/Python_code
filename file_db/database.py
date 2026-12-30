import sqlite3
conn = sqlite3.connect("student.db")
cursor=conn.cursor()
cursor.execute(
"""CREATE table users(
id INTEGER PRIMARY KEY,
name TEXT NOT NULL
)
"""
)
conn.commit()
conn.close()
