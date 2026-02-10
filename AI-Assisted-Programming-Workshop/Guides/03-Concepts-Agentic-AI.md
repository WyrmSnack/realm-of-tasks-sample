# Phase 3: Agentic AI – Concepts in Plain Language

No code. The core ideas behind building and operating AI agents.

---

## What Phase 3 Covers

Phase 3 is the heart of the workshop: agent design, tools, RAG, multi-agent systems, memory, validation, monitoring, and security. These concepts apply whether you're building agents or evaluating them.

---

## 1. Agent Systems Design

**The idea:** An AI agent perceives (receives input), reasons (decides what to do), and acts (calls tools or responds). There are different types: reflex (react immediately), ReAct (think, act, repeat), planner-executor (plan first, then execute), and multi-agent (several specialized agents). Frameworks like LangGraph, AutoGen, and CrewAI provide the structure.

**In plain terms:**
- **Agent** – An AI that can take actions, not just answer. Like a personal assistant with a toolbox.
- **ReAct** – Reason + Act. The agent thinks, does something (e.g., search), sees the result, thinks again. Repeat until done.
- **Planner-executor** – First make a plan (steps 1, 2, 3), then execute each step. Like writing a recipe before cooking.
- **Multi-agent** – Multiple agents with different roles (researcher, coder, reviewer). A supervisor routes tasks to the right one.

**What you can do with this:** Choose the right agent type for your use case. Understand the trade-offs (speed vs capability, single vs multi-agent).

**When this matters:** Designing any agent system or deciding whether you need one agent or many.

---

## 2. LLM Fundamentals with LangChain

**The idea:** LangChain is a framework that wraps LLM calls, prompts, and output parsing. You build "chains" – sequences of steps (prompt → model → parse). Prompts can be templates with placeholders. Output parsers turn raw text into structured data (e.g., JSON).

**In plain terms:**
- **Chain** – A sequence of steps: build prompt, call model, parse output. Like an assembly line.
- **Template** – A prompt with blanks. "Answer this question: {question}". You fill in the blanks each time.
- **Output parser** – Converts the AI's text into a format you can use (e.g., a list, a JSON object).

**What you can do with this:** Understand how agent frameworks structure LLM calls. Know that prompts can be reusable and outputs can be structured.

**When this matters:** Building or debugging agent applications. Understanding how tools like LangChain work.

---

## 3. RAG: Indexing and Retrieval

**The idea:** To let the AI search your documents, you: (1) chunk them into pieces, (2) turn each chunk into an embedding (numbers), (3) store in a vector store. When the user asks a question, you embed the question, search for similar chunks, and pass those to the AI as context. Query transformation (rewriting the question) can improve retrieval.

**In plain terms:**
- **Indexing** – Preparing documents for search: chunk, embed, store. Done once (or when documents change).
- **Retrieval** – When the user asks something, find the most relevant chunks and give them to the AI.
- **Query transformation** – Rewrite the user's question to be better for search. "What did it say about that?" → "What did the document say about Python?"

**What you can do with this:** Understand how "chat with your documents" works. Know that chunk size, embedding model, and query rewriting all affect quality.

**When this matters:** Building RAG systems, improving retrieval quality, or explaining RAG to stakeholders.

---

## 4. LangGraph, Memory, and Cognitive Architectures

**The idea:** LangGraph models agent workflows as graphs: nodes (steps) and edges (what happens next). State flows through the graph. Memory can be short-term (last N messages) or long-term (vector store of past interactions). Cognitive architectures include chains (linear), routers (branch by input), and loops (ReAct).

**In plain terms:**
- **StateGraph** – A flowchart for the agent. Each node does something; edges decide the next node. Can have loops (think → act → think again).
- **Short-term memory** – The last few messages. Keeps the conversation coherent.
- **Long-term memory** – Searchable store of past interactions. "What did we discuss about project X?"
- **Router** – Sends the request to different paths based on the input. "Code question? → Coder agent. Research question? → Researcher agent."

**What you can do with this:** Understand how agent workflows are designed. Know the difference between conversation memory and semantic memory.

**When this matters:** Designing agent flows, adding memory, or debugging "why did it go to that step?"

---

## 5. Tools, Multi-Agent, and Coordination

**The idea:** Tools are functions the agent can call. They can be local (calculator), API-based (search), or stateful (notepad that remembers). Multi-agent systems need coordination: supervisor (one routes to many), democratic (vote), or hierarchical (layers). Shared state lets agents pass information.

**In plain terms:**
- **Tool** – A function the agent can call. Has a name, description, and inputs. The agent chooses which tool to use and with what arguments.
- **Supervisor** – One agent that routes tasks to specialist agents. Like a manager assigning work.
- **Shared state** – Information that multiple agents can read and write. "Researcher found X; Coder uses X as input."

**What you can do with this:** Design tool sets for agents. Decide when to use one agent vs many, and how they coordinate.

**When this matters:** Building agents, adding capabilities, or designing multi-agent systems.

---

## 6. Validation, Monitoring, and Security

**The idea:** We need to measure agent performance (eval sets, component metrics, holistic metrics), monitor in production (latency, errors, user feedback), and protect against threats (prompt injection, tool misuse). Human-in-the-loop adds approval gates for sensitive actions.

**In plain terms:**
- **Validation** – Testing before deployment. Eval sets, tool selection accuracy, end-to-end success rate.
- **Monitoring** – Watching in production. Latency, token usage, errors. Shadow mode runs a new version in parallel without affecting users.
- **Security** – Prompt injection (tricking the AI), tool misuse (calling the wrong thing), data leakage. Mitigations: input validation, tool allowlists, output sanitization.
- **Human-in-the-loop** – A human approves certain actions before they run. For high-stakes decisions.

**What you can do with this:** Evaluate agents, design monitoring, and think about security. Know when to add human approval.

**When this matters:** Deploying agents, ensuring quality, or discussing risk with stakeholders.

---

## Summary

Phase 3 covers: agent types and frameworks; LangChain and chains; RAG indexing and retrieval; LangGraph, memory, and routing; tools and multi-agent coordination; and validation, monitoring, and security.

**Next:** [Phase 4 – Production Concepts](04-Concepts-Production.md)
