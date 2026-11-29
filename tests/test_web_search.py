"""web_search (Rom, Nov 29, 2026): 'Search the internet for answer.'

Deterministic DuckDuckGo fetch+parse (no model, no key), cited
results, verifier requires citable URLs. Fixture tools + stub
planner keep the whole suite at $0.
"""
import json
import os
import unittest

from orchestrator import cube_tools
from orchestrator.cube_tools import (ApprovalTokens, FixtureCubeTools,
                                     LOCAL_ONLY_TOOLS, _parse_bing_results,
                                     _parse_ddg_results, _relevant,
                                     _shape_wikipedia)
from orchestrator.ember_client import StubEmberClient
from orchestrator.orchestrator import Orchestrator, SYSTEM_PROMPT
from orchestrator.spend import SpendMeter
from orchestrator.verifier import verify_trace

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DDG_PAGE = """
<html><body>
<div class="result">
 <a class="result__a" href="//duckduckgo.com/l/?uddg=https%3A%2F%2Fkubernetes.io%2Freleases%2F&amp;rut=abc">Releases - Kubernetes</a>
 <a class="result__snippet" href="#">Latest Kubernetes release notes and version history.</a>
</div>
<div class="result">
 <a class="result__a" href="//duckduckgo.com/l/?uddg=https%3A%2F%2Fgithub.com%2Fkubernetes%2Fkubernetes%2Freleases&amp;rut=def">Releases - kubernetes/kubernetes</a>
 <a class="result__snippet" href="#">GitHub releases for Kubernetes.</a>
</div>
</body></html>
"""


def make_orchestrator():
    tokens = ApprovalTokens()
    tools = FixtureCubeTools(tokens)
    meter = SpendMeter(state_path=None, rate_input_per_1k=0.0001,
                       rate_output_per_1k=0.0005)
    return Orchestrator(StubEmberClient(), tools, meter, tokens), tools


class TestFixtureTool(unittest.TestCase):
    def test_fixture_results_echo_query(self):
        tools = FixtureCubeTools(ApprovalTokens())
        out = tools.web_search("kubernetes latest version", 2)
        self.assertEqual(out["count"], 2)
        self.assertEqual(out["query"], "kubernetes latest version")
        for r in out["results"]:
            self.assertTrue(r["url"].startswith("https://"))
            self.assertIn("kubernetes latest version", r["title"])

    def test_empty_query_rejected(self):
        tools = FixtureCubeTools(ApprovalTokens())
        with self.assertRaises(ValueError):
            tools.web_search("   ")

    def test_dispatch_via_call(self):
        tools = FixtureCubeTools(ApprovalTokens())
        out = tools.call("web_search", {"query": "ansible 2.18 release"})
        self.assertGreaterEqual(out["count"], 1)

    def test_local_only_not_gated(self):
        self.assertIn("web_search", LOCAL_ONLY_TOOLS)
        self.assertNotIn("web_search", cube_tools.GATED_TOOLS)


class TestDdgParser(unittest.TestCase):
    def test_unwraps_redirect_and_pairs_snippets(self):
        out = _parse_ddg_results(DDG_PAGE, 5)
        self.assertEqual(len(out), 2)
        self.assertEqual(out[0]["url"], "https://kubernetes.io/releases/")
        self.assertEqual(out[0]["title"], "Releases - Kubernetes")
        self.assertIn("release notes", out[0]["snippet"])
        self.assertEqual(
            out[1]["url"],
            "https://github.com/kubernetes/kubernetes/releases")

    def test_limit_respected(self):
        self.assertEqual(len(_parse_ddg_results(DDG_PAGE, 1)), 1)

    def test_garbage_page_yields_no_results(self):
        self.assertEqual(_parse_ddg_results("<html>nope</html>", 5), [])


BING_PAGE = """
<html><body><ol>
<li class="b_algo" data-id iid=SERP.1>
 <h2><a target="_blank" href="https://www.bing.com/ck/a?!&amp;&amp;p=xyz&amp;u=a1aHR0cHM6Ly9rdWJlcm5ldGVzLmlvL3JlbGVhc2VzLw&amp;ntb=1">Releases - Kubernetes</a></h2>
 <div class="b_caption"><p class="b_lineclamp2">Latest Kubernetes release notes.</p></div>
</li>
<li class="b_algo" data-id iid=SERP.2>
 <h2><a target="_blank" href="https://www.bing.com/ck/a?!&amp;&amp;p=abc&amp;u=a1aHR0cHM6Ly9naXRodWIuY29tL2t1YmVybmV0ZXM&amp;ntb=1">kubernetes/kubernetes</a></h2>
 <div class="b_caption"><p>Production-grade container orchestration.</p></div>
</li>
</ol></body></html>
"""


