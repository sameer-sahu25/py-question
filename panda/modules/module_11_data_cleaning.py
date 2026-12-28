"""
Pandas Practice Question Bank - MODULE 11: Data cleaning and range functions
Questions: 3 Easy + 3 Medium + 3 Hard
Dataset  : ipl_practice_dataset.csv
Run      : python module_11_data_cleaning.py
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


banner("MODULE 11 - Data cleaning and range functions")

# --- Q1 (Easy): find missing values with isnull() and isnull().sum(). -------
print("M11-Q1 Easy - total missing cells:", int(df.isnull().sum().sum()))
print("M11-Q1 Easy - per column:\n", df.isnull().sum(), "\n")

# --- Q2 (Easy): display rows marked as duplicates. --------------------------
dups = df[df.duplicated(keep=False)]
print("M11-Q2 Easy - duplicated rows (any occurrence):", len(dups))
print(dups.head(), "\n")

# --- Q3 (Easy): remove duplicates and compare row counts. -------------------
before = len(df)
after = len(df.drop_duplicates())
print(f"M11-Q3 Easy - rows before={before}, after drop_duplicates={after}, "
      f"removed={before - after}\n")

# --- Q1 (Medium): fill missing bowler and venue with suitable labels. -------
filled = df.copy()
filled["bowler"] = filled["bowler"].fillna("Unknown Bowler")
filled["venue"] = filled["venue"].fillna("Unknown Venue")
print("M11-Q1 Medium - missing after fill:",
      int(filled[["bowler", "venue"]].isnull().sum().sum()), "\n")

# --- Q2 (Medium): dropna(subset=['batter']) to remove rows missing batter. --
no_missing_batter = df.dropna(subset=["batter"])
print("M11-Q2 Medium - rows before:", len(df),
      "| after dropping missing batter:", len(no_missing_batter), "\n")

# --- Q3 (Medium): between() to select batter runs 1 through 4. --------------
print("M11-Q3 Medium - deliveries 1<=runs<=4:",
      df[df["batsman_runs"].between(1, 4)].shape[0], "rows\n")

# --- Q1 (Hard): exact duplicate removal vs subset-based removal. ------------
exact = df.drop_duplicates()
subset_dup = df.drop_duplicates(subset=["match_id", "over", "ball", "batter"])
print("M11-Q1 Hard - exact duplicates removed ->", len(exact), "rows")
print("M11-Q1 Hard - subset dedup ->", len(subset_dup), "rows")
print("-> Subset dedup can drop more rows because it ignores other columns.\n")

# --- Q2 (Hard): cleaned copy, handle missing + duplicates, report counts. ---
cleaned = df.copy()
cleaned["bowler"] = cleaned["bowler"].fillna("Unknown Bowler")
cleaned["venue"] = cleaned["venue"].fillna("Unknown Venue")
rows_start = len(cleaned)
cleaned = cleaned.dropna(subset=["batter"]).drop_duplicates().reset_index(drop=True)
print(f"M11-Q2 Hard - cleaned: start={rows_start}, final={len(cleaned)}, "
      f"removed={rows_start - len(cleaned)}")
print("Remaining missing cells:", int(cleaned.isnull().sum().sum()), "\n")

# --- Q3 (Hard): clip() on a numeric column + explanation. -------------------
clipped = df["batsman_runs"].clip(lower=0, upper=4)
changed = (clipped != df["batsman_runs"]).sum()
print("M11-Q3 Hard - values changed by clip(0,4):", changed)
print("-> clip() caps values: anything above 4 becomes 4, below 0 becomes 0.")
print("   Here sixes (value 6) are capped to 4.\n")
