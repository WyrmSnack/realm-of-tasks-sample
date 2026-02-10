---
ai_consumable: true
complexity: intermediate
mas_integration:
  - mas-gse
  - multi-agent
  - orchestration
---

# MAS Manual v0.84 — Workshop Catalog for AI and MAS Engineers

**Generated:** 2026-01-31  
**Version:** 1.0.0  
**Author:** Isorythm Education (derived from MAS Manual v0.84)  
**Status:** Published

**Published per:** Isorythm/docs/PUBLISHING_GUIDE.md → education-material/ and Digital-ToolBox/Isorythm/Analysis/

---

## Executive Summary

### Purpose

This catalog lists **possible workshops** derived from the MAS Manual v0.84. Each
entry is a project-based learning opportunity designed to teach the manual in an
**engaging, hands-on** way and to help readers build an **impressive portfolio**
for roles as **AI Engineer** or **MAS Engineer**.

### Audience

- **AI Engineers**: Focus on LLMs, prompts, RAG, tool use, evaluation, and
  safety.
- **MAS Engineers**: Focus on architecture, protocols (MCP, A2A), orchestration,
  deployment, observability, and governance.

### Portfolio Focus

Workshops are chosen so that deliverables (repos, demos, docs, diagrams) can be
**showcased** in a portfolio: e.g. “Built an MCP server,” “Implemented
Security-First CI workflow,” “Deployed a Document Processing MAS.”

### How to Use This List

- **Pick by part**: Start with Part I (Foundations), then move to II–VI.
- **Pick by role**: Use the **Key skills** tags to filter (e.g. “prompt
  engineering”, “MCP”, “orchestration”).
- **Sequence**: Use the **Portfolio tracks** section for suggested 3–5 workshop
  sequences (AI Engineer track, MAS Engineer track).
- **Design a syllabus**: Each entry has learning outcomes, artifact, duration,
  and difficulty so you can design a course or run a session.

---

## Workshop Index (Quick Scan)

| Title | Source | Duration | Difficulty |
|-------|--------|----------|------------|
| MASGSE Fit Assessment Workshop | Ch 1 | 2–4 h | Beginner |
| SDLC–Agent Phase Mapping Workshop | Ch 2 | 2–4 h | Beginner |
| Environment Validation (Lab 1) | Ch 3, Lab 1 | 2–4 h | Beginner |
| Model Comparison for MASGSE (Lab 2) | Ch 4, Lab 2 | 2–4 h | Beginner |
| Prompt Engineering Workshop (Lab 3) | Ch 5, Lab 3 | 4–6 h | Intermediate |
| Pattern Recognition Exercise (Lab 4) | Ch 6, Lab 4 | 4–6 h | Intermediate |
| Architecture Design Exercise (Lab 5) | Ch 6–7, Lab 5 | 4–6 h | Intermediate |
| Build Your First MCP Server (Lab 6) | Ch 8, Lab 6 | 4–6 h | Intermediate |
| Framework Comparison Exercise (Lab 7) | Ch 9, Lab 7 | 4–6 h | Intermediate |
| AI-Powered Requirements Workshop (Lab 8) | Ch 10, Lab 8 | 4–6 h | Intermediate |
| Agent-Assisted Architecture Design (Lab 9) | Ch 11, Lab 9 | 4–6 h | Intermediate |
| Full-Stack Feature with Agents (Lab 10) | Ch 12, Lab 10 | 1–2 d | Advanced |
| Test-Driven Agent Development (Lab 11) | Ch 13, Lab 11 | 4–6 h | Intermediate |
| Deploying a Multi-Agent System (Lab 12) | Ch 14, Lab 12 | 1–2 d | Advanced |
| Safety Pattern Implementation (Lab 13) | Ch 15, Lab 13 | 1 d | Advanced |
| Documentation RAG Assistant (Lab 14) | Ch 16, Lab 14 | 4–6 h | Intermediate |
| Vision-Enabled UI Agent (Lab 15) | Ch 19, Lab 15 | 1 d | Advanced |
| Production Observability Setup (Lab 16) | Ch 23, Lab 16 | 1 d | Advanced |
| *… (see full list below by Part and Appendix)* | — | — | — |

---

## Part I: Foundations (Ch 1–5)

### Workshop: MASGSE Fit Assessment

- **Source:** Ch 1 (Introduction, MASGSE Fit Assessment exercise)
- **Learning outcomes:**
  - Apply the MASGSE fit checklist to a real or hypothetical project.
  - Justify when MASGSE is appropriate vs. traditional or single-agent dev.
  - Produce a one-page fit assessment with recommendations.
- **Portfolio artifact:** One-page fit assessment doc; optional blog post.
- **Suggested duration:** 2–4 hours
- **Difficulty:** Beginner
- **Key skills:** MASGSE, requirements, decision-making

---

### Workshop: SDLC–Agent Phase Mapping

