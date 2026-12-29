"""Execute an entry's notebooks for the check (.github/workflows/check.yml), and again after a wait when they stopped
only because a data server was unavailable.

    python tools/run_entry.py entries/<name> [--max-minutes N] [--timeout N]

The options are those of `tools/entry.py run`, which does the work. On 2026-12-28 two finished attempts were stopped at
this check by a download that timed out (garavaglia-2021) and by "HTTP Error 503: Backend.max_conn reached"
(huang-2025), and passed when a person ran the check again. A run is repeated when each notebook that failed ended in
such an error (`unavailable`). Any other failure stops at once, as do a notebook over its time limit and an environment
that does not build. The whole entry is run again, so that a pass is still one clean run of all its notebooks.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WAITS = (300, 900)      # seconds before the second run and the third
BUDGET = 280 * 60       # seconds for all the runs and waits: the job stops at 300 minutes, and setting up takes some

ANSI = re.compile(r"\x1b\[[0-9;]*m")
# The line a traceback ends with: the exception's name, perhaps with its module, and its message.
RAISED = re.compile(r"^(?:\w+\.)*\w*(?:Error|Exception|Timeout|Disconnected|IncompleteRead|BrokenProcessPool|SystemExit"
                    r"|KeyboardInterrupt)(?::|$)", re.M)
STATUS = r"(?:429|50[0234])\b"      # too many requests; the server failed, or one behind it did
UNAVAILABLE = re.compile("|".join([
    rf"HTTP Error {STATUS}", rf"\b{STATUS} (?:Client|Server) Error", rf"\b(?:status(?:[ _]code)?|HTTP)[ =:]*{STATUS}",
    rf"ClientResponseError: {STATUS}", r"too many requests", r"service unavailable", r"bad gateway",
    r"gateway time-?out", r"max_conn", r"max retries exceeded",
    r"urlopen error .*timed out", r"\b(?:Connect|Read)Timeout", r"FSTimeoutError",
    r"TimeoutError: .*(?:timed out|connection)",
    r"connection (?:was )?(?:reset|refused)", r"Connection(?:Reset|Refused)Error", r"(?:Remote|Server)Disconnected",
    r"IncompleteRead", r"temporary failure in name resolution", r"network is unreachable"]), re.I)


def last_error(stderr: str) -> str:
    """The error a notebook ended in: the last exception its traceback names, with its message."""
    text = ANSI.sub("", stderr or "")
    raised = list(RAISED.finditer(text))
    return text[raised[-1].start():] if raised else ""


def unavailable(stderr: str) -> bool:
    """Whether a notebook ended because a server it reads from was unavailable, busy or out of reach. The error it
    ended in decides, not one named earlier in its output, which the notebook may have handled."""
    error = last_error(stderr)
    return bool(UNAVAILABLE.search(error)) and not re.match(r"\S*CellTimeoutError", error)


def written(result: Path) -> int | None:
    return result.stat().st_mtime_ns if result.is_file() else None


def failures(result: Path, before: int | None) -> list[dict]:
    """The notebooks that failed in the run just made; none when it stopped before it wrote `result`, which is then
    an earlier run's, written at `before`, or absent."""
    if written(result) == before:
        return []
    try:
        return [r for r in json.loads(result.read_text())["results"] if not r["ok"]]
    except (OSError, ValueError, KeyError):
        return []


def main(argv: list[str]) -> int:
    if not argv or argv[0].startswith("-"):
        raise SystemExit(__doc__)
    name = Path(argv[0]).name
    result = ROOT / "executed" / name / "result.json"
    began = time.monotonic()
    for wait in (*WAITS, None):
        before, started = written(result), time.monotonic()
        code = subprocess.run([sys.executable, "tools/entry.py", "run", *argv], cwd=ROOT).returncode
        if code == 0:
            return 0
        failed = failures(result, before)
        if not failed or not all(unavailable(r["error"]) for r in failed):
            return code
        errors = "; ".join(f"{r['notebook']}: {last_error(r['error']).splitlines()[0][:200]}" for r in failed)
        now = time.monotonic()
        if wait is None:
            print(f"::error::{name}: a data server was still unavailable on run {len(WAITS) + 1} ({errors})")
        elif now - began + wait + (now - started) > BUDGET:
            print(f"::error::{name}: a data server was unavailable, and there is no time to run it again ({errors})")
            return code
        else:
            print(f"::warning::{name}: a data server was unavailable; running it again in {wait // 60} minutes "
                  f"({errors})", flush=True)
            time.sleep(wait)
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
