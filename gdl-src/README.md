# GDL Center sources

Sources of the GDL Center section (GDL Docs, Learning, Tips & Tricks), published at
https://graphisoft.github.io/archicad-api-devkit/gdl/

- Edit Markdown under `gdl-src/docs/` and open a PR. After merge, the *Build GDL Center* workflow
  rebuilds `docs/gdl/`. It can also be run manually (Actions > Build GDL Center > Run workflow).
- Local build: `pip install -r requirements.txt && mkdocs build` (run in this folder; output goes to `../docs/gdl`).
- Do not edit `docs/gdl/` by hand: it is generated.

The workflow requires the repository Actions secret `GDL_PUBLISH_TOKEN`: a fine-grained personal
access token with Contents read and write access to this repository and permission to push to
`main`. Its generated-site commit triggers the existing branch-based GitHub Pages deployment.
Keep the token valid and renew the secret before it expires.

## For whoever publishes the API (Doxygen) documentation

`docs/gdl/` and `docs/.nojekyll` must survive publishing. Replace the old "wipe `docs/` and copy" step with:

    rsync -a --delete --exclude='gdl/' --exclude='.nojekyll' <doxygen_output>/ docs/

The sidebar entry "GDL Center" (with GDL Docs, Learning, Tips & Tricks) is added by `docs/gdl/assets/gdl-nav.js`,
which extends Doxygen's `NAVTREE`. Doxygen regenerates `navtreedata.js` on every run, so add this line to the
`HTML_HEADER` template, directly after the `navtreedata.js` script tag (the script is idempotent):

    <script type="text/javascript" src="gdl/assets/gdl-nav.js"></script>

(The currently committed `docs/navtreedata.js` has the same code appended as a stop-gap; the header line makes it permanent.)
If `docs/gdl/` is ever lost, restore it by running the *Build GDL Center* workflow.
