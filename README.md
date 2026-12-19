<div align="center">

# 🧠 FinMind AI
### Intelligent Banking Transaction Investigation Platform

**Explainable risk assessment · Multi-agent orchestration · Evidence-grounded reporting**

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-Frontend-149ECA?logo=react&logoColor=white)](https://react.dev/)
[![TypeScript](https://img.shields.io/badge/TypeScript-Planned-3178C6?logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Planned-4169E1?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![LangGraph](https://img.shields.io/badge/LangGraph-Planned-555555)](https://www.langchain.com/langgraph)
[![Status](https://img.shields.io/badge/Status-In%20Development-orange)](#development-roadmap)

**[Architecture](#system-architecture) · [Workflow](#investigation-workflow) · [Quick Start](#quick-start) · [Roadmap](#development-roadmap)**

</div>

---

> [!IMPORTANT]
> **Project status:** Early development. The FastAPI health endpoint and its automated test are implemented and passing. The dashboard, database, risk engine, compliance rules, and AI agents shown below are **planned**, not yet operational.

## Overview

FinMind AI is a portfolio project exploring how financial analysts could investigate **synthetic banking transactions** with deterministic risk scoring, configurable demonstration compliance checks, and AI-assisted explanations.

Rather than asking an LLM to make unsupported risk decisions, FinMind AI is designed to compute scores and rule outcomes in ordinary, testable Python services. AI agents will coordinate approved tools and produce reports grounded in recorded evidence.

### Planned MVP capabilities

| Capability | Description | Status |
|---|---|---|
| Transaction Explorer | Browse and filter synthetic transactions | 🔜 Planned |
| Risk Assessment | Explainable, deterministic risk indicators | 🔜 Planned |
| Compliance Checks | Versioned demonstration rules | 🔜 Planned |
| Multi-Agent Investigation | Supervisor, Transaction, Risk, and Compliance agents | 🔜 Planned |
| Investigation Reports | Evidence-linked summaries and manual review suggestions | 🔜 Planned |
| Analyst Dashboard | Investigation history and risk visualizations | 🔜 Planned |
| Backend Health Check | `GET /health` | ✅ Implemented |
| Automated Health Test | FastAPI TestClient + pytest | ✅ Passing |

## System Architecture

*Target architecture — components other than the initial FastAPI service are planned.*

```mermaid
flowchart TB
    UI["Analyst Dashboard<br/>React · TypeScript · Vite"] -->|REST API| API["FastAPI Backend"]
    API --> DB[("PostgreSQL")]
    API --> ORCH["LangGraph Orchestration"]
    ORCH --> SUP["Supervisor Agent"]
    SUP --> TX["Transaction Agent"]
    SUP --> RISK["Risk Agent"]
    SUP --> COMP["Compliance Agent"]
    TX --> Q["Approved Transaction Queries"]
    RISK --> RE["Deterministic Risk Engine"]
    COMP --> CE["Versioned Demo Rule Engine"]
    Q --> DB
    RE --> DB
    CE --> DB
    ORCH -.-> LLM["LLM Provider Adapter<br/>Gemini or OpenAI · TBD"]
    ORCH --> API
    classDef app fill:#e0f2fe,stroke:#0284c7,color:#082f49;
    classDef logic fill:#ccfbf1,stroke:#0d9488,color:#134e4a;
    classDef store fill:#fef3c7,stroke:#d97706,color:#78350f;
    class UI,API,ORCH,SUP app;
    class TX,RISK,COMP,Q,RE,CE logic;
    class DB,LLM store;
```

## Investigation Workflow

*Planned end-to-end workflow.*

```mermaid
sequenceDiagram
    actor Analyst
    participant UI as Dashboard
    participant API as FastAPI
    participant Agents as LangGraph Agents
    participant Engines as Risk & Rule Engines
    participant DB as PostgreSQL
    Analyst->>UI: Select synthetic transaction
    UI->>API: POST /api/v1/investigations
    API->>DB: Create investigation record
    API->>Agents: Start investigation
    Agents->>DB: Retrieve permitted evidence
    Agents->>Engines: Calculate score and evaluate rules
    Engines-->>Agents: Structured, reproducible results
    Agents-->>API: Evidence-grounded findings
    API->>DB: Persist results and report
    API-->>UI: Investigation status / report
    UI-->>Analyst: Show evidence and suggested review steps
```

### Design principles

- **Deterministic decisions:** LLMs do not generate numeric risk scores or rule outcomes.
- **Explainability:** Every risk signal and rule result should be traceable to evidence.
- **Synthetic data only:** No real customer or account information.
- **Human oversight:** Reports recommend manual review; they do not automatically block accounts or move funds.
- **Reproducibility:** Versioned rules, repeatable datasets, and automated tests.

## Technology Stack

| Layer | Technology | Status |
|---|---|---|
| Backend API | Python 3.11, FastAPI, Uvicorn | Implemented (foundation) |
| Backend testing | Pytest, HTTPX | Implemented (health test) |
| Frontend | React, TypeScript, Vite, Tailwind CSS | Planned |
| Database | PostgreSQL, SQLAlchemy, Alembic | Planned |
| AI orchestration | LangGraph | Planned |
| LLM | Gemini or OpenAI via provider adapter | To be selected |
| Infrastructure | Docker Compose, GitHub Actions | Planned |

## Quick Start

**Current working functionality: backend health check.** Requires Python 3.11 and Git.

```powershell
# Clone the repository
git clone https://github.com/ecenurbayraktar/FinMindAI.git
cd FinMindAI\backend

# Create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install dependencies
python -m pip install -r requirements.txt

# Run the API
python -m uvicorn app.main:app --reload
```

Visit:
- Health endpoint: http://127.0.0.1:8000/health
- Interactive API documentation: http://127.0.0.1:8000/docs

In another terminal (with the virtual environment activated):

```powershell
cd C:\path\to\FinMindAI\backend
python -m pytest tests/ -v
```

> [!NOTE]
> The development server is for local use. Docker, PostgreSQL, frontend startup, and the investigation API will be documented when implemented.

## Planned REST API

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/health` | **Implemented** — health check |
| `GET` | `/api/v1/transactions` | Planned — transaction listing |
| `GET` | `/api/v1/transactions/{id}` | Planned — transaction details |
| `POST` | `/api/v1/investigations` | Planned — start investigation |
| `GET` | `/api/v1/investigations/{id}` | Planned — investigation status |
| `GET` | `/api/v1/investigations/{id}/report` | Planned — report |
| `GET` | `/api/v1/dashboard/summary` | Planned — dashboard metrics |

## Development Roadmap

| Week | Dates | Milestone | Progress |
|---|---|---|---|
| 1 | Dec 15–21, 2026 | Repository, backend/frontend foundations, Docker, CI | 🟡 In progress |
| 2 | Dec 22–28, 2026 | Synthetic data, database models, transaction API | ⚪ Planned |
| 3 | Dec 29–Jan 4 | Risk and compliance engines | ⚪ Planned |
| 4 | Jan 5–11, 2027 | Multi-agent orchestration | ⚪ Planned |
| 5 | Jan 12–18 | Structured investigation reports | ⚪ Planned |
| 6 | Jan 19–25 | Analyst dashboard | ⚪ Planned |
| 7 | Jan 26–Feb 1 | End-to-end tests and deployment | ⚪ Planned |
| 8 | Feb 2–8 | Portfolio release v1.0 | ⚪ Planned |

**Target release:** February 8, 2027. See [PROJECT_PLAN.md](PROJECT_PLAN.md) for the detailed project specification.

## Data and Safety Scope

The intended dataset contains approximately **300 synthetic customers**, **5,000 synthetic transactions**, and **6–8 simulated risk scenarios**. These are **targets**, not current dataset counts. Compliance checks are educational demonstrations, **not** legal compliance advice, sanctions screening, or production AML decisions.

## Repository Layout

```text
FinMindAI/
├── backend/
│   ├── app/
│   │   └── main.py
│   ├── tests/
│   │   └── test_health.py
│   └── requirements.txt
├── .gitignore
├── PROJECT_PLAN.md
└── README.md
```

*This tree reflects the initial foundation; additional directories will be added as development progresses.*

---

<div align="center">

**FinMind AI · Building explainable, testable AI-assisted investigation workflows**

Built as a portfolio project for AI engineering, backend development, and FinTech systems.

</div>
