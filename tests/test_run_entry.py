"""tools/run_entry.py: a check's run is repeated when a data server was unavailable, and only then."""
import json
import os
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import run_entry  # noqa: E402

BUSY = ("nbclient.exceptions.CellExecutionError: An error occurred while executing the following cell:\n------------\n"
        "x = load()\n------------\n\n\x1b[31mHTTPError\x1b[39m: HTTP Error 503: Backend.max_conn reached\n")


@pytest.mark.parametrize("error", [
    "HTTPError: HTTP Error 503: Backend.max_conn reached",
    "URLError: <urlopen error timed out>",
    "URLError: <urlopen error [Errno 104] Connection reset by peer>",
    "URLError: <urlopen error [Errno -3] Temporary failure in name resolution>",
    "TimeoutError: The read operation timed out",
    "requests.exceptions.HTTPError: 502 Server Error: Bad Gateway for url: https://example.org/x",
    "requests.exceptions.HTTPError: 429 Client Error: Too Many Requests for url: https://example.org/x",
    "requests.exceptions.ReadTimeout: HTTPSConnectionPool(host='example.org', port=443): Read timed out.",
    "http.client.RemoteDisconnected: Remote end closed connection without response",
    "http.client.IncompleteRead: IncompleteRead(100 bytes read, 28 more expected)",
    "aiohttp.client_exceptions.ClientResponseError: 503, message='Service Unavailable'",
    "RuntimeError: could not read a.nwb\nafter 3 tries: HTTP Error 504: Gateway Time-out",
])
def test_an_unavailable_server(error):
    assert run_entry.unavailable(BUSY.replace("HTTP Error 503: Backend.max_conn reached", "x") + error + "\n")


@pytest.mark.parametrize("error", [
    "", "AssertionError: 503 units, 429 expected",
    "HTTPError: HTTP Error 404: Not Found", "HTTPError: HTTP Error 403: Forbidden",
    "ValueError: shapes (502,) and (504,) differ",
    "concurrent.futures.process.BrokenProcessPool: A process in the pool was terminated abruptly",
    "took 130 minutes; the limit is 120",
    "nbclient.exceptions.CellTimeoutError: A cell timed out while it was being executed, after 7200 seconds.\n"
    "The message was: Cell execution timed out.\nurlopen(url)  # ReadTimeout",
    # An unavailable server the notebook got past, and then another error.
    "HTTPError: HTTP Error 503: Backend.max_conn reached\n\nKeyError: 'spike_times'",
    "HTTPError: HTTP Error 503: Backend.max_conn reached\n\nBrokenProcessPool: A process in the process pool was "
    "terminated abruptly while the future was running or pending.",
])
def test_another_failure(error):
    assert not run_entry.unavailable(error)


@pytest.fixture
def check(monkeypatch, tmp_path):
    """Runs main() with entry.py's runs replaced by `runs`: each the errors of its notebooks (None: passed), or a bare
    exit code for a run that wrote no result. Returns the exit code, the runs made and the seconds waited."""
    def go(*runs, took=60):
        clock, made, waits = [0.0], [], []
        result = tmp_path / "executed" / "x-2020" / "result.json"
        result.parent.mkdir(parents=True, exist_ok=True)

        def run(cmd, cwd):
            made.append(cmd[1:])
            clock[0] += took
            errors = runs[len(made) - 1]
            if isinstance(errors, int):
                return SimpleNamespace(returncode=errors)
            result.write_text(json.dumps({"results": [{"notebook": f"{i}.ipynb", "ok": e is None, "error": e}
                                                      for i, e in enumerate(errors)]}))
            stamp = len(made) * 10**9
            os.utime(result, ns=(stamp, stamp))
            return SimpleNamespace(returncode=int(any(errors)))

        def sleep(s):
            waits.append(s)
            clock[0] += s
        monkeypatch.setattr(run_entry, "ROOT", tmp_path)
        monkeypatch.setattr(run_entry.subprocess, "run", run)
        monkeypatch.setattr(run_entry.time, "sleep", sleep)
        monkeypatch.setattr(run_entry.time, "monotonic", lambda: clock[0])
        return run_entry.main(["entries/x-2020", "--timeout", "7200"]), made, waits
    return go


def test_a_pass_is_run_once(check):
    code, made, waits = check([None, None])
    assert (code, waits) == (0, [])
    assert made == [["tools/entry.py", "run", "entries/x-2020", "--timeout", "7200"]]


def test_an_unavailable_server_is_tried_again(check):
    assert check([None, BUSY], [None, None])[0::2] == (0, [300])
    assert check([BUSY], [BUSY], [None])[0::2] == (0, [300, 900])


def test_it_gives_up_after_the_third_run(check, capsys):
    code, made, _ = check([BUSY], [BUSY], [BUSY])
    assert (code, len(made)) == (1, 3)
    assert "::error::x-2020: a data server was still unavailable" in capsys.readouterr().out


def test_another_failure_is_not_tried_again(check):
    assert len(check([BUSY, "KeyError: 'x'"])[1]) == 1


def test_an_earlier_runs_result_is_not_taken_for_this_ones(check):
    # The second run builds no environment, and writes no result.
    code, made, _ = check([BUSY], 1)
    assert (code, len(made)) == (1, 2)


def test_there_must_be_time_for_another_run(check):
    code, made, waits = check([BUSY], took=150 * 60)
    assert (code, len(made), waits) == (1, 1, [])