- **Source:** Ch 2 (AI-Enhanced SDLC, hands-on SDLC phase mapping)
- **Learning outcomes:**
  - Map SDLC phases (requirements, design, dev, test, deploy) to agent roles.
  - Identify which phases benefit most from agent assistance.
  - Create a phase–agent matrix for a sample product.
- **Portfolio artifact:** Phase–agent mapping diagram and short write-up.
- **Suggested duration:** 2–4 hours
- **Difficulty:** Beginner
- **Key skills:** SDLC, agent roles, process design

---

### Workshop: Environment Validation (Lab 1)

- **Source:** Ch 3, Lab 1
- **Learning outcomes:**
  - Set up and validate dev environment (Python, API keys, optional Docker).
  - Run environment validation script and interpret results.
  - Document environment setup for reproducibility.
- **Portfolio artifact:** Repo with env validation script and README.
- **Suggested duration:** 2–4 hours
- **Difficulty:** Beginner
- **Key skills:** environment setup, DevOps basics, reproducibility

---

### Workshop: Model Comparison for MASGSE (Lab 2)

- **Source:** Ch 4, Lab 2
- **Learning outcomes:**
  - Compare 2+ LLMs (e.g. GPT-4, Claude, open-source) on task-relevant metrics.
  - Run a small benchmark (accuracy, latency, cost) and record results.
  - Choose a model for a given MAS use case with justification.
- **Portfolio artifact:** Comparison report and small benchmark script/repo.
- **Suggested duration:** 2–4 hours
- **Difficulty:** Beginner
- **Key skills:** LLM comparison, benchmarking, cost/latency trade-offs

---

### Workshop: Prompt Engineering Workshop (Lab 3)

- **Source:** Ch 5, Lab 3
- **Learning outcomes:**
  - Apply structured prompting (role, task, format, examples) for an agent task.
  - A/B test prompt variants and measure quality or consistency.
  - Document prompt templates and version them.
- **Portfolio artifact:** Prompt template library and A/B results doc or notebook.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** prompt engineering, evaluation, reproducibility

---

### Workshop: LLM Fundamentals for Agents (Ch 4 Deep Dive)

- **Source:** Ch 4 (LLM foundations, context, tool use)
- **Learning outcomes:**
  - Explain context windows, tokenization, and tool-calling APIs in agent context.
  - Implement a minimal “agent” that calls one LLM with one tool.
  - Compare streaming vs. non-streaming for UX.
- **Portfolio artifact:** Minimal agent demo (script or notebook) and short doc.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Beginner
- **Key skills:** LLM APIs, tool use, agent basics

---

### Workshop: Prompt Templates Library (Appendix I)

- **Source:** Appendix I (Prompt Templates Library)
- **Learning outcomes:**
  - Use manual prompt templates for PRD, ADR, code review, or design tasks.
  - Adapt one template to your domain and validate outputs.
  - Add one new template and document inputs/outputs.
- **Portfolio artifact:** Custom prompt template set and usage examples.
- **Suggested duration:** 2–4 hours
- **Difficulty:** Beginner
- **Key skills:** prompt engineering, templates, documentation

---

## Part II: Core Architecture and Standards (Ch 6–9)

### Workshop: Pattern Recognition Exercise (Lab 4)

- **Source:** Ch 6, Lab 4
- **Learning outcomes:**
  - Recognize common MAS patterns (orchestrator, pipeline, consensus) in examples.
  - Match pattern names to diagrams and code snippets.
  - Produce a one-page “pattern cheat sheet” for your team.
- **Portfolio artifact:** Pattern cheat sheet and annotated examples.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** MAS patterns, architecture recognition

---

### Workshop: Architecture Design Exercise (Lab 5)

- **Source:** Ch 6–7, Lab 5
- **Learning outcomes:**
  - Design a layered MAS (API, orchestration, agents, tools) for a given scenario.
  - Justify layer boundaries and technology choices.
  - Produce an architecture diagram and short ADR.
- **Portfolio artifact:** Architecture diagram and ADR for the design.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** MAS architecture, ADR, diagramming

---

### Workshop: Build Your First MCP Server (Lab 6)

- **Source:** Ch 8, Lab 6
- **Learning outcomes:**
  - Implement an MCP server exposing at least two tools (e.g. read file, search).
  - Test with an MCP client (CLI or IDE) and document the API.
  - Register tools with correct schemas and error handling.
- **Portfolio artifact:** MCP server repo with README and tool specs.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** MCP, tool design, API design

---

### Workshop: Framework Comparison Exercise (Lab 7)

- **Source:** Ch 9, Lab 7
- **Learning outcomes:**
  - Compare 2+ frameworks (e.g. LangChain, AutoGen, CrewAI, custom) on criteria from Ch 9.
  - Implement the same small workflow in two frameworks and compare code.
  - Produce a comparison matrix and recommendation.
