"""Tests for tools/build_site.py: the dashboard built from the registry's files."""

from __future__ import annotations

import html
import json
import re
import sys
import urllib.parse
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "tools"))

import build_site as site  # noqa: E402
import use_protocol  # noqa: E402

OUTCOMES = [{"claim": "a", "outcome": "reproduced"}, {"claim": "b", "outcome": "blocked"}]


def verification(kind, agreed):
    return {"date": "2026-10-13", "kind": kind,
            "results": [{"claim": c, "agrees": c in agreed} for c in ("a", "b")]}


def test_an_unverified_attempt_only_runs():
    assert site.tier_of({"outcomes": OUTCOMES}) == "runs"


def test_the_latest_verification_decides_the_tier():
    attempt = {"outcomes": OUTCOMES,
               "verifications": [verification("agent", {"a"}), verification("agent", {"a", "b"})]}
    assert site.tier_of(attempt) == "agent_verified"
    attempt["verifications"].append(verification("person", {"a", "b"}))
    assert site.tier_of(attempt) == "human_verified"


def test_a_later_round_that_reviews_only_some_claims_keeps_the_earlier_verdicts():
    # A third round reviews only the claims whose outcome changed. The verdict on each claim is the one of the last
    # round that reviewed it.
    third = {"date": "2026-10-14", "kind": "agent", "results": [{"claim": "b", "agrees": True}]}
    attempt = {"outcomes": OUTCOMES, "verifications": [verification("agent", {"a"}), third]}
    assert site.tier_of(attempt) == "agent_verified"
    attempt["verifications"][1]["results"][0]["agrees"] = False
    assert site.tier_of(attempt) == "runs"
    # A claim no round agreed on stays unverified, whatever a later round says of the others.
    attempt = {"outcomes": OUTCOMES, "verifications": [verification("agent", {"a"}),
               {"date": "2026-10-14", "kind": "agent", "results": [{"claim": "a", "agrees": True}]}]}
    assert site.tier_of(attempt) == "runs"


def test_the_tier_is_the_weakest_kind_among_the_rounds_that_decide():
    person = {"date": "2026-10-14", "kind": "person", "results": [{"claim": "b", "agrees": True}]}
    attempt = {"outcomes": OUTCOMES, "verifications": [verification("agent", {"a", "b"}), person]}
    assert site.tier_of(attempt) == "agent_verified"


def test_a_verification_that_disagrees_on_any_claim_does_not_count():
    attempt = {"outcomes": OUTCOMES,
               "verifications": [verification("agent", {"a", "b"}), verification("person", {"a"})]}
    assert site.tier_of(attempt) == "runs"


def test_the_overview_counts_the_share_reproduced_over_the_claims_that_could_be_tested():
    line = site.testable_line({"reproduced": 5, "partially_reproduced": 1, "not_reproduced": 2, "blocked": 4})
    assert line == ("8 of the 12 claims examined could be tested on the data as deposited. Of those, 75% reproduced: "
                    "5 in full and 1 in part.")
    # Nothing could be tested: no share of nothing.
    assert "None of the 3 claims" in site.testable_line(
        {"reproduced": 0, "partially_reproduced": 0, "not_reproduced": 0, "blocked": 3})


def broken_links(root: Path) -> list[str]:
    """Internal links and anchors in the built site that do not resolve."""
    pages = sorted(root.rglob("*.html"))
    texts = {page: page.read_text() for page in pages}
    # Each page's anchors, by its resolved path, which is how links are resolved below.
    ids = {page.resolve(): set(re.findall(r'\bid="([^"]+)"', text)) for page, text in texts.items()}
    found: dict[Path, Path | None] = {}   # a resolved link -> the file it reaches, or None

    def reach(target: Path) -> Path | None:
        if target not in found:
            file = target / "index.html" if target.is_dir() else target
            found[target] = file if file.is_file() else None
        return found[target]

    broken = []
    for page, text in texts.items():
        for href in re.findall(r'<a\b[^>]*\bhref="([^"]+)"', text):
            href = href.replace("&amp;", "&")
            if re.match(r"[a-z]+:", href):
                continue                                   # external
            path, _, fragment = href.partition("#")
            path = path.split("?")[0]
            if path.startswith("/"):                       # from the site's root (the 404 page)
                target = reach((root / path.lstrip("/")).resolve())
            else:
                target = reach((page.parent / path).resolve() if path else page.resolve())
            if target is None:
                broken.append(f"{page.relative_to(root)}: {href}")
            elif fragment and target.suffix == ".html" and fragment not in ids.get(target, set()):
                broken.append(f"{page.relative_to(root)}: {href} (no such anchor)")
    return broken


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    out = tmp_path_factory.mktemp("site")
    data = site.collect()
    site.build(data, out)
    return data, out


def test_every_page_is_built(built):
    data, out = built
    for page in ("index.html", "registry/index.html", "journals/index.html", "institutions/index.html",
                 "institutions/details/index.html", "funders/index.html", "labs/index.html",
                 "archives/index.html", "datasets/index.html",
                 "assets/app.css", "assets/list.js", "assets/favicon.svg", "assets/favicon-32.png",
                 "assets/favicon-180.png", "registry.json"):
        assert (out / page).is_file(), page
    for dandiset in {a["key"] for a in data["attempts"]}:
        assert (out / site.page_of(dandiset) / "index.html").is_file()
        api = json.loads((out / "api" / f"{site.page_of(dandiset).rstrip('/')}.json").read_text())
        assert site.key_of(api["dataset"]["archive"], api["dataset"]["id"]) == dandiset and "caution" in api
        assert api["attempts"] and "entries" in api


def test_rows_match_the_attempts(built):
    data, out = built
    current = site.current_attempts(data)
    attempts = [a for atts in current.values() for a in atts if not a.get("deprecated")]
    rows = {kind: json.loads((out / "data" / f"{kind}.json").read_text()) for kind in site.LISTS}
    assert len(rows["datasets"]) == data["queue_counts"]["with_a_paper"]
    assert sum(r["claims"] or 0 for r in rows["datasets"]) == sum(len(a["outcomes"]) for a in attempts)
    # A finding that a later version of its dataset fixed is no longer open (finding_scope).
    assert sum(r["findings"] or 0 for r in rows["datasets"]) == sum(
        1 for a in attempts for f in a["findings"] if f["scope"] != "fixed")
    assert sum(1 for r in rows["datasets"] if r["status"] == "attempted") == len(current)


def test_no_internal_link_is_broken(built):
    _, out = built
    assert broken_links(out) == []


def test_a_replaced_attempts_page_does_not_link_to_findings_the_datasets_page_no_longer_lists(tmp_path):
    # 2026-11-25: senzai-2017-01 found a problem that changes results; once senzai-2017-02 replaced it, its page
    # still linked to that finding's anchor on the dataset's page, which lists the findings of current attempts. The
    # page of an attempt has that attempt's findings now, and links to them there.
    data = site.collect()
    latest = {a["id"] for atts in site.current_attempts(data).values() for a in atts}
    replaced = next(a for a in data["attempts"] if a["id"] not in latest and not a.get("deprecated") and a["findings"])
    replaced["findings"][0]["changes_results"] = True
    site.build(data, tmp_path)
    assert broken_links(tmp_path) == []
    page = (tmp_path / site.attempt_path(data, replaced) / "index.html").read_text()
    assert "changed results" in page or "changes results" in page      # the problem is still named there


def test_pages_load_nothing_from_other_sites(built):
    _, out = built
    for page in out.rglob("*.html"):
        text = page.read_text()
        assert "<script src=\"http" not in text and "<link rel=\"stylesheet\" href=\"http" not in text
        assert site.BEACON_SRC not in text   # no analytics token was given


def test_page_views_are_counted_only_on_the_published_site():
    data = {"demo": False, "noindex": False, "analytics": "abc123"}
    assert 'data-cf-beacon=\'{&quot;token&quot;: &quot;abc123&quot;}\'' in site.beacon(data)
    assert site.beacon({**data, "analytics": ""}) == ""
    assert site.beacon({**data, "noindex": True}) == ""
    assert site.beacon({**data, "demo": True}) == ""


def test_crawlers_get_the_sitemap_and_skip_the_previews(built):
    _, out = built
    robots = (out / "robots.txt").read_text()
    assert "Disallow: /pr-preview/" in robots and f"Sitemap: {site.SITE_URL}sitemap.xml" in robots
    assert site.robots({"demo": False, "noindex": True}) == "User-agent: *\nDisallow: /\n"


def test_the_not_found_page_works_at_any_depth_and_is_not_indexed(built):
    _, out = built
    text = (out / "404.html").read_text()
    assert '<meta name="robots" content="noindex">' in text
    assert 'href="/assets/' in text and 'href="/datasets/"' in text


def _report(data, out, key):
    """The page that is a dataset's report: its paper's (home_of), or the dataset's own."""
    return (out / site.report_path(data, key).split("#")[0] / "index.html").read_text()


def _paper_page(data, out, attempt):
    """The page of the paper an attempt is on: claims belong to the paper."""
    q = next(q for q in site.papers_of(data) if q["doi"] == attempt["paper"].lower() and q["attempts"])
    return (out / "papers" / q["key"] / "index.html").read_text()


def test_every_claim_has_an_anchor_on_its_papers_page_and_none_on_a_datasets_own_page(built):
    data, out = built
    for dandiset, attempts in site.current_attempts(data).items():
        dataset_page = (out / site.page_of(dandiset) / "index.html").read_text()
        assert 'id="claim-' not in dataset_page
        for attempt in attempts:
            page = _paper_page(data, out, attempt)
            for outcome in attempt["outcomes"]:
                assert f'id="claim-{outcome["claim"]}"' in page


def test_the_caution_is_on_the_overview_and_not_on_dandiset_pages(built):
    data, out = built
    assert site.CAUTION in (out / "registry" / "index.html").read_text()
    for dandiset in site.current_attempts(data):
        assert site.CAUTION not in (out / site.page_of(dandiset) / "index.html").read_text()


def test_the_caution_shows_its_lead_and_keeps_the_rest_behind_a_disclosure(built):
    _, out = built
    home = (out / "registry" / "index.html").read_text()
    block = home[home.index('<div class="caution" id="caution">'):]
    block = block[:block.index("</details>") + len("</details>")]
    lead, details = block.split("<details>", 1)
    assert site.CAUTION in lead and "It may be a failure of the attempt." in lead
    assert "<details open" not in block
    assert "An outcome says what one attempt could recover" in details
    assert "Most attempts are made by AI agents." in details and site.RESPOND_URL in details
    assert site.CAUTION_JS in home and "#caution" in site.CAUTION_JS


def test_a_papers_page_lists_every_notebook_of_every_entry_that_uses_its_datasets(built):
    data, out = built
    for dandiset, attempts in site.current_attempts(data).items():
        page = _paper_page(data, out, attempts[-1])
        entries = site.entries_for(data, dandiset)
        assert entries, dandiset
        for entry in entries:
            if entry["name"] != attempts[-1]["entry"]:
                continue
            for notebook in entry["notebooks"]:
                assert notebook["path"] in page
        assert "Open the executed notebook" not in page


def test_a_dandiset_can_have_attempts_on_several_papers():
    def attempt(i, paper, date):
        return {"id": f"x-{i}", "key": "dandi:000001", "paper": paper, "date": date, "tier": "runs",
                "outcomes": [{"claim": f"c{i}", "outcome": "reproduced"}], "findings": []}
    data = {"attempts": [attempt(1, "10.1/a", "2026-01-01"), attempt(2, "10.1/b", "2026-01-02"),
                         attempt(3, "10.1/a", "2026-01-03")]}
    current = site.current_attempts(data)["dandi:000001"]
    assert [a["id"] for a in current] == ["x-2", "x-3"]          # the latest per paper
    assert site.outcome_counts(current)["reproduced"] == 2


def test_the_overview_stays_small_at_scale(tmp_path):
    data = site.demo(site.collect(), 150)
    site.build(data, tmp_path)
    assert len(list((tmp_path / "datasets" / "dandi").glob("*/index.html"))) == 150
    for page in ("index.html", "registry/index.html"):
        assert (tmp_path / page).stat().st_size < 100_000
        assert "Demo data" in (tmp_path / page).read_text()
    assert broken_links(tmp_path) == []
    # The index of the JSON files stays small: a short row for each record, not the records.
    index = tmp_path / "api" / "index.json"
    assert index.stat().st_size < 2_000_000   # 0.8 MB in November 2026
    assert len(json.loads(index.read_text())["attempts"]) == len({a["id"] for a in data["attempts"]})


# The builder's own bookkeeping, which no published file may hold.
INTERNAL_KEYS = {"pipeline", "queue", "transcript_dirs", "issues_by_name", "issues", "responses", "noindex",
                 "analytics", "notebooks_root", "demo"}


def json_keys(value) -> set[str]:
    """Every key of a JSON value, at any depth. The names of a notebook's cells (`cells`: name -> cell) are its
    author's, not the builder's, and are left out."""
    if isinstance(value, dict):
        return set(value) | {k for name, v in value.items()
                             for k in (json_keys(list(v.values())) if name == "cells" and isinstance(v, dict)
                                       else json_keys(v))}
    if isinstance(value, list):
        return {k for v in value for k in json_keys(v)}
    return set()


def test_each_record_has_a_json_file_and_the_index_lists_them(built):
    data, out = built
    index = json.loads((out / "api" / "index.json").read_text())
    assert index["repository"] == site.REPO_URL and "caution" in index and index["generated"] == data["records_updated"]
    # Every dataset with a page, every paper, every attempt and every person with a page is in the index.
    pages = set(site.current_attempts(data)) | set(site.claims_only(data))
    assert {d["key"] for d in index["datasets"]} == pages
    assert {p["key"] for p in index["papers"]} == {p["key"] for p in site.papers_of(data)}
    assert {a["id"] for a in index["attempts"]} == {a["id"] for a in data["attempts"]}
    assert {a["orcid"] for a in index["authors"]} == set(site.author_index(data))
    # Each row's page and JSON file exist.
    for kind in ("datasets", "papers", "attempts", "authors"):
        for row in index[kind]:
            for field in ("url", "api"):
                assert row[field].startswith(site.SITE_URL), (kind, row[field])
                path = out / row[field].removeprefix(site.SITE_URL)
                assert (path / "index.html" if row[field].endswith("/") else path).is_file(), (kind, row[field])
    # An attempt's file has the attempt in full, with what is about each of its datasets.
    a = data["attempts"][0]
    record = json.loads((out / "api" / "attempts" / f'{a["id"]}.json').read_text())
    assert record["id"] == a["id"] and record["outcomes"] and "verifications" in record and "caution" in record
    assert {d["key"] for d in record["by_dataset"]} == {r["key"] for r in data["attempts"] if r["id"] == a["id"]}
    assert (out / record["page"] / "index.html").is_file()
    # Not the link a page gives each outcome to its notebook cell, which is relative to that page.
    assert all("cell" not in o for o in record["outcomes"])
    # A paper's file has its claims and the outcome of each claim in each attempt.
    q = next(q for q in site.papers_of(data) if q["attempts"])
    paper = json.loads((out / "api" / "papers" / f'{q["key"]}.json').read_text())
    assert paper["claims"] == data["paper_claims"].get(q["key"], [])
    assert paper["results"] and all(r["outcomes"] and (out / r["api"].removeprefix(site.SITE_URL)).is_file()
                                    for r in paper["results"])
    # A dataset whose claims are read and not yet attempted has a file too, with no attempts.
    for key in site.claims_only(data):
        api = json.loads((out / "api" / f'{site.page_of(key).rstrip("/")}.json').read_text())
        assert api["attempts"] == [] and api["claims"] and api["url"] == site.SITE_URL + site.page_of(key)


def test_a_dandisets_json_file_stays_at_its_old_address_as_it_was(built):
    # Other sites read api/dandiset/<id>.json: it keeps its fields, and api/datasets/ has those and more.
    data, out = built
    key = next(k for k in site.current_attempts(data) if site.split_key(k)[0] == "dandi")
    old = json.loads((out / "api" / "dandiset" / f"{site.split_key(key)[1]}.json").read_text())
    new = json.loads((out / "api" / f'{site.page_of(key).rstrip("/")}.json').read_text())
    assert list(old) == ["dataset", "page", "generated", "caution", "outcome_counts",
                         "outcome_counts_with_outside_data", "outcome_counts_elsewhere", "outcome_counts_links",
                         "attempts", "entries", "badge", "badges"]
    assert {k: new[k] for k in old} == old and {"name", "status", "url", "papers", "claims"} <= set(new)


def test_registry_json_says_where_the_data_moved(built):
    _, out = built
    moved = json.loads((out / "registry.json").read_text())
    assert moved["index"] == site.SITE_URL + "api/index.json" and moved["repository"] == site.REPO_URL
    assert set(moved["files"]) == {"dataset", "paper", "attempt", "author"}
    assert "attempts" not in moved and (out / "registry.json").stat().st_size < 5_000


def test_no_published_json_file_holds_the_builders_bookkeeping(built):
    _, out = built
    for path in [out / "registry.json"] + sorted((out / "api").rglob("*.json")):
        leaked = json_keys(json.loads(path.read_text())) & INTERNAL_KEYS
        assert not leaked, (path.relative_to(out), leaked)


@pytest.mark.parametrize("gb, text", [(38464.5, "38.5 TB"), (1379.1, "1.4 TB"), (352.1, "352 GB"),
                                      (17.2, "17.2 GB"), (1.86, "1.9 GB"), (0.05, "50.0 MB"), (0.57, "570 MB")])
def test_sizes_are_shown_in_a_readable_unit(gb, text):
    assert site.human_size(gb) == text


@pytest.mark.parametrize("n, text", [(40982, "41k files"), (3855, "3,855 files"), (1, "1 file"),
                                     (1234567, "1.2M files")])
def test_file_counts_are_shortened_when_large(n, text):
    assert site.human_count(n, "file") == text


def test_every_page_declares_the_favicon(built):
    _, out = built
    for page in list(out.glob("*.html")) + list(out.glob("*/index.html")) + list(out.glob("datasets/*/*/index.html")):
        text = page.read_text()
        if 'http-equiv="refresh"' in text:      # a redirect from where a page used to be
            continue
        href = re.search(r'<link rel="icon" href="([^"]+)"', text).group(1)
        assert ((out / href.lstrip("/")) if href.startswith("/") else (page.parent / href)).resolve().is_file(), page


def test_findings_are_in_the_datasets_report_and_counted_in_its_row(built):
    data, out = built
    assert not (out / "findings").exists() and not (out / "claims").exists()
    rows = json.loads((out / "data" / "dandisets.json").read_text())
    for dandiset, attempts in site.current_attempts(data).items():
        row = next(r for r in rows if r["id"] == dandiset)
        attempts = [a for a in attempts if not a.get("deprecated")]
        # Open: not fixed by a later version of the dataset (finding_scope).
        open_ = [f for a in attempts for f in a["findings"] if f["scope"] != "fixed"]
        assert row["findings"] == len(open_)
        kinds = sorted({f["kind"] for f in open_})
        # Beside the kinds, the lists' filter has the datasets with a problem that changes results.
        assert [k for k in row["found"] if k != site.CHANGES_RESULTS] == kinds
        assert row["page"] == site.page_of(dandiset) and row["report"] == site.report_path(data, dandiset)
        page, home = _report(data, out, dandiset), site.home_of(data, dandiset)
        if home:
            assert f'id="{site.data_anchor(dandiset)}"' in page and 'data-panel="findings"' in page
            page = page[page.index('id="findings"'):page.index('id="claims"')]
        else:
            assert "Open findings about the data" in page and "Papers tested on this dataset" in page
            assert '<a href="../../../datasets/">Datasets</a> / ' in page
        for a in attempts:
            for f in a["findings"]:
                assert site.e(f["statement"]) in page
        # The findings are under the version of the dataset they were found on, and the row has what a curator
        # reads: the versions tested, the open findings by kind, and the papers tested.
        # One heading for each version with a finding that is in the dataset now, and one, "In earlier versions",
        # for those a later version fixed or that were not looked for since.
        earlier = [f for a in attempts for f in a["findings"] if f["scope"] != "current"]
        now = {site.version_text(a) for a in attempts if any(f["scope"] == "current" for f in a["findings"])}
        every = {site.version_text(a) for a in attempts}
        if not home or site.used_by(home) == [dandiset]:   # a page with several datasets has the headings of each
            assert page.count('<h3 class="vhead">') == (len(now) + 1 if earlier else len(every))
            assert ("In earlier versions" in page) == bool(earlier)
            assert all(site.version_text(a) in page for a in attempts if site.version_text(a) in now or not earlier)
        assert sum(row["found_counts"].values()) == row["findings"] and sorted(row["found_counts"]) == kinds
        assert row["versions"] == list(dict.fromkeys(
            site.version_plain(a) for a in sorted(attempts, key=site.version_order, reverse=True)))
        assert row["n_tested"] == len({a["paper"].lower() for a in attempts})
        # What the list is ordered by: the problems that change results, then the other serious findings.
        assert row["changes"] == sum(1 for a in attempts for f in a["findings"] if site.counts_now(f))
        assert row["major"] == sum(1 for a in attempts for f in a["findings"] if f["scope"] == "current"
                                   and not f["changes_results"] and f["severity"] in ("critical", "major"))


def test_every_finding_has_its_own_anchor_on_its_datasets_page(built):
    """Each finding about the data can be linked to on its dataset's page by an id made of the attempt's id and the
    finding's number in the attempt's record, so the link survives the page ordering findings differently."""
    data, out = built
    for dandiset, attempts in site.current_attempts(data).items():
        page = _report(data, out, dandiset)
        ids = re.findall(r'<li class="finding" id="(finding-[^"]+)"', page)
        assert len(ids) == len(set(ids))
        for a in attempts:
            if a.get("deprecated"):
                continue
            for f in a["findings"]:
                anchor = f'finding-{a["id"]}-{f["n"]}'
                assert anchor in ids and f'href="#{anchor}"' in page


def test_the_pipeline_chart_has_a_bar_per_step_whose_segments_sum_to_the_targets():
    counts = {key: {"done": 3, "waiting": 1} if key == "paper" else {"todo": 2, "none": 2}
              for key, _ in site.PAPER_STEPS}
    chart = site.pipeline_chart(counts, 4)
    assert chart.count('class="frow"') == len(site.CHART_STEPS)
    assert 'class="seg st-done" style="width:75.00%"' in chart and 'class="seg st-waiting" style="width:25.00%"' in chart
    assert 'aria-label="Paper: 3 of 4 done, 1 waiting on a person"' in chart


def test_the_chart_counts_a_step_not_reached_as_to_do_and_old_claims_as_made_before_checks():
    assert site.chart_state("verified", "none", "") == "todo"
    assert site.chart_state("check", "none", "before checks") == "older"
    assert site.chart_state("paper", "waiting", "not in store") == "waiting"


def test_claims_checked_since_an_attempt_was_deprecated_count_as_read_again():
    target = {"key": "dandi:000001", "label": "DANDI:000001", "name": "x"}
    attempt = {"key": "dandi:000001", "paper": "p", "date": "2026-10-01", "id": "x-01", "tier": "runs",
               "deprecated": "From the abstract.", "deprecated_on": "2026-10-20", "outcomes": []}
    def row(check_date):
        data = {"targets": [target], "attempts": [attempt],
                "pipeline": {"papers": {}, "questions": {},
                             "checks": {"dandi:000001": {"ready": True, "date": check_date}}}}
        return site.pipeline_rows(data)[0]["state"]
    old, new = row("2026-10-12"), row("2026-10-21")
    assert old["claims"] == ("todo", "to read again") and old["check"][0] == "todo"
    assert new["claims"] == ("done", "read again") and new["check"] == ("done", "ready")
    assert old["attempt"][0] == new["attempt"][0] == "deprecated"


def test_a_named_paper_the_manifest_has_not_checked_is_not_called_unnamed():
    def paper(target):
        data = {"targets": [{"key": "figshare:1", "label": "FIGSHARE:1", "name": "x", **target}], "attempts": [],
                "pipeline": {"papers": {}, "questions": {}, "checks": {}}}
        return site.pipeline_rows(data)[0]["state"]["paper"]
    assert paper({"papers": ["10.1038/x"]}) == ("waiting", "not checked")
    assert paper({"papers": []}) == ("waiting", "no paper named")

