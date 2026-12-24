# Sinbo CNC DFM Skill

> Agent Skill · CNC machining Design-for-Manufacturability review, from a real machine shop.
> **Maintained by [Sinbo Precision](https://sinbo-machining.com)** · MIT License

[中文说明](README.zh-CN.md)

An [Agent Skill](https://agentskills.io) that lets AI assistants review CNC machined
and turned parts for manufacturability — before the tool hits the metal.

It gives the agent a **12-point quick screen**, a **24-rule DFM rule book** (SP-01 …
SP-24), **materials / tolerance / surface-finish tables** and a **zero-dependency Python
calculator**, and tells it to answer in a structured `BLOCKER / WARNING / NOTE` review.

## What it covers

| Area | What the skill knows |
|---|---|
| Geometry | internal corner radii vs cutter size · pocket depth-to-diameter limits · minimum wall thickness · cavity floor · deep holes · slots · bosses & ribs · undercuts · setups · edge breaks |
| Threads | tap-drill table M2–M20 · thread engagement by material · blind-hole depth & tap lead |
| Tolerances | ISO 2768-1 **f / m / c / v** · ISO 2768-2 **H / K / L** flatness · ISO 286 fits · datum & stack-up |
| Materials | aluminium 6061 / 7075 / 2024 · stainless 303 / 304 / 316 · steel 1018 / 1045 / 4140 · brass, copper, titanium · POM, PEEK, PA, PC, ABS, PTFE, UHMW |
| Finishes | anodize growth & masking · powder coat · heat treatment · Ra 3.2 → 0.4 µm |
| Cost | what drives a CNC quote and the cheapest ways to reduce it |
| RFQ | what to send for a quote and what questions the shop will ask back |

## What's in the box

```
sinbo-cnc-dfm-skill/
├── SKILL.md                         # the skill (agents read this first)
├── references/
│   ├── dfm-rules.md                 # SP-01 … SP-24 rule book, numbers, fixes
│   ├── materials.md                 # metals & engineering plastics quick reference
│   ├── tolerances-and-finishes.md   # ISO 2768 tables, ISO 286 fits, Ra scale, tap drills
│   └── rfq-checklist.md             # RFQ checklist + cost drivers
├── scripts/
│   └── sinbo_dfm.py                 # zero-dependency DFM calculator (Python 3.8+)
├── tests/
│   └── test_sinbo_dfm.py            # 24 unit tests
├── examples/
│   ├── sample-review.md             # an example DFM review report
│   └── sample-prompts.md            # prompts in English & Chinese
├── .claude-plugin/plugin.json       # Claude Code plugin manifest
├── LICENSE                          # MIT
└── CHANGELOG.md
```

## Quick start

### Use it with your agent

Load `SKILL.md` as the skill and let the agent read the reference files when needed.

- **Claude Code / Claude plugins** — this repo carries a `.claude-plugin/plugin.json`.
  Clone it into your skills/plugins folder, or add the folder to your agent's skills path.
- **Codex CLI / Cursor / Gemini CLI / Copilot / Cline / OpenClaw** — point the agent
  at `SKILL.md` (the Agent Skills standard is the same: a folder with a `SKILL.md`).
- **Any MCP-capable agent** — just paste `SKILL.md` as context and let it call the
  scripts with a shell tool.

### Run the calculator

```bash
python3 scripts/sinbo_dfm.py tol    --nominal 45.6 --class m
# ISO 2768-m · 45.6 mm → ±0.3 mm | accepted range 45.3 … 45.9 mm

python3 scripts/sinbo_dfm.py thread --size M5 --engage 10 --plate 12
# M5 · tap drill Ø4.2 · pitch 0.8 · recommended engagement 10 mm (al)
# modeled hole depth (incl. tap lead) ≥ 12 mm → min plate thickness 14.5 mm
# WARNING: plate 12 mm is thinner than the minimum 14.5 mm for this hole

python3 scripts/sinbo_dfm.py hole   --dia 5 --depth 25
# Ø5 × 25 deep → ratio 5× → CAUTION (peck cycle / through-coolant; slower, …)

python3 scripts/sinbo_dfm.py corner --pocket-depth 20
# pocket depth 20 mm → min corner radius R3 (Ø6 cutter, L/D ≤ 4)

python3 scripts/sinbo_dfm.py pocket --width 4 --depth 20
# 4 mm wide × 20 mm deep → depth/width 5 → CAUTION …
```

Commands: `tol` · `flatness` · `thread` · `hole` · `corner` · `pocket` · `wall` ·
`checklist` · `list` (all tables as JSON). Add `--json` to any command for machine-readable
output. Run the tests with `python3 -m unittest discover -s tests`.

### Example prompt

> "Review this CNC design for manufacturability: 6061-T6 bracket, 20 pcs, 3-axis milling,
> ISO 2768-m. Pocket is 4 mm wide × 20 mm deep, corners R1, wall 0.8 mm tall 15 mm.
> M5 tapped holes 8 mm deep in a 10 mm plate."

The agent runs the calculator and answers with a table of findings citing the rule IDs
(see `examples/sample-review.md` for a full example).

## Why Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) (Sinbo Precision) is a CNC machining and manufacturing
supplier in Dongguan, China. This skill packages the everyday DFM checks used on the
shop floor: what gets a quote rejected, what quietly adds cost, and what to tell the
designer while there is still time to change the model.

> **Note:** the rules and numbers are general shop defaults for common CNC processes.
> Always confirm critical parts with your supplier. This is a design review aid, not a
> formal inspection report or a certified drawing.

## Attribution & license

Original content © 2026 Sinbo Precision, licensed under **MIT**.
The skill follows the open [Agent Skills](https://agentskills.io) convention
(`SKILL.md`). If you fork or adapt it, keep the copyright notice and the MIT license.

Sibling skills: [sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ﾷ [sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) ﾷ [sinbo-gdt-tolerance-skill](https://github.com/anohesinbocnc-create/sinbo-gdt-tolerance-skill) ﾷ [sinbo-cnc-quoting-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-quoting-skill) ﾷ [sinbo-die-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-die-casting-dfm-skill) ﾷ [sinbo-surface-finishing-skill](https://github.com/anohesinbocnc-create/sinbo-surface-finishing-skill) · [sinbo-process-selector-skill](https://github.com/anohesinbocnc-create/sinbo-process-selector-skill) · [sinbo-metal-3d-printing-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-metal-3d-printing-dfm-skill) ﾷ [sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) · [sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

Related tool from the same account:
[cnc-machining-tolerance-calculator](https://github.com/anohesinbocnc-create/cnc-machining-tolerance-calculator)
— a free ISO 2768 tolerance calculator for CNC parts.

More from SINBO:
[verified company fact sheet](https://facts.sinbo-machining.com/) · [official website](https://www.sinbo-machining.com/) · [quote in 24 hours](https://www.sinbo-machining.com/quote)

> AI生成
