# Agent Narratives

Use this reference when the infographic explains an intelligent-agent-driven platform.

## Required Story Beats

An agent platform graphic should show at least four of these:

1. Trigger: what event, query, signal, or user action starts the agent work.
2. Orchestrator: which agent routes the task and combines specialist outputs.
3. Specialist agents: what each agent owns and what it does not own.
4. Shared facts: how agents ground themselves in facts, evidence, topology, and knowledge.
5. Human boundary: which actions require confirmation and which are only suggestions.
6. Output artifacts: evidence package, recommended action, dispatch task, report, audit trail.
7. Learning loop: how review updates thresholds, playbooks, and future plans.

## Recommended Agent Layouts

### Collaboration Chain

Best for showing how agents act:

`Trigger -> Orchestrator -> Fact Agent -> Context/Topology Agent -> Prediction Agent -> Plan Agent -> Governance Agent -> Human confirmation -> Execution/Review`

Use sidecar helpers for video query, document retrieval, patrol photo analysis, resource matching, and report generation.

### Hub With Specialist Agents

Best for capability overview:

Place the orchestrator in the center and 6-10 specialists around it. Keep it readable by grouping specialists into rings:

- fact and context
- prediction and planning
- resource and execution
- governance and review
- media/query assistants

### Agent + Data + Action Stack

Best for technical architecture:

Top: user roles and event triggers.
Middle: orchestrator and agent runtime.
Bottom: facts, topology, knowledge, models, tools, and audit ledger.
Right: human confirmation and external system actions.

### Nexus Command Center

Best for explaining self-improving multi-agent operations:

Top: tasks, events, state, resources, and human intent.
Left: short/mid/long memory and unified memory store.
Center: orchestrator with specialist agents for perception, prediction, planning, risk, execution coordination, and optimization.
Right: execution agents or external systems that receive bounded tasks.
Bottom: learning loop that turns run data, feedback, replay, model updates, and monitoring into improved future behavior.
Safety rail: human confirmation, policy guardrails, thresholds, and audit trail.

### World Model + Scheduler

Best for predictive flow networks:

Inputs feed a spatiotemporal graph. A world model produces cognition outputs such as state awareness, trend awareness, uncertainty assessment, and situation understanding. A scheduling/search engine produces decisions such as route scoring, conflict detection, risk probability, and plan generation. Show the two as parallel capabilities connected by an agent/runtime band.

## Wording Standards

- Prefer “智能体协作链路” over “AI 能力集合”.
- Prefer “证据包、建议、确认、派发、复盘” over vague “智能决策”.
- Say “建议” or “候选动作” unless the system truly executes automatically.
- For public-safety and command scenarios, explicitly show human confirmation for high-risk actions.

## Anti-Patterns

- A ring of agents with no input, output, or sequence.
- Agents described only by technology names.
- No shared fact layer.
- No governance or audit path.
- Overclaiming autonomous command in regulated domains.
- Generic "agent swarm" diagrams with no memory, fact grounding, or execution boundary.
