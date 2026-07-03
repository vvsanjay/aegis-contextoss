# Aegis × ContextOS

A privacy-first, AI-powered supply chain intelligence and project context-drift detection platform.

## Overview

Aegis × ContextOS is designed to scale from a solo developer proof-of-concept into an enterprise SaaS product. It targets institutional capital allocators, PMOs, and multi-national holding companies, providing them with deep insights into project drift and supply chain vulnerabilities without compromising privacy.

## Key Features

- **Project Context-Drift Detection**: Uses local embeddings to detect semantic drift in project goals and execution.
- **Privacy-First Intelligence**: Employs Zero-Knowledge Proofs (ZKP) and Multi-Party Computation (MPC) for secure data handling.
- **AI-Powered Supply Chain Mapping**: Autonomous agents analyze geopolitical and logistics risks.
- **Interactive Dashboards**: Real-time visualization of drift scores and supply chain node graphs.

## Tech Stack

- **Backend**: FastAPI (Python 3.11), PostgreSQL, Redis, SQLAlchemy 2.0.
- **Frontend**: React 18, TypeScript, Tailwind CSS, shadcn/ui, React Flow.
- **AI Layer**: LangGraph, OpenAI GPT-4o, sentence-transformers (local).
- **Infrastructure**: Docker, Nginx, Terraform.

## Getting Started

### Prerequisites
- Docker & Docker Compose
- Python 3.11+
- Node.js 22+

### Quick Start
```bash
docker compose up --build
```
The application will be accessible at `http://localhost:5173`.

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