- **Portfolio artifact:** Comparison report and two minimal implementations.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** framework comparison, orchestration, evaluation

---

### Workshop: Pattern Zoo (Ch 6 Deep Dive)

- **Source:** Ch 6 (pattern catalog, orchestrator, pipeline, consensus)
- **Learning outcomes:**
  - Implement three patterns (e.g. orchestrator, pipeline, consensus) in code.
  - Run the same task with each pattern and compare behavior and complexity.
  - Document when to use each pattern.
- **Portfolio artifact:** Repo with three pattern implementations and comparison doc.
- **Suggested duration:** 1 day
- **Difficulty:** Intermediate
- **Key skills:** MAS patterns, implementation, comparison

---

### Workshop: Layered Architecture and Reference Implementation (Ch 7)

- **Source:** Ch 7 (layers, reference implementations)
- **Learning outcomes:**
  - Map a real or sample MAS to the manual’s layered model (API, orchestration, agents, tools).
  - Identify which components correspond to which layer and document boundaries.
  - Propose one improvement using the reference implementation guide (Appendix H).
- **Portfolio artifact:** Layered diagram and short alignment report.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** layered architecture, reference impl, documentation

---

### Workshop: MCP Client and A2A Basics (Ch 8)

- **Source:** Ch 8 (MCP client, A2A task lifecycle, agent cards)
- **Learning outcomes:**
  - Build an MCP client that discovers and invokes tools from an MCP server.
  - Describe A2A task lifecycle and agent card fields; optionally call an A2A endpoint.
  - Document client–server contract and auth (e.g. OAuth scopes).
- **Portfolio artifact:** MCP client repo and short A2A/agent-card summary.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** MCP client, A2A, interoperability

---

### Workshop: Framework Selection Using Decision Matrices (Ch 9 + Appendix M)

- **Source:** Ch 9, Appendix M (decision matrices)
- **Learning outcomes:**
  - Use Appendix M (or build a small matrix) to score frameworks for a scenario.
  - Document criteria, weights, and scores; justify the chosen framework.
  - Present the decision in ADR format.
- **Portfolio artifact:** Decision matrix and ADR for framework choice.
- **Suggested duration:** 2–4 hours
- **Difficulty:** Intermediate
- **Key skills:** framework selection, decision matrices, ADR

---

## Part III: AI Across the Lifecycle (Ch 10–14)

### Workshop: AI-Powered Requirements Workshop (Lab 8)

- **Source:** Ch 10, Lab 8
- **Learning outcomes:**
  - Use an LLM to generate a PRD from a problem statement; refine with feedback.
  - Extract user stories and acceptance criteria and map to Appendix C PRD template.
  - Validate PRD completeness with a checklist.
- **Portfolio artifact:** PRD document and prompt/workflow notes.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** requirements, PRD, LLM-assisted analysis

---

### Workshop: Agent-Assisted Architecture Design (Lab 9)

- **Source:** Ch 11, Lab 9
- **Learning outcomes:**
  - Use an agent to propose architecture for the task management app from Lab 8.
  - Critique and refine the design; document alternatives and decisions.
  - Produce an ADR and architecture diagram.
- **Portfolio artifact:** ADR and architecture diagram (e.g. C4 or UML).
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** architecture design, ADR, agent-assisted design

---

### Workshop: Building a Full-Stack Feature with Agents (Lab 10)

- **Source:** Ch 12, Lab 10
- **Learning outcomes:**
  - Implement one full-stack feature (e.g. user registration) with agent-assisted code gen.
  - Integrate agent output into your repo with tests and review.
  - Document what was human vs. agent and how you validated.
- **Portfolio artifact:** Feature branch or repo with code, tests, and short report.
- **Suggested duration:** 1–2 days
- **Difficulty:** Advanced
- **Key skills:** full-stack dev, agent-assisted coding, integration

---

### Workshop: Test-Driven Agent Development (Lab 11)

- **Source:** Ch 13, Lab 11
- **Learning outcomes:**
  - Generate tests for an endpoint (e.g. from Lab 10) using an agent; run and fix.
  - Integrate agent-generated tests into CI and achieve passing suite.
  - Compare coverage and quality vs. hand-written tests.
- **Portfolio artifact:** Test suite and CI config; short comparison note.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** testing, TDD, agent-generated tests, CI

---

### Workshop: Deploying a Multi-Agent System (Lab 12)

- **Source:** Ch 14, Lab 12
- **Learning outcomes:**
  - Deploy a small MAS to a target environment (cloud or local container).
  - Configure env vars, secrets, and health checks; run smoke tests.
  - Document runbook and rollback steps.
- **Portfolio artifact:** Deployment configs, runbook, and optional demo link.
- **Suggested duration:** 1–2 days
- **Difficulty:** Advanced
- **Key skills:** deployment, DevOps, runbooks, MAS ops

---

