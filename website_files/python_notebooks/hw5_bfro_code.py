# HW5 BFRO visualization code. For a rendered analysis, use the .ipynb file.

from pathlib import Path
import json
import hashlib
import pandas as pd
import altair as alt
from IPython.display import display

DATA_URL = (
    "https://raw.githubusercontent.com/UIUC-iSchool-DataViz/is445_data/main/"
    "bfro_reports_fall2022.csv"
)

# Required by the assignment: load the actual source from a URL.
raw = pd.read_csv(DATA_URL, low_memory=False)
print(f"Source shape: {len(raw):,} rows × {len(raw.columns)} columns")
display(raw[["state", "season", "classification", "date", "number"]].head())


needed = ["state", "season", "classification", "number"]
missing_columns = set(needed) - set(raw.columns)
if missing_columns:
    raise ValueError(f"Missing expected columns: {missing_columns}")

df = raw[needed].copy().rename(columns={
    "state": "State", "season": "Season",
    "classification": "Classification", "number": "ReportID",
})
for column in ["State", "Season", "Classification"]:
    df[column] = df[column].astype("string").str.strip().fillna("Not recorded")
    df[column] = df[column].replace("", "Not recorded")

SEASONS = ["Spring", "Summer", "Fall", "Winter", "Unknown"]
unexpected = set(df["Season"]) - set(SEASONS)
if unexpected:
    raise ValueError(f"Review new season labels before plotting: {unexpected}")

audit = pd.DataFrame({
    "Check": ["Source rows", "Rows used in both charts", "Unique report IDs",
              "Rows without a precise date (still retained)",
              "Rows with season explicitly Unknown (still retained)"],
    "Rows": [len(raw), len(df), df["ReportID"].nunique(),
             raw["date"].isna().sum(), df["Season"].eq("Unknown").sum()],
})
display(audit)
display(df.groupby("Classification").size().rename("Reports").to_frame())

# Chart 1 uses a small aggregated table, rather than the narrative report text.
state_class = (df.groupby(["State", "Classification"], as_index=False)
              .size().rename(columns={"size": "Reports"}))

# Chart 2 uses a fixed set of the 15 most-represented states in the full source.
state_totals = (df.groupby("State").size().rename("Total").reset_index()
                .sort_values(["Total", "State"], ascending=[False, True]))
top_states = state_totals.head(15)["State"].tolist()
grid = pd.MultiIndex.from_product([top_states, SEASONS], names=["State", "Season"])
season_counts = df.groupby(["State", "Season"]).size()
seasonal = season_counts.reindex(grid, fill_value=0).rename("Reports").reset_index()
seasonal = seasonal.merge(state_totals, on="State", validate="many_to_one")
seasonal["Share"] = seasonal["Reports"] / seasonal["Total"]
seasonal["StateLabel"] = (seasonal["State"] + " (n="
                          + seasonal["Total"].astype(str) + ")")
state_labels = [f"{s} (n={int(state_totals.set_index('State').loc[s, 'Total'])})"
                for s in top_states]

display(state_totals.head(15))
display(df.groupby("Season").size().reindex(SEASONS).rename("Reports").to_frame())
print("All rows are retained. Dates and weather are not required for these charts.")


report_class = alt.param(
    name="report_class", value="All classes",
    bind=alt.binding_select(
        options=["All classes", "Class A", "Class B", "Class C"],
        name="Report class: ",
    ),
)
top_n = alt.param(
    name="top_n", value=15,
    bind=alt.binding_range(min=5, max=25, step=1, name="States displayed: "),
)

chart1 = (
    alt.Chart(state_class)
    .add_params(report_class, top_n)
    .transform_filter((report_class == "All classes") |
                      (alt.datum.Classification == report_class))
    .transform_aggregate(Reports="sum(Reports)", groupby=["State"])
    .transform_window(
        Rank="row_number()",
        sort=[alt.SortField("Reports", order="descending"),
              alt.SortField("State", order="ascending")],
    )
    .transform_filter(alt.datum.Rank <= top_n)
    .mark_bar(color="#177E89", cornerRadiusEnd=3)
    .encode(
        x=alt.X("Reports:Q", title="Number of reports",
                scale=alt.Scale(zero=True),
                axis=alt.Axis(format=",.0f", tickCount=6)),
        y=alt.Y("State:N", sort="-x", title=None),
        tooltip=[alt.Tooltip("State:N"),
                 alt.Tooltip("Reports:Q", title="Reports in selected class", format=",.0f"),
                 alt.Tooltip("Rank:Q", format=".0f")],
    )
    .properties(width="container", height=450,
                title="Where are reports concentrated?")
    .configure_view(stroke=None)
    .configure_axis(labelFontSize=12, titleFontSize=13,
                    gridColor="#E3E9EB", labelColor="#344B55")
    .configure_title(fontSize=19, anchor="start", color="#173D48", offset=18)
)
display(chart1)


heatmap_base = alt.Chart(seasonal).encode(
    x=alt.X("Season:O", sort=SEASONS, title="Reported season",
            axis=alt.Axis(labelAngle=0)),
    y=alt.Y("StateLabel:N", sort=state_labels, title=None),
    tooltip=[alt.Tooltip("State:N"), alt.Tooltip("Season:O"),
             alt.Tooltip("Reports:Q", title="Reports in this cell", format=",.0f"),
             alt.Tooltip("Total:Q", title="All reports in this state", format=",.0f"),
             alt.Tooltip("Share:Q", title="Share of the state's reports", format=".1%")],
)
cells = heatmap_base.mark_rect(stroke="white", strokeWidth=2).encode(
    color=alt.Color(
        "Share:Q", title="Within-state share",
        scale=alt.Scale(scheme="tealblues", domain=[0, 0.6], clamp=True),
        legend=alt.Legend(format=".0%", orient="bottom", gradientLength=220),
    ),
)
labels = heatmap_base.mark_text(fontSize=12).encode(
    text=alt.Text("Share:Q", format=".0%"),
    color=alt.condition(alt.datum.Share >= 0.32,
                        alt.value("white"), alt.value("#173D48")),
)
chart2 = (
    (cells + labels)
    .properties(width="container", height=450,
                title="How does the seasonal mix vary by state?")
    .configure_view(stroke=None)
    .configure_axis(labelFontSize=12, titleFontSize=13, ticks=False,
                    domain=False, labelColor="#344B55", labelPadding=8)
    .configure_title(fontSize=19, anchor="start", color="#173D48", offset=18)
)
display(chart2)


# Run from the notebook's folder or from the website root.
SITE_ROOT = Path.cwd().parent if Path.cwd().name == "python_notebooks" else Path.cwd()
JSON_DIR = SITE_ROOT / "assets" / "json"
JSON_DIR.mkdir(parents=True, exist_ok=True)
chart1.save(str(JSON_DIR / "hw5_bfro_states.json"))
chart2.save(str(JSON_DIR / "hw5_bfro_seasons.json"))
print("Exported:")
print(JSON_DIR / "hw5_bfro_states.json")
print(JSON_DIR / "hw5_bfro_seasons.json")

# Meaningful data checks: no loss of records, no duplicate identifiers,
# and correctly normalized heatmap rows (including the Unknown column).
assert len(df) == len(raw)
assert df["ReportID"].is_unique
assert int(state_class["Reports"].sum()) == len(df)
assert seasonal.groupby("State")["Share"].sum().sub(1).abs().max() < 1e-10
assert int(seasonal["Reports"].sum()) == int(state_totals.head(15)["Total"].sum())
print("Data consistency checks passed.")

