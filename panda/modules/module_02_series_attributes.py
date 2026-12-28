"""
Pandas Practice Question Bank - MODULE 2: Series attributes and inspection
Questions: 3 Easy + 3 Medium + 3 Hard
Dataset  : ipl_practice_dataset.csv
Run      : python module_02_series_attributes.py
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


banner("MODULE 2 - Series attributes and inspection")

sr = df["batsman_runs"]

# --- Q1 (Easy): size, dtype, index, values, name for batsman_runs. ----------
print("M2-Q1 Easy - size :", sr.size)
print("M2-Q1 Easy - dtype:", sr.dtype)
print("M2-Q1 Easy - index:", sr.index[:5].tolist(), "...")
print("M2-Q1 Easy - values:", sr.values[:5], "...")
print("M2-Q1 Easy - name :", sr.name, "\n")

# --- Q2 (Easy): first five and last five values. ----------------------------
print("M2-Q2 Easy - head(5):", sr.head().tolist())
print("M2-Q2 Easy - tail(5):", sr.tail().tolist(), "\n")

# --- Q3 (Easy): random sample of five values. -------------------------------
print("M2-Q3 Easy - sample(5):", sr.sample(5, random_state=42).tolist(), "\n")

# --- Q1 (Medium): compare size vs count() with a missing value. -------------
s_missing = pd.Series([10, 20, np.nan, 40, 50])
print("M2-Q1 Medium - size :", s_missing.size, "(counts NaN slots)")
print("M2-Q1 Medium - count:", s_missing.count(), "(skips NaN)")
print("-> size counts all slots; count() counts only non-missing values.\n")

# --- Q2 (Medium): is_unique on a unique vs a repeated Series. ---------------
unique_ser = pd.Series([1, 2, 3, 4])
repeat_ser = pd.Series([1, 1, 2, 3])
print("M2-Q2 Medium - unique_ser.is_unique :", unique_ser.is_unique)
print("M2-Q2 Medium - repeat_ser.is_unique :", repeat_ser.is_unique, "\n")

# --- Q3 (Medium): value_counts() for 0,1,2,4,6 run deliveries. --------------
vc = sr.value_counts()
print("M2-Q3 Medium - selected run-value counts:")
print(vc.reindex([0, 1, 2, 4, 6]).fillna(0).astype(int), "\n")

# --- Q1 (Hard): compare unique batter, bowler, venue counts. ----------------
print("M2-Q1 Hard - unique batters:", df["batter"].nunique())
print("M2-Q1 Hard - unique bowlers:", df["bowler"].nunique())
print("M2-Q1 Hard - unique venues :", df["venue"].nunique(), "\n")

# --- Q2 (Hard): describe() explained. ---------------------------------------
desc = sr.describe()
print("M2-Q2 Hard - describe() of batsman_runs:\n", desc)
print("Explanation:")
print("  count = non-missing values | mean = average | std = spread of values")
print("  25/50/75% = quartiles (50% is the median) | min/max = extremes.\n")

# --- Q3 (Hard): five most frequent batters via value_counts(). --------------
print("M2-Q3 Hard - 5 most frequent batters:\n",
      df["batter"].value_counts().head(5), "\n")
