import sqlite3

conn = sqlite3.connect("world_cup_tax.db")
cursor = conn.cursor()

players = [
    ("Ayyoub Bouaddi", "Midfielder", "Morocco", "Lille", "2007-10-02"),
    ("Julián Quiñones", "Forward", "Mexico", "Al-Qadsiah", "1997-03-24"),
    ("Johan Manzambi", "Midfielder", "Switzerland", "Freiburg", "2005-10-14"),
    ("Zion Suzuki", "Goalkeeper", "Japan", "Parma", "2002-08-21"),
    ("Alex Freeman", "Right-back", "USA", "Villarreal", "2004-08-09"),
]

cursor.executemany(
    "INSERT INTO players (name, position, nationality, club, birth_date) VALUES (?, ?, ?, ?, ?)",
    players
)

conn.commit()
conn.close()

print("Players inserted successfully ✅")