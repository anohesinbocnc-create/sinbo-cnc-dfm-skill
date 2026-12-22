# Sinbo Precision — CNC DFM Rule Book

Rule IDs `SP-01` … `SP-24`. Values are general shop defaults for common CNC
shops (aluminium / steel / stainless / brass / engineering plastics).
Always confirm critical cases with your assigned supplier.

**Severity scale:** `BLOCKER` = cannot machine as drawn / clear error ·
`WARNING` = machinable but costs more or risks scrap · `NOTE` = suggestion.

---

## Geometry

### SP-01 — Internal vertical corner radius

A vertical internal corner is cut by a round tool, so its radius **is** the cutter radius.

| Feature | Default guidance |
|---|---|
| Internal corner radius | **R ≥ 0.5 mm** minimum; **R3 mm** is the everyday default |
| Cutter for corner R | Ø6 end mill → R3 · Ø3 → R1.5 · Ø2 → R1 |
| Corner radius vs depth | R ≥ pocket depth ÷ 8…6 keeps the cutter stiff (see SP-02) |
| Sharp inside corner (R0) | **Not machinable** with a mill — add a relief corner or specify a radius |

**Fix:** raise corner R until a standard end mill fits (Ø1, 2, 3, 4, 5, 6, 8, 10, 12, 16, 20 mm),
or drill a relief hole at the corner and let the walls meet a round pocket.

### SP-02 — Pocket depth vs cutter diameter

| Depth ÷ cutter Ø | Regime | Guidance |
|---|---|---|
| ≤ 4 : 1 | Ideal | Standard carbide end mill, full-speed roughing |
| 4 : 1 – 6 : 1 | Caution | Reduced radial engagement / long-reach or reduced-neck cutter, slower feed |
| > 6 : 1 | Redesign | Hard to cut, chatter, high cost — split the part, open a side, or make it shallower |

- Pocket width should be **≥ 1.2 × cutter Ø**; full-width slotting (1.0 ×) wraps 180° of
  the cutter and spikes cutting force.
- Example: a pocket 4 mm wide × 20 mm deep can only use a ≤ Ø4 cutter → 5 : 1. Widen to
  ≥ 6 mm or open the pocket.

### SP-03 — Minimum wall thickness

| Material | Minimum wall | Recommended |
|---|---|---|
| Aluminium (6061 / 7075) | 1.0 mm | ≥ 2.0 mm |
| Steel / stainless | 1.5 mm | ≥ 2.0 mm |
| Engineering plastics (POM, PC, PA) | 1.5 mm | ≥ 2.0–2.5 mm |

- Tall thin walls are the real problem: height ÷ thickness > ~5 → chatter and deflection.
- **Fix:** add ribs, thicken the base, or split the part.

### SP-04 — Floor / bottom thickness

- Floor between a cavity and the outside face: **≥ 1.0 mm**; typical 1.5–3 mm.
- Thin floors can be machined but need support or a secondary op — flag it.

### SP-05 — Holes

- Standard drill range: Ø0.5–20 mm; below Ø1 mm is a micro-drill (slower, fragile).
- Depth-to-diameter limits:

| Depth ÷ Ø | Guidance |
|---|---|
| ≤ 4 : 1 | Standard twist drill |
| 4 : 1 – 8 : 1 | Peck cycle / through-coolant; slower |
| 8 : 1 – 10 : 1 | Step drill, careful cycle; risk |
| > 10 : 1 | Gun drilling or EDM; redesign if possible |

- A **through hole is cheaper** than a blind hole (no flat-bottom operation).
- Drill entry should be on a **flat face perpendicular to the hole**; on an angled or
  curved surface add a flat pad or the hole will walk.
- Avoid intersecting holes unless the burr can be removed (see SP-24).

### SP-06 — Tapped threads

**Tap-drill diameters (coarse metric, ISO 2306):**

| Thread | Drill | Thread | Drill |
|---|---|---|---|
| M2 × 0.4 | Ø1.6 | M8 × 1.25 | Ø6.8 |
| M2.5 × 0.45 | Ø2.05 | M10 × 1.5 | Ø8.5 |
| M3 × 0.5 | Ø2.5 | M12 × 1.75 | Ø10.2 |
| M4 × 0.7 | Ø3.3 | M16 × 2.0 | Ø14.0 |
| M5 × 0.8 | Ø4.2 | M20 × 2.5 | Ø17.5 |
| M6 × 1.0 | Ø5.0 | — | — |

**Engagement:** 1.5 × D in steel · 2.0 × D in aluminium / brass · more in plastics
(use a threaded insert for any loaded plastic thread).

**Blind hole depth:** engagement + 1.5–2 pitches (chip room + tap lead).
Model the tap-drill hole, not the nominal thread diameter. Avoid threads smaller than
M3 unless the design requires it. If the part is anodized, **mask the threads or
specify re-tap after anodize** (see SP-20).

### SP-07 — Undercuts

- Any undercut, dovetail, T-slot or internal groove needs a special cutter (slit saw,
  T-slot cutter, boring bar) — cannot be cut by a standard end mill from above.
- **Fix:** open the feature to one side, make it from two bolted pieces, or plan a
  special-operation cost.

### SP-08 — Set-ups

- Try to machine all features from **1–2 faces**. Every extra setup adds labour and
  tolerance stack-up.
- Avoid drilling / milling on angled or curved surfaces without a flat pad or boss.
- Use a flat, stable face as the primary clamping face (naturally the datum — SP-16).
- Remember: the part may need a second party to re-chuck it — the datum should survive.

### SP-09 — Slots and narrow features

