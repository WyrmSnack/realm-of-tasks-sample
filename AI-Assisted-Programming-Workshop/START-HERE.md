# AI-Assisted Programming Workshop - Start Here

This workshop implements the **AI-Assisted Programming Roadmap** with Jupyter notebooks for each line item. Emphasis is on **agentic AI** and related concepts.

---

**New Here?**

- **No coding experience?** Start with the [Zero-to-One Setup](Guides/00-Zero-to-One-Setup.md) and the [Glossary](Guides/GLOSSARY.md).
- **Want to understand without coding?** Follow the [Understand track](Guides/LEARNING-PATHS.md) – read the Plain Language sections in each notebook.
- **Prefer no install?** Use [Google Colab](Guides/Colab-Quick-Start.md) – run notebooks in your browser.

**Prerequisites:** Basic computer use (browse the web, open files). That's it. We'll teach the rest.

---

## Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up API keys** (create `.env` in this directory):
   ```
   OPENAI_API_KEY=your_key
   TAVILY_API_KEY=your_key  # optional, for search tools
   ```

3. **Run Jupyter:**
   ```bash
   jupyter notebook
   # or: jupyter lab
   ```

4. **Follow the phases in order.** Each notebook is self-contained with exercises and runnable code.

## Phase Overview

### Phase 1: Foundation (4 notebooks)
- `01.01-Python-Fluency` - How agent code is structured (messages, tools)
- `01.02-Data-Handling` - Preparing documents and test data for AI
- `01.03-Data-Systems-Concepts` - Batch vs stream, vector stores, event logs
- `01.04-Software-Architecture-Patterns` - Agent boundaries, event-driven design

### Phase 2: AI/ML Fundamentals (5 notebooks)
- `02.01-ML-Fundamentals` - Measuring AI quality (train/val/test, baselines)
- `02.02-Deep-Learning-Transformers` - How language models process text
- `02.03-Foundation-Models-Evaluation` - Choosing and evaluating models
- `02.04-Prompt-Engineering` - Writing effective prompts, defensive prompting
- `02.05-RAG-and-Agents-Concepts` - Teaching AI to search your documents; agents that use tools

### Phase 3: Agentic AI (13 notebooks) - CORE
- `03.01-Agent-Systems-Design` - What agents are, types, frameworks
- `03.02-LLM-Fundamentals-LangChain` - LangChain basics, prompts, parsers
- `03.03-RAG-Indexing` - Teaching AI to search your documents (indexing)
- `03.04-RAG-Retrieval-Query` - Full RAG flow, query transformation
- `03.05-LangGraph-Memory` - StateGraph, memory, router
- `03.06-Agent-Architecture-Tools` - ReAct agent, tool calling
- `03.07-Multi-Agent-Architectures` - Supervisor, worker agents
- `03.08-Tool-Use-Patterns` - Local, API, stateful tools
- `03.09-Knowledge-Memory` - Vector stores, RAG, GraphRAG
- `03.10-Multi-Agent-Coordination` - Manager, democratic, state
- `03.11-Validation-Measurement` - Eval sets, component/holistic metrics
- `03.12-Monitoring-Improvement-Loops` - Shadow mode, feedback, A/B
- `03.13-Security-Human-Agent-Collaboration` - Prompt injection, allowlists, HITL

### Phase 4: Production (4 notebooks)
- `04.01-ML-Systems-Design` - Lifecycle, distribution shift, canary
- `04.02-ML-Design-Patterns` - Embeddings, transforms, serving
- `04.03-Evolutionary-Architecture` - Fitness functions, incremental change
- `04.04-Distributed-Tradeoffs` - Coupling, data ownership, workflows

### Phase 5: Optional (4 notebooks)
- `05.01-NLP-Pipeline` - Preprocessing, intent classification
- `05.02-AI-Cookbook-Recipes` - Heuristic search, active learning
- `05.03-API-Architecture` - Contracts, rate limiting
- `05.04-Data-Engineering` - ETL, incremental indexing

## Book Library References

All material maps to books in `../Book Library/`:
- **Building Applications with AI Agents** - Primary agentic reference
- **AI Engineering** - Foundation models, RAG, agents, production
- **Learning LangChain** - LangChain/LangGraph hands-on
- **Designing Machine Learning Systems** - ML lifecycle
- **Machine Learning Design Patterns** - Reusable patterns
- And more (see roadmap plan)

## Tips

- **Phase 3 notebooks** that call OpenAI require `OPENAI_API_KEY`. Use `gpt-4o-mini` for cost savings.
- **03.03, 03.04, 03.09** use ChromaDB and OpenAI embeddings. Ensure `langchain-chroma` is installed.
- **Phase 1 and 2** can run without API keys (mock/simplified examples).
- Run notebooks in order within each phase for best learning flow.
- **New to coding?** See the [Workshop Map](Guides/WORKSHOP-MAP.md) and [Concept Guides](Guides/01-Concepts-Foundation.md) for plain-language summaries.
