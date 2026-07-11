# Contributing to InvoiceAI

Thank you for contributing to our AI Invoice Management System. Please review this guide to ensure alignment with our code quality, security, and integration workflows.

---

## 🚪 Pull Request Guidelines

1.  **Branch Creation**:
    *   Create a branch from `develop` following the branching naming convention (`feature/INV-XXX-name`).
2.  **Commit Standard**:
    *   Craft commit messages matching the Conventional Commits specification.
3.  **Local Testing**:
    *   Verify that backend and frontend test suites pass before pushing:
        ```bash
        # Backend tests
        pytest
        # Frontend build checks
        npm run build
        ```
4.  **Open a Pull Request (PR)**:
    *   Open your PR targeting the `develop` branch.
    *   Provide a clear, detailed summary of the changes made, the ticket ID, and screenshot/recording evidence for UI updates.
5.  **Review Requirements**:
    *   A minimum of **two peer approvals** is required before a branch is merged into `develop`.
    *   Your branch must build cleanly and pass all CI checks (linting, tests, compilation).

---

## 🛠️ Code Review Protocol

When reviewing code, focus on the following core principles:

1.  **Readability**: Is the code self-documenting? Are variable names clear and typed?
2.  **Safety & Security**: Are we avoiding SQL injection by using SQLAlchemy ORM syntax? Are we sanitizing inputs?
3.  **Logging & Monitoring**: Are important transactional boundaries logged using our dynamic loggers?
4.  **Testability**: Are there corresponding unit tests validating success and failure logic?

---

## 🔒 Security Vulnerabilities Disclosure

If you discover a security vulnerability (such as exposed credentials, authentication bypass, or data leaks), do **not** open a public issue. Instead, please report it immediately to our security response team at `security@invoiceai.com`.
