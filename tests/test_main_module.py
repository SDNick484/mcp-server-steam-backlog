"""``python -m steam_backlog_mcp`` is the command line the service is started with."""

from __future__ import annotations

import subprocess
import sys

from steam_backlog_mcp import __version__


def test_python_dash_m_runs_the_cli() -> None:
    done = subprocess.run(
        [sys.executable, "-m", "steam_backlog_mcp", "--version"], capture_output=True, text=True, timeout=60
    )
    assert done.returncode == 0, done.stderr
    # The build commit follows the version: "unknown" outside a `git archive`.
    assert done.stdout.strip().startswith(f"mcp-server-steam-backlog {__version__} (")
