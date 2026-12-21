"""Write papers/institutions.yaml: the institutions the authors of each paper list, from OpenAlex, for the table
"Institutions in the registry" on the site's page for institutions.

    python tools/institutions.py            # adds the papers not yet in the file; keeps the rest
    python tools/institutions.py --all      # looks every paper up again

The site reads the file (tools/build_site.py, institution_counts); it does not query OpenAlex itself. The file has
two parts:

    institutions   each institution once, by its ROR id: its name, its type as OpenAlex gives it (education,
                   healthcare, facility, nonprofit, government, company, funder, archive, other), its country, and
                   `parents`, the ROR ids of the institutions OpenAlex places above it (its lineage), and, for an
                   institution in MERGES below, `part_of`, the ROR id of the institution it is counted as
    papers         each paper's DOI with the ROR ids of the institutions its authors list

How a paper is counted (tools/build_site.py, counted_as):

1. A paper counts once for each institution any of its authors lists.
2. An institute, a hospital, a medical school or a campus that is part of a larger institution is counted as that
   institution, so that a reader finds one row for it. A paper that lists both counts once, for the larger one.
3. Where OpenAlex gives the lineage, the site reads it: an institution that is not a university and that OpenAlex
   places under exactly one university is counted as that university (Stanford Medicine as Stanford University).
4. Where OpenAlex gives no lineage, or gives one the rule above does not follow (a parent that is not a
   university, or a part that OpenAlex itself calls a university), MERGES names the larger institution by hand.

Apart from `part_of`, the file holds what OpenAlex says and no more. An affiliation OpenAlex has not matched to an institution with a ROR id is left out. A paper OpenAlex does
not know is not written, so the next run looks for it again; one it knows without affiliations is written with an
empty list.

The requests carry the DOIs and a generic client name, and nothing about who runs the tool.
"""
from __future__ import annotations

import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import use_protocol  # noqa: E402,F401  (the protocol's tools, laid or installed)
import datasets  # noqa: E402
from journals import key  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "papers" / "institutions.yaml"
API = "https://api.openalex.org"
CLIENT = "metadata-lookup/1.0"
BATCH = 40          # DOIs, or institutions, in one request

ROR = "https://ror.org/"
# The parts counted as the institution they belong to, where OpenAlex's lineage does not say so or the site's rule
# does not follow it: the part's ROR id, then the larger institution's. Add a line when the table on the site shows
# two rows a reader would expect as one. Hospitals that are affiliated with a university and are not part of it
# (Massachusetts General Hospital and Harvard) are left as they are, and so are the campuses of the University of
# California, which a reader looks for by name.
MERGES = {
    "013sk6x84": "006w34k90",   # Janelia Research Campus -> Howard Hughes Medical Institute (its parent is not a university)
    "0110mmp98": "00hj8s172",   # Mortimer B. Zuckerman Mind Brain Behavior Institute -> Columbia University (no lineage)
    "01esghr10": "00hj8s172",   # Columbia University Irving Medical Center -> Columbia University (no lineage)
    "005dvqh91": "0190ak572",   # NYU Langone Health -> New York University (no lineage)
    "037zgn354": "00za53h95",   # Johns Hopkins Medicine -> Johns Hopkins University (no lineage)
    "00dcv1019": "03cpe7c52",   # Allen Institute for Brain Science -> Allen Institute (its parent is not a university)
    "04szwah67": "03cpe7c52",   # Allen Institute for Neural Dynamics -> Allen Institute (its parent is not a university)
    "0370htr03": "02jx3x895",   # UCL Queen Square Institute of Neurology -> University College London (called a university)
    "01t8svj65": "043mz5j54",   # University of California San Francisco Medical Center -> UC San Francisco (no lineage)
    "0253jyq40": "042nb2s44",   # MIT Media Lab -> Massachusetts Institute of Technology (no lineage)
    "01gghaa40": "01nrxwf90",   # Simons Initiative for the Developing Brain -> University of Edinburgh (no lineage)
    "04xeg9z08": "01cwqze88",   # National Institute of Mental Health -> National Institutes of Health (not a university)
    "01s5ya894": "01cwqze88",   # National Institute of Neurological Disorders and Stroke -> National Institutes of Health
    "00adh9b73": "01cwqze88",   # National Institute of Diabetes and Digestive and Kidney Diseases -> National Institutes of Health
}


def get(path: str, **params: str) -> dict:
    """One page of results from OpenAlex. A filter's values are sent as they are: OpenAlex reads | between them."""
    url = f"{API}/{path}?" + urllib.parse.urlencode(params, safe="|:/")
    req = urllib.request.Request(url, headers={"User-Agent": CLIENT})
    for attempt in range(4):
        try:
            return json.load(urllib.request.urlopen(req, timeout=60))
        except urllib.error.HTTPError as e:
            if e.code in (400, 404):
                raise
            time.sleep(5 * 3 ** attempt)
        except Exception:
            time.sleep(5)
    raise RuntimeError(f"OpenAlex did not answer: {path}")