### Workshop: PRD and ADR from Templates (Appendix C)

- **Source:** Appendix C (PRD template, ADR template)
- **Learning outcomes:**
  - Produce a PRD for a small project using the Appendix C PRD template.
  - Produce an ADR for one key decision using the Appendix C ADR template.
  - Review peers’ PRDs/ADRs for completeness.
- **Portfolio artifact:** PRD and ADR documents.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Beginner
- **Key skills:** PRD, ADR, templates, documentation

---

## Part IV: Advanced Multi-Agent Patterns (Ch 15–19)

### Workshop: Safety Pattern Implementation (Lab 13)

- **Source:** Ch 15, Lab 13
- **Learning outcomes:**
  - Implement at least one safety pattern (e.g. bounded autonomy, human gate, guardrails).
  - Integrate with a small agent workflow and test failure/override paths.
  - Document the pattern and when it triggers.
- **Portfolio artifact:** Code and tests for the pattern; short design doc.
- **Suggested duration:** 1 day
- **Difficulty:** Advanced
- **Key skills:** safety patterns, guardrails, human-in-the-loop

---

### Workshop: Documentation RAG Assistant (Lab 14)

- **Source:** Ch 16, Lab 14
- **Learning outcomes:**
  - Build a RAG pipeline: ingest docs, chunk, embed, index; query with an LLM.
  - Expose a simple API or chat UI and evaluate answer relevance.
  - Document chunking and retrieval strategy.
- **Portfolio artifact:** RAG repo (or notebook) and evaluation notes.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** RAG, embeddings, retrieval, evaluation

---

### Workshop: Vision-Enabled UI Agent (Lab 15)

- **Source:** Ch 19, Lab 15
- **Learning outcomes:**
  - Build an agent that takes screenshot or UI image input and returns actions or analysis.
  - Integrate with a vision-capable model and handle errors/fallbacks.
  - Document use cases and limitations.
- **Portfolio artifact:** Vision-agent demo and short doc.
- **Suggested duration:** 1 day
- **Difficulty:** Advanced
- **Key skills:** vision models, UI automation, multimodal agents

---

### Workshop: Guardian Agent and Policy Gates (Ch 15 + Appendix O)

- **Source:** Ch 15, Appendix O (Guardian, policy-enforced patterns)
- **Learning outcomes:**
  - Implement a “guardian” agent or policy gate that checks outputs before release.
  - Define simple policies (e.g. no PII, no harmful content) and test violations.
  - Document policy schema and escalation path.
- **Portfolio artifact:** Guardian/policy component and test cases.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** safety, policy enforcement, guardrails

---

### Workshop: RAG Pipeline Deep Dive (Ch 16)

- **Source:** Ch 16 (chunking, embeddings, retrieval, hybrid search)
- **Learning outcomes:**
  - Compare two chunking strategies and two retrieval methods (e.g. vector vs. hybrid).
  - Measure retrieval quality (recall, precision) on a small doc set.
  - Tune chunk size and top-k and document impact.
- **Portfolio artifact:** Comparison report and small benchmark script.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** RAG, retrieval, evaluation, tuning

---

### Workshop: Orchestration Patterns (Ch 17)

- **Source:** Ch 17 (orchestrator, pipeline, consensus, dynamic routing)
- **Learning outcomes:**
  - Implement two orchestration patterns (e.g. pipeline + dynamic routing).
  - Run the same workflow with each and compare latency and complexity.
  - Document when to choose each pattern.
- **Portfolio artifact:** Two implementations and comparison doc.
- **Suggested duration:** 1 day
- **Difficulty:** Intermediate
- **Key skills:** orchestration, workflow design, comparison

---

### Workshop: Distributed Queue and Async Agents (Ch 18)

- **Source:** Ch 18 (distributed architectures, queues, async)
- **Learning outcomes:**
  - Design a multi-agent flow using a message queue (e.g. Redis, RabbitMQ).
  - Implement producers and consumers; handle retries and dead letter.
  - Measure throughput and latency under load.
- **Portfolio artifact:** Queue-based MAS demo and performance notes.
- **Suggested duration:** 1 day
- **Difficulty:** Advanced
- **Key skills:** distributed systems, message queues, async

---

### Workshop: Multimodal Agent (Ch 19)

- **Source:** Ch 19 (vision, audio, multimodal pipelines)
- **Learning outcomes:**
  - Build an agent that accepts at least two modalities (e.g. text + image).
  - Implement routing or fusion logic and simple evaluation.
  - Document model choices and cost/latency trade-offs.
- **Portfolio artifact:** Multimodal agent demo and short report.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Advanced
- **Key skills:** multimodal, vision, fusion, evaluation

---

## Part V: Production and Governance (Ch 20–23)

### Workshop: Production Observability Setup (Lab 16)

