"""The registry's tests need the protocol: laid over the checkout (tools/protocol.sh), or installed with the
encore-science package at the version protocol.lock names (tools/use_protocol.py)."""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def pytest_configure(config):
    sys.path.insert(0, str(ROOT / "tools"))
    try:
        import use_protocol  # noqa: F401
    except SystemExit as stop:
        pytest.exit(str(stop), returncode=4)