def batches(items: list[str]) -> list[list[str]]:
    return [items[i:i + BATCH] for i in range(0, len(items), BATCH)]


def works(dois: list[str]) -> dict[str, list[dict]]:
    """The institutions of each DOI's authors as OpenAlex gives them, for the DOIs it knows. A DOI with a comma or
    a bar cannot be named in a filter and is skipped.

    OpenAlex keeps the versions of a paper (a preprint, each version of an eLife paper, the journal's article) as
    one work under one of their DOIs, and answers a request for any of them with that work. In a batch such a work
    cannot be told from its DOI, so a DOI the batch leaves unanswered is asked for again on its own."""
    def institutions(work: dict) -> list[dict]:
        return [i for author in work.get("authorships") or [] for i in author.get("institutions") or []]

    found: dict[str, list[dict]] = {}
    dois = [d for d in dois if "," not in d and "|" not in d]
    for batch in batches(dois):
        page = get("works", filter="doi:" + "|".join(batch), select="doi,authorships", **{"per-page": "100"})
        for work in page["results"]:
            doi = key((work.get("doi") or "").removeprefix("https://doi.org/"))
            if doi in batch:
                found.setdefault(doi, []).extend(institutions(work))
        time.sleep(1)
    alone = [d for d in dois if d not in found]
    for n, doi in enumerate(alone, 1):
        page = get("works", filter="doi:" + doi, select="doi,authorships")
        if page["results"]:
            found[doi] = [i for work in page["results"] for i in institutions(work)]
        time.sleep(1)
        if n % 25 == 0:
            print(f"  {n}/{len(alone)} asked for alone", flush=True)
    return found


def named(ids: list[str]) -> dict[str, dict]:
    """The institutions with these OpenAlex ids: the ones a lineage names that no author listed."""
    found = {}
    for batch in batches(ids):
        page = get("institutions", filter="openalex:" + "|".join(i.rsplit("/", 1)[-1] for i in batch),
                   select="id,display_name,ror,type,country_code,lineage", **{"per-page": "100"})
        found.update({i["id"]: i for i in page["results"]})
        time.sleep(1)
    return found


def main() -> int:
    body = yaml.safe_load(OUT.read_text()) if OUT.exists() else {}
    institutions, papers = body.get("institutions") or {}, body.get("papers") or {}
    if "--all" in sys.argv[1:]:
        institutions, papers = {}, {}
    # The same papers as tools/journals.py: those the site shows, and every paper the targets and the papers'
    # dataset lists name.
    import build_site
    import paper_records
    shown = {t.get("paper") for t in build_site.collect()["targets"]}
    listed = {p.get("doi") for t in datasets.targets() for p in (t.get("papers") or [])}
    listed |= {paper_records.doi_of(k) for k in paper_records.listed()}
    dois = sorted({key(d) for d in shown | listed if d})
    todo = [d for d in dois if d not in papers]
    print(f"{len(dois)} papers, {len(todo)} to look up", flush=True)

    found = works(todo)
    by_id = {i["id"]: i for insts in found.values() for i in insts}
    above = sorted({a for i in by_id.values() for a in i.get("lineage") or []} - set(by_id))
    by_id.update(named(above))
    ror = {id_: i["ror"] for id_, i in by_id.items() if i.get("ror")}
    for id_, i in by_id.items():
        if id_ not in ror:
            continue
        record = {"name": " ".join(i["display_name"].split()), "type": i.get("type") or "other"}
        if i.get("country_code"):
            record["country"] = i["country_code"]
        parents = sorted({ror[a] for a in i.get("lineage") or [] if a != id_ and a in ror})
        if parents:
            record["parents"] = parents
        institutions[ror[id_]] = record
    for doi, insts in found.items():
        papers[doi] = sorted({ror[i["id"]] for i in insts if i["id"] in ror})

    # The merges made by hand, for the parts and the larger institutions the file has.
    for record in institutions.values():
        record.pop("part_of", None)
    for part, whole in MERGES.items():
        if ROR + part in institutions and ROR + whole in institutions:
            institutions[ROR + part]["part_of"] = ROR + whole

    # Only the institutions a paper lists, and the ones above them.
    used = {r for rors in papers.values() for r in rors}
    used |= {p for r in used for p in institutions.get(r, {}).get("parents", []) + [institutions.get(r, {}).get("part_of")] if p}
    institutions = {r: v for r, v in sorted(institutions.items()) if r in used}
    OUT.write_text("# Written by tools/institutions.py from OpenAlex (https://openalex.org, CC0): the institutions the authors "
                   "of each paper list,\n# for the table of institutions on the site's page for institutions.\n"
                   + yaml.safe_dump({"schema_version": 1, "institutions": institutions,
                                     "papers": dict(sorted(papers.items()))},
                                    sort_keys=False, allow_unicode=True, width=120))
    with_some = sum(1 for v in papers.values() if v)
    print(f"wrote {OUT.relative_to(ROOT)}: {len(papers)} papers, {with_some} with an institution, "
          f"{len(institutions)} institutions; OpenAlex does not know {len(dois) - len(papers)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
