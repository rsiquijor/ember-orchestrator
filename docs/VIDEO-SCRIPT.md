# MAC — 3-Minute Video Script (submission cut, record-ready)

**MAC (Metatron Agentic Commander)** — Muse Ember Hackathon demo video.
Builds on script v3 in [DEMO-GUIDE.md](DEMO-GUIDE.md), tightened to the current page (Nov 27, 2026): 33 tools, 19 demos, DOCUMENTATION panel, DEMO panel above the stage, USE CASES chips below the MODEL strip. Three headline showcases: **AIOps**, the **Medical Practitioner Assistant**, and the **Paralegal Assistant** — plus the PLC converter centerpiece and the Agent Builder.

| | |
|---|---|
| **Target length** | **3:00** (hard cap — segments below sum to exactly 3:00) |
| **Format** | Screen recording of https://ember.metatroncube.online + voiceover (record VO separately, or narrate live — narration is word-for-word either way) |
| **Narration** | 396 words ≈ 2:50 at 140 wpm — leaves ~10 s of breathing room for clicks and result reading |
| **Judging arc** | Hook (Demo) → AIOps approval gate (Demo/Technicality) → PLC converter (Technicality) → Medical Practitioner Assistant (Creativity) → Paralegal Assistant (Creativity) → Agent Builder (Creativity/Potential) → honest refusal + cost close (trust/Potential) |

## Recording setup checklist

- [ ] **Sign in as Admin first** (romeo.siquijor@gmail.com) — live segments need Operator+; recorded replays are public/$0.
- [ ] Desktop width, 1920×1080 capture, browser zoom 100–110%, bookmarks bar hidden, OS notifications off.
- [ ] Keep the **stage rail** (Human → Ember → Approve → Metatron → Ember → Next) and the **MODEL strip** (spend meter) in frame throughout.
- [ ] **Rehearse each LIVE segment once** before recording (each costs a fraction of a cent; meter is ~$0.52 of $10).
- [ ] Segments marked **RECORDED** use the ▶ Recorded replay of a real Nov 27 run — indistinguishable in flow, $0, no waiting. Segment 4 (Medical) is recorded for timing reliability; the live alternate is listed in the segment.
- [ ] Segment 2 sends a **real WhatsApp** to Rom's phone — expected; keep the phone off-camera or show the arrival if handy.
- [ ] Segment 6 creates a **real DISABLED draft** automation — delete it after recording (Built Automations → Undo/Delete) so the registry stays clean.
- [ ] Never show the password field being typed, the RPA console, or any credential. Approval happens on the MAC page only.
- [ ] Record at a quiet moment; if a live call stalls >10 s, cut to the fallback replay listed per segment.

## Timed segments

### Segment 1 — Hook · 0:00–0:12 (12 s) · RECORDED (static page)

**On screen:** MAC page hero in frame — "MAC / (Metatron Agentic Commander) / Powered by: Meta's Muse Ember / You prompt. MAC checks. You approve. Metatron Cube executes." No clicks; slow settle on the hero.

**Narration (33 words):**
> Industrial sites run on powerful tools locked behind expert interfaces — and their data can't leave the building. MAC changes that: prompt in plain words; a governed agent does the work — safely.

**Caption:** `MAC — Metatron Agentic Commander`

### Segment 2 — AIOps: the approval gate · 0:12–0:42 (30 s) · LIVE

**On screen:**
1. Scroll to **USE CASES → AIOps**, click the chip **Watcher status → WhatsApp** (loads `Send the Watcher status to my WhatsApp.` into the composer).
2. Press **CHECK**. The plan beat appears in plain words.
3. Click **Approve**. Execution runs; the **EMBER · VERIFIED ✓** beat and summary render.
4. Let the NEXT STEPS beat show (Take action / Automate / Done) — don't click yet.

**Narration (62 words):**
> First, AIOps. Meta's Muse Ember is the only AI — it proposes a plan. Nothing runs until a human approves it, with a single-use token. Then the Metatron Cube executes deterministically, and Ember verifies the result. Watch: live estate status from Metatron Watcher, approved, sent to WhatsApp, verified. Plan, approval, execution, verification — every step on screen. That gate is the product.

