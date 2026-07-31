# Enterprise Intelligence Agent - ( AI Agent )

An enterprise-grade AI backend built with **FastAPI**, **LangGraph**, and **Hybrid Retrieval-Augmented Generation (Hybrid RAG)**. The system intelligently routes user requests to the appropriate execution engine—Knowledge Retrieval, SQL Database, or Calculator—and produces grounded, validated, and cited responses.

The project is designed using a modular architecture where every major component is independently replaceable, making it suitable for enterprise deployments and large-scale AI systems.

---

# Table of Contents

* Overview
* Features
* System Architecture
* End-to-End Workflow
* LangGraph Workflow
* Hybrid RAG Workflow
* Document Indexing Workflow
* Project Structure
* Technology Stack
* Installation
* Environment Variables
* Running the Application

---

# Overview

EIA — Enterprise Intelligence Agent provides a unified interface for answering enterprise questions using multiple information sources.

Depending on the incoming request, the system automatically selects one of three execution paths:

* Hybrid RAG for enterprise documents
* Read-only SQL database querying
* Secure mathematical calculations

Instead of relying on a single LLM prompt, the application orchestrates multiple independent components using **LangGraph**, ensuring predictable execution, modularity, and maintainability.

The project focuses on:

* Grounded responses
* Citation generation
* Confidence scoring
* Safe SQL execution
* Hybrid retrieval
* Enterprise-ready architecture

---

# Features

## AI Agent

* LangGraph-based workflow orchestration
* Planner-driven tool routing
* Multi-tool execution
* Modular node architecture
* State-based execution

## Hybrid RAG

* Dense vector retrieval
* BM25 keyword retrieval
* Hybrid score merging
* Cross-Encoder reranking
* Source citations
* Metadata-aware retrieval

## SQL Engine

* Read-only database access
* Automatic SQL generation
* Query validation
* Safe execution
* SQLAlchemy integration

## Calculator

* Secure AST-based expression evaluation
* Natural language expression extraction
* No usage of `eval()` or `exec()`

## Response Engine

* Context construction
* LLM answer generation
* Citation generation
* Confidence scoring
* Response validation

---

# System Architecture

```text
                           Client
                              │
                              │ HTTP
                              ▼
                     FastAPI REST API
                              │
                              ▼
                  Dependency Injection Layer
                              │
                              ▼
                  Enterprise LangGraph Agent
                              │
                    Planner / Router Node
                              │
         ┌────────────────────┼────────────────────┐
         ▼                    ▼                    ▼
  Knowledge Tool         SQL Tool          Calculator Tool
         │                    │                    │
         ▼                    ▼                    ▼
 Enterprise Retriever     SQL Database      Safe AST Evaluator
         │
         ▼
 ┌─────────────────────────────────────────────┐
 │ Hybrid Retrieval Engine                     │
 │                                             │
 │  Dense Search (Qdrant)                      │
 │  BM25 Search                                │
 │  Hybrid Merge                               │
 │  Cross Encoder Reranker                     │
 └─────────────────────────────────────────────┘
                     │
                     ▼
               Response Engine
                     │
     ┌───────────────────────────────────┐
     │ Context Builder                   │
     │ Response Generator                │
     │ Citation Builder                  │
     │ Confidence Scorer                 │
     │ Response Validator                │
     └───────────────────────────────────┘
                     │
                     ▼
               JSON API Response
```

---

# End-to-End Workflow

```text
User Request
      │
      ▼
POST /chat
      │
      ▼
Planner Node
      │
      ├──────────────► Knowledge Tool
      │                    │
      │                    ▼
      │             Hybrid Retrieval
      │
      ├──────────────► SQL Tool
      │                    │
      │                    ▼
      │              SQL Execution
      │
      └──────────────► Calculator
                           │
                           ▼
                    Mathematical Result
                           │
                           ▼
                   Response Construction
                           │
                           ▼
                  Citation Generation
                           │
                           ▼
                 Confidence Calculation
                           │
                           ▼
                  Response Validation
                           │
                           ▼
                    HTTP JSON Response
```

---

# LangGraph Workflow

The application is orchestrated using a directed execution graph.

```text
START
  │
  ▼
Planner
  │
  ├────────► Knowledge Node
  │
  ├────────► SQL Node
  │
  └────────► Calculator Node
               │
               ▼
          Response Node
               │
               ▼
        Validation Node
               │
               ▼
              END
```

Each node has a single responsibility.

| Node       | Responsibility                     |
| ---------- | ---------------------------------- |
| Planner    | Select execution tool              |
| Knowledge  | Hybrid document retrieval          |
| SQL        | Generate and execute read-only SQL |
| Calculator | Evaluate mathematical expressions  |
| Response   | Build context and generate answer  |
| Validation | Validate final response            |

