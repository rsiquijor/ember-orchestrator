# MAC Demo Guide — judging map, video script, submission checklist

Companion to the [README](../README.md) and [ARCHITECTURE.md](ARCHITECTURE.md). This guide maps the 22 demos to the Muse Ember Hackathon judging criteria, gives the refreshed 3-minute video script for the current build, and tracks the submission checklist.

**Contents**

- [How to run the demos](#how-to-run-the-demos)
- [The 22 demos mapped to judging criteria](#the-22-demos-mapped-to-judging-criteria)
- [3-minute video (v4 — Digi-Cortex cut)](#3-minute-video-v4--digi-cortex-cut)
- [Submission checklist](#submission-checklist)

---

## How to run the demos

Open **[ember.metatroncube.online](https://ember.metatroncube.online)** — it opens on the macOS-style shell (dock: MAC · Classic View · Tools · Documentation · Demo Guide · Architecture · About). The classic page is at **`/classic`**; the chat is **Classic View** (2nd dock icon, also `/chat`). The **About** window plays the 3-minute demo video.

- **▶ Recorded** — replays a real run (recorded Nov 27–29, 2026) beat by beat: prompt → plan → approval → execution → verification → summary → next steps. Free, no login. This is the fastest way for a judge to see everything.
- **⚡ Live** — runs Ember now against the live Cube (Cube login, Operator+). Live runs are metered; each costs a fraction of a cent. To run live demo, login as operator@metatroncube.online with password 'Operator' — the same line is shown in cyan at the prompt on the Full UI and in the Classic UI (Chat) greeting.
- **Chips** under USE CASES (classic page) load a prompt into the composer — editable, never auto-run. Press **CHECK** to propose. In the chat, the **All demos** sheet lists all 22 demos (searchable) and the categorized chips send on tap.
- **"What can you do?"** returns the full 36-tool capabilities table instantly ($0).
- **`/`** in any chat surface opens the slash app launcher — `/rpa`, `/ansible`, `/watcher`… open that tool's UI; the list auto-discovers new Cube applications, MCP systems, and connectors. Signed-in **Admins** can also direct-launch from the MAC chat ("run Ansible", "show Dashboard") — a $0 deterministic plan that still passes the approval gates; non-admins get a plain refusal.

Every recorded card shows its run's real token counts and cost — the budget story is visible on the page itself.

## The 22 demos mapped to judging criteria

Judging criteria: **Technicality** (depth of engineering), **Creativity** (novelty of the idea/use), **Demo** (clarity and polish of the presentation), **Potential** (real-world impact).

### 1 · AIOps — operate

| Demo | Primary criterion | What it demonstrates |
|---|---|---|
| Capacity Management | Technicality | Deterministic forecasts + per-component failure-risk scoring, narrated by Ember. Opens the operations story: know your headroom first. |
| Shift Handover Brief | Potential | A daily operational artifact written from facts — the kind of drudgery LLMs should absorb. |
| Monitoring Status → WhatsApp | Demo | The complete loop in one tap: live read → approval → real RPA send → verified wamid. The "it actually works" proof. |
| Help-desk Triage Desk | Potential | Batch classification + draft replies with a human gate before filing — AI drafts, humans send. |
| FinOps Summary | Potential | "What is this costing us?" answered from the platform's own cost service. |
| CVE Exposure Check | Potential | CISO-grade posture from live NVD/KEV/EPSS data, read-only by construction. |
| Blast Radius | Technicality | Knowledge-graph traversal (transitive dependents) behind one plain question. |
| Patch Servers & Network Devices | Technicality | Real Ansible execution behind the approval gate: --check dry-run shown, apply after approval, CMDB change registered. |
| Deploy Kubernetes Container | Technicality | Real Terraform plan/apply behind the approval gate; Kubernetes workload schema-validated; state on-box. |
| Full AIOps Brief | Technicality | Five chained tool calls in one plan, consolidated — multi-tool orchestration, not a single lookup. Closes the story: everything above in one brief. |

### 2 · Process Automation — automate

| Demo | Primary criterion | What it demonstrates |
|---|---|---|
| Agent Builder | Creativity | Natural language → validated RPA process (templates / 5-question Q&A / Ember design), DISABLED drafts, dry-run Test, separate enable gate. Turns one-off asks into governed automations. |
| Dashboard Builder | Creativity | Ember authors a spec against the live data profile; deterministic validation + rendering; zero Cube-side AI. Generative UI with a safety net. |

### 3 · Business Use Cases — long-context value

| Demo | Primary criterion | What it demonstrates |
|---|---|---|
| PLC Code Converter | Technicality | ~180K tokens of vendor manuals as context + Ember-authored code + deterministic coverage proof + RPA change approval. Ember's 1M-context and coding strengths in one demo. |
| Multimodal Intake | Technicality | Ember reads the photo itself (no OCR engine); deterministic totals verifier catches a planted $7.50 overstatement and passes correct invoices clean. |
| PDF Intake | Demo | Same path for PDFs — text + page images, filed after approval. |
| Audio Intake | Technicality | Ember transcribes speech directly (no STT engine); structured items filed. |
| Video Intake | Creativity | Ember watches frames + listens; on-screen text and summary filed. |
| Document Intelligence | Technicality | Long-document parsing with line-referenced findings. |
| Medical Manual Q&A | Creativity | 4,114-page manual as cited long-context reference; per-chapter practitioner summaries; honest "not covered"; deterministic disclaimer. |
| Paralegal Assistant | Creativity | ~187M tokens of US public-domain law; per-source cited summaries; legal information, never advice. |

### 4 · Grounding — trust

| Demo | Primary criterion | What it demonstrates |
|---|---|---|
| The Honest "No" | Demo | Out-of-catalog refusal with a capability summary. The trust closer: MAC knows its edges. |
| Search the Internet | Technicality | Deterministic web search (DuckDuckGo → Bing → Wikipedia chain, relevance-gated against off-topic SERP filler); Ember answers only from results and cites sources. |

**Cross-cutting technicality** (visible in every demo): single-use approval tokens, deterministic verification with ✓/✗ beats, MCP Bus tool discovery with eligibility filtering, the spend meter with hard gates, 549 tests, stdlib-only Python.

## 3-minute video (v4 — Digi-Cortex cut)

Built Nov 30, 2026 (2:58, 1080p, captions burned in) from Rom's edited script — full narration in [VIDEO-SCRIPT-V4.md](VIDEO-SCRIPT-V4.md). Supersedes the v3 orchestra cut. The video is embedded in the shell's **About** window at [ember.metatroncube.online](https://ember.metatroncube.online) (served from `/assets/mac-video-v4.mp4`).

The analogy is Rom's **Digi-Cortex** concept: the Metatron Cube is a digital brain — occipital lobe sees (vision/OCR), temporal listens and speaks, parietal remembers (Core Brain knowledge), cerebellum senses mood (sentiment), local open models reason — and **Muse Ember is the Digi Cortex**, the frontal-lobe orchestrator whose commands travel the **spinal cord (the MCP Bus)** to the Cube's organs (RPA, Watcher/AIOps, ITSM, SysOps, dashboards). Nothing acts without human approval at every stage.

| Segment | Beat | On screen |
|---|---|---|
| 1 | **Opening** | Logo card → MAC hero. "What if your private AI estate worked like a brain?" |
| 2 | **The digital brain** | Brain-anatomy diagram: the five regions mapped to Cube systems. "Every brain needs its cortex." |
| 3 | **Ember, the Digi Cortex** | Architecture diagram: Human → Ember (Digi Cortex) → spinal cord (MCP Bus) → organs → approval gates → verify. "You prompt. MAC checks. You approve. Metatron Cube executes." |
| 4 | **Use case 1 — Medical Manual ingestion** | Merck Manual (4,114 pp) Q&A replay: per-chapter cited answers. "Information, never advice." |
| 5 | **Use case 2 — Law References ingestion** | Paralegal replay: 413,116 chunks of U.S. law, cited to 28 U.S.C. § 1331. "This memory never guesses." |
| 6 | **Use case 3 — Universal PLC Code Converter** | Both vendor manuals ingested (2,053 pp); AB→Siemens conversion replay with per-instruction coverage; DRAFT for a qualified engineer. |
| 7 | **Use case 4 — IT Ops: vulnerability → Ansible patch** | CVE Exposure Check replay chained into the Ansible Patch replay: exposed components identified, patch proposed, dry-run first, applied on approval. "Sense. Reason. Act." |
| 8 | **Montage** | Capacity, Terraform, web search, dashboards — 36 tools, 22 use cases, one cortex. |
| 9 | **Close** | MODEL strip → end card: 549 tests green, under a dollar of a ten-dollar budget. "Private by design. Governed by human." |

All screen segments are recorded replays of real runs ($0 new Ember spend). One honesty note: Segment 6's narration says "six of eight mapped, two flagged" while the replay on screen shows the converter's actual output — **7 of 8 mapped, 1 flagged** (MSG; RES maps to the CTU RESET input). The docs state 7/8; Rom chose to leave the video narration as recorded (Nov 30, 2026).

## Submission checklist

Submission = public GitHub repo + 3-minute demo video + prompt/token trace, via cerebralvalley.ai/e/muse-ember-hackathon/hackathon/submit. **Feature freeze + submit Nov 30, 2026** (moved up from Dec 2 at Rom's direction; 9 PM ET Dec 2 remains the hard deadline).

- [x] **Build complete** — 36 tools, 22 demos, 549/549 tests green (verified Nov 30, 2026; SysOps IaC demos Nov 29; admin direct launch + slash launcher Nov 30)
- [x] **Live deployment** — https://ember.metatroncube.online (shell at `/`, chat at `/chat`, classic at `/classic`; recorded replays public; live Operator+)
- [x] **README.md** — refreshed Nov 30, 2026 (this documentation set: README + ARCHITECTURE + DEMO-GUIDE, with real screenshots in `docs/img/`)
- [x] **Push to GitHub** — final freeze push completed Nov 30, 2026 (all work since 6f8ae0f — shell, chat, direct launch, slash launcher, video v4, favicon, About tab, stage captions, final trace + numbers); remote head `16f25d6a0635c1130da588cc7cc480c4a170b62b` read-back verified (this checklist update rides in the following commit)
- [x] **Record the 3-minute video** — v4 (Digi-Cortex cut, 2:58, 1080p, captions) built Nov 30, 2026 from Rom's edited script ([VIDEO-SCRIPT-V4.md](VIDEO-SCRIPT-V4.md)); embedded in the shell About window (`/assets/mac-video-v4.mp4`). Supersedes v3
- [x] **Final trace export** — exported fresh from the live deployment Nov 30, 2026 into `spend/trace.json` + `spend/trace.csv`: 648 entries, $0.767457 (matches the live meter exactly; last entry 2026-11-30T18:00:01Z)
- [x] **Final meter figure** — $0.767457 of $10 (648 calls), read from the live meter Nov 30, 2026 and matched by the trace export; README numbers updated. Tests re-run Nov 30: 549/549 green
- [ ] **Submit** via the Cerebral Valley portal by Dec 2, noon ET (9 PM ET hard deadline; submit once — rules do not state resubmission); complete the organizer survey when it arrives
- [ ] **Discord join** — unconfirmed (Rom's action)

Non-blockers noted for Rom: PLC change records RFC-0007/RFC-0008 await accept/reject at their RPA waitpoints; two automations in Built Automations ("Capacity Disk Alert" DISABLED, "Daily Ticket Report" ENABLED) were left untouched.

---

← Back to the [README](../README.md) · [ARCHITECTURE.md](ARCHITECTURE.md)
