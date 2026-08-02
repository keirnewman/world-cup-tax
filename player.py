import re
import pandas as pd
import matplotlib.pyplot as plt


class Player:
    """
    Represents a single player, bundling their identity (player_id, name)
    together with the behaviour needed to fetch their stats/valuations
    from the database and turn that data into charts.

    This is encapsulation: instead of passing player_id and name around
    separately between unrelated functions, they live together on one
    object, along with the methods that act on them.
    """

    def __init__(self, player_id, name):
        # 'self' means "this specific Player object". Every Player instance
        # gets its own player_id and name stored on it via self.
        self.player_id = player_id
        self.name = name

    @classmethod
    def load_all(cls, conn):
        """
        A classmethod acts as an alternate constructor - a custom recipe
        for building objects. This one queries the players table and
        returns a list of Player objects, one per row, so you don't have
        to manually create each Player by hand.
        """
        cursor = conn.cursor()
        cursor.execute("SELECT player_id, name FROM players")
        return [cls(player_id, name) for player_id, name in cursor.fetchall()]

    def get_stat_comparison(self, conn):
        """
        Returns a DataFrame comparing this player's club season stats
        to their tournament stats. Same SQL logic as before, but now
        it's a method that already knows which player it belongs to
        (via self.player_id), instead of needing to be run separately
        for each player by hand.
        """
        query = """
        SELECT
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
        WHERE club.context = 'club_season'
            AND tourn.context = 'tournament'
            AND club.player_id = ?
        ORDER BY club.stat_name;
        """
        return pd.read_sql_query(query, conn, params=(self.player_id,))

    def get_valuation_history(self, conn):
        """Returns this player's valuation timeline, oldest first."""
        query = """
        SELECT date_recorded, market_value_eur
        FROM valuations
        WHERE player_id = ?
        ORDER BY date_recorded;
        """
        return pd.read_sql_query(query, conn, params=(self.player_id,))

    @staticmethod
    def _format_label(period_label):
        """
        A staticmethod is a helper that belongs to the class conceptually,
        but doesn't need 'self' - it doesn't use any player-specific data,
        it just transforms whatever text is passed in.
        """
        period_label = period_label.replace("World Cup 2026", "WC 2026")
        period_label = re.sub(r"20(\d\d)-(\d\d)", r"\1/\2", period_label)
        return period_label

    def _safe_filename(self):
        """Turns this player's name into a filename-safe string."""
        return self.name.replace(" ", "_").replace("í", "i").replace("ñ", "n")

    def plot_stat_chart(self, comparison_df):
        """
        Builds and saves this player's 5-panel stat comparison chart.
        Takes the already-computed DataFrame rather than recalculating it -
        keeping 'fetch the data' and 'draw the chart' as separate jobs.
        """
        n_stats = len(comparison_df)
        fig, axes = plt.subplots(1, n_stats, figsize=(4 * n_stats, 4.5))

        for i, row in comparison_df.iterrows():
            ax = axes[i]
            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)
            club_label = self._format_label(row["club_period"])
            wc_label = self._format_label(row["tournament_period"])

            y_pos = [0, 0.12]
            ax.barh(y_pos, [row["club_value"], row["tournament_value"]],
                    color=["#2ca02c", "#1f77b4"], height=0.1)
            ax.set_yticks(y_pos)
            ax.set_yticklabels([club_label, wc_label])
            ax.set_title(row["stat_name"], fontsize=10)

            for y, val in zip(y_pos, [row["club_value"], row["tournament_value"]]):
                ax.text(val, y, f" {val}", va="center", ha="left", fontsize=9)

        fig.suptitle(f"{self.name} — Club Season vs. Tournament (raw values)", fontsize=13)
        plt.tight_layout()
        filename = f"chart_{self._safe_filename()}_stats.png"
        plt.savefig(filename, dpi=150)
        plt.close()
        print(f"Saved {filename} ✅")