# Validation

- All five notebook code cells executed sequentially in a fresh IPython process
  with Python 3.12, pandas 2.2.3, and Altair 5.5.0. No cell raised an error.
- Source URL loaded successfully: 4,747 rows and 29 columns. All report IDs are
  unique. State/season/class fields are complete; 950 missing precise dates are
  retained because those dates are not required for the two charts.
- State/class counts sum to all 4,747 rows. Heatmap shares sum to one within each
  displayed state, including Unknown. Zero-count cells are explicitly represented.
- Both exported chart specifications validated and rendered to PNG with Vega-Lite.
  The PNGs were inspected for legible labels, color, ordering, and chart bounds.
- The actual Vega JavaScript runtime executed 12 combinations (All classes / A / B /
  C, each with Top N 5 / 15 / 25). Every displayed state/count matched a direct
  aggregation of the source CSV.
- The saved notebook includes chart JSON and PNG outputs so GitHub can show static
  previews; rerunning cells creates interactive notebook outputs.
- Project front matter, collection/permalink settings, local script paths, source
  button, and GitHub notebook button were checked.
- The course template's default/page layouts, attribution, and template ID remain.

Limitations: this environment could not start a full Jupyter TCP kernel or a
browser, so it used sequential IPython execution and the real Vega runtime for
verification. Ruby/Jekyll was unavailable; a full GitHub Pages build and live URL
have not been tested. After uploading, use the deployment checklist in the Chinese
README and verify that the Pages build succeeds and both controls work in-browser.
