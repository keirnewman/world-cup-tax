import sqlite3
import pandas as pd

conn = sqlite3.connect("world_cup_tax.db")

query = """
SELECT
    p.name,
    club.stat_name,
    club.stat_value AS club_value,
    tourn.stat_value AS tournament_value,
    club.period_label AS club_period,
    tourn.period_label AS tournament_period,
    CASE
        WHEN club.stat_name LIKE '%_pct'
            THEN ROUND(tourn.stat_value - club.stat_value, 1)
        ELSE ROUND(((tourn.stat_value - club.stat_value) / club.stat_value) * 100, 1)
    END AS change_value,
    CASE
        WHEN club.stat_name LIKE '%_pct'
            THEN 'percentage points'
        ELSE 'percent change'
    END AS change_type
FROM player_stats club
JOIN player_stats tourn
    ON club.player_id = tourn.player_id
    AND club.stat_name = tourn.stat_name
JOIN players p
    ON p.player_id = club.player_id
WHERE club.context = 'club_season'
    AND tourn.context = 'tournament'
ORDER BY p.name, club.stat_name;
"""

df = pd.read_sql_query(query, conn)
conn.close()

pd.set_option("display.max_rows", None)
pd.set_option("display.width", 120)
print(df)

# Save to a CSV too, so we have a clean copy to reference/chart from
df.to_csv("stat_comparison.csv", index=False)
print("\nSaved to stat_comparison.csv ✅")