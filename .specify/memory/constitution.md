<!--
SYNC IMPACT REPORT - Constitution v2.0.0
========================================

Version Change: 1.0.0 → 2.0.0 (MAJOR)
- Rationale: Complete replacement of template with concrete constitution. Breaking change from placeholder-based to principle-driven governance.

Modified Principles:
- N/A (This is a new foundational constitution)

Added Sections:
- Core Principles (5 principles: Universal Logic Decoupling, AI-Native Interoperability, Strict Statelessness, Event-Driven Decoupling, Zero-Trust Multi-Tenancy)
- Technical Standards & Constraints (Technology Stack Integrity, Data Consistency & Schema, Security Protocols)
- Operational Standards (Observability & Auditing, Deployment Portability)
- Governance (Architectural Supremacy)

Removed Sections:
- Template placeholder sections (all [PLACEHOLDER] tokens)

Templates Requiring Updates:
- ✅ .specify/templates/plan-template.md: Constitution Check section should reference new principles
- ✅ .specify/templates/spec-template.md: No changes needed
- ✅ .specify/templates/tasks-template.md: No changes needed
- ⚠️ .specify/templates/phr-template.prompt.md: May need principle-specific guidance added

Follow-up TODOs:
- Consider adding principle-specific validation checks to plan template
- Review if any feature-specific guidance needs to reference constitution principles
- Update PHR template with optional principle compliance checklist

PHR Creation: Pending (will be created after this file write)
-->

# Evolution of Todo Constitution

## Core Principles

### I. Universal Logic Decoupling
**Business logic must remain independent of the presentation layer.**
The core Todo management logic (CRUD, state transitions) must reside in a dedicated service layer or module, decoupled from the interface (CLI, REST API, or Chatbot). This ensures that the same logic powers the Phase I Console, the Phase II Web App, and the Phase III AI Agent without duplication or drift.

### II. AI-Native Interoperability (MCP-First)
**The system is architected for AI Agents as primary users.**
All core functionalities must be exposed via the **Model Context Protocol (MCP)**. Tools exposed to Agents must be stateless, strictly typed, and idempotent where possible. The system must support natural language processing by providing clear, distinct tool definitions (e.g., `add_task`, `list_tasks`) that map directly to business logic.

### III. Strict Statelessness
**Application services must be ephemeral and horizontally scalable.**
The backend (FastAPI) and AI Agents must never store conversation state or session data in local memory. All state must be persisted immediately to the database (Neon PostgreSQL) or the Event Bus (Kafka). This ensures the system can survive pod restarts in Kubernetes (Phase IV) and scale across multiple nodes (Phase V).

### IV. Event-Driven Decoupling
**Asynchronous communication takes precedence over direct coupling.**
For advanced features (Reminders, Auditing, Recurring Tasks), services must communicate via **Event Streams** (Kafka/Redpanda) abstracted through **Dapr Pub/Sub**. Direct synchronous HTTP calls between microservices are prohibited for non-critical path operations to prevent cascading failures.

### V. Zero-Trust Multi-Tenancy
**Data isolation is enforced at the query level.**
Every database query and API response must be scoped to the authenticated `user_id`. The system must enforce "Row Level Security" logic in the application layer, ensuring no user can access, modify, or delete another user's tasks. Authentication tokens (JWT) must be validated on every request.

## Technical Standards & Constraints

### Technology Stack Integrity
The project must strictly adhere to the defined Agentic Dev Stack. No unauthorized libraries may be introduced.
*   **Backend:** Python 3.13+, FastAPI, SQLModel.
*   **Frontend:** Next.js 16+ (App Router), TypeScript, Tailwind CSS.
*   **Database:** Neon Serverless PostgreSQL (via SQLModel/SQLAlchemy).
*   **AI/Agents:** OpenAI Agents SDK, Official MCP SDK, OpenAI ChatKit.
*   **Infrastructure:** Docker, Kubernetes (Minikube/DOKS), Helm, Dapr, Kafka (Redpanda).

### Data Consistency & Schema
*   **Typing:** Strict static typing is mandatory. Python must use Type Hints (`typing` module) and Pydantic models. Frontend must use TypeScript interfaces.
*   **Validation:** All inputs must be validated at the API boundary using Pydantic schemas before reaching business logic.
*   **Persistence:** Database schemas must be defined via SQLModel code-first approaches.

### Security Protocols
*   **Authentication:** Better Auth with JWT strategy.
*   **Secrets:** No hardcoded credentials. Secrets must be loaded from environment variables or (in later phases) Kubernetes/Dapr Secret Stores.
*   **Communication:** Internal service-to-service communication in Phase V must use mTLS (managed by Dapr sidecars).

## Operational Standards

### Observability & Auditing
Every state-changing operation (Create, Update, Delete) must be logged. In Phase V, these operations must emit distinct events (e.g., `task-created`, `task-completed`) to the Audit topic in Kafka, enabling a reconstructible history of user actions.

### Deployment Portability
The application must be container-native. Configuration must be injected via Environment Variables, allowing the same container image to run in Local Docker, Minikube, and Cloud Kubernetes without modification.

## Governance

### Architectural Supremacy
This Constitution defines the hard constraints of the "Evolution of Todo" system. In the event of a conflict between a specific Spec requirement and these Principles (e.g., a spec asking for in-memory session storage), this Constitution takes precedence (requiring DB persistence), and the Spec must be corrected.

**Version**: 2.0.0 | **Ratified**: 2025-12-28 | **Last Amended**: 2025-12-28