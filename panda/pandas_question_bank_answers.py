"""
PANDAS PRACTICE QUESTION BANK - COMPLETE SOLUTIONS
Series + DataFrame | IPL CSV dataset
108 coding questions across 12 modules (3 Easy + 3 Medium + 3 Hard each).

Dataset : ipl_practice_dataset.csv
Columns : match_id, date, season, venue, innings, batting_team, bowling_team,
          over, ball, batter, bowler, batsman_runs, extras, total_runs,
          dismissal_kind, is_wicket, balls_faced

How to run:
    python pandas_question_bank_answers.py

Notes:
    * Every question is a numbered section below (Q1 Easy, Q2 Medium, Q3 Hard ...).
    * Plots are saved to the ./pandas_plots folder so the script runs unattended.
      In a notebook you would replace save_plot(...) with plt.show().
"""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")          # headless backend so the script never blocks
import matplotlib.pyplot as plt
from pathlib import Path

# ----------------------------------------------------------------------------
# Setup
# ----------------------------------------------------------------------------
BASE = Path(__file__).resolve().parent
PLOT_DIR = BASE / "pandas_plots"
PLOT_DIR.mkdir(exist_ok=True)


def _find_csv(name="ipl_practice_dataset.csv"):
    """Locate the CSV next to this script or in a parent/child folder."""
    here = BASE
    for folder in [here, here.parent]:
        candidate = folder / name
        if candidate.exists():
            return candidate
    matches = list(here.parent.rglob(name))
    if matches:
        return matches[0]
    raise FileNotFoundError(f"Could not find {name} near {here}")


CSV_PATH = _find_csv()

pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 20)


def banner(text):
    """Print a clearly visible module / question banner."""
    print("\n" + "=" * 78)
    print(text)
    print("=" * 78)


def save_plot(fig, name):
    """Save a figure to the plots folder and close it."""
    path = PLOT_DIR / name
    fig.savefig(path, bbox_inches="tight", dpi=100)
    plt.close(fig)
    print(f"[saved plot] {path.name}")


# Load the dataset once; modules reuse it.
df = pd.read_csv(CSV_PATH)


# ============================================================================
# MODULE 1 - Series foundations and creation
# ============================================================================
banner("MODULE 1 - Series foundations and creation")

# --- Q1 (Easy): Create a Series from [45, 72, 18, 91, 60] and print it. ------
s1 = pd.Series([45, 72, 18, 91, 60])
print("M1-Q1 Easy - basic Series:\n", s1, "\n")

# --- Q2 (Easy): Series from a dict of three IPL players and run totals. ------
players_dict = {"Virat Kohli": 741, "Rohit Sharma": 560, "Jos Buttler": 480}
s2 = pd.Series(players_dict)
print("M1-Q2 Easy - Series from dict:\n", s2, "\n")

# --- Q3 (Easy): Read CSV, create a Series from batsman_runs. ----------------
runs_series = df["batsman_runs"]
print("M1-Q3 Easy - Series from CSV column 'batsman_runs':")
print(runs_series.head(), "\n")

# --- Q1 (Medium): Player-wise total runs using groupby() + sum(). -----------
by_batter = df.groupby("batter")["batsman_runs"].sum()
print("M1-Q1 Medium - player-wise total runs:\n", by_batter.head(10), "\n")

# --- Q2 (Medium): Custom player-name index; access one player's score. ------
totals = df.groupby("batter")["batsman_runs"].sum()   # already player-indexed
best_player = totals.idxmax()
print("M1-Q2 Medium - top scorer:", best_player, "->", totals[best_player])
print("Access by label totals['Virat Kohli'] ->", totals.get("Virat Kohli"), "\n")

# --- Q3 (Medium): Set name = 'Player Runs'; show name, index, values. -------
player_runs = df.groupby("batter")["batsman_runs"].sum()
player_runs.name = "Player Runs"
print("M1-Q3 Medium - name :", player_runs.name)
print("M1-Q3 Medium - index:", list(player_runs.index)[:5], "...")
print("M1-Q3 Medium - values:", player_runs.values[:5], "...\n")

# --- Q1 (Hard): player totals, sort desc, filter above the mean. ------------
sorted_runs = player_runs.sort_values(ascending=False)
above_mean = sorted_runs[sorted_runs > sorted_runs.mean()]
print("M1-Q1 Hard - players above mean (top 5):\n", above_mean.head(), "\n")

# --- Q2 (Hard): one team, each batter's total, Series indexed by batter. ----
team = "RCB"
team_runs = (df[df["batting_team"] == team]
             .groupby("batter")["batsman_runs"].sum()
             .sort_values(ascending=False))
print(f"M1-Q2 Hard - {team} batter totals:\n", team_runs, "\n")

# --- Q3 (Hard): boundary runs (4s & 6s) by batter, find top batter. ---------
boundary_mask = df["batsman_runs"].isin([4, 6])
boundary_by_batter = (df[boundary_mask]
                      .groupby("batter")["batsman_runs"].sum()
                      .sort_values(ascending=False))