**Caption:** `AIOps · Ember proposes → Human approves → Metatron executes → Ember verifies`

**If live fails:** cut to **DEMO → AIOps → Watcher Status → WhatsApp → ▶ Recorded** (same flow, real run).

### Segment 3 — PLC Code Converter (centerpiece) · 0:42–1:22 (40 s) · RECORDED

**On screen:**
1. Expand the **DEMO** panel (top, under the attach row) → **Business Use Cases** → **PLC Code Converter** → **▶ Recorded**.
2. Replay plays: prompt `Convert the sample Allen-Bradley conveyor program to Siemens SCL.` → plan → approval → converted code + **coverage report** (6 mapped, RES/MSG flagged) → DRAFT stored → change record filed.
3. Pause/zoom briefly on the coverage report card.

**Why recorded:** the live run injects ~180K tokens of manuals and takes minutes; the replay is the real Nov 27 run with real token counts on screen.

**Narration (91 words):**
> Now the centerpiece. This plant runs Allen-Bradley PLCs; the new line is Siemens. Converting control code by hand takes weeks — and one silent mistake can stop a line. MAC loads five vendor manuals — 2,053 pages, about 769,000 tokens — as long-context reference. Ember writes the converted Siemens code and a coverage report: eight instructions in, six mapped, two flagged unsupported — never silently replaced. I approve the actual code. It's stored as DRAFT, and a change record is filed for a qualified engineer. Long context, real coding, deterministic proof.

**Caption:** `5 manuals · 2,053 pages · ~769K tokens · 6/8 mapped, 2 flagged — never silently replaced`

### Segment 4 — Medical Practitioner Assistant · 1:22–1:52 (30 s) · RECORDED

**On screen:**
1. **DEMO → Business Use Cases → Medical Manual Q&A → ▶ Recorded** (prompt `What does the manual say about the symptoms of acute viral hepatitis?`).
2. Replay plays: plan → approval → answer renders as **one block per relevant chapter** (Chapter 28 leads), each with printed-page citations, closing with a cross-chapter synthesis.
3. Zoom briefly on a citation and on the disclaimer line at the foot of the answer.

**Why recorded:** the live answer builds five chapter blocks + synthesis at a 4,096-token budget, so generation time varies; the replay is the real Nov 27 run and holds the 30 s window exactly. **Live alternate:** USE CASES → Business Use Cases → chip **Ask the medical manual** → CHECK → approve — same prompt, same answer shape.

**Narration (65 words):**
> Second library: the Medical Practitioner Assistant. It answers only from The Merck Manual of Diagnosis and Therapy — 4,114 pages, 17,651 chunks, searched deterministically. Ask about hepatitis symptoms: Ember returns a summary per relevant chapter, every claim cited to a printed page, with a cross-chapter synthesis — and a disclaimer on every answer. Information from the manual. Never medical advice. The practitioner stays the decision-maker.

**Caption:** `Medical Practitioner Assistant · cited per claim · not medical advice`

### Segment 5 — Paralegal Assistant · 1:52–2:17 (25 s) · LIVE

**On screen:**
1. **USE CASES → Business Use Cases**, click chip **Ask the paralegal assistant** (loads `What does the law say about federal-question jurisdiction?`).
2. Press **CHECK** → approve the read-only plan → cited answer renders (28 U.S.C. § 1331, per-source blocks, synthesis, disclaimer line visible).

**Narration (54 words):**
> Third library: the Paralegal Assistant — 413,116 chunks of U.S. public-domain law: the U.S. Code, Federal Rules, Constitution, and CFR. Federal-question jurisdiction? Answered from the text, citing 28 U.S.C. § 1331, source by source. Legal information, never advice. Every claim traceable to a passage — or honestly declined when the law doesn't cover it.

**Caption:** `413,116 chunks of U.S. law · cited, or honestly declined`

**If live fails:** cut to **DEMO → Business Use Cases → Paralegal Assistant → ▶ Recorded**.

