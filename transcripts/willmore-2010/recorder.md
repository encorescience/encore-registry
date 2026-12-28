# willmore-2010 · recorder · run 51885438031

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "=== $f"; cat $f; done; ls summaries | tail -n 5; for f in $(ls summaries/*.md | tail -n 3); do echo "== $f"; cat $f; done; python tools/readme_row.py willmore-2010; ls -la transcripts/willmore-2010 attempts/willmore* ; grep -n -B3 -A25 'v2-1"' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat attempts/willmore-2010-01.yaml
```

**Agent calls Bash**

```bash
cat claims/willmore-2010.yaml
```

**Agent calls Bash**

```bash
for f in transcripts/willmore-2010/*report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (42.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/75875fbb-4699-4ca8-b5eb-a175f2556e30/tool-results/bg7sarmyy.txt

Preview (first 2KB):
=== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

```
<persisted-output>
Output too large (89.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/75875fbb-4699-4ca8-b5eb-a175f2556e30/tool-results/btxe49hlh.txt

Preview (first 2KB):
schema_version: 3
id: willmore-2010-01
datasets:
- archive: crcns
  id: v2-1
  version: unversioned
  relation: primary
paper: doi:10.1523/jneurosci.4099-09.2010
date: 2026-12-25
entry: willmore-2010
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
[... 29 more lines not kept]
```

```
<persisted-output>
Output too large (57.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/75875fbb-4699-4ca8-b5eb-a175f2556e30/tool-results/b1on2qrl3.txt

Preview (first 2KB):
# Claims for Willmore, Prenger & Gallant (2010), "Neural Representation of Natural Images in Visual
# Area V2", Journal of Neuroscience 30(6), 2102-2114, doi:10.1523/jneurosci.4099-09.2010, on CRCNS
# data set v2-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record as the PubMed Central article page, flattened to text under
# paper/ (main text, Materials and Methods, figure legends, Table 1). The text cites no supplement.
# No PDF was supplied, so no figure was seen, and the displayed equations are missing from the text:
# the STRF model, the loss, the two boosting updates, and the definition of the excitation index E
# in the Figure 6 inset. The prose around each one says what it does; see E below. The data set's
# description (paper/v2-1.data-description.txt) was read only to know what it holds; no claim comes
# from it.
#
# Code: the paper links none. It cites other papers for the wavelet transform (BWT, Willmore et al.,
# 2008), for boosting (Friedman, 2001) and for explainable variance (David and Gallant, 2005). Those
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (37.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/75875fbb-4699-4ca8-b5eb-a175f2556e30/tool-results/bgzmqip84.txt

Preview (first 2KB):
=== transcripts/willmore-2010/author-report.md
The attempt on Willmore, Prenger & Gallant (2010) is recorded and handed over. Of 33 claims, 8 are reproduced, 7 partially reproduced, 5 not reproduced and 13 blocked. All 13 are blocked because the data set has no V1 neurons. The entry passes its checks and ran cleanly, and I committed nothing.

## 1. Outcomes

All tests use the 96 V2 neurons alone. "Varies" means the outcome changes with which tenths of the data are held back from fitting, over five random draws.

| Claim | Outcome | Main number |
|---|---|---|
| strf-prediction-accuracy | partial | V2 median r 0.324 (paper 0.30); as squared correlation only 0.12 to 0.16 |
| prediction-correlation | reproduced | median r 0.324 |
| prediction-no-cluster-difference | not reproduced, varies | p = 0.005, with 6 scored neurons in cluster A |
| table1-bwt-predicts-best | partial | holds in V2; best alternative 1.07 times the main model |
| table1-linear-model | partial | worst model in V2 |
| fig4-two-clusters | reproduced | 0 of 1000 reshuffles as large |
| fig4-subclusters | reproduced | A p = 0.001, B 0 of 1000; A fails under other reshuffles |
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/75875fbb-4699-4ca8-b5eb-a175f2556e30/tool-results/bg7sarmyy.txt",
 "allow_large": true
}
```

```
1	=== docs/pilot-notes/adams-2017-01.md
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 563 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/75875fbb-4699-4ca8-b5eb-a175f2556e30/tool-results/btxe49hlh.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: willmore-2010-01
3	datasets:
4	- archive: crcns
5	  id: v2-1
6	  version: unversioned
7	  relation: primary
8	paper: doi:10.1523/jneurosci.4099-09.2010
9	date: 2026-12-25
10	entry: willmore-2010
11	provenance:
12	  kind: agent
13	  accountable:
14	    name: CatalystNeuro
15	  agent:
16	    harness: Claude Code
17	    model: claude-opus-5-6
18	    protocol: pilot-20
19	  runner:
20	    platform: GitHub Actions
[... 1315 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/75875fbb-4699-4ca8-b5eb-a175f2556e30/tool-results/b1on2qrl3.txt",
 "allow_large": true
}
```

```
1	# Claims for Willmore, Prenger & Gallant (2010), "Neural Representation of Natural Images in Visual
2	# Area V2", Journal of Neuroscience 30(6), 2102-2114, doi:10.1523/jneurosci.4099-09.2010, on CRCNS
3	# data set v2-1.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read: the version of record as the PubMed Central article page, flattened to text under
8	# paper/ (main text, Materials and Methods, figure legends, Table 1). The text cites no supplement.
9	# No PDF was supplied, so no figure was seen, and the displayed equations are missing from the text:
10	# the STRF model, the loss, the two boosting updates, and the definition of the excitation index E
11	# in the Figure 6 inset. The prose around each one says what it does; see E below. The data set's
12	# description (paper/v2-1.data-description.txt) was read only to know what it holds; no claim comes
13	# from it.
14	#
15	# Code: the paper links none. It cites other papers for the wavelet transform (BWT, Willmore et al.,
16	# 2008), for boosting (Friedman, 2001) and for explainable variance (David and Gallant, 2005). Those
17	# were not read. Every method below comes from the Methods, Results, legends and Table 1.
18	#
19	# Data the paper used (Methods, Data collection; Results, paragraph 1): well isolated single neurons
20	# in parafoveal V1 (46) and V2 (96) of three awake, fixating male Macaca mulatta, tungsten
[... 858 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/75875fbb-4699-4ca8-b5eb-a175f2556e30/tool-results/bgzmqip84.txt",
 "allow_large": true
}
```

```
1	=== transcripts/willmore-2010/author-report.md
2	The attempt on Willmore, Prenger & Gallant (2010) is recorded and handed over. Of 33 claims, 8 are reproduced, 7 partially reproduced, 5 not reproduced and 13 blocked. All 13 are blocked because the data set has no V1 neurons. The entry passes its checks and ran cleanly, and I committed nothing.
3	
4	## 1. Outcomes
5	
6	All tests use the 96 V2 neurons alone. "Varies" means the outcome changes with which tenths of the data are held back from fitting, over five random draws.
7	
8	| Claim | Outcome | Main number |
9	|---|---|---|
10	| strf-prediction-accuracy | partial | V2 median r 0.324 (paper 0.30); as squared correlation only 0.12 to 0.16 |
11	| prediction-correlation | reproduced | median r 0.324 |
12	| prediction-no-cluster-difference | not reproduced, varies | p = 0.005, with 6 scored neurons in cluster A |
13	| table1-bwt-predicts-best | partial | holds in V2; best alternative 1.07 times the main model |
14	| table1-linear-model | partial | worst model in V2 |
15	| fig4-two-clusters | reproduced | 0 of 1000 reshuffles as large |
16	| fig4-subclusters | reproduced | A p = 0.001, B 0 of 1000; A fails under other reshuffles |
17	| fig4-a2-broad-orientation | not reproduced, varies | p = 0.33, 7 against 6 neurons |
18	| fig7-suppression-by-subcluster | reproduced, varies | 0.000, 0.020, 0.419, 0.427 (A1, A2, B1, B2) |
19	| fig7-excitation-similar | partial, varies | 3 of 4 subclusters peak at 0 degrees |
20	| fig6bc-bimodal | partial, varies | V2 p = 0.003; combined sample untestable |
[... 418 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -A22 'v2-1' targets/dandisets.json | head -60; grep -rn -A12 'def ' tools/readme_row.py | head -80; grep -c . summaries/zhuang-2025-01.md; tail -c 50 summaries/zhuang-2025-01.md | xxd | tail -2; ls questions | grep willmore
```

```
31:def lead(record: dict) -> str:
32-    """The row's first cell: the attempt's datasets, each linked to its archive (DANDI's show the bare id)."""
33-    cells = []
34-    for d in paper_records.record_datasets(record):
35-        key = datasets.key_of(d["archive"], str(d["id"]))
36-        shown = str(d["id"]) if datasets.split_key(key)[0] == "dandi" else datasets.label(key)
37-        cells.append(f"[{shown}]({datasets.url(key)})")
38-    return "| " + ", ".join(cells)
39-
40-
41:def claim_kinds(record: dict) -> dict[str, str]:
42-    path = paper_records.claims_for_attempt(record)
43-    if path is None:
44-        raise SystemExit(f"error: no claims file for {record['paper']}")
45-    data = yaml.load(path.read_text(), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
46-    return {c["id"]: "link" if c.get("kind") == "link" else c.get("data", "dataset") for c in data["claims"]}
47-
48-
49:def row(name: str) -> str:
50-    found = attempt_of(name)
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n COLUMNS tools/readme_row.py | head -3; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d),len(d)); 
s=[ (k if isinstance(d,dict) else e) for k,e in (d.items() if isinstance(d,dict) else enumerate(d))]
print(str(s[:2])[:800])
if isinstance(d,dict):
    for k,v in d.items(): print(k,type(v), len(v) if hasattr(v,'__len__') else v) if len(d)<20 else None
E
grep -n -i 'crcns' targets/dandisets.json | head; grep -rln 'v2-1\b' targets docs/archives docs/pilot-notes | head; grep -rl -i 'crcns' docs/pilot-notes | head
```

```
28:COLUMNS = ("reproduced", "partially_reproduced", "not_reproduced", "blocked")
56:        cells = ["–"] * len(COLUMNS)
60:        for outcome in COLUMNS:
<class 'dict'> 5
['schema_version', 'generated']
schema_version <class 'int'> 1
generated <class 'str'> 25
source <class 'str'> 32
counts <class 'dict'> 5
targets <class 'list'> 425
targets/contributors.yaml
targets/crcns.json
docs/pilot-notes/zandvakili-2015-01.md
docs/pilot-notes/wright-2019-01.md
docs/pilot-notes/ray-2022-01.md
docs/pilot-notes/henry-2022-01.md
docs/pilot-notes/martini-2017-01.md
docs/pilot-notes/neto-2016-01.md
docs/pilot-notes/touryan-2005-01.md
docs/pilot-notes/jadhav-2016-01.md
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/crcns.json'))
for t in d.get('targets',d):
    if 'v2-1' == str(t.get('id',t.get('dataset',''))) or '"v2-1"' in json.dumps(t): print(json.dumps(t,indent=1)[:2500])
E
grep -c catalystneuro targets/crcns.json; for f in touryan-2005-01 henry-2022-01; do head -30 docs/pilot-notes/$f.md; done
```

```
{
 "id": "v2-1",
 "name": "Extracellular recordings from area V2 of awake behaving rhesus monkey.",
 "url": "http://crcns.org/data-sets/vc/v2-1",
 "doi": "10.6080/K07P8W9V",
 "published_version": null,
 "asset_count": 26,
 "size_gb": 31.81,
 "data_standards": [
  "compressed archives"
 ],
 "species": [
  "Rhesus monkey"
 ],
 "approaches": [
  "electrophysiological approach"
 ],
 "papers": [
  {
   "doi": "10.1523/jneurosci.4099-09.2010",
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/willmore-2010-01.md <<'E'
# willmore-2010, Willmore et al. 2010

Six claims reproduced on the dataset, eight partially, seven not reproduced
and twelve blocked, all twelve for missing data. All 21 tested outcomes rest on
an assumption, the first reading of each detail of the model fitting that the
paper leaves open, and eight of them change with which tenths of the data are
held back from fitting, over five random draws. The first verification round
agreed with 30 of the 33 outcomes and gave `jackknife-excitation-index` as not
reproduced where the record had blocked, and `fig4-subclusters` and
`fig7-suppression-by-subcluster` as partially reproduced where it had
reproduced; the author took all three, and also moved
`cluster-a-single-channel` from partially reproduced to not reproduced, as the
round had objected that the more favourable of its two readings was used. The
second round agreed with all 33, and nothing was proposed after it, so there
was no third round. CRCNS gives v2-1 no version, recorded as `unversioned`. The
paper, Willmore, Prenger and Gallant, "Neural Representation of Natural Images
in Visual Area V2" (Journal of Neuroscience 30(6):2102-2114), fits
spatiotemporal receptive fields (STRFs) in a wavelet basis to the responses of
46 V1 and 96 V2 neurons of awake macaques to rapid sequences of natural images,
and reports that about half of the V2 neurons resemble V1 neurons while the
other half have strong tuned suppression, that this is not an artifact of the
model, and that suppression makes neurons more selective. The claims were
written from the version of record as text, without its figures or displayed
equations, so the formula of the excitation index E is inferred from a legend;
the paper links no code. Every test uses the 96 V2 neurons alone, and the
twelve claims that compare V1 with V2 or need V1 neurons are blocked, among
them the stronger suppression in V2, the share of each area in the two
clusters and the greater selectivity of suppressed neurons. The median
correlation between predicted and actual responses is 0.324 against about 0.3,
but the mean proportion of explainable variance is 0.164 and the median 0.122
against the paper's 0.30, so `strf-prediction-accuracy` is partial only if that
number is read as a correlation; the paper's formula (David and Gallant 2005)
could not be obtained. In V2 no alternative model of Table 1 does better than
the main one by more than 10%, and the linear model does worst. The STRFs
divide into two clusters (0 of 1000 reshuffles as large) of 13 and 83 neurons
against the paper's 41 and 55, but the same test calls 38 of 40 samples from a
single normal distribution two clusters, and ten of the 13 neurons of cluster A
have STRFs of six or fewer weights, so it may not be the paper's cluster A.
Without V1, A is named by its higher E, so the stronger suppression of cluster
B (median E 0.31 against 1.00) is partly built in. The V2 distribution of E is
non-unimodal (p = 0.003), but not without the 12 neurons that have no
suppressive weight (p = 0.907). Suppression lies mainly inside the classical
receptive field in 18 of 74 neurons, where the paper has most, and the claims
that cluster A is dominated by a single channel, that cluster B has more
suppressive than excitatory channels (26 of 83, or 52 of 83 under the other
reading) and that suppression is diverse are not reproduced. The example
neuron of Figure 5b and the frequency pooling of Figure 10 are judged as
existence only. Round 1 also found that the bimodality comes from ties at E = 1,
that the rules for the existence claims are easy to meet, and that E at the
peak latency was not run; in reply chance levels, simulations and the
peak-latency tests were added. Round 2 found sentences the outputs did not
support, among them that the difference between A and B is largely by
construction, which were corrected. The author first held back the last two
tenths and changed to a seeded draw after results had been seen, which the
record discloses. The notebook took about 44 minutes at first and 58 in the
first revision; in the second the first full reruns went over the 60-minute
limit, so the Table 1 models were moved to `alternative_models.ipynb`, and the
two notebooks ran in 46 and 27 minutes. That run was on another processor,
where rounding changed some numbers but no outcome.

The paper's 46 V1 neurons are not in the dataset: all 326 natural image runs
are from V2, and CRCNS pvc-4, to which the description points for V1 cells,
holds natural image runs of 23 V1 cells at 72 Hz with no repeated 600 image
set, so they are not the paper's sample (major). Of the 96 V2 neurons, 23 have
no 60 Hz validation run and 23 more have some validation images shown fewer
than 10 times, where the paper says all 600 were shown at least 10 times to
each neuron, so prediction scores can be computed for 50 neurons at most
(major). The other findings are minor. Nothing marks which of the 129 cells
with natural image runs are the paper's 96, though two rules from the Methods,
a new image in every 16.7 ms frame and patches of 2 to 4 CRF diameters, leave
exactly 96 neurons from three animals. For 73 of the 96 the files hold
responses to fewer than 8000 training images, the paper's minimum, down to 1693
for e0101. Three neurons (e0073, e0083 and r0318) were shown the same training
movie in two runs, which nothing in the summaries marks, so held-out parts of
the training data can share images with the rest. For 10 of the 73 neurons with
a validation run, one of the 600 validation images also occurs in the training
movie, where the paper says none does; leaving it out changes a neuron's
correlation by 0.004 at most. One 30 Hz movie of r0336 stops at the 2 GB limit,
32 frames and part of one short of the 32800 its header states, and a run of
e0119 has a CRF ratio of 0; neither is used. In the paper, the chi-square of
Figure 4 has n = 139 for 142 neurons, the text gives p < 0.01 for models of
which Table 1 prints one at p = 0.014, the Table 1 legend says seven other
models where the rows give nine, and ten lags of 16.7 ms end at 150 ms, not at
167.8 ms. Four groups of questions are put to the paper's authors: how the fits
were made (the reserved tenths, the stopping rule, one fit or a jackknife mean,
the lags and the resampling of images), whether explainable variance is a
squared correlation or a correlation and a mean or a median, what was
reshuffled in the cluster tests and how the classes were formed, and how the
measures of Figures 6f and 7, the channel counts and the diversity of
suppression were computed, with the filter sizes, the logistic fit and the
cells shown in Figures 5, 9 and 10.

The author's points on the protocol: it does not say how to judge a criterion
that covers two areas when one is absent, and partial was used when the V2 half
held, with claims that compare the areas blocked; seeds are set per claim but
all claims share the same fits, so the seed of `strf-prediction-accuracy` was
used; refitting every alternative model under five seeds would not fit in 60
minutes, so the two Table 1 claims rest on one draw; CRCNS has no versions, so
`unversioned` was recorded and the notebook prints the MD5 checksums;
`measured` cannot mark a missing value when only half the expected values can
be computed, and it was left out; and adopting the best supported reading is
hard to do neutrally once results are known, so each such outcome is marked
`assumed` with all readings shown.
E
cat > summaries/willmore-2010-01.md <<'E'
The paper's central finding, that tuned suppression is stronger in V2 than in V1 and sets about half of V2 neurons apart, could not be tested because the dataset has no V1 neurons. Within V2, the wavelet receptive field models predicted responses to natural images with the reported correlation of about 0.3, and the neurons split into two clusters that differ in suppression. That split is weak evidence for two distinct groups, since the same test also divides simulated single groups. Suppression did not lie mainly inside the classical receptive field, though the paper leaves open which scales and lags enter that measure. Whether suppression makes neurons more selective also could not be tested without V1.
E
wc -w summaries/willmore-2010-01.md; grep -n -i -w rather docs/pilot-notes/willmore-2010-01.md summaries/willmore-2010-01.md; grep -nP '[—–]' docs/pilot-notes/willmore-2010-01.md summaries/willmore-2010-01.md; awk 'length>80' docs/pilot-notes/willmore-2010-01.md; git status --short
```

```
116 summaries/willmore-2010-01.md
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? docs/pilot-notes/willmore-2010-01.md
?? scripts
?? summaries/willmore-2010-01.md
```

**Agent calls Bash**

```bash
python - <<'E'
p='summaries/willmore-2010-01.md'; s=open(p).read()
a="though the paper leaves open which scales and lags enter that measure"
assert a in s
open(p,'w').write(s.replace(a,"possibly because the paper leaves the stopping rule of the fits open"))
p='docs/pilot-notes/willmore-2010-01.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("could not be obtained. In V2 no alternative model of Table 1 does better than\nthe main one by more than 10%, and the linear model does worst.","could not be obtained. Over the 50 V2 neurons scored, no alternative model of\nTable 1 does better than the main one by more than 10%, and the linear model\ndoes worst.")
r("reading) and that suppression is diverse are not reproduced. The example\n","reading) and that suppression is diverse are not reproduced. The jackknife mean\nof E in V2 is 0.35 to 0.41 against 0.25, outside the tolerance, which decides\n`jackknife-excitation-index` without V1. The example\n")
open(p,'w').write(s)
E
wc -w summaries/willmore-2010-01.md; cat docs/pilot-notes/willmore-2010-01.md summaries/willmore-2010-01.md; git status --short docs summaries
```

```
116 summaries/willmore-2010-01.md
# willmore-2010, Willmore et al. 2010

Six claims reproduced on the dataset, eight partially, seven not reproduced
and twelve blocked, all twelve for missing data. All 21 tested outcomes rest on
an assumption, the first reading of each detail of the model fitting that the
paper leaves open, and eight of them change with which tenths of the data are
held back from fitting, over five random draws. The first verification round
agreed with 30 of the 33 outcomes and gave `jackknife-excitation-index` as not
reproduced where the record had blocked, and `fig4-subclusters` and
`fig7-suppression-by-subcluster` as partially reproduced where it had
reproduced; the author took all three, and also moved
`cluster-a-single-channel` from partially reproduced to not reproduced, as the
round had objected that the more favourable of its two readings was used. The
second round agreed with all 33, and nothing was proposed after it, so there
was no third round. CRCNS gives v2-1 no version, recorded as `unversioned`. The
paper, Willmore, Prenger and Gallant, "Neural Representation of Natural Images
in Visual Area V2" (Journal of Neuroscience 30(6):2102-2114), fits
spatiotemporal receptive fields (STRFs) in a wavelet basis to the responses of
46 V1 and 96 V2 neurons of awake macaques to rapid sequences of natural images,
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/willmore-2010-01.md'
b=open(p).read().strip().split('\n\n')
b[1]=textwrap.fill(' '.join(b[1].split()),79,break_long_words=False,break_on_hyphens=False)
open(p,'w').write('\n\n'.join(b)+'\n')
E
awk 'length>80' docs/pilot-notes/willmore-2010-01.md; wc docs/pilot-notes/willmore-2010-01.md
```

```
105 1358 7636 docs/pilot-notes/willmore-2010-01.md
```

**Agent**

# willmore-2010, Willmore et al. 2010

Six claims reproduced on the dataset, eight partially, seven not reproduced and twelve blocked, all twelve for missing data. All 21 tested outcomes rest on an assumption, the first reading of each detail of the model fitting that the paper leaves open, and eight of them change with which tenths of the data are held back from fitting, over five random draws. The first verification round agreed with 30 of the 33 outcomes and gave `jackknife-excitation-index` as not reproduced where the record had blocked, and `fig4-subclusters` and `fig7-suppression-by-subcluster` as partially reproduced where it had reproduced; the author took all three, and also moved `cluster-a-single-channel` from partially reproduced to not reproduced, as the round had objected that the more favourable of its two readings was used. The second round agreed with all 33, and nothing was proposed after it, so there was no third round. CRCNS gives v2-1 no version, recorded as `unversioned`. The paper, Willmore, Prenger and Gallant, "Neural Representation of Natural Images in Visual Area V2" (Journal of Neuroscience 30(6):2102-2114), fits spatiotemporal receptive fields (STRFs) in a wavelet basis to the responses of 46 V1 and 96 V2 neurons of awake macaques to rapid sequences of natural images, and reports that about half of the V2 neurons resemble V1 neurons while the other half have strong tuned suppression, that this is not an artifact of the model, and that suppression makes neurons more selective. The claims were written from the version of record as text, without its figures or displayed equations, so the formula of the excitation index E is inferred from a legend; the paper links no code. Every test uses the 96 V2 neurons alone, and the twelve claims that compare V1 with V2 or need V1 neurons are blocked, among them the stronger suppression in V2, the share of each area in the two clusters and the greater selectivity of suppressed neurons. The median correlation between predicted and actual responses is 0.324 against about 0.3, but the mean proportion of explainable variance is 0.164 and the median 0.122 against the paper's 0.30, so `strf-prediction-accuracy` is partial only if that number is read as a correlation; the paper's formula (David and Gallant 2005) could not be obtained. Over the 50 V2 neurons scored, no alternative model of Table 1 does better than the main one by more than 10%, and the linear model does worst. The STRFs divide into two clusters (0 of 1000 reshuffles as large) of 13 and 83 neurons against the paper's 41 and 55, but the same test calls 38 of 40 samples from a single normal distribution two clusters, and ten of the 13 neurons of cluster A have STRFs of six or fewer weights, so it may not be the paper's cluster A. Without V1, A is named by its higher E, so the stronger suppression of cluster B (median E 0.31 against 1.00) is partly built in. The V2 distribution of E is non-unimodal (p = 0.003), but not without the 12 neurons that have no suppressive weight (p = 0.907). Suppression lies mainly inside the classical receptive field in 18 of 74 neurons, where the paper has most, and the claims that cluster A is dominated by a single channel, that cluster B has more suppressive than excitatory channels (26 of 83, or 52 of 83 under the other reading) and that suppression is diverse are not reproduced. The jackknife mean of E in V2 is 0.35 to 0.41 against 0.25, outside the tolerance, which decides `jackknife-excitation-index` without V1. The example neuron of Figure 5b and the frequency pooling of Figure 10 are judged as existence only. Round 1 also found that the bimodality comes from ties at E = 1, that the rules for the existence claims are easy to meet, and that E at the peak latency was not run; in reply chance levels, simulations and the peak-latency tests were added. Round 2 found sentences the outputs did not support, among them that the difference between A and B is largely by construction, which were corrected. The author first held back the last two tenths and changed to a seeded draw after results had been seen, which the record discloses. The notebook took about 44 minutes at first and 58 in the first revision; in the second the first full reruns went over the 60-minute limit, so the Table 1 models were moved to `alternative_models.ipynb`, and the two notebooks ran in 46 and 27 minutes. That run was on another processor, where rounding changed some numbers but no outcome.

The paper's 46 V1 neurons are not in the dataset: all 326 natural image runs are from V2, and CRCNS pvc-4, to which the description points for V1 cells, holds natural image runs of 23 V1 cells at 72 Hz with no repeated 600 image set, so they are not the paper's sample (major). Of the 96 V2 neurons, 23 have no 60 Hz validation run and 23 more have some validation images shown fewer than 10 times, where the paper says all 600 were shown at least 10 times to each neuron, so prediction scores can be computed for 50 neurons at most (major). The other findings are minor. Nothing marks which of the 129 cells with natural image runs are the paper's 96, though two rules from the Methods, a new image in every 16.7 ms frame and patches of 2 to 4 CRF diameters, leave exactly 96 neurons from three animals. For 73 of the 96 the files hold responses to fewer than 8000 training images, the paper's minimum, down to 1693 for e0101. Three neurons (e0073, e0083 and r0318) were shown the same training movie in two runs, which nothing in the summaries marks, so held-out parts of the training data can share images with the rest. For 10 of the 73 neurons with a validation run, one of the 600 validation images also occurs in the training movie, where the paper says none does; leaving it out changes a neuron's correlation by 0.004 at most. One 30 Hz movie of r0336 stops at the 2 GB limit, 32 frames and part of one short of the 32800 its header states, and a run of e0119 has a CRF ratio of 0; neither is used. In the paper, the chi-square of Figure 4 has n = 139 for 142 neurons, the text gives p < 0.01 for models of which Table 1 prints one at p = 0.014, the Table 1 legend says seven other models where the rows give nine, and ten lags of 16.7 ms end at 150 ms, not at 167.8 ms. Four groups of questions are put to the paper's authors: how the fits were made (the reserved tenths, the stopping rule, one fit or a jackknife mean, the lags and the resampling of images), whether explainable variance is a squared correlation or a correlation and a mean or a median, what was reshuffled in the cluster tests and how the classes were formed, and how the measures of Figures 6f and 7, the channel counts and the diversity of suppression were computed, with the filter sizes, the logistic fit and the cells shown in Figures 5, 9 and 10.

The author's points on the protocol: it does not say how to judge a criterion that covers two areas when one is absent, and partial was used when the V2 half held, with claims that compare the areas blocked; seeds are set per claim but all claims share the same fits, so the seed of `strf-prediction-accuracy` was used; refitting every alternative model under five seeds would not fit in 60 minutes, so the two Table 1 claims rest on one draw; CRCNS has no versions, so `unversioned` was recorded and the notebook prints the MD5 checksums; `measured` cannot mark a missing value when only half the expected values can be computed, and it was left out; and adopting the best supported reading is hard to do neutrally once results are known, so each such outcome is marked `assumed` with all readings shown.

---

The paper's central finding, that tuned suppression is stronger in V2 than in V1 and sets about half of V2 neurons apart, could not be tested because the dataset has no V1 neurons. Within V2, the wavelet receptive field models predicted responses to natural images with the reported correlation of about 0.3, and the neurons split into two clusters that differ in suppression. That split is weak evidence for two distinct groups, since the same test also divides simulated single groups. Suppression did not lie mainly inside the classical receptive field, possibly because the paper leaves the stopping rule of the fits open. Whether suppression makes neurons more selective also could not be tested without V1.

## End of run

15 turns, 1 minutes, $1.31 at API prices, result: success.