print("M1-Q3 Hard - boundary runs by batter (top 5):\n", boundary_by_batter.head())
print("Top boundary scorer:", boundary_by_batter.idxmax(), "\n")


# ============================================================================
# MODULE 2 - Series attributes and inspection
# ============================================================================
banner("MODULE 2 - Series attributes and inspection")

# --- Q1 (Easy): size, dtype, index, values, name for batsman_runs. ----------
sr = df["batsman_runs"]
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


# ============================================================================
# MODULE 3 - Series sorting and statistics
# ============================================================================
banner("MODULE 3 - Series sorting and statistics")

# --- Q1 (Easy): sum, mean, min, max of batsman_runs. ------------------------
print("M3-Q1 Easy - sum :", sr.sum())
print("M3-Q1 Easy - mean:", round(sr.mean(), 2))
print("M3-Q1 Easy - min :", sr.min())
print("M3-Q1 Easy - max :", sr.max(), "\n")

# --- Q2 (Easy): sort a runs Series highest -> lowest. -----------------------
print("M3-Q2 Easy - descending sort (top 5):\n",
      sr.sort_values(ascending=False).head(), "\n")

# --- Q3 (Easy): sort a custom-index Series using sort_index(). -------------
custom = pd.Series([3, 1, 2], index=["c", "a", "b"])
print("M3-Q3 Easy - sort_index():\n", custom.sort_index(), "\n")

# --- Q1 (Medium): mean, median, mode and why they differ. -------------------
print("M3-Q1 Medium - mean  :", round(sr.mean(), 2))
print("M3-Q1 Medium - median:", sr.median())
print("M3-Q1 Medium - mode  :", sr.mode().tolist(), "(most common run values)")
print("-> They differ because run distribution is skewed: many low values")
print("   (0s and 1s) pull the mean down while the median/mode stay near 1.\n")

# --- Q2 (Medium): count() vs size() with missing values. --------------------
print("M3-Q2 Medium - s_missing.size :", s_missing.size)
print("M3-Q2 Medium - s_missing.count:", s_missing.count())
print("-> size = total length; count = non-NaN entries.\n")

# --- Q3 (Medium): value_counts().sort_index() to order run frequencies. -----
print("M3-Q3 Medium - run frequency ordered by run value:\n",
      sr.value_counts().sort_index(), "\n")

# --- Q1 (Hard): per batter total, mean delivery runs and max delivery runs. -
agg = df.groupby("batter")["batsman_runs"].agg(["sum", "mean", "max"])
print("M3-Q1 Hard - batter level sum/mean/max (first 5):\n", agg.head(), "\n")

# --- Q2 (Hard): batters above the 75th percentile of player-wise totals. ----
p75 = player_runs.quantile(0.75)
print("M3-Q2 Hard - 75th percentile of totals:", round(p75, 1))
print("Batters above it:\n", player_runs[player_runs > p75].sort_values(ascending=False), "\n")

# --- Q3 (Hard): describe() for batsman_runs vs total_runs (extras). ---------
print("M3-Q3 Hard - describe(batsman_runs):\n", df["batsman_runs"].describe())
print("\nM3-Q3 Hard - describe(total_runs):\n", df["total_runs"].describe())
print("-> total_runs mean > batsman_runs mean because total_runs includes")
print("   extras (wides, no-balls, byes, leg-byes) added to batter runs.\n")


# ============================================================================
# MODULE 4 - Series indexing, editing and Python
# ============================================================================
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
edited.loc["Virat Kohli"] = 750     # update
edited.loc["New Player"] = 200      # add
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


# ============================================================================
# MODULE 5 - Series Boolean indexing and plotting
# ============================================================================
banner("MODULE 5 - Series Boolean indexing and plotting")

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


# ============================================================================
# MODULE 6 - DataFrame creation and CSV
# ============================================================================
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


# ============================================================================
# MODULE 7 - DataFrame attributes and inspection
# ============================================================================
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
original = df[["batter", "batsman_runs"]].copy()      # untouched copy
renamed = df[["batter", "batsman_runs"]].rename(
    columns={"batter": "player", "batsman_runs": "runs_per_ball"})
print("M7-Q3 Hard - renamed columns:", renamed.columns.tolist())
print("M7-Q3 Hard - original columns:", original.columns.tolist(), "\n")


# ============================================================================
# MODULE 8 - DataFrame maths and column selection
# ============================================================================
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


# ============================================================================
# MODULE 9 - DataFrame row/column indexing and filtering
# ============================================================================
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
print("M9-Q3 Medium - rows for RCB/MI/CSK:",
      mask_teams.sum(), "(CSK may be absent in synthetic data)\n")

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


# ============================================================================
# MODULE 10 - Adding columns and astype()
# ============================================================================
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


# ============================================================================
# MODULE 11 - Data cleaning and range functions
# ============================================================================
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


# ============================================================================
# MODULE 12 - apply(), copy() and integrated analysis
# ============================================================================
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


banner("ALL 108 QUESTIONS EXECUTED SUCCESSFULLY")
print("Plots were saved to:", PLOT_DIR)
