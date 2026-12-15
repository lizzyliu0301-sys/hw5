---
name: "Where and when are Bigfoot reports recorded?"
tools: [Python, Altair, Vega-Lite]
image: assets/pngs/hw5-bfro-preview.png
description: "Explore state rankings and seasonal composition in a BFRO reporting archive."
permalink: /projects/hw5-bfro/
custom_js:
  - vega.min
  - vega-lite.min
  - vega-embed.min
  - justcharts
---

<style>
.bfro-intro {background:#edf5f4;border-left:5px solid #177e89;padding:20px 24px;border-radius:8px;margin:24px 0;}
.bfro-note {font-size:0.94rem;color:#465c65;line-height:1.65;}
vegachart {display:block;width:100%;min-height:470px;margin:24px 0 12px;}
.vega-embed {width:100%;}
.vega-bindings {display:flex;flex-wrap:wrap;gap:12px 24px;margin-top:16px;padding:14px;background:#f2f6f6;border-radius:8px;font-size:14px;}
.vega-bind input,.vega-bind select {margin-left:8px;}
.bfro-links {display:flex;flex-wrap:wrap;gap:14px;margin:24px 0;}
</style>

# Where and when are Bigfoot reports recorded?

**Shiqi Liu · IS445 · Homework 5**

<div class="bfro-intro">
  <strong>A pattern in reports is not proof of a creature.</strong><br>
  This page explores 4,747 records from the course's BFRO reports dataset.
  Compare how reports are distributed across states, then examine their seasonal mix.
</div>

## 1. Where are reports concentrated?

Use the classification dropdown and Top N slider below the chart. Choosing a
class recalculates the counts and the ranking; the seasonal chart remains independent.

<vegachart schema-url="{{ '/assets/json/hw5_bfro_states.json' | relative_url }}" style="width:100%"></vegachart>

The first visualization compares the number of BFRO archive reports across states,
with Washington leading the full dataset at 563 reports. Horizontal bars make
long state names readable, and a zero-based linear x-axis supports direct
comparison of counts. State is encoded as nominal (`N`), while report count and
rank are quantitative (`Q`); a single teal color avoids implying an additional
variable or a scale of credibility. I first aggregated the data by state and
classification in pandas, then used Vega-Lite transformations to filter,
reaggregate, rank, and display the requested number of states. The ranking
describes the archive's geographic distribution, not the probability of an
encounter, because it does not control for population, outdoor activity, or
reporting effort.

## 2. Does the seasonal mix vary by state?

The 15 states below are selected using their totals across all report classes.
Each row sums to 100% before rounding, including the Unknown category.

<vegachart schema-url="{{ '/assets/json/hw5_bfro_seasons.json' | relative_url }}" style="width:100%"></vegachart>

The second visualization compares the seasonal composition of reports in the 15
states with the largest overall totals. Season is an ordinal (`O`) field displayed
in a consistent Spring-to-Winter order followed by Unknown, state is nominal
(`N`), and the within-state report share is quantitative (`Q`). A sequential
teal-blue color scale from 0% to 60% represents increasing shares, while labels
show rounded percentages and tooltips retain exact counts and one-decimal
percentages. I completed missing state-season combinations with zero counts and
divided each cell by all reports from that state, including Unknown; this makes
seasonal composition comparable despite different state totals. Summer accounts
for the largest seasonal total in the full archive, with 1,765 reports, but this
pattern could reflect people's seasonal outdoor activity or reporting practices
and should not be interpreted as evidence of animal behavior.

### How the interaction helps

The classification dropdown filters the first chart and recalculates both state
totals and their ranking. The Top N slider changes how many ranked states are
shown, making it possible to focus on leaders or inspect a broader comparison.
These controls change the data displayed rather than only zooming or showing
tooltips, and their behavior is preserved in the exported Vega-Lite JSON. The
second chart remains a fixed reference based on all classes; it is intentionally
independent of the first chart's controls. Reset the dropdown to All classes and
the slider to 15 to return to the initial view.

### Data and interpretation notes

Both charts retain all source rows relevant to their displayed states, including
950 reports without a precise date. The supplied season field is used directly,
and 91 reports with an Unknown season remain visible in the heatmap's denominator.
The records are self-selected reports, not a population-adjusted sample or verified
unique encounters.

BFRO's Class A/B/C labels describe the circumstances and potential for
misinterpretation of reports. Class B can include unclear visual or sound-only
accounts, and Class C includes many indirect or historical accounts. The labels
are not a numerical scale of probability. See the
[BFRO classification explanation](https://www.bfro.net/gdb/classify.asp).

The source is the [IS445 course dataset repository](https://github.com/UIUC-iSchool-DataViz/is445_data).
Both visualizations were created for this page using the Python notebook linked below.

## Search the data & methods

<div class="bfro-links">
{% include elements/button.html link="https://raw.githubusercontent.com/UIUC-iSchool-DataViz/is445_data/main/bfro_reports_fall2022.csv" text="The Data" %}
{% include elements/button.html link="https://github.com/lizzyliu0301-sys/lizzyliu0301-sys.github.io/blob/main/python_notebooks/HW5_BFRO_Analysis.ipynb" text="The Analysis" %}
</div>