def test_the_pipeline_has_a_row_per_target(built):
    data, out = built
    rows = json.loads((out / "data" / "pipeline.json").read_text())
    assert [r["key"] for r in rows] == [t["key"] for t in data["targets"]]
    steps = [key for key, _ in site.PIPELINE_STEPS]
    states = {"done", "waiting", "todo", "deprecated", "none"}
    assert all(set(r["state"]) == set(steps) and {v[0] for v in r["state"].values()} <= states for r in rows)
    for dandiset, attempts in site.current_attempts(data).items():
        row = next(r for r in rows if r["key"] == dandiset)
        if any(a.get("deprecated") for a in attempts):
            # Its claims are to be read again, until a claims file checked since then is merged.
            assert row["state"]["attempt"][0] == "deprecated"
            assert tuple(row["state"]["claims"]) in (("todo", "to read again"), ("done", "read again"))
        else:
            assert row["state"]["attempt"][0] == "done"
    assert "Pipeline" in (out / "pipeline" / "index.html").read_text()


def test_the_pipeline_says_when_it_was_last_updated(built):
    data, out = built
    page = (out / "pipeline" / "index.html").read_text()
    assert f'<time id="updated" datetime="{data["generated"]}">' in page
    assert "Last updated <time" in page


def test_a_deprecated_attempt_counts_for_nothing():
    kept = {"outcomes": [{"claim": "a", "outcome": "reproduced"}]}
    dropped = {"deprecated": "Claims written from the abstract only.",
               "outcomes": [{"claim": "b", "outcome": "not_reproduced"}]}
    counts = site.outcome_counts([kept, dropped])
    assert counts["reproduced"] == 1 and counts["not_reproduced"] == 0
    assert site.outcome_counts(dropped) == {k: 0 for k in site.OUTCOMES}


def test_an_outcome_reached_outside_the_notebooks_does_not_stop_the_site(tmp_path):
    # A record that gives a tested claim no notebook (andrews-2024 did) must not stop the build: the paper's page
    # lists the claim with those no notebook tests, and says the record names none.
    data = site.collect()
    q = next(q for q in site.papers_of(data) if len(q["attempts"]) == 1 and q["attempts"][0]["notebooks"])
    a = q["attempts"][0]
    moved = next(o for o in a["outcomes"] if o["outcome"] == "reproduced" and o.get("notebook"))
    moved["notebook"] = None
    page = site.page_paper(data, q)
    assert "Not tested in a notebook" in page and "with no notebook named in the record" in page
    assert f'id="claim-{moved["claim"]}"' in page


def test_a_person_has_two_more_badges_with_all_the_outcomes(built):
    data, out = built
    papers = {x["id"]: x for x in json.loads((out / "data" / "papers.json").read_text())}
    seen = none = zeros = 0
    for orcid, author in list(site.author_index(data).items())[:400]:
        counts = {k: sum((papers[q["key"]].get("counts") or {}).get(k, 0) for q in author["papers"]) for k in site.OUTCOMES}
        every = site.author_outcomes(data, author)
        line, card = (out / "badge" / "authors" / f"{orcid}-{kind}.svg" for kind in ("outcomes", "card"))
        api = json.loads((out / "api" / "authors" / f"{orcid}.json").read_text())
        assert (every is None) == (sum(counts.values()) == 0) and line.is_file() == card.is_file() == bool(every)
        assert api["outcome_counts"] == (counts if every else None)
        assert api["badges"] == {"reproduced": (site.author_badge(data, author) or {}).get("svg"),
                                 "outcomes": every["svg_outcomes"] if every else None, "card": every["svg_card"] if every else None}
        if not every:
            none += 1
            continue
        seen += 1
        assert every["counts"] == counts and every["claims"] == sum(counts.values())
        # All four outcomes are on both, by count, a word and a dot in the outcome's colour: one with no claim as 0.
        for svg in (line.read_text(), card.read_text()):
            for k, n in counts.items():
                assert f">{n} {site.OUTCOME_SHORT[k]}</text>" in svg and f'<circle' in svg
                assert f'fill="{site.OUTCOME_FILL[k]}"' in svg
            assert svg.count("<circle") >= 4 and site.e(every["alt"]) in svg
        zeros += any(n == 0 for n in counts.values())
        assert site.e(author["name"]) in card.read_text() and card.read_text().count("<rect") == 1 + sum(1 for n in counts.values() if n)
        page = (out / "authors" / orcid / "index.html").read_text()
        assert every["svg_outcomes"] in page and every["svg_card"] in page and 'class="badge-pick"' in page
    assert seen and none and zeros


def test_a_deprecated_attempt_is_marked_on_its_page(built):
    data, out = built
    for dandiset, attempts in site.current_attempts(data).items():
        for a in attempts:
            if a.get("deprecated"):
                assert "Deprecated:" in _paper_page(data, out, a)


def test_every_attempt_has_a_page_under_its_paper_naming_the_dataset_versions_it_used(built):
    data, out = built
    replaced = several = 0
    for q in site.papers_of(data):
        current = {a["id"] for a in q["attempts"]}
        for a in site.paper_attempts(data, q):
            own = site.attempt_own_path(data, a)
            assert own == f'papers/{q["key"]}/{a["id"]}/'
            page = (out / own / "index.html").read_text()
            if current == {a["id"]}:
                # The paper's one current attempt is read on the paper's page; its address leads there.
                assert site.attempt_path(data, a) == f'papers/{q["key"]}/' and f'url=../../../papers/{q["key"]}/"' in page
                page = (out / "papers" / q["key"] / "index.html").read_text()
                up = "../../"
            else:
                assert site.attempt_path(data, a) == own and f'/ Attempt {a["id"]}</p>' in page
                assert ("An earlier attempt." in page) == (a["id"] not in current)
                replaced += a["id"] not in current
                several += a["id"] in current
                up = "../../../"
                for o in a["outcomes"]:
                    assert (f'id="claim-{o["claim"]}"' if o.get("kind") == "link"
                            else f'id="claim-{o["claim"]}" data-outcome="{o["outcome"]}"') in page
                # The paper's page leads to each of its attempts.
                assert f'href="../../{own}"' in (out / "papers" / q["key"] / "index.html").read_text()
            # An attempt links to every dataset it used, with the version it ran on.
            for x in site.attempt_sets(data, a):
                here = current == {a["id"]} and site.home_of(data, x["key"]) is q   # the page is the dataset's report
                to = f'#{site.data_anchor(x["key"])}' if here else up + site.report_path(data, x["key"])
                assert (f'<th scope="row"><a href="{to}">{x["label"]}</a></th>'
                        f'<td>{site.version_text(x)}</td>') in page
                # And the dataset's report links back to an attempt on another paper, unless a later one replaced it.
                if a["id"] in current and site.home_of(data, x["key"]) is not q:
                    dataset = _report(data, out, x["key"])
                    top = "../../" if site.home_of(data, x["key"]) else "../../../"
                    assert f'Attempt <a href="{top}{site.attempt_path(data, a)}">{a["id"]}</a> on {site.version_text(x)}' in dataset
    assert replaced and several
    # The attempts behind a paper's results are closed until asked for, under a bar that counts them.
    semenov = (out / "papers" / "semenov-2026" / "index.html").read_text()
    assert '<details class="panel timeline-panel"><summary><h2>Attempts <span class="count">7</span></h2>' in semenov
    assert '<span class="muted small">7 current</span></summary>' in semenov and "timeline-panel\" open" not in semenov
    assert "1 current, 1 replaced</span></summary>" in (out / "papers" / "kim-2022" / "index.html").read_text()
    # An attempt on two datasets names both, each with its version.
    kim = (out / "papers" / "kim-2022" / "index.html").read_text()
    assert "DANDI:000489</a></th><td>version" in kim and "DANDI:000448</a></th><td>version" in kim
    # A dataset of the paper that no attempt used is in the table too, and why is on request.
    assert 'DANDI:000548</a></th><td><span class="muted">not used by an attempt</span>' in kim
    assert '<details class="sets-why"><summary>3 datasets the attempt could not use, and why</summary>' in kim
    # Where an earlier attempt's page was, under its dataset, leads to its page under the paper.
    for dandiset in site.current_attempts(data):
        for a in site.earlier_attempts(data, dandiset):
            old = (out / site.page_of(dandiset) / a["id"] / "index.html").read_text()
            assert f'url=../../../../{site.attempt_own_path(data, a)}"' in old


def test_claims_using_outside_data_are_counted_apart():
    attempt = {"outcomes": [{"claim": "a", "outcome": "reproduced", "data": "dataset"},
                            {"claim": "b", "outcome": "not_reproduced", "data": "with_inputs"},
                            {"claim": "c", "outcome": "blocked"}]}
    alone, outside = site.outcome_counts(attempt), site.outcome_counts(attempt, "with_inputs")
    assert alone["reproduced"] == 1 and alone["blocked"] == 1 and alone["not_reproduced"] == 0
    assert outside["not_reproduced"] == 1 and sum(outside.values()) == 1
    assert "1 claim that also uses data" in site.outside_note([attempt])


def test_claims_are_accordions_grouped_by_notebook_with_a_filter(built):
    data, out = built
    for dandiset, attempts in site.current_attempts(data).items():
        for attempt in attempts:
            page = _paper_page(data, out, attempt)
            assert 'id="claim-filter"' in page and 'id="claim-pager"' in page
            for o in attempt["outcomes"]:
                if o.get("kind") == "link":   # a check of the link to the paper is under Provenance, not a claim
                    assert f'id="claim-{o["claim"]}"' in page
                    continue
                assert f'id="claim-{o["claim"]}" data-outcome="{o["outcome"]}"><details><summary>' in page
            for nb in attempt["notebooks"]:
                if any(o.get("notebook") == nb["path"] for o in attempt["outcomes"]):
                    assert f'Notebook <code>{nb["path"]}</code>' not in page   # the name and the Colab badge say it


def test_each_outcome_has_its_own_mark_and_not_reproduced_is_not_a_question_or_a_cross():
    icons = [icon for _, _, icon in site.OUTCOMES.values()]
    assert len(set(icons)) == len(icons)
    assert all("?" not in icon for icon in icons)
    differs = site.OUTCOMES["not_reproduced"][2]
    assert differs == site.DIFFERS_MARK and not any(c in differs for c in "✗✕×!")
    # The mark is decorative: a screen reader hears the label next to it, not the symbol.
    assert 'aria-hidden="true"' in differs
    assert site.chip("not_reproduced").startswith('<span class="chip unresolved"><span class="icon" aria-hidden="true">')
    assert all(f'aria-hidden="true">{icon}</span>' in site.legend({k: 1 for k in site.OUTCOMES}) for icon in icons)


def test_claims_with_outside_names_count_as_the_dandiset():
    attempt = {"outcomes": [{"claim": "a", "outcome": "reproduced", "data": "with_labels"},
                            {"claim": "b", "outcome": "reproduced", "data": "with_inputs"}]}
    assert site.outcome_counts(attempt)["reproduced"] == 1
    assert site.outcome_counts(attempt, "with_inputs")["reproduced"] == 1


def test_claims_on_data_in_other_archives_are_counted_on_their_own():
    attempt = {"outcomes": [{"claim": "a", "outcome": "reproduced", "data": "dataset"},
                            {"claim": "b", "outcome": "blocked", "data": "elsewhere"},
                            {"claim": "c", "outcome": "reproduced", "data": "with_inputs"}]}
    assert sum(site.outcome_counts(attempt).values()) == 1
    assert site.outcome_counts(attempt, "elsewhere")["blocked"] == 1
    assert sum(site.outcome_counts(attempt, "with_inputs").values()) == 1
    note = site.outside_note([attempt])
    assert "1 claim on data the paper deposited in another archive" in note
    assert "1 claim that also uses data from outside the dataset" in note


def test_dandisets_converted_by_catalystneuro_can_be_filtered(built):
    data, out = built
    rows = json.loads((out / "data" / "dandisets.json").read_text())
    ours = {t["key"] for t in data["targets"] if t["catalystneuro"]}
    assert ours and {r["id"] for r in rows if r["converted"] == "catalystneuro"} == ours
    assert ("converted", "Converted by") in site.LISTS["datasets"]["facets"]


def test_the_dashboard_counts_each_dandiset_from_its_first_attempt():
    claims = [{"claim": "a", "outcome": "reproduced", "data": "dataset"}]
    data = {"targets": [{"key": "dandi:000001", "catalystneuro": ["repo"]}, {"key": "dandi:000002", "catalystneuro": []}],
            "attempts": [
                {"id": "x-01", "key": "dandi:000001", "paper": "p1", "date": "2026-10-13", "outcomes": claims, "findings": []},
                {"id": "y-01", "key": "dandi:000002", "paper": "p2", "date": "2026-10-13", "outcomes": claims,
                 "findings": [{"kind": "other"}]},
                {"id": "x-02", "key": "dandi:000001", "paper": "p1", "date": "2026-10-15", "outcomes": claims * 2,
                 "findings": []}]}
    p = site.progress_data(data)
    assert p["days"] == ["2026-10-13", "2026-10-14", "2026-10-15"]
    every = p["series"]["all"]
    assert every["datasets"] == [2, 0, 0] and every["attempts"] == [2, 0, 1]
    # Claims and findings come from each dandiset's current attempt, on its date.
    assert every["claims"] == [1, 0, 2] and every["findings"] == [1, 0, 0]
    # The overview no longer splits out CatalystNeuro conversions; the datasets page's filter still does.
    assert list(p["series"]) == ["all"]
    panel = site.progress_panel(data)
    assert 'data-metric="findings"' in panel and "data-subset" not in panel
    # Attempts are also counted by protocol version, in version order, with "not recorded" last.
    data["attempts"][0]["agent"] = {"protocol": "pilot-10"}
    data["attempts"][2]["agent"] = {"protocol": "pilot-9"}
    p = site.progress_data(data)
    assert p["protocols"] == ["pilot-9", "pilot-10", "not recorded"]
    every = p["series"]["all"]
    assert every["protocol:pilot-10"] == [1, 0, 0] and every["protocol:pilot-9"] == [0, 0, 1]
    assert every["protocol:not recorded"] == [1, 0, 0]


def test_the_overview_shows_the_dashboard(built):
    data, out = built
    if len(site.progress_data(data)["days"]) > 1:
        page = (out / "registry" / "index.html").read_text()
        assert 'id="progress-data"' in page and "../assets/progress.js" in page
        assert (out / "assets" / "progress.js").is_file()


def test_the_overview_says_how_many_claims_reproduced_and_does_not_sum_the_others(built):
    # The overview is about the data (2026-12-18): it says how many claims reproduced, in words, and has no bar or
    # count of the claims that did not, which read as a count of papers that failed.
    data, out = built
    page = (out / "registry" / "index.html").read_text()
    counts = site.outcome_counts([a for atts in site.current_attempts(data).values() for a in atts])
    assert f"<p>{site.testable_line(counts)}</p>" in page and "not reproduced" not in site.testable_line(counts)
    main = page[page.index("<main"):page.index('class="panel attempts"')]
    assert 'aria-label="Outcomes of' not in main and "Outcomes by technique" not in main
    assert site.reproduced_line({}) == "" and site.reproduced_line(None) == ""
    assert site.reproduced_line({"reproduced": 1, "partially_reproduced": 0, "blocked": 0}) == (
        '<span class="reproduced"><strong>1</strong> of 1 claim reproduced</span>')
    assert "2 more in part" in site.reproduced_line({"reproduced": 3, "partially_reproduced": 2, "not_reproduced": 4})
    assert "not reproduced" not in site.reproduced_line({"reproduced": 3, "not_reproduced": 4}, "#claims").lower()
    assert site.shares({"r": 2716, "p": 1044, "n": 1167, "b": 3096}) == {"r": "34", "p": "13", "n": "14", "b": "39"}
    assert site.shares({"r": 1, "b": 400}) == {"r": "<1", "b": "100"} and site.shares({"r": 0}) == {"r": "0"}
    assert 'class="pct"' not in site.legend({"reproduced": 3, "partially_reproduced": 0, "not_reproduced": 1,
                                              "blocked": 0}, compact=True)


def test_the_overview_leads_with_the_findings_and_a_dataset_search(built):
    data, out = built
    page = (out / "registry" / "index.html").read_text()
    # A plain form, so it works without scripts: the datasets list reads q from the URL.
    assert re.search(r'<form class="home-search" method="get" action="\.\./datasets/"[^>]*>\s*<input name="q" type="search"', page)
    # Under the lede, then the findings about the data (with the caution attached), then the counters and charts.
    order = [page.index('class="lede"'), page.index('class="home-search"'), page.index("findings about the data in"),
             page.index('id="caution"'), page.index('class="progress"' if 'class="progress"' in page else 'class="tiles"')]
    assert order == sorted(order)


def test_a_papers_page_counts_all_its_claims_and_its_dataset_says_which_rest_on_it_alone(built):
    # A paper's page is about the paper: its line counts every claim, wherever the data are, with no groups counted
    # apart. The dataset's line in the sidebar says how many rest on the dataset alone, when that is only some.
    data, out = built
    some = whole = 0
    for q in site.papers_of(data):
        live = [a for a in q["live"] if not a.get("deprecated")]
        if len(live) != 1 or len(q["attempts"]) != 1:
            continue
        every, own = site.outcome_counts(live, "paper"), site.outcome_counts(live)
        assert sum(every.values()) == sum(sum(site.outcome_counts(live, g).values()) for g in ("dataset", "with_inputs", "elsewhere"))
        page = (out / "papers" / q["key"] / "index.html").read_text()
        head = page[page.index('<header class="page">'):page.index("</header>")]
        n = sum(every.values())
        assert site.reproduced_line(every, "#claims") in head and f"of {n:,} claim" in head
        assert "Counted separately" not in head
        if sum(own.values()) < n:
            some += 1
            assert f'<strong>{sum(own.values())}</strong> of the {n} claims rest on this dataset alone' in head
        else:
            whole += 1
            assert "rest on this dataset alone" not in head
        if some and whole > 3:
            break
    assert some and whole
    # A dataset's own page still counts the claims that rest on it alone, with the others apart.
    assert site.outcome_counts([], "paper") == dict.fromkeys(site.OUTCOMES, 0)


def test_a_papers_other_sources_are_named_in_its_sidebar_and_described_under_provenance(built):
    # What an attempt used that is not in its datasets (the record's `inputs`): by name under the datasets, and in
    # the record's words under Provenance.
    data, out = built
    ref = lambda src: site.source_ref(data, src, "../../")
    assert ref("https://github.com/lab/code at commit 1d95162") == {"host": "GitHub", "label": "lab/code", "href": "https://github.com/lab/code"}
    assert ref("doi:10.5281/zenodo.13749343") == {"host": "Zenodo", "label": "10.5281/zenodo.13749343",
                                                  "href": "https://doi.org/10.5281/zenodo.13749343"}
    assert ref("NCBI GEO GSE241559 (SuperSeries GSE241561)")["href"].endswith("acc=GSE241559")
    assert ref("PRIDE PXD065006") == {"host": "", "label": "PRIDE PXD065006", "href": None}
    known = ref("doi:10.48324/dandi.000003/0.260218.2052")       # a dataset the registry has a page for
    assert known["label"] == "DANDI:000003" and known["href"] == "../../" + site.report_path(data, "dandi:000003")
    seen = 0
    for q in site.papers_of(data):
        if not q["attempts"]:
            continue
        others = site.other_sources(data, q["attempts"], "../../")
        page = (out / "papers" / q["key"] / "index.html").read_text()
        head = page[page.index('<header class="page">'):page.index("</header>")]
        assert ('class="srcs"' in head) == bool(others) == ('id="other-sources"' in page)
        if others:
            seen += 1
            assert len(others) == len({(o["label"], o["href"]) for o in others})            # each source once
            assert all(site.e(o["what"]) in page for o in others)
            assert head.count("<li>") + head.count('<li class="muted">') >= min(len(others), 6)
        if seen > 12:
            break
    assert seen


def test_each_notebook_on_the_claims_panel_has_an_open_in_colab_badge(built):
    # Beside the notebook's name over its claims: a link to the copy of it on the `colab` branch.
    data, out = built
    page = (out / "papers" / "senzai-2017" / "index.html").read_text()
    panel = page[page.index('id="claims"'):page.index('id="notebooks"')]
    href = f'{site.COLAB_URL}/senzai-2017/reproduce_senzai_2017.ipynb'
    assert f'<a class="colab" href="{href}" target="_blank" rel="noopener"' in panel
    assert panel.count('class="colab"') == panel.count('<div class="claim-group"><h3')
    # Google's own badge, from the site's assets: the page loads nothing from another site.
    assert '<img src="../../assets/colab-badge.svg" alt="Open in Colab"' in panel
    assert (out / "assets" / "colab-badge.svg").read_text().startswith("<svg ") and "colab.research.google.com/assets" not in page


def test_view_on_dandi_opens_a_new_window(built):
    data, out = built
    dandiset = next(iter(site.current_attempts(data)))
    page = _report(data, out, dandiset)
    assert (f'<a href="https://dandiarchive.org/dandiset/{site.split_key(dandiset)[1]}" target="_blank" '
            f'rel="noopener">View on DANDI</a>' in page)


def test_pages_carry_a_description_canonical_link_and_social_card(built):
    data, out = built
    home = (out / "index.html").read_text()
    assert f'<link rel="canonical" href="{site.SITE_URL}">' in home
    assert f'<meta property="og:image" content="{site.SITE_URL}assets/social-card.png">' in home
    assert '"@type": "WebSite"' in home and 'name="robots"' not in home
    assert (out / "assets" / "social-card.png").is_file()
    own = next(k for k in site.current_attempts(data) if not site.home_of(data, k))
    page = (out / site.page_of(own) / "index.html").read_text()
    assert f'href="{site.SITE_URL}{site.page_of(own)}"' in page and "found about its data" in page
    # A report's description names the dataset, so that a search for its identifier finds it.
    key = next(k for k in site.current_attempts(data) if site.home_of(data, k))
    described = re.search(r'<meta name="description" content="([^"]*)"', _report(data, out, key)).group(1)
    assert site.dataset_label(key) in described and "about the data" in described


def test_the_sitemap_lists_every_dandiset_page(built):
    data, out = built
    sitemap = (out / "sitemap.xml").read_text()
    for dandiset in site.current_attempts(data):
        # The report itself, and not the address that leads to it.
        own, home = f"<loc>{site.SITE_URL}{site.page_of(dandiset)}</loc>", site.home_of(data, dandiset)
        assert (own in sitemap) == (home is None)
        assert home is None or f'<loc>{site.SITE_URL}papers/{home["key"]}/</loc>' in sitemap


def test_a_preview_is_kept_out_of_search_results(tmp_path):
    data = site.collect()
    data["noindex"] = True
    site.build(data, tmp_path)
    assert '<meta name="robots" content="noindex">' in (tmp_path / "index.html").read_text()


def test_the_about_page_explains_the_roles_and_is_in_the_nav(built):
    data, out = built
    about = (out / "method" / "index.html").read_text()
    assert "<h1>The method</h1>" in about and "First verification" in about
    assert 'aria-current="page">Method' in about
    assert 'href="method/">Method' in (out / "index.html").read_text()
    assert f"<loc>{site.SITE_URL}method/</loc>" in (out / "sitemap.xml").read_text()
    # The page was at about/: that address sends its readers on, anchor and all.
    old = (out / "about" / "index.html").read_text()
    assert 'url=../method/"' in old and "location.hash" in old


