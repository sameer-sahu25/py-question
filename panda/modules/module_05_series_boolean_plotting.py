"""
Pandas Practice Question Bank - MODULE 5: Series Boolean indexing and plotting
Questions: 3 Easy + 3 Medium + 3 Hard
Dataset  : ipl_practice_dataset.csv
Run      : python module_05_series_boolean_plotting.py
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


banner("MODULE 5 - Series Boolean indexing and plotting")

sr = df["batsman_runs"]
player_runs = df.groupby("batter")["batsman_runs"].sum()

# --- Q1 (Easy): filter deliveries where batsman_runs >= 4. ------------------
print("M5-Q1 Easy - deliveries with >= 4 runs (first 5):")
print(sr[sr >= 4].head().tolist(), "\n")

# --- Q2 (Easy): filter player totals > 100. ---------------------------------
print("M5-Q2 Easy - player totals > 100 (top 5):\n",
      player_runs[player_runs > 100].sort_values(ascending=False).head(), "\n")

# --- Q3 (Easy): bar chart of the top five batters. --------------------------
top5 = player_runs.sort_values(ascending=False).head(5)
fig, ax = plt.subplots(figsize=(7, 4))
top5.plot(kind="bar", ax=ax, color="steelblue")
ax.set_title("Top 5 Batters by Total Runs")
ax.set_ylabel("Runs")
save_plot(fig, "m5_q3_top5_batters.png")

# --- Q1 (Medium): AND -> RCB deliveries with >= 4 batter runs. --------------
rcb_boundary = df[(df["batting_team"] == "RCB") & (df["batsman_runs"] >= 4)]
print("M5-Q1 Medium - RCB deliveries with >=4 runs:", len(rcb_boundary), "rows\n")

# --- Q2 (Medium): OR -> deliveries with 0 or 6 batter runs. -----------------
zero_or_six = df[(df["batsman_runs"] == 0) | (df["batsman_runs"] == 6)]
print("M5-Q2 Medium - deliveries with 0 or 6 runs:", len(zero_or_six), "rows\n")

# --- Q3 (Medium): histogram with title and axis labels. ---------------------
fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(sr, bins=range(0, 9), align="left", rwidth=0.85, color="darkorange",
        edgecolor="black")
ax.set_title("Distribution of Runs per Delivery")
ax.set_xlabel("Batsman runs per delivery")
ax.set_ylabel("Frequency")
save_plot(fig, "m5_q3_histogram.png")

# --- Q1 (Hard): plot top ten batters descending with readable labels. -------
top10 = player_runs.sort_values(ascending=False).head(10)
fig, ax = plt.subplots(figsize=(9, 5))
top10.sort_values().plot(kind="barh", ax=ax, color="seagreen")
ax.set_title("Top 10 Batters by Total Runs")
ax.set_xlabel("Runs")
save_plot(fig, "m5_q1_top10_batters.png")

# --- Q2 (Hard): cumulative runs for one batter in match/date order. ---------
batter_name = player_runs.idxmax()
one_batter = (df[df["batter"] == batter_name]
              .sort_values(["match_id", "innings", "over", "ball"]))
cum = one_batter["batsman_runs"].cumsum()
fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(range(1, len(cum) + 1), cum.values, marker="o", markersize=3)
ax.set_title(f"Cumulative Runs for {batter_name}")
ax.set_xlabel("Delivery number (match/date order)")
ax.set_ylabel("Cumulative runs")
save_plot(fig, "m5_q2_cumulative_runs.png")

# --- Q3 (Hard): top-five run share as a pie chart + a limitation. -----------
share = player_runs.sort_values(ascending=False).head(5)
fig, ax = plt.subplots(figsize=(6, 6))
ax.pie(share.values, labels=share.index, autopct="%1.1f%%", startangle=90)
ax.set_title("Top 5 Batters' Share of Total Runs")
save_plot(fig, "m5_q3_pie_share.png")
print("Limitation: a pie chart compares parts of a whole but is poor at")
print("comparing similar slices and hides absolute magnitudes.\n")