- Slot width **≥ 2 mm** for a standard end mill; depth ≤ 5 × slot width.
- A slot < 2 mm wide and deep needs a fragile small cutter → wire EDM or redesign.
- Corner radius limits (SP-01) also apply to slot ends.

### SP-10 — Sharp edges

- Specify an **edge break 0.2–0.5 mm** chamfer for all sharp edges; otherwise the
  deburr step is manual and unpriced.
- Never leave a sharp edge where a user or assembler can cut themselves.

### SP-11 — Bosses and ribs

- Boss height ≤ 4 × boss diameter; add a fillet radius at the base.
- Rib thickness ≈ wall thickness or slightly less; ribs are usually cheap; add them to
  stiffen thin walls instead of thickening a whole plate.
- Avoid unsupported slender bosses ("pins").

---

## Tolerances and datums

### SP-13 — General tolerance

- Default non-critical tolerances to **ISO 2768-m** — see the tables in
  `references/tolerances-and-finishes.md`.
- Typical achievable accuracy (common CNC shops): milling ±0.02–0.05 mm, turning
  ±0.01–0.02 mm, reamed hole +0.01, flatness 0.02–0.05 mm over 100 mm.
- Every tolerance tighter than that needs a plan for measuring it and a plan for scrap.

### SP-14 — Over-tolerancing

- Do **not** write ±0.01 mm on a feature unless a mating requirement needs it — a tight
  tolerance can add 20–50 % to machining cost and lead time.
- Tolerances should point at the mating features: holes, shafts, locating faces.

### SP-15 — Fits (ISO 286)

| Fit | Example | Use |
|---|---|---|
| Clearance | H7/g6, H7/h6 | sliding / locating pins |
| Transition | H7/k6, H7/m6 | accurate location, mild press |
| Interference / press | H7/p6, H7/r6 | press-fit bushings, bearings |

Show limits explicitly (e.g. `Ø20 H7 = 20.000 / 20.021`). Add a lead-in chamfer.

### SP-16 — Datum and tolerance stack-up

- Use a flat machined face as **datum A**; pick two perpendicular faces for B and C.
- Stack all toleranced dimensions in one direction; **never close a tolerance loop** —
  closed loops over-constrain and force scrap.
- A feature dimensioned from a rough face inherits that face's tolerance.

---

## Materials and finishes

### SP-19 — Material selection

See `references/materials.md` for the full table.

- **6061-T6 aluminium** — default for most machined parts; machines well, anodizes well.
- **7075-T6** — higher strength; note it anodizes darker and is more prone to crack in
  the short-transverse direction.
- **2024-T351** — fatigue-critical parts; less corrosion resistant.
- **Stainless:** 303 free-machining, 304 general, 316/316L marine & chemical.
- **Steel:** 1018 general, 1045 for shafts, 4140 pre-hardened for strength without
  post heat-treat.
- **Brass C360** — free-machining; electrical / fittings.
- **Engineering plastics:** POM (Delrin), PEEK, PA6/PA66 (nylon), PC, ABS, PTFE.
  They machine cleanly but move with temperature — anneal before tight-tolerance work.
- **Ti-6Al-4V** — slow and expensive; avoid tight corner radii and thin walls.

### SP-20 — Anodizing and coatings

- Type II anodize grows roughly 0.005–0.025 mm per surface (check with the coater) —
  it affects fits and threads. **Mask threads and precision bores** or specify
  re-tap / re-bore after coating.
- Type III (hard anodize) builds more; hardened surfaces require heavier masking.
- Powder coat grows ~0.05–0.1 mm per surface — mask threads, bores, mating faces.
- Anodize applies to aluminium only; steel must be plated, blued, or painted.
- Clearly state which faces / threads are decorative vs. functional.

### SP-21 — Surface finish

| Finish | Ra | Notes |
|---|---|---|
| As-machined (default) | Ra 3.2 µm (N8) | visible tool marks, fine for most parts |
| Fine machined | Ra 1.6 µm (N7) | lighter feed |
| Fine / polished | Ra 0.8 µm (N6) | adds time/cost |
| Ground / lapped | Ra 0.4 µm or better | only if needed for seals / optics |

Do not call out Ra 0.4 µm on cosmetic areas unless really required.

### SP-22 — Heat treatment

- Hardening after machining can distort thin walls and holes — plan operations after
  heat-treat (hard turning / grinding) or leave grinding stock.
- Specify hardness and case depth — vague callouts invite expensive assumptions.

### SP-23 — Standard stock

- Design thickness to the next standard plate: **5, 6, 8, 10, 12, 15, 16, 20, 25, 30, 40, 50 mm**
  (more sizes exist per mill). Less to remove = less cost.
- Use standard bar / round stock diameters where possible.

### SP-24 — Burrs, chips and cleaning

- State deburring for cross-holes and interrupted edges; otherwise a burr stays hidden.
- Internal channels / crevices may need ultrasonic or high-pressure cleaning — mention it.
- Parts in contact with electronics / vacuum need chip-free cleaning.

---

## Cost notes (use in reviews)

CNC price is driven by, in roughly this order:

1. **Material** — type, grade, and how much is removed (buy-to-size helps).
2. **Machining time** — volume removed, toolpath length, number of operations.
3. **Set-ups / fixtures** — every additional face costs.
4. **Tolerance** — every tight tolerance can add 20–50 %.
5. **Surface finish & coatings**.
6. **Quantity** — setup cost is amortised; 1 pc vs. 100 pcs changes per-piece a lot.

Cheapest wins first: loosen over-tight tolerances, raise corner radii, reduce depth,
remove unnecessary faces, use standard stock.

> AI生成