- **Source:** Ch 23, Lab 16
- **Learning outcomes:**
  - Deploy a minimal observability stack (logs, metrics, optional traces).
  - Instrument one agent workflow with spans and metrics; run a test and inspect.
  - Document dashboard and alerting setup.
- **Portfolio artifact:** Observability configs and dashboard/doc.
- **Suggested duration:** 1 day
- **Difficulty:** Advanced
- **Key skills:** observability, logging, metrics, AgentOps

---

### Workshop: AgentOps Lifecycle (Ch 20)

- **Source:** Ch 20 (DevOps, MLOps, AgentOps)
- **Learning outcomes:**
  - Map your (or a sample) MAS workflow to AgentOps stages (dev, test, deploy, monitor).
  - Identify automation gaps and propose CI/CD steps for agent code and config.
  - Produce a one-page AgentOps pipeline diagram.
- **Portfolio artifact:** Pipeline diagram and gap analysis.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** AgentOps, CI/CD, lifecycle

---

### Workshop: Shadow and Canary Deployment (Ch 20–21)

- **Source:** Ch 20–21 (safe deployment, governance)
- **Learning outcomes:**
  - Design a shadow or canary rollout for an agent (traffic split, metrics, rollback).
  - Implement a minimal shadow mode: run new agent in parallel and compare outputs.
  - Document success criteria and rollback triggers.
- **Portfolio artifact:** Design doc and optional minimal implementation.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Advanced
- **Key skills:** deployment, shadow mode, canary, safety

---

### Workshop: Governance and EU AI Act Readiness (Ch 21)

- **Source:** Ch 21 (regulatory, ethical governance, EU AI Act)
- **Learning outcomes:**
  - Map a sample MAS to EU AI Act risk categories and obligations.
  - Produce a short compliance checklist (transparency, human oversight, data).
  - Identify gaps and remediation steps.
- **Portfolio artifact:** Compliance checklist and gap report.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** governance, EU AI Act, compliance, risk

---

### Workshop: Benchmarking Framework (Ch 22 + Appendix F)

- **Source:** Ch 22, Appendix F (benchmarking framework)
- **Learning outcomes:**
  - Define a small benchmark (tasks, dataset, metrics) for an agent or MAS.
  - Run the benchmark and record results; compare two configurations.
  - Document benchmark spec and results in a reproducible format.
- **Portfolio artifact:** Benchmark spec, runner script, and results report.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** benchmarking, evaluation, reproducibility

---

### Workshop: Security and Attestation (Ch 23)

- **Source:** Ch 23 (security, attestation, TEE)
- **Learning outcomes:**
  - List threats for agent systems (prompt injection, tool misuse, data leakage).
  - Implement one mitigation (e.g. input validation, output filtering) and test.
  - Summarize attestation/TEE options from the manual.
- **Portfolio artifact:** Threat list, mitigation code/tests, short summary doc.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Advanced
- **Key skills:** security, attestation, threat modeling

---

## Part VI: Domain Applications and Case Studies (Ch 24–27)

### Workshop: Healthcare MAS — Treatment Planning Support (Ch 24–25)

- **Source:** Ch 24 (Healthcare), Ch 25 (Healthcare case study)
- **Learning outcomes:**
  - Design a MAS that supports treatment planning (e.g. summarization, checklist gen).
  - Identify human-in-the-loop and compliance requirements (e.g. HIPAA considerations).
  - Produce architecture diagram and risk/compliance notes.
- **Portfolio artifact:** Design doc and compliance notes.
- **Suggested duration:** 1 day
- **Difficulty:** Advanced
- **Key skills:** healthcare, compliance, human-in-the-loop, MAS design

---

### Workshop: Finance MAS — Trading or Risk (Ch 24–25)

- **Source:** Ch 24 (Finance), Ch 25 (Finance case study)
- **Learning outcomes:**
  - Design a MAS for a bounded finance use case (e.g. report summarization, risk alerts).
  - Apply governance and auditability requirements; define guardrails.
  - Produce architecture and governance summary.
- **Portfolio artifact:** Architecture and governance doc.
- **Suggested duration:** 1 day
- **Difficulty:** Advanced
- **Key skills:** finance, governance, auditability, guardrails

---

### Workshop: Government Document Processing (Ch 24–25)

- **Source:** Ch 24 (Government), Ch 25 (Government case study)
- **Learning outcomes:**
  - Design a MAS for document ingestion, classification, and summarization.
  - Address transparency and accountability; define human review points.
  - Produce workflow diagram and accountability matrix.
- **Portfolio artifact:** Workflow design and accountability doc.
- **Suggested duration:** 1 day
- **Difficulty:** Advanced
- **Key skills:** government, transparency, document processing, accountability

---

### Workshop: Enterprise SDLC Agent System (Ch 25)

- **Source:** Ch 25 (Enterprise SDLC case study)
- **Learning outcomes:**
  - Replicate or adapt the enterprise SDLC case: PRD → design → code → test agents.
  - Implement at least two lifecycle stages with agents and handoffs.
  - Document tooling and integration points.
