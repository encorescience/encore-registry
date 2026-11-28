"""Tests for tools/build_physionet_targets.py: how projects are named, which are refused, and what a target holds."""

from __future__ import annotations

import hashlib
import io
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "tools"))

import build_physionet_targets as tool  # noqa: E402


@pytest.mark.parametrize("text, expected", [
    ("osv", ("osv", "", "")),
    ("PHYSIONET:sleep-accel", ("sleep-accel", "", "")),
    ("sleep-accel/1.0.0", ("sleep-accel", "1.0.0", "")),
    ("inipdmsa/1.0=10.1371/journal.pone.0214364", ("inipdmsa", "1.0", "10.1371/journal.pone.0214364")),
    ("https://physionet.org/content/plantar/1.0.0/=https://doi.org/10.1371/journal.pone.0195309",
     ("plantar", "1.0.0", "10.1371/journal.pone.0195309")),
    ("https://physionet.org/content/osv/", ("osv", "", "")),
    ("https://www.physionet.org/files/osv/1.0.0/RECORDS", ("osv", "1.0.0", "")),
])
def test_the_physionet_builder_takes_a_slug_a_version_or_a_page(text, expected):
    assert tool.parse(text) == expected


@pytest.mark.parametrize("text", ["https://zenodo.org/records/3924718", "10.13026/hmhs-py35", "two words"])
def test_anything_else_is_refused(text):
    with pytest.raises(SystemExit):
        tool.parse(text)


def test_only_an_open_project_with_no_agreement_to_sign_can_be_a_target():
    assert tool.refuse({"access_policy": "Open", "dua": None}) == ""
    for policy in ("Restricted", "Credentialed", "Contributor Review"):
        assert policy in tool.refuse({"access_policy": policy, "dua": None})
    assert "data use agreement" in tool.refuse({"access_policy": "Open", "dua": {"name": "An agreement"}})


def test_checksums_are_read_as_sha256sum_writes_them():
    a, b = "a" * 64, "B" * 64
    assert tool.checksums(f"{a} RECORDS\n{b}  data/a file.csv\n\n") == [("RECORDS", a), ("data/a file.csv", b.lower())]
    with pytest.raises(SystemExit):
        tool.checksums("<html>Not Found</html>")


def published(**changes) -> list[dict]:
    old = {"slug": "osv", "version": "1.0.0", "title": "Oxygen  saturation", "publish_date": "2017-06-01",
           "version_doi": "10.13026/C2OLD", "core_doi": "10.13026/core-0001", "is_latest_version": False,
           "abstract": "<p>Pulse&nbsp;oximetry of <i>36</i> people.</p>", "license": {"name": "ODC-By"}, "dua": None,
           "resource_type": "Database", "access_policy": "Open", "topics": ["spo2", "entropy"]}
    new = {**old, "version": "1.0.1", "publish_date": "2018-01-01", "version_doi": "10.13026/NEW1-0001",
           "is_latest_version": True, **changes}
    return [new, old, {**old, "slug": "other"}]


def offline(monkeypatch, files: dict[str, bytes], in_bucket: bool = True) -> list[str]:
    """Answer the builder's requests from `files`, and return the list of addresses it asked for."""
    sums = "".join(f"{hashlib.sha256(data).hexdigest()} {path}\n" for path, data in files.items()).encode()
    asked = []

    def fetch(url, method="GET"):
        asked.append(f"{method} {url}")
        path = url.split("/files/osv/", 1)[-1].split("/", 1)[-1]
        body = io.BytesIO(sums if path == "SHA256SUMS.txt" else files[path])
        body.headers = {"Content-Length": str(len(body.getvalue()))}
        return body

    monkeypatch.setattr(tool, "fetch", fetch)
    monkeypatch.setattr(tool, "bucket_sizes", lambda slug, version: {p: len(d) for p, d in files.items()} if in_bucket else {})
    monkeypatch.setattr(tool, "title_of", lambda doi: ("A paper", False))
    return asked


def test_a_target_pins_the_latest_version_with_every_file_its_size_and_sha256(monkeypatch):
    files = {"RECORDS": b"a\n", "data/a.csv": b"1,2\n"}
    offline(monkeypatch, files)
    t = tool.target("osv=10.3389/fphys.2017.00555", published())
    assert (t["id"], t["published_version"], t["doi"]) == ("osv", "1.0.1", "10.13026/new1-0001")
    assert t["url"] == "https://physionet.org/content/osv/1.0.1/" and t["versions"] == ["1.0.0", "1.0.1"]
    assert t["version_dois"] == ["10.13026/core-0001", "10.13026/c2old", "10.13026/new1-0001"]
    assert t["name"] == "Oxygen saturation" and t["description"] == "Pulse oximetry of 36 people."
    assert t["files"] == [{"path": p, "size": len(d), "sha256": hashlib.sha256(d).hexdigest()} for p, d in files.items()]
    assert t["asset_count"] == 2 and t["data_standards"] == ["CSV", "no extension"]
    assert t["checksums"]["url"] == "https://physionet.org/files/osv/1.0.1/SHA256SUMS.txt" and len(t["checksums"]["sha256"]) == 64
    assert t["papers"] == [{"doi": "10.3389/fphys.2017.00555", "title": "A paper", "relation": "given",
                            "resource_type": "JournalArticle", "preprint": False}]
    assert tool.target("osv/1.0.0", published())["doi"] == "10.13026/c2old"


def test_a_project_the_bucket_does_not_hold_gets_its_sizes_from_head_requests(monkeypatch):
    asked = offline(monkeypatch, {"a.csv": b"1,2\n"}, in_bucket=False)
    t = tool.target("osv", published())
    assert t["files"][0]["size"] == 4 and "HEAD https://physionet.org/files/osv/1.0.1/a.csv" in asked


@pytest.mark.parametrize("changes", [{"access_policy": "Credentialed"}, {"access_policy": "Restricted"},
                                     {"access_policy": "Contributor Review"}, {"dua": {"name": "An agreement"}}])
def test_a_project_that_is_not_open_is_refused_before_any_file_is_read(monkeypatch, changes):
    asked = offline(monkeypatch, {"a.csv": b"1"})
    with pytest.raises(SystemExit, match="not open access"):
        tool.target("osv", published(**changes))
    assert asked == []


def test_an_unknown_project_or_version_is_refused(monkeypatch):
    offline(monkeypatch, {"a.csv": b"1"})
    with pytest.raises(SystemExit, match="not a published project"):
        tool.target("nothing-here", published())
    with pytest.raises(SystemExit, match="no version 9.9"):
        tool.target("osv/9.9", published())


def test_verify_fails_on_a_file_that_does_not_match_its_listed_sha256(monkeypatch):
    files = {"a.csv": b"1,2\n"}
    offline(monkeypatch, files)
    assert tool.target("osv", published(), verify_mb=1)["files"][0]["size"] == 4
    files["a.csv"] = b"1,3\n"                      # the file changed after its checksum was listed
    real = tool.fetch
    listed = hashlib.sha256(b"1,2\n").hexdigest()
    monkeypatch.setattr(tool, "fetch", lambda url, method="GET": io.BytesIO(f"{listed} a.csv\n".encode())
                        if url.endswith("SHA256SUMS.txt") else real(url, method))
    with pytest.raises(SystemExit, match="not the listed"):
        tool.target("osv", published(), verify_mb=1)
