"""
Pandas Practice Question Bank - MODULE 6: DataFrame creation and CSV
Questions: 3 Easy + 3 Medium + 3 Hard
Dataset  : ipl_practice_dataset.csv
Run      : python module_06_dataframe_creation_csv.py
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


banner("MODULE 6 - DataFrame creation and CSV")

# --- Q1 (Easy): DataFrame from a list of lists. -----------------------------
df_lol = pd.DataFrame(
    [["Virat Kohli", "RCB", 741],
     ["Rohit Sharma", "MI", 560],
     ["Jos Buttler", "RR", 480]],
    columns=["player", "team", "runs"])
print("M6-Q1 Easy - from list of lists:\n", df_lol, "\n")

# --- Q2 (Easy): DataFrame from a dictionary of lists. -----------------------
df_dol = pd.DataFrame({"player": ["Virat Kohli", "Rohit Sharma"],
                       "team": ["RCB", "MI"],
                       "runs": [741, 560]})
print("M6-Q2 Easy - from dict of lists:\n", df_dol, "\n")

# --- Q3 (Easy): load CSV and show first five rows. --------------------------
print("M6-Q3 Easy - ipl_practice_dataset.csv head:\n", df.head(), "\n")

# --- Q1 (Medium): DataFrame from a list of dictionaries. --------------------
df_lod = pd.DataFrame([
    {"player": "Virat Kohli", "team": "RCB", "runs": 741},
    {"player": "Rohit Sharma", "team": "MI", "runs": 560},
])
print("M6-Q1 Medium - from list of dicts:\n", df_lod, "\n")

# --- Q2 (Medium): read only batter, batting_team, batsman_runs. -------------
subset_cols = pd.read_csv(CSV_PATH,
                          usecols=["batter", "batting_team", "batsman_runs"])
print("M6-Q2 Medium - selected columns head:\n", subset_cols.head(), "\n")

# --- Q3 (Medium): set match_id as index and display the index. --------------
indexed = pd.read_csv(CSV_PATH).set_index("match_id")
print("M6-Q3 Medium - index name:", indexed.index.name)
print("M6-Q3 Medium - first index values:", indexed.index[:5].tolist(), "\n")

# --- Q1 (Hard): read CSV with date parsed as datetime and check dtype. ------
df_date = pd.read_csv(CSV_PATH, parse_dates=["date"])
print("M6-Q1 Hard - date dtype:", df_date["date"].dtype)
print("M6-Q1 Hard - first dates:", df_date["date"].head(2).tolist(), "\n")

# --- Q2 (Hard): export selected rows/cols to CSV without the index. ---------
export = df[df["batting_team"] == "RCB"][["batter", "batsman_runs"]].head(10)
export_path = BASE / "rcb_batters_export.csv"
export.to_csv(export_path, index=False)
print("M6-Q2 Hard - exported to", export_path.name, "(index=False)\n")

# --- Q3 (Hard): one row per batter with total runs using groupby(). ---------
per_batter_df = (df.groupby("batter", as_index=False)["batsman_runs"]
                 .sum()
                 .rename(columns={"batsman_runs": "total_runs"})
                 .sort_values("total_runs", ascending=False))
print("M6-Q3 Hard - one row per batter (top 5):\n", per_batter_df.head(), "\n")
