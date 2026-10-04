# Aegis × ContextOS

**Semantic project-drift analysis with a supply-chain intelligence prototype.**

Aegis × ContextOS explores a practical management problem: project documentation can change while stakeholders still assume the original goals hold. The core analysis compares baseline and current text using sentence embeddings, then records a drift score and classification for review.

**Status:** proof of concept. Semantic drift logic and application scaffolding are present. Supply-chain scoring and cryptographic verification include explicit placeholders.

[Architecture](docs/architecture.md) · [Local setup & deployment status](DEPLOYMENT.md) · [Drift implementation](backend/app/services/drift_detection.py) · [MIT license](LICENSE)

## What the repository demonstrates

- A FastAPI API organized around authentication, projects, drift events, supply nodes, alerts, and consortium entries.
- React/TypeScript pages for project browsing and drift-history visualization.
- Local sentence embeddings using `all-MiniLM-L6-v2`, with cosine distance between baseline and current text.
- SQLAlchemy models and Alembic migrations, with PostgreSQL configured in Docker Compose.
- Celery task definitions for embedding and drift scoring, with Redis as the broker.
- Separate Python analysis agents and experimental commitment/proof modules.

## Implementation status

| Capability | Current implementation | Boundary |
| --- | --- | --- |
| Semantic drift | SentenceTransformer embeddings and cosine-distance scoring | Similarity signals need domain-specific validation; this is not a calibrated probability of project failure |
| Drift classification | Fixed thresholds: none below 0.15, low below 0.30, medium below 0.50, high otherwise | Thresholds are heuristics |
| Project UI | Dashboard, login, project details, and drift chart components | Supply-network UI and continuous monitoring are not demonstrated |
| Supply-chain analysis | Node graph construction, location-based risk rules, and risk-threshold filtering | Graph edges and critical-path analysis are placeholders; no live geopolitical feed |
| Background processing | Celery embedding and scoring task definitions | The calculation API calls the drift service directly; scheduling and full agent integration remain to be completed |
| Agent orchestration | Custom Python state and sequential agent calls | LangGraph is listed in agent dependencies; the current orchestrator does not construct a LangGraph graph |
| Commitment ledger | Hash-based commitment demonstration and verification | Signature and audit logic contain stubs |
| Zero-knowledge proofs | `ZKProofStub` returns demonstration metadata | No cryptographic proof system or MPC protocol is implemented |

## Core analysis

1. Encode baseline and current text with the same sentence-transformer model.
2. Compute `1 - cosine_similarity` between their embeddings.
3. Assign a category using the configured thresholds.
4. Persist the drift event and expose its history through the API.
5. Review the score alongside the actual text before making a management decision.

Cosine distance can range from 0 to 2. A larger value indicates less similar embeddings; it does not establish whether a change is harmful.

## Architecture

| Layer | Technologies | Source |
| --- | --- | --- |
| Frontend | React 18, TypeScript, Vite, Tailwind, TanStack Query, Zustand, Recharts | [frontend/](frontend/) |
| API & persistence | FastAPI, SQLAlchemy, Alembic | [backend/](backend/) |
| Semantic analysis | sentence-transformers, NumPy | [drift service](backend/app/services/drift_detection.py) |
| Background tasks | Celery, Redis | [tasks](backend/app/tasks/) |
| Supply analysis | NetworkX and rule-based prototypes | [supply service](backend/app/services/supply_chain_service.py) |
| Experimental modules | Analysis agents, hash commitments, proof stubs | [agents/](agents/) · [crypto/](crypto/) |
| Infrastructure | Docker Compose, PostgreSQL, Redis, Nginx configuration | [infrastructure/](infrastructure/) |

## Get started

```bash
git clone https://github.com/vvsanjay/aegis-contextoss.git
cd aegis-contextoss
```

Use [DEPLOYMENT.md](DEPLOYMENT.md) for the configuration sequence and known startup gaps. The checked-in Compose files are a development starting point, not a verified production deployment.

The intended local endpoints are frontend `http://localhost:5173` and API documentation `http://localhost:8000/docs`.

## Evaluation plan

To establish useful results, compare human-labeled pairs of project documents, include benign rewording and meaningful scope changes, tune thresholds on a separate validation set, and report held-out precision/recall with false-positive examples. No benchmark results are claimed by this repository.

## Next engineering priorities

- Complete and verify environment configuration, migrations, and frontend/API interoperability.
- Add document-pair evaluation data and calibrate classification thresholds.
- Connect API-triggered analysis to workers and persist embedding outputs.
- Implement dependency edges and meaningful supply-risk inputs.
- Replace proof stubs only when a real protocol and verification tests exist.

## License

[MIT](LICENSE). See the existing license file for copyright and terms.
