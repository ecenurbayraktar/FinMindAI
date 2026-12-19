# FinMind AI — Intelligent Banking Platform

**Type:** Portfolio project · AI Engineering · Multi-Agent Systems · FinTech  
**Scope:** Focused, production-minded MVP  
**Duration:** 8 weeks  
**Planned dates:** December 15, 2026 – February 8, 2027  
**Target release:** FinMind AI v1.0

## 1. Project vision

FinMind AI is an AI-powered banking transaction investigation platform combining multi-agent orchestration, explainable risk assessment, and compliance rule evaluation to support financial analysts.

The objective is not merely to build an LLM chatbot, but a testable application with a real backend, database, agent orchestration, deterministic analysis, safeguards, and a deployable web interface.

### Primary use case

An analyst selects a synthetic financial transaction and starts an investigation. The platform retrieves relevant transaction history, computes risk indicators, evaluates configured compliance rules, and produces an evidence-based report with suggested manual review steps.

### Portfolio differentiation

- **FraudLens:** fraud detection, machine learning, model evaluation, MLOps.
- **FinMind AI:** LLM orchestration, AI agents, backend architecture, rule engines, and explainable investigation workflows.

## 2. MVP features

1. **Transaction Explorer:** List, filter, and inspect synthetic transactions and customer history.
2. **AI Investigation:** Coordinate agents to analyze a selected transaction.
3. **Risk Assessment:** Compute explainable risk indicators and a deterministic score.
4. **Compliance Checks:** Evaluate versioned demonstration rules and record outcomes.
5. **Investigation Report:** Summarize evidence, risk, triggered rules, and manual review recommendations.
6. **Analyst Dashboard:** Display investigation history, risk distribution, and transaction details.

### Out of scope for v1.0

- Connections to live banking systems or real customer data
- Money movement or automatic account blocking
- Live sanctions screening or production AML decisions
- Document OCR and advanced document workflows
- Model fine-tuning
- Complex role-based access control
- Vector database and RAG (potential future release)

## 3. System architecture

```mermaid
flowchart TD
    UI[React + TypeScript Analyst Dashboard] -->|REST API| API[FastAPI Backend]
    API --> DB[(PostgreSQL)]
    API --> LG[LangGraph Orchestration]
    LG --> S[Supervisor Agent]
    S --> T[Transaction Agent]
    S --> R[Risk Agent]
    S --> C[Compliance Agent]
    T --> TOOLS[Transaction Query Services]
    R --> RISK[Deterministic Risk Engine]
    C --> RULES[Versioned Compliance Rule Engine]
    TOOLS --> DB
    RISK --> DB
    RULES --> DB
    LG --> LLM[LLM Provider Adapter]
    LG --> API
```

### Agent responsibilities

| Agent | Responsibility |
|---|---|
| Supervisor | Coordinates investigation steps, manages state, consolidates results. |
| Transaction | Queries transaction and customer history; extracts statistical indicators. |
| Risk | Invokes deterministic risk scoring and explains resulting signals. |
| Compliance | Invokes versioned rules and returns structured check results. |

**Architecture rule:** The LLM must not invent or independently determine the numeric risk score. Python services calculate scores and compliance outcomes; the LLM is used to interpret and communicate validated evidence. Agent tools must be restricted to approved backend operations.

## 4. Technology decisions

| Layer | Technology | Decision |
|---|---|---|
| Frontend | React + TypeScript + Vite | Selected |
| UI | Tailwind CSS | Selected |
| Backend | Python + FastAPI | Selected |
| Agent orchestration | LangGraph | Selected |
| LLM | Gemini or OpenAI API | Provider-agnostic adapter; final provider TBD |
| Database | PostgreSQL + SQLAlchemy | Selected |
| Migrations | Alembic | Selected |
| Validation | Pydantic | Selected |
| Testing | Pytest + HTTPX | Selected |
| Containers | Docker Compose | Selected |
| CI/CD | GitHub Actions | Selected |
| RAG/vector DB | None for initial MVP | Deferred |

## 5. Data design

Use only **synthetic customer and transaction data**. Initial generation targets are approximately **300 customers, 5,000 transactions, and 6–8 risk scenarios**; these are planned targets, not existing dataset statistics.

### PostgreSQL tables

| Table | Purpose |
|---|---|
| `customers` | Anonymous synthetic customer profiles |
| `accounts` | Account and customer relationships |
| `transactions` | Amounts, currencies, channels, timestamps, transaction history |
| `investigations` | Investigation requests and statuses |
| `risk_assessments` | Computed scores and risk signals |
| `compliance_results` | Triggered rules and check outcomes |
| `agent_runs` | Agent execution records and errors |
| `reports` | Final investigation reports |

### Data and reporting safeguards

- Never include real customer personal or banking information in the demo dataset.
- Keep risk calculations reproducible and testable.
- Record evidence and rule versions used in every report.
- Clearly identify compliance rules as demonstration rules, not authoritative legal compliance determinations.
- Keep API keys server-side and out of version control.
- Validate structured LLM outputs and provide graceful failure behavior.

