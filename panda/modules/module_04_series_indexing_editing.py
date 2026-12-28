"""
Pandas Practice Question Bank - MODULE 4: Series indexing, editing and Python
Questions: 3 Easy + 3 Medium + 3 Hard
Dataset  : ipl_practice_dataset.csv
Run      : python module_04_series_indexing_editing.py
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


banner("MODULE 4 - Series indexing, editing and Python")

idx_totals = pd.Series(
    {"Virat Kohli": 741, "Rohit Sharma": 560, "Jos Buttler": 480,
     "Sanju Samson": 320, "Riyan Parag": 285})

# --- Q1 (Easy): loc to access a named player's total. -----------------------
print("M4-Q1 Easy - loc['Virat Kohli'] =", idx_totals.loc["Virat Kohli"], "\n")

# --- Q2 (Easy): iloc first, third and last values. --------------------------
print("M4-Q2 Easy - iloc[0], iloc[2], iloc[-1] =",
      idx_totals.iloc[0], idx_totals.iloc[2], idx_totals.iloc[-1], "\n")

# --- Q3 (Easy): update a score and add a new player. ------------------------
idx_totals.loc["Rohit Sharma"] = 600          # update
idx_totals.loc["Shubman Gill"] = 430          # add
print("M4-Q3 Easy - after update & add:\n", idx_totals, "\n")

# --- Q1 (Medium): first four with iloc, two named with loc. -----------------
print("M4-Q1 Medium - iloc[:4]:\n", idx_totals.iloc[:4])
print("M4-Q1 Medium - loc[['Jos Buttler', 'Shubman Gill']]:\n",
      idx_totals.loc[["Jos Buttler", "Shubman Gill"]], "\n")

# --- Q2 (Medium): remove a player with drop(), saving the result. -----------
without_rohit = idx_totals.drop("Rohit Sharma")
print("M4-Q2 Medium - after drop('Rohit Sharma'):\n", without_rohit, "\n")

# --- Q3 (Medium): loop through totals with items(). -------------------------
print("M4-Q3 Medium - iterate with items():")
for name, score in idx_totals.items():
    print(f"    {name}: {score}")
print()

# --- Q1 (Hard): update, add and remove labels then verify index & values. ---
edited = idx_totals.copy()
edited.loc["Virat Kohli"] = 750      # update
edited.loc["New Player"] = 200       # add
edited = edited.drop("Riyan Parag")  # remove
print("M4-Q1 Hard - final index :", edited.index.tolist())
print("M4-Q1 Hard - final values:", edited.values.tolist(), "\n")

# --- Q2 (Hard): 'Virat' in Series (index) vs 741 in Series.values. ----------
print("M4-Q2 Hard - 'Virat Kohli' in idx_totals      ->",
      "Virat Kohli" in idx_totals, "(checks the INDEX labels)")
print("M4-Q2 Hard - 741 in idx_totals.values        ->",
      741 in idx_totals.values, "(checks the VALUES)")
print("M4-Q2 Hard - 'Virat' (partial) in idx_totals  ->",
      "Virat" in idx_totals, "(exact label match only)\n")

# --- Q3 (Hard): non-consecutive integer labels -> loc vs iloc difference. ---
weird = pd.Series([10, 20, 30, 40], index=[0, 2, 5, 9])
print("M4-Q3 Hard - Series with labels [0,2,5,9]:\n", weird)
print("  weird.loc[2]  ->", weird.loc[2], "(label 2 -> value 20)")
print("  weird.iloc[2] ->", weird.iloc[2], "(position 2 -> value 30)\n")
