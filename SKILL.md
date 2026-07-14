---
name: infographic-architect
description: >
  Use when a proposal, presentation, architecture page, Mermaid/DOT diagram, workflow, roadmap, comparison, chart, or technical narrative needs a presentation-grade infographic, or when deciding whether the visual should own a full slide or be embedded as an editable SVG/bitmap component inside a separately composed PPT/HTML page.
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
   - If the page brief includes a Sales Handoff, preserve `sales_job`, `primary_stakeholder`, `belief_shift`, `evidence_posture`, `reasonable_customer_inference`, and `next_question`. The infographic may improve expression but must not change the commercial claim, evidence level, or customer decision boundary. If these fields are absent, infer only the visual/narrative job; do not invent buyer roles, stakeholder stance, urgency, or commitment.
2. Read the matching reference:
   - For Mermaid/DOT understanding, diagram-to-infographic transformation, chart families, and examples, read `references/diagram-transformation.md`.
   - For actual spatial/illustrative image prompts, spatial reference-then-overlay workflows, or explicit raster delivery, read `references/imagegen-infographic.md`.
   - For layout patterns, read `references/visual-grammar.md`.
   - For intelligent-agent platform narratives, read `references/agent-narratives.md`.
   - For Westwell-facing output, read `references/westwell-branding.md` and apply the official Westwell blue/green palette, typography, icon, and PPT rules.
   - To start from a reusable skeleton, read `references/template-catalog.md` and copy one SVG from `assets/templates/`.
   - Before finalizing, read `references/visual-qa.md`.
3. For PPT/HTML/page work, decide the **presentation role before the rendering format**. Read `references/presentation-integration.md` and classify the page as:
   - `full-slide`: the infographic itself can carry the conclusion, evidence, relationships, and reading path.
   - `embedded-primary`: the presentation page owns the title, takeaway, evidence, context, and rhythm; the infographic is the main embedded visual.
   - `supporting`: provide only a small flow, chart, icon group, or explanatory visual element.
   - `no-infographic`: recommend text, numbers, table, whitespace, or another page composition when these communicate better.
   Treat complex architecture as `embedded-primary` by default unless it passes the full-slide independence test. Do not generate a full-slide infographic merely because the source content is complex or the user asked for visuals on every section.
   Also run the customer-inference test: can the customer state the reasonable conclusion and remaining boundary from the page without a long seller explanation? If not, keep the infographic as an embedded element and let the presentation shell carry evidence, business meaning, objections, and the next question.
4. Run the **Relationship-First Gate before choosing a mode**:
   - If the audience must read business relationships, information flow, rules, responsibility, decision rights, exceptions, or callbacks, first write a semantic contract with: `actors`, `shared_object`, `transferred_facts_or_actions`, `final_authority`, and `receipt_or_gap`.
   - Build the main relationship structure as deterministic SVG or PPT so every actor, transfer, authority boundary, exception, and receipt remains inspectable and editable.
   - Imagegen cannot substitute for or art-direct this relationship structure merely because it appears visually plain. Route the semantic contract to `references/visual-grammar.md`; use scene imagery only as a secondary layer unless spatial reality itself is under review.
5. Choose or confirm the output mode:
   - **Imagegen PNG/JPG:** use for actual spatial/illustrative composition or an explicit raster request such as "生图", "imagegen", or "生成图片". Deterministic relationship structure remains required even when the final delivery is raster.
   - **Editable SVG:** best for architecture diagrams, Mermaid transformations, PPT diagrams, exact labels, and later editing. This remains the default for technical and presales diagrams.
   - **PPT/PPTX:** best when the user wants a deck or slide page. Build slide-ready SVG/raster assets first, then compose into PPT using the environment's presentation workflow.
   - **Mermaid/DSL:** only when the user explicitly wants diffable text diagram source.
   - **HTML:** only for interactive or rich embedded visuals.
   - If the user explicitly chooses a mode, follow it. If the user asks for options, present Image / SVG / PPT with tradeoffs. If they do not choose, select the mode that best matches the deliverable.
6. For actual spatial or illustrative composition, run a reference-then-deterministic-overlay pass when useful:
   - First identify the evidence-backed spatial scene or illustrative object: yard map, venue floor, road network, equipment layout, or another object-rich composition.
   - Use a generated reference only for the spatial or illustrative layer, then add exact labels, routes, boundaries, and decision annotations as deterministic SVG/PPT overlays.
   - Do not use “too plain or diagram-like” as a reason to imagegen a relationship structure governed by the Relationship-First Gate.
7. Preserve normal diagram and chart capabilities:
   - Flowchart, swimlane, sequence, ER, class, state, C4, dataflow, network, decision tree, mind map, Kanban, Gantt, timeline, org chart, roadmap, journey, SWOT, fishbone, Venn, bar/line/pie/radar/heatmap/scatter/Sankey/funnel/waterfall/treemap/combo charts remain supported.
   - Do not force these into imagegen. Use SVG/HTML/DSL when precision, editability, or text correctness matters.
   - For Mermaid/DOT source, understand the semantics first, then choose the output mode. Do not blindly render the source syntax unless the user asks for raw Mermaid/Graphviz output.
