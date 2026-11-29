# MAC — Video Script V2 (engaging cut: story + architecture + value proposition)

**MAC (Metatron Agentic Commander)** — Muse Ember Hackathon demo video, v2.
Rom's brief (Nov 28, 2026, ~01:08 EST): *"Build a more engaging video of MAC or Metatron Agentic Commander. Explain what it is and its architecture. Then feature the different use cases. Close with a clear value proposition of MAC focusing on using Muse Ember as an orchestrator or a Commander of different tools deployed within the Metatron Cube. Use analogies when telling the story as much as possible. Use the logo of Metatron Cube."*

| | |
|---|---|
| **Target length** | **≤3:00** (doubles as the hackathon submission cut) |
| **Format** | Metatron Cube logo cards + screen recording of https://ember.metatroncube.online + voiceover (Kokoro am_michael) |
| **Primary analogy** | **The orchestra**: Muse Ember = the conductor (the only AI) · the 33 deterministic Cube tools = the orchestra's sections · the human = the composer who approves the score and gives the downbeat · the approval token = the downbeat · the Metatron Cube = the concert hall the music never leaves · reference corpora = the commander's library · verification = the conductor listening to confirm every note landed |
| **Arc** | Logo + hook → what MAC is + architecture (diagram) → use cases (AIOps · PLC · Medical · Paralegal · Agent Builder · montage) → value proposition close (Ember as Commander) + end card |
| **Assets** | Logo lockup `~/workspace/metatron-cube-generic/logo/logo-lockup.jpg` (opening + end card), emblem `logo-emblem.jpg` (architecture diagram) |

## Production notes

- Capture route: SSH tunnel to the real service on 127.0.0.1:8023; session cookie injected before recording (no login on camera). Live segments: AIOps, Paralegal, Agent Builder (reused v1 captures — real Nov 27 runs). Recorded replays: PLC, Medical (reused v1 captures), Dashboard Builder + Invoice Intake montage (new capture, public/$0).
- Segment 3 (AIOps) sends a **real WhatsApp** to Rom's phone — expected (v1 capture already did).
- Segment 7 (Agent Builder, reused v1 capture) created a real DISABLED draft at capture time — already deleted; registry verified restored after v1 production. No new draft is created for v2.
- Never show credentials. Approval happens on the MAC page only.
- Architecture diagram: 5 stage-highlight frames (PIL, dark theme, cyan accents, emblem on it), crossfaded in time with the narration beats.

## Timed segments

### Segment 1 — Opening: logo + hook · 0:00–0:14 (14 s) · logo card → hero

**On screen:** Metatron Cube logo lockup fades in on black (~4 s), crossfade to the MAC hero ("MAC / (Metatron Agentic Commander) / Powered by: Meta's Muse Ember / You prompt. MAC checks. You approve. Metatron Cube executes.").

**Narration (34 words):**
> Every great orchestra needs a conductor — someone who hears the whole score and brings a hundred instruments in on cue. Meet MAC, the Metatron Agentic Commander: a conductor for your private AI estate.

**Caption:** `MAC — Metatron Agentic Commander`

### Segment 2 — What MAC is + architecture · 0:14–0:52 (38 s) · diagram (5 highlight beats)

**On screen:** Architecture diagram, five stages highlighted in sequence as the narration reaches them:
1. **HUMAN** — plain-words prompt ("the composer")
2. **MUSE EMBER** — Meta's small, efficient model; the conductor; proposes only ("the only AI")
3. **APPROVAL GATE** — the human's downbeat; single-use token
4. **METATRON CUBE** — 33 deterministic tools: RPA · Watcher/AIOps · ITSM · Dashboards · Reference corpora
5. **VERIFY + SUMMARIZE** — Ember listens; deterministic re-reads; next steps loop back to the human

Footer on diagram: *"The music never leaves the hall — data stays inside the Cube."*

