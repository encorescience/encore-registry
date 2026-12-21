# novak-2019 · author · run 46479709178

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper
```

```
<persisted-output>
Output too large (68.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a6489485-807b-4547-9980-df83016347f8/tool-results/b3ygi6ahf.txt

Preview (first 2KB):
Mon Nov 30 18:10:44 UTC 2026
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a6489485-807b-4547-9980-df83016347f8/tool-results/b3ygi6ahf.txt"
}
```

```
1	Mon Nov 30 18:10:44 UTC 2026
2	# Protocol for an attempt
3	
4	Version: `pilot-20`. Record this version in the attempt's provenance.
5	
6	This is what agents, or people, do to attempt a target and deposit the
7	result. A target is a dataset in a public archive and a paper it names. How
8	each archive's datasets are named, versioned and read is in
9	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
10	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
11	
12	An attempt has three roles, each a separate run with a separate context:
13	
14	- The **reader** reads the paper and writes the claims file: every finding,
15	  and how each is to be tested, taken from the paper. A second reader checks
16	  it against the paper. Readers never see the dataset's data.
17	- The **author** tests the claims on the dataset. It reads the paper to
18	  understand the claims, but the claims file binds it: it cannot change a
19	  claim's statement, expected values or criterion. A method detail the file
20	  lacks it takes from the paper, citing the passage, and it asks a reader
[... 1006 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper entries/fouke-2025; cat claims/novak-2019.yaml; cat papers/datasets/novak-2019.yaml; ls targets | head; grep -rl inipdmsa targets | head
```

```
<persisted-output>
Output too large (38.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a6489485-807b-4547-9980-df83016347f8/tool-results/bf2we564z.txt

Preview (first 2KB):
entries/fouke-2025:
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt

paper:
10.1371-journal.pone.0214364.txt
# Claims for Novak, Pimentel Maldonado, Novak (2019), PLoS ONE, on PhysioNet inipdmsa.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-11-30, protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record, open access, as JATS from Europe PMC (PMC6483338),
# flattened to paper/10.1371-journal.pone.0214364.txt. It holds the main text, the Methods,
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/PhysioNet/,/^## /p' docs/archives.md | head -120
```

```
## PhysioNet

- **Datasets.** A published project on PhysioNet (`physionet.org`), the MIT
  Laboratory for Computational Physiology's repository of physiological
  signals and clinical data, named by its slug:
  `https://physionet.org/content/sleep-accel/1.0.0/` is
  `PHYSIONET:sleep-accel`, in folders `physionet-sleep-accel`. Most of it is
  outside neuroscience: ECG, gait, sleep, respiration, wearables, and tables
  from clinical studies. PhysioNet also holds software, challenges and
  models, and many projects are a resource with no single paper, so the
  registry's list, `targets/physionet.json`, is built from chosen slugs by
  `tools/build_physionet_targets.py`, which reads each project's metadata
  from PhysioNet's API (`https://physionet.org/api/v1/project/published/`)
  and its files from the version's `SHA256SUMS.txt`. The API names no paper,
  and a project's page gives its papers only as prose, so give the paper's
  DOI to the builder (`<slug>=<paper DOI>`): the research paper that reports
  findings from the data, not PhysioNet's own citation (Goldberger et al.
  2000) and not only a data descriptor.
- **Open access only.** Every project has an access policy. Only `Open`
  projects are targets: anyone can read their files without an account. A
[... 48 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a6489485-807b-4547-9980-df83016347f8/tool-results/bf2we564z.txt"
}
```

```
1	entries/fouke-2025:
2	README.md
3	entry.yaml
4	omr.py
5	reproduce_fouke_2025.ipynb
6	requirements.in
7	requirements.lock.txt
8	
9	paper:
10	10.1371-journal.pone.0214364.txt
11	# Claims for Novak, Pimentel Maldonado, Novak (2019), PLoS ONE, on PhysioNet inipdmsa.
12	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
13	# 2026-11-30, protocol pilot-20 (docs/protocol.md, Reader).
14	#
15	# Text read: the version of record, open access, as JATS from Europe PMC (PMC6483338),
16	# flattened to paper/10.1371-journal.pone.0214364.txt. It holds the main text, the Methods,
17	# Table 1 and Table 2. The supplement is a CONSORT checklist (S1) and the study protocol
18	# (Protocol.docx); neither holds results, and neither was in the text read. The paper links
19	# no analysis code. The analyses were run in JMP 13 (Methods, Statistical analysis).
20	#
[... 860 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;d=json.load(open('targets/physionet.json'))
items=d if isinstance(d,list) else d.get('targets',d)
for t in (items if isinstance(items,list) else items.values()):
  if 'inipdmsa' in json.dumps(t)[:300]: print(json.dumps(t,indent=1)[:6000])
"
```

```
{
 "id": "inipdmsa",
 "name": "Safety and Preliminary Efficacy of Intranasal Insulin for Cognitive Impairment in Parkinson Disease and Multiple System Atrophy",
 "url": "https://physionet.org/content/inipdmsa/1.0/",
 "doi": "10.13026/bn1x-my19",
 "published_version": "1.0",
 "core_doi": "10.13026/2572-db54",
 "versions": [
  "1.0"
 ],
 "version_dois": [
  "10.13026/2572-db54",
  "10.13026/bn1x-my19"
 ],
 "resource_type": "Database",
 "access_policy": "Open",
 "dua": null,
 "published": "2019-04-10",
 "license": "Open Data Commons Attribution License v1.0",
 "description": "This dataset was collected as part of a study that aimed to determine the effects of intranasal insulin (INI) on cognition and motor performance in PD. The study was a proof of concept, randomized, double-blinded, placebo-controlled trial evaluating the effects of 40 international units (IU) of insulin or saline once daily for four weeks on cognitive and functional performance. Of 16 subjects enrolled, eight in the INI group and six in the placebo group completed verbal fluency (FAS), Unified Parkinson Disease Scale (UPDRS), and modified Hoehn and Yahr scale (HY, PD severity) at baseline and post-treatment and were included in the analyses.",
[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for f in Data_Dictionary.csv PD-Table1.csv PD-Table2.csv; do echo "== $f"; curl -sL https://physionet.org/files/inipdmsa/1.0/$f -o $f; sha256sum $f; cat $f; echo; done; curl -sL https://physionet.org/content/inipdmsa/1.0/ | python -c "import sys,re,html;t=sys.stdin.read();t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S);print(re.sub(r'\n\s*\n+','\n',html.unescape(re.sub('<[^>]+>','',t)))[:8000])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sL https://physionet.org/content/inipdmsa/1.0/ | python -c "import sys,re,html;t=sys.stdin.read();t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S);s=re.sub(r'\n\s*\n+','\n',html.unescape(re.sub('<[^>]+>','',t)));i=s.find('Background');print(s[i:i+9000])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
wc -c paper/*; cat paper/*.txt | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/fouke-2025; cat entry.yaml requirements.in README.md; head -c 3000 omr.py; python -c "
import json;nb=json.load(open('reproduce_fouke_2025.ipynb'))
print(nb['metadata'])
for c in nb['cells'][:12]: print('---',c['cell_type'],c['metadata'],''.join(c['source'])[:1200])
print(len(nb['cells']))
"
```

```
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_fouke_2025.ipynb
  title: Reproducing Fouke et al. (2025) from dandiset 001453
  runtime_minutes: 6
helpers:
- omr.py
related:
- id: dandi:001453/0.250518.1950
  relation: uses_data
- id: doi:10.1016/j.cub.2025.04.027
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -120 attempts/fouke-2025-01.yaml; grep -n "^  [a-z_]*:" attempts/fouke-2025-01.yaml | sort -u -k2 | head -50; ls schemas; ls questions | head -3
```

```
schema_version: 3
id: fouke-2025-01
datasets:
- archive: dandi
  id: "001453"
  version: 0.250518.1950
  doi: 10.48324/dandi.001453/0.250518.1950
  relation: primary
paper: doi:10.1016/j.cub.2025.04.027
date: 2026-10-14
entry: fouke-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code (GitHub Actions)
    model: claude-opus-5-5
    protocol: pilot-5
  runner:
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 260,320p attempts/fouke-2025-01.yaml; python -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s,indent=0)[:9000])"
```

```
- kind: metadata_error
  statement: Subject ids 0 to 11 are each used for one zebrafish and one Danionella cerebrum, so
    subject_id does not identify an animal. The archive's summary counts 25 subjects and lists
    only Danio rerio; the files hold 37 fish of two species.
- kind: metadata_error
  statement: f0_vtheta is stated in radians/s but holds the heading change per frame in radians,
    and f0_vx and f0_vy are stated in pixels/s but are per frame. In most Danionella files the sum
    of f0_vtheta over a trial does not match the change of f0_theta (median ratios 0.09 to 0.89).
- kind: other
  about: data
  statement: 18 of 25 zebrafish files and 1 of 12 Danionella files are sampled at 32 to 35 Hz,
    where the Methods state tracking at more than 150 Hz. Their timestamp intervals are regular
    (28.8 to 30.8 ms) and their trials last the protocol's 35 s, so these are the acquisition
    rates. Some measures differ with frame rate, such as the zebrafish static speed (8.31 against
    4.50 mm/s).
- kind: metadata_insufficient
  statement: No spatial scale is given; positions are in pixels. They are consistent with the 10
    pixels per mm in the paper's code, except one Danionella file (sub-5) whose positions reach
    1490 pixels against about 1120 in the others.
- kind: other
[... 508 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
p=s['properties']
print(json.dumps(p['findings'],indent=0)[:5000]); print(json.dumps(p.get('inputs'),indent=0)[:1500])"; ls questions | grep -i novak; head -40 questions/allen-2026.yaml; python tools/entry.py --help 2>&1 | head -30
```

```
{
"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).",
"type": "array",
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"kind",
"statement"
],
"properties": {
"kind": {
"enum": [
"metadata_error",
"data_missing",
"identifier_missing",
"metadata_insufficient",
"selection_undocumented",
"methods_unavailable",
"format_error",
[... 159 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l README.md docs/design.md; grep -n "^#" README.md docs/design.md | head -60; date -u
```

```
148 README.md
  286 docs/design.md
  434 total
README.md:1:# Encore Science: the registry
README.md:18:## Reading the outcomes
README.md:33:## What is here
README.md:51:## The protocol in this repository
README.md:60:## Attempts so far
README.md:63:## Agent runs
README.md:119:## Working on an entry
docs/design.md:1:# Reproduction registry: design
docs/design.md:5:## Goal
docs/design.md:24:## What the queue looks like today
docs/design.md:47:## The objects
docs/design.md:82:## Entry types and building on each other
docs/design.md:94:## Trust tiers
docs/design.md:108:## Automated gates for a deposit
docs/design.md:121:## Verification
docs/design.md:138:## Provenance
docs/design.md:145:## Feedback to data owners
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,60p README.md; sed -n 119,148p README.md; sed -n 47,135p docs/design.md
```

```
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

Agents, and people, try to reproduce the key findings of papers from the open
data in public archives, starting with the [DANDI Archive](https://dandiarchive.org), and register the result
here: the notebooks when it works, and the reason when it does not.

- **For the archive:** evidence of whether each dandiset is complete and
  accurate enough to support the findings of its paper.
- **For analysts:** working notebooks to build new analyses on.

Status: pilot. All eight pilot targets have been attempted and checked by an
independent agent.

**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.

## Reading the outcomes

An outcome says what one attempt could recover from the data in a dandiset,
[... 159 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import pandas, statsmodels, scipy, fsspec; print(pandas.__version__, statsmodels.__version__, scipy.__version__)"; python --version; cat entries/fouke-2025/requirements.lock.txt | head -5; grep -n "python" entries/fouke-2025/entry.yaml
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pandas, statsmodels, scipy, fsspec; print(pandas.__version__, statsmodels.__version__, scipy.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'pandas'
Python 3.13.18
# This file was autogenerated by uv via the following command:
#    uv pip compile --python-version 3.13 requirements.in -o requirements.lock.txt
acres==0.5.0
    # via bidsschematools
aiohappyeyeballs==2.7.1
```

**Agent calls Bash**

```bash
mkdir -p entries/novak-2019 && cd entries/novak-2019 && printf "fsspec\naiohttp\nrequests\nnumpy\npandas\nscipy\nstatsmodels\n" > requirements.in && uv venv -q $TMPDIR/venv && VIRTUAL_ENV=$TMPDIR/venv uv pip install -q -r requirements.in ipykernel nbformat nbclient 2>&1 | tail -3; $TMPDIR/venv/bin/python -c "import statsmodels;print(statsmodels.__version__)"
```

```
0.15.0
```

**Agent calls Write**

```json
{
 "file_path": "entries/novak-2019/inipd.py",
 "content": "\"\"\"Loading and tests for PhysioNet inipdmsa version 1.0, the data of Novak, Pimentel Maldonado and\nNovak (2019), PLoS ONE 14(4) e0214364, doi:10.1371/journal.pone.0214364.\n\nThe project holds two tables, one row per subject: PD-Table1.csv (group, demographics, vital signs,\nglucose, the four meter walk, MoCA, BDI, Hoehn and Yahr, verbal fluency) and PD-Table2.csv (UPDRS\nparts I to III and the bradykinesia score, baseline and post-treatment), with Data_Dictionary.csv.\nThey are read whole from https://physionet.org/files/inipdmsa/1.0/ into memory and each is checked\nagainst the SHA-256 of the version's SHA256SUMS.txt. Nothing is written to disk.\n\nPD-Table1.csv repeats column names (SBP, DBP and HR twice), and its columns fall in three blocks,\nwhich the dictionary does not describe. `TABLE1_COLUMNS` names them by position:\n\n- `pre1_*`, columns 15 to 22: SBP, DBP, HR, the walk, MoCA and glucose, after the first\n  \"Pre-Post\" column (all \"Pre\").\n- `pre2_*`, columns 23 to 38: SBP, DBP, HR, BMI, the walk with gait speed, Hoehn and Yahr (`HnH`),\n  PGI-I, BDI, MoCA and the F, A, S words and FAS total.\n- `post_*`, columns 40 to 52, after the second \"Pre-Post\" column (all \"Post\"): glucose, MoCA, the\n  walk with gait speed, Hoehn and Yahr, PGI-I, BDI and verbal fluency. There are no post-treatment\n  SBP, DBP, HR or weight.\n\nWhich pre-treatment block is the paper's baseline is not stated (an assumption, shown both ways in\nthe notebook). The paper's MSA case (Results, \"Multiple system atrophy case #1\": \"MoCA 30 vs. 27\")\nmatches `pre2_moca` (30) and not `pre1_moca` (27), and the paper's baseline SBP, DBP and HR means\n(Table 2) match `pre2_*`, so `pre2_*` is the default baseline wherever both blocks hold a measure.\n\nMissing values are written \"mv\", \"MV\", left empty, or -99 (PD-Table2.csv, subject 1); all are read\nas missing.\n\nWhere the test parameters come from:\n\n- Between-group test. The paper: \"compared between the placebo and insulin groups at baseline and\n  at the end of treatment using repeated measures MANOVA adjusted for age\" (Methods, Statistical\n  analysis). Which effect gives Table 2's single p is open; the claims file names three readings\n  (M1 to M3, its opening comment), computed in `between_group_readings`. With two time points each\n  is an exact F test of an ordinary least squares model with age as covariate: M1 the group effect\n  on the subject's mean of baseline and post-treatment (the between-subjects test of a\n  repeated-measures MANOVA), M2 the group effect on the change (the group by time test), M3 the\n  group effect on the post-treatment value. Age is age at enrolment (claims file).\n- Within-group test: paired t-test, two-sided (Methods, Statistical analysis; Table 2 footnote).\n- Baseline demographics: Kolmogorov-Smirnov and chi-squared tests (Table 1 legend), variables\n  assigned as the claims file reads them; exact and asymptotic Kolmogorov-Smirnov p, and Pearson\n  and likelihood-ratio chi-squared with and without continuity correction, are all computed.\n- Cohen's d: the three standard deviations named in the claims file (fas-effect-size).\n- Alpha 0.05 (Methods, Statistical analysis).\n\nNo random draws are made.\n\"\"\"\n\nfrom __future__ import annotations\n\nimport hashlib\nimport io\n\nimport fsspec\nimport numpy as np\nimport pandas as pd\nimport statsmodels.formula.api as smf\nfrom scipy import stats\n\nSLUG = \"inipdmsa\"\nVERSION = \"1.0\"\nDOI = \"10.13026/bn1x-my19\"\nBASE_URL = f\"https://physionet.org/files/{SLUG}/{VERSION}/\"\n\n# From https://physionet.org/files/inipdmsa/1.0/SHA256SUMS.txt (copied into the registry's target list).\nSHA256 = {\n    \"Data_Dictionary.csv\": \"da3afc1144a96218b3c6f3888eee475f4e865284587c804d7d1a77d666fa2527\",\n    \"PD-Table1.csv\": \"d10e71802d62f49cb4cc6fff6c8336376944d2b31ca97bc3bb5aac85c1a86229\",\n    \"PD-Table2.csv\": \"4c4779c98620d2fa2dace5102817041c8c9836712ce0e1eec96cf20cd4cc4329\",\n}\n\nMISSING = [\"mv\", \"MV\", \"\", \"-99\"]\n\nTABLE1_COLUMNS = [\n    \"study_no\", \"pharmacy\", \"excluded\", \"group\", \"prepost_1\", \"age\", \"gender\", \"ethnicity\", \"smoking\",\n    \"height_in\", \"weight_lb\", \"bmi\", \"disease\", \"disease_duration\",\n    \"pre1_sbp\", \"pre1_dbp\", \"pre1_hr\", \"pre1_walk_duration\", \"pre1_walk_steps\", \"pre1_stride_in\",\n    \"pre1_moca\", \"pre1_glucose\",\n    \"pre2_sbp\", \"pre2_dbp\", \"pre2_hr\", \"pre2_bmi\", \"pre2_walk_duration\", \"pre2_walk_steps\",\n    \"pre2_stride_in\", \"pre2_gait_speed\", \"pre2_hy\", \"pre2_pgi\", \"pre2_bdi\", \"pre2_moca\",\n    \"pre2_f\", \"pre2_a\", \"pre2_s\", \"pre2_fas\",\n    \"prepost_2\", \"post_glucose\", \"post_moca\", \"post_walk_duration\", \"post_walk_steps\",\n    \"post_stride_in\", \"post_gait_speed\", \"post_hy\", \"post_pgi\", \"post_bdi\",\n    \"post_f\", \"post_a\", \"post_s\", \"post_fas\",\n]\n\n# Baseline and post-treatment columns of each measure, by the default reading (pre2 as baseline).\nMEASURES = {\n    \"average stride (in)\": (\"pre2_stride_in\", \"post_stride_in\"),\n    \"walk duration (s)\": (\"pre2_walk_duration\", \"post_walk_duration\"),\n    \"gait speed (m/s)\": (\"pre2_gait_speed\", \"post_gait_speed\"),\n    \"number of steps\": (\"pre2_walk_steps\", \"post_walk_steps\"),\n    \"MoCA\": (\"pre2_moca\", \"post_moca\"),\n    \"HY\": (\"pre2_hy\", \"post_hy\"),\n    \"BDI\": (\"pre2_bdi\", \"post_bdi\"),\n    \"F words\": (\"pre2_f\", \"post_f\"),\n    \"A words\": (\"pre2_a\", \"post_a\"),\n    \"S words\": (\"pre2_s\", \"post_s\"),\n    \"FAS total\": (\"pre2_fas\", \"post_fas\"),\n    \"UPDRS I\": (\"updrs1_base\", \"updrs1_tre1\"),\n    \"UPDRS II\": (\"updrs2_base\", \"updrs2_tre1\"),\n    \"UPDRS III\": (\"updrs3_base\", \"updrs3_tre1\"),\n    \"bradykinesia\": (\"brady_base\", \"brady_tre1\"),\n    \"glucose (mg/dl)\": (\"pre1_glucose\", \"post_glucose\"),\n}\n\n\ndef read_bytes(path: str) -> tuple[bytes, str]:\n    \"\"\"Read one file of the pinned version whole, and check its SHA-256 against SHA256SUMS.txt.\"\"\"\n    with fsspec.open(BASE_URL + path, \"rb\", block_size=2**20) as f:\n        data = f.read()\n    digest = hashlib.sha256(data).hexdigest()\n    if digest != SHA256[path]:\n        raise ValueError(f\"{path}: SHA-256 {digest} differs from SHA256SUMS.txt {SHA256[path]}\")\n    return data, digest\n\n\ndef load() -> dict:\n    \"\"\"The three tables, raw, plus one analysis frame `subjects` with one row per subject.\"\"\"\n    raw = {path: read_bytes(path) for path in SHA256}\n    dictionary = pd.read_csv(io.BytesIO(raw[\"Data_Dictionary.csv\"][0]))\n    header1 = pd.read_csv(io.BytesIO(raw[\"PD-Table1.csv\"][0]), nrows=0, header=None).iloc[:0]\n    t1_header = io.BytesIO(raw[\"PD-Table1.csv\"][0]).readline().decode().strip().split(\",\")\n    t1 = pd.read_csv(io.BytesIO(raw[\"PD-Table1.csv\"][0]), header=None, skiprows=1, names=TABLE1_COLUMNS,\n                     na_values=MISSING, keep_default_na=True, dtype=str)\n    t2 = pd.read_csv(io.BytesIO(raw[\"PD-Table2.csv\"][0]), na_values=MISSING, dtype=str)\n    del header1\n    numeric1 = [c for c in TABLE1_COLUMNS if c not in\n                (\"pharmacy\", \"excluded\", \"group\", \"prepost_1\", \"ethnicity\", \"disease\", \"prepost_2\")]\n    for c in numeric1:\n        t1[c] = pd.to_numeric(t1[c])\n    for c in t2.columns:\n        if c not in (\"Group\", \"Pharmacy\", \"Disease\", \"Ethnicity\"):\n            t2[c] = pd.to_numeric(t2[c])\n    t1[\"group\"] = pd.to_numeric(t1[\"group\"])\n    t2 = t2.rename(columns={\"Study_No\": \"study_no\"})\n    subjects = t1.merge(t2[[\"study_no\"] + [c for c in t2.columns if c.startswith((\"updrs\", \"brady\"))]],\n                        on=\"study_no\", how=\"left\")\n    subjects[\"arm\"] = subjects[\"group\"].map({0: \"placebo\", 1: \"INI\"})\n    return {\"raw_sha256\": {p: d for p, (_, d) in raw.items()}, \"dictionary\": dictionary,\n            \"table1_header\": t1_header, \"table1\": t1, \"table2\": t2, \"subjects\": subjects}\n\n\ndef analysed(subjects: pd.DataFrame) -> pd.DataFrame:\n    \"\"\"The subjects with a group and no exclusion: the paper's 14 analysed (Results, Participant flow).\"\"\"\n    return subjects[subjects[\"excluded\"].isna() & subjects[\"group\"].notna()].copy()\n\n\ndef paired_t(df: pd.DataFrame, base: str, post: str) -> dict:\n    \"\"\"Two-sided paired t-test of post against base, over subjects with both values.\"\"\"\n    d = df[[base, post]].dropna()\n    t, p = stats.ttest_rel(d[post], d[base])\n    return {\"n\": len(d), \"base_mean\": d[base].mean(), \"post_mean\": d[post].mean(),\n            \"mean_change\": (d[post] - d[base]).mean(), \"t\": t, \"p\": p}\n\n\ndef _group_f(df: pd.DataFrame, y: str, covariate: bool = True) -> tuple[float, float, int]:\n    formula = f\"{y} ~ group + age\" if covariate else f\"{y} ~ group\"\n    fit = smf.ols(formula, data=df).fit()\n    test = fit.f_test(\"group = 0\")\n    return float(test.fvalue), float(test.pvalue), int(fit.nobs)\n\n\ndef between_group_readings(df: pd.DataFrame, base: str, post: str, covariate: bool = True) -> dict:\n    \"\"\"The claims file's readings of Table 2's between-group p (M1 to M3), and baseline alone (B).\n\n    M1: group effect on the mean of baseline and post-treatment, age as covariate.\n    M2: group effect on the change (post minus baseline), age as covariate (group by time).\n    M3: group effect on the post-treatment value, age as covariate.\n    B: group effect on the baseline value, age as covariate.\n    Subjects need both values for M1 and M2, and the one value for M3 and B.\n    \"\"\"\n    d = df[[\"group\", \"age\", base, post]].copy()\n    d[\"y_mean\"] = (d[base] + d[post]) / 2\n    d[\"y_change\"] = d[post] - d[base]\n    d[\"y_post\"] = d[post]\n    d[\"y_base\"] = d[base]\n    out = {}\n    for name, col in ((\"M1\", \"y_mean\"), (\"M2\", \"y_change\"), (\"M3\", \"y_post\"), (\"B\", \"y_base\")):\n        sub = d.dropna(subset=[col, \"age\"])\n        f, p, n = _group_f(sub, col, covariate)\n        out[name] = {\"F\": f, \"p\": p, \"n\": n}\n    return out\n\n\ndef cohens_d(ini: np.ndarray, placebo: np.ndarray) -> dict:\n    \"\"\"Cohen's d of INI minus placebo, with the three SDs of the claims file (fas-effect-size).\"\"\"\n    ini, placebo = np.asarray(ini, float), np.asarray(placebo, float)\n    diff = ini.mean() - placebo.mean()\n    s1, s2 = ini.std(ddof=1), placebo.std(ddof=1)\n    n1, n2 = len(ini), len(placebo)\n    pooled = np.sqrt(((n1 - 1) * s1**2 + (n2 - 1) * s2**2) / (n1 + n2 - 2))\n    return {\"a_pooled_df\": diff / pooled, \"b_mean_of_sds\": diff / ((s1 + s2) / 2), \"c_placebo_sd\": diff / s2}\n\n\ndef ks_readings(x: np.ndarray, y: np.ndarray) -> dict:\n    \"\"\"Two-sample Kolmogorov-Smirnov p, exact and asymptotic.\"\"\"\n    x, y = np.asarray(x, float), np.asarray(y, float)\n    x, y = x[~np.isnan(x)], y[~np.isnan(y)]\n    return {\"exact\": stats.ks_2samp(x, y, method=\"exact\").pvalue,\n            \"asymptotic\": stats.ks_2samp(x, y, method=\"asymp\").pvalue}\n\n\ndef chi2_readings(table: np.ndarray) -> dict:\n    \"\"\"Pearson and likelihood-ratio chi-squared p, with and without Yates continuity correction.\"\"\"\n    out = {}\n    for name, lam in ((\"pearson\", None), (\"likelihood_ratio\", \"log-likelihood\")):\n        for corr in (False, True):\n            out[f\"{name}{'_corrected' if corr else ''}\"] = stats.chi2_contingency(\n                table, correction=corr, lambda_=lam).pvalue\n    return out\n"
}
```

```
File created successfully at: entries/novak-2019/inipd.py (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/novak-2019/inipd.py",
 "old_string": "    header1 = pd.read_csv(io.BytesIO(raw[\"PD-Table1.csv\"][0]), nrows=0, header=None).iloc[:0]\n    t1_header",
 "new_string": "    t1_header"
}
```

```
The file entries/novak-2019/inipd.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/novak-2019/inipd.py",
 "old_string": "    del header1\n",
 "new_string": ""
}
```

```
The file entries/novak-2019/inipd.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Now a quick exploratory run to see the numbers.

**Agent calls Bash**

```bash
cd entries/novak-2019 && $TMPDIR/venv/bin/python -c "
import inipd, pandas as pd, numpy as np
pd.set_option('display.width',250); pd.set_option('display.max_columns',60)
d=inipd.load(); s=d['subjects']; a=inipd.analysed(s)
print(d['raw_sha256'])
print(s[['study_no','pharmacy','excluded','group','age','gender','ethnicity','disease','disease_duration']])
print(a.groupby('arm').size())
for m,(b,p) in inipd.MEASURES.items():
  g=a.groupby('arm')[[b,p]].mean().round(2)
  r=inipd.between_group_readings(a,b,p)
  ti=inipd.paired_t(a[a.arm=='INI'],b,p); tp=inipd.paired_t(a[a.arm=='placebo'],b,p)
  print(f'{m:22s}', g.loc['INI'].tolist(), g.loc['placebo'].tolist(), {k:round(v['p'],3) for k,v in r.items()}, 'pt INI',round(ti['p'],3),'pt pl',round(tp['p'],3))
"
```

```
Exit code 1
/bin/bash: line 1: cd: entries/novak-2019: No such file or directory
```

**Agent calls Bash**

```bash
$TMPDIR/venv/bin/python -c "
import inipd, pandas as pd, numpy as np
pd.set_option('display.width',250); pd.set_option('display.max_columns',60)
d=inipd.load(); s=d['subjects']; a=inipd.analysed(s)
print(d['raw_sha256'])
print(s[['study_no','pharmacy','excluded','group','age','gender','ethnicity','disease','disease_duration']])
print(a.groupby('arm').size())
for m,(b,p) in inipd.MEASURES.items():
  g=a.groupby('arm')[[b,p]].mean().round(2)
  r=inipd.between_group_readings(a,b,p)
  ti=inipd.paired_t(a[a.arm=='INI'],b,p); tp=inipd.paired_t(a[a.arm=='placebo'],b,p)
  print(f'{m:22s}', g.loc['INI'].tolist(), g.loc['placebo'].tolist(), {k:round(v['p'],3) for k,v in r.items()}, 'pt INI',round(ti['p'],3),'pt pl',round(tp['p'],3))
"
```

```
{'Data_Dictionary.csv': 'da3afc1144a96218b3c6f3888eee475f4e865284587c804d7d1a77d666fa2527', 'PD-Table1.csv': 'd10e71802d62f49cb4cc6fff6c8336376944d2b31ca97bc3bb5aac85c1a86229', 'PD-Table2.csv': '4c4779c98620d2fa2dace5102817041c8c9836712ce0e1eec96cf20cd4cc4329'}
    study_no pharmacy                 excluded  group   age  gender ethnicity disease  disease_duration
0          1      NaN  excluded/screen failure    NaN   NaN     NaN       NaN     NaN               NaN
1          2     1-PD                      NaN    0.0  79.0     1.0         w      PD               3.0
2          3     2-PD                      NaN    1.0  64.0     1.0         w      PD               9.0
3          4     3-PD                      NaN    0.0  53.0     2.0         w      PD               5.0
4          5     4-PD                      NaN    1.0  71.0     1.0         a      PD              17.0
5          6     5-PD                      NaN    0.0  56.0     2.0         w      PD               5.0
6          7     6-PD                      NaN    0.0  66.0     2.0         w      PD               7.0
7          8     7-PD                      NaN    1.0  66.0     1.0         w      PD               6.0
8          9     8-PD                      NaN    1.0  64.0     2.0         w      PD               4.0
9         10     9-PD                      NaN    0.0  56.0     1.0         w      PD               3.0
10        11    10-PD                      NaN    1.0  65.0     2.0         w      PD               4.0
11        12    11-PD                      NaN    1.0  60.0     1.0         w      PD               2.0
12        13    12-PD                      NaN    0.0  63.0     1.0         w      PD               8.0
13        14    13-PD   Excluded Adverse event    1.0   NaN     NaN       NaN     NaN               NaN
14        15    14-PD                      NaN    1.0  66.0     1.0         w      PD              10.0
15        16    1-MSA                      NaN    1.0  50.0     1.0       
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/novak-2019; $TMPDIR/venv/bin/python -c "
import inipd, pandas as pd, numpy as np
d=inipd.load(); s=d['subjects']; a=inipd.analysed(s)
for b,p in [('pre1_moca','post_moca'),('pre1_walk_duration','post_walk_duration'),('pre1_stride_in','post_stride_in'),('pre1_walk_steps','post_walk_steps')]:
  g=a.groupby('arm')[[b,p]].mean().round(2)
  r=inipd.between_group_readings(a,b,p)
  print(b, g.values.tolist(), {k:round(v['p'],3) for k,v in r.items()}, round(inipd.paired_t(a[a.arm=='INI'],b,p)['p'],3), round(inipd.paired_t(a[a.arm=='placebo'],b,p)['p'],3))
I=a[a.arm=='INI'];P=a[a.arm=='placebo']
for v in ['age','bmi','disease_duration','pre2_bmi']:
  print(v, I[v].mean(), I[v].std(), P[v].mean(), P[v].std(), inipd.ks_readings(I[v],P[v]))
for v in ['gender','ethnicity']:
  t=pd.crosstab(a.arm,a[v]); print(t); print(inipd.chi2_readings(t.values))
print(inipd.cohens_d(I.post_fas,P.post_fas))
print('pct a', 100*(I.post_fas.mean()/I.pre2_fas.mean()-1), 100*(P.post_fas.mean()/P.pre2_fas.mean()-1))
print('pct b', (100*(I.post_fas/I.pre2_fas-1)).mean(), (100*(P.post_fas/P.pre2_fas-1)).mean())
print((a.pre2_gait_speed*a.pre2_walk_duration).describe(), (a.post_gait_speed*a.post_walk_duration).describe())
print((a.pre1_stride_in*a.pre1_walk_steps).describe(),(a.pre2_stride_in*a.pre2_walk_steps).describe())
print(a[['pre1_sbp','pre2_sbp','pre1_dbp','pre2_dbp','pre1_hr','pre2_hr','arm']].groupby('arm').mean())
print(a[['pre1_glucose','post_glucose','pre1_moca','pre2_moca','post_moca']])
print(a[['bmi','pre2_bmi','weight_lb','height_in']])
"
```

```
/bin/bash: line 1: cd: entries/novak-2019: No such file or directory
pre1_moca [[27.75, 28.0], [26.67, 28.17]] {'M1': 0.414, 'M2': 0.252, 'M3': 0.948, 'B': 0.173} 0.563 0.191
pre1_walk_duration [[3.85, 4.04], [4.55, 4.58]] {'M1': 0.193, 'M2': 0.707, 'M3': 0.24, 'B': 0.103} 0.418 0.914
pre1_stride_in [[21.25, 21.5], [20.17, 19.17]] {'M1': 0.344, 'M2': 0.364, 'M3': 0.218, 'B': 0.547} 0.798 0.175
pre1_walk_steps [[7.19, 7.0], [7.33, 7.67]] {'M1': 0.52, 'M2': 0.273, 'M3': 0.305, 'B': 0.78} 0.584 0.175
age 63.25 6.158617655657106 62.166666666666664 9.579491983746669 {'exact': np.float64(0.4602064602064602), 'asymptotic': np.float64(0.5486111111111112)}
bmi 23.942857142857147 4.129914100340403 28.77 6.489730348789538 {'exact': np.float64(0.5279720279720281), 'asymptotic': np.float64(0.5814706835114998)}
disease_duration 6.75 5.092010548749033 5.166666666666667 2.041241452319315 {'exact': np.float64(0.6373626373626372), 'asymptotic': np.float64(0.6640625)}
pre2_bmi 23.942857142857147 4.129914100340403 28.77 6.489730348789538 {'exact': np.float64(0.5279720279720281), 'asymptotic': np.float64(0.5814706835114998)}
gender   1.0  2.0
arm              
INI        6    2
placebo    3    3
{'pearson': np.float64(0.3339982558219952), 'pearson_corrected': np.float64(0.687287949348002), 'likelihood_ratio': np.float64(0.33381138781118136), 'likelihood_ratio_corrected': np.float64(0.6877952411731274)}
ethnicity  a  w
arm            
INI        1  7
placebo    0  6
{'pearson': np.float64(0.36880340134896006), 'pearson_corrected': np.float64(1.0), 'likelihood_ratio': np.float64(0.27804938814825475), 'likelihood_ratio_corrected': np.float64(1.0)}
{'a_pooled_df': np.float64(1.3063266579642159), 'b_mean_of_sds': np.float64(1.3245966883949982), 'c_placebo_sd': np.float64(1.4240835482774123)}
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; $TMPDIR/venv/bin/python -c "
import inipd, pandas as pd, numpy as np
d=inipd.load(); a=inipd.analysed(d['subjects'])
I=a[a.arm=='INI'];P=a[a.arm=='placebo']
from scipy import stats
print(stats.ttest_ind(I.pre2_fas,P.pre2_fas), stats.ttest_ind(I.pre2_fas,P.pre2_fas,equal_var=False))
print(inipd.between_group_readings(a,'pre2_fas','post_fas',covariate=False))
print((4/a.pre2_walk_duration).groupby(a.arm).mean())
print(d['table2'].head(3)); print(d['table1'].iloc[13])
"
```

```
Mon Nov 30 18:14:56 UTC 2026
TtestResult(statistic=np.float64(2.352119795517977), pvalue=np.float64(0.03657150628518474), df=np.float64(12.0)) TtestResult(statistic=np.float64(2.6292174781236874), pvalue=np.float64(0.025801398278550176), df=np.float64(9.700378426987333))
{'M1': {'F': 7.355768756068259, 'p': 0.01888005356971179, 'n': 14}, 'M2': {'F': 1.4088016249153688, 'p': 0.25822155329681523, 'n': 14}, 'M3': {'F': 5.8508205850558515, 'p': 0.032385555063756316, 'n': 14}, 'B': {'F': 5.532467532467533, 'p': 0.036571506285184616, 'n': 14}}
arm
INI        1.108806
placebo    0.924932
Name: pre2_walk_duration, dtype: float64
   study_no     Group Pharmacy  ...  updrs3_tre1  brady_base  brady_tre1
0         1  excluded      NaN  ...          NaN         NaN         NaN
1         2         0     1-PD  ...         24.0        13.5        11.0
2         3         1     2-PD  ...         23.0         5.0         5.0

[3 rows x 16 columns]
study_no                                  14
pharmacy                               13-PD
excluded              Excluded Adverse event
group                                    1.0
prepost_1                                Pre
age                                      NaN
gender                                   NaN
[... 46 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude/build_nb.py",
 "content": "import nbformat as nbf\n\ncells = []\n\n\ndef md(src):\n    cells.append(nbf.v4.new_markdown_cell(src.strip(\"\\n\")))\n\n\ndef code(src, tags=None):\n    c = nbf.v4.new_code_cell(src.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\nmd(\"\"\"\n# Reproducing Novak, Pimentel Maldonado and Novak (2019) from PhysioNet inipdmsa 1.0\n\n**Paper.** Novak P, Pimentel Maldonado DA, Novak V (2019). Safety and preliminary efficacy of\nintranasal insulin for cognitive impairment in Parkinson disease and multiple system atrophy: A\ndouble-blinded placebo-controlled pilot study. *PLoS ONE* 14(4): e0214364.\n[doi:10.1371/journal.pone.0214364](https://doi.org/10.1371/journal.pone.0214364). The claims file\n(`claims/novak-2019.yaml`) was written from the version of record, open access (PMC6483338), with\nTable 1 and Table 2; the supplement holds the CONSORT checklist and the study protocol, no results.\nThe paper links no analysis code (JMP 13).\n\n**Dataset.** [PhysioNet inipdmsa](https://physionet.org/content/inipdmsa/1.0/), version 1.0,\n[doi:10.13026/bn1x-my19](https://doi.org/10.13026/bn1x-my19), open access. Version 1.0 is pinned\nbecause it is the only published version, and the one the paper's data statement points to\n(`alpha.physionet.org/content/inipdmsa/1/`). The files are read whole from\n`https://physionet.org/files/inipdmsa/1.0/` into memory and checked against the version's\n`SHA256SUMS.txt`:\n\n| File | SHA-256 |\n|---|---|\n| PD-Table1.csv | d10e71802d62f49cb4cc6fff6c8336376944d2b31ca97bc3bb5aac85c1a86229 |\n| PD-Table2.csv | 4c4779c98620d2fa2dace5102817041c8c9836712ce0e1eec96cf20cd4cc4329 |\n| Data_Dictionary.csv | da3afc1144a96218b3c6f3888eee475f4e865284587c804d7d1a77d666fa2527 |\n\nThe other files of the version are the licence and the PDFs of 15 cited papers, which hold no data.\n\n**What the dataset holds.** One row per subject (16: one screen failure, nine randomized to\ninsulin with one excluded for an adverse event, six to placebo): group, demographics, vital signs\nand glucose, the four meter walk, MoCA, BDI, Hoehn and Yahr, verbal fluency (PD-Table1.csv), and\nUPDRS parts I to III and the bradykinesia score (PD-Table2.csv), at baseline and after treatment.\nIt holds no medications, no levodopa equivalent dose, no adverse event records, and no\npost-treatment heart rate, blood pressure or weight.\n\n**Claims.** No claim uses random draws, so no seed is used.\n\n| Claim | Tested or blocked |\n|---|---|\n| participant-flow | tested |\n| medications | blocked, data_missing (no medications in the dataset) |\n| table1-demographics | tested (levodopa equivalent dose not in the dataset) |\n| table1-groups-similar | tested (levodopa equivalent dose not in the dataset) |\n| baseline-outcomes-similar | tested |\n| fas-total-ini-better-than-placebo | tested |\n| fas-percent-change | tested |\n| fas-letters | tested |\n| fas-within-group-unchanged | tested |\n| fas-effect-size | tested |\n| fas-within-normal-range | tested |\n| hy-decreased-ini | tested |\n| hy-placebo-unchanged | tested |\n| hy-between-groups-no-difference | tested |\n| updrs3-decreased-ini | tested |\n| updrs3-placebo-unchanged | tested |\n| updrs1-trend-ini | tested |\n| bradykinesia-trend-ini | tested |\n| updrs-between-groups-no-difference | tested |\n| moca-bdi-no-difference | tested |\n| gait-unchanged | tested |\n| vitals-unchanged | blocked, data_missing (no post-treatment heart rate or blood pressure); glucose shown |\n| msa-case-stable | tested |\n| safety-no-hypoglycemia | blocked, data_missing (no adverse event records); glucose shown |\n\"\"\")\n\ncode(\"\"\"\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\n\nimport inipd\n\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 60)\npd.set_option(\"display.max_rows\", 100)\n\ndata = inipd.load()\nsubjects = data[\"subjects\"]\nan = inipd.analysed(subjects)\nini, pla = an[an.arm == \"INI\"], an[an.arm == \"placebo\"]\nprint(f\"PhysioNet {inipd.SLUG} version {inipd.VERSION} (doi:{inipd.DOI}); files read and SHA-256 checked:\")\nfor path, digest in data[\"raw_sha256\"].items():\n    print(f\"  {path}: {digest}\")\n\n\ndef within(value, expected, tol):\n    return \"within\" if abs(value - expected) <= tol + 1e-9 else \"OUTSIDE\"\n\n\ndef show_means(rows):\n    \\\"\\\"\\\"rows: (label, measured, expected, tolerance); prints each against its tolerance.\\\"\\\"\\\"\n    out = pd.DataFrame(rows, columns=[\"quantity\", \"measured\", \"paper\", \"tolerance\"])\n    out[\"verdict\"] = [within(m, e, t) for _, m, e, t in rows]\n    print(out.round(3).to_string(index=False))\n    return out\n\"\"\")\n\nmd(\"\"\"\n## Data check\n\nEach check of the description against the values is stated under its output. The dataset holds\ntables of scores, with no time series, so there is no clock to compare between streams.\n\"\"\")\n\ncode(\"\"\"\nprint(\"Data_Dictionary.csv:\")\nprint(data[\"dictionary\"].to_string(index=False))\nprint(\"\\\\nPD-Table1.csv header, by position, with the name used here:\")\nfor i, (orig, name) in enumerate(zip(data[\"table1_header\"], inipd.TABLE1_COLUMNS), start=1):\n    print(f\"  {i:2d} {orig!r:24s} -> {name}\")\nprint(\"\\\\nPD-Table2.csv columns:\", list(data[\"table2\"].columns))\n\"\"\", [\"sanity\"])\n\nmd(\"\"\"\nThe dictionary describes 25 of the 52 columns of PD-Table1.csv. It does not describe `Pharmacy`,\n`excluded`, `Pre-Post`, `HnH` (read here as the modified Hoehn and Yahr score, the only column that\ncan be), `PGI-I` (not mentioned in the paper), or the suffixes \" 2\" and \" 3\", and SBP, DBP and HR\nappear twice under the same names. The order of the columns puts them in three blocks: `pre1_*`\n(columns 15 to 22) and `pre2_*` (23 to 38) before the second `Pre-Post` column, and `post_*` after\nit (its value is \"Post\" in every row). PD-Table2.csv has no dictionary entry; the project page says\n`updrsN_base` and `updrsN_tre1` are pre- and post-treatment.\n\"\"\")\n\ncode(\"\"\"\nprint(\"Rows per group and exclusion label (group: 0 placebo, 1 insulin, by the dictionary):\")\nprint(subjects.groupby([subjects.group.fillna(-1).astype(int), subjects.excluded.fillna(\"-\")]).size().to_string())\nprint(\"\\\\nAnalysed subjects (no exclusion label) per group and disease:\")\nprint(pd.crosstab(an.arm, an.disease).to_string())\nprint(\"\\\\nPrePost labels:\", subjects.prepost_1.value_counts(dropna=False).to_dict(), subjects.prepost_2.value_counts(dropna=False).to_dict())\nused = [\"age\", \"gender\", \"bmi\", \"disease_duration\", \"weight_lb\", \"height_in\",\n        \"pre1_sbp\", \"pre1_dbp\", \"pre1_hr\", \"pre1_walk_duration\", \"pre1_walk_steps\", \"pre1_stride_in\", \"pre1_moca\", \"pre1_glucose\",\n        \"pre2_sbp\", \"pre2_dbp\", \"pre2_hr\", \"pre2_walk_duration\", \"pre2_walk_steps\", \"pre2_stride_in\", \"pre2_gait_speed\",\n        \"pre2_hy\", \"pre2_bdi\", \"pre2_moca\", \"pre2_f\", \"pre2_a\", \"pre2_s\", \"pre2_fas\",\n        \"post_glucose\", \"post_moca\", \"post_walk_duration\", \"post_walk_steps\", \"post_stride_in\", \"post_gait_speed\",\n        \"post_hy\", \"post_bdi\", \"post_f\", \"post_a\", \"post_s\", \"post_fas\",\n        \"updrs1_base\", \"updrs1_tre1\", \"updrs2_base\", \"updrs2_tre1\", \"updrs3_base\", \"updrs3_tre1\", \"brady_base\", \"brady_tre1\"]\nprint(\"\\\\nRange of every variable used, over the 14 analysed subjects (n is the count of values present):\")\ndesc = an[used].agg([\"count\", \"min\", \"median\", \"max\"]).T\ndesc.columns = [\"n\", \"min\", \"median\", \"max\"]\nprint(desc.round(3).to_string())\n\"\"\", [\"sanity\"])\n\nmd(\"\"\"\nThe dataset holds the 16 subjects who consented: one screen failure with no data and no group,\nnine with group 1 (one of them labelled \"Excluded Adverse event\", with no data), and six with\ngroup 0. Fourteen are analysed, 8 insulin (INI) and 6 placebo, as in the paper; one INI subject has\nMSA. Ranges fit the scales: MoCA 23 to 30 of 30, BDI 0 to 26, Hoehn and Yahr 1 to 4 in half steps,\nFAS 20 to 49 words, glucose 63 to 112 mg/dL, walk durations 2.75 to 6.16 s, and UPDRS values\nwithin their scale ranges. Weight is in pounds and height in inches, as the dictionary says: BMI\nrecomputed as 703 weight / height squared matches the BMI column (next cell). Missing values are\ncoded four ways (\"mv\", \"MV\", empty, -99), which the dictionary does not explain (cell\n`finding-missing-codes`).\n\"\"\")\n\ncode(\"\"\"\nbmi_check = 703 * an.weight_lb / an.height_in**2\nprint(\"BMI recomputed from weight (lb) and height (in), largest absolute difference:\",\n      round(float((bmi_check - an.bmi).abs().max()), 2))\nprint(\"bmi and pre2_bmi identical where present:\", bool((an.bmi == an.pre2_bmi)[an.bmi.notna()].all()))\nt2 = data[\"table2\"].set_index(\"study_no\")\ns1 = subjects.set_index(\"study_no\")\nboth = s1.index[s1.group.notna() & s1.excluded.isna()]\nagree = {\n    \"group\": (s1.loc[both, \"group\"].astype(int).astype(str) == t2.loc[both, \"Group\"]).all(),\n    \"age\": (s1.loc[both, \"age\"] == t2.loc[both, \"Age\"]).all(),\n    \"gender\": (s1.loc[both, \"gender\"] == t2.loc[both, \"Gender\"]).all(),\n    \"ethnicity\": (s1.loc[both, \"ethnicity\"] == t2.loc[both, \"Ethnicity\"]).all(),\n    \"disease\": (s1.loc[both, \"disease\"] == t2.loc[both, \"Disease\"]).all(),\n    \"disease duration\": (s1.loc[both, \"disease_duration\"] == t2.loc[both, \"Disease_Dur\"]).all(),\n    \"pharmacy code\": (s1.loc[both, \"pharmacy\"] == t2.loc[both, \"Pharmacy\"]).all(),\n}\nprint(\"PD-Table1.csv and PD-Table2.csv agree for the 14 analysed subjects on:\", {k: bool(v) for k, v in agree.items()})\nprint(\"Table2 rows labelled excluded:\", t2.index[t2.Group == \"excluded\"].tolist())\n# Recordings deposited twice: identical rows of values between subjects.\nvals = an[[c for c in used if c not in (\"age\", \"gender\")]].round(4).astype(str).agg(\"|\".join, axis=1)\nprint(\"Subjects with an identical row of values:\", int(vals.duplicated(keep=False).sum()))\nupdrs = an[[c for c in used if c.startswith((\"updrs\", \"brady\"))]].round(4).astype(str).agg(\"|\".join, axis=1)\nprint(\"Subjects with identical UPDRS rows:\", int(updrs.duplicated(keep=False).sum()))\n\"\"\", [\"sanity\"])\n\nmd(\"\"\"\nThe two tables agree on group, age, sex, ethnicity, disease, disease duration and the pharmacy code\nfor all 14 analysed subjects, and no two subjects share a row of values, so no subject was\ndeposited twice. The pharmacy codes (1-PD to 14-PD and 1-MSA) number the PD subjects in order of\nstudy number.\n\"\"\")\n\ncode(\"\"\"\n# Which pre-treatment block is the baseline: the paper's Table 2 baseline means of SBP, DBP and HR\n# (INI 117.7, 71.6, 68.6; placebo 130.8, 79.2, 74.2) and its MSA case (MoCA 30 at baseline).\nblock = pd.DataFrame({\n    \"INI pre1\": ini[[\"pre1_sbp\", \"pre1_dbp\", \"pre1_hr\"]].mean().values,\n    \"INI pre2\": ini[[\"pre2_sbp\", \"pre2_dbp\", \"pre2_hr\"]].mean().values,\n    \"INI paper\": [117.7, 71.6, 68.6],\n    \"placebo pre1\": pla[[\"pre1_sbp\", \"pre1_dbp\", \"pre1_hr\"]].mean().values,\n    \"placebo pre2\": pla[[\"pre2_sbp\", \"pre2_dbp\", \"pre2_hr\"]].mean().values,\n    \"placebo paper\": [130.8, 79.2, 74.2],\n}, index=[\"SBP\", \"DBP\", \"HR\"])\nprint(block.round(1).to_string())\nfor v in (\"sbp\", \"dbp\", \"hr\", \"walk_duration\", \"walk_steps\", \"stride_in\", \"moca\"):\n    same = (an[f\"pre1_{v}\"] == an[f\"pre2_{v}\"]).sum()\n    print(f\"pre1_{v} equals pre2_{v} in {same} of {an[[f'pre1_{v}', f'pre2_{v}']].dropna().shape[0]} subjects\")\nmsa = an[an.disease == \"MSA\"].iloc[0]\nprint(\"MSA subject MoCA: pre1\", msa.pre1_moca, \"pre2\", msa.pre2_moca, \"post\", msa.post_moca, \"(paper: 30 vs. 27)\")\nprint(\"Post-treatment columns:\", [c for c in inipd.TABLE1_COLUMNS if c.startswith(\"post_\")])\n\"\"\", [\"finding-baseline-blocks\"])\n\nmd(\"\"\"\nOf the two pre-treatment blocks, the second (`pre2_*`) gives the paper's baseline SBP, DBP and HR\nmeans to the decimal in both groups, and its MoCA gives the MSA case's baseline of 30 (the first\nblock gives 27). The first block differs from the second in some subjects for every measure it\nshares, and is likely the screening visit (Methods, Protocol), but nothing in the files says so.\n`pre2_*` is used as the baseline below, and the first block is shown as a variant where a claim\nuses a measure it holds. There is no post-treatment SBP, DBP, HR or weight: the post block holds\nglucose, MoCA, the walk, HY, PGI-I, BDI and verbal fluency only. The paper's Table 2 reports\npost-treatment heart rate, blood pressure and weight, so these are missing from the dataset.\n\"\"\")\n\ncode(\"\"\"\nprint(\"Gait speed x walk duration (m), baseline and post:\",\n      sorted(set((an.pre2_gait_speed * an.pre2_walk_duration).round(6).dropna())),\n      sorted(set((an.post_gait_speed * an.post_walk_duration).round(6).dropna())))\nprint(\"Stride (in) x number of steps, baseline: median\", (an.pre2_stride_in * an.pre2_walk_steps).median(),\n      \"range\", (an.pre2_stride_in * an.pre2_walk_steps).min(), \"to\", (an.pre2_stride_in * an.pre2_walk_steps).max())\nprint(\"Four meters in inches:\", round(4 / 0.0254, 1), \"; 144 in in meters:\", round(144 * 0.0254, 3))\n\"\"\", [\"finding-walk-distance\"])\n\nmd(\"\"\"\nEvery gait speed in the dataset is 5 m divided by the walk duration, and every average stride is\nabout 144 inches (3.66 m, 12 feet) divided by the number of steps. The paper and the project page\ndescribe a four meter walk, and stride as \"the walked distance by the recorded number of steps\".\nNeither column uses 4 m (157.5 in), and the two use different distances. The paper's Table 2 gait\nspeeds (1.4 m/s at 3.8 s) are those of the 5 m column.\n\"\"\")\n\ncode(\"\"\"\nraw1 = pd.read_csv(__import__(\"io\").BytesIO(inipd.read_bytes(\"PD-Table1.csv\")[0]), header=None, skiprows=1, dtype=str,\n                   keep_default_na=False)\ntokens = pd.Series(raw1.values.ravel())\nprint(\"Non-numeric tokens in PD-Table1.csv:\", tokens[~tokens.str.match(r\"^-?[0-9.]+$\")].value_counts().to_dict())\nprint(\"PD-Table2.csv, subject 1, updrs1_base:\", data[\"table2\"].set_index(\"study_no\").loc[1, \"updrs1_base\"], \"(raw value -99, read as missing)\")\n\"\"\", [\"finding-missing-codes\"])\n\ncode(\"\"\"\nprint(\"MSA subject: study_no\", int(msa.study_no), \"group\", int(msa.group), \"age\", msa.age, \"gender code\", msa.gender,\n      \"(dictionary: 1=Man, 2=Woman); paper: '50 years old, F'\")\nprint(\"Women per group in the data (gender code 2):\", an[an.gender == 2].groupby(\"arm\").size().to_dict(),\n      \"; paper Table 1: INI 2, placebo 3\")\n\"\"\", [\"finding-msa-sex\"])\n\nmd(\"\"\"\nThe MSA subject is coded as a man; the paper's case report says female. The paper's Table 1 (two\nwomen in the INI group) agrees with the codes as they are: if the MSA subject were a woman the INI\ngroup would have three.\n\"\"\")\n\n# ---- claims ----\nmd(\"\"\"\n## participant-flow\n\n> Of 21 patients contacted, 16 consented, 15 were randomized (9 to INI, 6 to placebo), one INI\n> subject was excluded for an unrelated adverse event, and 14 completed the study and were\n> analysed.\n\"\"\")\ncode(\"\"\"\nrandomized = subjects[subjects.group.notna()]\ncounts = {\"rows (consented)\": len(subjects), \"screen failures\": int(subjects.excluded.eq(\"excluded/screen failure\").sum()),\n          \"randomized to INI\": int((randomized.group == 1).sum()), \"randomized to placebo\": int((randomized.group == 0).sum()),\n          \"excluded after randomization\": randomized.excluded.notna().sum(), \"analysed\": len(an)}\nprint(counts)\nshow_means([(\"subjects randomized to INI\", counts[\"randomized to INI\"], 9, 0),\n            (\"subjects randomized to placebo\", counts[\"randomized to placebo\"], 6, 0),\n            (\"subjects analysed\", counts[\"analysed\"], 14, 0)])\nprint(\"Excluded randomized subject:\", randomized[randomized.excluded.notna()][[\"study_no\", \"group\", \"excluded\"]].to_dict(\"records\"))\n\"\"\", [\"claim:participant-flow\"])\nmd(\"\"\"\n**Result: reproduced.** The dataset holds 16 rows: 9 subjects with the insulin code and 6 with\nplacebo, one INI subject labelled \"Excluded Adverse event\", one screen failure without a group, and\n14 analysed. The 21 contacted cannot be counted from the dataset; the 16 rows match the 16 who\nconsented.\n\"\"\")\n\nmd(\"\"\"\n## table1-demographics\n\n> Table 1 gives the analysed groups' demographics; INI (n = 8) and placebo (n = 6) were aged 63.3\n> and 62.2 years, 6/2 and 3/3 men/women, 7/1 and 6/0 white/African American, with BMI 23.9 and\n> 28.8, disease duration 6.8 and 4.6 years, and levodopa equivalent dose 733.8 and 778.2.\n\"\"\")\ncode(\"\"\"\ndef n_where(df, col, val):\n    return int((df[col] == val).sum())\n\nrows = [(\"INI age, mean\", ini.age.mean(), 63.3, 6.33), (\"placebo age, mean\", pla.age.mean(), 62.2, 6.22),\n        (\"INI men\", n_where(ini, \"gender\", 1), 6, 0), (\"INI women\", n_where(ini, \"gender\", 2), 2, 0),\n        (\"placebo men\", n_where(pla, \"gender\", 1), 3, 0), (\"placebo women\", n_where(pla, \"gender\", 2), 3, 0),\n        (\"INI white\", n_where(ini, \"ethnicity\", \"w\"), 7, 0), (\"INI African American\", n_where(ini, \"ethnicity\", \"a\"), 1, 0),\n        (\"placebo white\", n_where(pla, \"ethnicity\", \"w\"), 6, 0), (\"placebo African American\", n_where(pla, \"ethnicity\", \"a\"), 0, 0),\n        (\"INI BMI, mean\", ini.bmi.mean(), 23.9, 2.39), (\"placebo BMI, mean\", pla.bmi.mean(), 28.8, 2.88),\n        (\"INI disease duration, mean\", ini.disease_duration.mean(), 6.8, 0.68),\n        (\"placebo disease duration, mean\", pla.disease_duration.mean(), 4.6, 0.46)]\nt1 = show_means(rows)\nprint(\"\\\\nSDs beside the paper's (not judged): age\", round(ini.age.std(), 1), round(pla.age.std(), 1), \"(6.2, 9.6); BMI\",\n      round(ini.bmi.std(), 1), round(pla.bmi.std(), 1), \"(4.1, 6.5); disease duration\",\n      round(ini.disease_duration.std(), 1), round(pla.disease_duration.std(), 1), \"(5.1, 1.7)\")\nprint(\"BMI values present: INI\", ini.bmi.notna().sum(), \"of 8, placebo\", pla.bmi.notna().sum(), \"of 6\")\nprint(\"Placebo disease durations:\", sorted(pla.disease_duration.tolist()))\nprint(\"Levodopa equivalent dose: no column in the dataset.\")\nprint(\"Values within tolerance:\", int((t1.verdict == \"within\").sum()), \"of\", len(t1))\n\"\"\", [\"claim:table1-demographics\"])\nmd(\"\"\"\n**Result: partially reproduced.** 13 of the 14 values the dataset holds match: ages, sex and race\ncounts, BMI and the INI disease duration. The placebo disease duration is 5.17 years (values 3, 3,\n5, 5, 7, 8; SD 2.0) against the paper's 4.6 (SD 1.7), outside the tolerance of 0.46. BMI is\nmissing for the MSA subject, so the INI BMI mean is over 7. The levodopa equivalent dose is not in\nthe dataset and is untestable.\n\"\"\")\n\nmd(\"\"\"\n## table1-groups-similar\n\n> The INI and placebo groups did not differ in age, sex, race, BMI, disease duration or levodopa\n> equivalent dose.\n\"\"\")\ncode(\"\"\"\nrows = []\nfor v, label, paper_p in ((\"age\", \"age\", 0.59), (\"bmi\", \"BMI\", 0.67), (\"disease_duration\", \"disease duration\", 0.72)):\n    r = inipd.ks_readings(ini[v], pla[v])\n    rows.append({\"variable\": label, \"test\": \"Kolmogorov-Smirnov\", **{f\"p {k}\": v_ for k, v_ in r.items()}, \"paper p\": paper_p})\nfor v, label, paper_p in ((\"gender\", \"sex\", 0.33), (\"ethnicity\", \"race\", 0.27)):\n    table = pd.crosstab(an.arm, an[v]).values\n    r = inipd.chi2_readings(table)\n    rows.append({\"variable\": label, \"test\": \"chi-squared\", **{f\"p {k}\": v_ for k, v_ in r.items()}, \"paper p\": paper_p})\nres = pd.DataFrame(rows)\nprint(res.round(3).to_string(index=False))\npcols = [c for c in res.columns if c.startswith(\"p \")]\nprint(\"\\\\nSmallest p over every reading:\", round(float(res[pcols].min().min()), 3))\nprint(\"Levodopa equivalent dose: not in the dataset, untested (paper p 0.36).\")\n\"\"\", [\"claim:table1-groups-similar\"])\nmd(\"\"\"\n**Result: reproduced.** No test gives p < 0.05 under any reading (smallest p 0.278). The\nuncorrected Pearson chi-squared gives the paper's sex p (0.334 against 0.33) and the\nlikelihood-ratio chi-squared its race p (0.278 against 0.27); the Kolmogorov-Smirnov p values\n(0.46 to 0.66) are a little below the printed ones (0.59 to 0.72). The levodopa equivalent dose is\nnot in the dataset and was not tested.\n\"\"\")\n\nmd(\"\"\"\n## Between-group tests: the readings of Table 2's p\n\nTable 2 prints one between-group p per measure, from a \"repeated measures MANOVA adjusted for age\"\n(Methods, Statistical analysis; Table 2 footnote). The claims file names three readings: M1, the\ngroup effect over both visits (the between-subjects test); M2, the group by time interaction; M3,\nthe group effect on post-treatment values; all with age as covariate. The next cell computes them\nfor every measure of Table 2, with the paired t-tests, beside the printed p values. It is shown\nonce here, and each claim below uses it.\n\"\"\")\ncode(\"\"\"\npaper_between = {\"average stride (in)\": 0.19, \"walk duration (s)\": 0.20, \"gait speed (m/s)\": 0.12, \"number of steps\": 0.52,\n                 \"MoCA\": 0.15, \"HY\": 0.91, \"BDI\": 0.20, \"F words\": 0.09, \"A words\": 0.08, \"S words\": 0.02, \"FAS total\": 0.02,\n                 \"UPDRS I\": 0.18, \"UPDRS II\": 0.89, \"UPDRS III\": 0.84, \"bradykinesia\": 0.76, \"glucose (mg/dl)\": 0.80}\npaper_within = {\"average stride (in)\": (0.89, 0.18), \"walk duration (s)\": (0.57, 0.16), \"gait speed (m/s)\": (0.61, 0.21),\n                \"number of steps\": (1.0, 0.17), \"MoCA\": (0.17, 0.31), \"HY\": (0.04, 1.0), \"BDI\": (0.75, 0.72),\n                \"F words\": (0.57, 0.58), \"A words\": (0.59, 0.16), \"S words\": (0.29, 0.53), \"FAS total\": (0.37, 0.49),\n                \"UPDRS I\": (0.07, 1.0), \"UPDRS II\": (0.64, 0.18), \"UPDRS III\": (0.02, 0.27), \"bradykinesia\": (0.08, 0.82),\n                \"glucose (mg/dl)\": (0.06, 0.45)}\nrows, readings = [], {}\nfor m, (b, p) in inipd.MEASURES.items():\n    r = inipd.between_group_readings(an, b, p)\n    readings[m] = r\n    ti, tp = inipd.paired_t(ini, b, p), inipd.paired_t(pla, b, p)\n    rows.append({\"measure\": m, \"INI base\": ti[\"base_mean\"], \"INI post\": ti[\"post_mean\"], \"pla base\": tp[\"base_mean\"],\n                 \"pla post\": tp[\"post_mean\"], \"M1 p\": r[\"M1\"][\"p\"], \"M2 p\": r[\"M2\"][\"p\"], \"M3 p\": r[\"M3\"][\"p\"],\n                 \"baseline p\": r[\"B\"][\"p\"], \"paper between p\": paper_between[m],\n                 \"paired p INI\": ti[\"p\"], \"paper INI\": paper_within[m][0], \"paired p pla\": tp[\"p\"], \"paper pla\": paper_within[m][1],\n                 \"n INI\": ti[\"n\"], \"n pla\": tp[\"n\"]})\ntable2 = pd.DataFrame(rows).set_index(\"measure\")\nprint(table2.round(3).to_string())\nfor name in (\"M1\", \"M2\", \"M3\"):\n    diff = (table2[f\"{name} p\"] - table2[\"paper between p\"]).abs()\n    print(f\"{name}: within 0.01 of the printed p for {int((diff <= 0.01).sum())} of 16 measures; \"\n          f\"within 0.05 for {int((diff <= 0.05).sum())}\")\nd_in = (table2[\"paired p INI\"] - table2[\"paper INI\"]).abs()\nd_pl = (table2[\"paired p pla\"] - table2[\"paper pla\"]).abs()\nprint(f\"Paired t-tests within 0.01 of the printed p: INI {int((d_in <= 0.01).sum())} of 16, placebo {int((d_pl <= 0.01).sum())} of 16\")\n\"\"\", [\"claim:fas-total-ini-better-than-placebo\", \"claim:fas-letters\", \"claim:hy-between-groups-no-difference\",\n      \"claim:updrs-between-groups-no-difference\", \"claim:moca-bdi-no-difference\", \"claim:baseline-outcomes-similar\"])\nmd(\"\"\"\nM1 gives the printed between-group p within 0.01 for most measures (FAS total 0.021, S 0.025, F\n0.090, A 0.083, BDI 0.200, UPDRS I 0.183, II 0.890, III 0.840, bradykinesia 0.755, glucose 0.805),\nwhile M2 and M3 match few. M1 is the test the Methods' wording names: a comparison of the groups\n\"at baseline and at the end of treatment\" by a repeated-measures MANOVA is its between-subjects\ntest. The claims below adopt M1 as an assumption where the readings disagree, and show all three.\nThe paired t-tests match the printed p within 0.01 for most measures in the INI group; in the\nplacebo group several differ (UPDRS I 0.844 against 1.0, UPDRS II 0.082 against 0.18, UPDRS III\n0.824 against 0.27), though the placebo means match Table 2.\n\"\"\")\ncode(\"\"\"\n# The baseline block chosen matters only for measures the first block also holds; M1 with pre1 as baseline.\nalt = []\nfor m, b1 in ((\"MoCA\", \"pre1_moca\"), (\"walk duration (s)\", \"pre1_walk_duration\"), (\"average stride (in)\", \"pre1_stride_in\"),\n              (\"number of steps\", \"pre1_walk_steps\")):\n    post = inipd.MEASURES[m][1]\n    r = inipd.between_group_readings(an, b1, post)\n    alt.append({\"measure\": m, \"INI base (pre1)\": ini[b1].mean(), \"pla base (pre1)\": pla[b1].mean(),\n                \"M1 p\": r[\"M1\"][\"p\"], \"M2 p\": r[\"M2\"][\"p\"], \"M3 p\": r[\"M3\"][\"p\"], \"baseline p\": r[\"B\"][\"p\"],\n                \"paired p INI\": inipd.paired_t(ini, b1, post)[\"p\"], \"paired p pla\": inipd.paired_t(pla, b1, post)[\"p\"]})\nprint(pd.DataFrame(alt).round(3).to_string(index=False))\n\"\"\", [\"claim:moca-bdi-no-difference\", \"claim:gait-unchanged\"])\n\nmd(\"\"\"\n## baseline-outcomes-similar\n\n> At baseline the groups had similar PD severity and neuropsychological results (MoCA, HY, BDI and\n> FAS).\n\"\"\")\ncode(\"\"\"\nm4 = [\"MoCA\", \"HY\", \"BDI\", \"FAS total\"]\nshow_means([(\"MoCA baseline, INI mean\", table2.loc[\"MoCA\", \"INI base\"], 28.7, 2.87),\n            (\"MoCA baseline, placebo mean\", table2.loc[\"MoCA\", \"pla base\"], 26.8, 2.68),\n            (\"HY baseline, INI mean\", table2.loc[\"HY\", \"INI base\"], 2.6, 0.26),\n            (\"HY baseline, placebo mean\", table2.loc[\"HY\", \"pla base\"], 2.4, 0.24),\n            (\"BDI baseline, INI mean\", table2.loc[\"BDI\", \"INI base\"], 7.8, 0.78),\n            (\"BDI baseline, placebo mean\", table2.loc[\"BDI\", \"pla base\"], 13.5, 1.35),\n            (\"FAS total baseline, INI mean\", table2.loc[\"FAS total\", \"INI base\"], 38.8, 3.88),\n            (\"FAS total baseline, placebo mean\", table2.loc[\"FAS total\", \"pla base\"], 32.8, 3.28)])\nprint(\"\\\\nReading (a), Table 2's p under M1 to M3, and reading (b), baseline alone with age as covariate:\")\nprint(table2.loc[m4, [\"M1 p\", \"M2 p\", \"M3 p\", \"baseline p\"]].round(3).to_string())\nnocov = {m: inipd.between_group_readings(an, *inipd.MEASURES[m], covariate=False)[\"B\"][\"p\"] for m in m4}\nprint(\"\\\\nVariant, baseline alone without the covariate (F test = Student t-test):\", {k: round(v, 3) for k, v in nocov.items()})\nw = stats.ttest_ind(ini.pre2_fas, pla.pre2_fas, equal_var=False)\nprint(\"Variant, Welch t-test of baseline FAS: p =\", round(w.pvalue, 3), \"; difference of means\",\n      round(ini.pre2_fas.mean() - pla.pre2_fas.mean(), 2), \"words\")\nprint(\"Variant, MoCA with the first block as baseline: baseline p\", round(inipd.between_group_readings(an, \"pre1_moca\", \"post_moca\")[\"B\"][\"p\"], 3))\n\"\"\", [\"claim:baseline-outcomes-similar\"])\nmd(\"\"\"\n**Result: not reproduced.** The eight baseline means are within tolerance, and MoCA, HY and BDI\ngive p >= 0.05 under every reading. Baseline FAS is higher in the INI group by 5.9 words, and the\ndifference is significant under every reading: p = 0.021 (M1), 0.041 (baseline alone with age),\n0.037 (Student) and 0.026 (Welch). M2 (0.27) and M3 (0.036) are shown in the table; M2 is the\nonly reading with p >= 0.05 for FAS.\n\"\"\")\n\nmd(\"\"\"\n## fas-total-ini-better-than-placebo\n\n> After four weeks, the FAS total increased in the INI group (38.8 to 41) and decreased in the\n> placebo group (32.8 to 30.8), a significant difference between groups (p = 0.02), the study's\n> primary outcome.\n\"\"\")\ncode(\"\"\"\nr = readings[\"FAS total\"]\nshow_means([(\"FAS total baseline, INI mean\", table2.loc[\"FAS total\", \"INI base\"], 38.8, 3.88),\n            (\"FAS total post-treatment, INI mean\", table2.loc[\"FAS total\", \"INI post\"], 41, 4.1),\n            (\"FAS total baseline, placebo mean\", table2.loc[\"FAS total\", \"pla base\"], 32.8, 3.28),\n            (\"FAS total post-treatment, placebo mean\", table2.loc[\"FAS total\", \"pla post\"], 30.8, 3.08)])\nprint(\"\\\\nBetween-group test of FAS total:\", {k: (round(v[\"F\"], 2), round(v[\"p\"], 4), v[\"n\"]) for k, v in r.items()}, \"(F, p, n)\")\nprint(\"INI change\", round(table2.loc[\"FAS total\", \"INI post\"] - table2.loc[\"FAS total\", \"INI base\"], 2),\n      \"; placebo change\", round(table2.loc[\"FAS total\", \"pla post\"] - table2.loc[\"FAS total\", \"pla base\"], 2))\nprint(\"Subjects whose FAS rose / fell / unchanged: INI\", int((ini.post_fas > ini.pre2_fas).sum()), int((ini.post_fas < ini.pre2_fas).sum()),\n      int((ini.post_fas == ini.pre2_fas).sum()), \"; placebo\", int((pla.post_fas > pla.pre2_fas).sum()),\n      int((pla.post_fas < pla.pre2_fas).sum()), int((pla.post_fas == pla.pre2_fas).sum()))\nprint(\"Without age as covariate:\", {k: round(v[\"p\"], 4) for k, v in inipd.between_group_readings(an, \"pre2_fas\", \"post_fas\", covariate=False).items()})\n\"\"\", [\"claim:fas-total-ini-better-than-placebo\"])\nmd(\"\"\"\n**Result: reproduced, under the M1 reading.** The four means match (INI 38.75 to 41.0, placebo\n32.83 to 30.83): the INI mean rises, the placebo mean falls, and the INI post-treatment mean is\nhigher. M1 gives p = 0.021 (paper 0.02), and M3 p = 0.036, both below 0.05. M2, the group by time\ninteraction, gives p = 0.27, which would make it partially reproduced. The INI change is +2.25\nwords and the placebo change -2.0.\n\"\"\")\n\nmd(\"\"\"\n## fas-percent-change\n\n> FAS total increased by 5.6% in the INI group and decreased by 6.5% in the placebo group (6.4% in\n> the Discussion).\n\"\"\")\ncode(\"\"\"\npa_ini = 100 * (ini.post_fas.mean() / ini.pre2_fas.mean() - 1)\npa_pla = 100 * (pla.post_fas.mean() / pla.pre2_fas.mean() - 1)\npb_ini = (100 * (ini.post_fas / ini.pre2_fas - 1)).mean()\npb_pla = (100 * (pla.post_fas / pla.pre2_fas - 1)).mean()\nprint(\"Reading (a), change of the group mean over the baseline mean:\")\nshow_means([(\"FAS total change, INI (%)\", pa_ini, 5.6, 0.56), (\"FAS total change, placebo (%), against 6.5\", pa_pla, -6.5, 0.65),\n            (\"FAS total change, placebo (%), against 6.4\", pa_pla, -6.4, 0.64)])\nprint(\"\\\\nReading (b), mean of subjects' percent changes:\")\nshow_means([(\"FAS total change, INI (%)\", pb_ini, 5.6, 0.56), (\"FAS total change, placebo (%), against 6.5\", pb_pla, -6.5, 0.65),\n            (\"FAS total change, placebo (%), against 6.4\", pb_pla, -6.4, 0.64)])\n\"\"\", [\"claim:fas-percent-change\"])\nmd(\"\"\"\n**Result: reproduced.** Under reading (a), the change of the group mean, INI +5.81% and placebo\n-6.09%, both within tolerance (placebo against 6.5 and against 6.4). Under reading (b) the INI\nvalue, +6.16%, lies just outside (by 0.0006) and the placebo value, -6.18%, inside.\n\"\"\")\n\nmd(\"\"\"\n## fas-letters\n\n> The number of F words (p = 0.09) and A words (p = 0.08) tended to increase in both groups, while\n> the number of S words (p = 0.02) increased only in the INI group.\n\"\"\")\ncode(\"\"\"\nletters = [\"S words\", \"F words\", \"A words\"]\nrows = []\nfor m, (b0, p0, b1, p1) in zip(letters, [(14.1, 15.4, 11.3, 12.0), (13.3, 13.6, 11.7, 10.3), (11.4, 12, 9.8, 8.5)]):\n    rows += [(f\"{m} baseline, INI mean\", table2.loc[m, \"INI base\"], b0, round(b0 * 0.1, 3)),\n             (f\"{m} post-treatment, INI mean\", table2.loc[m, \"INI post\"], p0, round(p0 * 0.1, 3)),\n             (f\"{m} baseline, placebo mean\", table2.loc[m, \"pla base\"], b1, round(b1 * 0.1, 3)),\n             (f\"{m} post-treatment, placebo mean\", table2.loc[m, \"pla post\"], p1, round(p1 * 0.1, 3))]\nshow_means(rows)\nprint(\"\\\\nBetween-group p by reading (paper S 0.02, F 0.09, A 0.08):\")\nprint(table2.loc[letters, [\"M1 p\", \"M2 p\", \"M3 p\", \"paper between p\"]].round(3).to_string())\nfor name in (\"M1\", \"M2\", \"M3\"):\n    ok = table2.loc[\"S words\", f\"{name} p\"] < 0.05 and (table2.loc[[\"F words\", \"A words\"], f\"{name} p\"] >= 0.05).all()\n    print(f\"{name}: S p < 0.05 and F, A p >= 0.05: {bool(ok)}\")\nprint(\"\\\\nDirection of change (post minus baseline mean):\", {m: (round(table2.loc[m, 'INI post'] - table2.loc[m, 'INI base'], 2),\n      round(table2.loc[m, 'pla post'] - table2.loc[m, 'pla base'], 2)) for m in letters}, \"(INI, placebo)\")\n\"\"\", [\"claim:fas-letters\"])\nmd(\"\"\"\n**Result: reproduced, under the M1 reading.** The twelve means are within tolerance. Under M1, S\nwords give p = 0.025 and F and A words 0.090 and 0.083, as printed. M3 gives the same pattern (S\n0.047, F 0.073, A 0.059); M2 does not (S 0.78). In the data, F and A words rise in the INI group\n(+0.38, +0.62) and fall in the placebo group (-1.33 each), and S words rise in both (+1.25, +0.67),\nas Table 2 shows and unlike the sentence's wording.\n\"\"\")\n\nmd(\"\"\"\n## fas-within-group-unchanged\n\n> FAS scores did not differ between baseline and post-treatment within the INI group or within the\n> placebo group.\n\"\"\")\ncode(\"\"\"\nfor arm, df, paper_p in ((\"INI\", ini, 0.37), (\"placebo\", pla, 0.49)):\n    r = inipd.paired_t(df, \"pre2_fas\", \"post_fas\")\n    print(f\"{arm}: n {r['n']}, mean change {r['mean_change']:.2f} words, t {r['t']:.2f}, p {r['p']:.3f} (paper {paper_p})\")\n\"\"\", [\"claim:fas-within-group-unchanged\"])\nmd(\"\"\"\n**Result: reproduced.** Paired t-tests give p = 0.370 in the INI group (mean change +2.25 words)\nand p = 0.491 in the placebo group (-2.0 words), as printed, both >= 0.05.\n\"\"\")\n\nmd(\"\"\"\n## fas-effect-size\n\n> The effect size of post-treatment FAS total between the INI and placebo groups was 1.33.\n\"\"\")\ncode(\"\"\"\nd = inipd.cohens_d(ini.post_fas, pla.post_fas)\nshow_means([(f\"Cohen's d, reading {k}\", v, 1.33, 0.133) for k, v in d.items()])\nprint(\"Post-treatment FAS SD: INI\", round(ini.post_fas.std(), 2), \"placebo\", round(pla.post_fas.std(), 2), \"(paper 8.2, 7.1)\")\n\"\"\", [\"claim:fas-effect-size\"])\nmd(\"\"\"\n**Result: reproduced.** Cohen's d is 1.31 with the pooled SD (a), 1.32 with the mean of the two\nSDs (b) and 1.42 with the placebo SD (c), all within 1.33 plus or minus 0.133.\n\"\"\")\n\nmd(\"\"\"\n## fas-within-normal-range\n\n> The total FAS score was within the age-adjusted normal range for 60 to 69 year olds (38.5 plus or\n> minus 13.7).\n\"\"\")\ncode(\"\"\"\nlo, hi = 38.5 - 13.7, 38.5 + 13.7\nmeans = table2.loc[\"FAS total\", [\"INI base\", \"INI post\", \"pla base\", \"pla post\"]]\nprint(f\"Normal range {lo:.1f} to {hi:.1f}\")\nprint(\"Reading (a), group means:\", means.round(2).to_dict(), \"all in range:\", bool(means.between(lo, hi).all()))\nscores = pd.concat([an.pre2_fas, an.post_fas])\ninside = scores.between(lo, hi)\nprint(f\"Reading (b), every subject's score at both visits: {int(inside.sum())} of {len(scores)} in range \"\n      f\"({100 * inside.mean():.0f}%); range of scores {scores.min():.0f} to {scores.max():.0f}\")\nprint(\"Out of range:\", an.loc[an.post_fas.lt(lo) | an.post_fas.gt(hi), [\"study_no\", \"arm\", \"pre2_fas\", \"post_fas\"]].to_dict(\"records\"),\n      an.loc[an.pre2_fas.lt(lo) | an.pre2_fas.gt(hi), [\"study_no\", \"arm\", \"pre2_fas\", \"post_fas\"]].to_dict(\"records\"))\n\"\"\", [\"claim:fas-within-normal-range\"])\nmd(\"\"\"\n**Result: reproduced.** Under reading (a) all four group means (30.8 to 41.0) lie in 24.8 to 52.2.\nUnder reading (b) 27 of 28 scores do; one placebo subject scored 20 after treatment.\n\"\"\")\n\nmd(\"\"\"\n## hy-decreased-ini\n\n> In the INI group the modified Hoehn and Yahr score decreased after treatment (2.6 to 2.0, p =\n> 0.04).\n\"\"\")\ncode(\"\"\"\nr = inipd.paired_t(ini, \"pre2_hy\", \"post_hy\")\nshow_means([(\"HY baseline, INI mean\", r[\"base_mean\"], 2.6, 0.26), (\"HY post-treatment, INI mean\", r[\"post_mean\"], 2.0, 0.2)])\nprint(f\"Paired t-test: n {r['n']}, mean change {r['mean_change']:.3f}, t {r['t']:.2f}, p {r['p']:.4f} (paper 0.04)\")\nprint(\"Per subject (baseline, post):\", list(zip(ini.pre2_hy, ini.post_hy)))\n\"\"\", [\"claim:hy-decreased-ini\"])\nmd(\"\"\"\n**Result: reproduced.** INI HY falls from 2.625 to 2.0 (mean change -0.625), paired t-test p =\n0.038; three of eight subjects improve, none worsens.\n\"\"\")\n\nmd(\"\"\"\n## hy-placebo-unchanged\n\n> The decrease in HY score was not seen within the placebo group.\n\"\"\")\ncode(\"\"\"\nr = inipd.paired_t(pla, \"pre2_hy\", \"post_hy\")\nshow_means([(\"HY baseline, placebo mean\", r[\"base_mean\"], 2.4, 0.24), (\"HY post-treatment, placebo mean\", r[\"post_mean\"], 2.4, 0.24)])\nprint(f\"Paired t-test: n {r['n']}, mean change {r['mean_change']:.3f}, t {r['t']:.2f}, p {r['p']:.3f} (paper 1.0)\")\nprint(\"Per subject (baseline, post):\", list(zip(pla.pre2_hy, pla.post_hy)))\n\"\"\", [\"claim:hy-placebo-unchanged\"])\nmd(\"\"\"\n**Result: reproduced.** Placebo HY is 2.42 at both visits (mean change 0), paired t-test p = 1.0;\ntwo subjects rise by 0.5 and one falls by 1.0, so the means do not show the tendency to worsen\nthat the Results mention.\n\"\"\")\n\nmd(\"\"\"\n## hy-between-groups-no-difference\n\n> The HY score did not differ between the INI and placebo groups.\n\"\"\")\ncode(\"\"\"\nprint(\"HY between-group p:\", {k: round(v[\"p\"], 3) for k, v in readings[\"HY\"].items()}, \"(paper 0.91)\")\n\"\"\", [\"claim:hy-between-groups-no-difference\"])\nmd(\"\"\"\n**Result: reproduced.** No reading gives p < 0.05: M1 0.673, M2 0.114, M3 0.215. None gives the\nprinted 0.91.\n\"\"\")\n\nmd(\"\"\"\n## updrs3-decreased-ini\n\n> The UPDRS part III motor score was lower after treatment in the INI group (31.5 to 25.6, p =\n> 0.02).\n\"\"\")\ncode(\"\"\"\nr = inipd.paired_t(ini, \"updrs3_base\", \"updrs3_tre1\")\nshow_means([(\"UPDRS III baseline, INI mean\", r[\"base_mean\"], 31.5, 3.15), (\"UPDRS III post-treatment, INI mean\", r[\"post_mean\"], 25.6, 2.56)])\nprint(f\"Paired t-test: n {r['n']}, mean change {r['mean_change']:.3f}, t {r['t']:.2f}, p {r['p']:.4f} (paper 0.02)\")\nprint(\"Motor score columns in the dataset:\", [c for c in data[\"table2\"].columns if \"updrs3\" in c or \"motor\" in c.lower()])\n\"\"\", [\"claim:updrs3-decreased-ini\"])\nmd(\"\"\"\n**Result: reproduced.** UPDRS III (the dataset's only motor score, so readings (a) and (b) are the\nsame column) falls from 31.5 to 25.6 in the INI group, mean change -5.9, paired t-test p = 0.022.\n\"\"\")\n\nmd(\"\"\"\n## updrs3-placebo-unchanged\n\n> The UPDRS part III improvement was not seen in the placebo group.\n\"\"\")\ncode(\"\"\"\nr = inipd.paired_t(pla, \"updrs3_base\", \"updrs3_tre1\")\nshow_means([(\"UPDRS III baseline, placebo mean\", r[\"base_mean\"], 31.7, 3.17), (\"UPDRS III post-treatment, placebo mean\", r[\"post_mean\"], 30.5, 3.05)])\nprint(f\"Paired t-test: n {r['n']}, mean change {r['mean_change']:.3f}, t {r['t']:.2f}, p {r['p']:.3f} (paper 0.27)\")\nprint(\"Per subject (baseline, post):\", list(zip(pla.updrs3_base, pla.updrs3_tre1)))\n\"\"\", [\"claim:updrs3-placebo-unchanged\"])\nmd(\"\"\"\n**Result: reproduced.** Placebo UPDRS III goes from 31.7 to 30.5 (mean change -1.2), paired\nt-test p = 0.824, so no significant change. The paper prints p = 0.27 for the same means.\n\"\"\")\n\nmd(\"\"\"\n## updrs1-trend-ini\n\n> UPDRS part I showed a declining trend after treatment in the INI group (9.6 to 8.12, p = 0.07).\n\"\"\")\ncode(\"\"\"\nr = inipd.paired_t(ini, \"updrs1_base\", \"updrs1_tre1\")\nshow_means([(\"UPDRS I baseline, INI mean\", r[\"base_mean\"], 9.6, 0.96), (\"UPDRS I post-treatment, INI mean\", r[\"post_mean\"], 8.12, 0.812)])\nprint(f\"Paired t-test: n {r['n']}, mean change {r['mean_change']:.3f}, t {r['t']:.2f}, p {r['p']:.3f} (paper 0.07)\")\n\"\"\", [\"claim:updrs1-trend-ini\"])\nmd(\"\"\"\n**Result: reproduced.** INI UPDRS I falls from 9.62 to 8.12 (mean change -1.5); paired t-test p =\n0.072 against the printed 0.07.\n\"\"\")\n\nmd(\"\"\"\n## bradykinesia-trend-ini\n\n> The bradykinesia score tended to decline after treatment in the INI group (13.1 to 10.3, p =\n> 0.08).\n\"\"\")\ncode(\"\"\"\nr = inipd.paired_t(ini, \"brady_base\", \"brady_tre1\")\nshow_means([(\"bradykinesia baseline, INI mean\", r[\"base_mean\"], 13.1, 1.31), (\"bradykinesia post-treatment, INI mean\", r[\"post_mean\"], 10.3, 1.03)])\nprint(f\"Paired t-test: n {r['n']}, mean change {r['mean_change']:.3f}, t {r['t']:.2f}, p {r['p']:.3f} (paper 0.08)\")\nprint(\"UPDRS item columns in the dataset:\", [c for c in data[\"table2\"].columns if c not in (\"study_no\",) and not c.startswith((\"updrs\", \"brady\"))])\n\"\"\", [\"claim:bradykinesia-trend-ini\"])\nmd(\"\"\"\n**Result: reproduced.** Under reading (a), the dataset's bradykinesia score, the INI mean falls\nfrom 13.1 to 10.25 (mean change -2.9); paired t-test p = 0.087 against the printed 0.08. Reading\n(b), the sum of items, cannot be run: the dataset holds no UPDRS items.\n\"\"\")\n\nmd(\"\"\"\n## updrs-between-groups-no-difference\n\n> UPDRS part I, part II and the bradykinesia score did not differ between the INI and placebo\n> groups.\n\"\"\")\ncode(\"\"\"\nprint(table2.loc[[\"UPDRS I\", \"UPDRS II\", \"bradykinesia\", \"UPDRS III\"], [\"M1 p\", \"M2 p\", \"M3 p\", \"paper between p\"]].round(3).to_string())\n\"\"\", [\"claim:updrs-between-groups-no-difference\"])\nmd(\"\"\"\n**Result: reproduced.** No reading gives p < 0.05 for UPDRS I (M1 0.183), II (0.890) or\nbradykinesia (0.755); the smallest over the three readings is 0.115. UPDRS III, the variant, gives\n0.840 (M1).\n\"\"\")\n\nmd(\"\"\"\n## moca-bdi-no-difference\n\n> MoCA and BDI depression scores did not differ between the INI and placebo groups at baseline or\n> after treatment.\n\"\"\")\ncode(\"\"\"\nshow_means([(\"MoCA post-treatment, INI mean\", table2.loc[\"MoCA\", \"INI post\"], 28, 2.8),\n            (\"MoCA post-treatment, placebo mean\", table2.loc[\"MoCA\", \"pla post\"], 28.2, 2.82),\n            (\"BDI post-treatment, INI mean\", table2.loc[\"BDI\", \"INI post\"], 8.25, 0.825),\n            (\"BDI post-treatment, placebo mean\", table2.loc[\"BDI\", \"pla post\"], 12.8, 1.28)])\nprint(table2.loc[[\"MoCA\", \"BDI\"], [\"M1 p\", \"M2 p\", \"M3 p\", \"baseline p\", \"paper between p\"]].round(3).to_string())\n\"\"\", [\"claim:moca-bdi-no-difference\"])\nmd(\"\"\"\n**Result: reproduced.** No reading gives p < 0.05: MoCA M1 0.205, M2 0.116, M3 0.948; BDI 0.200,\n0.527, 0.334. With the first block as MoCA baseline (cell above) M1 to M3 give 0.414, 0.252 and\n0.948. The four post-treatment means are within tolerance. The printed MoCA p is 0.15.\n\"\"\")\n\nmd(\"\"\"\n## gait-unchanged\n\n> Gait speed, average stride length and walk duration were within normal limits and similar\n> between groups at baseline, and did not change significantly after treatment in either group.\n\"\"\")\ncode(\"\"\"\ng3 = [\"average stride (in)\", \"walk duration (s)\", \"gait speed (m/s)\"]\nshow_means([(\"average stride baseline, INI mean\", table2.loc[g3[0], \"INI base\"], 22, 2.2),\n            (\"average stride baseline, placebo mean\", table2.loc[g3[0], \"pla base\"], 21.0, 2.1),\n            (\"walk duration baseline, INI mean\", table2.loc[g3[1], \"INI base\"], 3.8, 0.38),\n            (\"walk duration baseline, placebo mean\", table2.loc[g3[1], \"pla base\"], 4.4, 0.44),\n            (\"gait speed baseline, INI mean (reading a)\", table2.loc[g3[2], \"INI base\"], 1.4, 0.14),\n            (\"gait speed baseline, placebo mean (reading a)\", table2.loc[g3[2], \"pla base\"], 1.2, 0.12),\n            (\"gait speed baseline, INI mean (reading b, 4 m)\", (4 / ini.pre2_walk_duration).mean(), 1.4, 0.14),\n            (\"gait speed baseline, placebo mean (reading b, 4 m)\", (4 / pla.pre2_walk_duration).mean(), 1.2, 0.12)])\nprint(\"\\\\nTests (reading a for gait speed):\")\nprint(table2.loc[g3 + [\"number of steps\"], [\"M1 p\", \"M2 p\", \"M3 p\", \"paired p INI\", \"paired p pla\", \"n INI\", \"n pla\"]].round(3).to_string())\nan4 = an.assign(b4=4 / an.pre2_walk_duration, p4=4 / an.post_walk_duration)\nr4 = inipd.between_group_readings(an4, \"b4\", \"p4\")\nprint(\"Gait speed, reading b (4 m / duration): between\", {k: round(v[\"p\"], 3) for k, v in r4.items() if k != \"B\"},\n      \"paired INI\", round(inipd.paired_t(an4[an4.arm == \"INI\"], \"b4\", \"p4\")[\"p\"], 3),\n      \"paired placebo\", round(inipd.paired_t(an4[an4.arm == \"placebo\"], \"b4\", \"p4\")[\"p\"], 3))\nprint(\"Smallest p over the six paired tests and the M1 to M3 tests, both gait speed readings:\",\n      round(min(table2.loc[g3, [\"M1 p\", \"M2 p\", \"M3 p\", \"paired p INI\", \"paired p pla\"]].min().min(),\n                min(v[\"p\"] for k, v in r4.items() if k != \"B\")), 3))\nprint(\"Post-treatment gait speed means: INI\", round(table2.loc[g3[2], \"INI post\"], 2), \"placebo\", round(table2.loc[g3[2], \"pla post\"], 2),\n      \"(paper Table 2: INI 1.1, placebo 1.3); post walk duration INI\", round(table2.loc[g3[1], \"INI post\"], 2),\n      \"placebo\", round(table2.loc[g3[1], \"pla post\"], 2), \"(paper 4.0, 4.6)\")\nprint(\"Missing post-treatment walk:\", an.loc[an.post_walk_duration.isna(), [\"study_no\", \"arm\"]].to_dict(\"records\"))\n\"\"\", [\"claim:gait-unchanged\"])\nmd(\"\"\"\n**Result: reproduced.** No test gives p < 0.05: the six paired t-tests (0.158 to 0.613) and the\nbetween-group tests under M1 to M3 (smallest 0.105) for stride, walk duration and gait speed. With\nthe first block as baseline (cell above) the paired p values are 0.158 to 0.914 and M1 0.193 and\n0.344. The six baseline means are within tolerance with the dataset's gait speed (reading a: INI\n1.39, placebo 1.16 m/s); with 4 m over the duration (reading b) they are 1.11 and 0.92, outside.\nOne INI subject has no post-treatment walk duration or speed. The post-treatment gait speeds of the\ndata are INI 1.29 and placebo 1.11 m/s, where Table 2 prints 1.1 and 1.3; the data's values fit\nthe post-treatment durations, which Table 2 prints as 4.0 and 4.6 s. The normal limits are not\njudged.\n\"\"\")\n\nmd(\"\"\"\n## vitals-unchanged (blocked) and glucose\n\n> Fasting glucose, heart rate, and systolic and diastolic blood pressure did not change\n> significantly from baseline to post-treatment in either group.\n\nBlocked: the dataset has no post-treatment heart rate or blood pressure (cell\n`finding-baseline-blocks`), so six of the eight tests the criterion names cannot be run. Glucose,\nthe one measure held at both visits, is shown.\n\"\"\")\ncode(\"\"\"\nshow_means([(\"fasting glucose baseline, INI mean\", table2.loc[\"glucose (mg/dl)\", \"INI base\"], 90.1, 9.01),\n            (\"fasting glucose post-treatment, INI mean\", table2.loc[\"glucose (mg/dl)\", \"INI post\"], 85.6, 8.56),\n            (\"fasting glucose baseline, placebo mean\", table2.loc[\"glucose (mg/dl)\", \"pla base\"], 93.0, 9.3),\n            (\"fasting glucose post-treatment, placebo mean\", table2.loc[\"glucose (mg/dl)\", \"pla post\"], 86.7, 8.67)])\nfor arm, df in ((\"INI\", ini), (\"placebo\", pla)):\n    r = inipd.paired_t(df, \"pre1_glucose\", \"post_glucose\")\n    print(f\"{arm}: glucose paired t-test n {r['n']}, mean change {r['mean_change']:.2f} mg/dL, p {r['p']:.3f}\")\nprint(\"(paper: INI 0.06, placebo 0.45)\")\n\"\"\", [\"claim:vitals-unchanged\"])\n\nmd(\"\"\"\n## msa-case-stable\n\n> The INI participant with probable MSA (50 years old, female) remained stable over the four\n> weeks, with similar baseline and post-treatment scores (MoCA 30 and 27, HY 2.5 and 2.5, FAS 44\n> and 46, BDI 11 and 12, UPDRS I 9 and 8, UPDRS II 18 and 20, UPDRS III 36 and 34, bradykinesia 20\n> and 18).\n\"\"\")\ncode(\"\"\"\npairs = [(\"MoCA\", \"pre2_moca\", \"post_moca\", 30, 27), (\"HY\", \"pre2_hy\", \"post_hy\", 2.5, 2.5), (\"FAS total\", \"pre2_fas\", \"post_fas\", 44, 46),\n         (\"BDI\", \"pre2_bdi\", \"post_bdi\", 11, 12), (\"UPDRS I\", \"updrs1_base\", \"updrs1_tre1\", 9, 8),\n         (\"UPDRS II\", \"updrs2_base\", \"updrs2_tre1\", 18, 20), (\"UPDRS III\", \"updrs3_base\", \"updrs3_tre1\", 36, 34),\n         (\"bradykinesia\", \"brady_base\", \"brady_tre1\", 20, 18)]\nrows = []\nfor name, b, p, eb, ep in pairs:\n    rows += [(f\"{name} baseline\", msa[b], eb, 0), (f\"{name} post-treatment\", msa[p], ep, 0)]\nres = show_means(rows)\nprint(\"Matches:\", int((res.verdict == \"within\").sum()), \"of\", len(res))\nprint(\"Subject: disease\", msa.disease, \"group\", int(msa.group), \"age\", msa.age, \"gender code\", msa.gender, \"(1 = man)\")\nprint(\"Variant, first block as baseline: MoCA\", msa.pre1_moca, \"against 30\")\n\"\"\", [\"claim:msa-case-stable\"])\nmd(\"\"\"\n**Result: reproduced.** The dataset's one MSA subject (INI, age 50) has all sixteen scores of the\ncase report, with the second pre-treatment block as baseline. With the first block MoCA is 27, not\n30. The subject is coded as a man, where the paper says female.\n\"\"\")\n\nmd(\"\"\"\n## safety-no-hypoglycemia (blocked) and the glucose values\n\n> INI was well tolerated, with no hypoglycemic episodes, nasal irritation, allergic reactions or\n> study-related adverse events; one INI participant was excluded for pneumonia and\n> thrombocytopenia unrelated to the study.\n\nBlocked: the dataset holds no adverse event records. It labels one INI subject \"Excluded Adverse\nevent\", with no description. The criterion's variant, every fasting glucose recorded, is listed.\n\"\"\")\ncode(\"\"\"\ng = an[[\"study_no\", \"arm\", \"pre1_glucose\", \"post_glucose\"]]\nprint(g.to_string(index=False))\nprint(\"Lowest glucose:\", g[[\"pre1_glucose\", \"post_glucose\"]].min().min(), \"mg/dL\")\nprint(\"Exclusion labels:\", subjects.excluded.dropna().tolist())\n\"\"\", [\"claim:safety-no-hypoglycemia\"])\n\nmd(\"\"\"\n## Summary\n\n| Claim | Outcome |\n|---|---|\n| participant-flow | reproduced |\n| medications | blocked, data_missing |\n| table1-demographics | partially reproduced (placebo disease duration 5.17 against 4.6 years) |\n| table1-groups-similar | reproduced (levodopa equivalent dose untested) |\n| baseline-outcomes-similar | not reproduced (baseline FAS differs, p 0.021 to 0.041) |\n| fas-total-ini-better-than-placebo | reproduced, resting on the M1 reading |\n| fas-percent-change | reproduced |\n| fas-letters | reproduced, resting on the M1 reading |\n| fas-within-group-unchanged | reproduced |\n| fas-effect-size | reproduced |\n| fas-within-normal-range | reproduced |\n| hy-decreased-ini | reproduced |\n| hy-placebo-unchanged | reproduced |\n| hy-between-groups-no-difference | reproduced |\n| updrs3-decreased-ini | reproduced |\n| updrs3-placebo-unchanged | reproduced |\n| updrs1-trend-ini | reproduced |\n| bradykinesia-trend-ini | reproduced |\n| updrs-between-groups-no-difference | reproduced |\n| moca-bdi-no-difference | reproduced |\n| gait-unchanged | reproduced |\n| vitals-unchanged | blocked, data_missing |\n| msa-case-stable | reproduced, resting on the second block as baseline |\n| safety-no-hypoglycemia | blocked, data_missing |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning\nand the differences from the paper's method.\n\n**How the analysis differs from the paper's.** The paper ran its tests in JMP 13. The\nbetween-group \"repeated measures MANOVA adjusted for age\" is read as the between-subjects group\neffect with age as covariate (M1), an assumption the printed p values support for most measures;\nM2 and M3 are shown. The baseline is the second of two unlabelled pre-treatment blocks of\nPD-Table1.csv, the one that gives the paper's baseline vital signs and MSA case. Gait speed is the\ndataset's column (5 m over the duration).\n\n**What was found about the dataset.** There are no post-treatment heart rate, blood pressure or\nweight, no medications or levodopa equivalent dose, and no adverse event records. Two\npre-treatment blocks of columns share names and are not described. Gait speed uses 5 m and stride\nabout 144 inches (3.66 m), where a 4 m walk is described. Missing values are coded four ways. The\nMSA subject is coded as a man where the paper says female, and the placebo disease durations give\na mean of 5.17 years where the paper prints 4.6.\n\"\"\")\n\nnb = nbf.v4.new_notebook()\nnb.cells = cells\nnb.metadata[\"kernelspec\"] = {\"display_name\": \"Python 3\", \"language\": \"python\", \"name\": \"python3\"}\nnbf.write(nb, \"entries/novak-2019/reproduce_novak_2019.ipynb\")\n"
}
```

```
File created successfully at: /tmp/claude/build_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd /tmp/claude && sed -i 's/__import__("io")/io/; s/^import numpy as np$/import io\n\nimport numpy as np/' build_nb.py && grep -n "^import io" build_nb.py; $TMPDIR/venv/bin/python build_nb.py && cd entries/novak-2019 && $TMPDIR/venv/bin/python -m ipykernel install --user --name python3 >/dev/null 2>&1; time $TMPDIR/venv/bin/jupyter nbconvert --to notebook --execute reproduce_novak_2019.ipynb --output $TMPDIR/out.ipynb 2>&1 | tail -3
```

```
81:import io
trust

Jupyter command `jupyter-nbconvert` not found.

real	0m0.058s
user	0m0.048s
sys	0m0.012s
```

**Agent calls Bash**

```bash
time $TMPDIR/venv/bin/python -c "
import nbformat, nbclient
nb=nbformat.read('reproduce_novak_2019.ipynb',4)
nbclient.NotebookClient(nb,timeout=600,kernel_name='python3',resources={'metadata':{'path':'.'}}).execute()
nbformat.write(nb, '$TMPDIR/out.ipynb')
for c in nb.cells:
  if c.cell_type=='code':
    print('=====',c.metadata.get('tags'))
    for o in c.outputs: print(o.get('text','') or o.get('data',{}).get('text/plain','') or o)
" 2>&1 | head -400
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
Traceback (most recent call last):
  File "<string>", line 4, in <module>
    nbclient.NotebookClient(nb,timeout=600,kernel_name='python3',resources={'metadata':{'path':'.'}}).execute()
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/jupyter_core/utils/__init__.py", line 165, in wrapped
    return loop.run_until_complete(inner)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/asyncio/base_events.py", line 726, in run_until_complete
    return future.result()
           ~~~~~~~~~~~~~^^
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/nbclient/client.py", line 709, in async_execute
    await self.async_execute_cell(
        cell, index, execution_count=self.code_cells_executed + 1
    )
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/nbclient/client.py", line 1062, in async_execute_cell
    await self._check_raise_for_error(cell, cell_index, exec_reply)
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/nbclient/client.py", line 918, in _check_raise_for_error
    raise CellExecutionError.from_cell_and_msg(cell, exec_reply_content)
nbclient.exceptions.CellExecutionError: An error occurred while executing the following cell:
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
$TMPDIR/venv/bin/python -c "
import inipd
a=inipd.analysed(inipd.load()['subjects'])
a['bmi_c']=703*a.weight_lb/a.height_in**2
print(a[['study_no','weight_lb','height_in','bmi','bmi_c']].round(2))"
```

```
study_no  weight_lb  height_in    bmi  bmi_c
1          2      176.0       69.0  26.02  25.99
2          3      184.0       76.5  22.10  22.10
3          4      155.0       67.0  24.30  24.27
4          5      157.0       68.0  23.90  23.87
5          6      140.0       60.0  27.30  27.34
6          7      123.0       63.0  21.80  21.79
7          8      197.0       61.1  27.50  37.10
8          9      115.0       65.0  18.80  19.13
9         10      275.0       75.0  34.40  34.37
10        11      125.0       68.0  19.00  19.00
11        12      229.0       77.0  28.20  27.15
12        13      255.0       68.0  38.80  38.77
14        15      185.0       68.0  28.10  28.13
15        16        NaN        NaN    NaN    NaN
```

**Agent calls Bash**

```bash
cd /tmp/claude && $TMPDIR/venv/bin/python - <<'EOF'
s=open('build_nb.py').read()
old='''bmi_check = 703 * an.weight_lb / an.height_in**2
print("BMI recomputed from weight (lb) and height (in), largest absolute difference:",
      round(float((bmi_check - an.bmi).abs().max()), 2))
print("bmi and pre2_bmi identical where present:", bool((an.bmi == an.pre2_bmi)[an.bmi.notna()].all()))
'''
new='''print("bmi and pre2_bmi identical where present:", bool((an.bmi == an.pre2_bmi)[an.bmi.notna()].all()))
'''
assert old in s; s=s.replace(old,new)
s=s.replace('''vals = an[[c for c in used if c not in ("age", "gender")]].round(4).astype(str).agg("|".join, axis=1)
print("Subjects with an identical row of values:", int(vals.duplicated(keep=False).sum()))
updrs = an[[c for c in used if c.startswith(("updrs", "brady"))]].round(4).astype(str).agg("|".join, axis=1)
print("Subjects with identical UPDRS rows:", int(updrs.duplicated(keep=False).sum()))''',
'''print("Subjects with an identical row of values:", int(an[[c for c in used if c not in ("age", "gender")]].duplicated(keep=False).sum()))
print("Subjects with identical UPDRS rows:", int(an[[c for c in used if c.startswith(("updrs", "brady"))]].duplicated(keep=False).sum()))''')
# BMI finding cell after the table consistency markdown
anchor='''study number.
""")
'''
bmi_cell='''study number.
""")

code("""
bmi_check = 703 * an.weight_lb / an.height_in**2
bmi_tab = an.assign(bmi_from_weight_height=bmi_check.round(2), difference=(bmi_check - an.bmi).round(2))
print("BMI against 703 x weight (lb) / height (in) squared, subjects differing by more than 0.5:")
print(bmi_tab.loc[bmi_tab.difference.abs() > 0.5, ["study_no", "arm", "weight_lb", "height_in", "bmi", "bmi_from_weight_height", "difference"]].to_string(index=False))
print("Subjects within 0.5:", int((bmi_tab.difference.abs() <= 0.5).sum()), "of", int(bmi_tab.difference.notna().sum()))
print("Height giving the stated BMI for study 8:", round(float(np.sqrt(703 * 197 / 27.5)), 1), "in")
""", ["finding-bmi-height"])

md("""
For 10 of 13 subjects the BMI column equals 703 weight / height squared within 0.5. Study 8 (INI)
has a height of 61.1 in and a weight of 197 lb, which give a BMI of 37.1, where the column says
27.5; a height of 71.1 in would give 27.5, so the height is likely mistyped. Two others differ by
0.3 to 1.1. The BMI column is used below as it stands, and the recomputed BMI is shown as a variant.
""")
'''
assert anchor in s; s=s.replace(anchor,bmi_cell,1)
open('build_nb.py','w').write(s)
EOF
grep -n "Ranges fit the scales" -A8 build_nb.py | head -12
```

```
163:MSA. Ranges fit the scales: MoCA 23 to 30 of 30, BDI 0 to 26, Hoehn and Yahr 1 to 4 in half steps,
164-FAS 20 to 49 words, glucose 63 to 112 mg/dL, walk durations 2.75 to 6.16 s, and UPDRS values
165-within their scale ranges. Weight is in pounds and height in inches, as the dictionary says: BMI
166-recomputed as 703 weight / height squared matches the BMI column (next cell). Missing values are
167-coded four ways ("mv", "MV", empty, -99), which the dictionary does not explain (cell
168-`finding-missing-codes`).
169-""")
170-
171-code("""
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude && $TMPDIR/venv/bin/python - <<'EOF'
s=open('build_nb.py').read()
old='''Weight is in pounds and height in inches, as the dictionary says: BMI
recomputed as 703 weight / height squared matches the BMI column (next cell). Missing'''
new='''Weight is in pounds and height in inches, as the dictionary says: BMI
recomputed as 703 weight / height squared matches the BMI column for most subjects (cell
`finding-bmi-height`). Missing'''
assert old in s; s=s.replace(old,new)
# BMI variant in table1 cell
old2='''print("BMI values present: INI", ini.bmi.notna().sum(), "of 8, placebo", pla.bmi.notna().sum(), "of 6")'''
new2=old2+'''
bmi_c = 703 * an.weight_lb / an.height_in**2
print("Variant, BMI recomputed from weight and height: INI", round(bmi_c[an.arm == "INI"].mean(), 2), "placebo", round(bmi_c[an.arm == "placebo"].mean(), 2))'''
assert old2 in s; s=s.replace(old2,new2)
open('build_nb.py','w').write(s)
EOF
$TMPDIR/venv/bin/python build_nb.py && cd entries/novak-2019 && $TMPDIR/venv/bin/python -c "
import nbformat, nbclient
nb=nbformat.read('reproduce_novak_2019.ipynb',4)
nbclient.NotebookClient(nb,timeout=600,kernel_name='python3',resources={'metadata':{'path':'.'}}).execute()
for c in nb.cells:
  if c.cell_type=='code':
    print('=====',c.metadata.get('tags'))
    for o in c.outputs: print(o.get('text','') or o.get('data',{}).get('text/plain','') or o)
" 2>&1 | grep -v WARNING
```

```
<persisted-output>
Output too large (32.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a6489485-807b-4547-9980-df83016347f8/tool-results/b92gpprya.txt

Preview (first 2KB):
===== None
PhysioNet inipdmsa version 1.0 (doi:10.13026/bn1x-my19); files read and SHA-256 checked:
  Data_Dictionary.csv: da3afc1144a96218b3c6f3888eee475f4e865284587c804d7d1a77d666fa2527
  PD-Table1.csv: d10e71802d62f49cb4cc6fff6c8336376944d2b31ca97bc3bb5aac85c1a86229
  PD-Table2.csv: 4c4779c98620d2fa2dace5102817041c8c9836712ce0e1eec96cf20cd4cc4329

===== ['sanity']
Data_Dictionary.csv:
        variable                                  variable_description                units   example_1        example_2
    Study Number                                The subject identifier                  NaN           4                5
        IversusP                                    Insulin vs Placebo 0=Placebo, 1=Insulin           0                1
             Age                                                   Age                Years          53               71
          Gender                                                Gender       1=Man. 2=Woman           2                1
        Etnicity                                              Etnicity                  NaN       White African American
         Smoking                                      Smoking (Yes/No)          0=No, 1=Yes           0                0
     Height (in)                                                Height               Inches          67               68
[... 7 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a6489485-807b-4547-9980-df83016347f8/tool-results/b92gpprya.txt",
 "offset": 30
}
```

```
30	             BDI                         The Beck Depression Inventory                  NaN          15                6
31	         F#words                          Words starting with letter F                    #          11               16
32	         A#words                          Words starting with letter A                    #          11               12
33	         S#words                          Words starting with letter S                    #          12                9
34	             FAS                                    Verbal Fluncy Test                  NaN          34               37
35	
36	PD-Table1.csv header, by position, with the name used here:
37	   1 'Study No'               -> study_no
38	   2 'Pharmacy'               -> pharmacy
39	   3 'excluded'               -> excluded
40	   4 'IversusP'               -> group
41	   5 'Pre-Post'               -> prepost_1
42	   6 'Age'                    -> age
43	   7 'Gender'                 -> gender
44	   8 'Etnicity'               -> ethnicity
45	   9 'Smoking'                -> smoking
46	  10 'Height (in)'            -> height_in
47	  11 'Weight'                 -> weight_lb
48	  12 'BMI'                    -> bmi
49	  13 'Disease'                -> disease
[... 460 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude && $TMPDIR/venv/bin/python - <<'EOF'
s=open('build_nb.py').read()
rep=[
('''    rows.append({"measure": m, "INI base": ti["base_mean"], "INI post": ti["post_mean"], "pla base": tp["base_mean"],
                 "pla post": tp["post_mean"],''',
'''    # Group means over every subject with the value (a subject missing one visit counts at the other).
    rows.append({"measure": m, "INI base": ini[b].mean(), "INI post": ini[p].mean(), "pla base": pla[b].mean(),
                 "pla post": pla[p].mean(),'''),
('''show_means([("FAS total change, INI (%)", pb_ini''','''_ = show_means([("FAS total change, INI (%)", pb_ini'''),
('''print("UPDRS item columns in the dataset:", [c for c in data["table2"].columns if c not in ("study_no",) and not c.startswith(("updrs", "brady"))])''',
 '''print("PD-Table2.csv columns:", list(data["table2"].columns), "(no UPDRS items)")'''),
('''For 10 of 13 subjects the BMI column equals 703 weight / height squared within 0.5. Study 8 (INI)
has a height of 61.1 in and a weight of 197 lb, which give a BMI of 37.1, where the column says
27.5; a height of 71.1 in would give 27.5, so the height is likely mistyped. Two others differ by
0.3 to 1.1.''','''For 11 of 13 subjects the BMI column equals 703 weight / height squared within 0.5. Study 8 (INI)
has a height of 61.1 in and a weight of 197 lb, which give a BMI of 37.1, where the column says
27.5; a height of about 71 in would give 27.5, so the height is likely mistyped. Study 12 differs
by 1.05.'''),
('''M1 gives the printed between-group p within 0.01 for most measures (FAS total 0.021, S 0.025, F
0.090, A 0.083, BDI 0.200, UPDRS I 0.183, II 0.890, III 0.840, bradykinesia 0.755, glucose 0.805),
while M2 and M3 match few.''','''M1 gives the printed between-group p within 0.01 for 10 of 16 measures (FAS total 0.021, S 0.025,
F 0.090, A 0.083, BDI 0.200, UPDRS I 0.183, II 0.890, III 0.840, bradykinesia 0.755, glucose
0.805), M2 for none and M3 for one.'''),
('''The paired t-tests match the printed p within 0.01 for most measures in the INI group; in the
placebo group several differ''','''The paired t-tests match the printed p within 0.01 for 14 of 16 measures in the INI group and 12
of 16 in the placebo group, where several differ'''),
]
for a,b in rep:
    assert a in s, a[:60]; s=s.replace(a,b)
open('build_nb.py','w').write(s)
EOF
$TMPDIR/venv/bin/python build_nb.py && cd entries/novak-2019 && $TMPDIR/venv/bin/python -c "
import nbformat, nbclient
nb=nbformat.read('reproduce_novak_2019.ipynb',4)
nbclient.NotebookClient(nb,timeout=600,kernel_name='python3',resources={'metadata':{'path':'.'}}).execute()
for c in nb.cells:
  t=c.metadata.get('tags') or []
  if c.cell_type=='code' and any(x in str(t) for x in ['fas-total','gait','percent']):
    print('=====',t)
    for o in c.outputs: print(o.get('text','') or o.get('data',{}).get('text/plain','') or o)
" 2>&1 | grep -v WARNING | head -150
```

```
===== ['claim:fas-total-ini-better-than-placebo', 'claim:fas-letters', 'claim:hy-between-groups-no-difference', 'claim:updrs-between-groups-no-difference', 'claim:moca-bdi-no-difference', 'claim:baseline-outcomes-similar']
                     INI base  INI post  pla base  pla post   M1 p   M2 p   M3 p  baseline p  paper between p  paired p INI  paper INI  paired p pla  paper pla  n INI  n pla
measure                                                                                                                                                                      
average stride (in)    22.000    21.500    21.000    19.167  0.372  0.398  0.218       0.640             0.19         0.673       0.89         0.177       0.18      8      6
walk duration (s)       3.756     4.044     4.353     4.575  0.174  0.793  0.240       0.087             0.20         0.572       0.57         0.158       0.16      7      6
gait speed (m/s)        1.386     1.293     1.156     1.114  0.105  0.948  0.129       0.074             0.12         0.613       0.61         0.209       0.21      7      6
number of steps         6.875     7.000     7.000     7.667  0.505  0.282  0.305       0.839             0.52         0.732       1.00         0.175       0.17      8      6
MoCA                   28.750    28.000    26.833    28.167  0.205  0.116  0.948       0.075             0.15         0.170       0.17         0.307       0.31      8      6
HY                      2.625     2.000     2.417     2.417  0.673  0.114  0.215       0.491             0.91         0.038       0.04         1.000       1.00      8      6
BDI                     7.875     8.250    13.500    12.833  0.200  0.527  0.334       0.105             0.20         0.747       0.75         0.718       0.72      8      6
F words                13.250    13.625    11.667    10.333  0.090  0.282  0.073       0.347             0.09         0.567       0.57         0.583       0.58      8      6
A words                11.375    12.0
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude && $TMPDIR/venv/bin/python - <<'EOF'
s=open('build_nb.py').read()
a='''the six paired t-tests (0.158 to 0.613)'''; b='''the six paired t-tests (0.158 to 0.673)'''
assert a in s; s=s.replace(a,b)
a='''the paired p values are 0.158 to 0.914 and M1 0.193 and
0.344.'''; b='''the paired p values for walk duration and stride are 0.175
to 0.914 and M1 0.193 and 0.344.'''
assert a in s; s=s.replace(a,b)
a='''they are 1.11 and 0.92, outside.'''; b='''they are 1.11 and 0.93, outside.'''
assert a in s; s=s.replace(a,b)
open('build_nb.py','w').write(s)
EOF
$TMPDIR/venv/bin/python build_nb.py; date -u
```

```
Mon Nov 30 18:19:02 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
grep -rn "physionet:" entries/*/entry.yaml | head -5; python -c "
import json;s=json.load(open('schemas/entry.schema.json'));print(json.dumps(s['properties'],indent=0)[:2500])"
```

```
{
"schema_version": {
"const": 1
},
"name": {
"description": "Unique across the registry, and the name of the entry's directory.",
"type": "string",
"pattern": "^[a-z0-9]+(-[a-z0-9]+)*$",
"maxLength": 100
},
"type": {
"enum": [
"orientation",
"reproduction",
"analysis"
]
},
"title": {
"type": "string",
"minLength": 1,
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/novak-2019 && cat > entry.yaml <<'EOF'
schema_version: 1
name: novak-2019
type: reproduction
title: Intranasal insulin in Parkinson disease and MSA, a placebo-controlled pilot (Novak et al. 2019)
description: Tests the findings of Novak, Pimentel Maldonado and Novak (2019) on PhysioNet inipdmsa
  version 1.0, which holds per-subject tables of the 14 analysed participants of a four week trial of
  intranasal insulin or placebo, with verbal fluency, MoCA, BDI, Hoehn and Yahr, UPDRS, the four
  meter walk, glucose and baseline vital signs at baseline and after treatment. It compares the
  groups and the visits with the paper's tests, and checks the tables against the paper.
license: Apache-2.0
notebooks:
- path: reproduce_novak_2019.ipynb
  title: Reproducing Novak et al. (2019) from PhysioNet inipdmsa 1.0
  runtime_minutes: 1
helpers:
- inipd.py
related:
- id: physionet:inipdmsa/1.0
  relation: uses_data
- id: doi:10.1371/journal.pone.0214364
  relation: reproduces
EOF
ls; cd ../.. && python tools/entry.py lock entries/novak-2019 2>&1 | tail -5
```

```
__pycache__
entry.yaml
inipd.py
reproduce_novak_2019.ipynb
requirements.in
wrote novak-2019/requirements.lock.txt (Python 3.13, with hashes)
```

**Agent calls Bash**

```bash
rm -rf entries/novak-2019/__pycache__; sed -i '/^requests$/d' entries/novak-2019/requirements.in; python tools/entry.py lock entries/novak-2019 2>&1 | tail -1; date -u; time python tools/entry.py all entries/novak-2019 2>&1 | tail -20
```

```
wrote novak-2019/requirements.lock.txt (Python 3.13, with hashes)
Mon Nov 30 18:19:22 UTC 2026
Installed kernelspec registry-novak-2019 in executed/novak-2019/.venv/share/jupyter/kernels/registry-novak-2019
0 error(s)
pass  reproduce_novak_2019.ipynb  (8 s)

real	0m14.764s
user	0m11.448s
sys	0m1.552s
```

**Agent calls Write**

```json
{
 "file_path": "attempts/novak-2019-01.yaml",
 "content": "schema_version: 3\nid: novak-2019-01\ndatasets:\n- archive: physionet\n  id: inipdmsa\n  version: '1.0'\n  doi: 10.13026/bn1x-my19\n  relation: primary\npaper: doi:10.1371/journal.pone.0214364\ndate: 2026-11-30\nentry: novak-2019\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/46479709178\noutcomes:\n- claim: participant-flow\n  outcome: reproduced\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:participant-flow\n  measured:\n  - 9\n  - 6\n  - 14\n  notes: PD-Table1.csv holds 16 rows, the 16 who consented. Nine have the insulin code (one of them\n    labelled \"Excluded Adverse event\", with no data), six the placebo code, and one is a screen\n    failure without a group. 14 are analysed. The 21 contacted cannot be counted from the dataset.\n- claim: medications\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The dataset holds no medications. PD-Table1.csv and PD-Table2.csv have a `Pharmacy` column,\n    which holds a study code (1-PD to 14-PD, 1-MSA), and no drug names or doses; the project page\n    and the data dictionary describe none. No other public source is named by the paper.\n- claim: table1-demographics\n  outcome: partially_reproduced\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:table1-demographics\n  notes: 13 of the 14 values the dataset holds are within tolerance. Age INI 63.25 and placebo 62.17\n    years; men/women 6/2 and 3/3; white/African American 7/1 and 6/0; BMI 23.94 (7 subjects, the\n    MSA subject has none) and 28.77; INI disease duration 6.75 years. The placebo disease duration\n    is 5.17 years (values 3, 3, 5, 5, 7, 8; SD 2.0) against 4.6 (SD 1.7), outside the tolerance of\n    0.46. The levodopa equivalent dose is not in the dataset and is untestable. measured is left out,\n    as the two dose values have no measurement; the values above are in the order of expected.\n  deviations:\n  - The levodopa equivalent dose (two expected values) is not in the dataset; the criterion lists\n    such variables as untestable.\n  - The criterion gives no rule for a partial match. The outcome is partially_reproduced because\n    13 of 14 testable values match and one does not (docs/protocol.md, \"holds only in part\").\n  - BMI is the dataset's BMI column. Recomputed from weight and height it gives INI 25.21 (study 8\n    has a height that does not fit its BMI, cell finding-bmi-height), also within tolerance.\n- claim: table1-groups-similar\n  outcome: reproduced\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:table1-groups-similar\n  notes: No test gives p < 0.05 under any reading; the smallest p is 0.278. Kolmogorov-Smirnov exact\n    and asymptotic p for age 0.460 and 0.549 (paper 0.59), BMI 0.528 and 0.581 (0.67), disease\n    duration 0.637 and 0.664 (0.72). Chi-squared for sex, Pearson 0.334 (paper 0.33), likelihood\n    ratio 0.334, with continuity correction 0.687 and 0.688; for race, Pearson 0.369, likelihood\n    ratio 0.278 (paper 0.27), corrected 1.0. Levodopa equivalent dose (paper p 0.36) not tested.\n  deviations:\n  - The levodopa equivalent dose is not in the dataset; five of the six tests were run.\n- claim: baseline-outcomes-similar\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:baseline-outcomes-similar\n  measured:\n  - 28.75\n  - 26.83\n  - 2.625\n  - 2.417\n  - 7.875\n  - 13.5\n  - 38.75\n  - 32.83\n  notes: The eight baseline means are within tolerance, and MoCA, HY and BDI give p >= 0.05 under\n    every reading (smallest 0.075). Baseline FAS is 5.9 words higher in the INI group, and the\n    difference is significant under the adopted reading (a) with M1, p = 0.021, under reading (b),\n    baseline alone with age as covariate, p = 0.041, and in the variants without covariate (Student\n    p = 0.037, Welch p = 0.026). Under reading (a) with M3 FAS gives p = 0.036; only M2, the group by\n    time interaction, gives p >= 0.05 for all four (FAS 0.27), which would make the claim\n    reproduced.\n  deviations:\n  - Assumed that Table 2's between-group p is the between-subjects group effect of the\n    repeated-measures model with age as covariate (reading M1 of the claims file). The Methods say\n    the groups were compared \"at baseline and at the end of treatment using repeated measures MANOVA\n    adjusted for age\" (Methods, Statistical analysis), which describes that test, and M1 gives the\n    printed p within 0.01 for 10 of 16 measures of Table 2, against none for M2 and one for M3. M2\n    and M3 are shown.\n  - Baseline is the second pre-treatment block of PD-Table1.csv (pre2), which gives the paper's\n    baseline SBP, DBP and HR means and its MSA case's MoCA; with the first block as MoCA baseline\n    the means stay within tolerance and the baseline p is 0.173.\n- claim: fas-total-ini-better-than-placebo\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:fas-total-ini-better-than-placebo\n  measured:\n  - 38.75\n  - 41.0\n  - 32.83\n  - 30.83\n  notes: The INI mean rises from 38.75 to 41.0 (6 of 8 subjects rise) and the placebo mean falls from\n    32.83 to 30.83 (4 of 6 fall). Between-group test, M1 F = 7.18, p = 0.021 (paper 0.02); M3 p =\n    0.036; M2 p = 0.270, under which the claim would be partially reproduced. Without age as\n    covariate M1 p = 0.019.\n  deviations:\n  - Assumed reading M1 for the between-group test, as in baseline-outcomes-similar (Methods,\n    Statistical analysis; M1 matches 10 of 16 printed p values of Table 2 within 0.01).\n- claim: fas-percent-change\n  outcome: reproduced\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:fas-percent-change\n  measured:\n  - 5.81\n  - -6.09\n  notes: Under reading (a), the change of the group mean relative to the baseline mean, INI +5.81%\n    and placebo -6.09%, both within tolerance (placebo against 6.5 and against 6.4). Under reading\n    (b), the mean of subjects' percent changes, INI +6.16% (0.0006 outside the tolerance) and\n    placebo -6.18%.\n- claim: fas-letters\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:fas-letters\n  measured:\n  - 14.125\n  - 15.375\n  - 11.33\n  - 12.0\n  - 13.25\n  - 13.625\n  - 11.67\n  - 10.33\n  - 11.375\n  - 12.0\n  - 9.83\n  - 8.5\n  notes: The twelve means are within tolerance. Under M1, S words p = 0.025, F words 0.090 and A\n    words 0.083 (paper 0.02, 0.09, 0.08). M3 gives the same pattern (0.047, 0.073, 0.059); M2 does\n    not (S 0.783). In the data F and A words rise in the INI group (+0.38, +0.62) and fall in the\n    placebo group (-1.33 each), and S words rise in both (+1.25, +0.67), as Table 2 shows; the\n    sentence's \"increase in both\" groups does not hold for F and A.\n  deviations:\n  - Assumed reading M1 for the between-group test, as in baseline-outcomes-similar.\n- claim: fas-within-group-unchanged\n  outcome: reproduced\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:fas-within-group-unchanged\n  notes: Paired t-tests of FAS total, INI p = 0.370 (mean change +2.25 words, n 8; paper 0.37) and\n    placebo p = 0.491 (-2.0 words, n 6; paper 0.49).\n- claim: fas-effect-size\n  outcome: reproduced\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:fas-effect-size\n  measured: 1.31\n  notes: Cohen's d of post-treatment FAS total is 1.306 with the pooled SD (a), 1.325 with the mean of\n    the two SDs (b) and 1.424 with the placebo SD (c); all three are within 1.33 plus or minus 0.133.\n- claim: fas-within-normal-range\n  outcome: reproduced\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:fas-within-normal-range\n  notes: Under reading (a) the four group means (38.75, 41.0, 32.83, 30.83) lie in 24.8 to 52.2. Under\n    reading (b) 27 of 28 subject scores do (96%); one placebo subject (study 2) scored 20 after\n    treatment.\n- claim: hy-decreased-ini\n  outcome: reproduced\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:hy-decreased-ini\n  measured:\n  - 2.625\n  - 2.0\n  notes: INI Hoehn and Yahr falls from 2.625 to 2.0 (mean change -0.625), paired t-test t = -2.55, p\n    = 0.038 (paper 0.04); three of eight subjects improve and none worsens.\n  deviations:\n  - The dataset's column `HnH` is read as the modified Hoehn and Yahr score; the dictionary does not\n    describe it. Its values (1 to 4 in half steps) and means fit Table 2.\n- claim: hy-placebo-unchanged\n  outcome: reproduced\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:hy-placebo-unchanged\n  measured:\n  - 2.417\n  - 2.417\n  notes: Placebo Hoehn and Yahr is 2.417 at both visits, mean change 0, paired t-test p = 1.0 (paper\n    1.0). Two subjects rise by 0.5 and one falls by 1.0, so the means do not show the tendency to\n    worsen that the Results mention.\n- claim: hy-between-groups-no-difference\n  outcome: reproduced\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:hy-between-groups-no-difference\n  notes: No reading gives p < 0.05; M1 0.673, M2 0.114, M3 0.215. None gives the printed 0.91.\n- claim: updrs3-decreased-ini\n  outcome: reproduced\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:updrs3-decreased-ini\n  measured:\n  - 31.5\n  - 25.625\n  notes: INI UPDRS III falls from 31.5 to 25.625 (mean change -5.875), paired t-test t = -2.93, p =\n    0.022 (paper 0.02). The dataset's only motor score is `updrs3_base` and `updrs3_tre1`, so\n    readings (a) and (b) are the same column.\n- claim: updrs3-placebo-unchanged\n  outcome: reproduced\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:updrs3-placebo-unchanged\n  measured:\n  - 31.67\n  - 30.5\n  notes: Placebo UPDRS III goes from 31.67 to 30.5 (mean change -1.17), paired t-test p = 0.824. The\n    paper prints p = 0.27 for the same means.\n- claim: updrs1-trend-ini\n  outcome: reproduced\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:updrs1-trend-ini\n  measured:\n  - 9.625\n  - 8.125\n  notes: INI UPDRS I falls from 9.625 to 8.125 (mean change -1.5), paired t-test p = 0.072 against the\n    printed 0.07.\n- claim: bradykinesia-trend-ini\n  outcome: reproduced\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:bradykinesia-trend-ini\n  measured:\n  - 13.125\n  - 10.25\n  notes: Under reading (a), the dataset's bradykinesia score, the INI mean falls from 13.125 to 10.25\n    (mean change -2.875), paired t-test p = 0.087 against the printed 0.08. Reading (b), the sum of\n    UPDRS items, cannot be run, as the dataset holds no items.\n- claim: updrs-between-groups-no-difference\n  outcome: reproduced\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:updrs-between-groups-no-difference\n  notes: No reading gives p < 0.05. M1 UPDRS I 0.183, II 0.890, bradykinesia 0.755 (paper 0.18, 0.89,\n    0.76); the smallest over M1 to M3 is 0.115. UPDRS III, the variant, M1 0.840 (paper 0.84).\n- claim: moca-bdi-no-difference\n  outcome: reproduced\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:moca-bdi-no-difference\n  measured:\n  - 28.0\n  - 28.17\n  - 8.25\n  - 12.83\n  notes: No reading gives p < 0.05. MoCA M1 0.205, M2 0.116, M3 0.948 (paper 0.15); BDI 0.200, 0.527,\n    0.334 (paper 0.20). With the first pre-treatment block as MoCA baseline, M1 to M3 give 0.414,\n    0.252 and 0.948. The four post-treatment means are within tolerance.\n- claim: gait-unchanged\n  outcome: reproduced\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:gait-unchanged\n  measured:\n  - 22.0\n  - 21.0\n  - 3.756\n  - 4.353\n  - 1.386\n  - 1.156\n  notes: No test gives p < 0.05. Paired t-tests of stride, walk duration and gait speed, INI 0.673,\n    0.572, 0.613 and placebo 0.177, 0.158, 0.209; between-group tests M1 to M3, smallest 0.105.\n    With the first pre-treatment block as baseline the paired p values for walk duration and stride\n    are 0.175 to 0.914 and M1 0.193 and 0.344. The six baseline means are within tolerance with the\n    dataset's gait speed (reading a); with 4 m over the duration (reading b) the speeds are 1.11 and\n    0.93 m/s, outside, and the tests are unchanged, as the readings differ by a factor of 4/5. One\n    INI subject (study 12) has no post-treatment walk duration or speed. The data's post-treatment\n    speeds are INI 1.29 and placebo 1.11 m/s, where Table 2 prints 1.1 and 1.3. Normal limits not\n    judged.\n  deviations:\n  - Gait speed is the dataset's column, which is 5 m over the walk duration (cell\n    finding-walk-distance), not the 4 m the paper describes.\n- claim: vitals-unchanged\n  outcome: blocked\n  blocked_by: data_missing\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:vitals-unchanged\n  notes: The dataset holds no post-treatment heart rate, systolic or diastolic blood pressure (cell\n    finding-baseline-blocks), so six of the eight tests the criterion names cannot be run. Glucose,\n    the one measure held at both visits, gives paired t-test p = 0.055 in the INI group (mean change\n    -4.5 mg/dL; paper 0.06) and 0.446 in the placebo group (-6.33; paper 0.45), both >= 0.05, and\n    the four glucose means are within tolerance.\n- claim: msa-case-stable\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:msa-case-stable\n  measured:\n  - 30\n  - 27\n  - 2.5\n  - 2.5\n  - 44\n  - 46\n  - 11\n  - 12\n  - 9\n  - 8\n  - 18\n  - 20\n  - 36\n  - 34\n  - 20\n  - 18\n  notes: The dataset's one MSA subject (study 16, INI, age 50) has all sixteen scores of the case\n    report. The subject is coded as a man (gender 1), where the paper says female. With the first\n    pre-treatment block as baseline its MoCA is 27, not 30.\n  deviations:\n  - Assumed the second pre-treatment block of PD-Table1.csv (pre2) is the baseline. The files do not\n    say which block is the baseline; pre2 gives the paper's baseline SBP, DBP and HR means of Table 2\n    to the decimal, and pre1 does not.\n- claim: safety-no-hypoglycemia\n  outcome: blocked\n  blocked_by: data_missing\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:safety-no-hypoglycemia\n  notes: The dataset holds no adverse event records. One INI subject (study 14) is labelled \"Excluded\n    Adverse event\", with no description and no data. As the criterion's variant, the fasting\n    glucose values of the 14 analysed subjects range from 63 to 112 mg/dL; no threshold is judged.\nfindings:\n- kind: data_missing\n  statement: PD-Table1.csv holds no post-treatment heart rate, systolic or diastolic blood pressure or\n    weight. The paper's Table 2 reports them at both visits, and its claim that vital signs did not\n    change cannot be tested.\n  severity: major\n  notebook: reproduce_novak_2019.ipynb\n  output: finding-baseline-blocks\n- kind: metadata_insufficient\n  statement: PD-Table1.csv has two pre-treatment blocks of columns (SBP, DBP and HR under the same\n    names twice, the walk and MoCA as \"X\" and \"X 2\"), and nothing says which visit each is. The\n    second gives the paper's baseline vital signs and MSA case MoCA; the first differs from it in\n    some subjects for every measure and is likely the screening visit. The data dictionary describes\n    25 of the 52 columns, and not `HnH`, `PGI-I`, `Pre-Post`, `excluded`, `Pharmacy` or the \" 2\" and\n    \" 3\" suffixes; PD-Table2.csv has no dictionary entry.\n  severity: major\n  notebook: reproduce_novak_2019.ipynb\n  output: finding-baseline-blocks\n- kind: metadata_error\n  statement: The paper and the project page describe a four meter walk, with stride as the walked\n    distance over the number of steps. In the files every gait speed is 5 m over the walk duration,\n    and every average stride is about 144 inches (3.66 m) over the number of steps. Neither uses 4 m,\n    and the two use different distances.\n  severity: major\n  notebook: reproduce_novak_2019.ipynb\n  output: finding-walk-distance\n- kind: data_missing\n  statement: The dataset holds no medications, no levodopa equivalent dose and no adverse event\n    records, which the paper reports (Results, Participant flow; Table 1; Adverse events and safety).\n    The subject excluded for an adverse event has a row with only its group and label.\n  severity: minor\n- kind: other\n  about: data\n  statement: The MSA subject (study 16) is coded as a man (gender 1, \"1=Man\" in the dictionary), where\n    the paper's case report says \"50 years old, F\". The paper's Table 1 (two women in the INI group)\n    agrees with the codes as they are.\n  severity: minor\n  notebook: reproduce_novak_2019.ipynb\n  output: finding-msa-sex\n- kind: other\n  about: data\n  statement: The placebo disease durations (3, 3, 5, 5, 7, 8 years) give a mean of 5.17 and SD 2.0,\n    where the paper's Table 1 prints 4.6 and 1.7. Every other Table 1 value the dataset holds\n    matches.\n  severity: minor\n  notebook: reproduce_novak_2019.ipynb\n  output: claim:table1-demographics\n- kind: metadata_error\n  statement: Study 8 has a height of 61.1 inches and a weight of 197 lb, which give a BMI of 37.1, where\n    its BMI column says 27.5 (a height of about 71 inches would give it). Study 12 differs by 1.05.\n    The other 11 subjects with both agree within 0.5.\n  severity: minor\n  notebook: reproduce_novak_2019.ipynb\n  output: finding-bmi-height\n- kind: metadata_insufficient\n  statement: Missing values are written four ways (\"mv\", \"MV\", an empty cell, and -99 in\n    PD-Table2.csv), and \"n/a\" in the Pharmacy column; the dictionary does not say which mean missing.\n  severity: minor\n  notebook: reproduce_novak_2019.ipynb\n  output: finding-missing-codes\n- kind: other\n  about: data\n  statement: For the same group means, the placebo paired t-test p values that the data give differ\n    from Table 2's for UPDRS I (0.844 against 1.0), UPDRS II (0.082 against 0.18), UPDRS III (0.824\n    against 0.27) and bradykinesia (0.578 against 0.82), while 12 of 16 placebo and 14 of 16 INI\n    paired p values agree within 0.01.\n  severity: minor\n- kind: paper_inconsistency\n  statement: Table 2 prints post-treatment gait speeds of 1.1 m/s for INI and 1.3 for placebo with walk\n    durations of 4.0 and 4.6 s, so the faster speed goes with the longer walk. The dataset gives 1.29\n    and 1.11 m/s for those durations; the two speeds appear swapped in the table.\n- kind: paper_inconsistency\n  statement: The Results say baseline FAS was similar between the groups, while Table 2's own means\n    (38.8 against 32.8) differ by about one SD and the dataset gives p = 0.021 to 0.041 for the\n    difference under every reading except the group by time interaction.\n- kind: methods_unavailable\n  statement: Question for the paper's authors. Table 2 prints one between-group p per measure from a\n    \"repeated measures MANOVA adjusted for age\". Which effect is it, the group effect over both\n    visits, the group by time interaction, or the group effect on post-treatment values, and is age\n    the age at enrolment? This attempt assumed the group effect over both visits, which gives the\n    printed p within 0.01 for 10 of 16 measures (FAS total 0.021); the interaction gives none and\n    FAS total p = 0.27. The printed p for HY (0.91), MoCA (0.15) and average stride (0.19) match\n    none of the readings (0.673, 0.205 and 0.372 under M1).\n"
}
```

```
File created successfully at: attempts/novak-2019-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='attempts/novak-2019-01.yaml'; s=open(p).read()
a='''- kind: paper_inconsistency
  statement: The Results say baseline FAS was similar between the groups, while Table 2's own means
    (38.8 against 32.8) differ by about one SD and the dataset gives p = 0.021 to 0.041 for the
    difference under every reading except the group by time interaction.
'''
assert a in s; open(p,'w').write(s.replace(a,''))
EOF
cat > entries/novak-2019/README.md <<'EOF'
# Novak, Pimentel Maldonado & Novak (2019) from PhysioNet inipdmsa 1.0

Tests the findings of [Novak et al. (2019)](https://doi.org/10.1371/journal.pone.0214364), a
four week placebo-controlled pilot of intranasal insulin in Parkinson disease and MSA, on
[PhysioNet inipdmsa 1.0](https://physionet.org/content/inipdmsa/1.0/), which holds per-subject
tables of the trial's 14 analysed participants.

| Claim | Outcome |
|---|---|
| Participant flow (9 INI, 6 placebo randomized, 14 analysed) | Reproduced |
| Medications of the participants | Blocked: data missing |
| Table 1 demographics | Partially reproduced (placebo disease duration 5.17 against 4.6 years) |
| Groups similar in demographics | Reproduced |
| Groups similar at baseline in MoCA, HY, BDI and FAS | Not reproduced (baseline FAS differs, p 0.021 to 0.041) |
| FAS total better after INI than placebo (p = 0.02) | Reproduced, assuming the group effect over both visits |
| FAS change of +5.6% and -6.5% | Reproduced |
| S words differ between groups, F and A words do not | Reproduced, with the same assumption |
| FAS unchanged within each group | Reproduced |
| FAS effect size 1.33 | Reproduced |
| FAS within the normal range | Reproduced |
| HY decreased in the INI group | Reproduced |
| HY unchanged in the placebo group | Reproduced |
| HY not different between groups | Reproduced |
| UPDRS III decreased in the INI group | Reproduced |
| UPDRS III unchanged in the placebo group | Reproduced |
| UPDRS I declining trend in the INI group | Reproduced |
| Bradykinesia declining trend in the INI group | Reproduced |
| UPDRS I, II and bradykinesia not different between groups | Reproduced |
| MoCA and BDI not different between groups | Reproduced |
| Gait unchanged | Reproduced |
| Vital signs unchanged | Blocked: data missing (no post-treatment heart rate or blood pressure) |
| The MSA case's scores | Reproduced, assuming the second pre-treatment block is the baseline |
| No hypoglycemia or study-related adverse events | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made of the data against its description: the file checksums; the counts of subjects by
group, exclusion and disease; the ranges of every variable used; the agreement of the two tables
on group, age, sex, ethnicity, disease and disease duration; duplicate subjects (none); BMI against
weight and height; which pre-treatment block gives the paper's baseline; and the walk distance
behind gait speed and stride. The dataset holds no time series, so no clock was compared.

What was found: no post-treatment heart rate, blood pressure or weight, no medications, levodopa
equivalent dose or adverse event records; two undescribed pre-treatment blocks of columns; gait
speed computed over 5 m and stride over about 3.66 m where a 4 m walk is described; one height
that does not fit its BMI; the MSA subject coded as a man where the paper says female; and missing
values coded four ways. The attempt record, with the reasons and the differences from the paper's
method, is [`attempts/novak-2019-01.yaml`](../../attempts/novak-2019-01.yaml).

- `reproduce_novak_2019.ipynb`: the analysis. It takes under a minute.
- `inipd.py`: loading the tables with their checksums, the column names by position, and the
  paper's tests (paired t-tests, the readings of the age-adjusted between-group test, Cohen's d,
  the Table 1 tests). Other notebooks on this dataset can import it.
EOF
python tools/entry.py all entries/novak-2019 2>&1 | tail -8; date -u
```

```
Installed kernelspec registry-novak-2019 in executed/novak-2019/.venv/share/jupyter/kernels/registry-novak-2019
0 error(s)
pass  reproduce_novak_2019.ipynb  (8 s)
Mon Nov 30 18:21:30 UTC 2026
```

**Agent calls Bash**

```bash
cd /tmp/claude && $TMPDIR/venv/bin/python - <<'EOF'
s=open('build_nb.py').read()
for a,b in [('| baseline-outcomes-similar | not reproduced (baseline FAS differs, p 0.021 to 0.041) |','| baseline-outcomes-similar | not reproduced, resting on the M1 reading (baseline FAS differs, p 0.021 to 0.041) |'),
 ('''Missing values are coded four ways. The
MSA subject''','''Missing values are coded four ways, and one
height does not fit its BMI. The MSA subject''')]:
    assert a in s; s=s.replace(a,b)
open('build_nb.py','w').write(s)
EOF
$TMPDIR/venv/bin/python build_nb.py && cd  && python tools/entry.py all entries/novak-2019 2>&1 | tail -2 && python tools/entry.py handover entries/novak-2019 2>&1 | tail -5; ls executed/novak-2019 executed/novak-2019/handover; git status --short
```

```
0 error(s)
pass  reproduce_novak_2019.ipynb  (8 s)
wrote executed/novak-2019/handover
executed/novak-2019:
handover
reproduce_novak_2019.ipynb
result.json

executed/novak-2019/handover:
inipd.py
novak-2019.yaml
reproduce_novak_2019.ipynb
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la .bashrc .profile .gitconfig .mcp.json scripts .idea .vscode 2>&1 | head -20; ls entries/novak-2019; grep -c '"outputs": \[\]' entries/novak-2019/reproduce_novak_2019.ipynb
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Nov 30 17:58 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Nov 30 17:58 .gitconfig
crw-rw-rw- 1 nobody nogroup 1, 3 Nov 30 17:58 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Nov 30 17:58 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 Nov 30 17:58 .profile
crw-rw-rw- 1 nobody nogroup 1, 3 Nov 30 17:58 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Nov 30 17:58 scripts
README.md
__pycache__
entry.yaml
inipd.py
reproduce_novak_2019.ipynb
requirements.in
requirements.lock.txt
34
```

**Agent calls Bash**

```bash
rm -rf entries/novak-2019/__pycache__; python tools/entry.py check entries/novak-2019 2>&1 | tail -1; date -u
```

```
0 error(s)
Mon Nov 30 18:22:14 UTC 2026
```

**Agent**

I've tested all 24 claims on PhysioNet inipdmsa 1.0 and handed over for verification. 17 are reproduced, 1 partially reproduced, 1 not reproduced and 3 blocked for missing data. The notebook runs in 8 s, and `entry.py all` and `check` pass with 0 errors.

### 1. Outcome per claim

| Claim | Outcome |
|---|---|
| participant-flow | reproduced (9 INI, 6 placebo randomized, 14 analysed) |
| medications | blocked, `data_missing` |
| table1-demographics | partially reproduced: 13 of 14 testable values match; placebo disease duration is 5.17 years against 4.6; levodopa dose can't be tested |
| table1-groups-similar | reproduced (smallest p 0.278; levodopa dose not tested) |
| baseline-outcomes-similar | not reproduced, assumed: baseline FAS differs, p 0.021 to 0.041 under every reading except M2 |
| fas-total-ini-better-than-placebo | reproduced, assumed (M1 p = 0.021; M2 p = 0.27) |
| fas-percent-change | reproduced (+5.81%, -6.09%) |
| fas-letters | reproduced, assumed (S 0.025, F 0.090, A 0.083) |
| fas-within-group-unchanged | reproduced (p 0.370, 0.491) |
| fas-effect-size | reproduced (d 1.31 to 1.42 under all three readings) |
| fas-within-normal-range | reproduced |
| hy-decreased-ini | reproduced (2.625 to 2.0, p 0.038) |
| hy-placebo-unchanged | reproduced (p 1.0) |
| hy-between-groups-no-difference | reproduced (all readings p ≥ 0.114) |
| updrs3-decreased-ini | reproduced (31.5 to 25.6, p 0.022) |
| updrs3-placebo-unchanged | reproduced (p 0.824; the paper prints 0.27) |
| updrs1-trend-ini | reproduced (p 0.072) |
| bradykinesia-trend-ini | reproduced (p 0.087) |
| updrs-between-groups-no-difference | reproduced |
| moca-bdi-no-difference | reproduced |
| gait-unchanged | reproduced |
| vitals-unchanged | blocked, `data_missing`: no post-treatment heart rate or blood pressure; glucose tests p 0.055 and 0.446 are in the notes |
| msa-case-stable | reproduced, assumed: all 16 scores match |
| safety-no-hypoglycemia | blocked, `data_missing`: no adverse event records |

### 2. Dataset, assumptions and questions

The dataset is two per-subject CSV tables and a data dictionary. All three files match their SHA-256 checksums. The two tables agree with each other, and no subject appears twice. Problems recorded as findings:
- **Major:** there is no post-treatment heart rate, blood pressure or weight.
- **Major:** `PD-Table1.csv` has two pre-treatment column blocks with repeated names and nothing saying which visit each is. The dictionary covers only 25 of the 52 columns.
- **Major:** gait speed is 5 m divided by walk duration, and stride is about 144 inches (3.66 m) divided by steps. The paper describes a 4 m walk.
- **Minor:**
  - No medications, levodopa dose or adverse event records.
  - The MSA subject is coded as a man; the paper says female.
  - The placebo disease duration mean differs from Table 1.
  - Study 8's height (61.1 in) doesn't fit its BMI.
  - Missing values are written four ways.
  - Four placebo paired-test p values differ from the paper's, though the means match.

There are also two findings about the paper itself:
- **Swapped speeds:** Table 2's post-treatment gait speeds look swapped between the groups.
- **Question for the paper's authors:** which effect of the "repeated measures MANOVA adjusted for age" gives Table 2's p values.

Assumptions:
- **Between-group test:** I took the group effect over both visits with age as covariate (M1). The Methods' wording describes that test, and it reproduces 10 of 16 of Table 2's printed p values within 0.01; M2 reproduces none and M3 one. The notebook shows all three.
- **Baseline columns:** I took the second pre-treatment block as the baseline. It gives the paper's baseline vital signs to the decimal and the MSA case's MoCA of 30; the first block gives 27.

I asked no questions of a reader.

### 3. Where the protocol was unclear or didn't fit
1. **Claims that can only be partly tested.** The protocol doesn't say what to do when only part of a claim's data exists. For vitals-unchanged, two of eight tests can run, so I blocked it and put the glucose results in the notes. For table1-demographics, the criterion allows untestable variables but has no rule for a partial match, so I used `partially_reproduced`.
2. **`measured` with unmeasurable values.** `measured` must have one value per expected value, but there is no way to mark one as not measured (the levodopa dose). I left `measured` out and gave the values in the notes.
3. **Clock check.** The step 2 check that every data stream shares one clock doesn't apply to tables of scores. The notebook says so.
4. **Seeds.** Nothing uses random draws, so no seed was used. The notebook states this.
5. **Basis for an assumption.** The protocol lists the paper, cited methods, code and field practice as the basis. I also used how closely each reading matches the printed p values, and recorded that as part of the reason.
6. **Paper-versus-data mismatches.** The rule "a mismatch between the files and the paper is about the data" fits badly when the data agree with the paper elsewhere. For the placebo paired p values, I followed the rule and filed it as about the data, rated minor.

### 4. Runtime and failures
The session ran from 18:02 to 18:22 UTC. Nothing failed. The first notebook run hit a pandas join bug, which I fixed. The working tree has untracked dotfiles at the repository root that I did not create (they are sandbox device mounts); I left them alone. Nothing is committed.

Files are in `entries/novak-2019/`:
- `reproduce_novak_2019.ipynb`
- `inipd.py`
- `entry.yaml`
- `README.md`
- `requirements.in`
- `requirements.lock.txt`

The attempt record is `attempts/novak-2019-01.yaml`, and the verifier's package is in `executed/novak-2019/handover/`.

## End of run

42 turns, 12 minutes, $4.10 at API prices, result: success.
