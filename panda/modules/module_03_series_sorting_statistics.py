"""
Pandas Practice Question Bank - MODULE 3: Series sorting and statistics
Questions: 3 Easy + 3 Medium + 3 Hard
Dataset  : ipl_practice_dataset.csv
Run      : python module_03_series_sorting_statistics.py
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


banner("MODULE 3 - Series sorting and statistics")

sr = df["batsman_runs"]
player_runs = df.groupby("batter")["batsman_runs"].sum()

# --- Q1 (Easy): sum, mean, min, max of batsman_runs. ------------------------
print("M3-Q1 Easy - sum :", sr.sum())
print("M3-Q1 Easy - mean:", round(sr.mean(), 2))
print("M3-Q1 Easy - min :", sr.min())
print("M3-Q1 Easy - max :", sr.max(), "\n")

# --- Q2 (Easy): sort a runs Series highest -> lowest. -----------------------
print("M3-Q2 Easy - descending sort (top 5):\n",
      sr.sort_values(ascending=False).head(), "\n")

# --- Q3 (Easy): sort a custom-index Series using sort_index(). -------------
custom = pd.Series([3, 1, 2], index=["c", "a", "b"])
print("M3-Q3 Easy - sort_index():\n", custom.sort_index(), "\n")

# --- Q1 (Medium): mean, median, mode and why they differ. -------------------
print("M3-Q1 Medium - mean  :", round(sr.mean(), 2))
print("M3-Q1 Medium - median:", sr.median())
print("M3-Q1 Medium - mode  :", sr.mode().tolist(), "(most common run values)")
print("-> They differ because run distribution is skewed: many low values")
print("   (0s and 1s) pull the mean down while the median/mode stay near 1.\n")

# --- Q2 (Medium): count() vs size() with missing values. --------------------
s_missing = pd.Series([10, 20, np.nan, 40, 50])
print("M3-Q2 Medium - s_missing.size :", s_missing.size)
print("M3-Q2 Medium - s_missing.count:", s_missing.count())
print("-> size = total length; count = non-NaN entries.\n")

# --- Q3 (Medium): value_counts().sort_index() to order run frequencies. -----
print("M3-Q3 Medium - run frequency ordered by run value:\n",
      sr.value_counts().sort_index(), "\n")

# --- Q1 (Hard): per batter total, mean delivery runs and max delivery runs. -
agg = df.groupby("batter")["batsman_runs"].agg(["sum", "mean", "max"])
print("M3-Q1 Hard - batter level sum/mean/max (first 5):\n", agg.head(), "\n")

# --- Q2 (Hard): batters above the 75th percentile of player-wise totals. ----
p75 = player_runs.quantile(0.75)
print("M3-Q2 Hard - 75th percentile of totals:", round(p75, 1))
print("Batters above it:\n", player_runs[player_runs > p75].sort_values(ascending=False), "\n")

# --- Q3 (Hard): describe() for batsman_runs vs total_runs (extras). ---------
print("M3-Q3 Hard - describe(batsman_runs):\n", df["batsman_runs"].describe())
print("\nM3-Q3 Hard - describe(total_runs):\n", df["total_runs"].describe())
print("-> total_runs mean > batsman_runs mean because total_runs includes")
print("   extras (wides, no-balls, byes, leg-byes) added to batter runs.\n")
