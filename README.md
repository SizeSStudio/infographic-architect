# Infographic Architect

Codex skill for creating polished, editable architecture infographics for proposals, executive decks, product narratives, technical solutions, and agent-driven system diagrams.

This repository is packaged as a Codex skill. The actual agent instructions live in [`SKILL.md`](./SKILL.md); this README is for humans who need to install, share, or update the skill.

## What It Is For

Use this skill when a normal flowchart is too plain and the output needs presentation-grade visual hierarchy, for example:

- architecture overview diagrams
- solution and presales infographics
- multi-agent collaboration diagrams
- command-center or situational-awareness concepts
- event-bus and integration architecture
- layered platform architecture
- Kubernetes and deployment topology
- world-model, prediction, and risk-analysis diagrams

The skill favors editable SVG templates so the output can be reused in PowerPoint, Keynote, Figma, or other slide workflows.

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

Codex should then load `SKILL.md`, choose the relevant references, and either start from a reusable SVG template or create a new SVG layout.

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

Template selection guidance is in [`references/template-catalog.md`](./references/template-catalog.md).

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
3. Run `python3 scripts/svg_infographic_lint.py assets/templates`.
4. Render changed templates at full size and check for text overlap, line crossings, and cramped labels.
5. Commit the changes and push to GitHub.

## Access

This repository is currently private. Add teammates as GitHub collaborators, or change repository visibility if the skill is safe to share publicly.
