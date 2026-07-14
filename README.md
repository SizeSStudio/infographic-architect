# Infographic Architect

Codex skill for creating relationship-first business infographics, editable architecture diagrams, PPT-ready visuals, and one-stop Mermaid/diagram-to-infographic transformation. It defines the semantic model first, then chooses the lightest medium that can preserve it accurately.

This repository is packaged as a Codex skill. The actual agent instructions live in [`SKILL.md`](./SKILL.md); this README is for humans who need to install, share, or update the skill.

## What It Is For

Use this skill when a normal diagram is too plain and the output needs presentation-grade visual hierarchy, for example:

- architecture overview diagrams
- solution and presales infographics
- business-relationship, information-flow, authority, callback, and operating-loop diagrams
- multi-agent collaboration diagrams
- command-center or situational-awareness concepts
- event-bus and integration architecture
- layered platform architecture
- Kubernetes and deployment topology
- world-model, prediction, and risk-analysis diagrams
- Mermaid or DOT diagrams inside documents that need to be understood and redrawn as high-grade visuals
- flowcharts, swimlanes, sequence diagrams, ER diagrams, timelines, roadmaps, Sankey charts, comparison charts, and other diagram-led PPT visuals

The skill supports several output modes. Relationship semantics and the main architecture must remain deterministic; generated imagery is an optional supporting layer, not a substitute for authored structure.

- **SVG:** default for editable, deterministic relationship, architecture, process, and chart pages.
- **PPT/PPTX:** packaged slide or deck output using SVG/raster assets.
- **Imagegen PNG/JPG:** optional spatial, illustrative, or explicitly raster layer after the semantic contract is fixed.
- **Mermaid/DSL:** only when text-diffable source is explicitly requested.
- **HTML:** interactive or embedded rich visuals.

Mermaid and DOT inputs are treated as semantic source material, not visual layouts to copy.

## Installation

Clone this repository into your Codex skills directory:

```bash
git clone git@github.com:SizeSStudio/infographic-architect.git ~/.codex/skills/infographic-architect
```

If you already have the directory, update it with:

```bash
cd ~/.codex/skills/infographic-architect
git pull
```

Restart Codex after installing or updating the skill so it can be discovered.

## How To Use

Ask Codex for an architecture infographic and mention the kind of page you want:

```text
Use infographic-architect to create a multi-agent architecture infographic for a public-safety command center.
```

Chinese prompts work as well:

```text
用 infographic-architect 做一张多智能体协同架构图，适合放进售前方案 PPT。
```

For a spatial or illustrative layer after the relationship structure is fixed:

```text
用 infographic-architect 先定义智慧场馆人流管理的主体、信息流、权责和回路，用 SVG 画清主结构；如果空间场景本身是决策对象，再补一层 imagegen 场景底图。
```

For Mermaid or DOT in a document, ask for transformation rather than raw rendering:

```text
用 infographic-architect 理解这段 mermaid，不要照抄布局，重画成适合方案 PPT 的高级信息图。
```

## Included Templates

Reusable SVG skeletons are under [`assets/templates/`](./assets/templates/):

| Template | Best For |
| --- | --- |
| `three-column-method-loop.svg` | Methodology, decision ladder, memory loop, cross-domain reuse |
| `world-model-flow.svg` | Predictive systems, time-space models, route scoring, risk forecasting |
| `nexus-agent-command.svg` | Multi-agent orchestration, memory, execution, safety, learning loop |
| `layered-agent-platform.svg` | Executive platform architecture with workbench, reasoning, memory, data layers |
| `event-bus-architecture.svg` | Events, APIs, service integration, audit ledger |
| `k8s-deployment-topology.svg` | API gateway, Kubernetes, data stores, monitoring, backup, DR |
| `command-center-scenario-overview.svg` | Scenario-driven command solution with sensing inputs, central world model, action outputs, and agent/value bands |

Template selection guidance is in [`references/template-catalog.md`](./references/template-catalog.md).

Diagram and Mermaid transformation guidance is in [`references/diagram-transformation.md`](./references/diagram-transformation.md).

Imagegen prompt guidance is in [`references/imagegen-infographic.md`](./references/imagegen-infographic.md).

Presentation integration and final-medium QA guidance is in [`references/presentation-integration.md`](./references/presentation-integration.md).

Westwell brand-mode guidance is in [`references/westwell-branding.md`](./references/westwell-branding.md).

## Westwell Brand Mode

For Westwell-facing output, apply the official 2026 blue/green palette and typography rules from `westwell-brand`. Use Key Blue `#001BA6` as the main color, cyan/green accents, light-gray borders, and avoid large orange/red/yellow/purple fills.

Logo placement should normally happen at the PPT/page layer, not inside reusable SVG templates.

## Quality Checks

For local SVG work, run the bundled lint script:

```bash
python3 scripts/svg_infographic_lint.py assets/templates
```

The script catches common risks such as text overflow, missing semantic groups, small labels, and connector lines crossing text. It does not replace manual review. Always render the SVG at the final slide size and inspect the actual image.

The visual QA checklist is in [`references/visual-qa.md`](./references/visual-qa.md).

## Repository Layout

```text
infographic-architect/
├── SKILL.md
├── agents/openai.yaml
├── assets/templates/
├── references/
└── scripts/svg_infographic_lint.py
```

## Updating The Skill

When changing templates or references:

1. Keep `SKILL.md` concise and move detailed guidance into `references/`.
2. Keep SVG templates editable and presentation-safe at `1280x720`.
3. Preserve the Relationship-First Gate: define actors, shared object, transfers, final authority, and callback or gap before choosing media.
4. Run `python3 scripts/svg_infographic_lint.py assets/templates`.
5. Render changed templates at full size and check for text overlap, line crossings, and cramped labels.
6. Commit the changes and push to GitHub.

## Public Repository Boundary

This repository is public. Never commit customer or project evidence, internal QA artifacts, secrets, credentials, private operating language, or identifying examples. Keep reusable methods and generic templates here; keep sensitive project material in its governed internal workspace.
