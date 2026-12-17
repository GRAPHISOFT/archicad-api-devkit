"""MkDocs hook: writes the GDL search entries in a form the Doxygen API search can load (assets/gdl-search-data.js)."""
import json
import os

SECTIONS = {
    "docs/reference-guide": "GDL Docs: Reference Guide",
    "docs/features-guide": "GDL Docs: New Features Guide",
    "docs/style-guide": "GDL Docs: Style Guide",
    "docs/other-docs": "GDL Docs: Other Docs",
    "learning": "Learning",
    "tips-and-tricks": "Tips & Tricks",
}


def _section(location):
    for prefix, label in SECTIONS.items():
        if location.startswith(prefix + "/"):
            return label
    return "GDL Center"


def on_post_build(config, **kwargs):
    site_dir = config["site_dir"]
    with open(os.path.join(site_dir, "search", "search_index.json"), encoding="utf-8") as f:
        docs = json.load(f)["docs"]

    page_titles = {d["location"]: d["title"] for d in docs if "#" not in d["location"]}
    entries = []
    for d in docs:
        location = d["location"]
        title = d["title"]
        if not location or location.startswith("#") or not title:
            continue
        # Some "headings" in the converted manual are really long text or code lines; they make poor search results.
        if len(title) > 80 or "<" in title or "=" in title:
            continue
        page = location.split("#")[0]
        if "#" in location:
            scope = page_titles.get(page, _section(page))
        else:
            scope = _section(page)
        entries.append([title, location, scope])

    with open(os.path.join(site_dir, "assets", "gdl-search-data.js"), "w", encoding="utf-8") as f:
        f.write("window.GDL_SEARCH=")
        json.dump(entries, f, ensure_ascii=False, separators=(",", ":"))
        f.write(";\n")
