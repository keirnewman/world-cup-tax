CREATE TABLE players (
    player_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    position TEXT,
    nationality TEXT,
    club TEXT,
    birth_date DATE
);

CREATE TABLE player_stats (
    stat_id INTEGER PRIMARY KEY,
    player_id INTEGER,
    context TEXT,           -- 'club_season' or 'tournament'
    period_label TEXT,      -- e.g. '2025-26' or 'World Cup 2026'
    stat_name TEXT,         -- e.g. 'goals', 'save_percentage'
    stat_value REAL,
    FOREIGN KEY (player_id) REFERENCES players(player_id)
);

CREATE TABLE valuations (
    valuation_id INTEGER PRIMARY KEY,
    player_id INTEGER,
    date_recorded DATE,
    market_value_eur INTEGER,
    note TEXT,
    FOREIGN KEY (player_id) REFERENCES players(player_id)
);