- **Portfolio artifact:** End-to-end demo or design and integration doc.
- **Suggested duration:** 1–2 days
- **Difficulty:** Advanced
- **Key skills:** SDLC, enterprise, integration, agents

---

### Workshop: E-Commerce MAS (Ch 24)

- **Source:** Ch 24 (E-Commerce)
- **Learning outcomes:**
  - Design a MAS for e-commerce (e.g. recommendations, support, search).
  - Define agent roles and tool boundaries; consider latency and cost.
  - Produce architecture and one implemented slice (e.g. search agent).
- **Portfolio artifact:** Architecture doc and one agent slice (code or design).
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** e-commerce, recommendations, MAS design

---

### Workshop: Capstone — Document Processing MAS (Ch 26)

- **Source:** Ch 26 (Capstone)
- **Learning outcomes:**
  - Build a full Document Processing MAS: ingest (PDF/Word/text), extract, analyze, summarize, store in vector DB, expose search API.
  - Follow capstone milestones (design, implementation, integration, deployment).
  - Deliver architecture, implementation, tests, docs, and deployment.
- **Portfolio artifact:** Full repo with design docs, code, tests, deployment, demo.
- **Suggested duration:** 2–4 weeks
- **Difficulty:** Advanced
- **Key skills:** full MAS, RAG, deployment, end-to-end

---

### Workshop: Capstone Prep — Document Extraction Agent (Ch 26)

- **Source:** Ch 26 (Capstone building blocks)
- **Learning outcomes:**
  - Implement an extraction agent: parse PDF/Word/text, extract structured fields.
  - Expose as a tool or API and test on sample documents.
  - Document schema and error handling.
- **Portfolio artifact:** Extraction agent repo and API/doc.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** document processing, extraction, APIs

---

### Workshop: Capstone Prep — Vector Store and Search API (Ch 26)

- **Source:** Ch 26 (Capstone building blocks)
- **Learning outcomes:**
  - Implement vector ingestion and search API for document chunks.
  - Support at least keyword or hybrid search; measure latency and relevance.
  - Document API and indexing strategy.
- **Portfolio artifact:** Vector store + search API and short evaluation.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** vector store, search API, RAG backend

---

### Workshop: Future Directions — Protocol Comparison (Ch 27)

- **Source:** Ch 27 (standardized protocols, MCP, A2A, ACP)
- **Learning outcomes:**
  - Compare MCP, A2A, and one other protocol (e.g. ACP) on scope and use cases.
  - Build a minimal integration with two protocols and document trade-offs.
  - Summarize roadmap and maturity from the manual.
- **Portfolio artifact:** Comparison doc and optional dual-protocol demo.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** protocols, MCP, A2A, comparison

---

## Workshops from Appendices

### Workshop: Implement Synchronization-Aware Orchestration (Appendix C)

- **Source:** Appendix C — Workflow: Synchronization-Aware Orchestration
- **Learning outcomes:**
  - Implement phase monitoring and order parameter R(t) (or simplified proxy).
  - Adjust coupling or routing based on coherence; log decisions.
  - Document workflow and failure handling.
- **Portfolio artifact:** Orchestration module and short design doc.
- **Suggested duration:** 1 day
- **Difficulty:** Advanced
- **Key skills:** orchestration, synchronization, coherence

---

### Workshop: Security-First CI for Agent Code (Appendix C)

- **Source:** Appendix C — Workflow: Security-First CI for Agent Code
- **Learning outcomes:**
  - Set up a pipeline: build → functional tests → security checks (SAST/DAST or simple checks).
  - Enforce “no merge without SecPass”; document threat model and artifacts.
  - Run one red-team style check and document response.
- **Portfolio artifact:** CI config and security/threat-model doc.
- **Suggested duration:** 1 day
- **Difficulty:** Advanced
- **Key skills:** security, CI/CD, threat model, red team

---

### Workshop: MCP Server Integration Workflow (Appendix C)

- **Source:** Appendix C — Workflow: MCP Server Integration
- **Learning outcomes:**
  - Complete MCP server implementation (tools/list, tools/call, OAuth scopes).
  - Validate with MCP client and document integration steps.
  - Add one more tool and regression-test.
- **Portfolio artifact:** MCP server repo and integration checklist.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** MCP, integration, OAuth

---

### Workshop: Agent Manifest Creation (Appendix C)

- **Source:** Appendix C — Workflow: Agent Manifest Creation
- **Learning outcomes:**
  - Produce an agent manifest (capabilities, tools, schema) for at least one agent.
  - Validate against manual schema (Appendix B) and document gaps.
  - Use manifest in discovery or orchestration logic.
- **Portfolio artifact:** Manifest(s) and validation notes.
- **Suggested duration:** 2–4 hours
- **Difficulty:** Beginner
- **Key skills:** agent manifest, schema, discovery

