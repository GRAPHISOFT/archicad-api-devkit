import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from mkdocs_redirects.plugin import HTML_TEMPLATE, get_html_path

from redirect_fragments import on_post_build


class RedirectFragmentsTest(unittest.TestCase):
    def test_only_redirects_with_fallback_fragments_are_changed(self):
        redirects = {"old.md": "new.md#fallback", "other.md": "new.md"}
        with tempfile.TemporaryDirectory() as site_dir:
            for source in redirects:
                path = Path(site_dir) / get_html_path(source, True)
                path.parent.mkdir(parents=True)
                path.write_text(HTML_TEMPLATE.format(url="../new/#fallback"), encoding="utf-8")

            on_post_build({
                "plugins": {"redirects": SimpleNamespace(config={"redirect_maps": redirects})},
                "site_dir": site_dir,
                "use_directory_urls": True,
            })

            changed = (Path(site_dir) / "old/index.html").read_text(encoding="utf-8")
            unchanged = (Path(site_dir) / "other/index.html").read_text(encoding="utf-8")
            self.assertIn('location.href=anchor?target.split("#")[0]+"#"+anchor:target', changed)
            self.assertEqual(unchanged, HTML_TEMPLATE.format(url="../new/#fallback"))

    def test_unexpected_template_fails_build(self):
        with tempfile.TemporaryDirectory() as site_dir:
            path = Path(site_dir) / "old.html"
            path.write_text("unexpected template", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Unexpected redirect template"):
                on_post_build({
                    "plugins": {"redirects": SimpleNamespace(
                        config={"redirect_maps": {"old.md": "new.md#fallback"}}
                    )},
                    "site_dir": site_dir,
                    "use_directory_urls": False,
                })


if __name__ == "__main__":
    unittest.main()
