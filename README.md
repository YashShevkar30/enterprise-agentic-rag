# Enterprise Agentic RAG Platform

An enterprise platform for uploading complex documents (PDFs), parsing them via async background workers, generating vector embeddings, and querying them using an autonomous AI agent built with LangGraph.

## Tech Stack
* **Backend:** Python 3.11+, Django 5, DRF, PostgreSQL (pgvector)
* **Async Workers:** Redis, RQ
* **AI/ML:** LangChain, LangGraph, sentence-transformers, OpenAI API, RAGAS
* **Frontend:** React 19, TypeScript, Vite, TanStack Query, Plotly
* **Infra/Testing:** Docker, Docker Compose, pytest, moto
