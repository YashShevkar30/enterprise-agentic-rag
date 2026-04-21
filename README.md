<h1 align="center">🧠 Enterprise Agentic RAG Platform</h1>

<p align="center">
  <em>An end-to-end enterprise platform for intelligent document processing, vector search, and autonomous AI-powered question answering.</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Django-5.0-092E20?style=for-the-badge&logo=django&logoColor=white" />
  <img src="https://img.shields.io/badge/React-19-61DAFB?style=for-the-badge&logo=react&logoColor=black" />
  <img src="https://img.shields.io/badge/TypeScript-5.0-3178C6?style=for-the-badge&logo=typescript&logoColor=white" />
  <img src="https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white" />
  <img src="https://img.shields.io/badge/LangGraph-Agent-FF6F00?style=for-the-badge&logo=chainlink&logoColor=white" />
</p>

---

## 📋 Overview

Enterprise Agentic RAG is a production-grade platform that enables organizations to upload complex documents (PDFs), automatically parse and chunk them via asynchronous background workers, generate vector embeddings, and query them using an **autonomous AI agent** built with **LangGraph**.

Unlike simple RAG pipelines, this system features a fully autonomous agent workflow that can reason over retrieved context, decide when to re-query, and synthesize answers with citations — all evaluated using the **RAGAS** framework for quality assurance.

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        Frontend (React 19 + Vite)               │
│   Document Upload │ Chat Interface │ Analytics Dashboard        │
└──────────────┬──────────────────────────────────────────────────┘
               │  REST API (JSON)
┌──────────────▼──────────────────────────────────────────────────┐
│                   Backend (Django 5 + DRF)                       │
│                                                                  │
│  ┌─────────────┐  ┌──────────────┐  ┌────────────────────────┐  │
│  │  REST Views  │  │  RQ Workers  │  │  LangGraph Agent       │  │
│  │  (Upload,    │  │  (Parse PDF, │  │  (Query Planning,      │  │
│  │   Query,     │  │   Chunk,     │  │   Retrieval,           │  │
│  │   Status)    │  │   Embed)     │  │   Synthesis,           │  │
│  └─────────────┘  └──────┬───────┘  │   Self-Evaluation)     │  │
│                          │          └────────────┬───────────┘  │
│  ┌───────────────────────▼──────────────────────▼────────────┐  │
│  │              PostgreSQL + pgvector                         │  │
│  │         (Documents, Chunks, Vector Embeddings)             │  │
│  └───────────────────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │                   Redis (Task Queue)                       │  │
│  └───────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────┘
```

---

## ✨ Key Features

| Feature | Description |
|---------|-------------|
| 📄 **Document Ingestion** | Upload PDFs via REST API; automatic parsing, chunking, and embedding generation |
| 🔄 **Async Processing** | Redis + RQ workers handle heavy PDF parsing and embedding in the background |
| 🧮 **Vector Search** | PostgreSQL with pgvector extension for efficient similarity search over embeddings |
| 🤖 **Autonomous Agent** | LangGraph-powered agent with multi-step reasoning, retrieval, and self-evaluation |
| 📊 **RAGAS Evaluation** | Built-in quality evaluation using Faithfulness, Context Relevancy, and Answer Relevancy metrics |
| 🖥️ **Modern UI** | React 19 + TypeScript + Vite frontend with TanStack Query for data fetching and Plotly for analytics |
| 🐳 **Fully Dockerized** | One-command deployment via Docker Compose |
| 🧪 **Comprehensive Testing** | pytest suite with moto for S3 mocking and RAGAS evaluation tests |

---

## 🛠️ Tech Stack

### Backend
| Technology | Purpose |
|-----------|---------|
| **Python 3.11+** | Core backend language |
| **Django 5** | Web framework |
| **Django REST Framework** | REST API layer |
| **PostgreSQL + pgvector** | Database with vector similarity search |
| **Redis + RQ** | Async task queue for background processing |
| **LangChain** | LLM orchestration and document processing |
| **LangGraph** | Autonomous agent workflow engine |
| **sentence-transformers** | Local embedding generation |
| **OpenAI API** | LLM for agent reasoning and synthesis |
| **RAGAS** | RAG quality evaluation framework |

### Frontend
| Technology | Purpose |
|-----------|---------|
| **React 19** | UI framework |
| **TypeScript** | Type-safe development |
| **Vite** | Build tool and dev server |
| **TanStack Query** | Server-state management |
| **Plotly** | Interactive analytics charts |

### Infrastructure
| Technology | Purpose |
|-----------|---------|
| **Docker** | Containerization |
| **Docker Compose** | Multi-service orchestration |
| **pytest** | Testing framework |
| **moto** | AWS S3 mocking for tests |

---

## 📁 Project Structure

```
enterprise-agentic-rag/
├── backend/
│   ├── core/                 # Django project settings & config
│   ├── rag/                  # Main RAG application
│   │   ├── models.py         # Document, Chunk, Embedding models
│   │   ├── views.py          # REST API endpoints
│   │   ├── tasks.py          # RQ background tasks (parse, embed)
│   │   ├── agent.py          # LangGraph autonomous agent
│   │   └── embeddings.py     # Vector embedding utilities
│   ├── tests/                # Test suite (RAGAS eval, S3 mocking)
│   ├── Dockerfile
│   ├── manage.py
│   └── requirements.txt
├── frontend/
│   ├── src/                  # React application source
│   ├── Dockerfile
│   ├── index.html
│   ├── package.json
│   ├── tsconfig.json
│   └── vite.config.ts
├── docker-compose.yml        # Full stack orchestration
├── .gitignore
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites
- Docker & Docker Compose
- OpenAI API key

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/YashShevkar30/enterprise-agentic-rag.git
   cd enterprise-agentic-rag
   ```

2. **Set up environment variables**
   ```bash
   # Create a .env file in the project root
   echo "OPENAI_API_KEY=your-api-key-here" > .env
   ```

3. **Launch with Docker Compose**
   ```bash
   docker-compose up --build
   ```

4. **Access the application**
   - Frontend: `http://localhost:5173`
   - Backend API: `http://localhost:8000/api/`

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/documents/` | Upload a PDF document |
| `GET` | `/api/documents/` | List all documents |
| `GET` | `/api/documents/<id>/status/` | Check processing status |
| `POST` | `/api/query/` | Query the agent with a question |
| `GET` | `/api/evaluations/` | View RAGAS evaluation results |

---

## 🧪 Testing

```bash
# Run the full test suite
docker-compose exec backend pytest

# Run with coverage
docker-compose exec backend pytest --cov=rag --cov-report=html
```

---

## 🔬 RAGAS Evaluation

The platform includes built-in evaluation using the [RAGAS](https://docs.ragas.io/) framework, measuring:

- **Faithfulness** — Are generated answers grounded in the retrieved context?
- **Context Relevancy** — Is the retrieved context relevant to the question?
- **Answer Relevancy** — Does the answer actually address the question asked?

---

## 👤 Author

**Yash Shevkar**
- GitHub: [@YashShevkar30](https://github.com/YashShevkar30)

---

## 📄 License

This project is open source and available for educational and portfolio purposes.
