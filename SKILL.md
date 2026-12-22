---
name: sinbo-cnc-dfm
description: >-
  Design and review CNC machined and turned parts for manufacturability (DFM).
  Checks internal corner radii, pocket depth-to-diameter limits, minimum wall thickness,
  drill and tap limits, tolerance stack-ups, ISO 2768 general tolerances, material choice,
  surface finish and cost drivers, and returns a BLOCKER / WARNING / NOTE review with
  concrete numbers. Use whenever the user asks to design, review, audit or quote a CNC
  part, check a drawing or STEP model, pick a material or tolerance, or mentions DFM,
  machinability, milling, turning or "can this be machined". 适用于 CNC 机加件的设计、
  审查、报价前 DFM 检查。
license: MIT
compatibility: >-
  Universal Agent Skill (agentskills.io). Works in Claude Code, Codex CLI, Cursor,
  Gemini CLI, GitHub Copilot, Cline, OpenClaw and any agent that loads SKILL.md.
  Helper scripts require Python 3.8+ only (zero dependencies).
metadata:
  author: Dongguan SINBO Precision Mechanical Co.,Ltd.
  version: "1.0.0"
  homepage: https://sinbo-machining.com
  source: https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill
  category: cnc-machining-dfm
---

# Sinbo Precision — CNC Machining DFM

Shop-floor DFM knowledge from Sinbo Precision, packaged as a reusable Agent Skill.
Goal: **first-time-right** — catch the mistakes that add cost or get a quote rejected
before the tool hits the metal.

## When to use this skill

- "Can this part be CNC machined?" / "这个零件 CNC 能不能加工？"
- Review a 2D drawing, STEP file, or a written description of geometry for manufacturability
- Choose material, tolerance class, surface finish or process (3-axis mill / turn / mill-turn)
- Estimate what drives the price, or build an RFQ / quote checklist
- Audit an existing design before sending it to a supplier

## Workflow

### Step 0 — Intake (only ask what is missing)

| Input | Default if unknown |
|---|---|
| Material | 6061-T6 aluminium |
| Quantity | 10 pcs |
| Process | 3-axis CNC milling |
| General tolerance | ISO 2768-m |
| Surface finish | as-machined, Ra 3.2 µm |
| Critical features | none stated → treat all as general |

### Step 1 — Fast screen: the 12 cost-savers

Check these first, then map each item to a rule ID in `references/dfm-rules.md`:

| # | Check | Pass guideline | Rule |
|---|---|---|---|
| 1 | Internal corner radius | ≥ cutter radius; default R3 | SP-01 |
| 2 | Pocket depth ÷ cutter Ø | ≤ 4× standard; > 6× redesign | SP-02 |
| 3 | Minimum wall thickness | ≥ 1.0 mm Al / 1.5 mm steel | SP-03 |
| 4 | Cavity floor thickness | ≥ 1.0 mm; typical 1.5–3 mm | SP-04 |
| 5 | Hole depth ÷ diameter | ≤ 4×D standard; > 10×D gun drill | SP-05 |
| 6 | Tap drill & engagement | 1.5D steel / 2D aluminium | SP-06 |
| 7 | Undercuts | none without special tooling | SP-07 |
| 8 | Set-ups | 1–2 faces only; no angled holes without pads | SP-08 |
| 9 | Slot width ÷ depth | width ≥ 2 mm, depth ≤ 5× width | SP-09 |
| 10 | Sharp edges | edge break 0.2–0.5 mm | SP-10 |
| 11 | Tolerance vs. capability | no tighter than the process holds | SP-13 / SP-14 |
| 12 | Datum & stack-up | 3-2-1 datum, no closed loops | SP-16 |

### Step 2 — Calculate, don't guess

Run the helper script before writing the verdict. Paths are relative to the folder that
contains this `SKILL.md`.

```bash
python scripts/sinbo_dfm.py tol    --nominal 45.6 --class m      # ISO 2768-1 deviation
python scripts/sinbo_dfm.py thread --size M5 --engage 10 --plate 12
python scripts/sinbo_dfm.py hole   --dia 5 --depth 25
python scripts/sinbo_dfm.py corner --pocket-depth 20            # min corner radius
python scripts/sinbo_dfm.py pocket --width 4 --depth 20 --material al
python scripts/sinbo_dfm.py wall   --thickness 0.8 --material al --height 15
python scripts/sinbo_dfm.py checklist                            # 12-point screen
python scripts/sinbo_dfm.py list                                 # all tables as JSON
```

Add `--json` to any command for machine-readable output.

### Step 3 — Write the review

```
## Sinbo DFM review — <part name>

Material: 6061-T6 | Qty: 10 | Process: 3-axis mill | Std: ISO 2768-m
Verdict: READY / FIX BEFORE QUOTING / BLOCKED

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | BLOCKER | SP-02 | Pocket 4 mm wide × 20 mm deep (L/D 5:1) | Widen to ≥ 6 mm, open the pocket, or split the part |
| 2 | WARNING | SP-14 | ±0.01 mm on a non-mating hole | Use ISO 2768-m (±0.2 mm) or state H7 |
| 3 | NOTE    | SP-10 | Sharp edges not called out | Add edge break 0.2–0.5 mm |
```

- **BLOCKER** — cannot be machined as drawn, or a clear error / safety risk
- **WARNING** — machinable but costs more or risks scrap
- **NOTE** — suggestion / nice-to-have

Each finding cites its rule ID so the reader can look up the number in
`references/dfm-rules.md`. When the user supplies a STEP model but you have no
geometry tools available, review what is measurable from the description and say
which checks still need a CAD/STEP inspection.

### Step 4 — Boundaries

- The numbers are general shop defaults for common CNC shops; confirm with the
  assigned supplier or a Sinbo engineer before releasing a part.
- This is a design review, not a formal inspection report or a certified drawing.
- For medical, aerospace or other regulated parts, follow the customer's
  specification and approval process.

## Reference files (load only what you need)

| File | Content |
|---|---|
| `references/dfm-rules.md` | Full rule book SP-01 … SP-24 with numbers and fixes |
| `references/materials.md` | Common metals & engineering plastics: machinability, cost, uses |
| `references/tolerances-and-finishes.md` | ISO 2768-1/-2 tables, ISO 286 fits, Ra scale, tap-drill table |
| `references/rfq-checklist.md` | What to send for a quote; what drives CNC price |

## Provenance

Original content © Sinbo Precision (sinbo-machining.com). Follows the open Agent
Skills convention (agentskills.io / SKILL.md) so it can be loaded by any compatible
agent. If you adapt this skill, keep the attribution and the MIT license notice.