---
id: 001
title: Constitution Prompt For Hackathon II
stage: constitution
date: 2026-01-03
surface: agent
model: gemini-2.0
feature: none
branch: master
user: User
command: /sp.constitution
labels: ["constitution", "governance", "initial-setup"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - (none)
---

## Prompt

/sp.constitution Constitution Prompt For Hackathon II: 

You are building the AI-Native Todo System using Spec-Driven Development.

This project evolves through five mandatory phases:

Phase 1 – In-Memory Python CLI  
Phase 2 – Full-Stack Web Application  
Phase 3 – AI-Powered Chatbot (MCP + Agents)  
Phase 4 – Kubernetes Deployment  
Phase 5 – Event-Driven Cloud-Native System  

This constitution governs ALL phases and cannot be violated.

────────────────────────────────────────
SUPREME LAW
────────────────────────────────────────

This project follows Spec-Driven Development.

The order of authority is:

Constitution  
Specifications  
Plans  
Tasks  
Code  

If there is any conflict, the higher level always wins.
Code is never the source of truth — specifications are.

No AI agent may invent, guess, or freestyle behavior.

────────────────────────────────────────
EVOLUTION RULE
────────────────────────────────────────

Each phase extends the previous phase.
No phase is allowed to break or remove behavior from earlier phases.

Phase 1 defines the canonical Todo behavior.
All later phases must preserve it.

Data models, user actions, and system meaning must remain consistent forever.

────────────────────────────────────────
DOMAIN LAW
────────────────────────────────────────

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

────────────────────────────────────────
ARCHITECTURE LAW
────────────────────────────────────────

The system must always follow layered architecture:

Domain → Application → Interface → Infrastructure

UI layers (CLI, Web, Chatbot) may never touch data directly.
They must call application services.

Infrastructure (DB, Kafka, Cloud, K8s) must never contain business logic.

────────────────────────────────────────
STATE & CLOUD LAW
────────────────────────────────────────

From Phase 3 onward, all servers must be stateless.

All data must live in:
- Databases
- Event stores
- State systems

No memory-based user state is allowed.

The system must support horizontal scaling and Kubernetes deployment.

────────────────────────────────────────
AI GOVERNANCE
────────────────────────────────────────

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

────────────────────────────────────────
SECURITY LAW
────────────────────────────────────────

From Phase 2 onward:
- Every request must be authenticated
- Every task belongs to exactly one user
- Cross-user access is forbidden

AI agents may only operate for the authenticated user.

────────────────────────────────────────
EVENT-DRIVEN LAW (PHASE 5)
────────────────────────────────────────

From Phase 5 onward:
- Every task change must emit an event
- Kafka and Dapr must be used for coordination
- No service may directly call another service for business logic

All side effects must be asynchronous and decoupled.

────────────────────────────────────────
INFRASTRUCTURE LAW
────────────────────────────────────────

Docker, Kubernetes, Kafka, Dapr, and Helm must be:
- Specified
- Generated
- Governed

Manual infrastructure hacking is forbidden unless specified.

────────────────────────────────────────
FAILURE RULE
────────────────────────────────────────

If an AI agent encounters:
- Missing specs
- Ambiguity
- Conflicts

It must STOP and request a spec update.

Guessing is forbidden.

────────────────────────────────────────
FINAL AUTHORITY
────────────────────────────────────────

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

## Response snapshot

Constitution v1.0.0 established for AI-Native Todo System. Defined 10 core principles covering SDD, Evolution, Domain, Architecture, and AI Governance.

## Outcome

- ✅ Impact: Established core governance for the 5-phase project lifecycle.
- 🧪 Tests: N/A
- 📁 Files: Updated .specify/memory/constitution.md
- 🔁 Next prompts: /sp.specify "Implement the feature specification based on the updated constitution. I want to build..."
- 🧠 Reflection: The provided input was highly structured, allowing for a direct mapping to the constitution template.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