**Narration (82 words):**
> Here's the architecture. You give the theme — a plain-words prompt. Muse Ember, Meta's small, efficient model, is the conductor: the only AI on stage. It proposes a plan — but plays nothing. You give the downbeat: one approval, sealed with a single-use token. Then the sections perform: thirty-three deterministic tools inside the Cube — RPA, Watcher and AIOps, ITSM, dashboards, and reference libraries. Finally, the conductor listens: Ember verifies every note landed, and reports back. The music never leaves the hall.

**Caption:** `Human → Ember proposes → Approval → Cube executes → Ember verifies`

### Segment 3 — AIOps (live) · 0:52–1:12 (20 s) · LIVE (v1 capture)

**On screen:** USE CASES → AIOps chip **Watcher status → WhatsApp** → CHECK → plan beat → **Approve** → execution → **EMBER · VERIFIED ✓** + summary.

**Narration (44 words):**
> First movement: AIOps. "Send the Watcher status to my WhatsApp." Ember cues the Watcher section; you give the downbeat; the Cube performs — live estate status, delivered, verified. Nothing plays until you approve it. Plan, approval, execution, verification — the whole score, on screen.

**Caption:** `AIOps · the conductor cues, you give the downbeat`

### Segment 4 — PLC Code Converter · 1:12–1:36 (24 s) · RECORDED (v1 capture)

**On screen:** DEMO → Business Use Cases → **PLC Code Converter** → ▶ Recorded: Allen-Bradley → Siemens conversion, coverage report (6 mapped, RES/MSG flagged), DRAFT stored, change record filed. Hold on the coverage report.

**Narration (56 words):**
> Second movement: engineering. This plant speaks Allen-Bradley; the new line speaks Siemens. MAC opens the commander's library — five manuals, 2,053 pages — and Ember transposes the control code note by note: six of eight instructions mapped, two honestly flagged, never silently replaced. You approve the actual code; it's filed as DRAFT for a qualified engineer.

**Caption:** `PLC Converter · 2,053 pages of manuals · 6/8 mapped, 2 flagged`

### Segment 5 — Medical Practitioner Assistant · 1:36–1:54 (18 s) · RECORDED (v1 capture)

**On screen:** DEMO → Business Use Cases → **Medical Manual Q&A** → ▶ Recorded: per-chapter summary blocks with printed-page citations + synthesis + disclaimer.

**Narration (42 words):**
> Third movement: the Medical Practitioner Assistant. It answers only from its library — The Merck Manual, 4,114 pages. Ask about hepatitis: a summary per relevant chapter, every claim cited to a printed page. Information, never advice — the practitioner holds the baton.

**Caption:** `Medical Practitioner Assistant · cited per claim · not medical advice`

### Segment 6 — Paralegal Assistant (live) · 1:54–2:09 (15 s) · LIVE (v1 capture)

**On screen:** USE CASES → Business Use Cases chip **Ask the paralegal assistant** → CHECK → approve → cited answer (28 U.S.C. § 1331).

**Narration (37 words):**
> Fourth movement: the Paralegal Assistant — 413,116 chunks of U.S. law. Federal-question jurisdiction? Answered from the text, citing 28 U.S.C. § 1331. Every claim traceable to a passage — or honestly declined. The law library never guesses.

**Caption:** `Paralegal Assistant · 413,116 chunks of U.S. law · cited, or declined`

### Segment 7 — Agent Builder (live) · 2:09–2:28 (19 s) · LIVE (v1 capture)

**On screen:** NEXT STEPS → **Automate** → template **Capacity Disk Alert** → Review in plain words → **Approve & create** → DISABLED draft in BUILT AUTOMATIONS → **Test** dry-run ("nothing was sent").

**Narration (44 words):**
> And when a one-off becomes a standing order, the Agent Builder writes it into the score: describe it, review it in plain words, approve it — created in Metatron RPA, disabled, and testable without sending a thing. Nothing performs until a human enables it.

