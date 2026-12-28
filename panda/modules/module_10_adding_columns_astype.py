"""
Pandas Practice Question Bank - MODULE 10: Adding columns and astype()
Questions: 3 Easy + 3 Medium + 3 Hard
Dataset  : ipl_practice_dataset.csv
Run      : python module_10_adding_columns_astype.py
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


banner("MODULE 10 - Adding columns and astype()")

work = df.copy()

# --- Q1 (Easy): add a season column with value 2024. ------------------------
work["season_const"] = 2024
print("M10-Q1 Easy - season_const added, unique:",
      work["season_const"].unique().tolist(), "\n")

# --- Q2 (Easy): is_boundary True for 4 or 6 batter runs. --------------------
work["is_boundary"] = work["batsman_runs"].isin([4, 6])
print("M10-Q2 Easy - is_boundary counts:\n", work["is_boundary"].value_counts(), "\n")

# --- Q3 (Easy): convert match_id to string using astype(). ------------------
work["match_id_str"] = work["match_id"].astype(str)
print("M10-Q3 Easy - match_id dtype now:", work["match_id_str"].dtype, "\n")

# --- Q1 (Medium): run_category via apply() with labels. ---------------------
def run_label(x):
    return {0: "dot", 1: "single", 2: "two", 4: "four", 6: "six"}.get(x, "other")

work["run_category"] = work["batsman_runs"].apply(run_label)
print("M10-Q1 Medium - run_category counts:\n",
      work["run_category"].value_counts(), "\n")

# --- Q2 (Medium): total_runs_check verifying runs+extras == total_runs. -----
work["total_runs_check"] = (work["batsman_runs"] + work["extras"]) == work["total_runs"]
print("M10-Q2 Medium - all rows consistent:",
      bool(work["total_runs_check"].all()), "\n")

# --- Q3 (Medium): convert innings to integer and verify dtypes. -------------
work["innings"] = work["innings"].astype(int)
print("M10-Q3 Medium - innings dtype:", work["innings"].dtype, "\n")

# --- Q1 (Hard): player strike rate safely, handling zero balls faced. -------
bat_stats = df.groupby("batter").agg(
    runs=("batsman_runs", "sum"),
    balls=("balls_faced", "sum"))
bat_stats["strike_rate"] = np.where(
    bat_stats["balls"] > 0,
    bat_stats["runs"] / bat_stats["balls"] * 100,
    0.0)
print("M10-Q1 Hard - top 5 by strike rate (>=20 balls):")
print(bat_stats[bat_stats["balls"] >= 20]
      .sort_values("strike_rate", ascending=False).head(), "\n")

# --- Q2 (Hard): classify deliveries as boundary / running / no batter run. --
def delivery_class(runs):
    if runs in (4, 6):
        return "boundary"
    if runs == 0:
        return "no batter run"
    return "running"

work["delivery_class"] = work["batsman_runs"].apply(delivery_class)
print("M10-Q2 Hard - delivery_class counts:\n",
      work["delivery_class"].value_counts(), "\n")

# --- Q3 (Hard): add three derived columns without changing the original. ----
original_cols_before = df.columns.tolist()
derived = df.assign(
    is_boundary=df["batsman_runs"].isin([4, 6]),
    extras_calc=df["total_runs"] - df["batsman_runs"],
    runs_plus_extras=df["batsman_runs"] + df["extras"])
print("M10-Q3 Hard - derived columns:", ["is_boundary", "extras_calc",
                                         "runs_plus_extras"])
print("M10-Q3 Hard - original df unchanged:",
      df.columns.tolist() == original_cols_before, "\n")