## 6. REST API design

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/v1/transactions` | List and filter transactions |
| GET | `/api/v1/transactions/{id}` | Retrieve transaction details |
| POST | `/api/v1/investigations` | Start an investigation |
| GET | `/api/v1/investigations/{id}` | Retrieve status and results |
| GET | `/api/v1/investigations/{id}/report` | Retrieve investigation report |
| GET | `/api/v1/dashboard/summary` | Retrieve dashboard metrics |

Investigation lifecycle: `pending -> running -> completed` or `failed`.

## 7. Eight-week roadmap

| Week | Dates | Focus | Deliverable |
|---|---|---|---|
| 1 | Dec 15–21, 2026 | Project foundation | Working repository and application skeleton |
| 2 | Dec 22–28, 2026 | Data and backend | Database and transaction API |
| 3 | Dec 29, 2026 – Jan 4, 2027 | Risk and compliance engines | Tested deterministic analysis engines |
| 4 | Jan 5–11, 2027 | Multi-agent orchestration | End-to-end LangGraph workflow |
| 5 | Jan 12–18, 2027 | AI investigation reports | Structured evidence-based report generation |
| 6 | Jan 19–25, 2027 | Frontend dashboard | Usable analyst web interface |
| 7 | Jan 26 – Feb 1, 2027 | Testing and deployment | Deployed demo build |
| 8 | Feb 2–8, 2027 | Portfolio release | FinMind AI v1.0 |

### Week 1 — Project Foundation
- [ ] Create GitHub repository and README.
- [ ] Set up backend/frontend structure.
- [ ] Configure Docker Compose and PostgreSQL.
- [ ] Add CI and basic tests.

### Week 2 — Data & Backend
- [ ] Implement synthetic dataset generator.
- [ ] Create SQLAlchemy models and Alembic migrations.
- [ ] Implement transaction REST endpoints.
- [ ] Add validation and integration tests.

### Week 3 — Risk & Compliance Engines
- [ ] Define risk signals and scoring logic.
- [ ] Implement versioned compliance rules.
- [ ] Define structured result schemas.
- [ ] Add unit tests and representative cases.

### Week 4 — Multi-Agent Orchestration
- [ ] Define LangGraph state and workflow.
- [ ] Implement Supervisor and Transaction agents.
- [ ] Implement Risk and Compliance agents.
- [ ] Add tool invocation, error handling, and retries where appropriate.

### Week 5 — AI Investigation Reports
- [ ] Implement LLM provider adapter.
- [ ] Define structured JSON outputs.
- [ ] Generate evidence-grounded investigation reports.
- [ ] Validate outputs and implement fallback behavior.

### Week 6 — Frontend Dashboard
- [ ] Build Transaction Explorer.
- [ ] Build Investigation Detail view.
- [ ] Visualize risk and compliance results.
- [ ] Add report and investigation history views.

### Week 7 — Testing & Deployment
- [ ] Test end-to-end investigation scenarios.
- [ ] Review API security and failure handling.
- [ ] Deploy containerized application.
- [ ] Verify GitHub Actions and demo data setup.

### Week 8 — Portfolio Release
- [ ] Complete README and architecture diagrams.
- [ ] Capture screenshots and record demo video.
- [ ] Document quality and performance observations.
- [ ] Publish GitHub release and CV/portfolio description.

### Time budget

Target **8–10 hours per week**, approximately **64–80 hours total**. If time becomes constrained, prioritize functional workflows, tests, and deployability over UI polish. The originally planned first week may need catch-up work during Week 2.

## 8. Proposed repository structure

```text
FinMindAI/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── agents/
│   │   │   ├── supervisor.py
│   │   │   ├── transaction.py
│   │   │   ├── risk.py
│   │   │   └── compliance.py
│   │   ├── core/
│   │   ├── db/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   ├── alembic/
│   └── tests/
├── frontend/
│   └── src/
│       ├── components/
│       ├── pages/
│       ├── services/
│       └── types/
├── data/
│   └── synthetic/
├── docs/
│   ├── architecture/
│   └── api/
├── scripts/
├── .github/
│   └── workflows/
├── docker-compose.yml
├── .env.example
├── README.md
└── PROJECT_PLAN.md
```

## 9. Definition of Done — MVP acceptance checklist

- [ ] Synthetic transactions load into PostgreSQL.
- [ ] Transaction listing, filtering, and detail endpoints work.
- [ ] All four agents complete an investigation together.
- [ ] Risk scoring is deterministic, explainable, and tested.
- [ ] Compliance results derive from configured rules.
- [ ] Investigation reports reference supporting evidence.
- [ ] An analyst can start an investigation from the dashboard.
- [ ] Critical unit and integration tests pass.
- [ ] The demo starts via Docker and has an accessible deployment.
- [ ] README, architecture diagram, and demo video are ready.

## 10. First development session

1. Create the GitHub repository.
2. Establish backend and frontend directory structure.
3. Initialize FastAPI.
4. Configure PostgreSQL and Docker Compose.
5. Implement `/health` and its automated test.
6. Next, define synthetic transaction schemas and a repeatable data generator.

Do not start LangGraph integration until the backend foundation and data contracts are established.

## 11. Final deliverables

- Public GitHub repository with understandable commit history
- Working multi-agent investigation pipeline
- Explainable, deterministic risk and compliance services
- Analyst dashboard and investigation reports
- Automated tests and CI workflow
- Containerized, accessible demonstration
- Architecture documentation, screenshots, and demo video

**Final target:** A focused, well-engineered, demonstrable FinMind AI v1.0 by February 8, 2027.
