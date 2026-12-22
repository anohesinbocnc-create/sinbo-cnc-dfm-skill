# Changelog

## 1.0.0 — 2026-12-22

Initial public release by Sinbo Precision.

- `SKILL.md` — 12-point quick screen, 4-step review workflow, BLOCKER / WARNING / NOTE
  output format, provenance notes.
- `references/dfm-rules.md` — 24-rule DFM rule book (SP-01 … SP-24) with shop-default
  numbers and fixes: geometry, threads, tolerances, materials, finishes, stock.
- `references/materials.md` — metals & engineering plastics quick reference
  (machinability, relative cost, typical uses).
- `references/tolerances-and-finishes.md` — ISO 2768-1 (f/m/c/v), ISO 2768-2 (H/K/L),
  ISO 286 fits, surface roughness scale, metric coarse tap-drill table.
- `references/rfq-checklist.md` — RFQ checklist and CNC cost drivers.
- `scripts/sinbo_dfm.py` — zero-dependency calculator: `tol`, `flatness`, `thread`,
  `hole`, `corner`, `pocket`, `wall`, `checklist`, `list`, with `--json` output.
- `tests/test_sinbo_dfm.py` — 24 unit tests.
- `examples/` — sample review report and prompt examples (EN / 中文).
- `.claude-plugin/plugin.json` — Claude Code plugin manifest.
- MIT license.

> AI生成
