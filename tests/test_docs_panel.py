"""DOCUMENTATION panel (Rom, Nov 27, 2026).

"Create a section called DOCUMENTATION at the bottom of the MAC
page and upload everything there."

The panel sits after the DEMO panel (last before the footer),
collapsed by default like every auxiliary panel, and lazy-loads
the three pre-rendered documents (README / ARCHITECTURE /
DEMO GUIDE) from serve.py's whitelisted /docs/ route on first
open. Static content: run refreshes never auto-expand it.
Screenshots resolve through /assets/ (local originals).
"""
import http.client
import os
import sys
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import serve
from orchestrator.spend import SpendMeter

FRAGMENTS = {
    "readme.html": ("Metatron Agentic Commander",
                    "How Ember interfaces with the deterministic tools",
                    "Feature catalog"),
    "architecture.html": ("Approval-token lifecycle",
                          "MCP discovery merge rules",
                          "Failure modes and honest limits"),
    "demo-guide.html": ("3-minute video script",
                        "Submission checklist"),
}
IMAGES = ("mac-hero.png", "mac-use-cases.png",
          "mac-demo-replay.png", "mac-wizard.png")


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


class TestDocsPanelMarkup(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = read("demo_page.html")

    def test_panel_present_collapsed_at_bottom(self):
        page = self.page
        self.assertIn('<section class="af-panel" id="docPanel">', page)
        # Not open on load (collapsed like every auxiliary panel).
        self.assertNotIn('<section class="af-panel open" id="docPanel">',
                         page)
        # Bottom of the page: after the DEMO panel, before footer.
        i_demo = page.index('id="casesPanel"')
        i_doc = page.index('id="docPanel"')
        i_foot = page.index('<footer class="foot')
        self.assertLess(i_demo, i_doc)
        self.assertLess(i_doc, i_foot)

    def test_panel_header_and_tabs(self):
        page = self.page
        seg = page[page.index('id="docPanel"'):]
        seg = seg[:seg.index("</section>")]
        self.assertIn('class="panel-head coll-head"', seg)
        self.assertIn('<span class="panel-title font-display">'
                      'DOCUMENTATION</span>', seg)
        self.assertIn('<span class="coll-chev">▾</span>', seg)
        self.assertIn('class="coll-body"', seg)
        for tab in ("readme", "architecture", "demo-guide"):
            self.assertIn(f'data-doc="{tab}"', seg, tab)
        self.assertIn('id="docBody"', seg)

    def test_wired_but_never_auto_expanded(self):
        page = self.page
        # Wired into the standard collapse machinery (keyboard +
        # aria come from wireCollapsible) and the docs loader.
        self.assertIn('"docPanel"].forEach(id=>wireCollapsible($(id)))',
                      page)
        self.assertIn("wireDocs();", page)
        self.assertIn("function loadDoc(", page)
        self.assertIn('fetch(BASE+"/docs/"+name+".html")', page)
        # Static docs: maybeExpand stays with the three list
        # panels (1 definition + 8 call sites in their refresh
        # functions) and never sees docPanel.
        self.assertEqual(page.count("maybeExpand("), 9)
        self.assertNotIn('maybeExpand($("docPanel")', page)
        self.assertNotIn('setPanelOpen($("docPanel"),true)', page)


class TestDocsFragments(unittest.TestCase):
    def test_fragments_exist_with_key_headings(self):
        for name, headings in FRAGMENTS.items():
            frag = read(os.path.join("docs_html", name))
            for h in headings:
                self.assertIn(h, frag, f"{name}: {h}")
            # Fragments, not full documents (injected into panel).
            self.assertNotIn("<html", frag, name)

    def test_heading_ids_prefixed_and_anchors_rewritten(self):
        frag = read(os.path.join("docs_html", "readme.html"))
        self.assertIn('id="readme-what-is-mac"', frag)
        self.assertIn('href="#readme-what-is-mac"', frag)
        frag = read(os.path.join("docs_html", "architecture.html"))
        self.assertIn('id="arch-approval-token-lifecycle"', frag)

    def test_cross_doc_links_switch_tabs(self):
        frag = read(os.path.join("docs_html", "readme.html"))
        self.assertIn('data-doc-tab="architecture"', frag)
        self.assertIn('data-doc-tab="demo-guide"', frag)
        self.assertIn('data-doc-anchor="arch-mcp-discovery-merge-rules"',
                      frag)
        frag = read(os.path.join("docs_html", "architecture.html"))
        self.assertIn('data-doc-tab="readme"', frag)
        self.assertIn('data-doc-tab="demo-guide"', frag)

    def test_images_use_local_originals(self):
        frag = read(os.path.join("docs_html", "readme.html"))
        for img in IMAGES:
            self.assertIn(f'data-doc-img="{img}"', frag, img)
            path = os.path.join(ROOT, "assets", img)
            self.assertTrue(os.path.isfile(path), path)
            self.assertGreater(os.path.getsize(path), 10000, img)
        # GitHub-upload names never leak into the page fragments.
        self.assertNotIn("IMG_92", frag)

    def test_mermaid_rendered_as_labelled_source(self):
        frag = read(os.path.join("docs_html", "readme.html"))
        self.assertGreaterEqual(frag.count('class="doc-mermaid"'), 2)
        self.assertIn("MERMAID SOURCE", frag)
        # No CDN scripts anywhere in the fragments.
        for name in FRAGMENTS:
            frag = read(os.path.join("docs_html", name))
            self.assertNotIn("<script", frag, name)


class TestDocsRoute(unittest.TestCase):
    def test_serve_whitelist(self):
        src = read("serve.py")
        self.assertIn('path.startswith("/docs/")', src)
        self.assertIn("DOCS_HTML_FILES", src)
        for name in FRAGMENTS:
            self.assertIn(f'"{name}"', src, name)
        self.assertIn('".png": "image/png"', src)

    def test_docs_and_assets_served(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        svc = serve.DemoService(
            None, SpendMeter(),
            auth_fn=lambda c: (None, 0),
            cap_path=os.path.join(tmp.name, "cap.json"),
            recorded_path=os.path.join(tmp.name, "recorded.json"),
            daily_cap=25)
        server = ThreadingHTTPServer(("127.0.0.1", 0),
                                     serve.make_handler(svc))
        port = server.server_address[1]
        t = threading.Thread(target=server.serve_forever, daemon=True)
        t.start()
        try:
            conn = http.client.HTTPConnection("127.0.0.1", port,
                                              timeout=10)
            for name, headings in FRAGMENTS.items():
                conn.request("GET", "/docs/" + name)
                r = conn.getresponse()
                self.assertEqual(r.status, 200, name)
                body = r.read().decode()
                self.assertIn(headings[0], body, name)
            # Whitelist: anything else under /docs/ is a 404.
            conn.request("GET", "/docs/serve.py")
            r = conn.getresponse()
            self.assertEqual(r.status, 404)
            r.read()
            conn.request("GET", "/docs/../serve.py")
            r = conn.getresponse()
            self.assertEqual(r.status, 404)
            r.read()
            # Screenshots resolve through /assets/.
            for img in IMAGES:
                conn.request("GET", "/assets/" + img)
                r = conn.getresponse()
                self.assertEqual(r.status, 200, img)
                self.assertEqual(r.getheader("Content-Type"),
                                 "image/png", img)
                self.assertTrue(r.read().startswith(b"\x89PNG"), img)
            # The classic page itself carries the panel; "/" now
            # serves the macOS-style shell that embeds it (Nov 29,
            # 2026), so the panel assertion targets /classic and the
            # shell is asserted at "/".
            conn.request("GET", "/classic")
            r = conn.getresponse()
            self.assertEqual(r.status, 200)
            self.assertIn('id="docPanel"', r.read().decode())
            conn.request("GET", "/")
            r = conn.getresponse()
            self.assertEqual(r.status, 200)
            shell = r.read().decode()
            self.assertIn('id="dock"', shell)
            self.assertIn('src: "/classic"', shell)
        finally:
            server.shutdown()


if __name__ == "__main__":
    unittest.main()
