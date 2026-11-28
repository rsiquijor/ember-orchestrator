#!/usr/bin/env python3
"""Render the MAC markdown docs to HTML fragments for the demo page.

Build-time only (Rom, Nov 27, 2026): the DOCUMENTATION panel at the
bottom of demo_page.html lazy-loads these fragments from serve.py's
/docs/ route. The service itself stays stdlib-only — this script is
run by hand (with the `markdown` package installed) whenever the
docs change, and the generated fragments are committed.

  /tmp/docsvenv/bin/python build_docs_html.py

Inputs : README.md, docs/ARCHITECTURE.md, docs/DEMO-GUIDE.md
Outputs: docs_html/readme.html, docs_html/architecture.html,
         docs_html/demo-guide.html  (bare fragments, no <html> shell)

Post-processing for in-page reading:
  - heading ids get a per-doc prefix (readme-/arch-/demo-) using
    GitHub's slug algorithm, and in-doc #anchor links are rewritten
    to match, so each doc's table of contents works inside the panel;
  - links between the three docs become tab switches
    (data-doc-tab / data-doc-anchor, wired by the page JS);
  - other relative links point at the GitHub repo;
  - external links open in a new tab;
  - screenshot <img> tags carry data-doc-img="<file>" (the page JS
    resolves them against the service's /assets/ route, honouring
    the apex-door BASE prefix) — local originals, not GitHub names;
  - Mermaid fences become labelled source blocks (no CDN scripts);
  - task-list markers [x]/[ ] become ☑/☐.
"""
import html
import os
import re
import sys

import markdown

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(ROOT, "docs_html")
GITHUB_BLOB = "https://github.com/rsiquijor/ember-orchestrator/blob/main/"

# (source path, output name, id prefix, tab name)
DOCS = [
    ("README.md", "readme.html", "readme", "readme"),
    (os.path.join("docs", "ARCHITECTURE.md"), "architecture.html",
     "arch", "architecture"),
    (os.path.join("docs", "DEMO-GUIDE.md"), "demo-guide.html",
     "demo", "demo-guide"),
]
TAB_BY_BASENAME = {
    "README.md": "readme",
    "ARCHITECTURE.md": "architecture",
    "DEMO-GUIDE.md": "demo-guide",
}
# GitHub-upload names -> local originals (served from assets/).
IMG_MAP = {
    "IMG_9248.png": "mac-hero.png",
    "IMG_9249.png": "mac-use-cases.png",
    "IMG_9250.png": "mac-demo-replay.png",
    "IMG_9251.png": "mac-wizard.png",
}


def gh_slug(text):
    """GitHub's heading-anchor slug algorithm."""
    text = html.unescape(re.sub(r"<[^>]+>", "", text)).strip().lower()
    text = re.sub(r"[^\w\- ]", "", text, flags=re.UNICODE)
    return text.replace(" ", "-")


def prefix_headings(fragment, prefix):
    """Give every heading a prefixed id; return (html, slug set)."""
    slugs = {}
    used = set()

    def repl(m):
        tag, attrs, inner = m.group(1), m.group(2) or "", m.group(3)
        base = gh_slug(inner)
        slug, n = base, 0
        while slug in used:
            n += 1
            slug = f"{base}-{n}"
        used.add(slug)
        slugs.setdefault(base, slug)
        full = f"{prefix}-{slug}"
        if 'id="' in attrs:
            attrs = re.sub(r'id="[^"]*"', f'id="{full}"', attrs)
        else:
            attrs += f' id="{full}"'
        return f"<{tag}{attrs}>{inner}</{tag}>"

    out = re.sub(r"<(h[1-6])((?:\s[^>]*)?)>(.*?)</\1>", repl,
                 fragment, flags=re.S)
    return out, slugs


def rewrite_links(fragment, prefix, slugs, src_dir):
    def repl(m):
        href = m.group(1)
        if href.startswith(("http://", "https://", "mailto:")):
            return f'href="{href}" target="_blank" rel="noopener"'
        if href.startswith("#"):
            anchor = href[1:]
            if anchor in slugs:
                return f'href="#{prefix}-{slugs[anchor]}"'
            return m.group(0)
        path, _, anchor = href.partition("#")
        base = os.path.basename(path)
        if base in TAB_BY_BASENAME:
            tab = TAB_BY_BASENAME[base]
            tab_prefix = {"readme": "readme", "architecture": "arch",
                          "demo-guide": "demo"}[tab]
            extra = (f' data-doc-anchor="{tab_prefix}-{anchor}"'
                     if anchor else "")
            return f'href="#" data-doc-tab="{tab}"{extra}'
        # Any other relative link -> the file on GitHub.
        rel = os.path.normpath(os.path.join(src_dir, path)) \
            if src_dir else os.path.normpath(path)
        url = GITHUB_BLOB + rel.replace(os.sep, "/")
        if anchor:
            url += "#" + anchor
        return f'href="{url}" target="_blank" rel="noopener"'

    return re.sub(r'href="([^"]+)"', repl, fragment)


def rewrite_images(fragment):
    def repl(m):
        attrs = m.group(1)
        src_m = re.search(r'src="([^"]+)"', attrs)
        if not src_m:
            return m.group(0)
        src = src_m.group(1)
        if src.startswith(("http://", "https://")):
            return m.group(0).replace("<img", '<img loading="lazy"', 1)
        name = IMG_MAP.get(os.path.basename(src), os.path.basename(src))
        attrs = attrs.replace(src_m.group(0), f'data-doc-img="{name}"')
        return f'<img loading="lazy"{attrs}>'

    return re.sub(r"<img([^>]*)>", repl, fragment)


def wrap_mermaid(fragment):
    def repl(m):
        return ('<div class="doc-mermaid">'
                '<div class="doc-mermaid-tag">📐 DIAGRAM · MERMAID '
                'SOURCE — renders as a diagram on GitHub</div>'
                f"<pre><code>{m.group(1)}</code></pre></div>")

    return re.sub(r'<pre><code class="language-mermaid">(.*?)</code></pre>',
                  repl, fragment, flags=re.S)


def render(src_rel, prefix):
    with open(os.path.join(ROOT, src_rel), encoding="utf-8") as f:
        md = f.read()
    fragment = markdown.markdown(
        md, extensions=["tables", "fenced_code", "sane_lists"])
    fragment, slugs = prefix_headings(fragment, prefix)
    src_dir = os.path.dirname(src_rel)
    fragment = rewrite_links(fragment, prefix, slugs, src_dir)
    fragment = rewrite_images(fragment)
    fragment = wrap_mermaid(fragment)
    fragment = fragment.replace("<li>[x] ", "<li>☑ ")
    fragment = fragment.replace("<li>[ ] ", "<li>☐ ")
    return fragment


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for src_rel, out_name, prefix, _tab in DOCS:
        fragment = render(src_rel, prefix)
        header = (f"<!-- generated by build_docs_html.py from "
                  f"{src_rel} — do not edit by hand -->\n")
        out_path = os.path.join(OUT_DIR, out_name)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(header + fragment + "\n")
        print(f"{src_rel} -> docs_html/{out_name} "
              f"({os.path.getsize(out_path)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
