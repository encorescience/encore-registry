"""The run queue: requests for attempts, made as issues from the "Request a run" form (docs/queue.md).

    python tools/runner/run_requests.py check NUMBER          # validate a request and label its state
    python tools/runner/run_requests.py sweep                 # check every open request that has no state yet,
                                                              # and close those whose dataset was tested since
    python tools/runner/run_requests.py board                 # rewrite the queue-board issue
    python tools/runner/run_requests.py next                  # take the next request: "FOLDER [VERSION]"
    python tools/runner/run_requests.py finish FOLDER STATUS  # report a chain's last line on its request
    python tools/runner/run_requests.py order                 # the queued requests, in order, as JSON
    python tools/runner/run_requests.py republished [--file N] # attempted dandisets published again since their
                                                              # last attempt; with --file, request a run for up to N

A request's state is its label: `awaiting-approval`, `queued`, `running`, `needs-you`, or `invalid`;
a request that merged is closed. `check` runs in .github/workflows/run-requests.yml on every change
to a request; `next` and `finish` run in the queue runner (tools/runner/run_queue.sh), which takes
requests after the items in its queue.txt and before the targets it chooses itself.

Who may steer the queue is queue/priority.yaml on main: their requests need no approval, and only
their `approved` and `priority` labels count; any other is taken off. Queued requests run with
priority first, then oldest first. A request this repository's own workflow files for a dandiset published again
since its last attempt (`republished`, .github/workflows/reruns.yml) is queued without approval too. The form's
text is untrusted: `next` re-reads and re-validates
it, and passes the runner only a dataset and a version that match a strict pattern.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import yaml

# The clone to read; the runner runs a copy of this file from outside it.
ROOT = Path(os.environ.get("REGISTRY_ROOT") or Path(__file__).resolve().parents[2])
sys.path.insert(0, str(ROOT / "tools"))

import use_protocol  # noqa: E402,F401  (the protocol's tools, laid or installed)
import datasets  # noqa: E402

REPO = os.environ.get("GITHUB_REPOSITORY", "encorescience/encore-registry")
SERVER = os.environ.get("GITHUB_SERVER_URL", "https://github.com")
KIND = "run-request"
STATES = ["awaiting-approval", "queued", "running", "needs-you", "invalid"]
BOARD = "queue-board"
VERSION = re.compile(r"0\.[0-9]{6}\.[0-9]{4}")
# The author of an issue a workflow of this repository opens with its own token, as `gh` and the API name it. Only
# such a workflow can be that author, and the only one that files requests is reruns.yml.
BOT = {"github-actions", "app/github-actions", "github-actions[bot]"}
AUTO = "auto-rerun"
DANDI_API = "https://api.dandiarchive.org/api"


def gh(*args: str, input: str | None = None) -> str:
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True, input=input).stdout


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True, text=True).stdout


def allowed() -> set[str]:
    """The users in queue/priority.yaml, read from main so that a branch cannot widen the list."""
    try:
        text = git("show", "origin/main:queue/priority.yaml")
    except subprocess.CalledProcessError:
        text = (ROOT / "queue" / "priority.yaml").read_text()
    return {u.lower() for u in (yaml.safe_load(text) or {}).get("priority") or []}


def form(body: str) -> dict[str, str]:
    """The answers of an issue form, by the label of each field."""
    fields, name = {}, None
    for line in (body or "").splitlines():
        if line.startswith("### "):
            name = line[4:].strip()
            fields[name] = ""
        elif name is not None:
            fields[name] += line + "\n"
    return {k: ("" if v.strip() == "_No response_" else v.strip()) for k, v in fields.items()}


def request(body: str) -> tuple[str, str, list[str]]:
    """A request's dataset folder and version ("" for one the author chooses), and what is wrong with it."""
    answers, problems = form(body), []
    folder = version = ""
    try:
        folder = datasets.folder(datasets.parse(answers.get("Dataset", "").splitlines()[0] if answers.get("Dataset") else ""))
    except ValueError:
        problems.append(f"`{answers.get('Dataset', '')[:40]}` is not a dataset: give a DANDI id (000147) or <archive>:<id>.")
    choice = answers.get("Version", "")
    if choice == "draft":
        version = "draft"
    elif choice == "the published version below":
        version = answers.get("Published version", "").strip()
        if not VERSION.fullmatch(version):
            problems.append(f"`{version[:40]}` is not a published version id (such as 0.260521.2201).")
            version = ""
    elif choice != "latest published":
        problems.append("Choose a version.")
    if folder and not re.fullmatch(r"[A-Za-z0-9._-]+", folder):
        problems.append("The dataset's folder name has characters the runner does not take.")
    return folder, version, problems


