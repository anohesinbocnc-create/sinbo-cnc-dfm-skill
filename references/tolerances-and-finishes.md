# Sinbo Precision — Tolerances & Surface Finish Reference

## ISO 2768-1 — general tolerances for linear dimensions (mm)

| Nominal size range (mm) | f | m | c | v |
|---|---|---|---|---|
| 0.5 – 3 | ±0.05 | ±0.1 | ±0.2 | — |
| 3 – 6 | ±0.05 | ±0.1 | ±0.3 | ±0.5 |
| 6 – 30 | ±0.1 | ±0.2 | ±0.5 | ±1.0 |
| 30 – 120 | ±0.15 | ±0.3 | ±0.8 | ±1.5 |
| 120 – 400 | ±0.2 | ±0.5 | ±1.2 | ±2.5 |
| 400 – 1000 | ±0.3 | ±0.8 | ±2.0 | ±4.0 |
| 1000 – 2000 | ±0.5 | ±1.2 | ±3.0 | ±6.0 |
| 2000 – 4000 | — | ±2.0 | ±4.0 | ±8.0 |

Range convention: **lower bound exclusive, upper bound inclusive** — 45 mm is in
30 – 120, 120 mm is in 30 – 120 (not 120 – 400), 120.1 mm is in 120 – 400.

A drawing note `ISO 2768-m` (or `-mK`) applies to dimensions without an individual
tolerance. It does **not** apply to mating features (use ISO 286 fits), individually
toleranced dims, or chamfers / radii unless stated.

## ISO 2768-2 — straightness & flatness (mm)

| Nominal length range (mm) | H | K | L |
|---|---|---|---|
| ≤ 10 | 0.05 | 0.10 | 0.20 |
| > 10 – 30 | 0.10 | 0.20 | 0.40 |
| > 30 – 100 | 0.20 | 0.40 | 0.80 |
| > 100 – 300 | 0.30 | 0.60 | 1.20 |
| > 300 – 1000 | 0.40 | 0.80 | 1.60 |
| > 1000 – 3000 | 0.50 | 1.00 | 2.00 |

The H / K / L letters cover straightness, flatness, parallelism, perpendicularity,
angularity, symmetry, circularity and cylindricity in ISO 2768-2; the table above shows
the flatness column used most often. Note `ISO 2768-mK` means linear class **m** plus
geometrical class **K**.

## Typical achievable accuracy (common CNC shops)

| Process / feature | Normal | Tight (adds cost) |
|---|---|---|
| CNC milling, linear | ±0.05 mm | ±0.02 mm |
| CNC turning, diameter | ±0.02 mm | ±0.01 mm |
| Reamed hole | +0.01 mm | H7 |
| Surface flatness (100 mm) | 0.05 mm | 0.02 mm |
| Surface roughness (as-machined) | Ra 3.2 µm | Ra 0.8 µm (polished) |
| Angularity | ±0.5° | ±0.1° |

## ISO 286 — common hole / shaft fits (indicative)

| Fit type | Hole | Shaft | Use |
|---|---|---|---|
| Clearance (slide) | H7 | g6 / h6 | locating pins, sliding parts |
| Transition | H7 | k6 / m6 | accurate location, light press |
| Interference (press) | H7 | p6 / r6 | bushings, bearing seats |

Example limits: `Ø20 H7` = 20.000 / 20.021 mm · `Ø20 h6` = 19.987 / 20.000 mm.
Always state limits explicitly on the drawing for fits; add lead-in chamfers.

## Surface roughness (Ra) — conversion

| N grade | Ra (µm) | Ra (µin) | Typical way to get it |
|---|---|---|---|
| N12 | 50 | 2000 | rough cut |
| N11 | 25 | 1000 | rough cut |
| N10 | 12.5 | 500 | coarse finish |
| N9 | 6.3 | 250 | standard finish |
| **N8** | **3.2** | **125** | **standard CNC finished cut — default** |
| N7 | 1.6 | 63 | finer feed |
| N6 | 0.8 | 31.6 | fine / light polish |
| N5 | 0.4 | 16 | polished / ground |
| N4 | 0.2 | 8 | lapped |
| N3 | 0.1 | 4 | super-finish |

Tool marks in the feed direction are normal for as-machined faces; they are **not**
surface defects unless the drawing sets a tighter Ra.

## Metric coarse thread — tap drill (ISO 2306)

| Thread | Drill | Thread | Drill |
|---|---|---|---|
| M2 × 0.4 | Ø1.6 | M8 × 1.25 | Ø6.8 |
| M2.5 × 0.45 | Ø2.05 | M10 × 1.5 | Ø8.5 |
| M3 × 0.5 | Ø2.5 | M12 × 1.75 | Ø10.2 |
| M4 × 0.7 | Ø3.3 | M16 × 2.0 | Ø14.0 |
| M5 × 0.8 | Ø4.2 | M20 × 2.5 | Ø17.5 |
| M6 × 1.0 | Ø5.0 | — | — |

Tip: `python scripts/sinbo_dfm.py thread --size M4 --engage 8 --plate 12` prints the
tap drill, depth and minimum plate thickness for a given engagement.

> AI生成