def test_the_about_page_names_the_archives_draws_the_steps_and_points_authors_and_archives_on(built):
    data, out = built
    about = (out / "method" / "index.html").read_text()
    archives = {site.split_key(a["key"])[0] for a in data["attempts"]}
    assert archives and site.attempted_archives(data)
    for k in archives:
        assert html.escape(site.ARCHIVES[k]["name"]) in about
    assert "the only archive" not in about
    # The diagram: one box a step, the last of them the authors' response, labelled for screen readers, and the list still in full.
    # A response can start a new attempt: the picture has the line back to the first step, and the step says so.
    assert 'class="fl"' in about and "New attempt, with the authors’ notes" in about
    assert "goes to a new attempt as notes" in about and "does not see the earlier" in about
    assert 'id="flow"' in about and 'role="img" aria-label="The seven steps of an attempt' in about
    assert site.ABOUT_STEPS[-1][0] == "The paper's authors respond" and "by the paper&#x27;s authors" in about
    for head, _ in site.ABOUT_STEPS:
        assert about.count(f">{html.escape(head)}<") >= 2
    assert html.escape(site.RESPOND_URL) in about and "docs/badges.md" in about
    assert 'href="../authors/"' in about and 'href="../datasets/"' in about
    # Its last two panels keep their anchors and send authors and archives to their own pages.
    authors = about[about.index('id="authors"'):about.index('id="archives"')]
    archives_ = about[about.index('id="archives"'):about.index("</main>")]
    assert '<a href="../labs/">Encore for authors and labs</a> says how.' in authors
    assert '<a href="../archives/">Encore for archives</a> says how.' in archives_


def test_the_bar_is_the_sites_and_the_registrys_pages_have_a_bar_of_their_own(built):
    """The bar has the registry, the method, the menu "Encore for" and one filled button, "Contact us". The
    registry's pages carry a second bar with its lists. Pipeline, the maintainers' page, is linked from the foot
    and the method, and is in neither bar."""
    data, out = built
    home = (out / "index.html").read_text()
    bar = home[home.index('<nav class="top"'):home.index("</nav>")]
    footer = home[home.index("<footer>"):home.index("</footer>")]
    assert [h for _, h in re.findall(r'<a class="(tab)" href="([^"]*)"', bar)] == ["registry/", "method/"]
    assert "pipeline" not in bar and 'href="pipeline/">Pipeline</a>' in footer
    # "Check your data" is a page of the site, which points on to the command's full documentation.
    assert '<a class="tab quiet" href="check/" title="Run the same check' in bar
    check = (out / "check" / "index.html").read_text()
    assert "<h1>Check your own data</h1>" in check and "pip install encore-science" in check
    assert f'href="{site.ENCORE_DOCS}"' in check and 'href="../check/" aria-current="page"' in check
    assert '<a class="tab cta" href="contact/">Contact us</a>' in bar
    assert 'class="regnav"' not in home and "aria-current" not in bar     # the home page is none of the four
    # The button is filled in ink, and the menu button shows only on a small screen.
    css = (site.ASSETS / "app.css").read_text()
    wide = css[:css.index("@media (max-width:860px)")]
    assert "background:var(--text);color:var(--surface)" in wide[wide.index("nav.top a.tab.cta{"):]
    assert "button.navtoggle{display:none}" in wide and "nav.top.open .tabrow{display:flex}" in css
    # Authors, now the last of the registry's lists, stays beside the others.
    assert "nav.regnav a:last-child" not in css
    # On a page of the registry the bar's Registry tab is lit, and the second bar marks the page itself.
    for path, label, root in (("registry", "Overview", "../"), ("papers", "Papers", "../")):
        page = (out / path / "index.html").read_text()
        top = page[page.index('<nav class="top"'):page.index("</nav>")]
        sub = page[page.index('<nav class="regnav"'):]
        sub = sub[:sub.index("</nav>")]
        assert f'<a class="tab" href="{root}registry/" aria-current=' in top
        assert re.search(rf'<a href="{re.escape(root)}{path}/" aria-current="page">{label}', sub)
        assert sub.count("aria-current") == 1
        assert [h for h in re.findall(r'<a href="([^"]*)"', sub)] == [
            f"{root}registry/", f"{root}datasets/", f"{root}papers/", f"{root}authors/"]
    paper = next(q for q in site.papers_of(data) if q["attempts"])
    assert 'class="regnav"' in (out / "papers" / paper["key"] / "index.html").read_text()
    for path in ("method", "journals", "institutions", "funders"):
        assert 'class="regnav"' not in (out / path / "index.html").read_text()
    assert 'href="../pipeline/">pipeline</a>' in (out / "method" / "index.html").read_text()


def test_the_bars_menu_lists_the_audiences_and_marks_the_page_being_read(built):
    """The pages for journals, institutions, funders, authors and labs, and archives are under one menu, "Encore
    for": the audiences of the home page, in its order, each with a page of its own. The menu is a details element,
    which opens without a script. The item of the page being read is marked, and the menu's name is lit."""
    data, out = built

    def menu_of(path):
        page = (out / path / "index.html").read_text() if path else (out / "index.html").read_text()
        bar = page[page.index('<nav class="top"'):page.index("</nav>")]
        return bar, bar[bar.index('<details class="for-menu"'):bar.index("</details>")]

    bar, menu = menu_of("")
    assert "<summary>Encore for</summary>" in menu and "<script" not in bar and "onclick" not in bar
    assert re.findall(r'<li><a href="([^"]*)">([^<]+)</a></li>', menu) == [
        ("journals/", "Journals"), ("institutions/", "Institutions"), ("funders/", "Funders"),
        ("labs/", "Authors and labs"), ("archives/", "Archives")]
    home = (out / "index.html").read_text()
    audiences = home[home.index('id="for"'):home.index('id="limits"')]
    assert re.findall(r"<h3>([^<]+)</h3>", audiences) == [label for _, label, _ in site.AUDIENCES]
    # Each audience's card on the home page links its own page, as the menu does.
    assert re.findall(r'<p><a href="([^"]+)">Encore for [^<]+</a></p>', audiences) == [
        path for _, _, path in site.AUDIENCES]
    assert bar.index('class="tab" href="method/"') < bar.index("<details") < bar.index('class="tab icon"')
    for path, label in (("journals", "Journals"), ("institutions", "Institutions"), ("funders", "Funders"),
                        ("labs", "Authors and labs"), ("archives", "Archives")):
        bar, menu = menu_of(path)
        assert f'<a href="../{path}/" aria-current="page">{label}</a>' in menu
        assert '<summary aria-current="true">Encore for</summary>' in menu and bar.count("aria-current") == 2
    # The technical details are under the page for institutions: its item is lit and is not marked as this page.
    bar, menu = menu_of("institutions/details")
    assert '<a href="../../institutions/" aria-current="true">Institutions</a>' in menu
    assert "<summary aria-current" in menu and 'aria-current="page"' not in bar
    # "Check your data" is not an audience's page: its own link in the bar is the one lit there.
    bar, menu = menu_of("check")
    assert "aria-current" not in menu and '<a class="tab quiet" href="../check/" aria-current="page"' in bar
    assert "aria-current" not in menu_of("method")[1] and "aria-current" not in menu_of("registry")[1]
    # In the bar the items drop under the name. In the small screen's list they are a group under it, which the
    # script opens with the list; where scripts do not run, the list is shown.
    css = (site.ASSETS / "app.css").read_text()
    wide, narrow = css.split("@media (max-width:860px)", 1)
    assert "nav.top .menu-items{position:absolute" in wide and "nav.top .menu-items{position:static" in narrow
    assert "html:not(.js) nav.top .tabrow{display:flex}" in narrow
    assert 'document.documentElement.classList.add("js")' in home and "if(m)m.open=o" in site.THEME_JS
    # The bar has the site's name alone: who develops it is said in the home page's header and at its foot.
    assert "by CatalystNeuro" not in home[home.index('<nav class="top"'):home.index("</nav>")] and "nav.top .by" not in css


def test_the_home_page_says_what_encore_does_and_shows_the_registrys_own_numbers(built):
    """The home page is for a visitor who has not seen the registry. Its numbers are read from the record. Its
    header is the question, the answer in two sentences and two buttons, with no example beside them."""
    data, out = built
    home = (out / "index.html").read_text()
    assert "<h1>Is the deposited dataset complete and correct?</h1>" in home
    assert '<a class="button" href="journals/">' in home and '<a class="button secondary" href="registry/">' in home
    assert home.count('href="contact/"') >= 2 and site.CAUTION in home
    for head, _ in site.HOME_STEPS:
        assert f"<h3>{html.escape(head)}</h3>" in home
    attempts = [a for atts in site.current_attempts(data).values() for a in atts]
    counts = site.outcome_counts(attempts)
    assert f'<span class="n">{counts["reproduced"]:,}</span><span class="l">claims reproduced</span>' in home
    assert 'class="bar"' not in home   # no bar of all the outcomes: the registry's subject is the data
    n_papers = sum(1 for q in site.papers_of(data) if q["attempts"])
    assert f'<span class="n">{n_papers:,}</span><span class="l">papers checked</span>' in home
    header = home[home.index('<header class="hero">'):home.index("</header>")]
    assert header.count("<p") == 3 and "<figure" not in header and 'class="shot"' not in home
    # The example is on the page for journals: a verified attempt of a real paper, with claims of several outcomes.
    papers = {q["doi"]: q for q in site.papers_of(data) if q["attempts"]}
    shown = site.home_example(data, attempts, papers)
    if shown:
        attempt, paper = shown
        assert attempt["tier"] != "runs" and attempt["findings"]
        assert sum(1 for n in site.outcome_counts(attempt, "paper").values() if n) >= 2
        page = (out / "journals" / "index.html").read_text()
        card = page[page.index('<figure class="shot">'):page.index("</figure>")]
        assert f'href="../papers/{paper["key"]}/"' in card and html.escape(paper["title"]) in card
        assert any(html.escape(site.squash(o["statement"])) in card for o in attempt["outcomes"])
    # A link to an attempt by its old anchor on the home page still reaches it.
    assert "location.hash.match(/^#attempt-(.+)$/)" in home


def test_the_journals_page_lists_the_journals_of_the_papers_attempted(built):
    data, out = built
    page = (out / "journals" / "index.html").read_text()
    assert "<h1>Encore for journals</h1>" in page
    assert site.CAUTION in page and 'href="../contact/"' in page
    # The four ways to work with us are numbered, and what follows them has a heading of its own.
    offers = page[page.index('id="offers"'):page.index('id="terms"')]
    assert re.findall(r'<span class="offer-n">(\d)</span>', offers) == ["1", "2", "3", "4"] and offers.count('class="panel"') == 4
    assert page.index('id="terms"') < page.index('id="confidential"') < page.index('id="limits"')
    journals = site.journal_counts(data)
    rows = [p for p in site.rows_cache(data)["papers"] if p["status"] == "attempted"]
    assert all(name not in ("Preprint", "Other journals", "Not recorded") for name, _ in journals)
    assert f"It holds checks of papers from {len(journals)} journals so far." in plain_text(page)
    assert [n for _, n in journals] == sorted((n for _, n in journals), reverse=True)
    for name, n in journals[:12]:
        assert n == sum(1 for p in rows if p["journal"] == name)
        assert f'journal={urllib.parse.quote(name)}">{html.escape(name)}</a><span class="num">{n:,}</span>' in page
    for path in ("registry/", "journals/", "check/"):
        assert f"<loc>{site.SITE_URL}{path}</loc>" in (out / "sitemap.xml").read_text()


def test_the_journals_page_leads_with_the_gap_and_keeps_its_detail_low(built):
    """The page for journals has the order of the page for institutions: the registry's numbers, the gap, the check
    in three steps and what the report holds, before the four ways to work with us. Confidentiality and the limits
    follow, then the example and the journals in the registry, and the pilot says what is available."""
    data, out = built
    page = (out / "journals" / "index.html").read_text()
    main = page[page.index("<header"):page.index("<footer>")]
    text = plain_text(main)
    # The numbers at the top are the sentence the page for institutions gives, so the two pages agree.
    evidence, shown = site.institutions_evidence(data)
    assert evidence and f'<p class="lede">{evidence} A check finds this while the authors can still fix it.</p>' in main
    assert f'<p class="lede">{evidence}</p>' in (out / "institutions" / "index.html").read_text()
    assert main.count('<a class="button" href="../contact/">Request a pilot</a>') == 2
    if shown:
        assert f'<a class="button secondary" href="../papers/{shown[1]["key"]}/">See an example record</a>' in main
        assert main.index('id="example"') < main.index(f'<p class="shot-title"><a href="../papers/{shown[1]["key"]}/">')

    order = ["gap", "check", "report", "offers", "terms", "confidential", "limits", "example", "your-journal", "contact"]
    assert [main.index(f'id="{i}"') for i in order] == sorted(main.index(f'id="{i}"') for i in order)
    assert re.findall(r"<h2[^>]*>(?:<span[^>]*>\d</span>)?([^<]+)</h2>", main) == [
        "The gap", "The check", "The report", "Four ways to work with us", "A pilot on your own papers",
        "Checks during review", "A public record for published papers", "Run it yourselves", "Confidentiality",
        "Limits", "An example record", "Journals in the registry", "Pilot"]
    checks = main[main.index('<table class="checks">'):main.index("</table>")]
    assert "<caption>Checks during review</caption>" in checks
    assert re.findall(r'<th scope="row">([^<]+)</th><td>([^<]+)</td>', checks) == [
        ("Text", "Plagiarism checkers"), ("Images", "Image-integrity checkers"), ("Data and code", "Encore")]
    steps = main[main.index('<ol class="steps">'):main.index("</ol>")]
    assert re.findall(r'<span class="offer-n">(\d)</span>', steps) == ["1", "2", "3"]
    report = main[main.index('id="report"'):main.index('id="offers"')]
    assert re.findall(r"<h3>([^<]+)</h3>", report) == [
        "An outcome for every claim", "Problems in the data", "Notebooks that run", "Independent verification"]

    # Confidentiality says where the manuscript goes, and the limits say that authors can respond.
    confidential = plain_text(main[main.index('id="confidential"'):main.index('id="limits"')])
    assert "A manuscript under review does not go through the public registry." in confidential
    assert "sent to Anthropic's models under its commercial terms" in confidential and "30 days" in confidential
    assert "your team can run the same check itself" in confidential
    limits = plain_text(main[main.index('id="limits"'):main.index('id="example"' if shown else 'id="your-journal"')])
    assert site.CAUTION in limits and "the agents that make it can be mistaken" in limits
    assert "Authors can respond to an attempt , to clarify a point or to correct the agent" in limits
    assert "The next attempt takes their response into account." in limits
    assert "Most checks so far are of neuroscience papers" in limits
    # The technical detail of a run is on the page of the command, one link away.
    assert "sandbox" not in text and "sandbox" in (out / "check" / "index.html").read_text()
    assert '<a href="../check/"><code>encore</code> command</a>' in main and '<a href="../method/">the method</a>' in main

    # The pilot says what is available and promises nothing that is not built.
    pilot = plain_text(main[main.index('id="contact"'):])
    assert "The checking tool and the public registry are available today." in pilot
    assert not re.search(r"\bportal|\bledger|\bdashboard|\bintegrat", text, re.I)
    assert not re.search(r"[$€£]|\bUSD\b|\bper (year|seat|paper|run|check|manuscript)\b|\bpric", text, re.I)
    house_style(main)


