import soccerdata as sd

# Ligue 1, current season, for Bouaddi
fbref = sd.FBref(leagues="FRA-Ligue 1", seasons="2025-26")

# Pull "standard" stats (minutes, goals, assists, etc.) for all players in the league
standard_stats = fbref.read_player_season_stats(stat_type="standard")

print(standard_stats.head())
print("\nColumns available:", standard_stats.columns.tolist())