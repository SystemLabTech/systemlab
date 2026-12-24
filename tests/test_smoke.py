"""Smoke test: the package installs, imports and knows its own version.

Tiny on purpose. If this fails, nothing else can pass, so it is the first
thing to check on a new machine.
"""

import systemlab


def test_package_imports_and_has_a_version() -> None:
    assert isinstance(systemlab.__version__, str)
    assert systemlab.__version__  # not empty
