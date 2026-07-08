# Diagram Transformation

Use this reference when an infographic request includes Mermaid/DOT source, names a diagram/chart type, or asks to turn document diagrams into high-grade presentation visuals.

The core behavior is one-stop transformation: understand the source structure, infer the story, then redraw it as an infographic. Do not pass the user through a separate "diagram mode" or treat Mermaid as artwork to copy.

## Transformation Flow

1. Identify the information shape:
   - sequence over time
   - flow or dependency graph
   - roles and responsibility lanes
   - system layers or bounded contexts
   - entity relationships or state transitions
   - comparison, distribution, proportion, or matrix data
   - roadmap, journey, organization, or decision logic
2. Identify the message the visual should make obvious: mechanism, comparison, risk, sequence, dependency, ownership, or trend.
3. Preserve true relationships, but redesign layout, grouping, labels, emphasis, and visual hierarchy.
4. Apply presentation-grade infographic styling: clear title, semantic color, stable geometry, slide-safe spacing, and client-readable labels.
5. Choose output by deliverable: imagegen for high-polish raster concepts, SVG for editable exact diagrams, PPT/PPTX for packaged slide delivery, HTML for interactive output, and Mermaid/DSL only when the user asks for text source.

## Diagram Vs Infographic Decision

Use the diagram catalog to understand structure, not to choose a default rendering route. A normal diagram is acceptable only when the user needs a precise technical artifact. For presales, executive, or solution-framework work, upgrade the same structure into an infographic by adding:

- a strong central semantic object, such as a digital-twin map, command hub, event bus, method loop, stack, or timeline spine
- side rails for inputs, outputs, governance, or actors
- value/result bands where the business message belongs
- fewer but clearer labels, rewritten from source wording when needed
- visual hierarchy that still works at slide-sorter size

For complex architecture pages, compare against a reference image or generated composition before finalizing. If the SVG looks like boxes connected by arrows but the story is about a system operating in the real world, redraw around the scenario first, then reconnect the modules.

Do not lose precision-oriented diagram capabilities. Flowcharts, sequence diagrams, ER diagrams, class diagrams, state machines, C4 views, swimlanes, and dataflow diagrams are still first-class outputs. The upgrade is visual hierarchy and storytelling, not replacing precise diagrams with vague generated art.

## Source Format Mapping

When Markdown includes a diagram block, parse the structure and redraw it. The source is a semantic input, not a visual specification.

| Source | Signal | Map To |
| --- | --- | --- |
| Mermaid `graph` / `flowchart` | nodes, arrows, subgraphs | flowchart, DAG, dataflow, C4, architecture map |
| Mermaid `sequenceDiagram` | participants and messages | sequence / interaction timeline |
| Mermaid `classDiagram` | classes, methods, relations | class / domain object model |
| Mermaid `stateDiagram` | states and transitions | state machine / lifecycle map |
| Mermaid `erDiagram` | entities and cardinalities | ER / entity relationship map |
| Mermaid `gantt` | tasks and dates | gantt / roadmap |
| Mermaid `pie` | labels and values | pie / donut / composition chart |
| Mermaid `journey` | stages and scores | journey map |
| DOT `digraph` | directed graph | flowchart, state, dependency, DAG |
| DOT `graph` | undirected graph | network, ER, relationship map |

Do not call Mermaid or Graphviz just to inherit their default style. Interpret the graph, infer the story, then draw it in the infographic system.

## Diagram Type Catalog

### Structural And Operational Diagrams

| Need To Show | Use | Layout Strategy |
| --- | --- | --- |
| Single-path process or decision logic | Linear flowchart | manual vertical path, side branch for exceptions |
| Multi-source convergence or resource movement | DAG flowchart | layered left-to-right or top-down graph |
| Multiple teams or roles | Swimlane | fixed lanes, row/column grid |
| API calls or message exchange | Sequence diagram | participants across top, messages stacked vertically |
| System layers, product platform, technical stack | Architecture diagram | horizontal layers or nested bounded regions |
| Bounded contexts and system responsibilities | C4-style view | containers and interfaces by boundary |
| Data pipelines and transformations | Dataflow | source -> transform -> store -> consumer |
| Network or physical topology | Network graph | hub/spoke or layered topology |
| Entity relationships | ER diagram | entities as tables/cards, cardinalities on edges |
| Object model or software design | Class diagram | class cards with relation types |
| State transitions | State diagram | states as nodes, transitions as directed edges |
| Decision options | Decision tree | tree from criteria to outcomes |
| Knowledge structure | Mind map | central concept with branches |
| Kanban or task state | Kanban | columns with stable card rows |
| Git workflow | Git graph | horizontal branch lanes and commits |

### Planning, Strategy, And Experience Diagrams

