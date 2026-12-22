#!/usr/bin/env python3
"""
sinbo_dfm.py — quick CNC manufacturability (DFM) calculators.

Sinbo Precision · https://sinbo-machining.com
MIT License · Python 3.8+, zero third-party dependencies.

Usage examples:
    python sinbo_dfm.py tol     --nominal 45.6 --class m
    python sinbo_dfm.py thread  --size M5 --engage 10 --plate 12
    python sinbo_dfm.py hole    --dia 5 --depth 25
    python sinbo_dfm.py corner  --pocket-depth 20
    python sinbo_dfm.py pocket  --width 4 --depth 20 --material al
    python sinbo_dfm.py wall    --thickness 0.8 --material al --height 15
    python sinbo_dfm.py checklist
    python sinbo_dfm.py list
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from typing import Optional

# --------------------------------------------------------------------------
# Data (shop defaults — see references/ for explanations)
# --------------------------------------------------------------------------

# ISO 2768-1 linear deviations, mm. Each row: (upper_bound, deviation)
# Lower bound = previous row's upper bound (exclusive), upper bound inclusive.
ISO2768_1 = {
    "f": [(3, 0.05), (6, 0.05), (30, 0.1), (120, 0.15), (400, 0.2), (1000, 0.3), (2000, 0.5)],
    "m": [(3, 0.1), (6, 0.1), (30, 0.2), (120, 0.3), (400, 0.5), (1000, 0.8), (2000, 1.2), (4000, 2.0)],
    "c": [(3, 0.2), (6, 0.3), (30, 0.5), (120, 0.8), (400, 1.2), (1000, 2.0), (2000, 3.0), (4000, 4.0)],
    "v": [(3, None), (6, 0.5), (30, 1.0), (120, 1.5), (400, 2.5), (1000, 4.0), (2000, 6.0), (4000, 8.0)],
}

# ISO 2768-2 flatness / straightness, mm: (upper_bound, deviation)
ISO2768_2 = {
    "H": [(10, 0.05), (30, 0.10), (100, 0.20), (300, 0.30), (1000, 0.40), (3000, 0.50)],
    "K": [(10, 0.10), (30, 0.20), (100, 0.40), (300, 0.60), (1000, 0.80), (3000, 1.00)],
    "L": [(10, 0.20), (30, 0.40), (100, 0.80), (300, 1.20), (1000, 1.60), (3000, 2.00)],
}

# Coarse metric threads: size -> (tap drill diameter, pitch, D)
THREADS = {
    "M2": (1.6, 0.4, 2.0),
    "M2.5": (2.05, 0.45, 2.5),
    "M3": (2.5, 0.5, 3.0),
    "M4": (3.3, 0.7, 4.0),
    "M5": (4.2, 0.8, 5.0),
    "M6": (5.0, 1.0, 6.0),
    "M8": (6.8, 1.25, 8.0),
    "M10": (8.5, 1.5, 10.0),
    "M12": (10.2, 1.75, 12.0),
    "M16": (14.0, 2.0, 16.0),
    "M20": (17.5, 2.5, 20.0),
}

# Standard solid-carbide end-mill diameters, mm (common catalogue sizes)
ENDMILL_DIA = [1, 2, 3, 4, 5, 6, 8, 10, 12, 16, 20]

# Minimum wall thickness by material (mm) and recommended wall
MIN_WALL = {"al": 1.0, "steel": 1.5, "plastic": 1.5}
REC_WALL = {"al": 2.0, "steel": 2.0, "plastic": 2.5}

# Thread engagement factor (× nominal diameter) by material
ENGAGE_FACTOR = {"al": 2.0, "steel": 1.5, "plastic": 3.0}

MATERIAL_ALIASES = {
    "al": "al", "aluminium": "al", "aluminum": "al", "6061": "al", "7075": "al",
    "steel": "steel", "ss": "steel", "stainless": "steel",
    "plastic": "plastic", "pom": "plastic", "peek": "plastic",
}

HOLE_REGIMES = [
    (4.0, "standard", "standard twist drill — normal production"),
    (8.0, "caution", "peck cycle / through-coolant; slower, check chip evacuation"),
    (10.0, "special", "step drill or careful cycle; risk — consider redesign"),
    (float("inf"), "redesign", "> 10×D — gun drilling or EDM; redesign if possible"),
]


def _r(x: float, nd: int = 2) -> float:
    """Round for display / JSON."""
    return round(float(x), nd)


def _material(m: str) -> str:
    key = (m or "al").strip().lower()
    if key not in MATERIAL_ALIASES:
        raise SystemExit(f"unknown material '{m}' (use al / steel / plastic)")
    return MATERIAL_ALIASES[key]


# --------------------------------------------------------------------------
# Calculations
# --------------------------------------------------------------------------

def iso2768_linear(nominal: float, cls: str = "m") -> Optional[dict]:
    """Return {'class','nominal','deviation','low','high'} or None if not defined."""
    cls = (cls or "m").strip().lower()
    if cls not in ISO2768_1:
        raise SystemExit("class must be one of f / m / c / v")
    if nominal <= 0:
        raise SystemExit("nominal must be > 0")
    for hi, dev in ISO2768_1[cls]:
        if nominal <= hi:
            if dev is None:
                return None
            return {
                "class": cls,
                "nominal": _r(nominal, 3),
                "deviation": _r(dev, 3),
                "low": _r(nominal - dev, 3),
                "high": _r(nominal + dev, 3),
            }
    return None


def iso2768_flatness(length: float, cls: str = "K") -> Optional[dict]:
    cls = (cls or "K").strip().upper()
    if cls not in ISO2768_2:
        raise SystemExit("flatness class must be H / K / L")
    if length <= 0:
        raise SystemExit("length must be > 0")
    for hi, dev in ISO2768_2[cls]:
        if length <= hi:
            return {"class": cls, "length": _r(length, 3), "deviation": _r(dev, 3)}
    return None


def thread_calc(size: str, engage: Optional[float] = None, material: str = "al",
                through: bool = False, plate: Optional[float] = None) -> dict:
    key = (size or "").strip().upper().replace("X", "×").split("×")[0].strip()
    if key not in THREADS:
        raise SystemExit(f"unknown thread '{size}' (known: {', '.join(THREADS)})")
    drill, pitch, d = THREADS[key]
    mat = _material(material)
    factor = ENGAGE_FACTOR[mat]
    rec_engage = factor * d
    if engage is None:
        engage = rec_engage

    # blind hole: thread engagement + 2 pitches (chips + tap lead)
    hole_depth = math.ceil((engage + 2 * pitch) * 2) / 2.0   # round up to 0.5 mm
    min_plate = hole_depth + max(drill / 2.0, 1.0)
    min_plate = math.ceil(min_plate * 2) / 2.0

    warnings = []
    if engage < 1.0 * d:
        warnings.append(f"engagement {engage:g} mm is < 1×D ({d:g} mm) — weak thread")
    if engage > rec_engage * 1.2:
        warnings.append(f"engagement {engage:g} mm is more than the recommended {rec_engage:g} mm ({factor:g}×D for {mat})")
    if drill < 2.0:
        warnings.append("threads below M3 are fragile — consider a threaded insert")

    out = {
        "thread": key,
        "tap_drill_mm": _r(drill, 2),
        "pitch_mm": _r(pitch, 2),
        "nominal_diameter_mm": _r(d, 1),
        "material": mat,
        "engagement_mm": _r(engage, 2),
        "recommended_engagement_mm": _r(rec_engage, 2),
        "through": bool(through),
        "hole_depth_mm": "through" if through else _r(hole_depth, 1),
        "min_plate_thickness_mm": "through" if through else _r(min_plate, 1),
        "warnings": warnings,
    }
    if plate is not None and not through and plate < min_plate:
        out["warnings"].append(
            f"plate {plate:g} mm is thinner than the minimum {min_plate:g} mm for this hole")
    return out


def hole_calc(dia: float, depth: float, through: bool = False) -> dict:
    if dia <= 0 or depth <= 0:
        raise SystemExit("dia and depth must be > 0")
    ratio = depth / dia
    regime, note = "standard", ""
    for limit, name, text in HOLE_REGIMES:
        if ratio <= limit:
            regime, note = name, text
            break
    warnings = []
    if dia < 1.0:
        warnings.append("micro drill (< Ø1 mm) — slow and fragile")
    if ratio > 4.0 and not through:
        warnings.append(f"depth/dia = {ratio:.1f} — blind hole needs peck cycles; risk of wandering")
    if through and ratio > 10.0:
        warnings.append("through hole > 10×D — gun drill territory; consider redesign")
    return {
        "dia_mm": _r(dia, 2),
        "depth_mm": _r(depth, 2),
        "ratio": _r(ratio, 1),
        "through": bool(through),
        "regime": regime,
        "note": note,
        "warnings": warnings,
    }


def corner_calc(pocket_depth: float, radius: Optional[float] = None,
                endmill: Optional[float] = None) -> dict:
    """Minimum internal corner radius that lets a stiff cutter reach pocket_depth."""
    if pocket_depth <= 0:
        raise SystemExit("pocket-depth must be > 0")
    required_dia = pocket_depth / 4.0                      # L/D ≤ 4 → D ≥ depth/4
    dia = next((d for d in ENDMILL_DIA if d > required_dia), ENDMILL_DIA[-1])
    min_radius = dia / 2.0
    out = {
        "pocket_depth_mm": _r(pocket_depth, 1),
        "required_cutter_dia_mm": _r(required_dia, 2),
        "standard_cutter_dia_mm": dia,
        "min_corner_radius_mm": _r(min_radius, 1),
        "warnings": [],
    }
    if radius is not None:
        out["given_corner_radius_mm"] = _r(radius, 2)
        if radius < min_radius:
            out["warnings"].append(
                f"corner R{radius:g} is below the recommended R{min_radius:g} for a "
                f"{pocket_depth:g} mm deep pocket → L/D > 4 risk")
        # which cutter fits a given radius
        if radius * 2 <= 20:
            out["max_cutter_dia_for_given_radius_mm"] = _r(radius * 2, 1)
    if endmill is not None:
        out["given_endmill_dia_mm"] = _r(endmill, 1)
        out["reachable_depth_at_LD4_mm"] = _r(endmill * 4.0, 1)
    return out


def pocket_calc(width: float, depth: float, material: str = "al") -> dict:
    if width <= 0 or depth <= 0:
        raise SystemExit("width and depth must be > 0")
    mat = _material(material)
    ratio = depth / width          # worst case: cutter ≤ width
    regime = "ideal"
    if ratio > 6.0:
        regime = "redesign"
    elif ratio > 4.0:
        regime = "caution"
    warnings = []
    if width < 2.0:
        warnings.append("slot narrower than 2 mm — tiny fragile cutter; consider wire EDM")
    if ratio > 4.0:
        warnings.append(
            f"depth/width = {ratio:.1f} — max depth for standard ≤ 4× width ({4*width:g} mm); "
            f"widen the pocket, open a side, or split the part")
    if 2.0 <= width < 4.0 and depth > 10:
        warnings.append("narrow deep pocket — reduce depth or use a long-reach tool (slower, costlier)")
    return {
        "width_mm": _r(width, 2),
        "depth_mm": _r(depth, 2),
        "depth_to_width": _r(ratio, 1),
        "material": mat,
        "regime": regime,
        "max_standard_depth_mm": _r(4.0 * width, 1),
        "min_corner_radius_mm": _r(max(0.5, (min(ENDMILL_DIA, key=lambda d: abs(d - width / 2.0)) / 2.0)), 1),
        "warnings": warnings,
    }


def wall_calc(thickness: float, material: str = "al", height: Optional[float] = None) -> dict:
    if thickness <= 0:
        raise SystemExit("thickness must be > 0")
    mat = _material(material)
    min_w, rec_w = MIN_WALL[mat], REC_WALL[mat]
    verdict = "ok"
    warnings = []
    if thickness < min_w:
        verdict = "thin"
        warnings.append(f"wall {thickness:g} mm is below the {mat} minimum {min_w:g} mm")
    elif thickness < rec_w:
        verdict = "acceptable"
        warnings.append(f"wall {thickness:g} mm is workable but below the recommended {rec_w:g} mm")
    out = {
        "thickness_mm": _r(thickness, 2),
        "material": mat,
        "min_wall_mm": min_w,
        "recommended_wall_mm": rec_w,
        "verdict": verdict,
        "warnings": warnings,
    }
    if height is not None and height > 0:
        slenderness = height / thickness
        out["height_mm"] = _r(height, 2)
        out["height_to_thickness"] = _r(slenderness, 1)
        if slenderness > 5.0:
            warnings.append(
                f"height/thickness = {slenderness:.1f} — tall thin wall will chatter; add ribs or thicken")
    return out


CHECKLIST = [
    ("SP-01", "Internal corner radius", "≥ cutter radius; default R3"),
    ("SP-02", "Pocket depth ÷ cutter Ø", "≤ 4× standard; > 6× redesign"),
    ("SP-03", "Minimum wall thickness", "≥ 1.0 mm Al / 1.5 mm steel"),
    ("SP-04", "Cavity floor thickness", "≥ 1.0 mm; typical 1.5–3 mm"),
    ("SP-05", "Hole depth ÷ diameter", "≤ 4×D standard; > 10×D gun drill"),
    ("SP-06", "Tap drill & engagement", "1.5D steel / 2D aluminium"),
    ("SP-07", "Undercuts", "none without special tooling"),
    ("SP-08", "Set-ups", "1–2 faces; no angled holes without pads"),
    ("SP-09", "Slot width ÷ depth", "width ≥ 2 mm, depth ≤ 5× width"),
    ("SP-10", "Sharp edges", "edge break 0.2–0.5 mm"),
    ("SP-13/14", "Tolerance vs. capability", "no tighter than the process holds"),
    ("SP-16", "Datum & stack-up", "3-2-1 datum, no closed loops"),
]


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def _emit(args, payload, text: str) -> None:
    if getattr(args, "json", False):
        print(json.dumps(payload, indent=2))
    else:
        print(text)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        prog="sinbo_dfm.py",
        description="Sinbo Precision — quick CNC DFM calculators.",
    )
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true", help="print JSON")
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, help_text):
        return sub.add_parser(name, help=help_text, parents=[common])

    s = add("tol", "ISO 2768-1 linear general tolerance")
    s.add_argument("--nominal", type=float, required=True)
    s.add_argument("--class", dest="cls", default="m", choices=list("fmcv"))
    s = add("flatness", "ISO 2768-2 flatness tolerance")
    s.add_argument("--length", type=float, required=True)
    s.add_argument("--class", dest="cls", default="K")

    s = add("thread", "tap drill, hole depth and plate thickness")
    s.add_argument("--size", required=True)
    s.add_argument("--engage", type=float, default=None)
    s.add_argument("--material", default="al")
    s.add_argument("--through", action="store_true")
    s.add_argument("--plate", type=float, default=None)

    s = add("hole", "hole depth-to-diameter check")
    s.add_argument("--dia", type=float, required=True)
    s.add_argument("--depth", type=float, required=True)
    s.add_argument("--through", action="store_true")

    s = add("corner", "minimum internal corner radius")
    s.add_argument("--pocket-depth", type=float, required=True)
    s.add_argument("--radius", type=float, default=None)

    s = add("pocket", "pocket depth / width check")
    s.add_argument("--width", type=float, required=True)
    s.add_argument("--depth", type=float, required=True)
    s.add_argument("--material", default="al")

    s = add("wall", "minimum wall thickness")
    s.add_argument("--thickness", type=float, required=True)
    s.add_argument("--material", default="al")
    s.add_argument("--height", type=float, default=None)

    add("checklist", "print the 12-point quick screen")
    add("list", "dump all tables as JSON")

    args = p.parse_args(argv)

    if args.cmd == "tol":
        r = iso2768_linear(args.nominal, args.cls)
        if r is None:
            _emit(args, None, f"ISO 2768-{args.cls} is NOT defined for {args.nominal:g} mm "
                              f"(usually < 0.5 mm or class v below 3 mm) — use an individual tolerance")
            return 0
        _emit(args, r,
              f"ISO 2768-{r['class']} · {r['nominal']:g} mm → ±{r['deviation']:g} mm  "
              f"| accepted range {r['low']:g} … {r['high']:g} mm")
        return 0

    if args.cmd == "flatness":
        r = iso2768_flatness(args.length, args.cls)
        if r is None:
            _emit(args, None, f"ISO 2768-2 class {args.cls} is NOT defined for {args.length:g} mm")
            return 0
        _emit(args, r, f"ISO 2768-2 class {r['class']} · {r['length']:g} mm → "
                        f"flatness {r['deviation']:g} mm")
        return 0

    if args.cmd == "thread":
        r = thread_calc(args.size, args.engage, args.material, args.through, args.plate)
        lines = [
            f"{r['thread']} · tap drill Ø{r['tap_drill_mm']:g} · pitch {r['pitch_mm']:g} · "
            f"recommended engagement {r['recommended_engagement_mm']:g} mm ({r['material']})",
        ]
        if r["through"]:
            lines.append("through hole — no blind-hole depth required")
        else:
            lines.append(f"modeled hole depth (incl. tap lead) ≥ {r['hole_depth_mm']:g} mm → "
                         f"min plate thickness {r['min_plate_thickness_mm']:g} mm")
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines))
        return 0

    if args.cmd == "hole":
        r = hole_calc(args.dia, args.depth, args.through)
        lines = [f"Ø{r['dia_mm']:g} × {r['depth_mm']:g} deep → ratio {r['ratio']:g}× "
                 f"→ {r['regime'].upper()} ({r['note']})"]
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines))
        return 0

    if args.cmd == "corner":
        r = corner_calc(args.pocket_depth, args.radius)
        lines = [f"pocket depth {r['pocket_depth_mm']:g} mm → min corner radius "
                 f"R{r['min_corner_radius_mm']:g} (Ø{r['standard_cutter_dia_mm']:g} cutter, "
                 f"L/D ≤ 4)"]
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines))
        return 0

    if args.cmd == "pocket":
        r = pocket_calc(args.width, args.depth, args.material)
        lines = [f"{r['width_mm']:g} mm wide × {r['depth_mm']:g} mm deep → depth/width "
                 f"{r['depth_to_width']:g} → {r['regime'].upper()} "
                 f"(max standard depth {r['max_standard_depth_mm']:g} mm)"]
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines))
        return 0

    if args.cmd == "wall":
        r = wall_calc(args.thickness, args.material, args.height)
        lines = [f"{r['thickness_mm']:g} mm wall ({r['material']}) → {r['verdict'].upper()} "
                 f"(min {r['min_wall_mm']:g}, recommended {r['recommended_wall_mm']:g} mm)"]
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines))
        return 0

    if args.cmd == "checklist":
        rows = [f"{i + 1:>2}. {rid:<8} {name:<26} {rule}" for i, (rid, name, rule) in enumerate(CHECKLIST)]
        _emit(args, [{"id": a, "check": b, "guideline": c} for a, b, c in CHECKLIST],
              "Sinbo CNC quick screen\n" + "\n".join(rows))
        return 0

    if args.cmd == "list":
        print(json.dumps({
            "iso2768_1": ISO2768_1, "iso2768_2": ISO2768_2,
            "threads": THREADS, "endmill_dia": ENDMILL_DIA,
            "min_wall": MIN_WALL, "recommended_wall": REC_WALL,
            "engage_factor": ENGAGE_FACTOR,
        }, indent=2))
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())