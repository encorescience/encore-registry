"""Tests for tools/runner/run_requests.py: reading run requests and ordering the queue."""

from __future__ import annotations

import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "tools" / "runner"))

import run_requests as rr  # noqa: E402

STEER = {"bendichter", "pauladkisson"}


def body(dataset="000147", version="draft", published="_No response_", why="Fixed the units."):
    return (f"### Dataset\n\n{dataset}\n\n### Version\n\n{version}\n\n"
            f"### Published version\n\n{published}\n\n### Why\n\n{why}\n")


def issue(number=1, author="bendichter", labels=(), created="2026-10-22T10:00:00Z", **form):
    return {"number": number, "author": {"login": author}, "labels": [{"name": x} for x in labels],
            "createdAt": created, "body": body(**form)}


def labeled(label, who, event="labeled"):
    return {"event": event, "label": {"name": label}, "actor": {"login": who}}


def test_the_form_is_read_by_its_labels():
    answers = rr.form(body(why="Line one.\nLine two."))
    assert answers == {"Dataset": "000147", "Version": "draft", "Published version": "", "Why": "Line one.\nLine two."}


def test_a_request_gives_a_folder_and_a_version():
    assert rr.request(body())[:2] == ("000147", "draft")
    assert rr.request(body(version="latest published"))[:2] == ("000147", "")
    assert rr.request(body(version="the published version below", published="0.260521.2201"))[:2] == \
        ("000147", "0.260521.2201")
    assert rr.request(body(dataset="CRCNS:ret-1"))[0] == "crcns-ret-1"


def test_a_request_is_settled_by_an_attempt_on_its_dataset_made_since():
    # Issue 560: wirth-2017 is the paper of CRCNS:hc-21 and hc-12; a chain from hc-21 merged it, and the request for
    # hc-12 stayed open. The sweep closes a request whose dataset an attempt on main has tested since it was made.
    request = {"body": body(dataset="CRCNS:hc-12", version="latest published"), "createdAt": "2026-11-06T12:00:00Z"}
    assert rr.settled(request) == "wirth-2017-01"
    assert rr.settled(dict(request, createdAt="2099-01-01T00:00:00Z")) is None      # nothing since
    assert rr.settled({"body": body(dataset="not a dataset"), "createdAt": "2026-11-06T00:00:00Z"}) is None


def test_a_request_that_could_reach_the_shell_is_refused():
    for bad in ("000147; rm -rf ~", "$(curl x)", "000147 draft", ""):
        assert rr.request(body(dataset=bad))[2], bad
    assert rr.request(body(version="the published version below", published="draft; echo"))[2]
    assert rr.request(body(version="something else"))[2]


def test_a_label_counts_for_whoever_added_it_last():
    assert rr.last_labeler([labeled("priority", "x"), labeled("priority", "bendichter")], "priority") == "bendichter"
    assert rr.last_labeler([labeled("priority", "bendichter"), labeled("priority", "y", "unlabeled")], "priority") is None
    assert rr.last_labeler([labeled("approved", "bendichter")], "priority") is None


def test_a_request_from_the_list_is_queued_and_others_wait_for_approval():
    assert rr.state(issue(), [], STEER)[0] == "queued"
    assert rr.state(issue(author="someone"), [], STEER)[0] == "awaiting-approval"
    approved = issue(author="someone", labels=["approved"])
    assert rr.state(approved, [labeled("approved", "pauladkisson")], STEER)[0] == "queued"


def test_steering_labels_from_outside_the_list_are_taken_off():
    new, drop, notes = rr.state(issue(author="someone", labels=["approved", "priority"]),
                                [labeled("approved", "someone"), labeled("priority", "someone")], STEER)
    assert new == "awaiting-approval" and drop == ["approved", "priority"] and len(notes) == 2


def test_running_and_stopped_requests_keep_their_state():
    assert rr.state(issue(labels=["running"]), [], STEER)[0] == "running"
    assert rr.state(issue(labels=["needs-you"]), [], STEER)[0] == "needs-you"
    assert rr.state(issue(labels=["running"], dataset="nope!"), [], STEER)[0] == "invalid"


def test_priority_runs_first_then_the_oldest():
    a = issue(1, labels=["queued"], created="2026-10-22T09:00:00Z")
    b = issue(2, labels=["queued", "priority"], created="2026-10-22T11:00:00Z")
    c = issue(3, labels=["queued"], created="2026-10-22T08:00:00Z")
    d = issue(4, labels=["awaiting-approval"], created="2026-10-22T07:00:00Z")
    assert [i["number"] for i in rr.order([a, b, c, d])] == [2, 3, 1]


def record(id, date, dandiset, version, **more):
    return {"id": id, "date": date, "datasets": [{"archive": "dandi", "id": dandiset, "version": version}], **more}


def test_a_dandiset_published_again_since_its_last_attempt_is_found():
    records = [record("a-2026-01", "2026-11-04", "000620", "0.261019.2000"),      # published again a month later
               record("b-2023-01", "2026-10-22", "000037", "0.230426.0054"),      # read an older version on purpose
               record("c-2026-01", "2026-10-01", "001933", "0.260825.1457"),
               record("c-2026-02", "2026-12-05", "001933", "0.261203.1325"),      # the repeat has read the new one
               record("d-2026-01", "2026-10-19", "001888", "draft"),              # read the draft, since published
               record("e-2026-01", "2026-10-19", "000001", "0.200101.0000", deprecated=True),
               {"id": "f-2020-01", "date": "2026-11-01", "datasets": [{"archive": "crcns", "id": "hc-3", "version": "1"}]}]
    latest = {"000620": "0.261204.0247", "000037": "0.240209.1623", "001933": "0.261203.1325",
              "001888": "0.261119.1736", "000001": "0.261201.0000", "002000": "0.261201.0000"}
    assert rr.republished(latest, records) == [
        {"dandiset": "000620", "version": "0.261204.0247", "attempt": "a-2026-01", "date": "2026-11-04",
         "read": "0.261019.2000"},
        {"dandiset": "001888", "version": "0.261119.1736", "attempt": "d-2026-01", "date": "2026-10-19", "read": "draft"}]
    assert rr.version_date("0.261203.1528") == "2026-12-03" and rr.version_date("draft") == ""


def test_an_automatic_request_reads_as_a_request_and_is_queued_without_approval():
    item = {"dandiset": "000620", "version": "0.261204.0247", "attempt": "a-2026-01", "date": "2026-11-04",
            "read": "0.261019.2000"}
    assert rr.request(rr.rerun_body(item)) == ("000620", "0.261204.0247", [])
    filed = {"number": 9, "author": {"login": "app/github-actions"}, "labels": [], "body": rr.rerun_body(item)}
    assert rr.state(filed, [], STEER)[0] == "queued"
    assert rr.state(dict(filed, author={"login": "someone"}), [], STEER)[0] == "awaiting-approval"
