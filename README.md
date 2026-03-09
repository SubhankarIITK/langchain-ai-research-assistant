# AI Research Assistant using LangChain (RAG + Agents)

## Overview

This project implements an **AI-powered Research Assistant** capable of answering questions about research papers using **Retrieval-Augmented Generation (RAG)** and **tool-calling agents**.

The system allows a user to upload a research paper (PDF) and ask natural language questions about it. The assistant retrieves the most relevant parts of the document using semantic search and generates an answer using a large language model.

If the document does not contain the required information, the agent automatically uses **web search** to find relevant information.

This project demonstrates how modern AI assistants are built by combining:

* Large Language Models (LLMs)
* Vector databases
* Semantic search
* Agent reasoning
* Tool calling

The architecture closely resembles systems used in production AI assistants and research copilots.

---

# Features

### Document Question Answering

Users can ask questions about uploaded research papers and receive contextual answers generated from the document.

Example:

```
User: What is Masked Language Modeling in BERT?
```

The assistant retrieves the relevant section from the paper and generates an explanation.

---

### Retrieval-Augmented Generation (RAG)

Instead of relying only on the LLM’s internal knowledge, the system:

1. Retrieves relevant document chunks.
2. Injects them into the prompt.
3. Generates answers grounded in the document.

This significantly reduces hallucinations.

---

### Agent-Based Tool Use

The assistant uses an **agent architecture** that decides which tool to use based on the user’s query.

Available tools:

* Document QA Tool (RAG pipeline)
* Web Search Tool

Example reasoning:

```
User Question
       ↓
Agent Reasoning
       ↓
Use Document_QA Tool
       ↓
Answer generated from paper
```

If the document lacks the answer:

```
Agent
 ↓
Web Search Tool
 ↓
Answer generated using internet information
```

---

### Semantic Search

The system uses **vector embeddings** to perform semantic retrieval.

Text chunks from the document are embedded into vector space, allowing the system to find relevant information even when the wording differs from the query.

Example:

```
Query: mathematical objective of BERT
```

Relevant chunk retrieved:

```
Masked Language Modeling objective
```

---

### Modular Architecture

The project follows a modular architecture to keep the codebase clean and maintainable.

Each major component is implemented in its own module.

---

# Project Architecture

```
User Question
      │
      ▼
Agent (LangChain)
      │
      ├── Document_QA Tool
      │       │
      │       ▼
      │    Retriever
      │       │
      │       ▼
      │    Vector Database
      │       │
      │       ▼
      │    Retrieved Context
      │       │
      │       ▼
      │    LLM Response
      │
      └── Web Search Tool
              │
              ▼
           Internet
```

---

# Project Structure

```
langchain-ai-research-assistant
│
├── agents
│   └── research_agent.py
│
├── chains
│   └── rag_chain.py
│
├── rag
│   ├── loaders.py
│   ├── splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   └── retriever.py
│
├── prompts
│   ├── qa_prompt.py
│   └── structured_prompt.py
│
├── parsers
│   └── output_parser.py
│
├── tools
│   └── search_tool.py
│
├── data
│   └── sample.pdf
│
├── app.py
├── requirements.txt
└── README.md
```

---

# How the System Works

## Step 1: Document Loading

The system loads a research paper using a document loader.

```
PDF → LangChain Document Objects
```

---

## Step 2: Text Chunking

Large documents are split into smaller chunks.

This improves retrieval accuracy.

Example chunk:

```
Chunk 1: Introduction
Chunk 2: Transformer Architecture
Chunk 3: Experiments
```

---

## Step 3: Embedding Generation

Each chunk is converted into a vector representation using a sentence transformer model.

```
text → embedding vector
```

Example vector:

```
[0.23, -0.81, 0.54, ...]
```

---

## Step 4: Vector Database

The embeddings are stored in a vector database.

This allows efficient similarity search.

---

## Step 5: Retrieval

When a user asks a question, the system finds the most similar chunks using semantic similarity.

```
User Question
       ↓
Vector Similarity Search
       ↓
Top-k relevant chunks
```

---

## Step 6: Response Generation

The retrieved chunks are inserted into the LLM prompt.

The LLM then generates the final answer.

---

# Technologies Used

### Core AI Stack

* Python
* LangChain
* Retrieval-Augmented Generation (RAG)

### Machine Learning Models

* Sentence Transformers
* HuggingFace Embeddings

### Vector Database

* ChromaDB

### LLM

* Groq LLM API

### Tools

* DuckDuckGo Web Search

---

# Installation

Clone the repository:

```
git clone https://github.com/yourusername/langchain-ai-research-assistant.git
```

Navigate to the project folder:

```
cd langchain-ai-research-assistant
```

Install dependencies:

```
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file:

```
GROQ_API_KEY=your_api_key
USER_AGENT=research-assistant
```

---

# Running the Project

Start the assistant:

```
python app.py
```

You will see:

```
AI Research Assistant Started
Ask a research question:
```

Example queries:

```
Summarize the BERT paper
Explain masked language modeling
What are the contributions of the transformer architecture?
```

---

# Example Use Cases

### Research Paper Exploration

Upload a research paper and ask questions about it.

Example:

```
Explain the mathematical formulation of BERT
```

---

### Technical Summarization

Generate summaries of long research papers.

Example:

```
Summarize the main contributions of the paper
```

---

### Concept Explanation

Ask the assistant to explain complex AI concepts.

Example:

```
What is self-attention?
```

---

# Future Improvements

Potential upgrades for the system:

* Streamlit web interface
* Multi-document research assistant
* Persistent vector database
* Memory for conversation history
* Citation generation
* Evaluation metrics for RAG quality

---

# Learning Outcomes

This project demonstrates practical implementation of:

* Retrieval-Augmented Generation
* Semantic search
* Vector databases
* AI agents
* Tool-calling architectures

These techniques are widely used in modern AI assistants.

---

# License

MIT License

---

# Author

Developed by **Subhankar Sutradhar**

IIT Kanpur
Civil Engineering

Interested in AI, Machine Learning, and Intelligent Systems.
