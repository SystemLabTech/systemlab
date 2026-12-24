# SystemLab

A professional-grade trading system for retail traders, built from scratch in
the open as a teaching project. Python programmers learn system design,
architecture and trading by reading the code, one episode at a time on
YouTube and Substack. When it is complete, you build and run your own
strategies on it.

- Markets (MVP): US stocks and the MES and MNQ micro futures.
- Broker: Interactive Brokers first, Alpaca later through the same adapter.
- Design: ports and adapters, event-driven, the same strategy code in
  backtest, paper and live.

## Quick start

You need [uv](https://docs.astral.sh/uv/). It installs the right Python
(3.15) by itself.

```shell
git clone https://github.com/SystemLabTech/systemlab.git
cd systemlab
uv sync                       # build the environment from uv.lock
uv run pre-commit install     # run the checks before every commit

uv run ruff check             # lint
uv run ruff format --check    # formatting
uv run ty check               # types
uv run pytest                 # tests
```

All four pass on a fresh clone. If one does not, that is a bug: please open an
issue.

## Status

Phase 1, Foundations. The project skeleton and its checks exist; no trading
code yet (tag `ep-05`).

## Licence

Apache License 2.0, see [LICENSE](LICENSE).
