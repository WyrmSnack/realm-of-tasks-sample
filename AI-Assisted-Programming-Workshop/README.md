# AI-Assisted Programming Workshop

A comprehensive workshop for mastering AI-assisted programming with emphasis on **agentic AI**. Based on the roadmap derived from the Book Library material.

---

**New Here?**

- **No coding experience?** Start with the [Zero-to-One Setup](Guides/00-Zero-to-One-Setup.md) and the [Glossary](Guides/GLOSSARY.md).
- **Want to understand without coding?** Follow the [Understand track](Guides/LEARNING-PATHS.md) – read the Plain Language sections in each notebook.
- **Prefer no install?** Use [Google Colab](Guides/Colab-Quick-Start.md) – run notebooks in your browser.

**Prerequisites:** Basic computer use (browse the web, open files). That's it. We'll teach the rest.

---

## Structure

| Phase | Focus | Notebooks |
|-------|-------|-----------|
| **Phase 1** | Foundation (Python, data, architecture) | 01.01 Python Fluency, 01.02 Data Handling, 01.03 Data Systems, 01.04 Software Architecture |
| **Phase 2** | AI/ML and LLM fundamentals | 02.01 ML Fundamentals, 02.02 Deep Learning, 02.03 Foundation Models, 02.04 Prompt Engineering, 02.05 RAG Concepts |
| **Phase 3** | Agentic AI (agents, tools, multi-agent) | 03.01-03.13 (Design, LangChain, RAG, LangGraph, Tools, Multi-Agent, Memory, Validation, Monitoring, Security) |
| **Phase 4** | Production (deploy and maintain AI systems) | 04.01 ML Systems Design, 04.02 ML Design Patterns, 04.03 Evolutionary Architecture, 04.04 Distributed Trade-offs |
| **Phase 5** | Optional (NLP, APIs, data pipelines) | 05.01 NLP Pipeline, 05.02 AI Cookbook, 05.03 API Architecture, 05.04 Data Engineering |

## Setup

```bash
cd AI-Assisted-Programming-Workshop
pip install -r requirements.txt
```

Create a `.env` file in the workshop root with your API keys:

```
OPENAI_API_KEY=your_key_here
ANTHROPIC_API_KEY=your_key_here  # optional
TAVILY_API_KEY=your_key_here     # for search tools
```

## Running Notebooks

Start Jupyter:

```bash
jupyter notebook
# or
jupyter lab
```

Navigate to the phase folder and open notebooks in order. Each notebook is self-contained with exercises and solutions.

## Recommended Order

1. **Phase 1** (Foundation) - Complete all before Phase 2
2. **Phase 2** (AI/ML) - Complete 02.01-02.05 before Phase 3
3. **Phase 3** (Agentic Core) - The main focus; complete in sequence
4. **Phase 4** (Production) - After building agents
5. **Phase 5** (Optional) - As needed for specialization

## Book Library References

All material maps to books in `../Book Library/`:
- Building Applications with AI Agents
- AI Engineering
- Learning LangChain
- Designing Machine Learning Systems
- And more (see roadmap plan)
