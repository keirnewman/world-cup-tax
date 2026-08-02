import sqlite3
import matplotlib.pyplot as plt
from player import Player

conn = sqlite3.connect("world_cup_tax.db")

# Build one Player object per row in the players table
players = Player.load_all(conn)

# Each player builds their own stat comparison chart
for player in players:
    comparison_df = player.get_stat_comparison(conn)
    player.plot_stat_chart(comparison_df)

# --- Combined valuation chart (not tied to one player, so it stays a plain block) ---
stage_order = ["Winter Window 2026", "Pre WC 2026", "Post WC 2026"]

fig, ax = plt.subplots(figsize=(9, 6))
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

for player in players:
    val_df = player.get_valuation_history(conn)
    val_df["stage"] = range(len(val_df))
    val_df["stage"] = val_df["stage"].map(dict(enumerate(stage_order)))
    val_df = val_df.set_index("stage").reindex(stage_order)
    ax.plot(stage_order, val_df["market_value_eur"] / 1_000_000, marker="o", label=player.name)

ax.set_title("Market Value Over Time — All Players")
ax.set_ylabel("Market Value (€m)")
ax.legend()
plt.tight_layout()
plt.savefig("chart_all_valuations.png", dpi=150)
plt.close()
print("Saved chart_all_valuations.png ✅")

conn.close()
print("\nAll charts regenerated using the Player class ✅")