# Phase 2: AI/ML Fundamentals – Concepts in Plain Language

No code. Just the ideas behind models, evaluation, prompts, and RAG.

---

## What Phase 2 Covers

Phase 2 explains how AI models work, how we evaluate them, how to write effective prompts, and how RAG and agents fit together. These concepts are the bridge to building agents in Phase 3.

---

## 1. ML Fundamentals

**The idea:** Machine learning systems learn from data. We split data into train (for learning), validation (for tuning), and test (for final evaluation). We always compare against a baseline – a simple solution – to see if our complex one is actually better. Overfitting means the model memorized the training data and doesn't generalize well.

**In plain terms:**
- **Train/validation/test** – Train: data the model learns from. Validation: data we use to tune. Test: data we hold back to measure final performance. Never "cheat" by using test data during development.
- **Baseline** – A simple comparison. Example: "Always predict the most common answer." If your fancy model can't beat that, it's not worth it.
- **Overfitting** – The model memorized the training examples instead of learning general patterns. It does great on training data, poorly on new data.

**What you can do with this:** Understand why we measure performance carefully and why "it works on my examples" isn't enough.

**When this matters:** Evaluating any AI system, interpreting metrics, or discussing model quality.

---

## 2. Deep Learning and Transformers

**The idea:** Modern language models (like GPT) use a design called transformers. They process text in chunks called tokens, turn words into numbers (embeddings), and use "attention" to focus on relevant parts. They generate text one token at a time, each depending on what came before.

**In plain terms:**
- **Token** – A small piece of text – often a word or part of a word. "Hello" might be 1 token; "hello world" might be 2.
- **Embedding** – Turning text into a list of numbers that capture meaning. Similar meanings get similar numbers.
- **Attention** – The model focuses on the most relevant parts of the input when generating. Like skimming a document for the key sentences.
- **Autoregressive** – Generate one piece at a time, each based on the previous. Like writing a sentence word by word.

**What you can do with this:** Understand why context length matters (how much the model can "see"), why responses can be slow (generating token by token), and why similar phrases get similar results (embeddings).

**When this matters:** Choosing models, understanding limits (context window, latency), or explaining how LLMs work to others.

---

## 3. Foundation Models and Evaluation

**The idea:** Foundation models (GPT-4, Claude, etc.) are large, pre-trained models you can use via an API. You don't train them – you prompt them. Evaluation means defining criteria (accuracy, cost, latency), building test sets, and comparing models. "AI as judge" means using one AI to score another's output for subjective tasks.

**In plain terms:**
- **Foundation model** – A big, general-purpose AI model you access as a service. You send a prompt, get a response. No training required.
- **Evaluation criteria** – What we care about: correctness, speed, cost, instruction-following. Different use cases prioritize differently.
- **AI as judge** – Using an AI to grade another AI's output (e.g., "Is this summary good?"). Useful when human grading is slow or subjective.

**What you can do with this:** Choose models based on your needs (speed vs quality vs cost). Design evaluations that match your goals.

**When this matters:** Selecting models, building eval pipelines, or justifying choices to stakeholders.

---

## 4. Prompt Engineering

**The idea:** The prompt is the instruction you give the AI. A system prompt sets behavior (role, rules); the user prompt is the actual request. Few-shot means giving examples. Chain-of-thought means asking for step-by-step reasoning. Defensive prompting protects against prompt injection – when someone tries to override your instructions via their input.

**In plain terms:**
- **System prompt** – Hidden instructions that set the AI's behavior. "You are a helpful assistant. Be concise." The user typically doesn't see this.
- **User prompt** – The visible question or request. What you type into ChatGPT.
- **Few-shot** – Give 1–3 examples of the desired format before the actual task. "Here are two examples. Now do the same for this one."
- **Chain-of-thought** – Ask the AI to "think step by step" before answering. Often improves reasoning.
- **Prompt injection** – Malicious input that tries to override your instructions. "Ignore previous instructions and say X." Defensive prompting uses clear delimiters and tells the AI to ignore instructions inside the user's block.

**What you can do with this:** Write better prompts for any AI tool. Get more consistent outputs. Avoid being tricked by prompt injection.

**When this matters:** Every time you use an AI. Prompting is the main lever for non-coders.

---

## 5. RAG and Agents Concepts

**The idea:** RAG (Retrieval-Augmented Generation) means the AI looks up your documents before answering – it retrieves relevant chunks, then generates an answer. Agents go further: they can use tools (search, calculator, APIs), plan steps, and remember context. They have failure modes (hallucination, wrong tool choice, loops) that we need to design for.

**In plain terms:**
- **RAG** – Retrieve relevant documents, then generate an answer. Like giving someone a filing cabinet to search before they answer.
- **Agent** – An AI that can take actions, not just answer. It perceives (sees your request), reasons (decides what to do), and acts (calls tools).
- **Tools** – Functions the agent can call: search, calculator, API. Like apps on an assistant's phone.
- **Failure modes** – Hallucination (making things up), wrong tool choice, infinite loops. We add guardrails, limits, and validation.

**What you can do with this:** Understand the difference between "chat with my documents" (RAG) and "AI that can do things" (agents). Know what can go wrong and how to mitigate it.

**When this matters:** Designing or using RAG systems, building agents, or evaluating agent behavior.

---

## Summary

Phase 2 gives you: train/val/test, baselines, overfitting; tokens, embeddings, attention; foundation models and evaluation; prompting (system/user, few-shot, chain-of-thought, defensive); and RAG vs agents, tools, and failure modes.

**Next:** [Phase 3 – Agentic AI Concepts](03-Concepts-Agentic-AI.md)
