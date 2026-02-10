# Workshop Map – The Big Picture

A one-page overview of the workshop. Use this to see where you're going before you start.

---

## The Five Phases

```mermaid
flowchart LR
  subgraph P1 [Phase 1 Foundation]
    P1A[Python + Data + Architecture]
  end
  subgraph P2 [Phase 2 AI/ML]
    P2A[ML + Prompts + RAG Concepts]
  end
  subgraph P3 [Phase 3 Agentic Core]
    P3A[Agents + Tools + Multi-Agent]
  end
  subgraph P4 [Phase 4 Production]
    P4A[ML Systems + Patterns]
  end
  subgraph P5 [Phase 5 Optional]
    P5A[NLP + APIs + Data]
  end
  P1 --> P2
  P2 --> P3
  P3 --> P4
  P5 -.->|optional| P3
```

---

## What Each Phase Teaches

| Phase | What You Learn | Time (Understand) | Time (Hands-On) |
|-------|----------------|-------------------|-----------------|
| **Phase 1: Foundation** | How agent code is structured; how data is prepared for AI; how systems are designed | 2–3 hours | 6–8 hours |
| **Phase 2: AI/ML Fundamentals** | How AI models work; how to evaluate them; how to write effective prompts; RAG and agent concepts | 2–4 hours | 8–10 hours |
| **Phase 3: Agentic AI** | How to build agents with tools; RAG; multi-agent systems; validation; monitoring; security | 3–5 hours | 12–20 hours |
| **Phase 4: Production** | How to deploy and maintain AI systems; design patterns; evolutionary architecture | 2–3 hours | 6–8 hours |
| **Phase 5: Optional** | NLP pipelines; API design; data engineering – for specialization | 1–2 hours each | 4–6 hours each |

---

## Dependencies

- **Phase 2** builds on Phase 1 (you need to understand data and structure before prompts and RAG)
- **Phase 3** builds on Phase 2 (you need prompts and RAG concepts before building agents)
- **Phase 4** builds on Phase 3 (you need working agents before production patterns)
- **Phase 5** can be done in any order once you've done Phase 1–3

---

## Notebook Count by Phase

| Phase | Notebooks | Key Topics |
|-------|-----------|------------|
| Phase 1 | 4 | Python fluency, data handling, data systems, architecture |
| Phase 2 | 5 | ML fundamentals, deep learning, evaluation, prompting, RAG |
| Phase 3 | 13 | Agent design, LangChain, RAG, LangGraph, tools, multi-agent, memory, validation, monitoring, security |
| Phase 4 | 4 | ML systems, design patterns, evolutionary architecture, distributed systems |
| Phase 5 | 4 | NLP, AI cookbook, APIs, data engineering |

---

## Where to Start

- **New to AI and coding?** Start with [Phase 1](01-Concepts-Foundation.md) and the [Glossary](GLOSSARY.md).
- **Already use ChatGPT or similar?** You can skim Phase 1 and focus on [Phase 2](02-Concepts-AI-ML.md) (prompts) and [Phase 3](03-Concepts-Agentic-AI.md) (agents).
- **Want to build agents quickly?** Do the [Zero-to-One Setup](00-Zero-to-One-Setup.md) or [Colab Quick Start](Colab-Quick-Start.md), then go to Phase 3. Refer back to Phase 1–2 as needed.
