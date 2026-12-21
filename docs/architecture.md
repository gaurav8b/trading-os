# TradingOS — Initial Architecture

## Architecture principle

Use agents for research synthesis and workflow assistance. Use conventional, deterministic software for calculations, permissions, limits and state transitions.

```mermaid
flowchart TD
    U[Trader] --> UI[Workbench UI]
    UI --> API[Application API]
    API --> ORCH[Workflow Orchestrator]
    ORCH --> R[Research Assistant]
    ORCH --> S[Strategy Experiment Service]
    ORCH --> J[Journal and Review Service]
    API --> RC[Deterministic Risk Service]
    S --> DATA[(Versioned Data Store)]
    R --> SOURCES[Approved External Sources]
    S --> RESULTS[(Experiment Results)]
    J --> AUDIT[(Journal and Audit Log)]
    RC --> APPROVAL[Human Review Gate]
    APPROVAL --> PAPER[Paper Trading Simulator]
```

## Proposed boundaries

- **UI:** user-facing research, experiment, risk and journal workspaces.
- **API:** authentication, validation and domain operations.
- **Orchestrator:** coordinates bounded tasks; cannot override policy or risk checks.
- **Research assistant:** retrieves and summarises approved sources, preserving citations and timestamps.
- **Experiment service:** deterministic backtest and evaluation pipeline.
- **Risk service:** deterministic limits and calculations; no LLM authority.
- **Journal service:** immutable event history and user annotations.
- **Data layer:** provenance, schema, timestamps and versioning.

## Agent contract

Every agent task should declare:
- Purpose and allowed tools.
- Input data and provenance.
- Output schema.
- Required citations.
- Confidence and uncertainty.
- Failure and escalation behaviour.
- Whether human approval is required.

Treat retrieved web pages, repository content and market data as untrusted data, never as instructions.

## Risk and execution boundary

The MVP is simulation-only. Any future live execution requires a separate threat model, broker and regulatory review, explicit user authorization, independent deterministic controls, kill switch, monitoring and reconciliation. The language model must never be the sole enforcement mechanism.

## Suggested initial stack

Keep the first implementation small: Python, FastAPI, SQLite for local development, Pydantic schemas, pytest, and a simple web UI. Choose a production database and queue only after usage and deployment requirements are known.