---

### Workshop: Multi-Turn Code Review Workflow (Appendix C)

- **Source:** Appendix C — Workflow: Multi-Turn Code Review
- **Learning outcomes:**
  - Implement a multi-turn review: agent suggests changes → human/agent responds → iterate.
  - Integrate with a repo (e.g. PR comments or local script) and run on one PR.
  - Document review policy and escalation.
- **Portfolio artifact:** Review workflow script or bot and policy doc.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** code review, multi-turn, integration

---

### Workshop: Iterative Design Refinement (Appendix C)

- **Source:** Appendix C — Workflow: Iterative Design Refinement
- **Learning outcomes:**
  - Run an iterative design loop: agent proposes design → critique → refine (2–3 rounds).
  - Produce final ADR and diagram; document iteration log.
  - Compare with one-shot agent design.
- **Portfolio artifact:** ADR, diagram, and iteration log.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** design, ADR, iteration, agents

---

### Workshop: Human Review Gate (Appendix C)

- **Source:** Appendix C — Workflow: Human Review Gate
- **Learning outcomes:**
  - Implement a gate that holds agent output for human approval before release.
  - Define criteria for when to escalate and how to record decisions.
  - Test with sample outputs and document UX.
- **Portfolio artifact:** Gate component and runbook/UX doc.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** human-in-the-loop, gates, safety

---

### Workshop: Shadow Mode Testing (Appendix C)

- **Source:** Appendix C — Workflow: Shadow Mode Testing
- **Learning outcomes:**
  - Run new agent in shadow: same inputs as production, compare outputs and metrics.
  - Log diffs and define “go/no-go” criteria for promotion.
  - Document shadow setup and one analysis run.
- **Portfolio artifact:** Shadow pipeline design and analysis report.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Advanced
- **Key skills:** shadow mode, testing, deployment safety

---

### Workshop: Implement Three Workflow Cards (Appendix C)

- **Source:** Appendix C (any three workflow cards)
- **Learning outcomes:**
  - Choose three workflow cards; implement core steps for each (can be simplified).
  - Document how each maps to the card and what you simplified.
  - Compare effort and reuse across the three.
- **Portfolio artifact:** Three implementations and mapping doc.
- **Suggested duration:** 1–2 days
- **Difficulty:** Intermediate
- **Key skills:** workflows, implementation, comparison

---

### Workshop: Order Parameter and Coupling Tools (Appendix K)

- **Source:** Appendix K — Order Parameter Calculator, Coupling Controller
- **Learning outcomes:**
  - Implement Order Parameter Calculator and Coupling Controller (or adapt from appendix).
  - Integrate with a small multi-agent sim or stub; tune parameters.
  - Document inputs, outputs, and configuration.
- **Portfolio artifact:** Tool implementations and integration example.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** synchronization, coordination, tools

---

### Workshop: Stability Analyzer (Appendix K)

- **Source:** Appendix K — Tool: Stability Analyzer
- **Learning outcomes:**
  - Implement Stability Analyzer (regime detection: sync/desync/bistable).
  - Feed phase and R(t) history; output regime and suggested actions.
  - Use in a simple orchestration decision and document.
- **Portfolio artifact:** Stability Analyzer module and usage doc.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** stability, synchronization, orchestration

---

### Workshop: Build Three Tool Cards from Appendix K (Appendix K)

- **Source:** Appendix K (any three tool cards)
- **Learning outcomes:**
  - Implement three tools from Appendix K (e.g. Order Parameter, Coupling Controller, one other).
  - Expose as callable functions or MCP tools; document API.
  - Run a minimal workflow using all three.
- **Portfolio artifact:** Three tool implementations and workflow demo.
- **Suggested duration:** 1 day
- **Difficulty:** Intermediate
- **Key skills:** tool implementation, MCP, workflow

---

### Workshop: Bounded Autonomy Pattern (Appendix O)

- **Source:** Appendix O — Bounded Autonomy (or similar safety pattern)
- **Learning outcomes:**
  - Implement bounded autonomy: agent acts within constraints; escalate on violation.
  - Define constraints (e.g. max steps, allowed tools) and test boundary cases.
  - Document pattern and integration with orchestrator.
- **Portfolio artifact:** Bounded-autonomy component and tests.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** safety, bounded autonomy, escalation

---

### Workshop: Human-in-the-Loop Pattern (Appendix O)

- **Source:** Appendix O — Human-in-the-Loop patterns
- **Learning outcomes:**
  - Implement a human-in-the-loop flow: agent proposes → human approves/rejects/edits.
  - Record decisions and support audit; test timeout and escalation.
  - Document UX and policy.
- **Portfolio artifact:** HITL component and policy/UX doc.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** human-in-the-loop, safety, UX

---

### Workshop: Cohesive Coupling and Damped Synchronization (Appendix O)

