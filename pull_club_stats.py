import soccerdata as sd

leagues_seasons = {
    "Bouaddi": ("FRA-Ligue 1", "2025-26"),
    "Manzambi": ("GER-Bundesliga", "2025-26"),
    "Suzuki": ("ITA-Serie A", "2025-26"),
    "Freeman": ("ESP-La Liga", "2025-26"),
}

targets = {
    "Bouaddi": "Ayyoub Bouaddi",
    "Manzambi": "Johan Manzambi",
    "Suzuki": "Zion Suzuki",
    "Freeman": "Alex Freeman",
}

stat_types = ["standard", "shooting", "keeper", "playing_time", "misc"]

for key, (league, season) in leagues_seasons.items():
    print(f"\n{'='*20} {key} — {league} {season} {'='*20}")
    fbref = sd.FBref(leagues=league, seasons=season)
    for stat_type in stat_types:
        try:
            df = fbref.read_player_season_stats(stat_type=stat_type)
            player_row = df[df.index.get_level_values("player") == targets[key]]
            if not player_row.empty:
                print(f"\n--- {stat_type} ---")
                print(player_row.T)
        except Exception as e:
            print(f"  ({stat_type} not available or error: {e})")