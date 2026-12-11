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

To link to the GDL Center from the Doxygen landing page, add a "GDL" entry (`gdl/index.html`) through
`HTML_HEADER`, `HTML_EXTRA_FILES` or the layout file, so it survives regeneration.
If `docs/gdl/` is ever lost, restore it by running the *Build GDL Center* workflow.
