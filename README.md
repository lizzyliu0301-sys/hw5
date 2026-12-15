# HW5 BFRO Jekyll project

Author: Shiqi Liu.

This site uses the course-provided online_cv_public-main template (original
portfolYOU theme, MIT license), retaining its default/page layouts, navbar,
footer, button include, CSS/Sass, custom_js mechanism, and template marker.
The plot libraries are pinned to Vega 5.30.0, Vega-Lite 5.20.1, and Vega-Embed
6.26.0 to match the exported Altair 5 specifications.

Upload this directory's **contents** into the root of
lizzyliu0301-sys/lizzyliu0301-sys.github.io, preserving paths. Set GitHub Pages
to Deploy from a branch, main, /(root). The expected project address after a
successful deployment is https://lizzyliu0301-sys.github.io/projects/hw5-bfro/.

The analysis notebook reads the course data from its URL. Run all cells to
regenerate both JSON files. Run it from python_notebooks/ or from the site root.
The notebook is excluded from Jekyll processing but remains viewable on GitHub.

Existing index.html and Index.html are excluded so they do not collide with the
new Jekyll-generated homepage; they do not need to be deleted. The configuration
should be merged with any other existing Jekyll projects before use on an already
configured site. This package does not push or publish changes automatically.

Data: https://raw.githubusercontent.com/UIUC-iSchool-DataViz/is445_data/main/bfro_reports_fall2022.csv
Definitions: https://www.bfro.net/gdb/classify.asp
Template: https://github.com/UIUC-iSchool-DataViz/is445_data/tree/main/online_repo_zip
Theme license: LICENSE.md
