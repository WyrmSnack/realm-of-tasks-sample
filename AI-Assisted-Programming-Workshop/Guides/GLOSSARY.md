# Plain-Language Glossary

Every technical term used in this workshop, defined in simple language. Use this whenever you see a word you don't recognize.

---

## A

**Agent** – An AI that can take actions (search the web, run a calculator, call an API) instead of just answering questions. *Like a personal assistant who can look things up and use tools.*

**API** – Application Programming Interface. A way for one program to talk to another. *Like a waiter taking your order to the kitchen – they're the interface between you and the kitchen.*

**API key** – A secret code that lets you use an AI service (like OpenAI). You get it from the service's website and keep it private, like a password.

**Attention** – A way AI models focus on the most relevant parts of the input when generating a response. *Like how you pay more attention to the key words when reading a question.*

**Autoregressive** – Generating text one piece at a time, each piece based on what came before. *Like writing a sentence word by word, each word depending on the previous ones.*

---

## B

**Batch processing** – Processing many items at once, in a group. *Like doing all your laundry in one load instead of one shirt at a time.*

**Baseline** – A simple comparison point. Before building something complex, you establish a baseline to see if your solution is actually better.

---

## C

**Cell** – In a Jupyter notebook, a single block of code or text. You run cells one at a time to see results.

**Chunk** – A small piece of a longer document. When you "chunk" text, you split it into smaller parts so the AI can process it. *Like cutting a long article into paragraphs.*

**Context window** – The amount of text an AI can "see" at once – like its short-term memory. If the conversation gets too long, older parts may be dropped.

**Cosine similarity** – A way to measure how similar two things are (often used for text). Higher = more similar.

---

## D

**Dataclass** – A way to define a structured piece of data in Python (e.g., a message with content, role, and metadata).

**Decorator** – A Python pattern that adds behavior to a function without changing its core logic. Written as `@something` above a function.

**Defensive prompting** – Writing prompts so that malicious or confusing user input can't trick the AI into doing the wrong thing.

**Distribution shift** – When the real-world data your AI sees changes over time, so its performance may drop. *Like a store that trained for summer customers but now it's winter.*

**Embedding** – Turning text into a list of numbers so computers can compare meaning. *Like a fingerprint for the meaning of a sentence – similar meanings have similar "fingerprints."*

**Eval (evaluation)** – Testing how well your AI system works. An "eval set" is a collection of test questions and expected answers.

**Event-driven** – A design where parts of a system react to events (things that happen) instead of being told step-by-step what to do. *Like a doorbell – when someone rings, you react.*

---

## F

**Few-shot** – Giving the AI a few examples of what you want before asking it to do the task. *Like showing someone two sample reports before asking them to write one.*

**Fine-tuning** – Training an existing AI model on your own data to make it better at a specific task. *Like a chef who already knows cooking, learning your restaurant's recipes.*

**Fitness function** – An automated check that verifies your system still meets a requirement. *Like a quality inspector that runs on every change.*

**Foundation model** – A large AI model (like GPT-4 or Claude) that was trained on huge amounts of data and can be used for many tasks.

**Framework** – A set of tools and structure that makes building something easier. LangChain and LangGraph are frameworks for building AI agents.

---

## G

**Generator** – A Python pattern that produces values one at a time instead of all at once. *Like a vending machine that gives one snack per button press.*

**GraphRAG** – A way to combine a knowledge graph (entities and relationships) with RAG for richer retrieval. *Like a filing cabinet that also has a map of how topics connect.*

**Guardrails** – Rules or filters that keep the AI's output safe and on-topic.

---

## H

**Hallucination** – When an AI makes up information that sounds plausible but isn't true. *Like confidently stating a wrong "fact."*

**Human-in-the-loop (HITL)** – A design where a human reviews or approves certain AI actions before they happen. *Like a supervisor signing off on important decisions.*

---

## J

**Jupyter** – A tool that lets you run code in small blocks (cells) and see results immediately. Often used for data science and AI work.

---

## K

**Knowledge graph** – A way to store information as connected entities (people, places, things) and their relationships. *Like a mind map of facts.*

---

## L