**Caption:** `Agent Builder · describe → review → approve → DISABLED draft → Test`

### Segment 8 — Montage: dashboards + invoices · 2:28–2:38 (10 s) · RECORDED (new capture)

**On screen:** Quick cuts of two recorded replays: **Dashboard Builder** (spec → live dashboard) and **Multimodal Intake** (invoice photo → extracted fields + deterministic totals check).

**Narration (22 words):**
> Dashboards designed on request. Invoices read from a photo — totals checked by code, not by hope. The whole orchestra, on cue.

**Caption:** `Dashboards · invoices · documents — the whole orchestra, on cue`

### Segment 9 — Value proposition close + end card · 2:38–3:00 (22 s) · MODEL strip → end card

**On screen:** Pan to the **MODEL strip** (33 DETERMINISTIC chip + spend meter) → fade to end card: Metatron Cube logo + "You prompt. MAC checks. You approve. Metatron Cube executes." + live demo + repo URLs.

**Narration (53 words):**
> That's the value of MAC. One small, efficient model — Muse Ember — conducting a private estate of deterministic tools. The human always holds the baton: Ember proposes, you approve, the Cube executes, Ember verifies. Private by design. Governed by approval. The whole performance so far: under sixty cents of a ten-dollar budget.

**Caption:** `Ember conducts · you hold the baton · the Cube performs`

**End card text:**
```
[Metatron Cube logo]
MAC — Metatron Agentic Commander
You prompt. MAC checks. You approve. Metatron Cube executes.
Live demo: ember.metatroncube.online
Code: github.com/rsiquijor/ember-orchestrator
Built on Meta's Muse Ember · Ember proposes · Human approves · Metatron executes
```

## Timing check

| Segment | Window | Duration | Narration words |
|---|---|---|---|
| 1 · Opening: logo + hook | 0:00–0:14 | 14 s | 34 |
| 2 · What MAC is + architecture (diagram) | 0:14–0:52 | 38 s | 82 |
| 3 · AIOps (LIVE) | 0:52–1:12 | 20 s | 44 |
| 4 · PLC Code Converter (RECORDED) | 1:12–1:36 | 24 s | 56 |
| 5 · Medical Practitioner Assistant (RECORDED) | 1:36–1:54 | 18 s | 42 |
| 6 · Paralegal Assistant (LIVE) | 1:54–2:09 | 15 s | 37 |
| 7 · Agent Builder (LIVE) | 2:09–2:28 | 19 s | 44 |
| 8 · Montage: dashboards + invoices (RECORDED) | 2:28–2:38 | 10 s | 22 |
| 9 · Value proposition close + end card | 2:38–3:00 | 22 s | 53 |
| **Total** | | **180 s = 3:00** | **414 words** |

Narration is generated per segment (Kokoro am_michael) and fitted with a slight tempo lift in assembly (atempo ~1.07–1.08, as in v1); each part's window = narration + short padding, video trimmed/slowed to fit. If the assembled cut exceeds 3:00, trim Segment 8 to one replay first, then Segment 2's diagram holds.

**Analogy map (one primary metaphor, used consistently):** orchestra/conductor — Ember conducts, tools are sections, the human composes and gives the downbeat, the Cube is the hall, corpora are the commander's library, verification is the conductor listening. Supporting: "standing order" (Agent Builder), "transposes note by note" (PLC), "holds the baton" (human authority).

**Live vs recorded mix:** 3 live segments (3, 6, 7 — v1 captures of real Nov 27 runs), 4 recorded replays (4, 5 — v1 captures; 8 — new capture of real runs), logo/diagram/end cards generated. New Ember spend for v2 production: $0 (no new live runs; montage uses public recorded replays).

---

← Back to the [README](../README.md) · [ARCHITECTURE.md](ARCHITECTURE.md) · [DEMO-GUIDE.md](DEMO-GUIDE.md) · [VIDEO-SCRIPT.md](VIDEO-SCRIPT.md) (v1)