---

# Hybrid RAG Workflow

The retrieval engine combines semantic search with keyword search.

```text
Question
   │
   ▼
Embedding Generation
   │
   ├────────────► Dense Retrieval (Qdrant)
   │
   └────────────► BM25 Retrieval
                     │
                     ▼
               Hybrid Merge
                     │
                     ▼
          Cross Encoder Reranker
                     │
                     ▼
               Top-k Chunks
                     │
                     ▼
             Context Builder
```

This hybrid approach improves retrieval quality by combining semantic similarity with exact keyword matching.

---

# Document Indexing Workflow

Documents are processed before becoming searchable.

```text
Documents
    │
    ▼
Document Loader
    │
    ▼
Document Cleaner
    │
    ▼
Metadata Builder
    │
    ▼
Chunk Splitter
    │
    ▼
Embedding Generation
    │
    ▼
Qdrant Vector Store
    │
    ▼
BM25 Corpus Snapshot
```

Supported document formats include:

* PDF
* DOCX
* TXT
* Markdown
* CSV
* HTML

---

# Project Structure

```text
app/
│
├── agent/
│   ├── graph.py
│   ├── nodes.py
│   └── state.py
│
├── api/
│   ├── router.py
│   ├── schemas.py
│   └── dependencies.py
│
├── core/
│   └── config.py
│
├── llm/
│   ├── base.py
│   ├── factory.py
│   └── openai_client.py
│
├── planner/
│
├── prompts/
│
├── rag/
│   ├── ingestion/
│   ├── indexing/
│   └── retrieval/
│
├── response/
│
├── services/
│
├── tools/
│
└── main.py

tests/
scripts/
requirements.txt
README.md
```

---

# Technology Stack

| Layer           | Technology             |
| --------------- | ---------------------- |
| API             | FastAPI                |
| AI Workflow     | LangGraph              |
| LLM             | OpenAI                 |
| Embeddings      | BAAI/bge-m3            |
| Reranker        | BAAI/bge-reranker-base |
| Vector Database | Qdrant                 |
| Keyword Search  | BM25                   |
| ORM             | SQLAlchemy             |
| Validation      | Pydantic               |
| Testing         | Pytest                 |
| Language        | Python 3.12            |

---

# Installation

Clone the repository.

```bash
git clone <repository-url>

cd enterprise-ai-agent
```

Create a virtual environment.

```bash
python -m venv .venv
```

Activate the environment.

Linux/macOS

```bash
source .venv/bin/activate
```

Windows

```powershell
.venv\Scripts\activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file.

```env
OPENAI_API_KEY=

OPENAI_MODEL=gpt-4o-mini

QDRANT_URL=http://localhost:6333

QDRANT_COLLECTION=enterprise_knowledge

DATABASE_URL=sqlite:///enterprise.db

EMBEDDING_MODEL=BAAI/bge-m3

RERANKER_MODEL=BAAI/bge-reranker-base
```

---

# Running the Application

Start the FastAPI server.

```bash
uvicorn app.main:app --reload
```

Once started, the API is available at:

```text
http://localhost:8000
```

Available endpoints:

| Method | Endpoint | Description           |
| ------ | -------- | --------------------- |
| GET    | /health  | Health check          |
| POST   | /chat    | Chat endpoint         |
| GET    | /docs    | Swagger documentation |

# API Usage

## Health Check

Verify that the service is running.

```http
GET /health
```

### Response

```json
{
  "status": "ok"
}
```

---

## Chat Endpoint

Submit a question to the EIA — Enterprise Intelligence Agent.

```http
POST /chat
```

### Request

```json
{
  "question": "What is the employee leave policy?"
}
```

### Example Response

```json
{
  "answer": "Employees are entitled to 20 annual leave days.",
  "sources": [
    {
      "document": "HR_Policy.pdf",
      "page": 12,
      "section": "Leave Policy"
    }
  ],
  "confidence": 0.96
}
```

---

# Document Indexing

Before documents become searchable they must be indexed.

Run the indexing script:

```bash
python scripts/index_documents.py ./documents
```

The indexing pipeline performs the following operations:

```text
Load Documents
      │
      ▼
Clean Text
      │
      ▼
Extract Metadata
      │
      ▼
Chunk Documents
      │
      ▼
Generate Embeddings
      │
      ▼
Store Vectors in Qdrant
      │
      ▼