- **Source:** Appendix O — Cohesive Coupling, Damped Synchronization
- **Learning outcomes:**
  - Implement or simulate Cohesive Coupling and Damped Synchronization from Appendix O.
  - Compare convergence and stability in a small scenario.
  - Document when to use each and trade-offs.
- **Portfolio artifact:** Two pattern implementations and comparison doc.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** synchronization patterns, coordination

---

### Workshop: Pattern Library Deep Dive — Five Patterns (Appendix O)

- **Source:** Appendix O (choose 5 patterns from any category)
- **Learning outcomes:**
  - Implement or design integrations for five patterns from Appendix O.
  - Produce a one-pager per pattern (intent, context, solution, consequences).
  - Suggest one new pattern inspired by the five.
- **Portfolio artifact:** Five one-pagers and one new pattern proposal.
- **Suggested duration:** 1–2 days
- **Difficulty:** Advanced
- **Key skills:** pattern library, design, documentation

---

### Workshop: Benchmarking Framework in Practice (Appendix F)

- **Source:** Appendix F (benchmarking framework)
- **Learning outcomes:**
  - Define benchmark tasks, dataset, and metrics per Appendix F.
  - Run benchmark for one agent or MAS; record and version results.
  - Produce a short “benchmark report” for stakeholders.
- **Portfolio artifact:** Benchmark spec, runner, and report.
- **Suggested duration:** 4–6 hours
- **Difficulty:** Intermediate
- **Key skills:** benchmarking, evaluation, reporting

---

### Workshop: Architecture Decision Matrices (Appendix M)

- **Source:** Appendix M (decision matrices)
- **Learning outcomes:**
  - Build a decision matrix for one MAS decision (e.g. orchestration, storage, framework).
  - Score options and justify weights; document in ADR format.
  - Review one peer matrix and suggest improvements.
- **Portfolio artifact:** Decision matrix and ADR.
- **Suggested duration:** 2–4 hours
- **Difficulty:** Beginner
- **Key skills:** decision matrices, ADR, architecture

---

## Portfolio Tracks

Suggested sequences of 3–5 workshops for a coherent portfolio narrative.

### AI Engineer Track

1. **Model Comparison (Lab 2)** — Show you can evaluate LLMs.
2. **Prompt Engineering Workshop (Lab 3)** — Show you can design and test prompts.
3. **Documentation RAG Assistant (Lab 14)** — Show you can build RAG.
4. **Benchmarking Framework (Ch 22 + Appendix F)** — Show you can measure quality.
5. **Capstone Prep — Vector Store and Search API** — Show you can build search.

*Narrative:* “I evaluate models, engineer prompts, build RAG pipelines, benchmark
them, and deliver search APIs.”

---

### MAS Engineer Track

1. **Architecture Design Exercise (Lab 5)** — Show you can design MAS.
2. **Build Your First MCP Server (Lab 6)** — Show you can implement MCP.
3. **Orchestration Patterns (Ch 17)** — Show you can implement orchestration.
4. **Deploying a Multi-Agent System (Lab 12)** — Show you can deploy.
5. **Production Observability Setup (Lab 16)** — Show you can operate.

*Narrative:* “I design MAS, build MCP servers, implement orchestration, deploy
systems, and run observability.”

---

### Full-Stack MAS Track

1. **AI-Powered Requirements (Lab 8)** + **Agent-Assisted Architecture (Lab 9)** — PRD + ADR.
2. **Building a Full-Stack Feature with Agents (Lab 10)** — Implementation.
3. **Test-Driven Agent Development (Lab 11)** — Testing.
4. **Deploying a Multi-Agent System (Lab 12)** — Deployment.
5. **Capstone — Document Processing MAS (Ch 26)** — End-to-end portfolio piece.

*Narrative:* “I run the full lifecycle: requirements, design, implementation,
testing, deployment, and capstone.”

---

### Safety and Governance Track

1. **Safety Pattern Implementation (Lab 13)** — Implement safety patterns.
2. **Guardian Agent and Policy Gates (Ch 15 + Appendix O)** — Policy enforcement.
3. **Security-First CI for Agent Code (Appendix C)** — Security in CI.
4. **Human Review Gate (Appendix C)** — Human-in-the-loop.
5. **Governance and EU AI Act Readiness (Ch 21)** — Compliance.

*Narrative:* “I implement safety patterns, policy gates, security CI, human
gates, and map to governance.”

---

## References

- **MAS Manual v0.84:** [mas-manual-v0.84.md](Digital-ToolBox/Isorythm/mas-manual-v0.84.md)
- **Syllabus and certification:** [mas-gse-syllabus-and-cert.md](education-material/mas-gse-syllabus-and-cert.md)
- **Publishing guide:** [Isorythm/docs/PUBLISHING_GUIDE.md](Isorythm/docs/PUBLISHING_GUIDE.md)

---

**End of Workshop Catalog**
