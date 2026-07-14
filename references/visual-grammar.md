# Visual Grammar

Use these patterns for presentation-grade architecture infographics.

## Relationship-First Semantic Contract

Before choosing a medium, use this contract whenever the audience must read business relationships, information flow, rules, responsibility, decision rights, exceptions, or callbacks. Fill every cell from evidence; use `Missing` rather than inventing an actor, transfer, or authority. These patterns are deterministic SVG/PPT structures, not imagegen compositions.

| actors | shared object | transfer | final authority | callback/gap | recommended grammar |
| --- | --- | --- | --- | --- | --- |
| Initiator, task owner, executor, recipient | Persistent mission/task fact | Business action plus the state or information passed at each step | Named role that approves, stops, or reroutes the task | Receipt, exception, rework, or missing return | **Task journey — deterministic SVG/PPT** |
| Existing site/asset owner, operating team, system/data owner | Installed operating state across assets, work, and systems | Facts/actions that should cross each boundary but do not | Named owner responsible for resolving each break | Broken, delayed, duplicated, or absent receipt | **Discontinuity map — deterministic SVG/PPT** |
| Source systems, object owners, consuming roles/services | Canonical business object or fact model | Field, state, event, or action exchanged through the object | Steward with final definition/change authority | Validation result, rejection, unresolved field, or lineage gap | **Object architecture — deterministic SVG/PPT** |
| Requester, accountable decision owner, consulted roles, executors | Decision or work item moving across lanes | Request, evidence, rule check, authorization, execution action | One visibly bounded accountable lane/role | Execution receipt, exception, escalation, or no-response gap | **Responsibility swimlane — deterministic SVG/PPT** |
| Claim owner, source owner, verifier, decision maker | Decision claim and its evidence packet | Source fact, transformation, verification result, and decision use | Role that accepts/rejects the claim for the decision | Provenance receipt, validation failure, open assumption, or missing source | **Evidence chain — deterministic SVG/PPT** |

Keep four flows distinct and readable:

- **Business flow:** who performs or receives the work/action.
- **Information flow:** which fact, record, state, or evidence crosses the boundary.
- **Authority flow:** who can approve, reject, stop, override, or reroute.
- **Receipt flow:** what acknowledgment, execution result, exception, or gap returns, and to whom.

