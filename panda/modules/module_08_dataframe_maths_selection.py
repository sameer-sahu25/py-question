"""
Pandas Practice Question Bank - MODULE 8: DataFrame maths and column selection
Questions: 3 Easy + 3 Medium + 3 Hard
Dataset  : ipl_practice_dataset.csv
Run      : python module_08_dataframe_maths_selection.py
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


banner("MODULE 8 - DataFrame maths and column selection")

# --- Q1 (Easy): sum, mean, min, max of batsman_runs. ------------------------
print("M8-Q1 Easy - sum :", df["batsman_runs"].sum())
print("M8-Q1 Easy - mean:", round(df["batsman_runs"].mean(), 2))
print("M8-Q1 Easy - min :", df["batsman_runs"].min())
print("M8-Q1 Easy - max :", df["batsman_runs"].max(), "\n")

# --- Q2 (Easy): select batter as a Series and print its type. ---------------
batter_col = df["batter"]
print("M8-Q2 Easy - type of df['batter']:", type(batter_col), "\n")

# --- Q3 (Easy): select batter, batting_team, batsman_runs as a DataFrame. ---
three_cols = df[["batter", "batting_team", "batsman_runs"]]
print("M8-Q3 Easy - type:", type(three_cols))
print("M8-Q3 Easy - head:\n", three_cols.head(), "\n")

# --- Q1 (Medium): total runs by batting team using groupby(). ---------------
print("M8-Q1 Medium - total runs by team:\n",
      df.groupby("batting_team")["total_runs"].sum(), "\n")

# --- Q2 (Medium): all rows, first four columns via iloc. --------------------
print("M8-Q2 Medium - iloc[:, :4] head:\n", df.iloc[:, :4].head(), "\n")

# --- Q3 (Medium): select batter and bowler via list of column names. --------
print("M8-Q3 Medium - [['batter','bowler']] head:\n",
      df[["batter", "bowler"]].head(), "\n")

# --- Q1 (Hard): team summary - total runs, avg batter runs, delivery count. -
team_summary = df.groupby("batting_team").agg(
    total_runs=("total_runs", "sum"),
    avg_batter_runs=("batsman_runs", "mean"),
    deliveries=("batsman_runs", "count"))
print("M8-Q1 Hard - team summary:\n", team_summary, "\n")

# --- Q2 (Hard): extras contribution by team (total_runs - batsman_runs). ----
extras_by_team = (df.assign(extras_calc=df["total_runs"] - df["batsman_runs"])
                  .groupby("batting_team")["extras_calc"].sum())
print("M8-Q2 Hard - extras contribution by team:\n", extras_by_team, "\n")

# --- Q3 (Hard): sort team summary, show top three teams. --------------------
print("M8-Q3 Hard - top 3 teams by total runs:\n",
      team_summary.sort_values("total_runs", ascending=False).head(3), "\n")
