# Phase 4: Production – Concepts in Plain Language

No code. How to deploy, maintain, and evolve AI systems.

---

## What Phase 4 Covers

Phase 4 addresses what happens when AI systems go live: ML systems design, design patterns, evolutionary architecture, and distributed trade-offs. These concepts help you build systems that are reliable, measurable, and adaptable.

---

## 1. ML Systems Design

**The idea:** ML systems are different from traditional software. Behavior is data-driven, not just code-defined. We need to version both code and model, monitor for distribution shift (when real-world data changes), and support continual learning. Deployment strategies include shadow mode (run new version in parallel), A/B testing, and canary releases (send a small % of traffic to the new version).

**In plain terms:**
- **Distribution shift** – The real world changes. Data the model was trained on no longer matches what it sees. Performance can drop. We detect it and retrain or adapt.
- **Shadow mode** – Run the new model alongside the old one. Compare outputs without affecting users. Safe way to validate.
- **Canary release** – Send 5% of traffic to the new version. If it works, increase. If not, roll back.
- **Continual learning** – Updating the model over time as new data arrives. Keeps it relevant.

**What you can do with this:** Understand why AI systems need different deployment and monitoring than traditional apps. Know the vocabulary for rollout strategies.

**When this matters:** Deploying or maintaining any AI system in production.

---

## 2. ML Design Patterns

**The idea:** Reusable solutions to common problems: embeddings for high-cardinality data, transforms that must match between training and inference, stateless serving (no hidden state in the model server), and responsible AI (heuristic baselines, explainability, fairness).

**In plain terms:**
- **Embeddings pattern** – Turn categories (e.g., product IDs) into dense vectors. Enables semantic similarity and reduces dimensionality.
- **Transform pattern** – The same preprocessing in training and production. Prevents "it worked in dev but not in prod" from data mismatches.
- **Stateless serving** – The model server doesn't keep hidden state between requests. Same input → same output. State lives in a database if needed.
- **Responsible AI** – Heuristic benchmarks (simple rules to compare against), explainability (why did it say that?), fairness (does it treat groups fairly?).

**What you can do with this:** Recognize common patterns when discussing ML systems. Understand why transforms and statelessness matter.

**When this matters:** Building production ML pipelines, debugging "works in dev," or discussing responsible AI.

---

## 3. Evolutionary Architecture

**The idea:** Systems need to change over time without breaking. Fitness functions are automated checks that run on every change to ensure the system still meets requirements. Incremental change means small, reversible steps. Governance keeps the architecture from degrading.

**In plain terms:**
- **Fitness function** – An automated test for an architectural requirement. "Latency must be under 500ms." "No new service may call the legacy database." Runs on every change.
- **Incremental change** – Make small changes, verify each one. Avoid big-bang rewrites.
- **Governance** – Rules and checks that prevent the architecture from drifting. Fitness functions are a form of governance.

**What you can do with this:** Think about how to keep agent systems evolvable. Know that fitness functions can encode architectural rules.

**When this matters:** Designing systems that will change, or discussing technical governance.

---

## 4. Distributed Trade-Offs

**The idea:** When you split a system into multiple services (e.g., multiple agents), you face trade-offs: coupling (how tightly connected they are), data ownership (who owns which data), and orchestration vs choreography (central coordinator vs event-driven). Contracts define how services communicate.

**In plain terms:**
- **Coupling** – How dependent one part is on another. Low coupling = can change one part without breaking others.
- **Data ownership** – Each service owns its data. Others access via APIs, not direct database access. Avoids shared databases that become bottlenecks.
- **Orchestration** – A central coordinator (e.g., supervisor agent) tells everyone what to do. Clear control, single point of failure.
- **Choreography** – Parts react to events. No central coordinator. More flexible, harder to debug.
- **Contracts** – Agreed input/output format between services. "When you call me with X, I return Y."

**What you can do with this:** Understand trade-offs in multi-agent and microservice design. Know when to use orchestration vs choreography.

**When this matters:** Designing multi-agent systems, decomposing monoliths, or discussing distributed architecture.

---

## Summary

Phase 4 covers: ML systems design (distribution shift, shadow mode, canary, continual learning); design patterns (embeddings, transforms, stateless serving, responsible AI); evolutionary architecture (fitness functions, incremental change); and distributed trade-offs (coupling, data ownership, orchestration vs choreography).

**Next:** [Phase 5 – Optional Concepts](05-Concepts-Optional.md)
