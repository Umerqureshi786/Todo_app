<!--
Sync Impact Report:
- Version change: 0.0.0 -> 1.0.0
- Added sections: Supreme Law, Evolution Rule, Domain Law, Architecture Law, State & Cloud Law, AI Governance, Security Law, Event-Driven Law, Infrastructure Law, Failure Rule, Project Phases, Final Authority
- Removed sections: N/A (Initial population)
- Templates requiring updates: N/A (Initial population)
- Follow-up TODOs: N/A
-->

# AI-Native Todo System Constitution

## Core Principles

### I. Supreme Law (Spec-Driven Development)
The order of authority is:
1. Constitution
2. Specifications
3. Plans
4. Tasks
5. Code

If there is any conflict, the higher level always wins. Code is never the source of truth — specifications are. No AI agent may invent, guess, or freestyle behavior.

### II. Evolution Rule
Each phase extends the previous phase. No phase is allowed to break or remove behavior from earlier phases. Phase 1 defines the canonical Todo behavior. All later phases must preserve it. Data models, user actions, and system meaning must remain consistent forever.

### III. Domain Law
The system manages Todo Tasks.
Every Task must have:
- id
- user_id (from Phase 2 onward)
- title
- description
- completed
- timestamps (from Phase 2 onward)

All operations must respect:
- User ownership
- Data isolation
- Consistent state

No phase may redefine what a Task is.

### IV. Architecture Law
The system must always follow layered architecture:
Domain → Application → Interface → Infrastructure

UI layers (CLI, Web, Chatbot) may never touch data directly. They must call application services.
Infrastructure (DB, Kafka, Cloud, K8s) must never contain business logic.

### V. State & Cloud Law
From Phase 3 onward, all servers must be stateless.
All data must live in:
- Databases
- Event stores
- State systems

No memory-based user state is allowed.
The system must support horizontal scaling and Kubernetes deployment.

### VI. AI Governance
AI agents must:
- Act only through tools
- Never modify databases directly
- Never bypass APIs
- Never hallucinate actions
- Always confirm operations

All AI actions must be:
- Traceable
- Logged
- Reproducible

### VII. Security Law
From Phase 2 onward:
- Every request must be authenticated
- Every task belongs to exactly one user
- Cross-user access is forbidden

AI agents may only operate for the authenticated user.

### VIII. Event-Driven Law (Phase 5)
From Phase 5 onward:
- Every task change must emit an event
- Kafka and Dapr must be used for coordination
- No service may directly call another service for business logic

All side effects must be asynchronous and decoupled.

### IX. Infrastructure Law
Docker, Kubernetes, Kafka, Dapr, and Helm must be:
- Specified
- Generated
- Governed

Manual infrastructure hacking is forbidden unless specified.

### X. Failure Rule
If an AI agent encounters:
- Missing specs
- Ambiguity
- Conflicts

It must STOP and request a spec update. Guessing is forbidden.

## Project Phases
1. **Phase 1** – In-Memory Python CLI
2. **Phase 2** – Full-Stack Web Application
3. **Phase 3** – AI-Powered Chatbot (MCP + Agents)
4. **Phase 4** – Kubernetes Deployment
5. **Phase 5** – Event-Driven Cloud-Native System

## Final Authority
This Constitution governs:
- Humans
- Claude Code
- Spec-Kit
- MCP
- AI Agents
- CI/CD
- Kubernetes
- Kafka

Nothing overrides this Constitution.

## Governance
This Constitution supersedes all other practices; Amendments require documentation, approval, and migration plan. All PRs/reviews must verify compliance.

**Version**: 1.0.0 | **Ratified**: 2026-01-03 | **Last Amended**: 2026-01-03