A connector is a claim, not decoration. Every connector must have a visible origin, destination, direction, and semantic type; label the transferred fact/action when it is not self-evident. Do not add an arrow merely to make the page feel dynamic, and do not use imagegen to art-direct these relationships because deterministic structure appears plain.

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
| Translate executive strategy into site-level validation | Strategic tension translator | Two left-side forces or constraints converge into a central method/engine; right side shows verifiable pilot outputs; bottom strip states the management conclusion. |
| Show that a market or policy baseline has moved upward | Maturity waterline | Use a rising contour/waterline rather than a plain staircase; mark current position, target lift, below-waterline traps, and right-side value outcomes. |
| Show the client already has assets but lacks operating continuity | Installed-base discontinuity map | Put sites/assets, operating flow, and systems/data on separate axes; use a central discontinuity matrix to show breaks; bottom band should state overlay/reuse rather than replacement. |
| Show a process can become one auditable task fact | Traceable mission journey map | Draw a task-fact spine above the operation chain, then a 5-8 node journey; use compact facet rows such as input/action/output/risk and a replay/value strip. |
| Reframe a product request into management root causes | Four-chain root-cause map | Put the root cause in the center and four management chains around it; each branch should show symptom, consequence, possible action, and observable effect. |
| Translate root causes into management consequences | Value leakage consequence map | Use four consequence panels around a central management-cost hub; each panel must show evidence clues, verification metrics, and business impact; bottom band separates risk, efficiency, replication, and decision ledgers. |
| Prove a to-be state is an operating loop, not another system | FlowMission operating-loop proof | Left shows disconnected current actions, center converts them into one mission/fact spine, right shows the target closed loop, and bottom lists verification metrics plus automation boundaries. |
| Justify why one domain should be the first pilot | Domain selection proof matrix | Use a strategic-weight by verifiability matrix, highlight the first domain, add an evidence rail, and show a bottom migration path plus boundary note. |
| Define success as measurable effects, not feature launch | Effect verification scorecard | Put feature launch as a muted starting point, a baseline/period/data-method hub in the center, metric cards below, and a proof-chain ledger at the bottom. |
| Derive a platform architecture from diagnosed problem chains | Problem-derived layer stack | Put problem chains on the left, equal-weight platform layers in the center, verifiable outputs on the right, and a bottom boundary strip explaining the layer order and non-dominant layers. |
| Explain a fact layer as an object model rather than a database | FlowMission object-model hub | Put existing systems as valuable inputs on the left, one central mission/fact spine with surrounding object nodes, verifiable outputs on the right, and a boundary/ROI strip at the bottom. |
| Explain prediction as interpretable risk operations, not black-box AI | Explainable risk prediction pipeline | Use data inputs on the left, a staged model core such as trend/explanation/lead-time in the center, recommendation/replay outputs on the right, and validation metrics plus no-direct-control boundary at the bottom. |
| Explain decision orchestration without implying full automation | Human-confirmed decision orchestration | Use upstream facts/risks/rules/resources as inputs, a central decision engine with explicit checks, executable decisions on the right, and a human-confirmation/execution/callback loop at the bottom. |
| Explain field execution as an interface network, not a single vehicle | Field execution interface network | Use upstream task inputs, a central execution interface, surrounding field modules with feedback lines, right-side callback outputs, and a bottom quick-win economics lane with explicit hypothesis boundaries. |
| Convert a site diagnosis into a pilot proof map | Site as-is/to-be proof map | Put site-specific current breakpoints on the left, the proposed operating method in the center, verifiable target states on the right, and a bottom metric ledger with scope boundaries. |
| Test whether short-haul operations can support a managed-service model | Short-haul value account map | Put current cost clues and operating frictions on the left, 2x2 value ledgers in the center, verifiable to-be outputs on the right, and required data plus scope boundaries at the bottom. |
| Show that expansion sites validate method transfer rather than repeat equipment sales | Method replication validation rig | Put the first-site playbook on the left, a multi-gate replication validator in the center, differentiated site lanes on the right, and replication-value metrics plus non-heavy-rollout boundary at the bottom. |
| Present recommended next steps as effect validation rather than a shopping list | Validation portfolio compass | Put a shared baseline/effect hub in the center, surround it with 3-4 validation-direction cards showing problem/action/metric, and use the bottom band for required inputs plus no-commitment boundaries. |
| Reframe data requests as the client's own decision ledger | Fact ledger decision base | Put a central client-owned judgment base, surround it with fact ledgers that each show information input and decision impact, and use the bottom band to state verification, baseline, and access-boundary rules. |
| Discuss potential ROI without implying guaranteed returns | Potential ROI guardrail ledger | Put measurable value ledgers on the left, a baseline-hypothesis-validation-potential ROI engine in the center, risk/boundary guardrails on the right, and a bottom decision rule for staged validation. |
| Explain why a customer group context leads to the first pilot domain | Group-to-domain entry bridge | Put the client group's value chain, obligations, and operating goals on the left, the selected first domain and selection reasons in the center, verification outputs on the right, and a management conclusion plus boundary at the bottom. |
| Explain how a pilot creates broader group-system value without overpromising rollout | Pilot-to-group transfer bridge | Put the validated pilot loop on the left, reusable method assets in the center, possible group business domains on the right, and long-term value plus non-commitment boundaries at the bottom. |

## Composition Rules

