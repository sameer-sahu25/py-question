"""
Pandas Practice Question Bank - MODULE 9: DataFrame indexing and filtering
Questions: 3 Easy + 3 Medium + 3 Hard
Dataset  : ipl_practice_dataset.csv
Run      : python module_09_dataframe_indexing_filtering.py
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


banner("MODULE 9 - DataFrame row/column indexing and filtering")

# --- Q1 (Easy): iloc first row and first five rows. -------------------------
print("M9-Q1 Easy - iloc[0]:\n", df.iloc[0])
print("\nM9-Q1 Easy - iloc[:5]:\n", df.iloc[:5], "\n")

# --- Q2 (Easy): loc to select index label 10. -------------------------------
print("M9-Q2 Easy - loc[10]:\n", df.loc[10], "\n")

# --- Q3 (Easy): filter rows where batting_team == 'RCB'. --------------------
rcb_df = df[df["batting_team"] == "RCB"]
print("M9-Q3 Easy - RCB rows:", len(rcb_df), "\n")

# --- Q1 (Medium): rows 5-15 with two columns via loc and iloc. --------------
print("M9-Q1 Medium - iloc[5:16][['batter','batsman_runs']]:\n",
      df.iloc[5:16][["batter", "batsman_runs"]].head(), "\n")
print("M9-Q1 Medium - loc[5:15, ['batter','batsman_runs']] rows:",
      df.loc[5:15, ["batter", "batsman_runs"]].shape[0], "\n")

# --- Q2 (Medium): innings 1 deliveries with batsman_runs >= 4. --------------
print("M9-Q2 Medium - innings 1, >=4 runs:",
      len(df[(df["innings"] == 1) & (df["batsman_runs"] >= 4)]), "rows\n")

# --- Q3 (Medium): isin() to select RCB, MI and CSK. -------------------------
mask_teams = df["batting_team"].isin(["RCB", "MI", "CSK"])
print("M9-Q3 Medium - rows for RCB/MI/CSK:", mask_teams.sum(), "\n")

# --- Q1 (Hard): one batter vs one bowling team; sort by match, over, ball. --
match_df = (df[(df["batter"] == "Virat Kohli") & (df["bowling_team"] == "KKR")]
            .sort_values(["match_id", "over", "ball"]))
print("M9-Q1 Hard - Virat Kohli vs KKR deliveries:", len(match_df))
print(match_df[["match_id", "over", "ball", "batsman_runs"]].head(), "\n")

# --- Q2 (Hard): runs between 1 and 3 where total_runs > 2. ------------------
q2_hard = df[(df["batsman_runs"].between(1, 3)) & (df["total_runs"] > 2)]
print("M9-Q2 Hard - 1<=batsman_runs<=3 and total_runs>2:", len(q2_hard), "rows\n")

# --- Q3 (Hard): combine AND/OR filters and reset the filtered index. --------
combined = df[((df["batting_team"] == "RCB") | (df["batting_team"] == "MI"))
              & (df["batsman_runs"] == 6)].reset_index(drop=True)
print("M9-Q3 Hard - combined filter rows:", len(combined))
print("M9-Q3 Hard - reset index:", combined.index[:10].tolist(), "\n")