8. Pick the rendering mode details:
   - Use editable SVG for architecture, flows, layers, object models, loops, matrices, roadmaps, and most PPT diagrams.
   - Use PNG for explicit standalone raster delivery and for verified or generated spatial/illustrative layers when editability is unnecessary. If the page contains relationship semantics, author the deterministic relationship structure first, then composite or rasterize it.
   - Use HTML when the user asks for an embeddable interactive or rich document visual.
   - Use Mermaid/DSL only when the user explicitly asks for text-diffable diagram source.
   - Use generated raster imagery for immersive scene backgrounds, dense illustrated maps, or object-rich visuals where editability is less important than visual realism.
   - For PPT work, prefer SVG unless the user explicitly accepts raster or the visual cannot be made cleanly as SVG.
9. Build a one-screen composition first:
   - one headline conclusion
   - one primary reading path
   - three to seven major modules
   - no nested cards unless the nested region is a real tool surface
10. Visual QA before delivery:
   - Render at the final aspect ratio.
   - Inspect actual screenshots, not only source SVG.
   - If exporting to PPT, inspect an exported-slide screenshot as well as the SVG screenshot.
   - Check for text collisions, line crossings, clipped labels, weak reading order, and over-dense microcopy.
   - Run `scripts/svg_infographic_lint.py <svg-or-directory>` when working with local SVG files.

## Presentation Integration Boundary

The infographic is not automatically the page. For a presentation deliverable, let the presentation workflow construct the page shell first when the role is `embedded-primary` or `supporting`, then embed the infographic as an element. The page shell normally owns the headline, takeaway, supporting evidence, business context, navigation, and brand furniture.

Use `full-slide` only when the infographic remains understandable and defensible without a separate title band, evidence panel, or explanatory sidebar. Otherwise deliver a component SVG or raster asset with an explicit target box and aspect ratio. Read `references/presentation-integration.md` for the decision test, ownership contract, and asset handoff fields.

For presales work, visual polish is not the same as decision usefulness. An architecture diagram that mainly helps the seller explain products is usually an `embedded-primary` asset. A full-slide infographic must help the customer independently understand the business implication, evidence posture, remaining boundary, and reasonable next question. Avoid architecture-as-credibility-theater: technical density, many boxes, and branded terminology do not count as proof.

## Diagram Transformation

When the user provides Mermaid, DOT, or a plain diagram request, treat it as source material for an infographic, not as final artwork. Read `references/diagram-transformation.md`, understand the intent and structure, then redraw it with presentation-grade hierarchy.

For Mermaid or DOT, interpret the structure first: nodes, edges, labels, groups, participants, states, tasks, metrics, and implied narrative. Recompose it into this skill's style instead of copying the source layout or blindly rendering the raw syntax, unless the user explicitly asks for Mermaid/DSL output.

For statistical charts inside a proposal slide, treat the chart as a message-bearing module. Add only enough axes, labels, legends, and callouts to support the slide's conclusion; avoid dashboard clutter.

## Imagegen Spatial or Illustrative Infographics

Use imagegen when the user explicitly wants raster output or when an actual spatial or illustrative composition benefits from generated imagery. Read `references/imagegen-infographic.md` before prompting. Relationship, decision, responsibility, validation, ROI, evidence, and operating-loop structure remains deterministic SVG/PPT under the Relationship-First Gate.

Imagegen is strong for visual richness, spatial scenes, and object-heavy illustration. It is weaker than SVG/PPT for exact text, dense labels, connectors, and later editing. Keep all exact labels and semantic relationships deterministic; use generated reference imagery only for the spatial or illustrative layer.

## Westwell Branding

When the artifact is Westwell-facing or the user asks for Westwell style, apply the official Westwell palette instead of generic semantic colors. Do not use approximate blues, large orange/red/purple fills, or generic PowerPoint colors. Use `#001BA6` as the primary heading/control color, `#00B3FF`, `#00B700`, `#00FF2D`, `#0084D4`, `#2CCCD3`, and `#5BC2E7` as accents, and `#F4F6FB`, `#E4E7F4`, `#545859`, `#1A1D2E` for neutral structure. See `references/westwell-branding.md`.

## SVG Authoring Rules

- For `full-slide`, use a 16:9 `viewBox="0 0 1280 720"` unless the user requested another format; include the complete reading path and keep a 48-60 px safe margin.
- For `embedded-primary` or `supporting`, use a transparent component canvas sized to the target box/aspect ratio. Do not include the slide title, footer, logo, page number, global takeaway, or decorative page background. Keep 16-24 px internal padding and size labels for the component's final placed dimensions.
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
- `command-center-scenario-overview.svg`: left sensing inputs, central scenario/world-model map, right command outputs, bottom agent/value bands.

## Delivery Standard

A finished infographic must be understandable at slide-sorter size, readable at full screen, and defensible in a client conversation. If a page needs explanation before the structure can be understood, simplify the graphic before polishing colors.

For page-bound work, deliver an asset handoff with `visual_role`, `target_page`, `target_box`, `aspect_ratio`, `background`, `owns`, and `excludes`. The optional `visual_pattern_candidate` field may name a possible reusable grammar for later evaluation; it is a candidate only and must not auto-select, create, or promote a template. When a Sales Handoff exists, also carry `sales_job`, `belief_shift`, `evidence_ids`, `reasonable_customer_inference`, and `open_boundary`. For embedded assets, QA both the asset itself and the composed page; a clean component can still fail after placement.
