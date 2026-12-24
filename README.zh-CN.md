# Sinbo CNC DFM Skill（中文说明）

> Agent Skill · 来自真实加工厂的 CNC 可制造性设计（DFM）审查技能
> **由 [Sinbo Precision](https://sinbo-machining.com) 维护** · MIT 许可证

[English](README.md)

这是一个给 AI 助手用的 [Agent Skill](https://agentskills.io)：在刀具落到金属之前，
帮你把 CNC 铣削/车削零件的可制造性问题先查出来。

技能里包含：**12 项快速筛查**、**24 条 DFM 规则库**（SP-01 … SP-24）、**材料 / 公差 /
表面处理速查表**、以及一个**零依赖的 Python 计算器**。AI 会按 `BLOCKER / WARNING / NOTE`
三级给出结构化审查报告。

## 覆盖内容

| 方面 | 技能里有什么 |
|---|---|
| 几何 | 内角半径vs刀具直径 · 型腔深度比 · 最小壁厚 · 腔底厚度 · 深孔 · 窄槽 · 凸台/加强筋 · 倒扣 · 装夹面数 · 倒角去毛刺 |
| 螺纹 | M2–M20 底孔表 · 按材料的旋合长度 · 盲孔深度与丝锥引导 |
| 公差 | ISO 2768-1 **f/m/c/v** · ISO 2768-2 **H/K/L** 平面度 · ISO 286 配合 · 基准与公差链 |
| 材料 | 铝 6061/7075/2024 · 不锈钢 303/304/316 · 钢 1018/1045/4140 · 黄铜/铜/钛 · POM、PEEK、PA、PC、ABS、PTFE、UHMW |
| 表面 | 阳极氧化增厚与屏蔽 · 喷粉 · 热处理 · Ra 3.2 → 0.4 µm |
| 成本 | 什么决定 CNC 报价，最省钱的改法有哪些 |
| 询价 | 报价要发什么资料，加工厂会反问什么 |

## 目录结构

```
sinbo-cnc-dfm-skill/
├── SKILL.md                         # 技能主文件（AI 先读这个）
├── references/
│   ├── dfm-rules.md                 # SP-01 … SP-24 规则库：数值 + 改法
│   ├── materials.md                 # 金属与工程塑料速查
│   ├── tolerances-and-finishes.md   # ISO 2768 表、ISO 286 配合、粗糙度、底孔表
│   └── rfq-checklist.md             # 询价清单 + 成本驱动因素
├── scripts/
│   └── sinbo_dfm.py                 # 零依赖 DFM 计算器（Python 3.8+）
├── tests/
│   └── test_sinbo_dfm.py            # 24 个单元测试
├── examples/
│   ├── sample-review.md             # 审查报告示例
│   └── sample-prompts.md            # 中英文提示词示例
├── .claude-plugin/plugin.json       # Claude Code 插件清单
├── LICENSE                          # MIT
└── CHANGELOG.md
```

## 快速上手

### 在 AI 助手里加载

- **Claude Code** — 仓库自带 `.claude-plugin/plugin.json`，克隆到 skills/plugins 目录即可。
- **Codex CLI / Cursor / Gemini CLI / Copilot / Cline / OpenClaw** — 让助手读 `SKILL.md`
  即可（Agent Skills 标准：一个文件夹 + 一个 `SKILL.md`）。
- **任何能跑命令行的 Agent** — 把 `SKILL.md` 当上下文，让它在 shell 里调用脚本。

### 跑计算器

```bash
python3 scripts/sinbo_dfm.py tol    --nominal 45.6 --class m
# ISO 2768-m · 45.6 mm → ±0.3 mm | 合格范围 45.3 … 45.9 mm

python3 scripts/sinbo_dfm.py thread --size M5 --engage 10 --plate 12
# M5 · 底孔 Ø4.2 · 螺距 0.8 · 推荐旋合 10 mm (al)
# 建模孔深（含引导）≥ 12 mm → 最小板厚 14.5 mm
# WARNING: 12 mm 板厚小于所需 14.5 mm

python3 scripts/sinbo_dfm.py corner --pocket-depth 20
# 型腔深 20 mm → 最小内角半径 R3（Ø6 刀具，长径比 ≤ 4）

python3 scripts/sinbo_dfm.py pocket --width 4 --depth 20
# 4 mm 宽 × 20 mm 深 → 深宽比 5 → CAUTION …
```

命令：`tol` · `flatness` · `thread` · `hole` · `corner` · `pocket` · `wall` · `checklist` ·
`list`（导出全部表格 JSON）。任何命令加 `--json` 得到机器可读输出；测试用
`python3 -m unittest discover -s tests`。

### 示例提示词

> "帮我审一下这个 CNC 件能不能加工：6061-T6 支架，20 件，三轴铣，ISO 2768-m。
> 型腔 4 mm 宽 × 20 mm 深、内角 R1、壁厚 0.8 mm 高 15 mm；M5 螺纹孔 8 mm 深，板厚 10 mm。"

AI 跑一遍计算器后，按 SP 规则编号给出 `BLOCKER / WARNING / NOTE` 表格（完整示例见
`examples/sample-review.md`）。

## 关于 Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)（Sinbo Precision）是一家位于中国东莞的 CNC 精密加工与
制造供应商。这个技能把车间日常的 DFM 检查打包成了 AI 能直接调用的格式：什么会导致
报价被拒、什么会悄悄加价、在改图还来得及的时候告诉设计师改什么。

> **注意：** 规则和数值是常见 CNC 工艺的通用经验值，关键零件请务必与你的供应商确认。
> 本技能是设计审查辅助工具，不是正式检验报告或认证图纸。

官方资料：[公司事实表](https://facts.sinbo-machining.com/) · [官网](https://www.sinbo-machining.com/) · [24 小时报价](https://www.sinbo-machining.com/quote)

## 许可与署名

原创内容 © 2026 Sinbo Precision，**MIT** 许可。
技能遵循开放的 [Agent Skills](https://agentskills.io) 约定（`SKILL.md`）。
如果 fork 或改编，请保留版权声明和 MIT 许可证。

Sibling skills: [sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ﾷ [sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) ﾷ [sinbo-gdt-tolerance-skill](https://github.com/anohesinbocnc-create/sinbo-gdt-tolerance-skill) ﾷ [sinbo-cnc-quoting-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-quoting-skill) ﾷ [sinbo-die-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-die-casting-dfm-skill) ﾷ [sinbo-surface-finishing-skill](https://github.com/anohesinbocnc-create/sinbo-surface-finishing-skill) · [sinbo-process-selector-skill](https://github.com/anohesinbocnc-create/sinbo-process-selector-skill) · [sinbo-metal-3d-printing-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-metal-3d-printing-dfm-skill) ﾷ [sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) · [sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

同账号相关工具：
[cnc-machining-tolerance-calculator](https://github.com/anohesinbocnc-create/cnc-machining-tolerance-calculator)
— 免费的 CNC 零件 ISO 2768 公差计算器。

> AI生成
