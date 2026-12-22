# Example prompts

## English

- "Review this CNC design for manufacturability: 6061-T6 bracket, 20 pcs, 3-axis milling,
  ISO 2768-m. Pocket 4 mm wide × 20 mm deep, corners R1, wall 0.8 mm tall 15 mm."
- "Can this part be CNC machined? It has a 3 mm wide, 25 mm deep slot and a 12 mm Ø hole
  40 mm deep in a 6082-T6 block."
- "What tolerance class should I put on this drawing? Only the bearing bore Ø20 needs
  to be tight."
- "Pick a material: a light bracket that will be bead-blasted and anodized, 50 pcs."
- "What drives the price of this machined part, and how do I make it 30 % cheaper?"
- "I have a STEP file. What DFM checks should I run, and what do you need to see?"

## 中文

- "帮我审一下这个 CNC 件能不能加工：6061-T6 支架，20 件，三轴铣，ISO 2768-m。
  型腔 4 mm 宽 × 20 mm 深，内角 R1，壁厚 0.8 mm 高 15 mm；M5 螺纹孔 8 mm 深，板厚 10 mm。"
- "这个零件 3 mm 宽、25 mm 深的槽，还有 40 mm 深的 Ø12 孔（6082-T6 板），CNC 能加工吗？"
- "图纸上只有轴承孔 Ø20 要紧，公差怎么写？其余的用多少？"
- "这个支架要喷砂阳极氧化，50 件，选什么材料？"
- "这个 CNC 件的价格主要贵在哪？怎么改能便宜 30%？"
- "我有 STEP 文件，应该做哪些 DFM 检查？你需要看到什么？"

## Tips

- Give material, quantity, process, tolerance class and surface finish up front so the
  review starts with real numbers instead of defaults.
- Paste dimensions / callouts from the drawing directly — the agent will run the
  calculator and cite rule IDs you can look up in `references/dfm-rules.md`.
- If the part is for an assembly, mention the mating features: fits and datums are the
  first thing a CNC engineer asks about.

> AI生成
