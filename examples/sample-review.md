# Example — Sinbo DFM review

**Input prompt:** "Review this CNC design for manufacturability: 6061-T6 bracket, 20 pcs,
3-axis milling, ISO 2768-m. Pocket is 4 mm wide × 20 mm deep, corners R1, wall 0.8 mm
tall 15 mm. M5 tapped holes 8 mm deep in a 10 mm plate."

**Calculator runs**

```text
$ python3 scripts/sinbo_dfm.py pocket --width 4 --depth 20 --material al
4 mm wide × 20 mm deep → depth/width 5 → CAUTION (max standard depth 16 mm)
WARNING: depth/width = 5.0 — max depth for standard ≤ 4× width (16 mm); widen …

$ python3 scripts/sinbo_dfm.py corner --pocket-depth 20 --radius 1
pocket depth 20 mm → min corner radius R3 (Ø6 cutter, L/D ≤ 4)
WARNING: corner R1 is below the recommended R3 for a 20 mm deep pocket → L/D > 4 risk

$ python3 scripts/sinbo_dfm.py wall --thickness 0.8 --material al --height 15
0.8 mm wall (al) → THIN (min 1, recommended 2 mm)
WARNING: wall 0.8 mm is below the al minimum 1 mm
WARNING: height/thickness = 18.8 — tall thin wall will chatter; add ribs or thicken

$ python3 scripts/sinbo_dfm.py thread --size M5 --engage 8 --plate 10
M5 · tap drill Ø4.2 · pitch 0.8 · recommended engagement 10 mm (al)
modeled hole depth (incl. tap lead) ≥ 10 mm → min plate thickness 12.5 mm
WARNING: plate 10 mm is thinner than the minimum 12.5 mm for this hole
```

**Output**

## Sinbo DFM review — bracket

Material: 6061-T6 | Qty: 20 | Process: 3-axis mill | Std: ISO 2768-m
Verdict: **FIX BEFORE QUOTING**

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | BLOCKER | SP-03 | 0.8 mm wall on a 15 mm tall feature is below the 1.0 mm aluminium minimum; height/thickness 18.8 → chatter | Thicken to ≥ 2.0 mm or add ribs; reduce height |
| 2 | WARNING | SP-02 | Pocket 4 mm wide × 20 mm deep → depth/width 5.0, standard max 16 mm | Widen to ≥ 5–6 mm, open a side, or reduce depth to ≤ 16 mm |
| 3 | WARNING | SP-01 | Pocket corners R1 for a 20 mm deep pocket → Ø2 cutter at L/D 10 | Change corners to R3 (Ø6 cutter) or split the pocket |
| 4 | WARNING | SP-06 | M5 × 8 mm deep in a 10 mm plate: modeled hole depth ≥ 10 mm → min plate 12.5 mm | Increase plate to ≥ 12.5 mm, or use a through hole / shorter engagement (≥ 5 mm) with a thinner feature |
| 5 | NOTE | SP-10 | Edge break not specified | Add "break all edges 0.2–0.5 mm" |
| 6 | NOTE | SP-14 | All other dimensions assumed ISO 2768-m | State critical fits explicitly (e.g. hole H7) if any |

**Cost hints:** fixing #1–#3 removes the main cost drivers (long-reach tooling, slow
feed, scrapped thin walls). If the 4 mm pocket is functionally required, consider a
bolted sub-plate instead.

> General shop defaults — confirm with your supplier before release.

> AI生成