def last_labeler(events: list[dict], label: str) -> str | None:
    """Who added a label most recently, when it is still on: None when it was taken off since."""
    who = None
    for e in events:
        if (e.get("label") or {}).get("name") != label:
            continue
        if e.get("event") == "labeled":
            who = (e.get("actor") or {}).get("login")
        elif e.get("event") == "unlabeled":
            who = None
    return who


def state(issue: dict, events: list[dict], steer: set[str]) -> tuple[str, list[str], list[str]]:
    """A request's state, the steering labels to take off (added by someone not in the list), and notes."""
    labels = {lab["name"] for lab in issue.get("labels", [])}
    drop, notes = [], []
    for lab in ("approved", "priority"):
        if lab in labels and (last_labeler(events, lab) or "").lower() not in steer:
            drop.append(lab)
            notes.append(f"The `{lab}` label counts only when someone in queue/priority.yaml adds it; it was taken off.")
    folder, version, problems = request(issue.get("body", ""))
    if problems:
        return "invalid", drop, problems
    for kept in ("running", "needs-you"):
        if kept in labels:
            return kept, drop, notes
    author = ((issue.get("author") or issue.get("user") or {}).get("login") or "").lower()
    if author in steer or author in BOT or ("approved" in labels and "approved" not in drop):
        return "queued", drop, notes
    return "awaiting-approval", drop, notes


def order(issues: list[dict]) -> list[dict]:
    """Queued requests in the order they run: priority first, then oldest first."""
    queued = [i for i in issues if any(lab["name"] == "queued" for lab in i.get("labels", []))]
    return sorted(queued, key=lambda i: (not any(lab["name"] == "priority" for lab in i.get("labels", [])),
                                         i.get("createdAt", ""), i.get("number", 0)))


def open_requests() -> list[dict]:
    return json.loads(gh("issue", "list", "--repo", REPO, "--label", KIND, "--state", "open", "--limit", "500",
                         "--json", "number,title,body,labels,author,createdAt,url"))


def events_of(number: int) -> list[dict]:
    return json.loads(gh("api", "--paginate", f"repos/{REPO}/issues/{number}/events")) or []


def set_state(number: int, new: str, have: set[str], drop: list[str] = ()) -> None:
    remove = [s for s in STATES if s in have and s != new] + [d for d in drop if d in have]
    args = ["issue", "edit", str(number), "--repo", REPO, "--add-label", new]
    for lab in remove:
        args += ["--remove-label", lab]
    gh(*args)


def comment(number: int, text: str) -> None:
    gh("issue", "comment", str(number), "--repo", REPO, "--body-file", "-", input=text)


def check(number: int) -> None:
    issue = json.loads(gh("issue", "view", str(number), "--repo", REPO, "--json", "number,body,labels,author,state"))
    if issue["state"] != "OPEN":
        return
    have = {lab["name"] for lab in issue["labels"]}
    new, drop, notes = state(issue, events_of(number), allowed())
    if new == "invalid":
        notes = ["This request cannot be queued yet:", *[f"- {n}" for n in notes], "", "Edit the request to fix it."]
    elif new == "awaiting-approval" and "awaiting-approval" not in have:
        notes.append("Waiting for someone in queue/priority.yaml to approve it with the `approved` label.")
    elif new == "queued" and "queued" not in have and (issue.get("author") or {}).get("login", "").lower() not in allowed():
        # Only for someone outside queue/priority.yaml: its people queue many requests at a time (20 on 2026-11-05),
        # and a note on each mailed them once per request; the label and the queue board already say it is queued.
        place = next((k for k, i in enumerate(order(open_requests()), 1) if i["number"] == number), None)
        notes.append(f"Queued{f', number {place} in line' if place else ''}. The runner comments here when it starts.")
    if new not in have or any(d in have for d in drop):
        set_state(number, new, have, drop)
    if notes:
        comment(number, "\n".join(notes))


def settled(issue: dict) -> str | None:
    """The attempt on main that has tested the request's dataset since the request was made, if one has: a request
    is closed by its own chain's merge (finish), but a paper on several datasets is merged by whichever chain ran
    it, and the requests for its other datasets stayed open, waiting on no one (CRCNS:hc-12, issue 560)."""
    import paper_records
    folder = request(issue["body"])[0]
    if not folder:
        return None
    key = datasets.key_of_folder(folder)
    paper = paper_records.paper_of_dataset(key)
    for path in reversed(paper_records.attempt_paths(paper) if paper else []):
        record = yaml.safe_load(path.read_text()) or {}
        if (key in paper_records.record_dataset_keys(record) and not record.get("deprecated")
                and str(record.get("date", "")) >= issue["createdAt"][:10]):
            return record["id"]
    return None


