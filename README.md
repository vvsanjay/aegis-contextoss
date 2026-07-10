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

- **Backend**: FastAPI (Python 3.11), PostgreSQL, Redis, SQLAlchemy 2.0, Celery.
- **Frontend**: React 18, TypeScript, Tailwind CSS, Vite, TanStack Query, Zustand, Recharts.
- **AI Layer**: LangGraph, sentence-transformers.
- **Crypto Layer**: Custom Blind Ledger implementation, ZKP stubs.
- **Infrastructure**: Docker, Docker Compose, Nginx.

## Project Structure

```
aegis-contextoss/
├── .github/                  # GitHub Actions workflows
├── backend/                  # FastAPI backend application
│   ├── app/                  # FastAPI application source
│   │   ├── api/              # API routers and dependencies
│   │   ├── config.py         # Application configuration
│   │   ├── core/             # Core utilities (e.g., security)
│   │   ├── database.py       # SQLAlchemy database setup
│   │   ├── main.py           # Main FastAPI app entrypoint
│   │   ├── models/           # SQLAlchemy ORM models
│   │   ├── schemas/          # Pydantic schemas
│   │   ├── services/         # Business logic services
│   │   └── tasks/            # Celery tasks
│   ├── alembic/              # Alembic migration scripts
│   ├── Dockerfile            # Dockerfile for backend
│   ├── requirements.txt      # Python dependencies
│   └── .env.example          # Example environment variables
├── frontend/                 # React/TypeScript frontend application
│   ├── public/               # Static assets
│   ├── src/                  # Frontend source
│   │   ├── api/              # API client integrations
│   │   ├── components/       # Reusable React components
│   │   ├── hooks/            # Custom React hooks
│   │   ├── pages/            # Page-level React components
│   │   ├── store/            # Zustand state management
│   │   ├── types/            # TypeScript type definitions
│   │   ├── App.tsx           # Main React application
│   │   ├── index.css         # Tailwind CSS entrypoint
│   │   └── main.tsx          # React entrypoint
│   ├── Dockerfile            # Dockerfile for frontend
│   ├── package.json          # Node.js dependencies
│   ├── postcss.config.js     # PostCSS configuration
│   ├── tailwind.config.js    # Tailwind CSS configuration
│   ├── tsconfig.json         # TypeScript configuration
│   ├── tsconfig.node.json    # TypeScript configuration for Node.js
│   ├── vite.config.ts        # Vite configuration
│   └── .env.example          # Example environment variables
├── agents/                   # AI agents layer (LangGraph)
│   ├── src/                  # Agents source
│   │   ├── agents/           # LangGraph agents
│   │   ├── graphs/           # LangGraph graph definitions
│   │   ├── tools/            # Agent tools
│   │   └── utils/            # Agent utilities
│   ├── requirements.txt      # Python dependencies
│   └── .env.example          # Example environment variables
├── crypto/                   # Crypto layer (Blind Ledger, ZKP stubs)
│   ├── src/                  # Crypto source
│   │   ├── ledger/           # Blind ledger implementation
│   │   ├── zkp/              # Zero-Knowledge Proof stubs
│   │   └── utils/            # Crypto utilities
│   └── requirements.txt      # Python dependencies
├── infrastructure/           # Infrastructure configurations
│   └── docker-compose.yml    # Docker Compose setup
├── docs/                     # Project documentation
│   └── architecture.md       # Architecture overview
├── LICENSE                   # Project license
└── README.md                 # This README file
```

## Getting Started

### Prerequisites
- Docker & Docker Compose (ensure Docker daemon is running)
- Git

### Installation and Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/vvsanjay/aegis-contextoss.git
    cd aegis-contextoss
    ```

2.  **Build and run the services using Docker Compose:**
    ```bash
    docker compose -f infrastructure/docker-compose.yml up --build -d
    ```
    This command will:
    - Build the `backend` and `frontend` Docker images.
    - Start PostgreSQL, Redis, FastAPI backend, Celery worker, and React frontend containers.

3.  **Access the application:**
    - **Frontend**: Open your browser and navigate to `http://localhost:5173`
    - **Backend API**: The FastAPI documentation will be available at `http://localhost:8000/docs`

### Running Migrations (if needed)

If you make changes to the SQLAlchemy models, you'll need to generate and apply new migrations:

1.  **Generate a new migration:**
    ```bash
    docker compose -f infrastructure/docker-compose.yml run --rm backend alembic revision --autogenerate -m "Your migration message"
    ```

2.  **Apply migrations:**
    ```bash
    docker compose -f infrastructure/docker-compose.yml run --rm backend alembic upgrade head
    ```

## Development

### Backend
- Navigate to the `backend/` directory.
- Install dependencies: `pip install -r requirements.txt`
- Run the FastAPI application: `uvicorn app.main:app --reload`

### Frontend
- Navigate to the `frontend/` directory.
- Install dependencies: `npm install`
- Run the React development server: `npm run dev`

### AI Agents
- Navigate to the `agents/` directory.
- Install dependencies: `pip install -r requirements.txt`
- The agents are integrated into the backend services and Celery tasks.

### Crypto Layer
- Navigate to the `crypto/` directory.
- Install dependencies: `pip install -r requirements.txt`
- The crypto functionalities are integrated into the backend services.

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
