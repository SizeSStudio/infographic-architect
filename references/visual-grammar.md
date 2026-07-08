# Visual Grammar

Use these patterns for presentation-grade architecture infographics.

## Pattern Selection

| Need | Pattern | Notes |
| --- | --- | --- |
| Many inputs become one operational view | Multi-flow convergence | Horizontal lanes on top or left; converge into a fact/state node. |
| Explain technical platform layers | Layered capability stack | 4-7 horizontal bands; each band has one responsibility and 2-4 concise modules. |
| Explain domain objects and extensibility | Object model hub | Central package with surrounding objects; use dashed boundary to show reusable domain model. |
| Explain how work happens | Process or agent chain | Numbered steps with one primary arrow path; sidecars for optional helpers. |
| Explain governance | Decision matrix | 3 columns max; show authority boundary and output artifact. |
| Explain rollout | Roadmap ladder | 4-6 milestones; each milestone must have concrete output. |
| Explain scenario operations | Network map | Nodes are places or states; thick arrows show dominant movement. |
| Explain agent reuse across domains | Methodology triptych | Three vertical panels: decision path, memory/human loop, cross-domain migration; add bottom capability strip. |
| Explain predictive platform logic | World-model flow | Inputs -> graph/time-space builder -> model stack -> outputs; add runtime and domain-adaptation bands. |
| Explain integration architecture | Event bus map | Central bus with portals, platform services, audit ledger, protocol legend. |
| Explain deployment architecture | Infrastructure topology | Gateway -> cluster -> data/messaging with side rails for monitoring, backup, DR. |

## Composition Rules

- Start from the reading path, not from available data.
- Use one dominant structure per page. Add secondary loops or sidebars only if they clarify the main structure.
- Keep section labels outside cards when they label a row or band.
- Do not put page-level sections inside floating cards unless the card represents a real framed system.
- Prefer 3-column, 4-stage, or 5-step structures. Six or more peer modules often need grouping.
- If a page has more than 12 labels, create hierarchy: title, section labels, card labels, captions.
- Dense architecture pages can carry 30-60 labels only when text is tiered: major band labels, compact module labels, and small captions. Treat long prose as speaker-note material.
- Preserve a strong original structure during refinement. When a page is structurally useful but has overlaps, fix spacing, wrapping, line height, font size, panel dimensions, or z-order before removing content.

## Spacing Rules

- Safe margin: 48-60 px.
- Header zone: 36-92 px.
- Content zone: 112-640 px.
- Footer zone: 660-704 px.
- Minimum gap between cards: 16 px.
- Minimum gap between text and border: 14 px.
- Minimum gap between line/arrow and text: 8 px.
- Minimum gap between section labels and panel borders: 10 px.
- For labels inside pills or small cards, keep 10-14 px horizontal padding and manually wrap above 10-12 Chinese characters.
- Avoid placing a horizontal divider through the vertical center of a label; move either the label or divider.

## Text Rules

- Headline: conclusion, not category label.
- Subtitle: one sentence explaining how to read the page.
- Module labels: noun phrase or verb phrase under 12 Chinese characters when possible.
- Captions: split into two lines instead of shrinking below 12 px.
- Never let long English identifiers dominate Chinese proposal slides; pair them with Chinese role names.
- For PPT export, assume text will shift slightly. Leave 8-12 px extra right padding inside small boxes.
- In mixed icon+text cards, title and caption should usually be two separate lines, not a single crowded line.

## Color Rules

- Use one primary brand color, one data blue, one operational green, one warning orange, one risk red, and neutral pale panels.
- Color encodes role or risk. Do not color every card differently without meaning.
- Dense pages need more white than color.
- For Westwell-facing deliverables, override the generic semantic palette with the official blue/green system: Key Blue `#001BA6`, Transition Blue `#00B3FF`, Symbiosis Green `#00B700`, New-Intelligence Green `#00FF2D`, `#0084D4`, `#2CCCD3`, `#5BC2E7`, plus neutrals `#F4F6FB`, `#E4E7F4`, `#545859`, `#1A1D2E`. Avoid large orange/red/yellow/purple areas; express warning or risk through line weight, icons, dashed boundaries, labels, and intensity rather than off-brand fills.

## Template Patterns

- Three-column methodology: left ladder for deterministic decision path, center loop for human-in-the-loop memory, right stack for migration/reuse. Use a bottom strip for shared engineering capabilities.
- World-model flow: keep the spatial graph central and visual; model stack should be three large horizontal modules; outputs should be a right rail of small cards.
- Nexus command center: place orchestrator in the center, memory on the left, execution on the right, and learning/safety loops along the bottom.
- Layered platform: horizontal bands work best when each band has one large left icon and 4-6 equal modules. Put governance as a right-side vertical rail.
- Event bus architecture: make the bus a dominant horizontal capsule; connect portals and services with labeled protocol chips; keep audit ledger on a separate colored path.
- Deployment topology: use a large cluster block, clear side rails for monitoring/backup/DR, and a bottom data/messaging band.
