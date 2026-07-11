# Enterprise Development Guide

Welcome to the AI Invoice Management System development manual. This document guides engineers through local onboarding, coding standards, environment setup, and architecture patterns.

---

## 🛠️ Onboarding & Environment Setup

### Prerequisites
Ensure the following tools are installed locally:
- **Python 3.12+**
- **NodeJS 20+** (npm v10+)
- **MySQL 8.0** database (or Docker Desktop to spin up the container)

### Repository Setup
1. **Clone and Initialize**:
   ```bash
   git clone https://github.com/irfanali999/invoice-ai.git
   cd invoice-ai
   ```
2. **Environment Variables**:
   ```bash
   cp .env.example .env
   # Edit settings (database connections, secrets) inside .env
   ```

---

## 🐍 Backend Engineering (FastAPI)

We use a modular architecture separated by structural boundaries:

```text
app/
├── api/             # HTTP controllers, routing definitions, request bindings
├── core/            # App-wide configurations, security mechanisms, central logging
├── database/        # Connection pool creation, session factory, base model class
├── models/          # Declarative SQLAlchemy models (Representing physical DB tables)
├── schemas/         # Validate inbound/outbound payload serializations (Pydantic)
├── services/        # Orchestrates domain operations, triggers external APIs, formats structures
├── repositories/    # Direct SQL transactions and standard CRUD interactions
└── utils/           # Time calculators, string parsers, file system operations
```

### 1. Starting Local Server
From `backend/`:
```bash
# Setup venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run server with hot-reload
python -m uvicorn app.main:app --reload
```

### 2. Code Quality & Standards
We enforce Python clean code standards:
*   **Logging**: Use loggers from `app.core.logger` (`api_logger`, `app_logger`, `db_logger`, `error_logger`). Do **not** use print statements.
*   **Types**: Use explicit type annotations on all function signatures (`def get_invoice(id: int) -> Optional[InvoiceData]:`).
*   **Testing**: Write pytest modules under `backend/tests/`. Run them via:
    ```bash
    pytest
    ```

---

## ⚛️ Frontend Engineering (React + TypeScript)

The frontend is a TypeScript Single Page Application (SPA) powered by Vite, Tailwind CSS, and shadcn/ui.

```text
src/
├── assets/          # CSS configurations, logos, static SVGs
├── components/      # UI atomic elements (buttons, inputs, cards)
├── hooks/           # Customized React Hooks (e.g. auth validation, localState)
├── layouts/         # Frame wrappers (DashboardLayout, AuthLayout)
├── pages/           # Pages tied to specific paths (Dashboard, Login)
├── services/        # Client controllers connecting to the backend
├── types/           # Core TypeScript declarations
└── utils/           # Client form validation, calculations
```

### 1. Starting Local Server
From `frontend/`:
```bash
npm install
npm run dev
```

### 2. Styling Rules
*   **Tailwind Rules**: Use semantic Tailwind classes. Do not use inline styles.
*   **Design System Variables**: Pull colors from global custom properties (e.g. `border-border`, `bg-background`, `text-primary`).

---

## 🛢️ Database Migrations (Alembic)

We track database schema changes using Alembic:
1. **Create Migrations**:
   ```bash
   alembic revision --autogenerate -m "describe_change"
   ```
2. **Apply Migrations**:
   ```bash
   alembic upgrade head
   ```
3. **Rollback Migrations**:
   ```bash
   alembic downgrade -1
   ```
