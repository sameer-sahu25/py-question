"""
Pandas Practice Question Bank - MODULE 12: apply(), copy() and integrated analysis
Questions: 3 Easy + 3 Medium + 3 Hard
Dataset  : ipl_practice_dataset.csv
Run      : python module_12_apply_copy_integrated.py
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


banner("MODULE 12 - apply(), copy() and integrated analysis")

# --- Q1 (Easy): apply() to label rows Boundary / Not boundary. --------------
df["boundary_flag"] = df["batsman_runs"].apply(
    lambda x: "Boundary" if x in (4, 6) else "Not boundary")
print("M12-Q1 Easy - boundary_flag counts:\n",
      df["boundary_flag"].value_counts(), "\n")

# --- Q2 (Easy): copy of RCB rows, show first five. --------------------------
rcb_copy = df[df["batting_team"] == "RCB"].copy()
print("M12-Q2 Easy - RCB copy head:\n", rcb_copy.head(), "\n")

# --- Q3 (Easy): isin() to select two chosen batters. ------------------------
two_batters = df[df["batter"].isin(["Virat Kohli", "Rohit Sharma"])]
print("M12-Q3 Easy - selected two batters rows:", len(two_batters), "\n")

# --- Q1 (Medium): function with apply() to classify dot/running/four/six. ---
def classify(runs):
    if runs == 0:
        return "dot"
    if runs == 4:
        return "four"
    if runs == 6:
        return "six"
    return "running"

df["run_type"] = df["batsman_runs"].apply(classify)
print("M12-Q1 Medium - run_type counts:\n", df["run_type"].value_counts(), "\n")

# --- Q2 (Medium): add review_status to a copy; confirm original unchanged. --
mi_copy = df[df["batting_team"] == "MI"].copy()
mi_copy["review_status"] = "pending"
print("M12-Q2 Medium - copy has review_status:", "review_status" in mi_copy.columns)
print("M12-Q2 Medium - original df has review_status:",
      "review_status" in df.columns, "(should be False)\n")

# --- Q3 (Medium): player-wise total runs and top five. ----------------------
top5_players = (df.groupby("batter")["batsman_runs"].sum()
                .sort_values(ascending=False).head(5))
print("M12-Q3 Medium - top 5 players:\n", top5_players, "\n")

# --- Q1 (Hard): read, inspect, clean, derive, group, sort, plot top ten. ----
full = pd.read_csv(CSV_PATH)
full.info()
full = full.fillna({"bowler": "Unknown Bowler", "venue": "Unknown Venue"})
full = full.dropna(subset=["batter"]).drop_duplicates()
full["is_boundary"] = full["batsman_runs"].isin([4, 6])
top_ten = (full.groupby("batter")["batsman_runs"].sum()
           .sort_values(ascending=False).head(10))
fig, ax = plt.subplots(figsize=(9, 5))
top_ten.sort_values().plot(kind="barh", ax=ax, color="mediumpurple")
ax.set_title("Top 10 Batters - Cleaned Data")
ax.set_xlabel("Total runs")
save_plot(fig, "m12_q1_top10_clean.png")

# --- Q2 (Hard): by team - batter runs, extras, total runs, boundary count. --
team_analysis = full.groupby("batting_team").agg(
    batter_runs=("batsman_runs", "sum"),
    extras=("extras", "sum"),
    total_runs=("total_runs", "sum"),
    boundaries=("is_boundary", "sum"))
print("M12-Q2 Hard - per team analysis:\n", team_analysis, "\n")

# --- Q3 (Hard): reusable function -> copied subset + player-wise summary. ---
def analyse_team(dataframe, team_name):
    """Return (copied team subset, player-wise run summary)."""
    subset = dataframe[dataframe["batting_team"] == team_name].copy()
    summary = (subset.groupby("batter")["batsman_runs"].sum()
               .sort_values(ascending=False))
    return subset, summary

for team in ["RCB", "MI", "RR"]:
    subset, summary = analyse_team(full, team)
    print(f"M12-Q3 Hard - {team}: {len(subset)} deliveries")
    print(summary.head(3), "\n")
