# Phase 5: Optional Deep Dives – Concepts in Plain Language

No code. Specialized topics you can explore as needed.

---

## What Phase 5 Covers

Phase 5 offers optional depth in: NLP pipelines (text preprocessing, intent classification), AI cookbook patterns (heuristic search, active learning), API architecture (contracts, rate limiting), and data engineering (ETL, incremental indexing). Use these when you need to go deeper in a specific area.

---

## 1. NLP Pipeline

**The idea:** Before text reaches an AI model, it often goes through a pipeline: preprocessing (clean, normalize, tokenize), feature extraction (turn text into numbers), and sometimes intent classification (what does the user want?). Entity extraction pulls out specific pieces (e.g., a date, a product name) for tool arguments.

**In plain terms:**
- **Preprocessing** – Clean the text: lowercase, remove extra spaces, fix encoding. Make it consistent.
- **Intent classification** – Detect what the user wants. "Search" vs "Calculate" vs "General question." Used to route to the right agent or tool.
- **Entity extraction** – Pull out specific bits. "Calculate 2+3" → extract "2+3" for the calculator tool.

**What you can do with this:** Understand how text is prepared for AI. Know that intent and entity extraction can improve routing and tool use.

**When this matters:** Building custom preprocessing, improving agent routing, or integrating with existing NLP pipelines.

---

## 2. AI Cookbook Recipes

**The idea:** Reusable patterns for common AI tasks: heuristic search (greedy, beam search) for planning; active learning (label the most uncertain examples first) for building eval sets; and production serving patterns (FastAPI, async, batching).

**In plain terms:**
- **Heuristic search** – Simple rules to pick the next step. Greedy = pick the best option now. Good enough for many planning tasks.
- **Active learning** – Instead of labeling random examples, label the ones the model is most uncertain about. Fewer labels, better model.
- **Production serving** – Expose the model via an API. Handle many requests, rate limiting, batching for efficiency.

**What you can do with this:** Apply standard patterns when building agent tools or evaluation pipelines. Know options for production deployment.

**When this matters:** Building custom tools, creating eval sets efficiently, or deploying models as APIs.

---

## 3. API Architecture

**The idea:** When agents expose or consume APIs, we need: clear contracts (input/output format), rate limiting (don't overload the service), versioning (v1, v2 for backward compatibility), and authentication (API keys, tokens).

**In plain terms:**
- **Contract** – The agreed format. "Send me JSON with 'query' and 'session_id'. I return JSON with 'response' and 'tokens_used'."
- **Rate limiting** – Limit how many requests a user can make per minute. Prevents abuse and overload.
- **Versioning** – v1 and v2 of the API can coexist. Old clients keep working while new ones use v2.

**What you can do with this:** Design or consume agent APIs. Understand rate limits and versioning.

**When this matters:** Exposing agents as services, integrating with external APIs, or building agent gateways.

---

## 4. Data Engineering

**The idea:** Data pipelines for RAG and agent state: ETL (extract, transform, load), incremental indexing (only process new or changed documents), and batch vs stream for updates.

**In plain terms:**
- **ETL** – Extract data from sources, transform it (clean, chunk, embed), load it into the vector store. The standard pipeline for RAG indexing.
- **Incremental indexing** – Only index documents that are new or changed. Avoids reprocessing everything when one doc updates.
- **Batch vs stream** – Batch: run the pipeline on a schedule (e.g., nightly). Stream: process each document as it arrives. Trade-off between freshness and complexity.

**What you can do with this:** Understand how document pipelines work for RAG. Know when to use batch vs incremental vs stream.

**When this matters:** Building or maintaining RAG indexing pipelines, or scaling document ingestion.

---

## Summary

Phase 5 covers: NLP pipelines (preprocessing, intent, entities); AI cookbook patterns (heuristic search, active learning, serving); API architecture (contracts, rate limiting, versioning); and data engineering (ETL, incremental indexing, batch vs stream).

Use these guides when you need deeper understanding in a specific area. They're optional – the core workshop is Phases 1–4.
