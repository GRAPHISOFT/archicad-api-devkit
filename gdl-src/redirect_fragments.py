import re
from pathlib import Path

from mkdocs.plugins import event_priority
from mkdocs_redirects.plugin import get_html_path


@event_priority(-100)
def on_post_build(config):
    redirects = config["plugins"]["redirects"].config["redirect_maps"]
    for source, destination in redirects.items():
        if "#" not in destination:
            continue
        path = Path(config["site_dir"]) / get_html_path(source, config["use_directory_urls"])
        html = path.read_text(encoding="utf-8")
        html, count = re.subn(
            r'location\.href="([^"]*)"\+\(anchor\?"#"\+anchor:""\)',
            r'var target="\1";location.href=anchor?target.split("#")[0]+"#"+anchor:target',
            html,
        )
        if count != 1:
            raise ValueError(f"Unexpected redirect template in {path}")
        path.write_text(html, encoding="utf-8")