def plain_text(markup: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", markup)).split())


def house_style(main: str) -> None:
    """Headings are plain nouns, never questions, and the text never says "rather"."""
    heads = re.findall(r"<h[23][^>]*>(.*?)</h[23]>", main)
    assert not any(h.endswith("?") or re.match(r"(What|How|Why|Who|When|Where)\b", h) for h in heads), heads
    assert not re.search(r"\brather\b", plain_text(main), re.I)



def test_the_method_page_keeps_its_steps_in_one_column():
    # The audience pages lay a short list of steps out as a three-column grid (.steps). The method page's seven
    # steps sit in one column beside the diagram, so its own rule has to say so.
    css = (site.ROOT / "tools" / "site_assets" / "app.css").read_text()
    assert ".about .steps{display:block;" in css

def test_what_the_audience_pages_share_is_said_once_in_the_builder_and_in_full_on_the_method_page(built):
    """The pages for institutions, funders, authors and archives give the same middle step and the same limits, from
    one constant each, and link the method for the detail."""
    _, out = built
    method = (out / "method" / "index.html").read_text()
    assert 'id="limits"' in method and "respond to it" in method
    for path in ("institutions", "funders", "labs", "archives"):
        page = (out / path / "index.html").read_text()
        assert html.escape(site.CHECK_STEP) in page and site.LIMITS_HTML in page, path
        assert 'href="../method/"' in page[page.index("<header"):page.index("<footer>")], path


def test_the_caveat_is_in_the_foot_only_where_the_page_does_not_say_it(built):
    data, out = built
    note = "is not a judgement of the paper"
    for path in ("", "registry", "method", "journals", "institutions", "funders", "labs", "archives"):
        assert note not in (out / path / "index.html").read_text(), path
    paper = next(q for q in site.papers_of(data) if q["attempts"])
    for path in (f'papers/{paper["key"]}', "papers", "datasets"):
        assert note in (out / path / "index.html").read_text(), path


def test_the_institutions_page_is_for_decision_makers_and_gives_the_registrys_numbers(built):
    """The page for institutions is linked where the page for journals is. It is short and has no technical detail:
    the gap, the check in three steps, four benefits, the policy, privacy, limits and the pilot. Its numbers are the
    registry's, and it says what is built."""
    data, out = built
    page = (out / "institutions" / "index.html").read_text()
    main = page[page.index("<header"):page.index("<footer>")]
    assert "<h1>Encore for institutions</h1>" in page
    assert f"<loc>{site.SITE_URL}institutions/</loc>" in (out / "sitemap.xml").read_text()
    home = (out / "index.html").read_text()
    audiences = home[home.index('id="for"'):home.index('id="limits"')]
    assert "<h2>For journals, institutions, funders, authors and archives</h2>" in audiences
    assert re.findall(r"<h3>([^<]+)</h3>", audiences) == [
        "Journals", "Institutions", "Funders", "Authors and labs", "Archives"]
    assert '<a href="institutions/">Encore for institutions</a>' in audiences
    assert '<a href="funders/">Encore for funders</a>' in audiences
    footer = home[home.index("<footer>"):home.index("</footer>")]
    assert (footer.index('href="journals/">For journals</a>') < footer.index('href="institutions/">For institutions</a>')
            < footer.index('href="funders/">For funders</a>') < footer.index('href="labs/">For authors and labs</a>')
            < footer.index('href="archives/">For archives</a>'))

    # The numbers at the top are the registry's: the share of claims blocked, why most often, and the share of
    # papers whose published code disagrees with the paper.
    attempts = [a for atts in site.current_attempts(data).values() for a in atts]
    counts = site.outcome_counts(attempts)
    papers = [q for q in site.papers_of(data) if q["attempts"]]
    reasons = site.blocked_reasons(attempts)
    assert sum(reasons.values()) == counts["blocked"] and list(reasons.values()) == sorted(reasons.values(), reverse=True)
    text = plain_text(main)
    assert f'In our public registry of {len(papers):,} papers, {site.shares(counts)["blocked"]}% of the papers\' claims' in text
    assert ("most often because data were missing" in text) == (next(iter(reasons)) == "data_missing")
    n_code = site.code_mismatch_papers(data)
    assert n_code == sum(1 for q in papers if any(f["kind"] == "code_mismatch" for a in q["live"] for f in a["paper_notes"]))
    assert 0 < n_code < len(papers)
    assert f"In {round(100 * n_code / len(papers))}% of the papers, the published code disagreed with the paper." in text

    # The sections, in order: three numbered steps and four benefits between the gap and the policy.
    order = ["gap", "check", "benefits", "policy", "privacy", "limits", "registry", "contact"]
    assert [main.index(f'id="{i}"') for i in order] == sorted(main.index(f'id="{i}"') for i in order)
    checks = main[main.index('<table class="checks">'):main.index("</table>")]
    assert "<caption>Checks before submission</caption>" in checks
    assert re.findall(r'<th scope="row">([^<]+)</th><td>([^<]+)</td>', checks) == [
        ("Text", "Plagiarism checkers"), ("Images", "Image-integrity checkers"), ("Data and code", "Encore")]
    steps = main[main.index('<ol class="steps">'):main.index("</ol>")]
    assert re.findall(r'<span class="offer-n">(\d)</span>', steps) == ["1", "2", "3"]
    benefits = main[main.index('<div class="benefits">'):main.index('id="policy"')]
    assert re.findall(r"<h3>([^<]+)</h3>", benefits) == [
        "Compliance you can show", "Problems found early", "A standard for policy", "Better shared data"]
    policy = " ".join(main[main.index('id="policy"'):main.index('id="privacy"')].split())
    assert "before submitting a manuscript to a journal, run the check and respond to every finding" in policy

    # It is honest about what is built, asks for a pilot twice, shows the example the journals page shows, and
    # gives no prices.
    pilot = plain_text(main[main.index('id="contact"'):])
    assert "The checking tool and the public registry are available today." in pilot
    assert "are being built with our first pilot institutions" in pilot
    assert main.count('<a class="button" href="../contact/">Request a pilot</a>') == 2
    shown = site.home_example(data, attempts, {q["doi"]: q for q in papers})
    if shown:
        assert f'<a class="button secondary" href="../papers/{shown[1]["key"]}/">See an example record</a>' in main
        assert f'href="../papers/{shown[1]["key"]}/"' in (out / "journals" / "index.html").read_text()
    assert not re.search(r"[$€£]|\bUSD\b|\bper (year|seat|lab|run|check)\b|\bpric", text, re.I)
    # No technical detail: no code, file names or hashes, and none of the words of the design. It is short, and
    # the detail is one link away.
    assert "<code" not in main and "<pre" not in main
    assert not re.search(r"\.json\b|\bhash|SHA-?\d|\bprotocol|\bledger|\bsandbox|\bAPI\b", text, re.I)
    table = main[main.index('id="registry"'):main.index('id="contact"')]
    assert len(plain_text(main.replace(table, "")).split()) < 500           # two minutes of reading, before the table
    assert 'For research computing and IT: <a href="details/">technical details</a>.' in main
    house_style(main)


def test_the_institutions_page_names_the_institutions_with_the_most_papers_and_only_counts_them(built):
    """Low on the page for institutions, beside the statement that no agreement changes a public record, a table
    names the institutions with the most papers attempted, with the number of papers of each: no outcomes, no
    scores and no rank. The affiliations are read from papers/institutions.yaml, which tools/institutions.py
    writes from OpenAlex; the build asks the network for nothing."""
    data, out = built
    page = (out / "institutions" / "index.html").read_text()
    main = page[page.index("<header"):page.index("<footer>")]
    panel = main[main.index('id="registry"'):main.index('id="contact"')]
    assert main.index('id="privacy"') < main.index('id="registry"') and "<h2>Institutions in the registry</h2>" in panel
    text = plain_text(panel)
    assert ("The public registry tests published papers whatever their institution. These institutions have the "
            "most papers in it today.") in text
    assert ("A paper is counted once for each institution its authors list, and an institute, a hospital or a "
            "campus is counted under the institution it is part of.") in text
    assert f'Affiliations are from <a href="{site.OPENALEX_URL}">OpenAlex</a>.' in panel
    # The rows are the counts, the most first and then by name, down to the last institution with as many papers
    # as the twentieth.
    counts = site.institution_counts(data)
    assert counts == sorted(counts, key=lambda kv: (-kv[1], kv[0])) and len({name for name, _ in counts}) == len(counts)
    rows = re.findall(r'<tr role="row"><th scope="row" role="rowheader">([^<]+)</th><td role="cell">([\d,]+)</td></tr>', panel)
    assert [(html.unescape(name), int(n.replace(",", ""))) for name, n in rows] == counts[:len(rows)]
    assert site.INSTITUTIONS_SHOWN <= len(rows) <= 1.5 * site.INSTITUTIONS_SHOWN
    assert len(rows) == len(counts) or counts[len(rows)][1] < counts[len(rows) - 1][1]      # it does not end in a tie
    assert '<th scope="col" role="columnheader">Institution</th><th scope="col" role="columnheader">Papers</th>' in panel
    # A paper counts once for an institution, and only a paper attempted counts.
    known = site.institutions_known()
    attempted = {q["doi"] for q in site.papers_of(data) if q["attempts"]}
    assert all(n <= len(attempted) for _, n in counts)
    stanford = "https://ror.org/00f54p054"
    assert known["institutions"][stanford]["name"] == "Stanford University"
    n = sum(1 for doi in attempted
            if stanford in {site.counted_as(r, known["institutions"]) for r in known["papers"].get(doi, [])})
    assert ("Stanford University", n) in counts and n > 1
    # Nothing about what the checks found, and no rank.
    assert not re.search(r"reproduc|blocked|outcome|finding|score|rank|top|best|worst|%", text, re.I), text
    assert 'class="chip' not in panel and "<ol" not in panel
    assert all(name not in text for name in ("Aligning Science Across Parkinson",))
    # The table is on this page alone.
    for other in ("journals/index.html", "funders/index.html", "labs/index.html", "archives/index.html",
                  "institutions/details/index.html", "index.html"):
        assert 'class="inst-counts"' not in (out / other).read_text()


def test_a_hospital_or_an_institute_is_counted_under_its_one_university():
    institutions = {
        "u": {"name": "A University", "type": "education"},
        "system": {"name": "A University System", "type": "education"},
        "campus": {"name": "A Campus", "type": "education", "parents": ["system"]},
        "hospital": {"name": "A University Hospital", "type": "healthcare", "parents": ["u"]},
        "unit": {"name": "A Unit", "type": "facility", "parents": ["campus", "system"]},
        "shared": {"name": "A Shared Centre", "type": "facility", "parents": ["u", "campus"]},
        "society": {"name": "A Society", "type": "nonprofit"},
        "institute": {"name": "An Institute", "type": "facility", "parents": ["society"]},
    }
    as_ = lambda r: site.counted_as(r, institutions)
    assert as_("u") == "u" and as_("hospital") == "u"
    assert as_("campus") == "campus"                 # a university is itself, whatever it is under
    assert as_("unit") == "campus"                   # the nearest university, not the one above it
    assert as_("shared") == "shared"                 # several universities share it: it is itself
    assert as_("institute") == "institute" and as_("society") == "society"
    # A part named by hand is counted as the larger institution, university or not, and a paper that lists both
    # counts once.
    institutions["institute"]["part_of"] = "society"
    institutions["campus"]["part_of"] = "u"
    assert as_("institute") == "society" and as_("campus") == "u"
    assert {as_(r) for r in ("institute", "society")} == {"society"}


def test_the_parts_merged_by_hand_are_rows_of_the_larger_institution(built):
    """tools/institutions.py names by hand the parts OpenAlex's lineage does not join to the institution they
    belong to: the table has one row for the Howard Hughes Medical Institute, with Janelia's papers, and one for
    Columbia University, with the Zuckerman Institute's."""
    import institutions as tool
    data, out = built
    known = site.institutions_known()["institutions"]
    for part, whole in tool.MERGES.items():
        assert known[tool.ROR + part]["part_of"] == tool.ROR + whole and "part_of" not in known[tool.ROR + whole]
        assert site.counted_as(tool.ROR + part, known) == tool.ROR + whole
    assert sum(1 for inst in known.values() if "part_of" in inst) == len(tool.MERGES)
    counts = dict(site.institution_counts(data))
    for part in ("Janelia Research Campus", "Mortimer B. Zuckerman Mind Brain Behavior Institute", "NYU Langone Health",
                 "Allen Institute for Brain Science"):
        assert part not in counts
    papers = site.institutions_known()["papers"]
    attempted = {q["doi"] for q in site.papers_of(data) if q["attempts"]}
    hhmi, janelia = tool.ROR + "006w34k90", tool.ROR + "013sk6x84"
    assert counts["Howard Hughes Medical Institute"] == sum(
        1 for doi in attempted if {hhmi, janelia} & set(papers.get(doi, [])))


def test_the_institutions_file_names_each_institution_once_by_its_ror_id():
    """papers/institutions.yaml as tools/institutions.py writes it: every institution a paper lists, and every one
    above another, is in the file with a name and a type, under its ROR id."""
    known = site.institutions_known()
    institutions, papers = known["institutions"], known["papers"]
    assert known["schema_version"] == 1 and papers and institutions
    for ror, inst in institutions.items():
        assert re.fullmatch(r"https://ror\.org/0[0-9a-z]{8}", ror), ror
        assert inst["name"] == " ".join(inst["name"].split()) and inst["type"]
        above = inst.get("parents", []) + ([inst["part_of"]] if "part_of" in inst else [])
        assert all(p in institutions and p != ror for p in above)
    for doi, rors in papers.items():
        assert doi == doi.lower() and rors == sorted(set(rors)) and all(r in institutions for r in rors), doi
    used = {r for rors in papers.values() for r in rors}
    assert set(institutions) == used | {p for r in used for p in institutions[r].get("parents", [])
                                        + ([institutions[r]["part_of"]] if "part_of" in institutions[r] else [])}


def test_the_technical_details_for_institutions_say_what_is_not_built(built):
    """The technical page is under the page for institutions and not in the bar. It has the tool, the record, the
    three kinds of run, privacy, separation, the limits with the replicate numbers, and the status of each part."""
    data, out = built
    page = (out / "institutions" / "details" / "index.html").read_text()
    main = page[page.index("<header"):page.index("<footer>")]
    assert "<h1>Technical details for institutions</h1>" in main
    assert '<p class="crumbs"><a href="../">Encore for institutions</a> / Technical details</p>' in main
    assert f"<loc>{site.SITE_URL}institutions/details/</loc>" in (out / "sitemap.xml").read_text()
    # The bar has no tab for it: the tab of the page above it is lit, and is not marked as this page.
    bar = page[page.index('<nav class="top"'):page.index("</nav>")]
    assert [h for h in re.findall(r'<a class="tab" href="([^"]*)"', bar)] == ["../../registry/", "../../method/"]
    assert '<a href="../../institutions/" aria-current="true">Institutions</a>' in bar
    assert 'aria-current="page"' not in bar and 'class="regnav"' not in page
    home = (out / "index.html").read_text()
    assert "institutions/details/" not in home

    order = ["tool", "record", "runs", "registration", "public-record", "privacy", "separation", "limits", "status"]
    assert [main.index(f'id="{i}"') for i in order] == sorted(main.index(f'id="{i}"') for i in order)
    tool = plain_text(main[main.index('id="tool"'):main.index('id="record"')])
    assert "the model's provider receives what the agents read of the paper and the data" in tool
    assert "API key" in tool and "sandbox" in tool
    record = main[main.index('id="record"'):main.index('id="runs"')]
    assert "<code>record.json</code>" in record and f'href="{site.RECORD_SCHEMA_URL}"' in record and "SHA-256" in record
    # The three kinds of run, in order, each with whether it exists.
    runs = main[main.index('<table class="runs">'):main.index("</table>")]
    assert re.findall(r'<th scope="row">([^<]+)</th>', runs) == ["Personal", "Registered", "Public registry"]
    assert re.findall(r'<span class="tag[^"]*">([^<]+)</span>', runs) == [
        "Available today", "Being built with pilot institutions", "Available today"]
    assert "No payment changes, delays or" in main and site.CAUTION in main
    rep = site.REPLICATES
    limits = plain_text(main[main.index('id="limits"'):main.index('id="status"')])
    assert f'{rep["unanimous"]} of {rep["claims"]}' in limits and rep["unanimous"] < rep["claims"]
    assert f'on {rep["papers"]} papers' in limits
    # What is not built is said to be so: in the status panel, and wherever the ledger and the portal are described.
    status = main[main.index('id="status"'):]
    available, building = status.split("<h3>Being built with pilot institutions</h3>")
    assert "<h3>Available today</h3>" in available and "record.json" in available
    assert "ledger" not in available and "portal" not in available
    assert "Registered runs" in building and "ledger" in building and "portal" in building
    privacy = main[main.index('id="privacy"'):main.index('id="separation"')]
    assert "are being built with pilot institutions" in privacy and "will hold" in privacy and "will have" in privacy
    assert not re.search(r"[$€£]|\bUSD\b|\bper (year|seat|lab|run|check)\b|\bpric", plain_text(main), re.I)
    house_style(main)
    # The three kinds of run are on this page alone.
    for other in ("journals/index.html", "institutions/index.html", "funders/index.html", "index.html"):
        assert 'class="runs"' not in (out / other).read_text()


def test_the_funders_page_has_the_shape_of_the_institutions_page_and_names_no_funder(built):
    """The page for funders is for the people who decide, as the page for institutions is: the gap, the check in
    three steps, four benefits, the policy, the papers already published, privacy, limits and the pilot. Its numbers
    are the registry's. It names no funder, says what is built and gives no prices."""
    data, out = built
    page = (out / "funders" / "index.html").read_text()
    main = page[page.index("<header"):page.index("<footer>")]
    text = plain_text(main)
    assert "<h1>Encore for funders</h1>" in main and "<title>Encore for funders · " in page
    assert f"<loc>{site.SITE_URL}funders/</loc>" in (out / "sitemap.xml").read_text()
    assert ("You fund research on the condition that its data are shared. Encore checks that the shared data support "
            "the published findings, across every lab you fund.") in text
    # The evidence is the sentence the page for institutions gives, from the registry.
    evidence, shown = site.institutions_evidence(data)
    assert evidence and f'<p class="lede">{evidence}</p>' in main
    assert f'<p class="lede">{evidence}</p>' in (out / "institutions" / "index.html").read_text()
    assert main.count('<a class="button" href="../contact/">Request a pilot</a>') == 2
    if shown:
        assert f'<a class="button secondary" href="../papers/{shown[1]["key"]}/">See an example record</a>' in main

    order = ["gap", "check", "benefits", "policy", "published", "privacy", "limits", "contact"]
    assert [main.index(f'id="{i}"') for i in order] == sorted(main.index(f'id="{i}"') for i in order)
    assert re.findall(r"<h2[^>]*>([^<]+)</h2>", main) == [
        "The gap", "The check", "Benefits", "Policy", "Published papers", "Privacy", "Limits", "Pilot"]
    steps = main[main.index('<ol class="steps">'):main.index("</ol>")]
    assert re.findall(r'<span class="offer-n">(\d)</span>', steps) == ["1", "2", "3"]
    assert "A funded lab runs Encore on its paper and its data before it submits." in steps
    benefits = main[main.index('<div class="benefits">'):main.index('id="policy"')]
    assert re.findall(r"<h3>([^<]+)</h3>", benefits) == [
        "Proof of open data", "A view of the portfolio", "Help for grantees", "Data ready for reuse"]
    # The notebooks are said to have tested the claims, as on the page for institutions: not every claim reproduces.
    assert "the notebooks that tested the paper's claims" in plain_text(benefits) and "reproduce" not in benefits
    policy = plain_text(main[main.index('id="policy"'):main.index('id="published"')])
    assert ("The policy we suggest is “before submitting a manuscript to a journal, run the check and respond to "
            "every finding.”") in policy and '<a href="../institutions/#policy">how a lab responds</a>' in main
    privacy = plain_text(main[main.index('id="privacy"'):main.index('id="limits"')])
    assert "A lab's results before publication are private." in privacy
    assert "no agreement with a funder changes a public record" in privacy
    limits = plain_text(main[main.index('id="limits"'):main.index('id="contact"')])
    assert "The checks are made by AI agents, and agents make mistakes." in limits
    assert '<a href="../method/#limits">Reading an outcome</a>' in main

    # The pilot says what exists and what is being built, and the page gives no prices and names no funder.
    pilot = plain_text(main[main.index('id="contact"'):])
    assert "The checking tool and the public registry are available today." in pilot
    assert "Records for funders and the portfolio view are being built with our first pilot partners." in pilot
    assert "A pilot covers one program" in pilot
    assert not re.search(r"[$€£]|\bUSD\b|\bper (year|seat|lab|run|check|grant|paper)\b|\bpric", text, re.I)
    assert not re.search(r"\b(NIH|NSF|HHMI|Wellcome|Simons|Gates|Kavli|Sloan|Moore|Chan Zuckerberg|ERC|Foundation|Institutes?|"
                         r"endors|partner(ed|s) with)\b", text.replace("pilot partners", ""))
    assert "<code" not in main and "<pre" not in main and "<table" not in main
    assert not re.search(r"\.json\b|\bhash|SHA-?\d|\bprotocol|\bledger|\bsandbox|\bAPI\b", text, re.I)
    assert len(text.split()) < 550
    assert 'For technical staff: <a href="../institutions/details/">technical details</a>.' in main
    house_style(main)


def test_the_contact_page_gives_the_address_and_every_contact_link_leads_to_it(built):
    """The site has a contact page of its own: a few words on who we would like to hear from, the address, and
    where to go for the two things that are not email. It has no form, and its link fills in no subject. The bar,
    the foot and every "Request a pilot" button lead to it, and nothing links CatalystNeuro's contact page."""
    data, out = built
    page = (out / "contact" / "index.html").read_text()
    main = page[page.index("<header"):page.index("<footer>")]
    text = plain_text(main)
    assert "<h1>Contact</h1>" in main and f"<loc>{site.SITE_URL}contact/</loc>" in (out / "sitemap.xml").read_text()
    assert ("We would like to hear from you, whether you are at a university , a funder , a journal or an archive , "
            "or are an author whose paper is in the registry. Write to us about a pilot, a question about a record, "
            "an idea, or anything else.") in text
    for path in ("institutions", "funders", "journals", "archives", "labs"):
        assert f'<a href="../{path}/">' in main[:main.index("</header>")]
    # The address is there once, as a link whose text is the address itself: it can be clicked, copied and read
    # aloud. The link fills in no subject, and no entity or script hides the address.
    address = site.CONTACT_EMAIL
    assert address == "contact@encorescience.org"
    assert main.count(f'<a href="mailto:{address}">{address}</a>') == 1 and main.count("mailto:") == 1
    assert "subject=" not in page and "<form" not in main and "<input" not in main and "<script" not in main
    assert "&#" not in main and "<li" not in main
    # Responding to an attempt and asking for a run are not email: the page says where to go, a sentence each.
    forms = main[main.index('id="forms"'):]
    assert "To respond to an attempt on your paper, use the response form on the paper's page." in plain_text(forms)
    assert '<a href="../papers/">' in forms and f'<a href="{site.RUN_REQUEST_URL}">run request form</a>' in forms
    assert "Two things" not in text
    paper = next(q for q in site.papers_of(data) if q["attempts"])
    assert html.escape(site.RESPOND_URL) in (out / "papers" / paper["key"] / "index.html").read_text()
    house_style(main)
    bar = page[page.index('<nav class="top"'):page.index("</nav>")]
    assert '<a class="tab cta" href="../contact/" aria-current="page">Contact us</a>' in bar

    # Every page's bar and foot lead here, and so does every button, to the page itself.
    for path, label, n in (("journals", "Request a pilot", 2), ("institutions", "Request a pilot", 2),
                           ("funders", "Request a pilot", 2), ("archives", "Contact us", 1)):
        other = (out / path / "index.html").read_text()
        assert other.count(f'href="../contact/">{label}</a>') == n + (label == "Contact us"), path
        assert '<a class="tab cta" href="../contact/">Contact us</a>' in other and 'href="../contact/">Contact</a>' in other
    home = (out / "index.html").read_text()
    assert '<a class="button" href="contact/">Request a pilot</a>' in home
    assert 'href="/contact/"' in (out / "404.html").read_text()
    # The old address is gone from every page, and no link carries an anchor of the contact page. CatalystNeuro's
    # own site is still linked where a page says who develops Encore.
    for html_page in out.rglob("*.html"):
        assert not re.search(r"catalystneuro\.com/contact|contact/#", html_page.read_text()), html_page
    assert f'href="{site.CN_URL}"' in home and not hasattr(site, "CONTACT_URL")


def test_the_page_for_authors_and_labs_leads_to_the_check_and_to_their_papers_in_the_registry(built):
    """The page for authors and labs has the shape of the page for institutions: the gap, the check a lab runs
    itself, with the way on to "Check your data", what the registry holds of their papers and how to answer it, the
    badges with a real one, privacy and limits. Everything it describes exists, so it has no pilot."""
    data, out = built
    page = (out / "labs" / "index.html").read_text()
    main = page[page.index("<header"):page.index("<footer>")]
    text = plain_text(main)
    assert "<h1>Encore for authors and labs</h1>" in main and "<title>Encore for authors and labs · " in page
    assert f"<loc>{site.SITE_URL}labs/</loc>" in (out / "sitemap.xml").read_text()
    assert (out / "authors" / "index.html").is_file()          # authors/ stays the list of authors
    evidence, shown = site.institutions_evidence(data)
    assert evidence and f'<p class="lede">{evidence}</p>' in main
    assert re.findall(r"<h2[^>]*>([^<]+)</h2>", main) == [
        "The gap", "The check", "The registry", "Your papers", "A paper's page", "Responses", "New attempts", "Badges",
        "Privacy", "Limits"]
    order = ["gap", "check", "registry", "find", "paper", "respond", "request", "badges", "privacy", "limits"]
    assert [main.index(f'id="{i}"') for i in order] == sorted(main.index(f'id="{i}"') for i in order)

    # The check: three steps, and the button to the page that says how to run it, at the top and under the steps.
    steps = main[main.index('<ol class="steps">'):main.index("</ol>")]
    assert re.findall(r'<span class="offer-n">(\d)</span>', steps) == ["1", "2", "3"]
    assert main.count('<a class="button" href="../check/">Check your data</a>') == 2
    assert "The tool is free and open source, and it runs with your own Claude account." in text
    # The registry: where an author finds their papers, what a paper's page has, the response and the run request.
    registry = main[main.index('id="registry"'):main.index('id="badges"')]
    for href in ("../authors/", "../papers/", f"{site.PROTOCOL_BLOB}/docs/author-responses.md",
                 site.RUN_REQUEST_URL, site.QUEUE_DOC_URL):
        assert f'<a href="{href}">' in registry, href
    assert '<a class="button secondary" href="../authors/">Find your papers</a>' in main
    assert site.RUN_REQUEST_URL.endswith("template=run-request.yml")
    assert (REPO / ".github" / "ISSUE_TEMPLATE" / "run-request.yml").is_file() and (REPO / "docs" / "queue.md").is_file()
    assert "<code>encore request</code>" in registry and "given to the next attempt" in plain_text(registry)
    if shown:
        assert f'<a href="../papers/{shown[1]["key"]}/">See an example</a>' in registry
    # The badge shown is a real paper's, with the code a paper's own page gives for it.
    badges = main[main.index('id="badges"'):main.index('id="privacy"')]
    q, badge = site.example_paper_badge(data)
    assert (out / "badge" / "papers" / f'{q["key"]}.svg').is_file()
    assert f'<img src="../badge/papers/{q["key"]}.svg" alt="{html.escape(badge["alt"])}"' in badges
    snippet = f'<a href="{badge["url"]}"><img src="{badge["svg"]}" alt="{badge["alt"]}"></a>'
    assert f"<code>{html.escape(snippet)}</code>" in badges
    assert html.escape(snippet) in (out / "papers" / q["key"] / "index.html").read_text()
    assert f'href="{site.BADGES_DOC_URL}"' in badges
    # Privacy says what the provider receives, and the limits are those of the page for institutions.
    assert "the model's provider receives what the agents read of the paper and the data" in text
    institutions = plain_text((out / "institutions" / "index.html").read_text())
    for sentence in ("The checks are made by AI agents, and agents make mistakes.",
                     "A finding is a question for the lab to answer, not a verdict on the paper."):
        assert sentence in text and sentence in institutions
    assert "pilot" not in text.lower() and "being built" not in text
    assert not re.search(r"[$€£]|\bUSD\b|\bpric", text, re.I)
    assert len(plain_text(main.replace(html.escape(snippet), "")).split()) < 600      # beside the code of the badge
    house_style(main)


def test_the_page_for_archives_has_the_check_in_review_the_registrys_data_and_the_ways_to_more_runs(built):
    """The page for archives has the shape of the page for institutions: the gap, the check as a step of the
    archive's review, the registry's data on the archive's datasets, how to ask for more attempts or make them, and
    the limits. Its numbers are the registry's, and everything it describes exists, so it has no pilot."""
    data, out = built
    page = (out / "archives" / "index.html").read_text()
    main = page[page.index("<header"):page.index("<footer>")]
    text = plain_text(main)
    assert "<h1>Encore for archives</h1>" in main and "<title>Encore for archives · " in page
    assert f"<loc>{site.SITE_URL}archives/</loc>" in (out / "sitemap.xml").read_text()
    assert re.findall(r"<h2[^>]*>([^<]+)</h2>", main) == [
        "The gap", "Checks during review", "The registry's data", "Your archive's datasets", "A dataset's report",
        "Badges", "Open data", "More runs", "Requests", "Your own runs", "Limits"]
    order = ["gap", "check", "registry", "yours", "dataset", "badges", "open", "runs", "request", "own", "limits"]
    assert [main.index(f'id="{i}"') for i in order] == sorted(main.index(f'id="{i}"') for i in order)

    # The numbers at the top, and the datasets of each archive, are the registry's.
    rows = [d for d in site.rows_cache(data)["datasets"] if d["status"] == "attempted"]
    archives = site.attempted_archives(data)
    n_papers = sum(1 for q in site.papers_of(data) if q["attempts"])
    assert (f'checks of {n_papers:,} papers recorded {len(site.rows_cache(data)["findings"]):,} findings about the '
            f'data of {len(rows):,} datasets, in {len(archives)} archives.') in text
    listed = re.findall(r'<li><a href="\.\./datasets/\?archive=([a-z]+)">([^<]+)</a><span class="num">([\d,]+)</span></li>', main)
    assert sorted(k for k, _, _ in listed) == sorted(archives)
    # The archives with the most datasets come first, and those with as many are in the order of their names.
    assert listed == sorted(listed, key=lambda row: (-int(row[2].replace(",", "")), html.unescape(row[1]).lower()))
    for k, name, n in listed:
        assert name == html.escape(site.ARCHIVES[k]["name"].removeprefix("the "))
        assert int(n.replace(",", "")) == sum(1 for d in rows if d["archive"] == k) > 0
    # The datasets list has the filter those links set.
    assert ("archive", "Archive") in site.LISTS["datasets"]["facets"]

    # The check in review: three steps, the sources the command reads, and the page that says how to run it.
    steps = main[main.index('<ol class="steps">'):main.index("</ol>")]
    assert re.findall(r'<span class="offer-n">(\d)</span>', steps) == ["1", "2", "3"]
    assert ("It reads a directory of files, files at a URL, or a dataset in an archive, and for the DANDI Archive it "
            "can read a draft.") in text
    assert '<a class="button" href="../check/">Check your data</a>' in main
    check = (out / "check" / "index.html").read_text()
    assert "a directory of files" in check and "files at a URL" in check and "--draft" in check
    # A dataset's report has what the page says it has, and the badge shown is a real dataset's.
    key, badge = site.example_dataset_badge(data)
    archive, ident = site.split_key(key)
    assert (out / "badge" / archive / f"{ident}.svg").is_file()
    assert f'<a href="../{site.report_path(data, key)}"><img src="../badge/{archive}/{ident}.svg"' in main
    dataset = _report(data, out, key)
    assert "open findings" in dataset and re.search("Badges for (this dataset|" + re.escape(site.dataset_label(key)) + ")", dataset)
    assert f'href="{site.BADGES_DOC_URL}"' in main and (REPO / "docs" / "badges.md").is_file()
    # The records are open data: the licence the foot of every page states, and the file with them all.
    assert f'<a href="{site.REPO_URL}/blob/main/LICENSE-data">CC0</a>' in main and (REPO / "LICENSE-data").is_file()
    # Each record has a JSON file of its own, which the index lists, and the repository has them all.
    assert '<a href="../api/index.json">the index</a>' in main and (out / "api" / "index.json").is_file()
    assert f'<a href="{site.REPO_URL}">registry\'s repository</a>' in main
    assert '<a href="../api/">The\n' in main and (out / "api" / "index.html").is_file()
    assert '<a href="../api/">Data as JSON</a>' in page and "registry.json" not in page
    # More runs: the request form, the command and the queue, and an archive's own runs.
    runs = main[main.index('id="runs"'):main.index('id="limits"')]
    for href in (site.RUN_REQUEST_URL, site.QUEUE_DOC_URL, site.RUNNER_URL, f"{site.PROTOCOL_BLOB}/docs/outside-runs.md"):
        assert f'<a href="{href}">' in runs, href
    assert "<code>encore request</code>" in runs and "a repeat on a new version" in plain_text(runs)
    assert (use_protocol.PROTOCOL / "docs" / "outside-runs.md").is_file()
    limits = plain_text(main[main.index('id="limits"'):])
    assert "The checks are made by AI agents, and agents make mistakes." in limits
    assert "pilot" not in text.lower() and "being built" not in text
    assert not re.search(r"[$€£]|\bUSD\b|\bpric", text, re.I) and len(text.split()) < 600
    house_style(main)


def test_a_claim_shows_the_papers_own_words_when_quoted():
    claim = {"claim": "fig2", "statement": "Rates rise.", "source": "Figure 2B", "quote": "Firing rates rose <sharply>.",
             "outcome": "reproduced", "blocked_by": None, "notes": "It rose.", "deviations": [], "disagreed": False}
    html = site.claim_item(claim, "../")
    assert '<blockquote class="quote"><p>Firing rates rose &lt;sharply&gt;.</p></blockquote>' in html
    head, body = html.split("</summary>")
    # Where the paper says it is on the claim's own line, once, and the open claim's parts are labelled, in order.
    assert '<span class="source">Figure 2B</span>' in head and "Figure 2B" not in body
    assert body.index("<h5>From the paper</h5>") < body.index("blockquote") < body.index("<h5>Result</h5>") < body.index("It rose.")
    assert "Deviations from" not in body and "Reported statistics" not in body      # no empty parts
    assert "blockquote" not in site.claim_item({**claim, "quote": None}, "../")


def test_small_p_values_are_written_as_powers_of_ten():
    assert site.p_text(0.002) == "0.002"
    assert site.p_text(0) == "0"
    assert site.p_text(2.4e-5) == "2.4 × 10⁻⁵"
    assert site.p_text(4.9e-4) == "4.9 × 10⁻⁴"
    assert site.p_text(4e-66) == "4 × 10⁻⁶⁶"
    assert site.p_text(1e-10) == "10⁻¹⁰"


def test_a_claim_lists_the_statistics_the_paper_reports():
    stats = [{"about": "Onsets", "test": "Wilcoxon rank-sum", "p": 2.4e-5, "n": "206 and 179 units"},
             {"test": "t-test", "p": 0.05, "p_relation": "<", "corrected": "Bonferroni"},
             {"ci": {"level": 0.95, "low": 0.1, "high": 0.4, "unit": "Hz"}}]
    lines = [site.statistic_text(s) for s in stats]
    assert lines == ["Onsets: Wilcoxon rank-sum, p = 2.4 × 10⁻⁵ (n = 206 and 179 units)",
                     "t-test, p < 0.05, Bonferroni-corrected", "95% CI 0.1 to 0.4 Hz"]
    claim = {"claim": "a", "statement": "S.", "source": None, "statistics": stats, "outcome": "reproduced",
             "blocked_by": None, "notes": "N.", "deviations": [], "disagreed": False}
    html = site.claim_item(claim, "../")
    body = html.split("</summary>")[1]
    assert '<ul class="stats"><li>Onsets: Wilcoxon rank-sum' in body and body.index("stats") < body.index("N.")


def test_link_claims_are_counted_apart_from_the_papers_findings():
    attempt = {"outcomes": [{"claim": "a", "outcome": "reproduced", "data": "dataset"},
                            {"claim": "l", "outcome": "reproduced", "data": "with_inputs", "kind": "link"},
                            {"claim": "w", "outcome": "blocked", "data": "with_inputs"}]}
    assert sum(site.outcome_counts(attempt).values()) == 1
    assert sum(site.outcome_counts(attempt, "with_inputs").values()) == 1
    assert site.outcome_counts(attempt, "link")["reproduced"] == 1
    # A check of the link is a step of the work, not a result: the page's note of what is counted apart leaves it
    # out, and has the claims on outside data.
    note = site.outside_note([attempt])
    assert "check that the dataset" not in note and "1 claim that also uses data from outside the dataset" in note
    assert site.outside_note([{"outcomes": attempt["outcomes"][:2]}]) == ""
    # The overview folds them into a details block that names each group and its count.
    folded = site.outside_note([attempt], collapsed=True)
    assert folded.startswith('<details class="separate">')
    assert "Counted separately: claims using outside data (1)</summary>" in folded and "link" not in folded
    assert "<details" not in note


def test_a_check_of_the_link_is_under_provenance_and_not_among_the_claims(built):
    data, out = built
    seen = 0
    for q in site.papers_of(data):
        for a in q["attempts"]:
            links = [o for o in a["outcomes"] if o.get("kind") == "link"]
            if not links or len(q["attempts"]) > 1:
                continue
            seen += 1
            page = (out / "papers" / q["key"] / "index.html").read_text()
            claims, provenance = page.split('id="provenance"')[0], page.split('id="provenance"')[1]
            for o in links:
                # Its anchor is kept, under Provenance; it is not a claim in the list, and the page's counts of
                # outcomes do not mention it.
                assert f'id="claim-{o["claim"]}"' in provenance and f'id="claim-{o["claim"]}"' not in claims
                assert site.e(o["statement"]) in provenance
            assert "check that the dataset is the data behind the paper" not in page.lower()
            shown = [o for o in a["outcomes"] if o.get("kind") != "link"]
            assert claims.count('<li class="claim') == len(shown)
    assert seen


def test_a_claim_shows_its_id_which_the_response_form_asks_for():
    claim = {"claim": "fig2-rates", "statement": "Rates rise.", "source": "Figure 2B", "outcome": "reproduced",
             "blocked_by": None, "notes": "It rose.", "deviations": [], "disagreed": False}
    html = site.claim_item(claim, "../")
    # In view without opening the claim, once, at the end of the line under the statement, and itself the link to
    # the claim.
    head = html.split("</summary>")[0]
    assert ('<a class="claim-id" href="#claim-fig2-rates" title="The id of this claim, and a link to it">'
            'fig2-rates</a></div>') in head
    assert head.index('class="statement"') < head.index('class="claim-meta"') < head.index('class="claim-id"')
    assert html.count(">fig2-rates</a>") == 1 and "Claim id" not in html
    # Open, a claim tested in a notebook that has an executed copy leads to its cell there.
    assert "that tests this claim" not in html
    at_cell = site.claim_item({**claim, "cell": "../notebooks/demo/analysis.html#cell-id=ab12"}, "../")
    assert '<a href="../notebooks/demo/analysis.html#cell-id=ab12">See the notebook cell that tests this claim</a>' in at_cell
    at_top = site.claim_item({**claim, "cell": "../notebooks/demo/analysis.html"}, "../")
    assert '<a href="../notebooks/demo/analysis.html">See the notebook that tests this claim</a>' in at_top
    attempt = {"notebooks": [{"path": "analysis.ipynb", "executed": "notebooks/demo/analysis.html", "cells": {"claim:fig2-rates": "ab12"}},
                             {"path": "other.ipynb", "executed": None, "cells": {}}]}
    o = {"notebook": "analysis.ipynb", "output": "claim:fig2-rates"}
    assert site.cell_href({}, attempt, o, "../../") == "../../notebooks/demo/analysis.html#cell-id=ab12"
    assert site.cell_href({"notebooks_root": "https://x.org/"}, attempt, {**o, "output": "claim:gone"}, "../") == "https://x.org/notebooks/demo/analysis.html"
    assert site.cell_href({}, attempt, {"notebook": "other.ipynb", "output": "claim:a"}, "../") is None
    # The form's hint names ids as the page shows them, not numbers the page does not have.
    form = (REPO / ".github" / "ISSUE_TEMPLATE" / "author-response.yml").read_text()
    assert "C3, C7" not in form and "at the end of the line under the claim" in form


def test_a_closed_claim_gives_the_first_sentence_of_its_notes():
    notes = ("GC median latency 0.710 ms against MC 0.740 ms (Mann-Whitney P = 2.3e-14, Fig. 1E). The stored "
             "waveforms are cut off.")
    claim = {"claim": "fig1", "statement": "Rates <rise>.", "source": "Figure 1E", "outcome": "reproduced",
             "blocked_by": None, "notes": notes, "deviations": [], "disagreed": False}
    head, body = site.claim_item(claim, "../").split("</summary>")
    # In the summary, after the statement, whose markup is unchanged; the full notes are in the body.
    assert ('<p class="statement">Rates &lt;rise&gt;.</p><p class="gist">GC median latency 0.710 ms against MC '
            '0.740 ms (Mann-Whitney P = 2.3e-14, Fig. 1E).</p>') in head
    assert f'<p class="notes">{site.e(notes)}</p>' in body
    # A long first sentence is cut at a word, with an ellipsis; a short label is joined by the next sentence.
    long = site.gist("In " + "many long words " * 20 + "the rate rose. Then more.")
    assert long == "In " + "many long words " * 6 + "many long…"
    assert site.gist("Reading (b). The rate is 3 Hz in 9 sessions. More.") == "Reading (b). The rate is 3 Hz in 9 sessions."
    # No notes, no line.
    assert 'class="gist"' not in site.claim_item({**claim, "notes": ""}, "../")


def test_a_claim_not_stated_in_the_paper_says_it_is_inferred():
    claim = {"claim": "t", "statement": "Few respond.", "source": "Table S1", "inferred": "Numbers from Table S1.",
             "outcome": "reproduced", "blocked_by": None, "notes": "N.", "deviations": [], "disagreed": False}
    html = site.claim_item(claim, "../")
    assert '<p class="inferred"><strong>Not quoted:</strong> Numbers from Table S1.</p>' in html
    link = site.claim_item({**claim, "inferred": None, "kind": "link"}, "../")
    assert "checks the link to the paper’s data" in link



def test_an_outcome_that_rests_on_an_assumption_says_so():
    claim = {"claim": "t", "statement": "Few respond.", "source": "Figure 2", "outcome": "reproduced",
             "blocked_by": None, "notes": "N.", "deviations": ["Assumed a 1 s window, the paper's Figure 3."],
             "disagreed": False}
    assert "rests on an assumption" in site.claim_item({**claim, "assumed": True}, "../")
    assert "rests on an assumption" not in site.claim_item(claim, "../")

def test_the_schema_keeps_quotes_inferences_and_links_apart():
    from jsonschema import Draft202012Validator
    schema = Draft202012Validator(json.loads((use_protocol.PROTOCOL / "schemas" / "claims.schema.json").read_text()))
    base = {"schema_version": 2, "dataset": {"archive": "dandi", "id": "000001"}, "paper": "doi:10.1000/x"}
    claim = {"id": "a", "statement": "S.", "source": "Figure 1"}
    assert schema.is_valid({**base, "claims": [{**claim, "quote": "Q."}]})
    assert schema.is_valid({**base, "claims": [{**claim, "inferred": "From Table 1."}]})
    assert not schema.is_valid({**base, "claims": [{**claim, "quote": "Q.", "inferred": "From Table 1."}]})
    assert not schema.is_valid({**base, "claims": [{**claim, "kind": "link", "inferred": "From code."}]})
    assert schema.is_valid({**base, "claims": [{**claim, "statistics": [{"p": 0}]}]})


def test_stylesheets_and_scripts_are_named_by_their_contents(built):
    data, out = built
    page = (out / "pipeline" / "index.html").read_text()
    assert re.search(r'href="\.\./assets/app\.css\?v=[0-9a-f]{10}"', page)
    assert re.search(r'src="\.\./assets/progress\.js\?v=[0-9a-f]{10}"', (out / "registry" / "index.html").read_text())


def test_old_dandiset_links_redirect_to_the_dataset_reports(built):
    data, out = built
    for key in site.current_attempts(data):
        archive, ident = site.split_key(key)
        if archive != "dandi":   # only DANDI datasets had pages under dandisets/
            assert not (out / "dandisets" / ident).exists()
            continue
        old = (out / "dandisets" / ident / "index.html").read_text()
        assert f'url=../../{site.report_path(data, key)}"' in old
        for a in site.earlier_attempts(data, key):
            moved = (out / "dandisets" / ident / a["id"] / "index.html").read_text()
            assert f'url=../../../{site.attempt_own_path(data, a)}"' in moved
    assert 'url=../datasets/"' in (out / "dandisets" / "index.html").read_text()


def test_datasets_are_named_by_archive_and_id():
    assert site.dataset_label("dandi:000003") == "DANDI:000003"
    assert site.page_of("dandi:000003") == "datasets/dandi/000003/"
    assert site.dir_of("dandi:000003") == "000003" and site.dir_of("ebrains:abc") == "ebrains-abc"
    assert site.key_of_dir("000003") == "dandi:000003" and site.key_of_dir("ebrains-abc") == "ebrains:abc"


def test_a_dataset_with_claims_and_no_attempt_has_a_page_leading_to_its_papers_claims(built):
    data, out = built
    rows = json.loads((out / "data" / "pipeline.json").read_text())
    targets = {t["key"] for t in data["targets"]}
    for key in site.claims_only(data):
        # The pipeline lists the archives' targets. A dataset only a reuse paper names (targets/reuse.yaml) can be
        # outside them: it has its page, and no row.
        row = next((r for r in rows if r["key"] == key), None)
        assert (row is not None) == (key in targets)
        if row:
            assert row["page"] == site.page_of(key)
        page = (out / site.page_of(key) / "index.html").read_text()
        assert 'id="claim-' not in page and "Papers tested on this dataset" in page
        # Its paper's claims, read: the paper is attempted on its other datasets, or not yet at all.
        papers = [q for q in site.papers_of(data) if key in q["datasets"] and q["status"] in ("claims", "attempted")]
        assert papers and any(f'papers/{q["key"]}/"' in page for q in papers)


def test_a_dataset_waiting_on_a_person_links_its_issue():
    data = site.collect()
    label = data["targets"][0]["label"]
    data["issues"] = {label: "https://github.com/encorescience/encore-registry/issues/1"}
    row = next(r for r in site.pipeline_rows(data) if r["dataset"] == label)
    assert row["issue"] == data["issues"][label]
    page = site.page_pipeline(data)
    assert f'<a href="{data["issues"][label]}">waiting on you</a>' in page
    assert "has stopped on" in page and "1 paper</a>" in page


def test_the_queue_estimates_fill_the_lanes_in_order():
    q = {"full": ["000001", "000002", "000003", "000004"], "claims": ["000004", "000005"],
         "lanes": {"full": 2, "claims": 1}, "hours": {"full": 4.0, "claims": 0.5}}
    est = site.queue_estimates(q)
    # The lanes' current attempts are half done: the first two start in 2 hours, the next two in 6.
    assert [est[site.key_of_dir(f)]["hours"] for f in q["full"]] == [6.0, 6.0, 10.0, 10.0]
    assert est[site.key_of_dir("000005")] == {"kind": "claims", "place": 2, "hours": 1.25}
    # A dataset in both queues gets the full runner's estimate.
    assert est[site.key_of_dir("000004")]["kind"] == "full"
    # With the running chains' times, a lane is free when its chain should be done.
    q["running"] = {"000009": {"kind": "full", "hours": 1.0}}
    assert [site.queue_estimates(q)[site.key_of_dir(f)]["hours"] for f in q["full"]] == [4.0, 5.0, 8.0, 9.0]
    assert site.in_hours(0.4) == "within the hour" and site.in_hours(10.2) == "about 10 hours"
    assert site.in_hours(100) == "about 4 days" and site.in_hours(None) == ""


def test_the_pipeline_shows_each_queued_dataset_and_when_it_should_be_done():
    data = site.collect()
    first, second = (t["key"] for t in data["targets"][:2])
    third, fourth = (t["key"] for t in data["targets"][2:4])
    data["queue"] = {"full": [site.dir_of(first)], "claims": [],
                     "branches": [site.dir_of(second), site.dir_of(third), site.dir_of(fourth)],
                     "lanes": {"full": 3, "claims": 1}, "hours": {"full": 4.0, "claims": 0.25},
                     "running": {site.dir_of(third): {"kind": "full", "hours": 2.4},
                                 site.dir_of(fourth): {"kind": "full", "hours": 0.5}}}
    rows = {r["key"]: r for r in site.pipeline_rows(data)}
    assert rows[first]["queue"]["place"] == 1 and rows[second]["branch"] and rows[third]["running"]
    page = site.page_pipeline(data)
    # The first in the queue takes the lane that is free now.
    assert ">1 for an attempt</td>" in page and ">about 4 hours</td>" in page and ">branch open</td>" in page
    assert page.count(">running now</td>") == 2 and ">about 2 hours</td>" in page and ">within the hour</td>" in page
    assert "2 chains are running now" in page
    assert "1 paper waits for an attempt on 3 lanes, at about 4.0 hours each" in page


def test_the_pipeline_page_goes_by_paper(built):
    data, out = built
    rows = site.paper_pipeline_rows(data)
    steps = [key for key, _ in site.PAPER_STEPS]
    assert steps[0] == "match"
    states = {"done", "waiting", "todo", "deprecated", "none"}
    assert all(set(r["state"]) == set(steps) and {v[0] for v in r["state"].values()} <= states for r in rows)
    # Each listed paper once, whatever the number of its datasets, and every target under some paper.
    listed = [r["paper"] for r in rows if r["paper"]]
    assert sorted(listed) == sorted(site.paper_records.listed())
    shown = {d["key"] for r in rows for d in r["datasets"]}
    assert {t["key"] for t in data["targets"]} <= shown
    several = next(r for r in rows if r["paper"] and len(site.paper_records.listed()[r["paper"]]["datasets"]) > 1)
    assert len([r for r in rows if r["paper"] == several["paper"]]) == 1
    # A listed paper's match is made; a target no paper is listed for has it still to do (or has none).
    assert all(r["state"]["match"][0] in ("done", "todo", "waiting") for r in rows if r["paper"])
    assert all(r["state"]["match"][0] != "done" for r in rows if not r["paper"])
    page = (out / "pipeline" / "index.html").read_text()
    assert "Papers at each step" in page and ">Paper match</button>" in page and ">Datasets</button>" in page
    assert page.count("<tr data-match=") == len(rows)


def test_a_paper_is_attempted_when_each_of_its_datasets_has_been_used():
    data = site.collect()
    rows = {r["paper"]: r for r in site.paper_pipeline_rows(data) if r["paper"]}
    current = site.current_attempts(data)
    for key, body in site.paper_records.listed().items():
        doi = site.paper_records.doi_of(key)
        need = [d["key"] for d in body["datasets"] if d.get("available", True)]
        used = {k for k in need for a in current.get(k, []) if a["paper"].lower() == doi and not a.get("deprecated")}
        state = rows[key]["state"]["attempt"]
        if state[0] == "done":
            assert used == set(need)
        elif state[0] == "todo" and used:
            assert state[1] == f"{len(used)} of {len(need)} datasets"


def test_the_queue_by_paper_places_a_paper_once():
    data = site.collect()
    paper = next(r for r in site.paper_pipeline_rows(data) if r["paper"] and len(r["datasets"]) > 1)
    data["queue"] = {"full": [site.dir_of(d["key"]) for d in paper["datasets"]], "claims": [], "branches": [],
                     "lanes": {"full": 1, "claims": 1}, "hours": {"full": 4.0, "claims": 0.25},
                     "papers": {"full": [paper["paper"]], "claims": [], "branches": [], "running": {}}}
    row = next(r for r in site.paper_pipeline_rows(data) if r["paper"] == paper["paper"])
    assert row["queue"]["place"] == 1
    assert "1 paper waits for an attempt on 1 lane" in site.page_pipeline(data)


def test_a_reconciled_attempt_marks_its_findings_and_the_fixed_ones():
    earlier = {"id": "000001-demo-01", "findings": [{"kind": "data_missing", "statement": "No position."},
                                                    {"kind": "metadata_error", "statement": "Wrong age."}]}
    later = {"id": "000001-demo-02", "findings": [{"kind": "data_missing", "statement": "Position missing.", "found": None},
                                                  {"kind": "other", "statement": "Duplicates.", "found": None}],
             "reconciliation": {"earlier": "000001-demo-01", "blind": True, "findings": [
                 {"finding": 1, "status": "still_present", "now": 1, "note": "Same files."},
                 {"finding": 2, "status": "fixed", "note": "Age is set."}],
                 "outcomes": [{"claim": "c", "earlier": "reproduced", "note": "New version."}]}}
    site.reconcile([earlier, later])
    assert [f["status"] for f in later["findings"]] == ["still_present", "new"]
    assert later["reconciliation"]["gone"] == [{"status": "fixed", "note": "Age is set.", "statement": "Wrong age.",
                                                "kind": "metadata_error", "about": "data"}]
    assert later["reconciliation"]["outcomes"][0]["earlier"] == "reproduced"


def _response(name, labels, attempt="tingley-2021-01", paper="tingley-2021", orcid="_No response_"):
    body = (f"### Paper\n\n{paper}\n\n### Attempt\n\n{attempt}\n\n### Your name\n\n{name}\n\n"
            f"### Your role in the paper\n\nfirst author\n\n### ORCID iD\n\n{orcid}\n\n"
            "### Your view of the attempt\n\nSome outcomes are wrong\n\n### Claims you are responding to\n\nC3\n\n"
            "### Your response\n\nThe intervals in Figure 3 are bootstrapped.\n\n### Supporting links\n\n_No response_\n")
    return {"url": "https://github.com/x/y/issues/" + "".join(str(ord(c)) for c in name)[:12], "body": body, "state": "OPEN",
            "createdAt": "2026-11-07T00:00:00Z", "labels": [{"name": n} for n in ["author-response", *labels]]}


TINGLEY = {"key": "tingley-2021", "byline": "Tingley et al. 2021"}


def test_the_response_link_fills_in_the_paper_and_the_attempt():
    url = site.respond_link(TINGLEY, {"id": "tingley-2021-01"})
    assert "template=author-response.yml" in url and "paper=tingley-2021" in url and "attempt=tingley-2021-01" in url
    assert "title=Author+response%3A+Tingley+et+al.+2021" in url and "attempt=" not in site.respond_link(TINGLEY)


def test_a_response_names_its_paper_by_key_doi_or_page():
    doi = site.paper_records.doi_of("tingley-2021")
    for said in ("tingley-2021", doi, f"https://doi.org/{doi}", "https://encorescience.org/papers/tingley-2021/"):
        assert list(site.responses_by_paper([_response("A", ["author-confirmed"], paper=said)])) == ["tingley-2021"], said
    assert site.responses_by_paper([_response("A", [], paper="no such paper")]) == {}


def test_only_confirmed_author_responses_are_shown():
    rs = site.responses_by_paper([_response("A. Author", ["author-confirmed"]), _response("Someone", [])])
    assert list(rs) == ["tingley-2021"] and [r["shown"] for r in rs["tingley-2021"]] == [True, False]
    html = site.responses_block({"responses": rs}, TINGLEY)
    assert "A. Author" in html and "bootstrapped" in html and "Someone" not in html
    assert "1 response from someone who says they are an author awaits confirmation" in html
    assert "attempt tingley-2021-01" in html and "template=author-response.yml" not in html   # the form is linked once, under it


def test_a_paper_without_responses_has_no_responses_section():
    assert site.responses_block({"responses": {}}, TINGLEY) == ""


def test_an_attempts_page_shows_the_responses_to_it_and_to_the_paper_in_general():
    mine, other, general = (_response("A. Author", ["author-confirmed"]),
                            _response("Be Author", ["author-confirmed"], attempt="tingley-2021-02"),
                            _response("Cee Author", ["author-confirmed"], attempt="_No response_"))
    rs = site.responses_by_paper([mine, other, general, mine])
    page = site.responses_block({"responses": rs}, TINGLEY)
    assert page.count("A. Author") == 1 and "Be Author" in page and "Cee Author" in page
    one = site.responses_block({"responses": rs}, TINGLEY, {"id": "tingley-2021-01"})
    assert "A. Author" in one and "Cee Author" in one and "Be Author" not in one


def test_responses_are_on_the_papers_page_and_the_writers_page_and_not_the_datasets(tmp_path):
    data = site.collect()
    person = next(a for a in site.authors_of(data, site.paper_records.doi_of("tingley-2021")) if a.get("orcid"))
    data["responses"] = site.responses_by_paper([_response(person["name"], ["author-confirmed"], orcid=person["orcid"])])
    site.build(data, tmp_path)
    paper = (tmp_path / "papers" / "tingley-2021" / "index.html").read_text()
    # On the paper's page, under the summary: the writer's name opens their page, as their ORCID iD has one.
    assert "Responses from the paper&rsquo;s authors" in paper and "bootstrapped" in paper
    assert f'<strong><a href="../../authors/{person["orcid"]}/">{site.e(person["name"])}</a></strong>' in paper
    assert paper.count("Respond to this attempt</a>") == 1 and "attempt=tingley-2021-" in paper
    # Their own page has a Responses tab with it, naming the paper.
    theirs = (tmp_path / "authors" / person["orcid"] / "index.html").read_text()
    assert 'data-panel="responses"' in theirs and "bootstrapped" in theirs and 'papers/tingley-2021/">Tingley et al. 2021</a>' in theirs
    # A dataset's own page has neither the responses nor the form: a response is to a paper's attempt.
    dataset = (tmp_path / "datasets" / "dandi" / "000363" / "index.html").read_text()
    assert "Open findings about the data" in dataset and "bootstrapped" not in dataset and "Respond to" not in dataset


def test_the_response_form_is_on_paper_and_attempt_pages(built):
    data, out = built
    paper = (out / "papers" / "tingley-2021" / "index.html").read_text()
    assert "Respond to this attempt</a>" in paper and "paper=tingley-2021&amp;" in paper and "attempt=tingley-2021-" in paper
    # A paper with several current attempts does not choose one for the writer; each attempt's page does.
    several = (out / "papers" / "semenov-2026" / "index.html").read_text()
    assert "Respond to an attempt</a>" in several and "attempt=semenov-2026" not in several
    assert "attempt=semenov-2026-03" in (out / "papers" / "semenov-2026" / "semenov-2026-03" / "index.html").read_text()
    assert "Respond to" not in (out / "datasets" / "dandi" / "000363" / "index.html").read_text()
    # No one has a Responses tab while there are no responses.
    assert 'data-panel="responses"' not in (out / "authors" / next(iter(site.author_index(data))) / "index.html").read_text()


def test_the_journal_filter_names_at_most_the_top_journals(built):
    _, out = built
    rows = json.loads((out / "data" / "datasets.json").read_text())
    named = {r["journal"] for r in rows} - {"Preprint", "Other journals", "Not recorded"}
    assert len(named) <= site.TOP_JOURNALS and all(r["journal"] for r in rows)


def test_each_attempted_paper_has_a_page_listed_under_results(built):
    import json
    _, site = built
    papers = json.loads((site / "data" / "papers.json").read_text())
    attempted = [p for p in papers if p["status"] == "attempted"]
    assert attempted and all((site / p["page"] / "index.html").is_file() for p in attempted)
    page = (site / "papers" / "tingley-2021" / "index.html").read_text()
    assert "A metabolic function of the hippocampal sharp wave-ripple" in page and "tingley-2021-01" in page
    # The paper's page stands on its own: its claims, with their outcomes, tests and notes, are on the page, and no
    # claim sends the reader to a dataset's page. So are the findings, notebooks, verification and provenance.
    assert 'id="claim-' in page and "/#claim-" not in page
    for panel in ("claims", "notebooks", "verification", "differences", "provenance"):
        assert f'<section class="tabpanel" id="{panel}">' in page
    # The page is the report on the paper's dataset too, with the findings about the data first.
    assert page.index('data-panel="findings" data-first') < page.index('data-panel="claims"')
    assert page.index('<section class="tabpanel" id="findings">') < page.index('<section class="tabpanel" id="claims">')
    # The header has one table of the paper's datasets, each with its version, findings and links, once.
    assert page.count('<div class="sets" id="datasets">') == 1 and ">Paper</a>" not in page and "JSON (" not in page
    assert '<a href="../../papers/">Papers</a>' in page and '<a href="#data-dandi-000233">DANDI:000233</a>' in page
    # Every attempted paper's page has each claim of its latest attempts, once.
    import build_site
    for q in build_site.papers_of(_):
        if q["attempts"]:
            text = (site / "papers" / q["key"] / "index.html").read_text()
            for a in q["attempts"]:
                assert all(text.count(f'id="claim-{o["claim"]}"') >= 1 for o in a["outcomes"]), q["key"]
    # And the dataset's address leads to it.
    assert 'url=../../../papers/tingley-2021/"' in (site / "datasets" / "dandi" / "000233" / "index.html").read_text()
    # The result leads: under the title, how many claims reproduced and the summary come before the datasets, which
    # sit with the paper's DOI, tags and verification badge in the side column. So on an attempt's page.
    for path in (("papers", "tingley-2021"), ("papers", "kim-2022", "kim-2022-01")):
        text = site.joinpath(*path, "index.html").read_text()
        head = text[text.index('<header class="page"'):text.index("</header>")]
        result, summary = head.index('<p class="result-line">'), head.index('<div class="attempt-summary">')
        side, sets = head.index('<aside class="phead-side"'), head.index('<div class="sets" id="datasets">')
        assert head.index("<h1>") < result < summary < side < sets, path
        assert 'class="reproduced"' in head[result:summary] and 'class="bar"' not in head
        assert 'class="tier' in head[side:] and "doi:" in head[side:] and "doi:" not in head[:side]
    # A paper on several datasets lists them all; the tab bar leads to the papers and to the datasets.
    semenov = (site / "papers" / "semenov-2026" / "index.html").read_text()
    assert all(f"DANDI:{d}" in semenov for d in ("001515", "001516", "001526"))
    nav = (site / "index.html").read_text()
    assert 'href="papers/"' in nav and 'href="datasets/"' in nav and 'class="menu"' not in nav


def test_links_are_underlined_except_where_nearly_every_word_is_one():
    """Links keep the browser's underline by default. Only the dense areas (the datasets table, list rows, crumbs,
    attempts, footer) quiet it, each with one scoped rule, and there it comes back on hover and keyboard focus."""
    css = (site.ROOT / "tools" / "site_assets" / "app.css").read_text()
    # The base rule colours links and does not remove their underline.
    assert re.search(r"^a\{color:var\(--link\)\}$", css, re.M)
    assert not re.search(r"^a\{[^}]*text-decoration", css, re.M)
    quiet = re.search(r"^:where\((.*?)\) a:not\(\[class\]\)\{text-decoration:none\}$", css, re.M)
    thin = re.search(r"^:where\((.*?)\) a:not\(\[class\]\)\{text-decoration:underline;", css, re.M)
    back = re.search(r"^:where\((.*?)\) a:not\(\[class\]\):is\(:hover,:focus-visible\)\{text-decoration:underline", css, re.M)
    assert quiet and thin and back
    assert {".sets th", ".row .id", ".row .meta"} <= set(quiet[1].split(","))
    assert {".crumbs", "footer"} <= set(thin[1].split(","))
    assert {".sets", ".row .meta", ".crumbs", ".timeline", "footer"} <= set(back[1].split(","))
    # Running text is never in the scope, and keyboard focus keeps its outline.
    for prose in (".lede", ".notes", ".caution", ".about", ".claim", ".sub"):
        assert prose not in quiet[1] + thin[1] + back[1]
    assert ":focus-visible{outline:2px solid var(--accent)" in css and "outline:none" not in css


def test_a_dataset_only_a_reuse_paper_names_is_a_target_of_the_site():
    """DANDI:000978 names no paper, so no archive list has it; wakhloo-2026 reuses it (targets/reuse.yaml)."""
    data = site.collect()
    archive = {t["key"] for t in site.all_targets()}
    outside = [t for t in data["targets"] if t["key"] not in archive]
    assert outside and all(t.get("reuse_only") and t["match"] == "matched" for t in outside)
    listed = {d["key"] for body in site.paper_records.listed().values() for d in body["datasets"]}
    # One that no paper is listed for is there because an attempt used it.
    assert {t["key"] for t in outside} - listed <= {a["key"] for a in data["attempts"]}
    for t in [t for t in outside if t["key"] in listed]:
        # Its paper is one of those listed for it (several papers can reuse one dataset).
        papers = {site.paper_records.doi_of(key) for key, body in site.paper_records.listed().items()
                  if t["key"] in {d["key"] for d in body["datasets"]}}
        assert t["paper"] in papers and t["name"] != t["label"]
        assert isinstance(t["size_gb"], float) and isinstance(t["files"], int)
    # Each has its row in the pipeline and in the datasets list, as the tests of both expect of an attempted dataset.
    assert {t["key"] for t in outside} <= {r["key"] for r in site.pipeline_rows(data)}
    assert data["queue_counts"]["with_a_paper"] == len(data["targets"])


def test_the_overview_leads_with_papers():
    """The papers are the primary index: the first tile, and the measure the charts show first."""
    panel = site.progress_panel(site.collect())
    assert list(site.PROGRESS_METRICS)[0] == site.PROGRESS_DEFAULT == "papers"
    first = panel.index('data-metric="papers"')
    assert first < panel.index('data-metric="datasets"')
    assert 'data-metric="papers" aria-pressed="true"' in panel and 'data-metric="datasets" aria-pressed="false"' in panel
    assert ">Papers attempted over time</h2>" in panel and ">Papers attempted, new each day</h2>" in panel


def test_the_archive_charts_colour_dandi_and_crcns_and_fold_the_other_archives():
    """Three archive colours, none an outcome's: DANDI and CRCNS each have one, every other archive shares the third."""
    data = site.collect()
    p = site.progress_data(data)
    keys = [a["key"] for a in p["archives"]]
    assert keys[: len([k for k in keys if k in site.OWN_COLOUR])] == [k for k in site.OWN_COLOUR if k in keys]
    assert all(a["slot"] in (1, 2, 3) for a in p["archives"])
    present = {site.split_key(a["key"])[0] for a in data["attempts"]}
    if present - set(site.OWN_COLOUR):
        other = next(a for a in p["archives"] if a["key"] == "other")
        assert other["slot"] == 3 and other["label"].startswith("Other archives (")
    # Every dataset is counted once, in its archive's series or in the other archives'.
    rows = p["series"]["all"]
    assert sum(rows["datasets"]) == sum(sum(rows[f"archive:{k}"]) for k in keys)
    css = (site.ROOT / "tools" / "site_assets" / "app.css").read_text()
    assert "--archive-4" not in css


def test_muted_text_keeps_the_wcag_aa_contrast_in_both_themes():
    """Small gray text (dates, journals, claim sources, counts) needs 4.5:1 on every background it sits on, and must
    stay lighter than the secondary text so the two still read as two levels."""
    css = (site.ROOT / "tools" / "site_assets" / "app.css").read_text()

    def theme(selector):
        block = css.split(selector, 1)[1].split("}", 1)[0]
        return dict(re.findall(r"--([a-z0-9-]+):(#[0-9a-f]{6})", block))

    def ratio(a, b):
        def lum(h):
            c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
            return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
        hi, lo = sorted([lum(a), lum(b)], reverse=True)
        return (hi + 0.05) / (lo + 0.05)

    light = theme(":root{")
    dark_system = theme(":root:not([data-theme=light]){")
    dark_chosen = theme(":root[data-theme=dark]{")
    assert dark_system == dark_chosen  # the two copies of the dark theme stay in step
    for colours in (light, {**light, **dark_chosen}):
        for text in ("muted", "good-text"):
            for background in ("surface", "panel", "hover"):
                assert ratio(colours[text], colours[background]) >= 4.5, (text, background, colours[text])
        assert ratio(colours["muted"], colours["surface"]) < ratio(colours["text2"], colours["surface"]) - 2


def test_the_datasets_list_is_for_curators_and_the_papers_list_finds_a_paper_by_its_datasets(built):
    import json
    data, out = built
    # The datasets list has the datasets an attempt used, by what was found about their data; the old address of
    # the DANDI list leads to it.
    page = (out / "datasets" / "index.html").read_text()
    config = json.loads(page.split('id="list-config">')[1].split("</script>")[0])
    assert config["only"] == {"status": ["attempted"]} and config["sorts"][0] == {
        "key": "serious", "label": "Most serious first", "by": ["-changes", "-major", "-findings"]}
    assert config["sorts"][1]["key"] == "-findings"
    assert [f["key"] for f in config["facets"]][:3] == ["archive", "found", "tested"]
    assert set(config["labels"]["tested"]) >= set(site.VERSION_STATES)
    assert 'aria-current="page">Datasets' in page
    assert 'url=../datasets/"' in (out / "dandisets" / "index.html").read_text()
    assert "datasets/</loc>" in (out / "sitemap.xml").read_text()
    rows = json.loads((out / "data" / "datasets.json").read_text())
    tested = [r for r in rows if r["status"] == "attempted"]
    assert tested and all(set(r["tested"]) <= set(site.VERSION_STATES) for r in tested)
    assert f'<span class="n">{len(tested):,}</span>' in page
    # The papers list still finds a paper by its datasets, and filters by what was found about them.
    keys = [k for k, _ in site.LISTS["papers"]["facets"]]
    assert "found" in keys and "converted" in keys
    rows = json.loads((out / "data" / "papers.json").read_text())
    named = [r for r in rows if any(d.get("name") for d in r["datasets"])]
    assert named and all({"found", "converted"} <= set(r) for r in rows)
    # A finding's kind, on any page, opens the datasets with an open finding of that kind.
    assert 'datasets/?found=' in _report(data, out, "dandi:000233")
    assert 'papers/?found=' not in (out / "index.html").read_text()


def test_the_datasets_list_says_how_many_papers_each_dataset_has(built):
    data, out = built
    rows = json.loads((out / "data" / "datasets.json").read_text())
    theirs: dict = {}
    for q in site.papers_of(data):
        for k in q["datasets"]:
            theirs.setdefault(k, []).append(q)
    several = 0
    for r in rows:
        papers = theirs.get(r["id"], [])
        # Every paper associated with the dataset, attempted or not, those with an attempt first.
        assert r["n_papers"] == len(papers) == len(r["papers"])
        assert {q["byline"] for q in papers} == {x["byline"] for x in r["papers"]}
        assert [x["attempted"] for x in r["papers"]] == sorted((x["attempted"] for x in r["papers"]), reverse=True)
        assert r["paper_count"] == ("one" if len(papers) == 1 else "several" if papers else None)
        several += len(papers) > 1
    assert several
    config = json.loads((out / "datasets" / "index.html").read_text().split('id="list-config">')[1].split("</script>")[0])
    assert {"key": "-n_papers", "label": "Most papers"} in config["sorts"]
    assert {"key": "paper_count", "label": "Papers"} in config["facets"]
    js = (site.ASSETS / "list.js").read_text()
    assert "r.papers" in js and "not yet tested" in js


def test_a_version_is_said_in_words(built):
    a = {"dataset_version": "0.240101.0000", "dataset": {"doi": "10.48324/dandi.000001/0.240101.0000"}}
    assert site.version_state(a) == "published" and site.version_plain(a) == "version 0.240101.0000"
    assert 'href="https://doi.org/10.48324/dandi.000001/0.240101.0000"' in site.version_text(a)
    for v, state, words in (("draft", "draft", "the unpublished draft"), ("unversioned", "unversioned", "unversioned files"),
                            (None, "unknown", "a version not recorded")):
        a = {"dataset_version": v, "dataset": {}}
        assert site.version_state(a) == state and site.version_plain(a) == words
        assert "version unversioned" not in site.version_text(a)
    # Newest version first: a draft after every published version, which are dated.
    order = [{"dataset_version": v, "date": "2026-01-01", "id": "x"} for v in ("0.240101.0000", "draft", None, "0.230101.0000")]
    assert [a["dataset_version"] for a in sorted(order, key=site.version_order, reverse=True)] == [
        "draft", "0.240101.0000", "0.230101.0000", None]


def test_every_paper_has_a_page_and_every_list_links_to_it(built):
    # A paper not tested yet has a page too, which says so, so that the lists of datasets, papers and authors open
    # the paper's page in the registry, never the paper's DOI.
    data, out = built
    untested = 0
    for q in site.papers_of(data):
        page = (out / "papers" / q["key"] / "index.html").read_text()
        assert site.e(q["title"]) in page and f'https://doi.org/{site.e(q["doi"])}' in page
        if not q["attempts"] and q["status"] != "claims":
            untested += 1
            assert "Not tested yet." in page
    assert untested
    for name in ("datasets", "papers", "authors"):
        rows = json.loads((out / "data" / f"{name}.json").read_text())
        pages = [r["page"] for r in rows] if name == "papers" else [q["page"] for r in rows for q in r.get("papers") or []]
        assert pages and all(x and x.startswith("papers/") and (out / x / "index.html").is_file() for x in pages), name
    # The list opens each paper's page; the DOI is offered only as a link of its own, labelled "doi".
    js = (site.ASSETS / "list.js").read_text()
    assert "doi.org/${esc(q.doi)}" not in js and "r.page ? root + r.page : `https://doi.org" not in js


def test_a_paper_with_claims_and_no_attempt_shows_its_claims_on_its_page(built):
    data, out = built
    papers = [q for q in site.papers_of(data) if q["status"] == "claims"]
    assert papers
    for q in papers:
        page = (out / "papers" / q["key"] / "index.html").read_text()
        files = [f for k in q["datasets"] for f in data["claim_files"].get(k, []) if f["paper"].lower() == q["doi"]]
        ids = {c["id"] for f in files for c in f["claims"]}
        assert ids and all(f'id="claim-{i}"' in page for i in ids), q["key"]
        assert "Not attempted yet" in page and "No attempt on this paper yet" not in page


def test_a_finding_is_about_the_data_or_the_paper_and_shown_where_it_belongs(built):
    data, out = built
    # By its kind unless the record says: the paper for these three kinds.
    assert site.ABOUT_PAPER == {"methods_unavailable", "code_mismatch", "paper_inconsistency"}
    seen_notes = 0
    for dandiset, attempts in site.current_attempts(data).items():
        report = _report(data, out, dandiset)
        for a in attempts:
            assert all(f["about"] == "data" for f in a["findings"])
            assert all(f["about"] == "paper" for f in a["paper_notes"])
            if a.get("deprecated"):
                continue
            paper_page = _paper_page(data, out, a)
            for f in a["paper_notes"]:
                seen_notes += 1
                assert site.e(f["statement"]) in paper_page
                # A note on a paper is on that paper's page only, not in the report of a dataset it reuses.
                assert report == paper_page or site.e(f["statement"]) not in report
            # A finding about the data is in the dataset's report, and on the page of the paper whose attempt found it.
            for f in a["findings"]:
                assert site.e(f["statement"]) in report and site.e(f["statement"]) in paper_page
    assert seen_notes


def test_a_finding_that_names_its_datasets_is_on_those_datasets_only():
    import jsonschema, json
    schema = json.loads((use_protocol.PROTOCOL / "schemas" / "attempt.schema.json").read_text())["properties"]["findings"]
    ok = [{"kind": "other", "statement": "S.", "about": "data", "datasets": ["000001"]}]
    jsonschema.validate(ok, schema)
    for bad in ([{"kind": "other", "statement": "S.", "about": "both"}], [{"kind": "other", "statement": "S.", "datasets": []}]):
        try:
            jsonschema.validate(bad, schema)
        except jsonschema.ValidationError:
            continue
        raise AssertionError(bad)



def test_a_critical_finding_is_presented_as_one_only_when_someone_else_checked_it():
    # The attempt's own rating (pilot-18 on), which the verifier reviews in round 2.
    f = {"kind": "other", "statement": "Two sessions are one.", "about": "data", "severity": "critical"}
    rounds = lambda agrees: [{"results": []}, {"results": [], "findings": [{"finding": 1, "agrees": agrees, "reason": "Cell 4 shows it."}]}]
    assert site.finding_severity({"findings": [f]}, f, 1) == {"severity": "critical", "changes_results": False, "checked": None}
    assert site.finding_severity({"verifications": rounds(True)}, f, 1) == {
        "severity": "critical", "changes_results": True, "checked": "Cell 4 shows it."}
    assert not site.finding_severity({"verifications": rounds(False)}, f, 1)["changes_results"]
    assert not site.finding_severity({"verifications": rounds(True)}, {**f, "severity": "major"}, 1)["changes_results"]
    assert not site.finding_severity({"verifications": rounds(True)}, f, 2)["changes_results"]   # another finding's review
    # An earlier attempt's finding, rated by a later review (`findings_review`), and checked in it or not.
    old = {"kind": "other", "statement": "Two sessions are one.", "about": "data"}
    review = lambda **more: {"findings_review": {"findings": [{"finding": 1, "severity": "critical", **more}]}}
    assert site.finding_severity(review(), old, 1) == {"severity": "critical", "changes_results": False, "checked": None}
    assert site.finding_severity(review(confirmed=True, note="Cell 9."), old, 1) == {
        "severity": "critical", "changes_results": True, "checked": "Cell 9."}
    assert not site.finding_severity(review(confirmed=False, note="Not shown."), old, 1)["changes_results"]
    assert site.finding_severity({}, old, 1) == {"severity": None, "changes_results": False, "checked": None}


def test_problems_that_change_results_come_first_under_their_version_in_a_datasets_report(built):
    data, out = built
    rows = {r["id"]: r for r in json.loads((out / "data" / "datasets.json").read_text())}
    overview = (out / "index.html").read_text()
    hit = set()
    for key, atts in site.current_attempts(data).items():
        live = [a for a in atts if not a.get("deprecated")]
        if not live:
            continue
        # Only a problem that is in the dataset's newest version counts as one that changes results now.
        worst = [f for a in live for f in a["findings"] if site.counts_now(f)]
        # The tab of data findings on a paper's page; what leads the page has the first sentence of each problem too.
        page, home = _report(data, out, key), site.home_of(data, key)
        if home:
            page = page[page.index('id="findings"'):page.index('id="claims"')]
        single = not home or site.used_by(home) == [key]
        # The heading is there only with such a finding; each is listed once, under it, with what the check found.
        rest = [f for a in live for f in a["findings"] if not f["changes_results"] and f["scope"] == "current"]
        for f in worst[:1]:
            for g in rest[:1]:
                # With more than one version tested, the two can sit under different versions, and then the page has
                # no "Other findings" heading at all; test that first, as page.index raises when the heading is absent.
                assert not single or len({site.version_text(a) for a in live}) > 1 \
                    or page.index(site.e(f["statement"])) < page.index("Other findings") < page.index(site.e(g["statement"]))
        assert ("Problems that change results" in page) == bool(worst) or not single
        assert (site.CHANGES_RESULTS in rows[key]["found"]) == bool(worst)
        for f in worst:
            assert f["severity"] == "critical" and f["checked"]
            assert page.count(site.e(f["statement"])) == 1 and f"Checked: {site.e(f['checked'])}" in page
            # Under the version of the dataset it was found on, before that version's other findings.
            assert not single or page.index('<h3 class="vhead">Dataset') < page.index("Problems that change results") < page.index(site.e(f["statement"]))
        if worst:
            hit.add(key)
    # The Overview does not count them.
    assert hit and "changes results" not in overview and site.CHANGES_RESULTS not in overview


def test_a_papers_page_names_its_authors_and_each_with_an_orcid_has_a_page_of_their_papers(built):
    data, out = built
    index = site.author_index(data)
    assert index and (out / "authors" / "index.html").is_file()
    # Every author with an ORCID iD has a page with all of their papers in the registry.
    rows = {r["id"]: r for r in json.loads((out / "data" / "authors.json").read_text())}
    assert set(rows) == set(index)
    theirs: dict = {}
    for q in site.papers_of(data):
        for a in site.authors_of(data, q["doi"]):
            if a.get("orcid"):
                theirs.setdefault(a["orcid"], []).append(q)
    for orcid, author in index.items():
        page = (out / "authors" / orcid / "index.html").read_text()
        assert f'href="https://orcid.org/{orcid}"' in page and site.e(author["name"]) in page
        papers = theirs.get(orcid, [])
        # Their datasets: every dataset in the registry that names the iD among its contributors, with their roles.
        sets = [(k["key"], c.get("roles") or []) for k in data["targets"]
                for c in site.contributors_of(data, k["key"]) if c.get("orcid") == orcid]
        assert [(d["key"], d["roles"]) for d in author["datasets"]] == sorted(sets)
        assert papers or sets
        assert rows[orcid]["n_datasets"] == len(sets)
        assert rows[orcid]["as"] == [k for k, on in (("author", papers), ("contributor", sets)) if on]
        for key, roles in sets:
            assert site.e(site.dataset_label(key)) in page and site.e(", ".join(roles)) in page
        assert ('data-panel="datasets"' in page) == bool(sets) and ('data-panel="papers"' in page) == bool(papers or not sets)
        # The outcomes of their papers' claims, summed.
        counted = {r["id"]: r["counts"] for r in json.loads((out / "data" / "papers.json").read_text())} if orcid == next(iter(index)) else None
        if counted is not None:
            total = sum(n for q in papers for n in (counted[q["key"]] or {}).values())
            assert (f"Outcomes of the {total:,} claims tested across" in page) == bool(total)
        assert {q["key"] for q in author["papers"]} == {q["key"] for q in papers}
        for q in papers:
            assert site.e(q["title"]) in page
            assert f'href="../../papers/{q["key"]}/"' in page
        assert rows[orcid]["n_papers"] == len(papers) and rows[orcid]["n_attempted"] == sum(1 for q in papers if q["attempts"])
    # A paper's page names its authors in order; one with an ORCID iD opens the author's page, one without is a name.
    linked = plain = long = 0
    for q in site.papers_of(data):
        page = (out / "papers" / q["key"] / "index.html").read_text()
        people = site.authors_of(data, q["doi"])
        at = 0
        for a in people:
            shown = (f'<a href="../../authors/{a["orcid"]}/">{site.e(a["name"])}</a>' if a.get("orcid") else site.e(a["name"]))
            at = page.index(shown, at)   # raises if a name is missing or out of order
            linked += bool(a.get("orcid")); plain += not a.get("orcid")
        if len(people) > site.AUTHORS_SHOWN + 2:
            long += 1
            assert f"and {len(people) - site.AUTHORS_SHOWN} more authors</summary>" in page
    assert linked and plain and long
    # A dataset's report names its contributors; each with an ORCID iD opens their page.
    page = _report(data, out, "dandi:000003")
    page = page[page.index('id="data-dandi-000003"'):page.index('id="claims"')]
    people = site.contributors_of(data, "dandi:000003")
    assert people and all(site.e(c["name"]) in page for c in people)
    assert any(f'<a href="../../authors/{c["orcid"]}/"' in page for c in people if c.get("orcid"))
    # Someone who is only a contributor of datasets has a page too, with the Datasets tab alone.
    only = next(a for a in index.values() if a["datasets"] and not a["papers"])
    theirs_page = (out / "authors" / only["orcid"] / "index.html").read_text()
    assert 'data-panel="datasets"' in theirs_page and 'data-panel="papers"' not in theirs_page
    sitemap = (out / "sitemap.xml").read_text()
    assert "authors/</loc>" in sitemap and f"authors/{next(iter(index))}/</loc>" in sitemap
    assert 'href="authors/"' in (out / "index.html").read_text()


def test_the_authors_file_has_each_person_once_a_paper():
    import authors
    people = [{"name": "A B", "orcid": "0000-0001-0000-0001"}, {"name": "C D", "orcid": None},
              {"name": "E F", "orcid": None}, {"name": "A. B", "orcid": "0000-0001-0000-0001"}]
    assert [a["name"] for a in authors.once(people)] == ["A B", "C D", "E F"]
    assert authors.key("10.1101/2020.03.31.018820v2") == "10.1101/2020.03.31.018820"
    known = site.load_yaml(site.ROOT / "papers" / "authors.yaml")["papers"]
    for doi, listed in known.items():
        ids = [a["orcid"] for a in listed if a["orcid"]]
        assert len(ids) == len(set(ids)), doi
        assert all(a["name"] and (a["orcid"] is None or authors.ORCID.fullmatch(a["orcid"])) for a in listed), doi


def test_the_contributors_file_names_people_given_name_first_with_roles_in_words():
    import contributors
    assert contributors.given_first("Buzsáki, György") == "György Buzsáki" and contributors.given_first("IBL") == "IBL"
    assert contributors.role("dcite:ContactPerson") == "Contact person" and contributors.role("Creator") == "Creator"
    # A person listed twice is cited when either listing is.
    people = [{"name": "A B", "orcid": "0000-0001-0000-0001", "roles": ["Author"], "cited": False},
              {"name": "A B", "orcid": "0000-0001-0000-0001", "roles": ["Author", "Data curator"], "cited": True},
              {"name": "C D", "orcid": None, "roles": ["Creator"], "cited": True}]
    assert contributors.once(people) == [
        {"name": "A B", "orcid": "0000-0001-0000-0001", "roles": ["Author", "Data curator"], "cited": True},
        {"name": "C D", "orcid": None, "roles": ["Creator"], "cited": True}]
    known = site.load_yaml(site.ROOT / "targets" / "contributors.yaml")["datasets"]
    for key, listed in known.items():
        ids = [p["orcid"] for p in listed if p["orcid"]]
        assert len(ids) == len(set(ids)), key
        assert all(p["name"] and "," not in p["name"] and (p["orcid"] is None or contributors.ORCID.fullmatch(p["orcid"]))
                   for p in listed), key
        # A record says who is cited, or (written before the flag) says it of nobody.
        assert all(isinstance(p.get("cited"), bool) for p in listed) or not any("cited" in p for p in listed), key


def test_the_contributors_file_says_whom_each_dataset_asks_to_be_cited(monkeypatch):
    import contributors
    # On DANDI, a contributor's "Include contributor in citation" box, which is ticked unless the owner unticks it.
    dandiset = {"contributor": [
        {"schemaKey": "Person", "name": "Zhai, Shenyu", "identifier": "https://orcid.org/0000-0002-7097-9387",
         "roleName": ["dcite:Author"], "includeInCitation": True},
        {"schemaKey": "Person", "name": "Curator, Data", "roleName": ["dcite:DataCurator", "dcite:Software"],
         "includeInCitation": False},
        {"schemaKey": "Person", "name": "Older, Record", "roleName": ["dcite:Author"]},
        {"schemaKey": "Organization", "name": "A lab", "includeInCitation": True}]}
    monkeypatch.setattr(contributors, "get", lambda url: dandiset)
    assert [(p["name"], p["orcid"], p["cited"]) for p in contributors.of_dandiset("000001")] == [
        ("Shenyu Zhai", "0000-0002-7097-9387", True), ("Data Curator", None, False), ("Record Older", None, True)]
    # At DataCite, the creators, who are the authors of the dataset's citation; a creator who is also listed as a
    # contributor is still cited.
    person = lambda given, family, **more: {"name": f"{family}, {given}", "givenName": given, "familyName": family,
                                            "nameIdentifiers": [], **more}
    record = {"data": {"attributes": {
        "creators": [person("Ada", "Lovelace")],
        "contributors": [person("Grace", "Hopper", contributorType="DataCurator"),
                         person("Ada", "Lovelace", contributorType="ContactPerson")]}}}
    monkeypatch.setattr(contributors, "get", lambda url: record)
    assert [(p["name"], p["roles"], p["cited"]) for p in contributors.of_doi("10.5281/zenodo.1")] == [
        ("Ada Lovelace", ["Creator", "Contact person"], True), ("Grace Hopper", ["Data curator"], False)]


def test_a_datasets_page_names_only_the_contributors_it_asks_to_be_cited(built):
    data, _ = built
    key = next(k for k, people in data["contributors"].items()
               if site.current_attempts(data).get(k) and sum(1 for p in people if p.get("orcid")) >= 2)
    records = data["contributors"][key]
    left_out = next(p for p in reversed(records) if p.get("orcid"))
    flagged = dict(data, contributors=dict(data["contributors"], **{
        key: [dict(p, cited=p is not left_out) for p in records]}))
    assert [p["name"] for p in site.contributors_of(flagged, key)] == [p["name"] for p in records if p is not left_out]
    # A record written before the file had the flag names everyone.
    assert site.contributors_of(data, key) == [p for p in records if p.get("cited", True)]
    page = site.page_dataset(flagged, key)
    named = re.search(r'<div class="authors">.*?</div>|<p class="authors">.*?</p>', page, re.S).group(0)
    assert site.e(left_out["name"]) not in named
    assert all(site.e(p["name"]) in named for p in records if p is not left_out)
    # Nor do they count as a contributor of the dataset on their own page.
    assert key not in [d["key"] for d in (site.author_index(flagged).get(left_out["orcid"]) or {}).get("datasets", [])]


def test_a_papers_page_leads_with_its_data_and_a_reuse_papers_with_its_claims(built):
    data, out = built
    reports = reuses = 0
    for q in site.papers_of(data):
        if not q["attempts"]:
            continue
        page = (out / "papers" / q["key"] / "index.html").read_text()
        lead = page[page.index('<div class="phead-main">'):page.index('<aside class="phead-side"')]
        used = site.used_by(q)
        home = [k for k in used if site.home_of(data, k) is q]
        data_first = lead.index("verdict-data") < lead.index("verdict-claims")
        assert data_first == bool(home) == (page.index('data-panel="findings"') < page.index('data-panel="claims"')), q["key"]
        assert all(f'id="{site.data_anchor(k)}"' in page for k in used)
        # The count that leads the page is of different findings: one about two datasets counts once.
        rows = [a for k in home for a in site.current_attempts(data)[k]] + [
            x for a in q["attempts"] for x in site.attempt_sets(data, a) if x["key"] not in home]
        found = {site.finding_anchor(a, f): f for a in rows if not a.get("deprecated") for f in a["findings"]
                 if f["scope"] == "current"}
        assert f'<a href="#findings"><strong>{len(found)}</strong> open finding' in lead, q["key"]
        changes = sum(1 for f in found.values() if f["changes_results"])
        assert (f'<span class="tag changes">{changes} change' in lead) == bool(changes)
        assert ('id="data-problems"' in lead) == bool(changes) and lead.count("See the finding</a>") == changes
        # Each finding is on the page once, and a dataset reported elsewhere has a link to its report.
        ids = re.findall(r'<li class="finding" id="(finding-[^"]+)"', page)
        assert len(ids) == len(set(ids)) and set(found) <= set(ids)
        for k in used:
            if k in home:   # its heading counts all of its findings, those listed under "Several datasets" too
                assert re.search(rf'id="{re.escape(site.data_anchor(k))}">[^<]* <span class="count">{site.open_now(data, k)}</span>', page)
            elif site.current_attempts(data).get(k):
                assert f'href="../../{site.report_path(data, k, findings=True)}">{site.open_now(data, k)} open' in page
        reports += bool(home)
        reuses += not home
    assert reports and reuses


def test_a_datasets_report_has_what_every_paper_on_it_found(built):
    # DANDI:000010 was published with Li et al. 2015, and Gable et al. 2026 reused it.
    data, out = built
    assert site.home_of(data, "dandi:000010")["key"] == "li-2015"
    page = (out / "papers" / "li-2015" / "index.html").read_text()
    assert 'Found while testing <a href="../../papers/gable-2026/">Gable et al. 2026</a>' in page
    assert "found while testing other papers" in page and "Other papers that use these data" in page
    reuse = (out / "papers" / "gable-2026" / "index.html").read_text()
    assert "in the report on Li et al. 2015." in reuse and 'data-panel="claims" data-first' in reuse


def test_a_dataset_an_attempt_used_is_one_of_its_papers_listed_for_it_or_not():
    # An attempt can use a dataset its paper is not listed for: one with a report (dandi:000010, on the page of Li et
    # al. 2015), or one in no target list, which has a row and pages all the same (site.collect).
    data = site.collect()
    assert {a["key"] for a in data["attempts"]} <= {t["key"] for t in data["targets"]}
    a = next(a for a in data["attempts"] if a["paper"] == "10.1038/s41593-022-01138-x" and not a["deprecated"]
             and a in site.current_attempts(data)[a["key"]])
    more = {"dandi:000010": "reuses", "ebrains:none-listed": "reuses", "ebrains:its-own": "primary"}
    assert not set(more) & set(a["datasets"]) and not {t["key"] for t in data["targets"]} & {*more} - {"dandi:000010"}
    a["datasets"] = [*a["datasets"], *more]
    data["attempts"] += [{**a, "key": k, "label": site.dataset_label(k), "findings": [],
                          "dataset": {**a["dataset"], "relation": relation}} for k, relation in more.items()]
    # No list says how large they are, so their pages do not say 0 files.
    bare = {"size_gb": 0.0, "files": 0, "technique": [], "species": [], "papers": [a["paper"]], "status": "attempted"}
    data["targets"] += [{**data["targets"][0], **bare, "key": k, "label": site.dataset_label(k),
                         "name": site.dataset_label(k)} for k in more if k != "dandi:000010"]
    q = next(q for q in site.papers_of(data) if q["doi"] == a["paper"])
    assert set(more) < set(q["datasets"]) and "ebrains:its-own" in q["primary"]
    assert not {"dandi:000010", "ebrains:none-listed"} & set(q["primary"]) and q["relation"] == ["primary", "reuses"]
    # Its page leads to the report on each dataset it reuses, and has the report on its own.
    page = site.page_paper(data, q)
    for k in ("dandi:000010", "ebrains:none-listed"):
        assert f'href="../../{site.report_path(data, k, findings=True)}">{site.open_now(data, k)} open' in page
    assert site.home_of(data, "ebrains:its-own") is q
    # And the report on a dataset it reuses names the paper and its attempt.
    link = f'Attempt <a href="{{}}{site.attempt_path(data, a)}">{a["id"]}</a>'
    li = next(p for p in site.papers_of(data) if p["key"] == "li-2015")
    assert link.format("../../") in site.page_paper(data, li)
    own = site.page_dataset(data, "ebrains:none-listed")
    assert link.format("../../../") in own and ">0 files<" not in own and ">0 files<" not in page
    assert '<p class="dgroup-name">ebrains:' not in page.lower()   # its identifier is its name: said once


def test_a_datasets_address_leads_to_its_report_and_keeps_links_to_a_finding(built):
    data, out = built
    own = several = 0
    for key in [*site.current_attempts(data), *site.claims_only(data)]:
        page = (out / site.page_of(key) / "index.html").read_text()
        home = site.home_of(data, key)
        if not home:   # no paper of its own in the registry, several, or not attempted yet
            own += 1
            assert "http-equiv" not in page and "Papers tested on this dataset" in page
            continue
        assert home["attempts"] and key in home["primary"]
        anchor = f"#{site.data_anchor(key)}" if len(site.used_by(home)) > 1 else ""
        several += bool(anchor)
        assert f'url=../../../papers/{home["key"]}/{anchor}"' in page
        # The anchor of the link followed wins over the page's own: every finding's is on the report.
        assert f'location.search+(location.hash||"{anchor}")' in page
    assert own and several
    assert site.home_of(data, "dandi:000363") is None


def test_the_datasets_list_is_ordered_by_several_fields_of_its_rows():
    # assets/list.js: an order can name several fields (`by`), each breaking the ties of the one before.
    js = (site.ASSETS / "list.js").read_text()
    assert "(sort && sort.by) || [state.sort]" in js and "r.changes" in js and "r.report" in js
    pair = lambda severity, changes=False: ({"severity": severity, "changes_results": changes}, {})
    order = [pair("minor"), pair(None), pair("major"), pair("critical", True), pair("critical")]
    assert [f["severity"] for f, _ in site.by_seriousness(order)] == ["critical", "major", "critical", None, "minor"]
    assert site.by_seriousness(order)[0][0]["changes_results"]


def test_a_lists_filters_open_again_when_a_narrow_window_is_widened():
    # Closed under their bar on a narrow screen; a wide screen has no bar, so they are opened whenever it is wide,
    # not only when the page loads (assets/list.js follows the media query).
    js = (site.ASSETS / "list.js").read_text()
    assert "narrow.addEventListener('change', fitFilters)" in js and "$('facets').open = !narrow.matches" in js


def test_a_dataset_has_a_badge_for_the_findings_reproduced_from_it_in_verified_attempts(built):
    data, out = built
    with_badge = 0
    for key, attempts in site.current_attempts(data).items():
        archive, ident = site.split_key(key)
        svg = out / "badge" / archive / f"{ident}.svg"
        api = json.loads((out / "api" / f'{site.page_of(key).rstrip("/")}.json').read_text())
        row = next(r for r in json.loads((out / "data" / "datasets.json").read_text()) if r["id"] == key) if with_badge < 3 else None
        # Only claims on the dataset, reproduced in full, in a current attempt a verifier has checked.
        counted = [a for a in attempts if not a.get("deprecated") and a["tier"] != "runs"]
        total = sum(site.outcome_counts(a)["reproduced"] for a in counted)
        badge = site.badge_of(data, key)
        assert (badge is None) == (total == 0) and svg.is_file() == bool(total) and api["badge"] == badge
        page = _report(data, out, key)
        title = f"Badges for {site.e(site.dataset_label(key))}<" if site.home_of(data, key) else "Badges for this dataset"
        assert (title in page) == bool(site.dataset_outcomes(data, key)) and (not total or site.dataset_outcomes(data, key))
        if not total:
            continue
        with_badge += 1
        assert badge["reproduced"] == total == sum(q["reproduced"] for q in badge["papers"])
        assert badge["text"].startswith(f'{total} claim{"" if total == 1 else "s"} reproduced')
        assert badge["url"] == site.SITE_URL + site.page_of(key) and badge["svg"].endswith(f"badge/{archive}/{ident}.svg")
        text = svg.read_text()
        assert text.startswith("<svg ") and f">{site.e(badge['text'])}</text>" in text and ">Encore</text>" in text
        assert site.e(badge["svg"]) in page
        assert site.home_of(data, key) or f"<strong>{total}</strong> claim" in page
        if row is not None:
            assert row["badge"] == badge["text"]
    assert with_badge
    # A dataset's own page leads with what was found about its data; its papers come after.
    page = (out / "datasets" / "dandi" / "000363" / "index.html").read_text()
    assert page.index('id="findings"') < page.index('id="papers"')


def test_a_dataset_has_two_more_badges_with_all_the_outcomes(built):
    # Every outcome of the claims tested on the dataset, verified or not, as one line and as a card: a dataset whose
    # attempts no verifier has checked has these two and not the first.
    data, out = built
    seen = unverified = 0
    for key, attempts in site.current_attempts(data).items():
        archive, ident = site.split_key(key)
        live = [a for a in attempts if not a.get("deprecated")]
        counts = site.outcome_counts(live) if live else dict.fromkeys(site.OUTCOMES, 0)
        every = site.dataset_outcomes(data, key)
        line, card = (out / "badge" / archive / f"{ident}-{kind}.svg" for kind in ("outcomes", "card"))
        api = json.loads((out / "api" / f'{site.page_of(key).rstrip("/")}.json').read_text())
        assert (every is None) == (sum(counts.values()) == 0) and line.is_file() == card.is_file() == bool(every)
        assert api["badges"] == {"reproduced": (site.badge_of(data, key) or {}).get("svg"),
                                 "outcomes": every["svg_outcomes"] if every else None, "card": every["svg_card"] if every else None}
        if not every:
            continue
        seen += 1
        unverified += site.badge_of(data, key) is None
        assert every["counts"] == counts and list(counts) == list(site.OUTCOMES)
        assert every["papers"] == len({a["paper"].lower() for a in live})
        for svg in (line.read_text(), card.read_text()):
            for k, n in counts.items():
                assert f">{n} {site.OUTCOME_SHORT[k]}</text>" in svg and f'fill="{site.OUTCOME_FILL[k]}"' in svg
            assert site.e(every["alt"]) in svg
        assert site.e(site.dataset_label(key)) in card.read_text()
        assert f'· {every["papers"]} paper' in card.read_text()
        page = _report(data, out, key)
        assert every["svg_outcomes"] in page and every["svg_card"] in page and 'class="badge-pick"' in page
    assert seen and unverified


def test_a_paper_has_badges_and_a_json_file_of_its_results(built):
    # The same three styles as a dataset and a person, at badge/papers/<key>; the first only when a verified attempt
    # reproduced something. They are offered at the end of the paper's page, not on the page of one attempt.
    data, out = built
    rows = {r["id"]: r for r in json.loads((out / "data" / "papers.json").read_text())}
    seen = without = claims_only = 0
    for q in site.papers_of(data):
        key = q["key"]
        first, line, card = (out / "badge" / "papers" / f"{key}{kind}.svg" for kind in ("", "-outcomes", "-card"))
        file = out / "api" / "papers" / f"{key}.json"
        if not (q["attempts"] or q["status"] == "claims"):
            # A paper not tested yet has a page and a JSON file, and no badge.
            assert file.is_file() and not first.exists() and not card.exists()
            assert json.loads(file.read_text())["badges"] == {"reproduced": None, "outcomes": None, "card": None}
            continue
        api = json.loads(file.read_text())
        badge, every = site.paper_badge(data, q), site.paper_outcomes(data, q)
        total = sum(site.outcome_counts(a, "paper")["reproduced"] for a in q["live"] if a["tier"] != "runs")
        counts = {k: (rows[key].get("counts") or {}).get(k, 0) for k in site.OUTCOMES}
        assert (badge is None) == (total == 0) and first.is_file() == bool(total)
        assert (every is None) == (sum(counts.values()) == 0) and line.is_file() == card.is_file() == bool(every)
        assert api["badge"] == badge and api["outcome_counts"] == (counts if every else None)
        assert api["badges"] == {"reproduced": (badge or {}).get("svg"), "outcomes": every["svg_outcomes"] if every else None,
                                 "card": every["svg_card"] if every else None}
        assert api["doi"] == q["doi"] and api["url"] == site.SITE_URL + f"papers/{key}/"
        assert rows[key]["badge"] == (badge or {}).get("text")
        page = (out / "papers" / key / "index.html").read_text()
        # A badge with only the number reproduced, over every current attempt, where the first does not say it.
        count, anyone = site.paper_reproduced(data, q), sum(site.outcome_counts(a, "paper")["reproduced"] for a in q["live"])
        assert (count is None) == (anyone in (0, total))
        assert (out / "badge" / "papers" / f"{key}-reproduced.svg").is_file() == bool(count)
        if count:
            assert count["text"].startswith(f"{anyone} claim") and count["svg"] in page and ">Reproduced<" in page
        # The questions asked about the paper's text are in the tab of notes on the paper, not a tab of their own.
        if 'id="notes"' in page:
            assert '<section class="tabpanel" id="questions">' not in page
            assert ('<h3 id="questions"' in page) == ('class="questions"' in page)
        assert ("for this paper</h2>" in page) == bool(badge or every)
        if not every:
            claims_only += 1
            continue
        seen += 1
        without += badge is None
        if badge:
            assert badge["reproduced"] == total and badge["text"] == f'{total} claim{"" if total == 1 else "s"} reproduced'
            assert f">{site.e(badge['text'])}</text>" in first.read_text() and badge["svg"] in page
        for svg in (line.read_text(), card.read_text()):
            for k, n in counts.items():
                assert f">{n} {site.OUTCOME_SHORT[k]}</text>" in svg
        # The card names the paper and says how many claims and datasets, not "1 paper".
        assert site.e(q["byline"]) in card.read_text() and f'{every["claims"]} claim' in card.read_text()
        assert " dataset" in card.read_text() and "1 paper" not in card.read_text()
        assert every["svg_outcomes"] in page and every["svg_card"] in page and 'class="badge-pick"' in page
        # One attempt's own page does not offer the paper's badges.
        for a in q["live"][:1]:
            own = site.attempt_own_path(data, a)
            if own and own.rstrip("/") != f"papers/{key}":
                assert "for this paper</h2>" not in (out / own / "index.html").read_text()
    assert seen and without and claims_only


def test_a_badge_sums_the_papers_and_leaves_out_what_is_not_verified():
    data = site.collect()
    key = next(k for k, atts in site.current_attempts(data).items()
               if len(atts) == 1 and atts[0]["tier"] != "runs" and not atts[0].get("deprecated")
               and site.outcome_counts(atts[0])["reproduced"] >= 2)
    first = site.current_attempts(data)[key][0]
    one = site.badge_of(data, key)
    assert "papers" not in one["text"] and len(one["papers"]) == 1 and one["papers"][0]["relation"] in ("primary", "reuses")
    # A second paper tested on the dataset, verified: its findings are added, and the badge says how many papers.
    n = site.outcome_counts(first)["reproduced"]
    second = {**first, "id": "another-2020-01", "paper": "10.1000/another"}
    data["attempts"].append(second)
    two = site.badge_of(data, key)
    assert two["reproduced"] == 2 * n and two["text"] == f"{2 * n} claims reproduced · 2 papers"
    assert "2 papers" in site.badge_svg(two) and two["alt"].endswith(f"from 2 papers, from {site.dataset_label(key)}")
    # Not yet verified, or set aside: not counted.
    second["tier"] = "runs"
    assert site.badge_of(data, key)["reproduced"] == n
    second["tier"], second["deprecated"] = first["tier"], "to redo"
    assert site.badge_of(data, key)["reproduced"] == n
    first["tier"] = "runs"
    assert site.badge_of(data, key) is None


def test_a_person_has_a_badge_for_the_findings_of_their_papers_reproduced_in_verified_attempts(built):
    data, out = built
    rows = {r["id"]: r for r in json.loads((out / "data" / "authors.json").read_text())}
    with_badge = without = 0
    for orcid, author in site.author_index(data).items():
        badge = site.author_badge(data, author)
        total = sum(site.outcome_counts(a, "paper")["reproduced"] for q in author["papers"] for a in q["live"] if a["tier"] != "runs")
        svg = out / "badge" / "authors" / f"{orcid}.svg"
        assert (badge is None) == (total == 0) and svg.is_file() == bool(total) and rows[orcid]["badge"] == (badge or {}).get("text")
        if with_badge + without > 60 and badge and with_badge > 5 and without > 5:
            continue   # the files of a sample of people are read; the rule is checked for everyone
        api = json.loads((out / "api" / "authors" / f"{orcid}.json").read_text())
        page = (out / "authors" / orcid / "index.html").read_text()
        assert api["badge"] == badge and api["orcid"] == orcid and api["name"] == author["name"]
        assert [q["key"] for q in api["papers"]] == [q["key"] for q in author["papers"]]
        assert [d["key"] for d in api["datasets"]] == [d["key"] for d in author["datasets"]]
        # The section is there when the person has any badge: this one, or those with all the outcomes.
        assert ("for this page</h2>" in page) == bool(badge or site.author_outcomes(data, author))
        assert (site.e(f'{orcid}.svg" alt=') in page) == bool(badge)
        if not badge:
            without += 1
            continue
        with_badge += 1
        assert badge["reproduced"] == total == sum(q["reproduced"] for q in badge["papers"])
        papers = len(badge["papers"])
        assert badge["text"] == f'{total} claim{"" if total == 1 else "s"} reproduced' + (f" · {papers} papers" if papers > 1 else "")
        assert badge["url"] == site.SITE_URL + f"authors/{orcid}/" and f">{site.e(badge['text'])}</text>" in svg.read_text()
        # The page has the badge and what to paste to show it, as HTML and as Markdown.
        assert f'[![{site.e(badge["alt"])}]({badge["svg"]})]({badge["url"]})' in page
        assert site.e(f'<a href="{badge["url"]}"><img src="{badge["svg"]}"') in page
    assert with_badge and without
    # A dataset's page offers both forms too.
    assert "Or as Markdown:" in _report(data, out, "dandi:000003")


def test_the_authors_list_sorts_by_findings_reproduced(built):
    data, out = built
    page = (out / "authors" / "index.html").read_text()
    config = json.loads(page.split('id="list-config">')[1].split("</script>")[0])
    assert {"key": "-n_reproduced", "label": "Most claims reproduced"} in config["sorts"]
    rows = json.loads((out / "data" / "authors.json").read_text())
    index = site.author_index(data)
    # The number is the one the row's bar shows: the claims reproduced across the person's papers.
    assert all(r["n_reproduced"] == (r["counts"] or {}).get("reproduced", 0) for r in rows)
    assert max(r["n_reproduced"] for r in rows) > 0 and any(r["n_reproduced"] == 0 for r in rows)
    # A row has the outcomes of all the person's papers as one bar, and their first few papers only.
    papers = {x["id"]: x for x in json.loads((out / "data" / "papers.json").read_text())}
    for r in rows[:200]:
        total = {k: sum((papers[q["key"]].get("counts") or {}).get(k, 0) for q in index[r["id"]]["papers"]) for k in site.OUTCOMES}
        assert r["counts"] == (total if sum(total.values()) else None)
    js = (site.ASSETS / "list.js").read_text()
    assert "miniBar(r.counts)" in js and "r.papers.slice(0, SHOWN)" in js and "and ${r.papers.length - SHOWN} more" in js


def test_summaries_start_with_a_bold_label():
    one = site.summary_block([{"summary": "It held up.", "paper": "doi:10.1/x"}])
    assert '<p class="lede"><strong>Summary:</strong> It held up.</p>' in one
    two = site.summary_block([{"summary": "A.", "paper": "p1", "paper_title": "First"},
                                    {"summary": "B.", "paper": "p2", "paper_title": "Second"}])
    assert two.count("<strong>Summary, <em>") == 2 and "<strong>Summary, <em>Second</em>:</strong> B." in two


def test_summaries_hold_no_agent_chatter():
    # A recorder that could not write its file answered with the paragraph and a note around it ("Here is the
    # paragraph to save...", "I couldn't create ..."); only the paragraph belongs in summaries/.
    import backfill_summaries

    chatter = backfill_summaries.META
    found = [p.name for p in (Path(site.ROOT) / "summaries").glob("*.md")
             if p.name != "README.md" and chatter.search(p.read_text())]
    assert found == []


@pytest.mark.parametrize("url,owner", [
    ("https://github.com/acme-lab/encore-registry/actions/runs/1", "acme-lab"),
    ("https://github.com/catalystneuro/encore/actions/runs/1", None),
    ("https://github.com/CatalystNeuro/reproduction-registry/actions/runs/1", None),
    ("https://github.com/encorescience/encore-registry/actions/runs/1", None),
    (None, None),
])
def test_an_outside_run_is_known_by_its_runner(url, owner):
    assert site.outside_of({"runner": {"url": url} if url else None}) == owner


def test_an_outside_run_says_who_ran_it_under_provenance(tmp_path):
    # An outside organization's attempt (encore-protocol docs/outside-runs.md): its paper's page names the
    # organization and says that Encore's verifiers check it here.
    data = site.collect()
    # A paper's page describes its latest attempt: the first attempt in the list can be one a later attempt replaced.
    latest = [a for atts in site.current_attempts(data).values() for a in atts]
    attempt = next(a for a in latest if not a.get("deprecated") and a["kind"] == "agent")
    attempt.update(accountable="Acme Lab", outside="acme-lab",
                   runner={"platform": "GitHub Actions", "url": "https://github.com/acme-lab/encore-registry/actions/runs/1"})
    site.build(data, tmp_path)
    page = _paper_page(data, tmp_path, attempt)
    assert "run by Acme Lab in its own GitHub organization (acme-lab)" in page
    assert "https://github.com/acme-lab/encore-registry/actions/runs/1" in page


# A finding against its dataset's newest version (finding_scope).

def test_a_finding_is_current_fixed_or_seen_only_in_an_earlier_version():
    scope = lambda f, tested, latest: site.finding_scope(f, tested, latest)[0]
    new, old = "0.240923.1441", "0.240503.0152"
    # The attempt read the newest version, or there is nothing newer to hold the finding against.
    assert scope({}, new, new) == "current"
    assert scope({}, "draft", new) == scope({}, "unversioned", None) == scope({}, old, None) == "current"
    # The attempt read an earlier version and nobody has looked since.
    assert scope({}, old, new) == "older"
    # The finding says which versions it was seen in: the one the paper cites, whatever the attempt read.
    assert site.finding_scope({"versions": [old]}, new, new) == ("older", [old])
    assert scope({"versions": [old, new]}, new, new) == "current"
    assert scope({"versions": [old], "fixed_in": new}, new, new) == "fixed"
    # A target list that is behind the attempt does not make the attempt's version an earlier one.
    assert scope({}, new, old) == "current"


def test_only_a_current_finding_makes_a_dataset_one_whose_data_change_results():
    assert site.counts_now({"changes_results": True, "scope": "current"})
    assert site.counts_now({"changes_results": True})   # a finding with no scope is about the version read
    assert not site.counts_now({"changes_results": True, "scope": "fixed"})
    assert not site.counts_now({"changes_results": True, "scope": "older"})
    assert not site.counts_now({"changes_results": False, "scope": "current"})
    fixed = {"changes_results": True, "scope": "fixed", "seen_in": ["0.1"], "fixed_in": "0.2", "newest": "0.2"}
    # On the dataset's page a fixed problem is marked fixed, not as one that changes results; on the paper's it is.
    assert "Fixed in 0.2" in site.finding_tags(fixed) and site.CHANGES_LABEL not in site.finding_tags(fixed)
    assert site.CHANGES_LABEL in site.finding_tags(fixed, paper=True)
    older = {"changes_results": False, "scope": "older", "seen_in": ["0.1"], "newest": "0.2"}
    assert "not rechecked since" in site.finding_tags(older)
    assert "See the code that shows this finding" in site.finding_code("notebooks/x/a.html#cell-id=c1")
    assert site.finding_code(None) == ""


def test_runners_page(built):
    """The page for an organization that runs attempts from its own fork of encore-runner: it is linked from the
    foot of every page and from the check page, and points to the protocol's documentation of outside runs."""
    data, out = built
    page = (out / "runners" / "index.html").read_text()
    assert "<h1>Add attempts to the registry</h1>" in page
    assert f'href="{site.RUNNER_REPO_URL}"' in page and f'href="{site.OUTSIDE_RUNS_DOCS}"' in page
    assert page.count('<li class="panel"><span class="offer-n">') == 4
    home = (out / "index.html").read_text()
    footer = home[home.index("<footer>"):home.index("</footer>")]
    assert '<a href="runners/">Run attempts yourself</a>' in footer
    assert 'href="../runners/">Add attempts to the registry</a>' in (out / "check" / "index.html").read_text()
    assert f"{site.SITE_URL}runners/" in (out / "sitemap.xml").read_text()


# The JSON files and their documentation: the page at api/, and the schemas the build publishes under api/schemas/.

def api_validators():
    """A validator for each kind of API file, from the schemas as the build publishes them, and one for the fields a
    DANDI dataset's file keeps at its earlier address. The schemas name each other by address (`$ref`), so they
    are given to the validators together."""
    jsonschema = pytest.importorskip("jsonschema")
    referencing = pytest.importorskip("referencing")
    schemas = {name: site.api_schema(name) for name in ("common",) + site.API_KINDS}
    registry = referencing.Registry().with_resources(
        [(s["$id"], referencing.Resource.from_contents(s)) for s in schemas.values()])
    for s in schemas.values():
        jsonschema.Draft202012Validator.check_schema(s)
    validators = {name: jsonschema.Draft202012Validator(s, registry=registry) for name, s in schemas.items()}
    validators["dandiset"] = jsonschema.Draft202012Validator(
        {"$ref": schemas["common"]["$id"] + "#/$defs/dataset_results"}, registry=registry)
    return validators


def api_files(out: Path) -> dict[str, list[Path]]:
    """Every API file of a build, by the kind of its schema."""
    api = out / "api"
    return {"index": [api / "index.json"], "dataset": sorted((api / "datasets").glob("*/*.json")),
            "dandiset": sorted((api / "dandiset").glob("*.json")), "paper": sorted((api / "papers").glob("*.json")),
            "attempt": sorted((api / "attempts").glob("*.json")), "author": sorted((api / "authors").glob("*.json"))}


def undescribed(node: dict, home: str, value, path: str = "") -> set[str]:
    """The fields of a JSON value that its schema does not describe, as paths. An object the schema leaves open (one
    with no fields of its own, such as an entry or a statistic) is not looked into."""
    found = set()
    if "$ref" in node:
        home, _, node = site.api_ref(node["$ref"], home)
    for part in node.get("anyOf") or []:
        if part.get("type") != "null" and value is not None:
            found |= undescribed(part, home, value, path)
    if isinstance(value, list) and "items" in node:
        for item in value:
            found |= undescribed(node["items"], home, item, path + "[]")
    props, _, _ = site.api_properties(node, home, shared=True)
    if isinstance(value, dict) and props:
        for key, inner in value.items():
            if key not in props:
                found.add(f"{path}.{key}")
            else:
                found |= undescribed(props[key], home, inner, f"{path}.{key}")
    return found


def test_every_api_file_is_valid_against_its_published_schema(built):
    """Every JSON file under api/ is valid against the schema of its kind, and has no field that the schema does
    not describe: a field the build adds must be added to the schema, and so to the page."""
    _, out = built
    validators, files = api_validators(), api_files(out)
    for kind, paths in files.items():
        assert paths, kind
        home = "common" if kind == "dandiset" else kind
        schema = site.api_schema("common")["$defs"]["dataset_results"] if kind == "dandiset" else site.api_schema(kind)
        for path in paths:
            value = json.loads(path.read_text())
            errors = [f"{'/'.join(map(str, x.absolute_path))}: {x.message[:200]}" for x in validators[kind].iter_errors(value)]
            assert not errors, (path.relative_to(out), errors[:5])
            assert not undescribed(schema, home, value), (path.relative_to(out), undescribed(schema, home, value))
    # The schemas do reject a file that lacks a field or holds a value outside a vocabulary.
    attempt = json.loads(files["attempt"][0].read_text())
    assert not validators["attempt"].is_valid({k: v for k, v in attempt.items() if k != "outcomes"})
    assert not validators["attempt"].is_valid({**attempt, "tier": "checked"})
    assert undescribed(site.api_schema("attempt"), "attempt", {**attempt, "extra": 1}) == {".extra"}


def test_the_api_schemas_are_published_at_their_own_addresses(built):
    _, out = built
    for name in ("common",) + site.API_KINDS:
        published = json.loads((out / "api" / "schemas" / f"{name}.schema.json").read_text())
        assert published == site.api_schema(name)
        assert published["$id"] == f"{site.SITE_URL}api/schemas/{name}.schema.json"
        assert published["$schema"] == "https://json-schema.org/draft/2020-12/schema"
        # Fields may be added, so no schema closes the top of its file.
        assert "additionalProperties" not in published
    index = json.loads((out / "api" / "index.json").read_text())
    assert index["schemas"] == {k: f"{site.SITE_URL}api/schemas/{k}.schema.json" for k in site.API_KINDS}
    assert index["docs"] == site.SITE_URL + "api/" == json.loads((out / "registry.json").read_text())["docs"]


def test_the_api_vocabularies_are_the_builders_and_the_records(built):
    """The values the page explains are those the schemas allow, those of the builder's own constants, and those
    the schema of the source records allows: a value an attempt may record is one the page explains."""
    defs = site.api_schema("common")["$defs"]
    explained = {v["def"]: list(v["values"]) for v in site.api_vocabularies()}
    record = json.loads((use_protocol.PROTOCOL / "schemas" / "attempt.schema.json").read_text())["properties"]

    def record_enum(*path):
        return record[path[0]]["properties"][path[1]]["enum"]
    for name, values in explained.items():
        assert values == defs[name]["enum"], name
    assert set(explained) == {name for name, d in defs.items() if "enum" in d}
    assert explained["outcome"] == list(site.OUTCOMES) and explained["blocked_by"] == list(site.BLOCKED_BY)
    assert explained["tier"] == list(site.TIERS) and explained["finding_kind"] == list(site.FINDING_KINDS)
    assert explained["finding_status"] == list(site.FINDING_STATUS) and explained["dataset_status"] == list(site.STATUS)
    assert explained["verification_kind"] == list(site.VERIFICATION_TIER)
    assert explained["provenance_kind"] == record_enum("provenance", "kind")
    outcome, finding = record["outcomes"]["items"]["properties"], record["findings"]["items"]["properties"]
    assert outcome["outcome"]["enum"] == explained["outcome"]
    assert set(outcome["blocked_by"]["enum"]) == set(explained["blocked_by"])
    assert finding["kind"]["enum"] == explained["finding_kind"] and finding["severity"]["enum"] == explained["severity"]
    assert record["verifications"]["items"]["properties"]["kind"]["enum"] == defs["verification_kind"]["enum"]
    # And the files of a build use no other value of a finding's scope or a paper's status.
    data, _ = built
    assert {f["scope"] for a in data["attempts"] for f in a["findings"]} <= set(explained["finding_scope"])
    assert {p["status"] for p in site.papers_of(data)} <= set(explained["paper_status"])


def test_api_page(built):
    """The documentation of the JSON files: linked from the foot of every page, it links the index, an example of
    each kind of file and each schema, has a row for every field of every schema and every value of every
    vocabulary, and says where to ask."""
    data, out = built
    page = (out / "api" / "index.html").read_text()
    assert "<h1>The registry as JSON</h1>" in page and '<a class="button" href="index.json">' in page
    for heading in ("Files", "Fields", "Shared objects", "Vocabularies", "Examples", "Stability"):
        assert re.search(rf'<h2 class="section-head" id="[a-z]+">{heading}</h2>', page), heading
    example = site.api_example(data)
    assert example and site.split_key(example["key"])[0] == "dandi"
    for href in ("index.json", f'datasets/{example["dataset"]}.json', f'papers/{example["paper"]}.json',
                 f'attempts/{example["attempt"]}.json', f'authors/{example["orcid"]}.json'):
        assert f'<a href="{href}">' in page and (out / "api" / href).is_file(), href
    for kind in site.API_KINDS:
        assert f'<a href="schemas/{kind}.schema.json">Schema</a>' in page
        assert f"<code>{html.escape(site.API_FILES[kind])}</code>" in page
        for name in site.api_properties(site.api_schema(kind), kind)[0]:
            assert f'<th scope="row"><code>{name}</code>' in page, (kind, name)
    for name in site.API_SHARED:
        assert f'id="o-{name}"' in page
    for v in site.api_vocabularies():
        section = page[page.index(f'id="v-{v["def"]}"'):]
        for value in v["values"]:
            assert f'<th scope="row"><code>{value}</code></th>' in section[:section.index("</table>")], value
    assert f'href="{site.REPO_URL}/blob/main/LICENSE-data"' in page and html.escape(site.CAUTION) in page
    assert f'href="{site.ISSUES_URL}"' in page and f'href="{site.BADGES_DOC_URL}"' in page
    assert "api/dandiset/&lt;id&gt;.json" in page
    home = (out / "index.html").read_text()
    footer = home[home.index("<footer>"):home.index("</footer>")]
    assert '<a href="api/">Data as JSON</a>' in footer
    assert f"{site.SITE_URL}api/</loc>" in (out / "sitemap.xml").read_text()
    assert "https://encorescience.org/api/" in (REPO / "docs" / "badges.md").read_text()


def test_the_api_pages_examples_run_as_written(built, monkeypatch, capsys):
    """Each worked example of the page runs as written, against the files of this build in place of the published
    ones, and prints something; where jq is installed, its command line prints the same as its Python."""
    import shutil
    import subprocess
    import urllib.request
    _, out = built
    page = (out / "api" / "index.html").read_text()
    blocks = [(kind, html.unescape(code)) for kind, code in
              re.findall(r'<pre class="snippet term" data-example="(sh|py)">(.*?)</pre>', page, re.S)]
    assert [kind for kind, _ in blocks] == ["sh", "py"] * 4

    def local(url):
        assert url.startswith(site.SITE_URL), url
        return (out / url.removeprefix(site.SITE_URL)).open("rb")
    monkeypatch.setattr(urllib.request, "urlopen", local)
    for (_, sh), (_, py) in zip(blocks[::2], blocks[1::2]):
        assert "import json" in py and not re.search(r"^(?:import|from) (?!json|collections|urllib)", py, re.M)
        exec(compile(py, "example", "exec"), {})
        printed = capsys.readouterr().out
        assert printed.strip(), py
        command = re.fullmatch(r"curl -s (\S+) \\\n  \| (jq .*)", sh, re.S)
        assert command and command.group(1).startswith(site.SITE_URL), sh
        if shutil.which("jq"):
            ran = subprocess.run(["sh", "-c", f'{command.group(2)} < "$0"', str(out / command.group(1).removeprefix(site.SITE_URL))],
                                 capture_output=True, text=True, check=True)
            assert ran.stdout == printed, sh


def test_only_a_persons_check_carries_a_check_mark():
    # "Verified" with a check mark read as a person's sign-off when the check was a second agent's (2026-12-18): the
    # badge says who checked, and the mark is kept for the tiers a person stands behind.
    assert site.tier_badge("agent_verified") == '<span class="tier">Cross-checked by a second AI agent</span>'
    assert "✓" in site.tier_badge("human_verified") and "✓" in site.tier_badge("author_endorsed")
    assert "✓" not in site.quiet_tier("agent_verified") and "AI cross-checked" in site.quiet_tier("agent_verified")
    assert "✓" in site.quiet_tier("author_endorsed")
    assert "Not yet cross-checked" in site.tier_badge("runs") and "Not yet cross-checked" in site.quiet_tier("runs")
    assert not any("erified" in label for label in site.TIERS.values())
    assert set(site.TIER_SHORT) == set(site.TIERS) - {"runs"}
    # list.js draws the same words in the lists.
    js = (site.ROOT / "tools" / "site_assets" / "list.js").read_text()
    assert all(f"{k}: '{v}'" in js for k, v in site.TIER_SHORT.items())


def test_a_record_says_who_made_it_and_whether_a_person_reviewed_it():
    paper = {"key": "doe-2020"}
    agent = {"kind": "agent", "tier": "agent_verified", "id": "01"}
    line = site.review_status({}, [agent], paper)
    assert "<strong>Made by AI agents.</strong> Human review: none yet." in line
    # A confirmed response from an author is a person's review; one awaiting confirmation, or from someone else, is not.
    response = {"url": "u", "shown": True, "author": True, "attempt": ""}
    assert "1 response from" in site.review_status({"responses": {"doe-2020": [response]}}, [agent], paper)
    for change in ({"shown": False}, {"author": False}):
        assert "none yet" in site.review_status({"responses": {"doe-2020": [{**response, **change}]}}, [agent], paper)
    assert "none yet" in site.review_status({"responses": {"doe-2020": [response]}}, [agent])   # a dataset's page
    # The tier of the least checked attempt decides.
    assert "endorsed by an author" in site.review_status({}, [{**agent, "tier": "author_endorsed"}], paper)
    assert "reviewed by a person" in site.review_status({}, [{**agent, "tier": "human_verified"}], paper)
    assert "none yet" in site.review_status({}, [agent, {**agent, "tier": "human_verified"}], paper)
    assert "Made by a person." in site.review_status({}, [{**agent, "kind": "person"}], paper)


def test_a_papers_page_leads_with_the_problems_in_its_data():
    # A claim not reproduced on data with a problem that changes results says little about the paper (2026-12-18): the
    # problems come before the outcomes, and the line under them does not claim which outcome each one explains.
    assert site.problems_block([], {"not_reproduced": 3}) == ""
    link = ' <a href="x#finding-1">See the finding</a>'
    one = site.problems_block([("DANDI:000001", "Spike times are shifted.", link)],
                              {"reproduced": 2, "not_reproduced": 3, "partially_reproduced": 1})
    assert "A problem in the deposited data that changes results" in one and "Spike times are shifted." + link in one
    assert "4 claims were not reproduced in full" in one and "may be the reason for some or all of them" in one
    assert "not in the paper" in one and "<strong>" not in one
    # Listed once when two attempts found it, the dataset named when there are several, and no line about claims
    # when all were reproduced.
    two = site.problems_block([("DANDI:000001", "A.", link), ("DANDI:000001", "A.", link), ("DANDI:000002", "B.", link)],
                              {"reproduced": 5})
    assert "2 problems in the deposited data that change results" in two and two.count("<li>") == 2
    assert "<strong>DANDI:000002</strong>: B." in two and "not reproduced in full" not in two


def test_no_list_ranks_papers_by_their_failures():
    assert not any("not reproduced" in label.lower() for spec in site.LISTS.values() for _, label, *_ in spec["sorts"])


def test_an_attempt_on_a_preprint_is_on_the_page_of_its_published_paper(built):
    # brezovec-2022-01 and chang-2023-01 tested preprints that have since been published.
    data, out = built
    for name, doi, preprint in (("brezovec-2022", "10.1016/j.cub.2023.12.063", "10.1101/2022.03.20.485047"),
                                ("chang-2023", "10.7554/elife.92620", "10.1101/2023.08.21.554194")):
        attempt = next(a for a in data["attempts"] if a["id"] == f"{name}-01")
        assert (attempt["paper"], attempt["read_from"]) == (doi, preprint)
        assert "dynamics of locomotion" in attempt["paper_title"].lower() or attempt["paper_title"].startswith("Rule-based")
        paper = next(q for q in site.papers_of(data) if q["key"] == name)
        assert paper["doi"] == doi and paper["attempts"]
    assert all(a["read_from"].lower() != a["paper"].lower() for a in data["attempts"] if "read_from" in a)