class TestBingParser(unittest.TestCase):
    def test_unwraps_base64_redirect(self):
        out = _parse_bing_results(BING_PAGE, 5)
        self.assertEqual(len(out), 2)
        self.assertEqual(out[0]["url"], "https://kubernetes.io/releases/")
        self.assertEqual(out[0]["title"], "Releases - Kubernetes")
        self.assertIn("release notes", out[0]["snippet"])
        self.assertEqual(out[1]["url"], "https://github.com/kubernetes")

    def test_limit_respected(self):
        self.assertEqual(len(_parse_bing_results(BING_PAGE, 1)), 1)


class TestWikipediaShaper(unittest.TestCase):
    def test_shapes_search_json(self):
        data = {"query": {"search": [
            {"title": "Kubernetes",
             "snippet": "Kubernetes is an <span>open-source</span> system."},
            {"title": "Helm (package manager)", "snippet": "Helm charts."},
        ]}}
        out = _shape_wikipedia(data, 5)
        self.assertEqual(out[0]["url"],
                         "https://en.wikipedia.org/wiki/Kubernetes")
        self.assertEqual(out[0]["snippet"],
                         "Kubernetes is an open-source system.")
        self.assertIn("Helm_%28package_manager%29", out[1]["url"])


class TestRelevanceGate(unittest.TestCase):
    def test_off_topic_results_filtered(self):
        # The Nov 29 live failure: Bing served Zoom results for a
        # Kubernetes query from the box's datacenter IP.
        results = [
            {"title": "Zoom Developer Forum", "url": "https://devforum.zoom.us",
             "snippet": "Zoom meeting SDK questions."},
            {"title": "Kubernetes Releases", "url": "https://kubernetes.io",
             "snippet": "Latest Kubernetes version downloads."},
        ]
        out = _relevant(results, "latest Kubernetes version release")
        self.assertEqual([r["title"] for r in out], ["Kubernetes Releases"])

    def test_all_filtered_when_none_match(self):
        results = [{"title": "Zoom", "url": "https://zoom.us",
                    "snippet": "Video meetings."}]
        self.assertEqual(_relevant(results, "kubernetes version"), [])

    def test_stopword_only_query_passes_through(self):
        results = [{"title": "Anything", "url": "https://x", "snippet": ""}]
        self.assertEqual(_relevant(results, "what is the latest"), results)


class TestStubPlannerAndPrompt(unittest.TestCase):
    def test_stub_routes_search_phrasing(self):
        orch, _ = make_orchestrator()
        plan = orch.propose(
            "Search the internet for the latest Kubernetes version.")
        names = [s["name"] for s in plan["steps"]]
        self.assertEqual(names, ["web_search"])
        self.assertIn("Kubernetes", plan["steps"][0]["arguments"]["query"])

    def test_system_prompt_citation_rule(self):
        self.assertIn("web_search", SYSTEM_PROMPT)
        self.assertIn("citing the source URLs", SYSTEM_PROMPT)

    def test_staged_walk_verifies(self):
        orch, _ = make_orchestrator()
        plan = orch.propose("Search online for Ansible 2.18 release notes.")
        orch.execute_plan(plan["id"])
        checks = orch.check_plan(plan["id"])["verification"]
        self.assertTrue(all(c["ok"] for c in checks), checks)
        done = orch.summarize_plan(plan["id"])
        self.assertTrue(done["final_text"])


class TestVerifier(unittest.TestCase):
    def test_cited_results_pass(self):
        trace = [{"tool": "web_search", "arguments": {"query": "x"},
                  "result": {"count": 1, "results": [
                      {"title": "t", "url": "https://example.org",
                       "snippet": "s"}]}}]
        checks = verify_trace(trace, FixtureCubeTools(ApprovalTokens()))
        self.assertTrue(checks[0]["ok"])

    def test_empty_results_fail_with_fix(self):
        trace = [{"tool": "web_search", "arguments": {"query": "x"},
                  "result": {"count": 0, "results": []}}]
        checks = verify_trace(trace, FixtureCubeTools(ApprovalTokens()))
        self.assertFalse(checks[0]["ok"])
        self.assertIn("broader", checks[0]["fix"])


class TestCatalog(unittest.TestCase):
    def test_catalog_entry_and_version(self):
        with open(os.path.join(ROOT, "tools", "catalog.json")) as f:
            cat = json.load(f)
        self.assertEqual(len(cat["tools"]), 36)
        self.assertEqual(cat["version"], "1.4.0-web")
        entry = next(t for t in cat["tools"] if t["name"] == "web_search")
        self.assertIn("query", entry["parameters"]["properties"])


if __name__ == "__main__":
    unittest.main()
