"""SystemLab: a professional-grade trading system for retail traders.

Built from scratch, in the open, as a teaching project: every module is meant
to be read. See README.md for what exists so far.
"""

from importlib.metadata import version

# Read from the installed package, so the version lives in one place:
# pyproject.toml. If this fails, the package was not installed (run `uv sync`).
__version__: str = version("systemlab")
