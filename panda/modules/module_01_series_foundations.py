"""
Pandas Practice Question Bank - MODULE 1: Series foundations and creation
Questions: 3 Easy + 3 Medium + 3 Hard  (Q1 Easy, Q2 Medium, Q3 Hard per level)
Dataset  : ipl_practice_dataset.csv
Run      : python module_01_series_foundations.py
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).resolve().parent
PLOT_DIR = BASE / "pandas_plots"
PLOT_DIR.mkdir(exist_ok=True)


def _find_csv(name="ipl_practice_dataset.csv"):
    for folder in [BASE, *BASE.parents]:
        candidate = folder / name
        if candidate.exists():
            return candidate
    raise FileNotFoundError(f"Could not find {name}")


CSV_PATH = _find_csv()
df = pd.read_csv(CSV_PATH)
pd.set_option("display.width", 120)


def banner(text):
    print("\n" + "=" * 78)
    print(text)
    print("=" * 78)


def save_plot(fig, name):
    fig.savefig(PLOT_DIR / name, bbox_inches="tight", dpi=100)
    plt.close(fig)
    print(f"[saved plot] {name}")


banner("MODULE 1 - Series foundations and creation")

# --- Q1 (Easy): Create a Series from [45, 72, 18, 91, 60] and print it. ------
s1 = pd.Series([45, 72, 18, 91, 60])
print("M1-Q1 Easy - basic Series:\n", s1, "\n")

# --- Q2 (Easy): Series from a dict of three IPL players and run totals. ------
players_dict = {"Virat Kohli": 741, "Rohit Sharma": 560, "Jos Buttler": 480}
s2 = pd.Series(players_dict)
print("M1-Q2 Easy - Series from dict:\n", s2, "\n")

# --- Q3 (Easy): Read CSV, create a Series from batsman_runs. ----------------
runs_series = df["batsman_runs"]
print("M1-Q3 Easy - Series from CSV column 'batsman_runs':")
print(runs_series.head(), "\n")

# --- Q1 (Medium): Player-wise total runs using groupby() + sum(). -----------
by_batter = df.groupby("batter")["batsman_runs"].sum()
print("M1-Q1 Medium - player-wise total runs:\n", by_batter.head(10), "\n")

# --- Q2 (Medium): Custom player-name index; access one player's score. ------
totals = df.groupby("batter")["batsman_runs"].sum()
best_player = totals.idxmax()
print("M1-Q2 Medium - top scorer:", best_player, "->", totals[best_player])
print("Access by label totals['Virat Kohli'] ->", totals.get("Virat Kohli"), "\n")

# --- Q3 (Medium): Set name = 'Player Runs'; show name, index, values. -------
player_runs = df.groupby("batter")["batsman_runs"].sum()
player_runs.name = "Player Runs"
print("M1-Q3 Medium - name :", player_runs.name)
print("M1-Q3 Medium - index:", list(player_runs.index)[:5], "...")
print("M1-Q3 Medium - values:", player_runs.values[:5], "...\n")

# --- Q1 (Hard): player totals, sort desc, filter above the mean. ------------
sorted_runs = player_runs.sort_values(ascending=False)
above_mean = sorted_runs[sorted_runs > sorted_runs.mean()]
print("M1-Q1 Hard - players above mean (top 5):\n", above_mean.head(), "\n")

# --- Q2 (Hard): one team, each batter's total, Series indexed by batter. ----
team = "RCB"
team_runs = (df[df["batting_team"] == team]
             .groupby("batter")["batsman_runs"].sum()
             .sort_values(ascending=False))
print(f"M1-Q2 Hard - {team} batter totals:\n", team_runs, "\n")

# --- Q3 (Hard): boundary runs (4s & 6s) by batter, find top batter. ---------
boundary_mask = df["batsman_runs"].isin([4, 6])
boundary_by_batter = (df[boundary_mask]
                      .groupby("batter")["batsman_runs"].sum()
                      .sort_values(ascending=False))
print("M1-Q3 Hard - boundary runs by batter (top 5):\n", boundary_by_batter.head())
print("Top boundary scorer:", boundary_by_batter.idxmax(), "\n")