- Start from the reading path, not from available data.
- When the audience is group leadership, do not begin with the business unit, site, asset, or device. First model the group's value chain, obligations, and operating goals, then show why the selected domain is the first verifiable entry rather than the only endpoint.
- Use one dominant structure per page. Add secondary loops or sidebars only if they clarify the main structure.
- Keep section labels outside cards when they label a row or band.
- Do not put page-level sections inside floating cards unless the card represents a real framed system.
- Prefer 3-column, 4-stage, or 5-step structures. Six or more peer modules often need grouping.
- If a page has more than 12 labels, create hierarchy: title, section labels, card labels, captions.
- Dense architecture pages can carry 30-60 labels only when text is tiered: major band labels, compact module labels, and small captions. Treat long prose as speaker-note material.
- Preserve a strong original structure during refinement. When a page is structurally useful but has overlaps, fix spacing, wrapping, line height, font size, panel dimensions, or z-order before removing content.
- For executive proposal pages, prefer visuals that expose the decision tension. A page should make the audience infer why the recommended path follows from constraints, not merely see a decorated list of capabilities.
- When a slide compares "single point solution" against "operating loop", show the single point as below baseline or outside the loop; avoid giving it equal visual status with the target architecture.
- When the client has an installed base, avoid drawing the proposal as a greenfield platform. Show existing assets as valuable inputs, make the discontinuities explicit, and position the solution as a unifying overlay or operating language unless the strategy truly requires replacement.
- When a process page risks becoming a simple arrow chain, add a task-fact spine above the journey. The spine should name the persistent entities or facts that make the process traceable, while the journey shows local actions and risks.
- When the client or internal team frames the problem as a missing product, use a root-cause map to change the decomposition axis from products to management chains. Add a small boundary callout for the product if needed, but keep the root and chain logic visually dominant.
- When root causes need to justify a business case, use a value leakage map instead of a generic quadrant. Each consequence should carry one evidence clue, one metric to verify, and one business impact; keep unverified numbers labeled as clues and avoid forcing safety or audit value into pure financial ROI.
- When defining a to-be state, avoid comparing feature lists. Show how fragmented current actions become one auditable mission/fact, then become a closed operating loop. Put acceptance metrics and human-confirmation boundaries in a bottom ledger so the page does not imply full automation.
- When explaining why a pilot starts in one domain, do not present a ranking list alone. Put candidate domains on a two-axis choice model, then support the selected domain with evidence cards and a migration path. State that "first" means most verifiable now, not the only or final direction.
- When a page defines success criteria, visually demote feature go-live and promote baseline, validation period, and data method. Use short metric cards rather than dense tables; each card should show object, metric, and proof source in scan-friendly labels.
- When a platform stack is introduced after a problem-definition chapter, do not draw it as generic product layers. Map each layer to a diagnosed problem chain and to a verifiable output. If one layer is commercially familiar, keep its geometry equal to the others and state its boundary explicitly.
- When explaining a fact layer, avoid drawing a generic database cylinder. Show the installed systems as inputs, the reusable object model or mission fact as the center, and outputs that later layers can consume. Keep object node labels short; detailed fields belong in notes or follow-up pages.
- When explaining AI/prediction, do not show a mysterious black box. Draw the reasoning steps that make it operationally acceptable, show human confirmation or replay outputs, and state whether the system recommends or directly controls equipment.
- When explaining a decision layer, make rules, permissions, and human confirmation visible. Distinguish "decision suggestion or orchestration" from "automatic replacement of management judgment", and include the callback path that turns execution back into learning or audit evidence.
- When explaining an execution layer that includes a high-profile asset such as a vehicle, show it as one field module among several interfaces. Put the commercial quick win in a separate economics lane and label price or cost assumptions as validation hypotheses, not offers.
- When moving from architecture to a pilot site, return to the site's actual breakpoints. Use as-is/to-be only when the center bridge states the method of change; otherwise it becomes a generic before/after list. Put secondary opportunities such as quick wins in the metric or boundary area if they are not the first-phase scope.
- When testing a managed-service or short-haul automation business case, do not lead with the vehicle. Lead with the value account: current cost clue, cost-per-ton hypothesis, route ledger, and peak/off-peak ledger. Use a 2x2 center matrix when ledger statements are longer than labels, and put required data and first-phase scope boundaries in a separate bottom row.
- When explaining replication after a pilot, avoid drawing the next sites as identical purchase targets. Use a validation rig: left playbook assets, center gates such as field dictionary/rule template/interface adaptation/metric definition/commercial model, and right lanes for site-specific validation roles. End with metrics for onboarding cycle, reuse rate, customization effort, and commercial-model judgment.
- When closing a presales solution with suggested next steps, avoid showing a product menu. Use a validation portfolio around one shared baseline hub; every direction must show the current problem, possible action, observable metric, input data, and boundary. The page should make the audience infer the priority from effect evidence.
- When asking for client facts, avoid the visual language of a supplier data request. Draw the facts as the client's own decision ledgers. Each ledger should connect inputs to one affected decision, and the bottom boundary should say which clues need validation, which ROI needs baseline, and which access/compliance boundaries must be confirmed.
- When discussing ROI before baseline is confirmed, keep value and boundary visually equal. Put measurable value categories on one side, explicit guardrails on the other, and a central calculation path that says baseline -> hypothesis -> validation period -> potential ROI. Use wording such as "potential" or "hypothesis" and avoid writing target savings as commitments.
- When explaining long-term group value from a first pilot, avoid drawing an immediate group-wide rollout. Show a transfer bridge: pilot loop proves the method, center assets translate it into reusable operating language, and right-side domains are labeled as directions or possibilities. Put "not current commitment" or equivalent in the bottom boundary.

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