def sweep() -> None:
    """Check every open request without a state label. The workflow's runs share one concurrency group, in which
    GitHub keeps only one waiting run and cancels the rest, so requests opened together can miss their check.
    Then close every open request whose dataset an attempt on main has tested since it was made."""
    for issue in open_requests():
        if not {lab["name"] for lab in issue["labels"]} & set(STATES):
            check(issue["number"])
    for issue in open_requests():
        done = settled(issue)
        if done:
            have = {lab["name"] for lab in issue["labels"]} & {"running", "needs-you", "queued"}
            if have:
                gh("issue", "edit", str(issue["number"]), "--repo", REPO, *[x for h in have for x in ("--remove-label", h)])
            gh("issue", "close", str(issue["number"]), "--repo", REPO, "--comment",
               f"Done: attempt `{done}` on main tested this dataset after the request was made.")


def board() -> None:
    """Rewrite the queue-board issue: what runs now, and the queued requests in order."""
    issues = open_requests()
    running = [i for i in issues if any(lab["name"] == "running" for lab in i["labels"])]
    rows = ["| | Request | Dataset | Version | Asked by |", "|---|---|---|---|---|"]
    for k, i in enumerate(order(issues), 1):
        folder, version, _ = request(i["body"])
        star = " (priority)" if any(lab["name"] == "priority" for lab in i["labels"]) else ""
        rows.append(f"| {k}{star} | #{i['number']} | {folder} | {version or 'latest published'} | @{i['author']['login']} |")
    waiting = [f"#{i['number']}" for i in issues if any(lab["name"] == "awaiting-approval" for lab in i["labels"])]
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    text = "\n".join([
        f"The run queue, as of {now}. It is rewritten whenever a request changes; how it works is in docs/queue.md.",
        "", "**Running:** " + (", ".join(f"#{i['number']} ({request(i['body'])[0]})" for i in running) or "none"),
        "", "**Queued, in the order they will run:**", "", *(rows if len(rows) > 2 else ["None."]),
        "", "**Waiting for approval:** " + (", ".join(waiting) or "none"),
        "", f"[Request a run]({SERVER}/{REPO}/issues/new?template=run-request.yml)"])
    found = json.loads(gh("issue", "list", "--repo", REPO, "--label", BOARD, "--state", "open", "--json", "number"))
    if found:
        gh("issue", "edit", str(found[0]["number"]), "--repo", REPO, "--body-file", "-", input=text)
    else:
        gh("issue", "create", "--repo", REPO, "--title", "Run queue", "--label", BOARD, "--body-file", "-", input=text)


def next_request() -> str:
    """Mark the first queued request running and return its "FOLDER [VERSION]", re-validated; "" when none."""
    steer = allowed()
    for issue in order(open_requests()):
        new, _, _ = state(issue, events_of(issue["number"]), steer)
        if new != "queued":
            continue
        folder, version, _ = request(issue["body"])
        set_state(issue["number"], "running", {lab["name"] for lab in issue["labels"]})
        comment(issue["number"], f"Started {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC on `{folder}`"
                                 f"{f' ({version})' if version else ''}. The runner comments here when the attempt ends.")
        return f"{folder} {version}".strip()
    return ""


def finish(folder: str, status: str) -> None:
    """Report a chain's last line on the running request for this dataset: close it on a merge."""
    for issue in open_requests():
        if not any(lab["name"] == "running" for lab in issue["labels"]) or request(issue["body"])[0] != folder:
            continue
        have = {lab["name"] for lab in issue["labels"]}
        if " MERGED " in f" {status} ":
            comment(issue["number"], f"Done: {status}")
            gh("issue", "edit", str(issue["number"]), "--repo", REPO, "--remove-label", "running")
            gh("issue", "close", str(issue["number"]), "--repo", REPO)
        else:
            set_state(issue["number"], "needs-you", have)
            comment(issue["number"], f"The attempt stopped: `{status}`.\n\nThe dataset's `needs-you` issue has "
                                     "the details. To run it again once that is sorted, swap `needs-you` for `queued`.")


def version_date(version: str) -> str:
    """The day a published version was made, from its id: 0.261203.1528 is 2026-12-03."""
    return f"20{version[2:4]}-{version[4:6]}-{version[6:8]}" if VERSION.fullmatch(version or "") else ""


