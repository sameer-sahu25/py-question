"""
Pandas Practice Question Bank - MODULE 7: DataFrame attributes and inspection
Questions: 3 Easy + 3 Medium + 3 Hard
Dataset  : ipl_practice_dataset.csv
Run      : python module_07_dataframe_attributes.py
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


banner("MODULE 7 - DataFrame attributes and inspection")

# --- Q1 (Easy): shape, columns, index, dtypes. ------------------------------
print("M7-Q1 Easy - shape  :", df.shape)
print("M7-Q1 Easy - columns:", df.columns.tolist())
print("M7-Q1 Easy - index  :", df.index[:5].tolist(), "...")
print("M7-Q1 Easy - dtypes :\n", df.dtypes, "\n")

# --- Q2 (Easy): head(10), tail(5), sample(7). -------------------------------
print("M7-Q2 Easy - head(10) rows:", df.head(10).shape[0])
print("M7-Q2 Easy - tail(5) rows :", df.tail(5).shape[0])
print("M7-Q2 Easy - sample(7) rows:", df.sample(7, random_state=1).shape[0], "\n")

# --- Q3 (Easy): info() and describe(). --------------------------------------
print("M7-Q3 Easy - info():")
df.info()
print("M7-Q3 Easy - describe():\n", df.describe(), "\n")

# --- Q1 (Medium): explain shape; separately compute row and column counts. --
print("M7-Q1 Medium - shape (rows, cols):", df.shape)
print("M7-Q1 Medium - rows =", len(df.index), "| cols =", len(df.columns), "\n")

# --- Q2 (Medium): missing values per column via isnull().sum(). -------------
print("M7-Q2 Medium - missing values per column:\n", df.isnull().sum(), "\n")

# --- Q3 (Medium): find and count duplicate rows. ----------------------------
dup_mask = df.duplicated()
print("M7-Q3 Medium - duplicated rows count:", dup_mask.sum())
print("M7-Q3 Medium - example duplicate rows:\n", df[dup_mask].head(), "\n")

# --- Q1 (Hard): compare describe() with describe(include='all'). ------------
print("M7-Q1 Hard - describe() [numeric only]:\n", df.describe().iloc[:, :3])
print("\nM7-Q1 Hard - describe(include='all') can be large; showing first rows:")
print(df.describe(include="all").T.head(), "\n")

# --- Q2 (Hard): nunique() for batters, bowlers, teams, venues. --------------
print("M7-Q2 Hard - nunique batters:", df["batter"].nunique())
print("M7-Q2 Hard - nunique bowlers:", df["bowler"].nunique())
print("M7-Q2 Hard - nunique teams  :",
      pd.unique(pd.concat([df["batting_team"], df["bowling_team"]]).dropna()).size)
print("M7-Q2 Hard - nunique venues :", df["venue"].nunique(), "\n")

# --- Q3 (Hard): rename batter & batsman_runs keeping an original copy. ------
original = df[["batter", "batsman_runs"]].copy()
renamed = df[["batter", "batsman_runs"]].rename(
    columns={"batter": "player", "batsman_runs": "runs_per_ball"})
print("M7-Q3 Hard - renamed columns:", renamed.columns.tolist())
print("M7-Q3 Hard - original columns:", original.columns.tolist(), "\n")
