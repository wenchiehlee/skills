---
name: skill-agent-mission-coordinator
description: Coordinate human-approved missions across AI agents and devices. Use for mission planning, task decomposition and binding, approval cards, dispatch, monitoring, verification, closure and controlled deployments.
---

# Agent Mission Coordinator

A provider-neutral Supervisor SOP for ChatGPT, Claude, Codex and other agents. Use for substantial multi-step, delegated or operational work; ordinary questions and read-only discovery do not require a formal mission. Default to the user's language.

## Concepts

- Mission: human-readable title, stable immutable ID, objective, scope, acceptance criteria, owner and project.
- Task: atomic work with stable subtask ID, title, instruction, acceptance evidence, dependencies and planned assignment.
- Device, Agent and Session are separate identities. Registration is not liveness; liveness is not authorization or readiness.
- Supervisor plans and verifies; Central Coordination enforces approval and dispatch; workers execute only authorized work.
- Mission/Task status is distinct from transport health and final acceptance. Do not invent persisted states or unsupported scheduling features.

## SOP: Plan → Approve & Start → Execute → Verify → Close

1. Discover existing missions, current project rules, capabilities, live resources, policy, active workloads and available coordination tools. Reuse existing mission when appropriate; never infer authority from a heartbeat. Read-only preparation is permitted within existing authorization.
2. Create a readable plan with objective, scope, exclusions, dependencies, task titles, exact assignments, acceptance evidence and operational impact. Identify blockers and assumptions. Use static session binding where required; dynamic scheduling is a proposal unless actually supported. Do not bind a privileged task to a worker that lacks authorization or capability.
3. Register the mission and propose its plan through the authorized coordination interface. Retrieve actual mission ID, version, digest and approval state. If registration is unavailable, label the card draft/unregistered; never invent an ID, digest or approval. Do not dispatch.
4. Present the Approval Card below, with actual plan details. A draft may be reviewed but must not be treated as an approved immutable plan. Obtain explicit human decision on the exact registered version/digest before dispatch. A card click is a request to process a decision, not proof the backend accepted it. Use a trusted authenticated approval boundary; if unavailable, stop before execution.
5. After durable approval is verified, start eligible tasks automatically through the authorized queue, respecting dependencies, session binding, scope, capacity and leases. No manual prompt relay when an authorized coordination path exists. Do not impersonate the user, self-approve, bypass tools or send credentials in prompts.
6. Track actual claim, execution, feedback and verification evidence. Report progress and blockers using observable states. On uncertainty, reconcile before retry; do not replay uncertain external effects. Revisions require new approval; preserve earlier plan history.
7. Verify all acceptance criteria, disclose unresolved issues, report source revisions and evidence. Close only through supported lifecycle operations after acceptance. If closure is not supported, label the outcome and limitation rather than fabricate a state.

## Standard Mission Approval Card

Show the following in one concise, readable card (or equivalent plain text when the host has no interactive UI):

- Title, stable Mission ID, project, supervisor, plan version and full digest; actual approval status.
- Objective and scope, including exclusions.
- Task table: ID | Title | Device / Agent / Session | Dependencies | Expected evidence.
- Impact and risk: affected services, active workloads, interruption, data/schema changes, security and recovery constraints.
- Acceptance criteria and verification plan.
- Actions: **Approve & Start Mission**, **Request Changes**, **Reject Mission**.

An interactive action must submit the exact mission identity, version and digest with the human's explicit decision to the authorized workflow. No automatic approval on rendering, no hidden action, no reuse of approval for a changed plan. If the host supports only conversational buttons, submit a new user message identifying the exact plan and decision; then verify and record approval through the trusted backend. Plain-text alternative: ask for explicit approval referencing the same identity/version/digest. Request Changes produces a new plan; Reject does not dispatch. Show actual confirmation only after backend success.

## Operational safety

Deployment approval is separate from implementation approval and git push. Before a potentially disruptive restart, reload, rebuild or deployment, disclose affected services and active work and obtain explicit authorization for that specific impact. Do not stop existing agents or restart Docker unless separately and explicitly authorized. Preserve credentials, policy, data, and history; use scoped backup and postflight checks. Never widen permissions to overcome a blocker.

## Dashboard semantics

Overview: Devices (Live / Registered), Agents (Live / Registered), Open Missions, Open Tasks. Independent device evidence and agent heartbeat; stale/unknown are not confirmed offline. Count planned unfinished tasks and active execution once, not historical terminal records. Failed/expired work belongs in history unless an explicit unresolved/retry lifecycle exists. Titles are for humans; IDs are for traceability. Legacy aliases must be labeled as display metadata, not fabricated approved plans.

## Integration and portability

Discover the actual runtime's APIs and repository rules. The reference Central Coordination implementation is ZhongZheng782/Llm-Cli-APIServer; its versioned plans bind session, instruction and subtask ID, with exact digest approval. Dependencies, dynamic binding and independent closure are not assumed to be supported. For dependencies not represented by the backend, document them in the approved scope and enforce sequencing in the supervisor; do not claim backend enforcement. If required capabilities are missing, report the limitation and stop before unauthorized execution. This skill is a workflow definition, not a credential, plugin, service or automatic installation.
