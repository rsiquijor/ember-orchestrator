# MAC — Video Script V4 (Digi-Cortex / digital-brain cut)

**MAC (Metatron Agentic Commander)** — Muse Ember Hackathon demo video, v4.
Rom's direction (Nov 30, 2026): new video built on his **Digi-Cortex** concept —
the Metatron Cube as a digital brain (seeing, reasoning, memorizing), its regions
orchestrated by the frontal lobe / cortex; **Muse Ember = the Digi Cortex**;
commands travel the **spinal cord (MCP Bus)** to the Cube's organs; knowledge
ingestion (Medical Manual, Law References); Universal PLC conversion from
ingested source + target manuals; IT Operations vulnerability ingestion →
component exposure check → patch/reconfiguration pushed by Ansible.
**Status: FINAL (Rom edited Nov 30, 2026) — video built Nov 30: ~/workspace/mac-video/mac-video-v4.mp4 (2:58, 1080p, captions). PLC narration/caption say "6/8 mapped, 2 flagged" while the recorded replay on screen shows "7 of 8 mapped, 1 flagged (MSG)" — Rom decided Nov 30 to leave the video as is (no re-voice).**

| | |
|---|---|
| **Target length** | **≤3:00** (hackathon submission cut) |
| **Format** | Metatron Cube logo cards + screen recording of https://ember.metatroncube.online + voiceover (Kokoro am_michael) |
| **Primary analogy** | **The digital brain (Digi-Cortex)**: occipital = vision/OCR · temporal = speech · parietal = Core Brain memory (RAG/KAG) · cerebellum = sentiment · reasoning = local open models · **frontal lobe / cortex = Muse Ember (the Digi Cortex, the only planner)** · **spinal cord = MCP Bus** · organs = RPA · Watcher/AIOps · ITSM · SysOps · Dashboards · human = the conscious mind that approves every action |
| **Arc** | Logo + hook → the digital brain's anatomy → Ember as Digi Cortex + spinal cord + staged approvals → use cases (Medical · Paralegal · PLC · IT Ops vuln→Ansible · montage) → value proposition close + end card |

## Timed segments

### Segment 1 — Opening: logo + hook · logo card → hero

**On screen:** Metatron Cube logo lockup fades in on black (~4 s), crossfade to the MAC hero ("MAC / (Metatron Agentic Commander) / Powered by: Meta's Muse Ember / You prompt. MAC checks. You approve. Metatron Cube executes.").

**Narration (36 words):**
> Your brain sees, reasons, and remembers — dozens of specialized regions, orchestrated by one cortex. What if your private AI estate worked the same way? Meet the Metatron Cube: a digital brain for your organization.

**Caption:** `The Metatron Cube — the private digital brain of your organization`

### Segment 2 — The digital brain · NEW brain-anatomy diagram card

**On screen:** Brain diagram card, five regions highlighted in sequence:
1. **OCCIPITAL — sees**: vision models + OCR (drawings, documents, photos)
2. **TEMPORAL — listens & speaks**: speech-to-text in, voice out
3. **PARIETAL — remembers**: Core Brain knowledge (RAG/KAG), retrieved on demand
4. **CEREBELLUM — senses mood**: sentiment across tickets and messages
5. **REASONING — local open models**: thinks on-box; data never leaves the building

**Narration (76 words):**
> Inside the Cube, every region has a job. The occipital lobe sees — vision and OCR read drawings, documents, and photos. The temporal lobe listens and speaks. The parietal lobe remembers — the Core Brain stores your knowledge and retrieves it. The cerebellum senses mood across tickets and messages. And your local open models reason — your data never leaves the building. Specialized. Deterministic. Private. But every brain needs its cortex.

**Caption:** `MAC — Metatron Agentic Commander Powered by: Meta Muse Ember`

### Segment 3 — Ember, the Digi Cortex · architecture diagram (adapted v3 card)

**On screen:** Architecture diagram: HUMAN prompt → **MUSE EMBER (Digi Cortex — the planner)** → **SPINAL CORD: is the MCP Bus** → to communicate to the organs (RPA · Watcher/AIOps · ITSM · SysOps · Dashboards) → then it moves to the next approval gate.  Bottomline, it Plans → you approve → it tells Metatron tools to execute → then it verifies and summarizes everything that was done.

**Narration (79 words):**
> That orchestrator is Muse Ember — Meta's small, hyper-efficient model — the Digi Cortex of the Cube. Ember plans and its commands travel down the spinal cord — the MCP Bus — to the different organs for executions:  like the Robotic Process Automation engine, the system obsevability Watcher, IT Service Management Systems, AI SysOps, dashboards creations, etc. And nothing acts without permission: Ember plans, you approve. Metatron Cube executes. Then MAC Ember summarizes what was done.

**Caption:** `Ember = Digi Cortex · MCP Bus = spinal cord messenger of the Cube`

### Segment 4 — Use case 1: Medical Manual ingestion · RECORDED staged replay (reuse v3 clip)

**On screen:** Business Use Cases → **Medical Manual Q&A** recorded replay: per-chapter summary blocks with printed-page citations + synthesis + disclaimer.

