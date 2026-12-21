# TradingOS

**An agentic research, strategy-validation, portfolio-intelligence and risk-management workbench for traders.**

> Status: early research and executable prototype. Not a live trading system; not investment advice.

## Product thesis

TradingOS aims to help traders move through a disciplined workflow:

**Understand the market → formulate a hypothesis → validate it → size and monitor risk → review outcomes → improve the process.**

The thesis is that a trustworthy, auditable workflow may be more valuable than another opaque signal generator. This remains a hypothesis to validate with customer evidence and willingness-to-pay tests.

## Initial discovery market

India-based self-directed traders are the initial research focus, with Nifty and Bank Nifty as candidate instruments. The architecture should not be permanently restricted to one geography or asset class.

Research baseline: [Market findings — 21 December 2026](docs/research-findings-2026-12-21.md).

## Current prototype

The repository now contains a small Python foundation:

- Deterministic risk helpers: position sizing, max drawdown and gross exposure.
- A close-signal / next-open-fill backtest reference engine with explicit fees and slippage.
- An append-only JSONL decision journal.
- Unit tests for the initial risk and backtest behaviours.

This is a foundation for research and testing, not a production backtester. It does not model options Greeks, margin, corporate actions, market impact, partial fills, exchange microstructure or broker-specific order rules.

## Quick start

Requires Python 3.11 or newer.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest
```

On Windows PowerShell, activate with:

```powershell
.venv\\Scripts\\Activate.ps1
```

## Proposed MVP workflow

1. Create a falsifiable trading hypothesis with entry, exit and invalidation rules.
2. Attach source URLs, timestamps and market-data provenance.
3. Run reproducible historical tests with costs and out-of-sample evaluation.
4. Calculate risk and exposure using deterministic code.
5. Record planned versus actual decisions and review outcomes.
6. Use bounded AI agents to organise evidence, explain results and challenge assumptions.

## Non-negotiable design principles

- Deterministic risk controls are independent of language-model output.
- Simulation and paper trading first; no autonomous live order placement in the MVP.
- No guaranteed returns, profit claims or fabricated backtest performance.
- Research claims carry sources, timestamps and limitations.
- Backtests account for fees, slippage, data quality and look-ahead/selection bias.
- Agents expose assumptions, uncertainty and tool outputs.
- Secrets and broker credentials must never be committed.

## Repository map

- `docs/research-findings-2026-12-21.md` — evidence-led market and competitor baseline.
- `docs/validation-interview-guide.md` — customer discovery protocol.
- `docs/product-requirements.md` — initial MVP requirements.
- `docs/architecture.md` — system boundaries.
- `docs/roadmap.md` — staged delivery plan.
- `src/tradingos/` — Python domain foundation.
- `tests/` — initial automated tests.

## Development status and next gates

The code is an initial scaffold. Before calling it reliable, run the test suite in CI, add data validation and backtest-bias checks, and test against independently verified fixtures. Before choosing a commercial wedge, conduct interviews and pricing validation across trader segments.

## Safety

Trading involves risk, including the possibility of losing all capital committed. TradingOS is intended as decision-support and research software. Model-generated outputs are not reliable trading signals by default. Users remain responsible for decisions and applicable obligations.

## License

The repository license must be confirmed before public distribution or accepting outside contributions. Check every dependency, dataset and API's terms separately.
