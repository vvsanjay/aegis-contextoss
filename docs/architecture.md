# System Architecture

## Overview
Aegis × ContextOS is a multi-tier platform consisting of a React frontend, a FastAPI backend, an AI orchestration layer, and a cryptographic privacy layer.

## Components
1. **Frontend**: React SPA for visualization and management.
2. **Backend**: REST API handling business logic and data persistence.
3. **AI Agents**: LangGraph-based agents for specialized intelligence tasks.
4. **Crypto Layer**: Modules for ZKP and privacy-preserving computations.
5. **Infrastructure**: Containerized deployment with Docker and Nginx.

## Data Flow
- Users interact via the Frontend.
- Backend processes requests and triggers AI agents for deep analysis.
- AI agents use local embeddings to protect data privacy.
- Results are persisted in PostgreSQL and cached in Redis.