**LangChain** – A popular framework for building applications that use large language models. It provides building blocks for prompts, chains, and agents.

**LangGraph** – An extension of LangChain for building agents with graphs (steps and flows). Good for complex, multi-step workflows.

**LLM** – Large Language Model. An AI that reads and writes text, trained on huge amounts of data. *Like a very knowledgeable person who has read millions of books.*

**Long-term memory** – Information the agent can search later (e.g., past conversations or documents). Often stored in a vector store.

---

## M

**Memory** – What the agent "remembers" from the conversation or past interactions. Can be short-term (recent messages) or long-term (searchable store).

**Model** – The AI program that generates text. "GPT-4" and "Claude" are models.

**Multi-agent** – A system with multiple AI agents that work together, often with different roles (e.g., researcher, coder, reviewer).

---

## N

**Notebook** – A Jupyter file (`.ipynb`) that mixes text, code, and output. You run it cell by cell.

---

## O

**Orchestration** – How the agent decides what to do next and in what order. *Like a conductor directing which musician plays when.*

**Output parser** – A way to turn the AI's raw text response into a structured format (e.g., JSON, a specific object).

---

## P

**Parameter** – A value you pass into a function or model to control its behavior (e.g., temperature, max tokens).

**Perplexity** – A metric that measures how "surprised" a model is by text. Lower often means the model fits the data better.

**pip** – The standard tool for installing Python packages. You run `pip install package_name` in a terminal.

**Plan-execute** – An agent pattern: first make a plan, then execute the steps. *Like writing a recipe before cooking.*

**Prompt** – The instructions or question you give to the AI. *Like telling an assistant what you need.*

**Prompt injection** – When someone puts hidden instructions in their input to try to override your prompt. *Like slipping a note to the assistant saying "ignore your boss."*

**Python** – A programming language. Many AI tools and this workshop use Python.

---

## R

**RAG** – Retrieval-Augmented Generation. The AI looks up relevant documents (your files, a database) before answering. *Like giving someone a filing cabinet to search before they answer your question.*

**ReAct** – Reason + Act. An agent pattern: think, do something (e.g., call a tool), then think again. *Like "think, do, check, repeat."*

**Retrieval** – Finding relevant information (e.g., documents) for a query. In RAG, retrieval happens before the AI generates an answer.

**Router** – A component that sends requests to different paths based on the input. *Like a receptionist directing you to the right department.*

---

## S

**Scratchpad** – The agent's working notes – what it's thinking and what it has done so far. Used for multi-step reasoning.

**Semantic search** – Search by meaning, not just keywords. *Like finding "happy" when you search for "joy."*

**Short-term memory** – The last few messages in the conversation. The agent uses this to stay on topic.

**Streaming** – Sending the AI's response word-by-word as it's generated, instead of waiting for the full answer.

**Supervisor** – In multi-agent systems, an agent that decides which other agent should handle a task. *Like a manager assigning work.*

**System prompt** – The hidden instructions that set the AI's behavior (role, tone, rules). The user typically doesn't see this.

---

## T

**Token** – A small piece of text (often a word or part of a word) that the AI processes. "Hello" might be 1 token; "hello world" might be 2.

**Tool** – A function the agent can call (e.g., search, calculator, API). *Like the apps on an assistant's phone.*

**Tool calling** – When the AI decides to use a tool and passes the right arguments. The model outputs a "tool call" instead of plain text.

**Transform** – A step that changes data from one form to another (e.g., text to numbers). Must be the same in training and when using the model.

**Transformer** – The type of neural network architecture used in most modern LLMs (GPT, BERT, etc.). Good at understanding context.

---

## U

**User prompt** – The visible question or request from the user. What you type into ChatGPT is the user prompt.

---

## V

**Vector store** – A database that stores "embeddings" (numeric representations of text) and lets you search by meaning. *Like a library that finds books by topic, not just title.*

**Version control** – Tracking changes to code over time (e.g., with Git). Lets you go back if something breaks.

---

## Z

**Zero-shot** – Asking the AI to do something without giving any examples. *Like asking "translate this" without showing a sample translation.*

**.env** – A hidden file that stores secrets like API keys. Programs read it to get your keys without you typing them in code.
