"""MCP Bus tool discovery for the Ember Orchestrator (Nov 26, 2026).

Direction 1 of the Ember<->MCP wiring: instead of relying only on the
hand-maintained static catalog (tools/catalog.json), the live
HttpCubeTools asks the Metatron MCP Bus for `tools/list` at startup
(and refreshes on a TTL), generates Ember's function-calling schemas
from the returned JSON Schemas, and routes executions through
`tools/call`. New Cube capabilities on the bus become available to
Ember automatically.

Eligibility guardrails (hackathon: Ember is the ONLY AI in the path):
  - ALLOWLIST (review fix, Nov 28, 2026): discovery is fail-closed.
    Only tools the caller has classified as read-only (the
    `allowlist` argument — cube_tools passes READ_TOOLS) are
    exposed to Ember. A NEW bus tool stays hidden until a human
    classifies it; discovery alone never grants access, and bus
    tools execute without the single-use approval token that
    gates local writes, so default-allow would be an ungated
    write path the day a write tool lands on the bus.
  - EXCLUDED_BUS_TOOLS are never exposed to Ember, even though the
    bus lists them: create_ticket (Axion auto-triage),
    knowledge_search (embedding model), ask_cube (calls Axion).
  - SELF_TOOL_PREFIX tools (ember_*, Ember's own bus surface from
    Direction 2) are never exposed to Ember — Ember does not call
    itself.

Fallback: any discovery failure (bus unreachable, bad payload, auth)
returns None and the caller uses the static catalog, so the demo
never dies because the bus is down. The failure is logged to stderr.
"""
from __future__ import annotations

import json
import sys
import urllib.request

# Bus tools that must NEVER reach Ember (non-Ember models on the Cube
# side). Enforced here AND by the static catalog's absence of them.
EXCLUDED_BUS_TOOLS = {"create_ticket", "knowledge_search", "ask_cube"}

# Ember's own tools on the bus (Direction 2) — Ember never calls itself.
SELF_TOOL_PREFIX = "ember_"

# Cap discovered descriptions so a verbose bus tool cannot blow up
# Ember's prompt. The bus's own descriptions are far shorter.
DESC_CAP = 240


def _log(msg: str) -> None:
    print(f"mcp-discovery: {msg}", file=sys.stderr, flush=True)


def _fetch_tools_list(mcp_url: str, api_key: str,
                      timeout: float = 10) -> list[dict]:
    """Raw MCP tools/list call. Raises on any transport/RPC failure."""
    body = {"jsonrpc": "2.0", "id": 1, "method": "tools/list",
            "params": {}}
    req = urllib.request.Request(
        mcp_url, data=json.dumps(body).encode(), method="POST",
        headers={"Content-Type": "application/json",
                 "X-API-Key": api_key,
                 "User-Agent": "ember-orchestrator/mcp-discovery"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        payload = json.load(r)
    if payload.get("error"):
        raise RuntimeError(
            "tools/list RPC error: "
            + str((payload["error"] or {}).get("message"))[:200])
    tools = (payload.get("result") or {}).get("tools")
    if not isinstance(tools, list):
        raise RuntimeError("tools/list returned no tools array")
    return tools


def _to_ember_schema(tool: dict,
                     allowlist: set[str] | None = None) -> dict | None:
    """One bus tool -> Ember function-calling schema, or None if the
    entry is malformed, excluded, or not on the read allowlist."""
    if not isinstance(tool, dict):
        return None
    name = str(tool.get("name") or "").strip()
    if not name or name in EXCLUDED_BUS_TOOLS \
            or name.startswith(SELF_TOOL_PREFIX):
        return None
    if allowlist is not None and name not in allowlist:
        return None
    schema = tool.get("inputSchema")
    if not isinstance(schema, dict) or schema.get("type") != "object":
        schema = {"type": "object", "properties": {}}
    # Copy so callers can merge without mutating the bus payload.
    schema = json.loads(json.dumps(schema))
    schema.setdefault("properties", {})
    return {"name": name,
            "description": str(tool.get("description") or "")[:DESC_CAP],
            "parameters": schema}


def discover_bus_tools(mcp_url: str, api_key: str,
                       timeout: float = 10,
                       fetch_fn=None,
                       allowlist: set[str] | None = None) -> list[dict] | None:
    """Discover Ember-eligible bus tools as Ember schemas.

    Returns the filtered schema list, or None on any failure (the
    caller falls back to the static catalog). `fetch_fn` is
    injectable for tests: fetch_fn(mcp_url, api_key, timeout) ->
    raw tools list.

    Fail-closed (review fix, Nov 28, 2026): without an `allowlist`
    of human-classified read tools, discovery exposes nothing.
    Bus tools not on the allowlist stay hidden until classified —
    discovery never grants access on its own.
    """
    if allowlist is None:
        _log("no read allowlist supplied — discovery disabled "
             "(fail-closed), falling back to the static catalog")
        return None
    fetch = fetch_fn or _fetch_tools_list
    try:
        raw = fetch(mcp_url, api_key, timeout)
    except Exception as e:  # noqa: BLE001 — fallback is the point
        _log(f"discovery failed ({type(e).__name__}: {e}) — "
             "falling back to the static catalog")
        return None
    schemas = []
    seen = set()
    hidden = []
    for tool in raw:
        schema = _to_ember_schema(tool, allowlist)
        if schema is None:
            name = str((tool or {}).get("name") or "").strip()
            if name and name not in EXCLUDED_BUS_TOOLS \
                    and not name.startswith(SELF_TOOL_PREFIX):
                hidden.append(name)
            continue
        if schema["name"] in seen:
            continue
        seen.add(schema["name"])
        schemas.append(schema)
    if not schemas:
        _log("discovery returned no eligible tools — falling back "
             "to the static catalog")
        return None
    _log(f"discovered {len(schemas)} eligible bus tools "
         f"(excluded: {sorted(EXCLUDED_BUS_TOOLS)} + {SELF_TOOL_PREFIX}*)")
    if hidden:
        _log(f"hidden unclassified bus tools (classify as read to "
             f"expose): {sorted(set(hidden))}")
    return schemas


def merge_schemas(local: list[dict], discovered: list[dict],
                  local_only_names: set[str]) -> list[dict]:
    """Effective Ember schema list: Ember-local tools (gated writes +
    local reads, from the static catalog) + discovered bus tools.

    For a tool present in both, the discovered schema wins, except
    `required` is unioned with the static catalog's hand-tuned
    required fields (the bus marks required heuristically). Order:
    local tools in catalog order first, then discovered-only tools
    in bus order.
    """
    discovered_by_name = {s["name"]: s for s in discovered}
    out: list[dict] = []
    emitted: set[str] = set()
    for schema in local:
        name = schema["name"]
        if name in local_only_names or name not in discovered_by_name:
            out.append(schema)
        else:
            merged = dict(discovered_by_name[name])
            params = dict(merged.get("parameters") or {})
            required = list(params.get("required") or [])
            for field in (schema.get("parameters") or {}).get(
                    "required") or []:
                if field not in required:
                    required.append(field)
            if required:
                params["required"] = required
            merged["parameters"] = params
            out.append(merged)
        emitted.add(name)
    for schema in discovered:
        if schema["name"] not in emitted:
            out.append(schema)
            emitted.add(schema["name"])
    return out