**Narration (44 words):**
> Use case one: knowledge ingestion. Feed the Cube the Merck Manual — 4,114 pages — and its memory indexes every chapter. Ask about hepatitis: the Medical Practitioner Assistant answers per chapter, every claim cited to a printed page. Information, never advice — the practitioner decides.

**Caption:** `Use case 1 · Medical — cited per claim · not medical advice`

### Segment 5 — Use case 2: Law References ingestion · RECORDED staged replay (reuse v3 clip)

**On screen:** Business Use Cases → **Ask the paralegal assistant** recorded replay: cited answer (28 U.S.C. § 1331).

**Narration (38 words):**
> Use case two: the law library — 413,116 chunks of U.S. law, ingested the same way. Federal-question jurisdiction? Answered from the text, citing 28 U.S.C. § 1331. Every claim traceable to a passage — or honestly declined. This memory never guesses.

**Caption:** `Use case 2 · Paralegal — cited, or declined`

### Segment 6 — Use case 3: Universal PLC Code Converter · RECORDED staged replay (reuse v3 clip)

**On screen:** Business Use Cases → **PLC Code Converter** recorded replay: Allen-Bradley → Siemens, coverage report (6 mapped, RES/MSG flagged), DRAFT stored, change record filed.

**Narration (54 words):**
> Use case three: engineering. The Universal PLC Code Converter ingests both manuals — Allen-Bradley and Siemens, 2,053 pages — then transposes the control code instruction by instruction: six of eight mapped, two honestly flagged, never silently replaced. You approve the code; it's filed as DRAFT for a qualified engineer.

**Caption:** `Use case 3 · PLC Converter — 6/8 mapped, 2 flagged, DRAFT only`

### Segment 7 — Use case 4: IT Ops — vulnerability → Ansible patch · RECORDED replays chained (CVE → Patch)

**On screen:** AIOps **CVE** recorded replay (new vulnerability ingested, exposed components identified) → **Patch servers (Ansible)** recorded replay (dry-run plan shown to approver → approve → applied).

**Narration (54 words):**
> Use case four: IT operations that defend themselves. The Cube ingests new vulnerability feeds and checks which of its twenty-eight monitored components are exposed. Ember proposes the patch or the reconfiguration. Approve it, and Ansible pushes the fix — dry-run first, applied only on your word. Sense. Reason. Act.

**Caption:** `Use case 4 · CVE → Ansible patch — dry-run first, applied on approval`

### Segment 8 — Montage: capacity + Terraform + web search + dashboards · RECORDED (reuse v3 clips)

**On screen:** Quick cuts: **Capacity Management** replay, **Deploy Kubernetes container (Terraform)** replay, **Search the internet** replay (cited answer), dashboard builder.

**Narration (30 words):**
> Capacity checks, shift handovers, Terraform deployments, grounded web search, dashboards on request — thirty-six deterministic tools, twenty-two governed use cases, one cortex, on cue.

**Caption:** `36 tools · 22 use cases · one digital cortex`

### Segment 9 — Value proposition close + end card · MODEL strip → end card

**On screen:** MODEL strip (36 DETERMINISTIC chip + spend meter) → fade to end card.

**Narration (48 words):**
> That's MAC — the Metatron Agentic Commander. Powered by Muse Ember, the Digi Cortex of a private digital brain that sees, remembers, reasons, and acts — only with your approval, at every stage. Five hundred forty-nine tests green. Under a dollar of a ten-dollar budget. Private by design. Governed by human.

**Caption:** `Ember thinks · you approve · the Cube acts`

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

| Segment | Narration words |
|---|---|
| 1 · Opening | 36 |
| 2 · The digital brain | 76 |
| 3 · Ember, the Digi Cortex | 79 |
| 4 · Use case 1: Medical | 44 |
| 5 · Use case 2: Paralegal | 38 |
| 6 · Use case 3: PLC | 54 |
| 7 · Use case 4: IT Ops vuln → Ansible | 54 |
| 8 · Montage | 30 |
| 9 · Close | 48 |
| **Total** | **459 words** |

Narration per segment (Kokoro am_michael), atempo ~1.09 in assembly; target ≤3:00.

## Production notes (for the v4 build, after Rom agrees the script)

- **Reuse v3 clips** (`~/workspace/mac-video/clips3/`): hero, medical, paralegal, plc, capacity, terraform, websearch, modelstrip — all staged recorded replays, $0 new Ember spend.
- **New clips needed**: CVE demo replay + Ansible Patch replay chained for Segment 7 (both already recorded as AIOps demos; capture fresh if the chained cut needs it).
- **New cards**: (1) brain-anatomy diagram (Segment 2); (2) architecture diagram reworked to Digi Cortex + MCP Bus spinal cord (Segment 3, adapt v3 arch card). End card unchanged.
- **Verify at recording**: test count (549 as of Nov 30) and live meter (was $0.75 / 632 calls Nov 30 06:28 EST — "under a dollar" holds unless spend crosses $1.00; re-check the MODEL strip before voicing Segment 9).
- Captions burned in, 1080p, same pipeline as v3 (`~/workspace/mac-video/`).
- Digi-Cortex is Rom's own published concept (romeosiquijor.com, Aug 2025) — the video names it as the design philosophy behind MAC.
