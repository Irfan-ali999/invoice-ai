# Git Branching & Versioning Strategy

This document outlines the branching model, commit conventions, and release versioning strategy designed for enterprise agility and release safety.

---

## 🔀 Git Branching Model (Gitflow-Hybrid)

We adopt a structured branching strategy to support concurrent features, release integration, and emergency patches.

```mermaid
gitGraph
    commit id: "Initial"
    branch develop
    checkout develop
    commit id: "setup foundation"
    branch feature/INV-100-upload
    checkout feature/INV-100-upload
    commit id: "feat: add upload drag-zone"
    checkout develop
    merge feature/INV-100-upload
    branch release/v1.0.0
    checkout release/v1.0.0
    commit id: "rc: bump versions"
    checkout main
    merge release/v1.0.0 tag: "v1.0.0"
    checkout develop
    merge release/v1.0.0
```

### 1. Core Branches
- **`main`**: Production-ready code only. Direct commits are blocked. Every merge is tagged with a release version (e.g., `v1.0.0`).
- **`develop`**: Integration branch for features. All completed tasks are merged here for system-level staging and testing.

### 2. Supporting Branches
- **`feature/`**: Temporary branches created for single items.
  *   *Naming format*: `feature/INV-[TicketNumber]-[ShortDescription]` (e.g. `feature/INV-102-jwt-auth`).
  *   *Target merge*: `develop`.
- **`release/`**: Staging/testing branch created when preparing a release candidate.
  *   *Naming format*: `release/v[Major].[Minor].[Patch]` (e.g. `release/v1.0.0`).
  *   *Target merge*: `main` and `develop`.
- **`hotfix/`**: Created directly from `main` to address critical production issues.
  *   *Naming format*: `hotfix/INV-[TicketNumber]-[IssueName]` (e.g. `hotfix/INV-108-db-deadlock`).
  *   *Target merge*: `main` and `develop`.

---

## 🏷️ Versioning Strategy (Semantic Versioning)

We follow **Semantic Versioning 2.0.0 (SemVer)**:
$$\text{Version} = \text{MAJOR}.\text{MINOR}.\text{PATCH}$$

*   **MAJOR**: Incremented for incompatible API changes (e.g. breaking database schema reorganizations or endpoint deletions).
*   **MINOR**: Incremented for adding features in a backwards-compatible manner (e.g. adding new invoice analytics dashboards).
*   **PATCH**: Incremented for backwards-compatible bug fixes (e.g. fixing a typo in PDF processing).

---

## 💻 Commit Message Convention (Conventional Commits)

Commit messages must align with the **Conventional Commits v1.0.0** spec:

### Format
```text
<type>(<scope>): <description>

[optional body]

[optional footer(s)]
```

### 1. Message Types
- **`feat`**: A new feature (e.g. `feat(auth): integrate google drive connector`).
- **`fix`**: A bug fix (e.g. `fix(db): resolve database connection drop during high query loads`).
- **`docs`**: Documentation adjustments (e.g. `docs(readme): add docker run instructions`).
- **`style`**: Markup, spacing, formatting (no functional logic changes).
- **`refactor`**: Restructuring code without fixing bugs or adding features.
- **`test`**: Creating or updating test modules.
- **`chore`**: Upgrading build tools, configs, npm packages.

### 2. Format Enforcement
All pull requests must contain conventional commits. Commits violating this standard will trigger a failure in the CI/CD pull request gate.
