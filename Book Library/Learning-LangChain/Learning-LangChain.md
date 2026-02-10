# Learning LangChain

## Synopsis

Learning LangChain: Building AI and LLM Applications with LangChain and LangGraph by Mayo Oshin and Nuno Campos is a practical guide to building applications with large language models using the LangChain framework. The book covers LLM fundamentals, Retrieval-Augmented Generation (RAG) for indexing and querying data, LangGraph for building stateful applications with memory, cognitive architectures, agent development, deployment strategies, and testing/evaluation techniques. It provides hands-on examples for building chatbots, RAG systems, and multi-agent applications, making it accessible for developers who want to leverage LLMs in their applications.

## Table of Contents

**Preface**  ix

**1. LLM Fundamentals with LangChain**  1
- Getting Set Up with LangChain  3
- Using LLMs in LangChain  4
- Making LLM Prompts Reusable  7
- Getting Specific Formats out of LLMs  13
  - JSON Output  14
  - Other Machine-Readable Formats with Output Parsers  15
- Assembling the Many Pieces of an LLM Application  16
  - Using the Runnable Interface  16
  - Imperative Composition  18
  - Declarative Composition  20
- Summary  22

**2. RAG Part I: Indexing Your Data**  23
- The Goal: Picking Relevant Context for LLMs  24
- Embeddings: Converting Text to Numbers  25
  - Embeddings Before LLMs  25
  - LLM-Based Embeddings  27
  - Semantic Embeddings Explained  27
- Converting Your Documents into Text  30
- Splitting Your Text into Chunks  32
- Generating Text Embeddings  36
- Storing Embeddings in a Vector Store  39
  - Getting Set Up with PGVector  40
  - Working with Vector Stores  41
- Tracking Changes to Your Documents  44
- Indexing Optimization  48
  - MultiVectorRetriever  49
  - RAPTOR: Recursive Abstractive Processing for Tree-Organized Retrieval  53
  - ColBERT: Optimizing Embeddings  54
- Summary  56

**3. RAG Part II: Chatting with Your Data**  57
- Introducing Retrieval-Augmented Generation  57
- Retrieving Relevant Documents  59
- Generating LLM Predictions Using Relevant Documents  63
- Query Transformation  68
  - Rewrite-Retrieve-Read  68
  - Multi-Query Retrieval  71
  - RAG-Fusion  74
  - Hypothetical Document Embeddings  78
- Query Routing  81
  - Logical Routing  81
  - Semantic Routing  84
- Query Construction  87
  - Text-to-Metadata Filter  87
  - Text-to-SQL  90
- Summary  92

**4. Using LangGraph to Add Memory to Your Chatbot**  95
- Building a Chatbot Memory System  96
- Introducing LangGraph  98
- Creating a StateGraph  101
- Adding Memory to StateGraph  105
- Modifying Chat History  107
  - Trimming Messages  107
  - Filtering Messages  107
  - Merging Consecutive Messages  110
- Summary  112

**5. Cognitive Architectures with LangGraph**  114
- Architecture #1: LLM Call  115
- Architecture #2: Chain  118
- Architecture #3: Router  121
- Summary  125

**6. Agent Architecture**  133
- The Plan-Do Loop  135
- Building a LangGraph Agent  136
- Always Calling a Tool First  139
- Dealing with Many Tools  148
- Summary  153

**7. Agents II**  155
- Reflection  155
- Subgraphs in LangGraph  161
  - Calling a Subgraph Directly  162
  - Calling a Subgraph with a Function  164
- Multi-Agent Architectures  165
  - Supervisor Architecture  167
- Summary  170

**8. Patterns to Make the Most of LLMs**  171
- Structured Output  173
- Intermediate Output  176
- Streaming LLM Output Token-by-Token  178
- Human-in-the-Loop Modalities  179
- Multitasking LLMs  186
- Summary  189

**9. Deployment: Launching Your AI Application into Production**  191
- Prerequisites  191
  - Install Dependencies  192
  - Large Language Model  192
  - Vector Store  193
  - Backend API  197
- Create a LangSmith Account  199
- Understanding the LangGraph Platform API  200
  - Data Models  201
  - Features  202
- Deploying Your AI Application on LangGraph Platform  204
  - Create a LangGraph API Config  204
  - Test Your LangGraph App Locally  205
  - Deploy from the LangSmith UI  207
  - Launch LangGraph Studio  210
- Security  213
- Summary  214

**10. Testing: Evaluation, Monitoring, and Continuous Improvement**  215
- Testing Techniques Across the LLM App Development Cycle  216
- The Design Stage: Self-Corrective RAG  217
- The Preproduction Stage  224
  - Creating Datasets  224
  - Defining Your Evaluation Criteria  228
  - Regression Testing  234
  - Evaluating an Agent's End-to-End Performance  235
- Production  247
  - Tracing  247
  - Collect Feedback in Production  248
  - Classification and Tagging  249
  - Monitoring and Fixing Errors  249
- Summary  250

**11. Building with LLMs**  251
- Interactive Chatbots  252
- Collaborative Editing with LLMs  254
- Ambient Computing  255
- Summary  257

**Index**  259
