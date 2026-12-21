# Product Requirements — TradingOS MVP

**Status:** draft; validate with target users before treating as committed scope.

## Product goal

Help a trader research, document, test and review trading decisions with transparent evidence and independent risk controls.

## MVP user

An active self-directed trader who uses a repeatable set of instruments and wants a more disciplined research and review process. India and index derivatives are an initial discovery focus, not a permanent product restriction.

## Functional requirements

### P0 — required for first useful release
- Create and version a trading hypothesis with entry logic, exit logic, timeframe, assumptions and invalidation conditions.
- Attach source URLs and timestamps to research notes.
- Import sample or user-provided historical data with clear provenance.
- Run a basic historical simulation with fees and configurable slippage assumptions.
- Report trade count, return, drawdown, exposure and basic risk statistics with caveats.
- Maintain a journal of simulated trades and decisions.
- Provide a deterministic pre-trade risk check.
- Export experiment results and journal records.

### P1 — after MVP validation
- Compare strategy versions and out-of-sample periods.
- Add portfolio-level concentration and correlation analysis.
- Add event and market context summaries with citations.
- Add broker data read-only integration where permitted.
- Add team workspaces and audit history.

### Explicitly out of scope for MVP
- Autonomous live order placement.
- Guaranteed-profit or predictive-performance claims.
- Unsupervised strategy deployment.
- Advice that assumes a user's financial circumstances.

## Non-functional requirements

- Reproducible experiments and versioned inputs.
- Clear separation between probabilistic agent outputs and deterministic calculations.
- Secure handling of credentials; secrets never stored in source control.
- Logging sufficient to reconstruct agent actions and user approvals.
- Graceful handling of missing, stale or malformed data.
- Test coverage for risk calculations and data transformations.

## Acceptance criteria

A user can create a hypothesis, run a documented simulation on sample data, inspect assumptions and limitations, review risk metrics, and save a journal entry. A second run with identical inputs produces the same deterministic results.

## Success measures

Measure activation, repeat usage, time to complete research, experiment reproducibility, journal review completion and willingness to pay. Do not use simulated returns as evidence of customer value.
