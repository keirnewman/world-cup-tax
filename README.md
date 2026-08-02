# World Cup Tax: How Do International Tournaments Distort Player Valuations?

A data project investigating whether strong individual performances at the 2026 FIFA World Cup led to market value increases that outpaced what those players' underlying club-season form would suggest — using SQL, Python, and object-oriented design.

## The Question

After every major international tournament, a handful of players see their transfer valuations spike dramatically based on a small sample of high-visibility games. The classic example is James Rodríguez, who moved to Real Madrid for €63m after the 2014 World Cup off the back of a single standout tournament.

This project doesn't attempt to *prove* that tournament hype "distorts" valuations in some provable causal sense — that would require a counterfactual we can't observe. Instead, it **quantifies the gap between a player's club-season output and their tournament output, and lays that alongside how their market valuation moved around the same period**, to see whether valuation shifts appear to track short-sample tournament form more than longer-sample club form.

## Players Studied

Five players were selected using three criteria: limited pre-tournament reputation, a statistical spike during the tournament relative to their own club-season role, and a visible market reaction (transfer speculation or a completed move) following the tournament.

| Player | Position | Club | Nationality |
|---|---|---|---|
| Ayyoub Bouaddi | Midfielder | Lille | Morocco |
| Johan Manzambi | Midfielder | Freiburg → Aston Villa | Switzerland |
| Julián Quiñones | Forward | Al-Qadsiah | Mexico |
| Zion Suzuki | Goalkeeper | Parma | Japan |
| Alex Freeman | Right-back | Villarreal | USA |

Each player was compared **against themselves** — their own club-season numbers vs. their own tournament numbers — deliberately avoiding cross-player or cross-position comparison, since different positions are not meaningfully comparable on the same stat set.

## Methodology

- **Database**: a normalized SQLite database with three tables — `players`, `player_stats`, and `valuations`. Stats are stored in a long/flexible format (one row per stat) rather than a wide table, since each player's five key stats are position-specific and don't share a common column structure.
- **Stat selection**: each player has five hand-picked, position-relevant stats (e.g. Progressive Passes/90 and Duel Win% for a defensive midfielder; PSxG +/- and Save% for a goalkeeper), normalized per-90 minutes wherever possible to control for the tournament's much smaller sample size relative to a full club season.
- **Comparison logic**: a SQL self-join matches each player's club-season stat row to their tournament stat row on the same stat name, computing the change between them — expressed as percentage-point difference for stats that are already percentages, and relative percent change otherwise.
- **Valuations**: sourced from Transfermarkt at three fixed points — Winter Window 2026, Pre-World Cup 2026, and Post-World Cup 2026 — to build a consistent timeline across all players despite each having slightly different actual snapshot dates.

## Tech Stack

- **SQL / SQLite** — schema design, normalization, self-joins
- **Python** — `pandas` for data handling, `matplotlib` for visualization, `soccerdata` for automated FBref data collection
- **OOP** — a `Player` class encapsulating each player's identity, database queries, and chart-building logic (see `player.py`)

## Visualizations

**Market value over time, all players:**

![Valuation timeline](chart_all_valuations.png)

**Club season vs. tournament, per player:**

![Bouaddi](chart_Ayyoub_Bouaddi_stats.png)
![Manzambi](chart_Johan_Manzambi_stats.png)
![Quinones](chart_Julian_Quinones_stats.png)
![Suzuki](chart_Zion_Suzuki_stats.png)
![Freeman](chart_Alex_Freeman_stats.png)

## Key Findings

*(To be filled in once the write-up is finalized — a short paragraph per player plus an overall takeaway.)*

## Limitations

- **Small sample**: five players, hand-selected — not a statistically representative sample, and not intended to support a formal statistical claim.
- **No causal proof**: this project shows correlation between tournament form and valuation movement, not causation. Valuation changes are also shaped by factors unrelated to the tournament — existing transfer speculation, bidding wars between clubs, contract length, agent activity, and league context.
- **Confounders not controlled for**: age, position-specific market dynamics, and prior visibility all affect valuation independently of tournament performance.
- **Data source limitations**: some advanced stats (e.g. duel win %, ball recoveries, cross-stop %) aren't available through automated APIs and were manually sourced from FBref; valuations are Transfermarkt estimates, not confirmed transfer fees, except where a completed transfer is explicitly noted.

## Running This Project

```bash
conda create -n worldcuptax python=3.11
conda activate worldcuptax
conda install pandas numpy matplotlib seaborn jupyter
pip install soccerdata streamlit

python build_database.py
python insert_players.py
python insert_valuations.py
python insert_player_stats.py
python visualize_players.py
```

## Author

Built by Keir Newman as a portfolio project applying SQL, Python, and OOP to football analytics/recruitment data.