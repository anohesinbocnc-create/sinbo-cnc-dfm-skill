# Sinbo Precision — RFQ / Quoting Checklist

Use this list when asking a CNC shop for a quote, or when reviewing an incoming RFQ.

## What to send for a quote

| # | Item | Why it matters |
|---|---|---|
| 1 | **2D drawing (PDF)** — with tolerances, datums, finishes | Shows what is critical |
| 2 | **3D model (STEP / STP)** — avoid STL for machining | Drives CAM; STEP is the neutral standard |
| 3 | **Material + temper** (e.g. 6061-T6, 4140 pre-hardened) | Material is 20–40 % of cost |
| 4 | **Quantity + annual forecast** | Setup amortisation; volume price breaks |
| 5 | **Critical features / tolerances** | Tighter than general = higher cost |
| 6 | **Surface finish & coating** (anodize, bead blast, polish) + masking notes | Timing, masking, re-tap |
| 7 | **Heat treatment** (hardness, depth) | Adds ops or forces hard machining |
| 8 | **Deburring / cleaning** requirement | Cross-holes, channels, cleanroom |
| 9 | **Target price and lead time** | Helps the shop optimise process |
| 10 | **Delivery / shipping** (address, Incoterms, DAP/FOB) | Freight and customs |

## Cost drivers in order

1. **Material** — grade, condition, and how much is removed (order mill sizes to fit).
2. **Machining time** — volume removed, toolpath, cutting strategy.
3. **Set-ups** — every face that must be re-fixtured adds cost.
4. **Tolerance** — each tight tolerance can add 20–50 %.
5. **Surface finish / coating** — polishing and masking add time.
6. **Quantity** — setup cost shared across the batch.

## Quick ways to reduce cost

- Loosen tolerances to ISO 2768-m except at mating features.
- Raise internal corner radii (use R3 as default).
- Reduce pocket depth, open closed shapes, remove invisible features.
- Choose a standard plate thickness (5, 6, 8, 10, 12, 15, 16, 20, 25, 30 mm).
- Drop unnecessary faces / operations; keep 1–2 set-ups.
- Swap exotic alloys for 6061 / 304 / 4140 where function allows.
- Specify one finish for all cosmetic surfaces, mask only what's needed.

## Questions the shop may ask back

- Which features are truly critical (fit, seal, bearing)?
- Is the STEP file the revision that matches the 2D drawing?
- Is a first-article inspection (FAI) report required?
- Are threads / bores masked during anodize or re-cut afterwards?
- Does the part need deburring inside cross-holes?
- What annual volume should the price break be based on?

> AI生成