| Need To Show | Use | Layout Strategy |
| --- | --- | --- |
| Project schedule | Gantt | date axis with task bars |
| Milestones or evolution | Timeline | horizontal or vertical milestones |
| Organization and reporting lines | Org chart | tree / hierarchy |
| Strengths, weaknesses, opportunities, threats | SWOT | 2x2 quadrant |
| Root causes | Fishbone | spine with cause branches |
| Set overlap | Venn | overlapping circles with short labels |
| User or operational experience | Journey map | stages, touchpoints, pain points, opportunities |
| Roadmap or phased delivery | Roadmap | phases as bands with outcomes and dependencies |

### Statistical And Analytical Charts

| Need To Show | Use | Layout Strategy |
| --- | --- | --- |
| Category comparison | Bar chart | Cartesian axis, sorted bars when useful |
| Trend over time | Line chart | time axis, sparse labels, event callouts |
| Part-to-whole | Pie / donut | limited slices; use bar if many categories |
| Multi-dimensional scoring | Radar | radial axes, 3-7 dimensions |
| Matrix intensity | Heatmap | grid with color scale and legend |
| Correlation or distribution | Scatter | x/y axes, optional clusters or annotations |
| Flow volume between stages | Sankey | layered flow bands |
| Funnel conversion | Funnel | decreasing stages with conversion labels |
| Positive/negative contribution | Waterfall | cumulative bars |
| Hierarchical proportions | Treemap | squarified area blocks |
| Bars plus trend line | Combo chart | dual encoding only when both metrics matter |

## Layout Strategies

- Manual flow: use for linear processes, decision ladders, and executive-friendly logic.
- Layered graph: use for DAGs, architecture dependencies, and dataflow; keep edge crossings low.
- Grid: use for swimlanes, heatmaps, roadmaps, Kanban, and comparison matrices.
- Axis-based chart: use for bar, line, scatter, combo, waterfall, and Gantt.
- Radial chart: use sparingly for radar, Venn, hub/spoke, and circular loops.
- Flow-band: use for Sankey and volume migration; label bands only where readable.
- Tree: use for org charts, decision trees, fishbone, and mind maps.
- Automatic layout: use an external layout engine only when a graph is too complex for stable manual placement; still redraw labels and styling for presentation quality.

## Output Modes

| Output | Use When | Notes |
| --- | --- | --- |
| Imagegen PNG/JPG | user asks for 生图/生成图片, fast concept art, high-polish proposal image, or reference composition | visually strong but weaker for exact text and editability |
| SVG | PPT, editable architecture slides, reusable templates | default for this skill |
| PPT/PPTX | user asks for a slide or deck deliverable | compose slide-ready SVG/raster assets into PPT |
| PNG | Markdown/report figure, quick preview, non-editable delivery | render from SVG/HTML and inspect actual pixels |
| HTML | interactive/rich document embed | keep CSS/JS self-contained |
| Mermaid/DSL | user explicitly asks for text source or diffable docs | preserve structure, accept less visual polish |

## Title Rules

- Direct standalone graphic request: include a concise title or headline.
- PPT slide page: use a slide-level conclusion headline; avoid duplicating title inside every submodule.
- Report/document figure under an existing section: omit or reduce the internal title unless needed for standalone reuse.
- User says "不要标题" or provides a title: follow that instruction.

## Example Transformations

| User Request | Infographic Transformation |
| --- | --- |
| "把这个 mermaid sequenceDiagram 变成售前方案里的交互图" | Understand participants/messages -> redraw as sequence infographic with ownership, APIs, exceptions, and key callouts |
| "画一个人流异常处置流程，公安/场馆/安保各自怎么协同" | Swimlane with role lanes, escalation branch, and command-center callouts |
| "展示多智能体如何从感知到研判再到执行闭环" | Agent command loop or layered-agent-platform template |
| "比较三种方案在成本、效果、风险、周期上的差异" | Radar or weighted comparison matrix with recommendation callout |
| "展示摄像头视频、闸机、警力巡场、预案库如何汇入态势感知" | Dataflow / event-bus architecture |
| "一期二期三期怎么建设" | Roadmap or Gantt, depending on whether date precision matters |
| "不同区域人流从入口到展厅的迁移路径" | Sankey or multi-flow convergence map |
| "系统部署在 K8s 上，监控、备份、灾备怎么讲" | k8s-deployment-topology template |
| "把文档里的 Mermaid 改成高级方案图" | Parse the Mermaid semantics, choose an infographic metaphor, optionally use a generated reference for composition, then redraw as editable SVG |

## Common Mistakes

- Choosing a complex chart type before identifying the message.
- Using a generic chart when the slide needs a system story.
- Preserving Mermaid layout quirks instead of restyling the structure.
- Copying Mermaid labels verbatim when shorter business labels would make the slide clearer.
- Adding every label from source data; keep only labels that support comprehension.
- Using ELK/automatic layout output as final art without manual label and spacing QA.
