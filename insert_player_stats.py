import sqlite3

conn = sqlite3.connect("world_cup_tax.db")
cursor = conn.cursor()

cursor.execute("SELECT player_id, name FROM players")
player_ids = {name: pid for pid, name in cursor.fetchall()}

# Each tuple: (player_name, context, period_label, stat_name, stat_value)
stats = [
    # --- Bouaddi ---
    ("Ayyoub Bouaddi", "club_season", "Ligue 1 2025-26", "ball_regains_per90", 4.31),
    ("Ayyoub Bouaddi", "club_season", "Ligue 1 2025-26", "duel_win_pct", 89.3),
    ("Ayyoub Bouaddi", "club_season", "Ligue 1 2025-26", "passes_attempted_per90", 40.5),
    ("Ayyoub Bouaddi", "club_season", "Ligue 1 2025-26", "pass_completion_pct", 88.9),
    ("Ayyoub Bouaddi", "club_season", "Ligue 1 2025-26", "progressive_passes_per90", 6.50),

    ("Ayyoub Bouaddi", "tournament", "World Cup 2026", "ball_regains_per90", 5.45),
    ("Ayyoub Bouaddi", "tournament", "World Cup 2026", "duel_win_pct", 60.0),
    ("Ayyoub Bouaddi", "tournament", "World Cup 2026", "passes_attempted_per90", 57.0),
    ("Ayyoub Bouaddi", "tournament", "World Cup 2026", "pass_completion_pct", 91.4),
    ("Ayyoub Bouaddi", "tournament", "World Cup 2026", "progressive_passes_per90", 7.80),

    # --- Suzuki ---
    ("Zion Suzuki", "club_season", "Serie A 2025-26", "psxg_plusminus_per90", 0.08),
    ("Zion Suzuki", "club_season", "Serie A 2025-26", "save_pct", 69.9),
    ("Zion Suzuki", "club_season", "Serie A 2025-26", "ball_recoveries_per90", 1.60),
    ("Zion Suzuki", "club_season", "Serie A 2025-26", "crosses_stopped_pct", 8.2),
    ("Zion Suzuki", "club_season", "Serie A 2025-26", "long_pass_completion_pct", 30.5),

    ("Zion Suzuki", "tournament", "World Cup 2026", "psxg_plusminus_per90", 0.22),
    ("Zion Suzuki", "tournament", "World Cup 2026", "save_pct", 70.6),
    ("Zion Suzuki", "tournament", "World Cup 2026", "ball_recoveries_per90", 7.00),
    ("Zion Suzuki", "tournament", "World Cup 2026", "crosses_stopped_pct", 11.4),
    ("Zion Suzuki", "tournament", "World Cup 2026", "long_pass_completion_pct", 27.0),

    # --- Quiñones ---
    ("Julián Quiñones", "club_season", "Saudi Pro League 2025-26", "npxg_per90", 0.94),
    ("Julián Quiñones", "club_season", "Saudi Pro League 2025-26", "goals_per_shot", 0.42),
    ("Julián Quiñones", "club_season", "Saudi Pro League 2025-26", "touches_opp_box_per90", 7.10),
    ("Julián Quiñones", "club_season", "Saudi Pro League 2025-26", "sca_per90", 3.20),
    ("Julián Quiñones", "club_season", "Saudi Pro League 2025-26", "progressive_carries_per90", 4.80),

    ("Julián Quiñones", "tournament", "World Cup 2026", "npxg_per90", 0.82),
    ("Julián Quiñones", "tournament", "World Cup 2026", "goals_per_shot", 0.36),
    ("Julián Quiñones", "tournament", "World Cup 2026", "touches_opp_box_per90", 5.80),
    ("Julián Quiñones", "tournament", "World Cup 2026", "sca_per90", 4.35),
    ("Julián Quiñones", "tournament", "World Cup 2026", "progressive_carries_per90", 5.43),

    # --- Freeman ---
    ("Alex Freeman", "club_season", "La Liga 2025-26", "tackle_success_pct", 62.5),
    ("Alex Freeman", "club_season", "La Liga 2025-26", "clearances_per90", 4.71),
    ("Alex Freeman", "club_season", "La Liga 2025-26", "progressive_carries_per90", 2.10),
    ("Alex Freeman", "club_season", "La Liga 2025-26", "pass_completion_pct", 89.2),
    ("Alex Freeman", "club_season", "La Liga 2025-26", "xa_per90", 0.08),

    ("Alex Freeman", "tournament", "World Cup 2026", "tackle_success_pct", 90.0),
    ("Alex Freeman", "tournament", "World Cup 2026", "clearances_per90", 4.81),
    ("Alex Freeman", "tournament", "World Cup 2026", "progressive_carries_per90", 3.40),
    ("Alex Freeman", "tournament", "World Cup 2026", "pass_completion_pct", 92.5),
    ("Alex Freeman", "tournament", "World Cup 2026", "xa_per90", 0.24),

    # --- Manzambi ---
    ("Johan Manzambi", "club_season", "Bundesliga 2025-26", "xg_per90", 0.38),
    ("Johan Manzambi", "club_season", "Bundesliga 2025-26", "touches_opp_box_per90", 2.11),
    ("Johan Manzambi", "club_season", "Bundesliga 2025-26", "progressive_passes_received_per90", 2.60),
    ("Johan Manzambi", "club_season", "Bundesliga 2025-26", "successful_dribbles_per90", 0.68),
    ("Johan Manzambi", "club_season", "Bundesliga 2025-26", "sca_per90", 1.84),

    ("Johan Manzambi", "tournament", "World Cup 2026", "xg_per90", 0.74),
    ("Johan Manzambi", "tournament", "World Cup 2026", "touches_opp_box_per90", 4.20),
    ("Johan Manzambi", "tournament", "World Cup 2026", "progressive_passes_received_per90", 3.80),
    ("Johan Manzambi", "tournament", "World Cup 2026", "successful_dribbles_per90", 1.20),
    ("Johan Manzambi", "tournament", "World Cup 2026", "sca_per90", 2.68),
]

rows = [(player_ids[name], context, period, stat, value) for name, context, period, stat, value in stats]

cursor.executemany(
    "INSERT INTO player_stats (player_id, context, period_label, stat_name, stat_value) VALUES (?, ?, ?, ?, ?)",
    rows
)

conn.commit()
conn.close()

print(f"Inserted {len(rows)} player stats successfully ✅")