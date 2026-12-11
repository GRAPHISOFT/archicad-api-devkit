import html
import logging
import posixpath
import re

log = logging.getLogger("mkdocs.hooks.fix_anchors")

ID_RE = re.compile(r'\bid="([^"]+)"')
LINK_RE = re.compile(r'(\]\(|href=")([^)"#\s]+\.md)#([^)"\s]+)')
TAIL_RE = re.compile(r"_(request|command|global)$")

_anchors = {}


def _clean(fragment):
    return html.unescape(fragment).replace("\u200e", "")


def _candidates(fragment):
    # DocBook links use "_request"/"_command"/"_global", the generated anchors use "_gdl..."
    yield fragment
    if TAIL_RE.search(fragment):
        yield TAIL_RE.sub(r"_gdl\1", fragment)


def resolve(fragment, own_ids, anchors_by_file, own_file):
    """Return (file, anchor) of the real anchor for a link fragment, or None."""
    fragment = _clean(fragment)
    for candidate in _candidates(fragment):
        if candidate in own_ids:
            return own_file, candidate
        # anchors are case sensitive in browsers, DocBook ids are not
        for anchor in own_ids:
            if anchor.lower() == candidate.lower():
                return own_file, anchor
    # the target may have been split into several pages
    for candidate in _candidates(fragment):
        found = [
            (file, anchor)
            for file, ids in anchors_by_file.items()
            for anchor in ids
            if anchor.lower() == candidate.lower()
        ]
        if len(found) == 1:
            return found[0]
    return None


def on_files(files, config):
    _anchors.clear()
    for file in files:
        if file.src_uri.endswith(".md"):
            _anchors[file.src_uri] = set(ID_RE.findall(file.content_string))
    return files


def on_page_markdown(markdown, page, config, files):
    page_dir = posixpath.dirname(page.file.src_uri)

    def fix(match):
        prefix, path, fragment = match.groups()
        target = posixpath.normpath(posixpath.join(page_dir, path))
        if target not in _anchors:
            return match.group(0)
        resolved = resolve(fragment, _anchors[target], _anchors, target)
        if resolved is None:
            log.warning("%s: no anchor for %s#%s", page.file.src_uri, path, _clean(fragment))
            return match.group(0)
        file, anchor = resolved
        new_path = path if file == target else posixpath.relpath(file, page_dir)
        return f"{prefix}{new_path}#{anchor}"

    return LINK_RE.sub(fix, markdown)