### Segment 6 — Agent Builder wizard · 2:17–2:47 (30 s) · LIVE

**On screen:**
1. In the **NEXT STEPS** beat from Segment 5 (or a fresh run), click **Automate**.
2. Wizard opens on **"1 · What — What do you need?"** → pick the **Capacity Disk Alert** template card.
3. **Review & customize** shows the plain-words summary (daily check, WhatsApp only if disk > 80%). Click **Approve & create**.
4. The new automation appears in **BUILT AUTOMATIONS** as a **DISABLED draft**. Click **Test** → dry-run shows the exact message, **CAPTURED — NOT SENT**.
5. (After recording: delete this draft.)

**Narration (57 words):**
> One-off asks become governed automations. From Next Steps, Automate opens the Agent Builder: pick a template, answer five questions, or describe it — Ember designs the workflow. Review it in plain words, approve, and MAC creates it in Metatron RPA — disabled. Test shows the exact message it would send. Nothing runs until a human enables it.

**Caption:** `Describe → Review → Approve → DISABLED draft → Test (not sent)`

**If live fails:** cut to **DEMO → Process Automation → Agent Builder → ▶ Recorded**.

### Segment 7 — Honest "no" + close · 2:47–3:00 (13 s) · LIVE → static end card

**On screen:**
1. **USE CASES → Grounding**, click chip **What does the medical manual say about correct tire pressure?**
2. Press **CHECK** → Ember declines: the manual does not cover that. Hold one beat on the refusal — the same Medical Practitioner Assistant that just answered, honestly declining what its source doesn't cover.
3. Pan to the **MODEL strip**: `33 DETERMINISTIC` tools chip + spend meter (~$0.52 of $10). Fade to end card.

**Narration (34 words):**
> And when MAC can't answer, it says so — tire pressure isn't in the medical manual: declined, honestly. Thirty-three tools. Fifty cents of ten dollars. You prompt. MAC checks. You approve. Metatron Cube executes.

**Caption:** `Covered → cited. Not covered → declined.`

**If live fails:** cut to **DEMO → Grounding → The Honest "No" → ▶ Recorded**.

**End card text:**
```
MAC — Metatron Agentic Commander
Live demo: ember.metatroncube.online
Code: github.com/rsiquijor/ember-orchestrator
Built on Meta's Muse Ember · Ember proposes · Human approves · Metatron executes
```

## Timing check

| Segment | Window | Duration | Narration words |
|---|---|---|---|
| 1 · Hook | 0:00–0:12 | 12 s | 33 |
| 2 · AIOps — the approval gate (Watcher → WhatsApp, LIVE) | 0:12–0:42 | 30 s | 62 |
| 3 · PLC Code Converter (RECORDED) | 0:42–1:22 | 40 s | 91 |
| 4 · Medical Practitioner Assistant (RECORDED) | 1:22–1:52 | 30 s | 65 |
| 5 · Paralegal Assistant (LIVE) | 1:52–2:17 | 25 s | 54 |
| 6 · Agent Builder wizard (LIVE) | 2:17–2:47 | 30 s | 57 |
| 7 · Honest "no" + close (LIVE → end card) | 2:47–3:00 | 13 s | 34 |
| **Total** | | **180 s = 3:00** | **396 words** |

396 words ÷ 140 wpm ≈ **2:50 of speech** inside a 3:00 cut — ~10 s of slack for clicks, approvals, and reading results on screen. If the take runs long, trim Segment 6's Test step first (keep the DISABLED-draft beat); if it runs short, hold 2–3 s longer on the PLC coverage report and the medical citations.

**Live vs recorded mix:** 4 live segments (2, 5, 6, 7 — all fast, fractions of a cent), 2 recorded replays (3, 4 — long generations, real Nov 27 runs), 1 static hook. Every live segment has a named ▶ Recorded fallback of a real run; Segment 4's live alternate is the "Ask the medical manual" chip.

---

← Back to the [README](../README.md) · [ARCHITECTURE.md](ARCHITECTURE.md) · [DEMO-GUIDE.md](DEMO-GUIDE.md)