Create BM25 Snapshot
```

Indexed chunks are stored in:

* Qdrant Vector Database
* BM25 Corpus Snapshot

Both are used together during retrieval.

---

# Retrieval Pipeline

Every knowledge request follows the same retrieval pipeline.

```text
User Question
      │
      ▼
Embedding Generation
      │
      ├────────────► Dense Search
      │
      └────────────► BM25 Search
                          │
                          ▼
                 Hybrid Score Merge
                          │
                          ▼
             Cross Encoder Reranking
                          │
                          ▼
                  Top-k Relevant Chunks
                          │
                          ▼
                  Context Construction
```

This approach combines semantic understanding with exact keyword matching to improve retrieval accuracy.

---

# Response Generation Pipeline

After retrieval, the response engine constructs the final answer.

```text
Retrieved Context
        │
        ▼
Context Builder
        │
        ▼
LLM Response Generator
        │
        ▼
Citation Builder
        │
        ▼
Confidence Scorer
        │
        ▼
Response Validator
        │
        ▼
Final JSON Response
```

Every response contains:

* Answer
* Sources
* Confidence Score

---

# Configuration

All application configuration is centralized in `app/core/config.py`.

Configuration categories include:

* LLM Provider
* OpenAI Model
* Embedding Model
* Reranker Model
* Qdrant Connection
* SQL Database
* Chunk Size
* Chunk Overlap
* Retrieval Parameters

Using a centralized configuration layer simplifies deployment across multiple environments.

---

# Testing

Run the complete test suite.

```bash
pytest
```

Run a specific module.

```bash
pytest tests/agent
```

Run a single file.

```bash
pytest tests/tools/test_calculator.py
```

Generate coverage.

```bash
pytest --cov=app
```

---

# Security

The project includes multiple safeguards for production deployments.

## SQL Safety

* Only `SELECT` statements are executed.
* Destructive SQL operations are rejected.
* Queries are validated before execution.

Rejected statements include:

* INSERT
* UPDATE
* DELETE
* DROP
* ALTER
* TRUNCATE

---

## Calculator Safety

The calculator does **not** use:

* `eval()`
* `exec()`

Instead, it evaluates expressions through Python's Abstract Syntax Tree (AST), preventing arbitrary code execution.

---

## Response Validation

Every generated response is validated using Pydantic before being returned to the client.

Validation includes:

* Answer
* Sources
* Confidence Score

---

## Grounded Generation

The language model is instructed to:

* Answer only from retrieved context
* Avoid hallucinations
* Return "Information not found" when evidence is unavailable
* Include citations whenever possible

---

# Performance Optimizations

Several optimizations improve throughput and reduce latency.

## Lazy Loading

Large ML models are initialized only when first required.

---

## Dependency Caching

Frequently used components are cached using `lru_cache()`.

Examples include:

* Embedding model
* Vector store
* Reranker
* SQL engine
* LLM client

---

## Hybrid Retrieval

Combining semantic retrieval with keyword search significantly improves recall compared to either approach alone.

---

## Cross Encoder Reranking

Retrieved candidates are reranked before context generation, improving answer quality by prioritizing the most relevant chunks.

---

# Design Decisions

## LangGraph

Chosen for deterministic workflow orchestration and explicit execution graphs.

---

## Hybrid Retrieval

Combines:

* Dense vector search
* BM25 keyword retrieval

This improves retrieval quality across both semantic and lexical queries.

---

## Modular Architecture

Every subsystem is independently replaceable.

Examples include:

* LLM Provider
* Embedding Model
* Reranker
* Vector Database
* SQL Database

No component is tightly coupled to another.

---

## Dependency Injection

The API layer does not instantiate services directly.

All dependencies are provided through a centralized dependency injection layer, improving maintainability and testability.

---

# Future Roadmap

Planned improvements include:

* Multi-turn conversation memory
* Streaming responses
* Authentication and authorization
* Role-based document access
* Multi-agent workflows
* Async retrieval pipeline
* Redis caching
* Kubernetes deployment
* Docker Compose support
* Observability with Prometheus and Grafana
* OpenTelemetry tracing
* Multi-LLM provider support
* Evaluation framework
* Automatic document ingestion
* Continuous indexing
* Agent analytics dashboard

---

# Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

Please ensure all tests pass before submitting changes.

---

# License

This project is licensed under the MIT License.

See the `LICENSE` file for complete license information.

---

# Acknowledgements

This project is built using the following open-source technologies:

* FastAPI
* LangGraph
* OpenAI
* LangChain
* Qdrant
* SQLAlchemy
* Pydantic
* Hugging Face Transformers
* Sentence Transformers
* BM25
* Pytest

Each project contributes to the architecture and capabilities of this EIA — Enterprise Intelligence Agent.
