# Aegis × ContextOS architecture

## Current application

| Layer | Responsibility | Implementation |
| --- | --- | --- |
| React frontend | Project browsing and drift-history presentation | React/TypeScript pages, API clients, Recharts, Zustand, TanStack Query |
| FastAPI backend | Authentication and domain APIs | Routers for projects, drift, supply nodes, alerts, and consortium records |
| Persistence | Domain records and migrations | SQLAlchemy models and Alembic; PostgreSQL configured in Compose |
| Drift service | Text-pair similarity | `all-MiniLM-L6-v2` embeddings, cosine distance, fixed classification thresholds |
| Celery tasks | Background analysis building blocks | Embedding task returns metadata; scoring task writes a drift event; Redis broker |

## Request and analysis paths

The drift calculation route calls `DriftDetectionService` directly, computes embeddings and a score, and persists an event. A separate Celery task also performs scoring, but the API does not demonstrate queueing that task.

The frontend requests project details and drift history. It visualizes stored events; this is not a continuously scheduled monitoring pipeline.

The document-embedding task currently reports embedding shape. It does not persist vectors or implement vector search.

## Additional prototype modules

### Analysis agents

`agents/src/graphs/orchestrator.py` constructs custom Python state and calls the drift and supply-chain agents sequentially. LangGraph is listed as a dependency but is not used to build the orchestration graph in that module.

These agent files are separate from the backend image, whose build context is `backend/`. Automatic integration into the API or Celery runtime is not established by the current container configuration.

### Supply-chain service

`build_node_graph` adds nodes without dependency edges. Geopolitical scoring uses location-name rules. Vulnerability selection filters risk scores against a threshold; it is not critical-path analysis.

### Cryptographic experiments

The blind ledger demonstrates salted hash commitments. Its signature and audit results are placeholders. `ZKProofStub` creates metadata and checks a status flag, rather than verifying a cryptographic proof.

The consortium API stores and retrieves records; it does not establish integration with the experimental ledger. MPC is not implemented.

## Security and privacy boundaries

JWT authentication and local embedding inference are present in the source. Local embeddings can reduce the need to send text to an external LLM, but the current API stores baseline/current text as evidence, and Celery scoring retains snippets.

No privacy guarantee follows from the proof stubs. Project-level ownership enforcement, credential management, network exposure, and production configuration need review and testing.

## Data and runtime configuration

- PostgreSQL and Redis are defined in development Compose.
- Required backend settings include the PostgreSQL fields, database URL, Redis URL, and secret key.
- The checked-in Compose environment omits some required fields; see [DEPLOYMENT.md](../DEPLOYMENT.md).
- Dockerfiles and Nginx configuration are scaffolding that still require a verified build/startup path.

See [README.md](../README.md) for feature status and evaluation priorities.
