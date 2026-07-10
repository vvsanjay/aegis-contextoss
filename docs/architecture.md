# System Architecture

## Overview
Aegis × ContextOS is a multi-tier platform designed for privacy-first, AI-powered supply chain intelligence and project context-drift detection. It scales from a proof-of-concept to an enterprise SaaS product, providing insights into project drift and supply chain vulnerabilities without compromising privacy.

## Components

### 1. Frontend (React/TypeScript)
- **Technology**: React 18, TypeScript, Vite, Tailwind CSS.
- **State Management**: Zustand for global state, TanStack Query for server state management.
- **UI/UX**: Interactive dashboards for real-time visualization of drift scores, supply chain node graphs, and alerts.
- **Routing**: React Router DOM for navigation.
- **API Interaction**: Axios for secure communication with the FastAPI backend, with interceptors for JWT handling.

### 2. Backend (FastAPI)
- **Technology**: FastAPI (Python 3.11), PostgreSQL, Redis, SQLAlchemy 2.0.
- **API Endpoints**: Provides a RESTful API (v1) for user authentication, project management, drift event tracking, supply chain analysis, alert management, and consortium coordination.
- **Database**: PostgreSQL for persistent storage, managed with SQLAlchemy ORM and Alembic for migrations.
- **Caching/Task Queue**: Redis is used as a message broker for Celery and for caching.
- **Asynchronous Tasks**: Celery workers handle long-running tasks such as document embedding and periodic drift scoring.
- **Security**: JWT-based authentication and authorization.

### 3. AI Agents Layer (LangGraph)
- **Technology**: LangGraph for orchestrating AI agents, sentence-transformers for local embeddings.
- **Drift Agent**: Detects semantic drift in project documentation by comparing baseline and current text embeddings. Classifies drift levels and generates alerts.
- **Supply Chain Agent**: Analyzes supply chain nodes, assesses geopolitical and node-type specific risks, builds supply graphs, and identifies vulnerabilities. Generates alerts and mitigation recommendations.
- **Agent State**: Uses a custom `AgentState` to maintain context and share information between agents during complex analysis workflows.

### 4. Crypto Layer (Blind Ledger & ZKP Stubs)
- **Technology**: Custom Python implementations for cryptographic primitives.
- **Blind Ledger**: Facilitates privacy-preserving consortium coordination. Uses commitment schemes (SHA-256, Base58) to allow participants to commit to data without revealing it, enabling later verification.
- **Zero-Knowledge Proof (ZKP) Stubs**: Placeholder implementations demonstrating how ZKP could be used to prove correct computation (e.g., drift scores) without exposing underlying sensitive data.

### 5. Infrastructure (Docker & Docker Compose)
- **Containerization**: All services (PostgreSQL, Redis, Backend, Celery Worker, Frontend) are containerized using Docker.
- **Orchestration**: Docker Compose is used to define and run the multi-container Docker application, simplifying development and deployment.
- **Web Server**: Nginx serves the static React frontend in production builds.

## Data Flow and Interactions

1.  **User Interaction**: Users access the platform via the **Frontend**, interacting with dashboards and forms.
2.  **API Requests**: Frontend sends authenticated API requests to the **FastAPI Backend**.
3.  **Backend Processing**: The Backend processes requests, interacts with PostgreSQL for data persistence, and Redis for caching.
4.  **AI Analysis Trigger**: For complex analyses (e.g., drift detection, supply chain risk), the Backend dispatches tasks to **Celery Workers**.
5.  **Agent Orchestration**: Celery Workers invoke the **AI Agents Layer**, where LangGraph orchestrates `DriftAgent` and `SupplyChainAgent` to perform specialized analyses.
6.  **Privacy-Preserving Computations**: The AI Agents utilize local embeddings (sentence-transformers) to process sensitive text data without sending it to external LLMs. The **Crypto Layer** is integrated for commitment schemes and potential future ZKP-based verifications in consortium settings.
7.  **Results & Alerts**: Analysis results, including drift scores, risk assessments, and generated alerts, are stored back in PostgreSQL and returned to the Frontend.
8.  **Consortium Coordination**: The Backend interacts with the Crypto Layer to manage blind ledger entries for secure, privacy-preserving coordination among consortium members.

## Security Considerations

- **Authentication**: JWT-based authentication secures API access.
- **Data Privacy**: Emphasis on local embeddings and ZKP stubs to minimize exposure of sensitive data.
- **Secure Communication**: All inter-service communication within Docker Compose is internal, and external access is secured via Nginx and proper API gateway configurations.
- **Environment Variables**: Sensitive configurations are managed via environment variables, with `.env.example` files provided for development setup.
