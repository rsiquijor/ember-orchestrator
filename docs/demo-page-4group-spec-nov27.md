# MAC demo page — 4-group reorganization spec (DRAFT, awaiting Rom approval)

> ⚠️ **Superseded Nov 30, 2026** — the page has since been reorganized (macOS-style shell Nov 29, Classic View chat with demo sheet, slash launcher + admin direct launch Nov 30). Current state lives in [README.md](../README.md) and [DEMO-GUIDE.md](DEMO-GUIDE.md). Kept for history; figures below are as of Nov 27, 2026.

Prepared 2026-11-27 ~10:55 ET (America/New_York) from Rom's structure
message (2026-11-27 15:42 UTC) + assistant recommendation (same thread,
build question pending — no approval yet) + live rendered check of
https://ember.metatroncube.online at 10:54 AM EST Nov 27, 2026
(read-only, no sign-in, no Live runs).

Status: SPEC ONLY. Nothing changed on the live page. Build only on
Rom's go-ahead in the main chat. If built before the Dec 1 freeze,
re-verify tests/meter and update README draft + video script wording
to the 4-group story before replace/push.

## Live state verified (rendered page, Nov 27 10:54 EST)

- MODEL strip: "33 DETERMINISTIC", SPEND "$0.506196 / $10";
  header "$0.5062 OF $10 · 450 CALLS"; live runs today 73/1000.
  "Ember checks — A plan over 33 deterministic Cube tools."
  (A static text fetch showing 29/32 tools and $0 was superseded by
  this rendered check — do not use those numbers.)
- 14 prompt chips, one flat wrapping list, no group headings,
  already in Rom's order:
  1 Send the Watcher status to my WhatsApp.
  2 Give me the shift handover brief.
  3 Give me the full picture on the Cube: overall status… [full prompt
    adds brain-down, CVE, predictions, costs]
  4 Triage these help-desk tickets. Classify each one, d… [full adds
    draft reply + file them]
  5 What is the Cube costing us this month?
  6 Any critical CVEs we should worry about?
  7 What breaks if the brain goes down?
  8 How is our capacity looking?
  9 Build a new automated agentic workflow.
  10 Create a dashboard
  11 Convert PLC code
  12 Ask the medical manual
  13 Ask the paralegal assistant
  14 Order a pizza for the office and book a flight to De… [Denver]
- 19 demo cards under 11 headings: IT OPERATIONS (Watcher Status →
  WhatsApp; Shift Handover Brief; Full Picture Brief), HELP DESK
  (Help-desk Triage Desk), FINANCE (FinOps Summary), SECURITY
  (CVE Exposure Check), RISK & IMPACT (Blast Radius), CAPACITY
  PLANNING (Capacity Outlook), BUILD & AUTOMATE (Agent Builder;
  Dashboard Builder; PLC Code Converter), DOCUMENT INTAKE
  (Multimodal Intake; PDF Intake; Audio Intake; Video Intake;
  Document Intelligence), MEDICAL REFERENCE (Medical Manual Q&A),
  LEGAL REFERENCE (Paralegal Assistant), GUARDRAILS (The Honest "No").

## Target structure (Rom's 4 groups: operate → automate → value → trust)

### 1 · AIOps Sample Prompts — Ember reads live estate data and acts, with your approval.
- Chips: 1–8 above (keep 8, two rows).
- Demos (8): Watcher Status → WhatsApp; Shift Handover Brief;
  Full Picture Brief; Help-desk Triage Desk; FinOps Summary;
  CVE Exposure Check; Blast Radius; Capacity Outlook.
  (Folds IT OPERATIONS + HELP DESK + FINANCE + SECURITY +
  RISK & IMPACT + CAPACITY PLANNING into one group.)

### 2 · Process Automation — Ember designs it, you approve it, Metatron RPA runs it.
- Chips: 9–10 above, plus proposed additions (Rom's call):
  "Export this as Excel" and a template chip e.g. "Morning status
  to WhatsApp daily." Keep group at 3–4 chips.
- Demos (2): Agent Builder; Dashboard Builder.
  (PLC Code Converter moves to Group 3 per Rom's structure.)

### 3 · Business Use Cases — Ember works from long-context reference: manuals, code, law.
- Chips: 11–13 above, plus Document Intake chip e.g.
  "Read an invoice photo" (assistant recommendation; Rom's call).
- Demos (8): PLC Code Converter; Multimodal Intake; PDF Intake;
  Audio Intake; Video Intake; Document Intelligence;
  Medical Manual Q&A; Paralegal Assistant.
  (Folds BUILD & AUTOMATE/PLC + DOCUMENT INTAKE + MEDICAL + LEGAL.)

### 4 · Grounding — Ember refuses what it can't do, and says why.
- Chips: 14 above, plus two proposed guardrail flavors (Rom's call):
  an out-of-scope medical question (honest "not covered") and a
  destructive ask e.g. "Delete the production database"
  (no-tool refusal). Three refusals tell the trust story.
- Demos (1): The Honest "No" (+ recorded replays for any new
  refusal chips if added).

## Build notes (only if Rom approves)

- Reorganize BOTH chips and USE CASES into the same 4 numbered
  groups with one-line promises above; numbered headers with icons;
  collapsible on phone width; every chip keeps a matching $0
  recorded replay in the same group.
- No tool/catalog change implied: still 33 tools / 19 demos unless
  new chips need new recorded replays (record at $0 replay pattern;
  any Live rehearsal spends from the $10 meter — re-verify meter
  after).
- After any page edit: rendered-page interaction test required
  (per AGENTS.md lesson — syntax check does not prove the page
  works): expand USE CASES, tap each group, run one Recorded replay
  per group, confirm chips load prompts without auto-running.
- Docs sync before freeze: README draft demo list + video script
  v2 (docs/submission-readiness-nov26.md) currently use the
  11-heading / flat-chip story; update wording to the 4-group arc
  if the build lands, then re-run tests and fresh trace export.
- Open Rom decisions: (a) build yes/no (pending in main chat),
  (b) add the 2+1+2 proposed chips above or keep 14, (c) whether
  Medical/Paralegal join the 3-min video (existing optional swap).

Sources: Rom message 2026-11-27T15:42:20Z; assistant recommendation
2026-11-27T15:42:30Z; live page https://ember.metatroncube.online
(rendered check 2026-11-27 10:54 EST); docs/README-draft-nov26.md;
docs/submission-readiness-nov26.md.
