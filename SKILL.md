---
name: infographic-architect
description: >
  Create polished, editable architecture infographics and one-stop diagram-to-infographic transformations for proposals, product narratives, command-center concepts, technical solutions, layered platforms, event-bus architectures, deployment topologies, agent-driven systems, and data/story charts. Use when the user asks to make or improve an infographic, 架构图, 信息图, 方案总览图, 技术架构图, 智能体协作图, PPT architecture slide, 多智能体架构图, flowchart, swimlane, sequence diagram, C4, dataflow, timeline, org chart, SWOT, fishbone, journey, Kanban, Sankey, statistical chart, Mermaid/DOT conversion, or when a normal diagram is too plain and the output needs presentation-grade visual hierarchy.
---

# Infographic Architect

## Core Use

Turn complex solution content into a presentation-grade information graphic: editable SVG when structure and later editing matter, or a generated raster image when the scene is too visually dense or illustrative to author reliably as SVG.

This skill understands diagram source as raw structure and transforms it into an executive/presales visual. It is for slides where the graphic itself must explain a system, mechanism, architecture, operating model, analytical comparison, or agent workflow.

## Workflow

1. Identify the narrative job of the graphic:
   - architecture map
   - multi-flow convergence
   - layered capability stack
   - agent collaboration chain
   - operating loop
   - scenario network
   - event bus or integration topology
   - deployment or infrastructure topology
   - workflow, swimlane, sequence, state, C4, dataflow, or network diagram
   - timeline, roadmap, org chart, journey, decision tree, or method map
   - comparison, distribution, proportion, matrix, Sankey, or risk chart
   - implementation roadmap
2. Read the matching reference:
   - For Mermaid/DOT understanding, diagram-to-infographic transformation, chart families, and examples, read `references/diagram-transformation.md`.
   - For layout patterns, read `references/visual-grammar.md`.
   - For intelligent-agent platform narratives, read `references/agent-narratives.md`.
   - To start from a reusable skeleton, read `references/template-catalog.md` and copy one SVG from `assets/templates/`.
   - Before finalizing, read `references/visual-qa.md`.
3. Pick the rendering mode:
   - Use editable SVG for architecture, flows, layers, object models, loops, matrices, roadmaps, and most PPT diagrams.
   - Use PNG only when the output is for a Markdown/report asset and editability is not required.
   - Use HTML when the user asks for an embeddable interactive or rich document visual.
   - Use Mermaid/DSL only when the user explicitly asks for text-diffable diagram source.
   - Use generated raster imagery for immersive scene backgrounds, dense illustrated maps, or object-rich visuals where editability is less important than visual realism.
   - For PPT work, prefer SVG unless the user explicitly accepts raster or the visual cannot be made cleanly as SVG.
4. Build a one-screen composition first:
   - one headline conclusion
   - one primary reading path
   - three to seven major modules
   - no nested cards unless the nested region is a real tool surface
5. Visual QA before delivery:
   - Render at the final aspect ratio.
   - Inspect actual screenshots, not only source SVG.
   - If exporting to PPT, inspect an exported-slide screenshot as well as the SVG screenshot.
   - Check for text collisions, line crossings, clipped labels, weak reading order, and over-dense microcopy.
   - Run `scripts/svg_infographic_lint.py <svg-or-directory>` when working with local SVG files.

## Diagram Transformation

When the user provides Mermaid, DOT, or a plain diagram request, treat it as source material for an infographic, not as final artwork. Read `references/diagram-transformation.md`, understand the intent and structure, then redraw it with presentation-grade hierarchy.

For Mermaid or DOT, interpret the structure first: nodes, edges, labels, groups, participants, states, tasks, metrics, and implied narrative. Recompose it into this skill's style instead of copying the source layout or blindly rendering the raw syntax, unless the user explicitly asks for Mermaid/DSL output.

For statistical charts inside a proposal slide, treat the chart as a message-bearing module. Add only enough axes, labels, legends, and callouts to support the slide's conclusion; avoid dashboard clutter.

## SVG Authoring Rules

- Use full 16:9 canvas `viewBox="0 0 1280 720"` for PPT unless the user requested another format.
- Keep a 48-60 px safe margin.
- Use top-level `<g id="...">` groups for semantic regions.
- Use rounded panels with radius 8-10 px, thin borders, and clear banding.
- Make arrows and connectors subordinate to content: they should guide reading, not dominate.
- Keep text inside its owning shape; split lines manually when needed.
- Fix overflow by adjusting line breaks, font size, padding, box size, or z-order. Do not delete meaningful modules merely to avoid layout work.
- Prefer stable geometry: define panel bands, row heights, and label positions before filling text.
- Use icons as labels, not decoration.
- Avoid decorative gradients, blobs, and cinematic backgrounds for architecture infographics.

## Template Use

Use `assets/templates/` when a requested page matches a common architecture pattern. Copy the template into the project, replace placeholder labels, then tune geometry. Templates are starting structures, not finished slides.

Available template families:

- `three-column-method-loop.svg`: decision ladder + memory/human loop + cross-domain transfer.
- `world-model-flow.svg`: inputs -> spatiotemporal graph -> world model -> outputs, with agent/runtime and adaptation bands.
- `nexus-agent-command.svg`: top events, memory sidecar, central orchestrator, execution layer, learning and safety loops.
- `layered-agent-platform.svg`: workbenches over reasoning, world model, memory, facts, sources, with guardrail rail.
- `event-bus-architecture.svg`: UI portals and services around a central event bus with protocol legend.
- `k8s-deployment-topology.svg`: API gateway, Kubernetes services, data/messaging, monitoring, backup, DR site.

## Delivery Standard

A finished infographic must be understandable at slide-sorter size, readable at full screen, and defensible in a client conversation. If a page needs explanation before the structure can be understood, simplify the graphic before polishing colors.
