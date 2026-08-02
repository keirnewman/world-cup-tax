import sqlite3

conn = sqlite3.connect("world_cup_tax.db")
cursor = conn.cursor()

# Look up player_id for each player
cursor.execute("SELECT player_id, name FROM players")
player_ids = {name: pid for pid, name in cursor.fetchall()}

valuations = [
    # Bouaddi
    (player_ids["Ayyoub Bouaddi"], "2025-12-15", 40_000_000, "Pre-tournament (Dec)"),
    (player_ids["Ayyoub Bouaddi"], "2026-06-01", 50_000_000, "Pre-tournament (just before WC)"),
    (player_ids["Ayyoub Bouaddi"], "2026-07-22", 80_000_000, "Post-tournament"),

    # Manzambi
    (player_ids["Johan Manzambi"], "2025-12-19", 30_000_000, "Pre-tournament (Dec)"),
    (player_ids["Johan Manzambi"], "2026-05-27", 50_000_000, "Pre-tournament (just before WC)"),
    (player_ids["Johan Manzambi"], "2026-07-22", 65_000_000, "Post-tournament (Transfermarkt figure; confirmed Aston Villa fee reported ~£50m+/€63-70m)"),

    # Quiñones
    (player_ids["Julián Quiñones"], "2025-12-18", 12_000_000, "Pre-tournament (Dec)"),
    (player_ids["Julián Quiñones"], "2026-06-04", 14_000_000, "Pre-tournament (just before WC)"),
    # No confirmed post-tournament figure yet - deliberately left out

    # Suzuki
    (player_ids["Zion Suzuki"], "2025-12-23", 20_000_000, "Pre-tournament (Dec)"),
    (player_ids["Zion Suzuki"], "2026-05-29", 20_000_000, "Pre-tournament (just before WC)"),
    (player_ids["Zion Suzuki"], "2026-07-22", 30_000_000, "Post-tournament"),

    # Freeman
    (player_ids["Alex Freeman"], "2025-12-11", 3_500_000, "Pre-tournament (Dec), still at Orlando City"),
    (player_ids["Alex Freeman"], "2026-06-05", 3_500_000, "Pre-tournament (just before WC), after Villarreal transfer"),
    (player_ids["Alex Freeman"], "2026-07-22", 10_000_000, "Post-tournament"),
]

cursor.executemany(
    "INSERT INTO valuations (player_id, date_recorded, market_value_eur, note) VALUES (?, ?, ?, ?)",
    valuations
)

conn.commit()
conn.close()

print("Valuations inserted successfully ✅")