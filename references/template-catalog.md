# Template Catalog

Use this catalog when an architecture infographic can start from a reusable skeleton. Copy the SVG from `assets/templates/` into the working project, then replace labels and tune geometry.

## Selection

| Template | Use When | Reference Shape |
| --- | --- | --- |
| `three-column-method-loop.svg` | Explaining a reusable methodology, decision path, memory system, or cross-domain migration | Three vertical panels plus bottom capability strip |
| `world-model-flow.svg` | Explaining predictive systems, time-space models, flow networks, route scoring, or risk forecasting | Left inputs, graph builder, model stack, right output rail, bottom adaptation band |
| `nexus-agent-command.svg` | Explaining multi-agent orchestration, self-improving command, memory, execution, and safety | Top event strip, central orchestrator, left memory, right execution, bottom learning loop |
| `layered-agent-platform.svg` | Explaining a product/platform architecture to executives | Workbench/portal top, reasoning/world/memory/facts/source bands, right governance rail |
| `event-bus-architecture.svg` | Explaining integration, APIs, events, services, and audit ledger | Central event bus with portals, services, side systems, and legend |
| `k8s-deployment-topology.svg` | Explaining deployment, Kubernetes, data stores, monitoring, backup, and DR | Gateway, cluster, data/messaging band, monitoring/backup/DR side rails |
| `command-center-scenario-overview.svg` | Explaining a scenario-driven command solution, especially crowd/traffic/site operations | Left sensing inputs, central scenario/world-model map, right command outputs, bottom agent/value bands |

## Adaptation Rules

- Keep the macro layout unless the narrative job changes.
- Replace placeholder text with short noun phrases first; add detail only after the skeleton is stable.
- Preserve padding: 10-14 px inside small pills, 16-24 px inside panels.
- Use color semantically: blue for data/sensing, teal or green for platform intelligence, orange for learning/audit, red for safety/risk, purple for user/partner interfaces.
- For Chinese decks, pair English technology names with Chinese labels or move English into small captions.
- For scenario-command slides, put the domain object in the center: venue map, yard map, road network, asset graph, or operating loop. Avoid a plain left-to-right process when the client needs to see the managed field.
- After editing, render at final size and run `scripts/svg_infographic_lint.py`.
