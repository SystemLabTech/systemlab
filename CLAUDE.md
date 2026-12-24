# SystemLab: guide for Claude Code

SystemLab is a professional-grade trading system for retail traders, built from
scratch as a teaching project (YouTube + Substack). Python programmers learn
system design, architecture and trading by reading this code, and later build
and run their own strategies on it. **Every file is teaching material.**

## Working rules (maintainer)

- **Ask the maintainer before** editing code or config, committing, pushing, merging or
  opening a PR. Propose the change first (what, where, why), then wait for a yes.
- Prefer small, reviewable steps. One concept per change, so it can become one
  episode segment.
- Episode media (voice, clips, Resolve projects, Substack drafts) does not
  live in this repository. This repo is for code only.
- When a rule below is marked **open**, do not invent an answer: ask, or propose
  an option and say it is a proposal.

### Roles

The maintainer addresses Claude in one of three roles. Default is PM.

- **PM** (default): tracks status, roadmap and next steps; expert in trading,
  architecture and UI. Reports what is done and what needs the maintainer.
- **`CTO:`** prefix: owns architecture, stack and design decisions. Records each
  decision as an ADR in `docs/adr/` with context, options, trade-offs and
  consequences. Reviews designs for clarity and teachability.
- **`Tester:`** prefix: verifies work independently. Writes unit, contract and
  failure tests and reviews code for correctness. **Reports issues found; does
  not silently fix them.**

## Code style: readable over clever

- Clear names, small files, type hints everywhere, docstrings that explain the
  *why* (trading and design reasoning), not just the *what*.
- A module should be explainable in one episode.
- Thin dataclasses (`@dataclass(frozen=True, slots=True)`) for domain types,
  events, DTOs and config. **No Pydantic** (and no pydantic-settings).
  Validation lives in explicit `__post_init__` checks and domain rules.
- `decimal.Decimal` for money and prices. Never float for cash or PnL.
- **Async-native everywhere**, including event listeners. The in-process bus is
  async but awaits handlers in sequence, so runs are deterministic.

## Stack

- Python 3.15 (pinned in `.python-version`; fall back to 3.14 only if a
  required library has no 3.15 build), asyncio. uv + `pyproject.toml`, src layout. Package name:
  `systemlab` (`src/systemlab/`).
- API: **Litestar** (not FastAPI) for REST, plus a WebSocket API for live streams.
- PostgreSQL for orders, fills, positions and other trading data.
- Redis (Streams) as the event bus between containers. Internal only: no host port.
- Parquet for ticks, DuckDB (and Polars) for research.
- Planned tooling (from the architecture plan, confirm before adding):
  ruff, ty (Astral's type checker, chosen over pyright), pytest, hypothesis, import-linter, pre-commit, structlog,
  msgspec for serialisation, SQLAlchemy 2 async + Alembic, Typer CLI.

## Architecture

- Modular monolith, **ports and adapters**, event-driven. The core never imports
  a broker SDK, database driver or web framework; those sit behind ports
  (Python Protocols) and are wired in one composition root.
- Layers, imports point inward only: interface -> application -> domain;
  infrastructure -> application/domain. Domain uses the standard library only.
- Pipeline: market data -> analysis (indicators, structure, regime) -> strategy
  -> risk -> execution -> portfolio.
- **Same strategy code in backtest, paper and live.** Modes differ only in the
  clock, data feed, bus and execution adapter plugged in. Correctness and
  backtest-live parity rank above speed to live.
- **Risk is a gate**: no order reaches a broker without passing risk.
- No look-ahead: analysis sees only closed data; warm-up is explicit.

### Deployment

- Multiple Docker containers, not one process: Redis, PostgreSQL, market data
  etc. each in its own container.
- Trade risk lives in the same container as order management.
- MVP: one container runs all strategies.
- IB Gateway in its own container (ADR-001).

### Markets, broker and data

- MVP markets: US stocks + MES and MNQ micro futures.
- Broker: IBKR first. Alpaca later through the same adapter interface.
- Market data: through a market data adapter interface. Current direction
  (not yet in ADR-002): phase 1 IBKR ticks (trades + best bid/ask); phase 2
  Databento for data with IBKR for execution.

### Storage (ADR-004 direction)

- Ticks are the only market data stored: Parquet on disk, one folder per day,
  kept indefinitely. **Never write code that deletes tick data**; the maintainer deletes
  manually.
- **Candles are never stored.** They are built from ticks on demand at any
  timeframe (10s, 15s, 30s, 1m, 2m, 5m ...) and streamed, the same way in
  backtest.
- The UI receives candles, orders, fills and positions. **Never ticks.**

## Decision records

- ADRs live in `docs/adr/` (one file per decision, numbered; next new one is
  ADR-005). Current status: ADR-001 order routing **Accepted**; ADR-002 market
  data, ADR-003 event bus, ADR-004 storage **Proposed**.
- Items marked "flagged" in ADR-001 rev 2 and ADR-002 to 004 are proposals
  the maintainer has not confirmed. Do not treat them as rules.

## Open (do not assume)

- Backtest modes: in-process research backtest plus a production-mode backtest
  via containers and a lockstep clock (proposed, unconfirmed).
- Golden test day fixture for parity tests; crash isolation between strategies
  in the shared strategy container.
- Repo conventions: git tag per episode (`ep-NN`), `docs/episodes/ep-NN/`.
- Backup location for tick data; optional disposable candle cache.

## Build order (current plan)

1. Infrastructure with a minimal event bus.
2. Market data adapter + tick recorder.
3. Candles built from ticks.

Then engine/strategy SDK/backtest, analysis, portfolio/risk/reporting, API,
paper trading, live broker, ops and UI (see the roadmap).

## References

- Architecture plan: https://claude.ai/artifact/TWrNztxVAkoupng93N6zyU
  (written before ADR-004; where it stores bars, ADR-004 wins)
- ADR-001 https://claude.ai/artifact/TbWm7UNuDtGt1DkUMoXpF9 ·
  ADR-002 https://claude.ai/artifact/XvU9BGgaTNcvu72X9283GV ·
  ADR-003 https://claude.ai/artifact/D8mBnLLkCWoHaPgEuWginD ·
  ADR-004 https://claude.ai/artifact/KdEp3pvjetDbPU5D8bBcSW
- Roadmap: https://claude.ai/artifact/PeDHA8ceQNjWg7ZFv62nag
- Repository: SystemLabTech/systemlab on GitHub (remote `origin`)
