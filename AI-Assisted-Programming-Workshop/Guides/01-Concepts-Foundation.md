# Phase 1: Foundation – Concepts in Plain Language

No code. Just the ideas you need before diving into AI agents.

---

## What Phase 1 Covers

Phase 1 builds the mental model for how agent systems are built: the patterns in the code, how data flows, and how systems are designed. You don't need to write code to understand these ideas.

---

## 1. Python Fluency (For Agent Code)

**The idea:** AI agent frameworks (like LangChain and LangGraph) are written in Python. The code uses certain patterns over and over: structured data (like a form with fields), reusable pieces (like templates), and streaming (sending output bit by bit).

**In plain terms:**
- **Messages** – Every conversation has turns: user says something, AI responds. In code, these are stored as "messages" with content and a role (user, assistant, system).
- **Tools** – Agents can do things: search the web, run a calculator, call an API. Each action is a "tool" – a function the agent can call.
- **Streaming** – Instead of waiting for the full answer, the AI can send it word by word. Like watching someone type in real time.

**What you can do with this:** When you use ChatGPT or Cursor, they work with similar building blocks. Understanding messages and tools helps you give better instructions and know what's possible.

**When this matters:** Anytime you're designing or evaluating an AI assistant. The concepts apply whether you're building it or just using it.

---

## 2. Data Handling

**The idea:** AI systems need data in the right shape. For RAG (teaching AI to search your documents), you split documents into chunks, turn them into numbers (embeddings), and store them so the AI can find relevant pieces. For evaluation, you need labeled examples: questions and expected answers.

**In plain terms:**
- **Chunking** – Long documents are cut into smaller pieces so the AI can process them. Like cutting an article into paragraphs before filing.
- **Embeddings** – Text is turned into numbers so computers can compare meaning. "Happy" and "joyful" get similar numbers; "sad" gets different ones.
- **Eval set** – A test collection: questions you ask the AI and the answers you expect. Used to measure if the AI is improving.

**What you can do with this:** If you're feeding documents to an AI (e.g., company docs, manuals), you need to chunk and index them. If you're measuring quality, you need an eval set.

**When this matters:** Setting up RAG, measuring agent performance, or designing feedback loops.

---

## 3. Data Systems Concepts

**The idea:** Data can be processed in batches (all at once) or as a stream (as it arrives). AI systems use "vector stores" – databases that find similar text by meaning, not just keywords. Agent traces (what the agent did step by step) are often stored in event logs for debugging.

**In plain terms:**
- **Batch vs stream** – Batch: process 1000 documents overnight. Stream: process each document as it arrives. RAG indexing is often batch; real-time chat is stream-like.
- **Vector store** – A database that stores embeddings and lets you search by meaning. Like a library that finds books by topic, not just title.
- **Event log** – A record of what happened, in order. Used to replay or debug agent behavior.

**What you can do with this:** Understand why some systems are fast for one-off tasks and others handle real-time flows. Know that agent behavior can be logged and reviewed.

**When this matters:** Designing or scaling RAG, debugging agents, or understanding how production systems work.

---

## 4. Software Architecture Patterns

**The idea:** Agent systems have components (model, tools, memory, orchestration) and need to scale, tolerate failures, and stay observable. Event-driven design lets parts react to events instead of being tightly coupled. Bounded contexts keep each agent's domain clear.

**In plain terms:**
- **Architecture characteristics** – Properties we care about: scalability (handle more users), fault tolerance (one failure doesn't cascade), modularity (swap parts easily).
- **Event-driven** – Parts of the system react when something happens, like a doorbell. Loose coupling – components don't need to know each other's internals.
- **Bounded context** – Each agent or team owns a clear domain. A "research" agent handles search; a "coder" agent handles code. Reduces confusion and coupling.

**What you can do with this:** Think about agent systems as composed of parts. Know when to use one agent vs many, and how they communicate.

**When this matters:** Designing multi-agent systems, deciding agent boundaries, or discussing architecture with technical teams.

---

## Summary

Phase 1 gives you the vocabulary and mental model: messages, tools, chunks, embeddings, vector stores, event logs, and architecture patterns. You don't need to write code to use these ideas – they help you understand, evaluate, and design AI systems.

**Next:** [Phase 2 – AI/ML Concepts](02-Concepts-AI-ML.md)
