# InvoiceAI: Enterprise AI Invoice Management System

InvoiceAI is a secure, production-grade AI-powered Invoice Management platform designed for certified public accountants (CPAs) and enterprise financial teams. The application automates multi-format invoice uploads (PDFs, JPGs, PNGs), executes OCR text-extractions, runs AI parsing models to capture data schemas, and provides structured exports to Excel/CSV.

---

## 🏗️ Monorepo Architecture

The repository uses a monorepo structure to unify the application stack:

```text
invoice-ai/
├── .env.example            # Environment parameters template
├── .gitignore              # Multi-stack git ignores (Node, Python, Logs, Docker)
├── LICENSE                 # Repository open source or proprietary license
├── CONTRIBUTING.md         # Onboarding guidelines and PR workflow
├── docker-compose.yml      # Container orchestration manifest
├── docs/                   # Centralized technical documentation
│   ├── DEVELOPMENT_GUIDE.md     # Development local configuration & structures
│   └── GIT_BRANCHING_STRATEGY.md# Git branching model, SemVer, and commit conventions
├── backend/                # FastAPI Application (Python 3.12)
│   ├── requirements.txt    # Locked down python libraries
│   ├── logs/               # Log rotation outputs (api, db, app, errors)
│   └── app/                # Package source files (FastAPI, SQLAlchemy, Loguru)
└── frontend/               # React Application (TypeScript + Vite + Tailwind CSS)
    ├── package.json        # Node modules and script parameters
    └── src/                # Front-end components, layouts, and hooks
```

---

## 🚀 Getting Started

### Quick Start (Development Mode)

1.  **Clone the Repository**:
    ```bash
    git clone https://github.com/irfanali999/invoice-ai.git
    cd invoice-ai
    ```
2.  **Environment Settings**:
    ```bash
    cp .env.example .env
    # Adjust connection strings and keys in .env
    ```
3.  **Local Execution**:
    Refer to the detailed onboarding step inside [Development Guide](docs/DEVELOPMENT_GUIDE.md).

---

## 🐳 Docker Deployment (Production-Ready)

For staging and production deployments, run the complete stack (MySQL 8, FastAPI backend, Nginx serving React) via Docker Compose:

```bash
docker compose up -d --build
```

---

## 📜 Guides & Protocols

To align with team standards, review these guides before committing:
- **How to code, test, and migrate**: See the [Development Guide](docs/DEVELOPMENT_GUIDE.md).
- **How to name branches and commit**: See the [Git Branch & Commit Strategy](docs/GIT_BRANCHING_STRATEGY.md).
- **How to make pull requests**: See the [Contributing Guide](CONTRIBUTING.md).

---

## 🔑 License
Distributed under the MIT License. See [LICENSE](LICENSE) for more information.
