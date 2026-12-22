# Sinbo Precision — Materials Quick Reference

Machinability: **A** = easy, **B** = good, **C** = fair, **D** = difficult / slow.
Cost: **$** low · **$$** medium · **$$$** high · **$$$$** very high.

> Relative ratings only — real cost depends on geometry, quantity and finish.

## Metals

| Material | Grade / temper | Mach. | Cost | Typical use | Notes |
|---|---|---|---|---|---|
| Aluminium | 6061-T6 | A | $ | brackets, fixtures, housings, plates | Default choice; anodizes well |
| Aluminium | 7075-T6 | A–B | $$ | high-strength, aerospace, moulds | Higher strength; darker anodize; avoid short-transverse crack paths |
| Aluminium | 2024-T351 | B | $$ | fatigue parts | Poor corrosion resistance — protect it |
| Aluminium | 5083 | B | $ | welded structures, marine | Less machinable than 6061 |
| Brass | C36000 | A | $$ | fittings, connectors, electrical | Best machinability among copper alloys |
| Copper | C11000 | B | $$$ | busbars, thermal | Gummy, hard to chip — slow |
| Stainless | 303 | B | $$ | shafts, small automatic parts | Free-machining; slightly lower corrosion resistance |
| Stainless | 304 / 304L | C | $$ | general, food contact | Work-hardens; moderate speeds |
| Stainless | 316 / 316L | C | $$$ | marine, chemical | Better corrosion; more difficult than 304 |
| Stainless | 17-4 PH | C | $$$ | high-strength shafts, valve parts | Heat-treatable; watch warpage |
| Steel | 1018 | A | $ | general low-carbon parts | Case-hardenable |
| Steel | 1045 | A | $ | shafts, gears | Medium carbon; improved strength |
| Steel | 4140 (pre-hardened) | B–C | $$ | strength parts without heat-treat | Pre-hardened stock saves post-heat-treat |
| Steel | P20, H13 | C | $$$ | moulds, tooling | Tool steels |
| Titanium | Ti-6Al-4V | D | $$$$ | aerospace, medical | Slow, low thermal conductivity, expensive |
| Magnesium | AZ31 / AZ91 | B | $$ | lightweight parts | Flammable chips — special handling |

## Engineering plastics

| Material | Abbrev. | Mach. | Cost | Typical use | Notes |
|---|---|---|---|---|---|
| Polyoxymethylene (Delrin) | POM | A | $ | gears, bushings, jigs, fixtures | Very stable; low friction |
| PEEK | PEEK | B | $$$$ | high-temp, chemical, medical | Expensive; high strength at temperature |
| Polyamide (Nylon) | PA6 / PA66 | A | $ | rollers, wear parts | Absorbs moisture → check dimensions |
| Polycarbonate | PC | B | $ | guards, clear parts | Stress-cracking risk with some coolants |
| Acrylonitrile butadiene styrene | ABS | A | $ | enclosures, prototypes | Common 3D-print and machined plastic |
| Polytetrafluoroethylene | PTFE | A–B | $$ | low-friction, chemical seals | Creeps; non-sticky; thermal expansion |
| Ultra-high-molecular-weight PE | UHMWPE | A | $$ | wear strips, sheaves | Low friction, poor adhesion |
| Polyvinyl chloride | PVC | B | $ | chemical piping / blocks | Beware chloride corrosion of steel chips |
| Acetal (generic) | Acetal | A | $ | same family as POM | See POM |

**Plastic rules of thumb:** anneal before tight-tolerance machining · add 1.5–2× margin
on thermal fit · keep flat parts clamped kindly (soft jaws) · sharp edges chip.

## Pick quick

- Generic machined bracket: **6061-T6**
- High strength + light: **7075-T6**
- Corrosion / food: **304** or **316L**
- Shaft: **1045 / 4140** or **303** stainless
- Wear + low friction: **POM (Delrin)**
- High-temperature / chemical: **PEEK**
- Electrical: **brass C36000** or **copper C11000**
- Medical: **Ti-6Al-4V**, **316L**, PEEK (follow the applicable spec)

> AI生成