def republished(latest: dict[str, str], records: list[dict]) -> list[dict]:
    """The attempted dandisets published again since their last attempt: the archive's latest published version
    (`latest`, by dandiset id) is one no attempt has read, and was made on or after the day of the last attempt.
    An older latest version that no attempt read was passed over on purpose, for the version the paper names."""
    import paper_records
    read: dict[str, set[str]] = {}
    last: dict[str, tuple[str, str, str]] = {}
    for record in records:
        if record.get("deprecated"):
            continue
        for d in paper_records.record_datasets(record):
            if d.get("archive", "dandi") != "dandi":
                continue
            read.setdefault(str(d["id"]), set()).add(str(d.get("version")))
            last[str(d["id"])] = max(last.get(str(d["id"]), ("", "", "")),
                                     (str(record.get("date", "")), record["id"], str(d.get("version"))))
    out = []
    for dandiset, (date, attempt, version) in sorted(last.items()):
        new = latest.get(dandiset) or ""
        if new and new not in read[dandiset] and version_date(new) >= date:
            out.append({"dandiset": dandiset, "version": new, "attempt": attempt, "date": date, "read": version})
    return out


def latest_published() -> dict[str, str]:
    """Each dandiset's latest published version, from the DANDI Archive."""
    import urllib.request
    out, url = {}, f"{DANDI_API}/dandisets/?page_size=1000&embargoed=false&empty=false"
    while url:
        with urllib.request.urlopen(url, timeout=60) as r:
            page = json.load(r)
        for d in page["results"]:
            out[d["identifier"]] = (d.get("most_recent_published_version") or {}).get("version") or ""
        url = page.get("next")
    return out


def rerun_body(item: dict) -> str:
    return (f"### Dataset\n\n{item['dandiset']}\n\n### Version\n\nthe published version below\n\n"
            f"### Published version\n\n{item['version']}\n\n### Why\n\n"
            f"Version {item['version']} was published after attempt `{item['attempt']}` ({item['date']}), which read "
            f"{item['read']}. Filed by the daily check for dandisets published again since their last attempt "
            f"(docs/queue.md).\n")


def reruns(limit: int | None) -> None:
    """List the dandisets published again since their last attempt; with a limit, file a run request for up to that
    many, oldest attempt first. One with an open request, or with an earlier automatic request for the same
    version (whatever became of it), is left alone, so that a stopped or closed request is not filed again daily."""
    import paper_records
    records = [yaml.safe_load(p.read_text()) or {} for p in sorted((paper_records.ROOT / "attempts").glob("*.yaml"))]
    found = republished(latest_published(), records)
    waiting = {request(i["body"])[0] for i in open_requests()}
    earlier = json.loads(gh("issue", "list", "--repo", REPO, "--label", AUTO, "--state", "all", "--limit", "1000",
                            "--json", "body"))
    asked = {request(i["body"])[:2] for i in earlier}
    todo = [f for f in found if f["dandiset"] not in waiting and (f["dandiset"], f["version"]) not in asked]
    for f in found:
        note = "" if f in todo else " (already requested)"
        print(f"{f['dandiset']} {f['version']}: last attempt {f['attempt']} on {f['date']} read {f['read']}{note}")
    if limit is None:
        return
    for f in sorted(todo, key=lambda f: f["date"])[:limit]:
        url = gh("issue", "create", "--repo", REPO, "--title", f"Run request: {f['dandiset']}", "--label", KIND,
                 "--label", AUTO, "--body-file", "-", input=rerun_body(f)).strip()
        print(f"filed {url}")
        check(int(url.rsplit("/", 1)[1]))      # an issue opened with the workflow's token starts no workflow
    board()


def main(argv: list[str]) -> int:
    cmd, *rest = argv or ["help"]
    if cmd == "check" and len(rest) == 1:
        check(int(rest[0]))
    elif cmd == "sweep" and not rest:
        sweep()
    elif cmd == "board" and not rest:
        board()
    elif cmd == "next" and not rest:
        print(next_request())
    elif cmd == "finish" and len(rest) == 2:
        finish(*rest)
    elif cmd == "order" and not rest:
        print(json.dumps([{"number": i["number"], "dataset": request(i["body"])[0]} for i in order(open_requests())]))
    elif cmd == "republished" and (not rest or (len(rest) == 2 and rest[0] == "--file" and rest[1].isdigit())):
        reruns(int(rest[1]) if rest else None)
    else:
        print(__doc__, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
