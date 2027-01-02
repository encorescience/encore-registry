# shao-2024 · recorder · run 53342596979

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py shao-2024; ls -la transcripts/shao-2024 summaries | head -60; wc attempts/shao-2024-01.yaml claims/shao-2024.yaml transcripts/shao-2024/*-report.md; grep -n -B5 -A40 ds005529 targets/dandisets.json | head -120
```

**Agent calls Bash**

```bash
cat claims/shao-2024.yaml
```

```
<persisted-output>
Output too large (40.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1d005b7d-6da3-4ff7-8a40-e6f2b3830533/tool-results/bx8pntgnb.txt

Preview (first 2KB):
== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/shao-2024-01.yaml
```

```
<persisted-output>
Output too large (78.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1d005b7d-6da3-4ff7-8a40-e6f2b3830533/tool-results/bf8a9c6d1.txt

Preview (first 2KB):
# Claims for "Age-related decline in blood-brain barrier function is more pronounced in males than
# females in parietal and temporal regions" (eLife, 2024), doi:10.7554/elife.96155 (shao-2024), whose
# data are in OPENNEURO:ds005529.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read. The full text as served by PubMed Central (PMC11534331, JATS flattened, in
# paper/10.7554-elife.96155.txt): main text, Methods and all figure legends. The supplement,
# Supplementary file 1 (supp-elife-96155-supp1.docx), tables a to f, in full. No PDF was supplied, so no
# figure image was seen, and what only a figure shows is described from its legend. Values taken
# from tables 1a to 1f are in the docx only. To check them, extract its text and give it to
# tools/claims_check.py as a second text.
#
# Code. The paper links no analysis code. Its Data availability section names a reconstruction
# toolbox (LOFT BBB toolbox, loft-lab.org/index-5.html), sent on request under a material transfer
# agreement. The page describes it as making ATT, CBF and kw maps from raw DP-pCASL data. It was not
[... 12 more lines not kept]
```

```
<persisted-output>
Output too large (115.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1d005b7d-6da3-4ff7-8a40-e6f2b3830533/tool-results/bxndcf0mf.txt

Preview (first 2KB):
schema_version: 3
id: shao-2024-01
datasets:
- archive: openneuro
  id: ds005529
  version: 1.0.1
  doi: 10.18112/openneuro.ds005529.v1.0.1
  relation: primary
paper: doi:10.7554/elife.96155
date: 2027-01-02
entry: shao-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/shao-2024/*-report.md
```

```
<persisted-output>
Output too large (40.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1d005b7d-6da3-4ff7-8a40-e6f2b3830533/tool-results/bx9tgmoa8.txt

Preview (first 2KB):
The attempt on Shao et al. (2024) is finished: all 39 claims were tested and none is blocked. 18 are reproduced, 18 partially reproduced and 3 not reproduced. The entry is locked, its clean run passed, `tools/entry.py check` gives 0 errors, and the handover is built. Nothing is committed or pushed.

## 1. Outcomes

`A` means the outcome rests on an assumption. `S` means it changes with the random seed.

| Claim | Outcome | Key numbers (paper in brackets) |
|---|---|---|
| fig1b-gm-kw-decline-after-62 | partial | -0.82 per year after 62 (-0.82) |
| fig1b-gm-kw-no-sex-difference | **not reproduced** | significant age x sex term in 24 of 24 readings |
| fig1c-gm-att-longer-in-males | partial | +90 ms (83) |
| fig1c-gm-att-rise-after-36 | partial | 5.5 ms per year (5.55) |
| fig1d-gm-cbf-higher-in-females | partial | males -9.3 (-8.9) |
| fig1d-gm-cbf-decline-slows-after-22 | partial | -1.71, then -0.37 (-1.39, -0.39) |
| fig2a-parietal-kw-age-by-sex | partial, A | -0.31 (-0.20) |
| fig2b-temporal-kw-age-by-sex | partial, A | -0.20 (-0.22) |
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1d005b7d-6da3-4ff7-8a40-e6f2b3830533/tool-results/bx9tgmoa8.txt",
 "allow_large": true
}
```

```
1	The attempt on Shao et al. (2024) is finished: all 39 claims were tested and none is blocked. 18 are reproduced, 18 partially reproduced and 3 not reproduced. The entry is locked, its clean run passed, `tools/entry.py check` gives 0 errors, and the handover is built. Nothing is committed or pushed.
2	
3	## 1. Outcomes
4	
5	`A` means the outcome rests on an assumption. `S` means it changes with the random seed.
6	
7	| Claim | Outcome | Key numbers (paper in brackets) |
8	|---|---|---|
9	| fig1b-gm-kw-decline-after-62 | partial | -0.82 per year after 62 (-0.82) |
10	| fig1b-gm-kw-no-sex-difference | **not reproduced** | significant age x sex term in 24 of 24 readings |
11	| fig1c-gm-att-longer-in-males | partial | +90 ms (83) |
12	| fig1c-gm-att-rise-after-36 | partial | 5.5 ms per year (5.55) |
13	| fig1d-gm-cbf-higher-in-females | partial | males -9.3 (-8.9) |
14	| fig1d-gm-cbf-decline-slows-after-22 | partial | -1.71, then -0.37 (-1.39, -0.39) |
15	| fig2a-parietal-kw-age-by-sex | partial, A | -0.31 (-0.20) |
16	| fig2b-temporal-kw-age-by-sex | partial, A | -0.20 (-0.22) |
17	| fig2c-mtl-kw-age-by-sex | partial, A | -0.15 (-0.15) |
18	| fig2d-hippocampus-kw-age-by-sex | partial, A | -0.19 (-0.14) |
19	| fig2e-phg-kw-age-by-sex | partial, A | -0.15 (-0.15) |
20	| fig2f-hippocampus-cbf-age-by-sex | partial, A, S | -0.10 (-0.10) |
[... 463 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1d005b7d-6da3-4ff7-8a40-e6f2b3830533/tool-results/bx8pntgnb.txt",
 "allow_large": true
}
```

```
1	== docs/pilot-notes/abramson-2023-01.md
2	# abramson-2023, Abramson et al. 2023
3	
4	Ten claims reproduced on the dataset, three partially and three not
5	reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
6	keeping cells, which the paper leaves open: all 12 combinations of its readings
7	were run, and where they differ the one whose counts are closest to the paper's
8	444 and 235 cells (acb) decides, as the claims file directs. Both verification
9	rounds agreed with all 16 outcomes and nothing was proposed after the second,
10	so there was no third round. It pins version 288013. The paper, Abramson,
11	Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
12	distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
13	Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
14	fixed distance, and reports that distance cells are the majority in
15	fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
16	claims were written from the version of record and the authors' code, without
17	the figure images, so counts printed only in figures are not held to a value.
18	Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
19	BK49's own dependence on session type could not. Cell type depends on session
20	type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 559 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/shao-2024-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: shao-2024-01
3	datasets:
4	- archive: openneuro
5	  id: ds005529
6	  version: 1.0.1
7	  doi: 10.18112/openneuro.ds005529.v1.0.1
8	  relation: primary
9	paper: doi:10.7554/elife.96155
10	date: 2027-01-02
11	entry: shao-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-21
20	  runner:
[... 1728 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/shao-2024.yaml",
 "allow_large": true
}
```

```
1	# Claims for "Age-related decline in blood-brain barrier function is more pronounced in males than
2	# females in parietal and temporal regions" (eLife, 2024), doi:10.7554/elife.96155 (shao-2024), whose
3	# data are in OPENNEURO:ds005529.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
5	# protocol as stated in docs/protocol.md (Reader).
6	#
7	# Text read. The full text as served by PubMed Central (PMC11534331, JATS flattened, in
8	# paper/10.7554-elife.96155.txt): main text, Methods and all figure legends. The supplement,
9	# Supplementary file 1 (supp-elife-96155-supp1.docx), tables a to f, in full. No PDF was supplied, so no
10	# figure image was seen, and what only a figure shows is described from its legend. Values taken
11	# from tables 1a to 1f are in the docx only. To check them, extract its text and give it to
12	# tools/claims_check.py as a second text.
13	#
14	# Code. The paper links no analysis code. Its Data availability section names a reconstruction
15	# toolbox (LOFT BBB toolbox, loft-lab.org/index-5.html), sent on request under a material transfer
16	# agreement. The page describes it as making ATT, CBF and kw maps from raw DP-pCASL data. It was not
17	# available to read, and nothing says it holds the MARS, group or voxel-wise analyses. No
18	# repository or commit can be recorded, and no criterion rests on code.
19	#
20	# The dataset, by its title and the paper's Data availability section only: NIfTI files of CBF, ATT and
[... 1654 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la targets | head -30; grep -rlE "ds005529" targets questions docs 2>/dev/null; python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), len(d), list(d)[:3] if isinstance(d,dict) else d[0])
def w(o,p=''):
    if isinstance(o,dict):
        if any('005529' in str(v) for v in o.values() if isinstance(v,str)): print(p,json.dumps(o,indent=1)[:3000])
        for k,v in o.items(): w(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/'+str(i))
w(d)
E
cat summaries/README.md summaries/abramson-2023-01.md summaries/aerts-2018-01.md summaries/beinlich-2024-01.md; ls questions | grep shao; ls transcripts/shao-2024; git status --short
```

```
total 14840
drwxr-xr-x  2 runner runner    4096 Jan  2 18:56 .
drwxr-xr-x 19 runner runner    4096 Jan  2 18:56 ..
-rw-r--r--  1 runner runner  237365 Jan  2 18:56 contributors.yaml
-rw-r--r--  1 runner runner  102352 Jan  2 18:56 crcns.json
-rw-r--r--  1 runner runner  327650 Jan  2 18:56 dandisets.json
-rw-r--r--  1 runner runner   45619 Jan  2 18:56 description_papers.yaml
-rw-r--r--  1 runner runner  225038 Jan  2 18:56 dryad.json
-rw-r--r--  1 runner runner  708887 Jan  2 18:56 ebrains.json
-rw-r--r--  1 runner runner   20966 Jan  2 18:56 ebrains_choices.yaml
-rw-r--r--  1 runner runner   57052 Jan  2 18:56 figshare.json
-rw-r--r--  1 runner runner 1627575 Jan  2 18:56 openneuro.json
-rw-r--r--  1 runner runner 7420531 Jan  2 18:56 osf.json
-rw-r--r--  1 runner runner 2437669 Jan  2 18:56 physionet.json
-rw-r--r--  1 runner runner    2620 Jan  2 18:56 pilot.yaml
-rw-r--r--  1 runner runner   62640 Jan  2 18:56 reuse.yaml
-rw-r--r--  1 runner runner    1778 Jan  2 18:56 reuse_datasets.json
-rw-r--r--  1 runner runner 1611235 Jan  2 18:56 sparc.json
-rw-r--r--  1 runner runner  267659 Jan  2 18:56 zenodo.json
targets/openneuro.json
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,yaml
d=json.load(open('targets/openneuro.json'))
def w(o,p=''):
    if isinstance(o,dict):
        if any('005529' in str(v) for v in o.values() if isinstance(v,str)): print(p,json.dumps(o,indent=1)[:2500])
        for k,v in o.items(): w(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/'+str(i))
w(d)
print('catalystneuro' in open('targets/openneuro.json').read())
a=yaml.safe_load(open('attempts/shao-2024-01.yaml'))
from collections import Counter
print(Counter(o['outcome'] for o in a['outcomes']))
print('assumed',[o['claim'] for o in a['outcomes'] if o.get('assumed')],sum(bool(o.get('assumed')) for o in a['outcomes']))
print('seed',[o['claim'] for o in a['outcomes'] if o.get('seed_sensitive')])
print(a.keys(), len(a['verifications']))
E
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | grep -n . | head -8; grep -ln "OPENNEURO\|OpenNeuro" docs/pilot-notes/*.md | wc -l
```

```
/targets/132 {
 "id": "ds005529",
 "name": "DP-pCASL data (CBF, ATT, BBB kw) from 186 cognitively normal participants (8-92 years).",
 "url": "https://openneuro.org/datasets/ds005529/versions/1.0.1",
 "doi": "10.18112/openneuro.ds005529.v1.0.1",
 "published_version": "1.0.1",
 "git_commit": "44276487a836502731ca59fde1fce64b9257de70",
 "versions": 2,
 "latest": true,
 "published": "2024-09-25",
 "license": "CC0",
 "bids_version": "1.6.0",
 "modalities": [
  "mri"
 ],
 "subjects": 186,
 "sessions": [],
 "tasks": [],
 "asset_count": 1492,
 "size_gb": 0.9968,
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
e=d['targets'][132]
print({k:v for k,v in e.items() if k not in('layout','files')})
E
grep -n -i "catalystneuro" docs/pilot-notes/*.md | head -5; grep -il "openneuro" docs/pilot-notes/*.md | head -3
```

```
{'id': 'ds005529', 'name': 'DP-pCASL data (CBF, ATT, BBB kw) from 186 cognitively normal participants (8-92 years).', 'url': 'https://openneuro.org/datasets/ds005529/versions/1.0.1', 'doi': '10.18112/openneuro.ds005529.v1.0.1', 'published_version': '1.0.1', 'git_commit': '44276487a836502731ca59fde1fce64b9257de70', 'versions': 2, 'latest': True, 'published': '2024-09-25', 'license': 'CC0', 'bids_version': '1.6.0', 'modalities': ['mri'], 'subjects': 186, 'sessions': [], 'tasks': [], 'asset_count': 1492, 'size_gb': 0.9968, 'snapshot_size_gb': 0.8674, 'data_standards': ['BIDS', 'MATLAB', 'NIfTI'], 'validation': {'errors': 186, 'warnings': 4280, 'codes': ['JSON_KEY_RECOMMENDED', 'NOT_INCLUDED', 'SIDECAR_KEY_RECOMMENDED']}, 'events': 0, 'derivatives': [], 'readme': True, 'species': ['Human'], 'approaches': [], 'keywords': [], 'papers': [{'doi': '10.7554/elife.96155', 'title': 'Age-related decline in blood-brain barrier function is more pronounced in males than females in parietal and temporal regions', 'relation': 'metadata', 'resource_type': 'JournalArticle', 'preprint': False, 'pmid': '39495221', 'pmcid': 'PMC11534331'}], 'catalystneuro': []}
docs/pilot-notes/alasfour-2024-01.md:63:The dataset was converted by CatalystNeuro (Benjamin Dichter and Micheal Scheid
docs/pilot-notes/alasfour-2024-01.md:64:of CatalystNeuro are listed as contributors). In sub-01_ses-7 and sub-04_ses-3
docs/pilot-notes/amjad-2025-01.md:11:The dandiset was converted by CatalystNeuro (catalystneuro/schwerdt-lab-to-nwb,
docs/pilot-notes/amjad-2025-02.md:38:The dataset was converted by CatalystNeuro (catalystneuro/schwerdt-lab-to-nwb).
docs/pilot-notes/azcorra-2023-01.md:41:The dandiset was converted by CatalystNeuro (catalystneuro/dombeck-lab-to-nwb).
docs/pilot-notes/anjum-2024-01.md
docs/pilot-notes/callaghan-2014-01.md
docs/pilot-notes/capurro-2026-01.md
```

**Agent**

The dataset's entry is in `targets/openneuro.json`, not `targets/dandisets.json`. Its `catalystneuro` field is empty, so the notes get no conversion sentence. I'm writing both files now.

**Agent calls Bash**

```bash
cat > $TMPDIR/n.py <<'E'
import textwrap
p1="""Nineteen claims reproduced on the dataset, 17 partially and three not reproduced; none is blocked. Twenty outcomes rest on an assumption and four are marked seed sensitive. The first verification round agreed with all 39 outcomes of the first version, and in reply to its points the author changed `fig1d-gm-cbf-higher-in-females` from partially reproduced to reproduced, as the code had refused models the criterion allows. The second round agreed with 38 and gave `fig2f-hippocampus-cbf-age-by-sex` as reproduced where the record has partially reproduced; the author kept the outcome with the disagreement recorded. No change was proposed after it, so there was no third round. It pins version 1.0.1. The paper, "Age-related decline in blood-brain barrier function is more pronounced in males than females in parietal and temporal regions" (eLife, 2024, doi:10.7554/elife.96155), maps water exchange across the blood-brain barrier (kw), cerebral blood flow (CBF) and arterial transit time (ATT) with diffusion-prepared arterial spin labeling in 186 cognitively normal people aged 8 to 92, and reports that kw is stable until about 62 years and falls after it, faster in males in parietal and temporal regions. The claims were written from the full text and the supplementary tables, without the figure images; the paper links no analysis code. Every claim could be tested, but with ANTs in place of SPM12 and a Python version of MARS, the paper's spline method, in place of SAS, and the 60 ms ATT simulation only on a signal ratio recovered from the maps, as the signals are not deposited. All 18 whole-brain group means equal the printed ones to the decimal given, and kw in the oldest group is 14.7% lower in males, the paper's value, with p = 0.011 across participants where the paper prints p < 0.001. The longer ATT of males in each age group is significant in all three only when voxels are the unit of the ANOVA; across participants p = 0.009, 0.31 and 0.10. In the voxel-wise models kw falls with age in all six regions, and faster in males in the prefrontal, parietal and temporal regions, though the last rests on a mask chosen after the results under both masks had been seen. Most MARS claims are partial: with the paper's terms and threshold ages put in, the effects agree (gray matter kw falls by 0.82 per year after 62, as printed), but left free MARS does not choose those models. The record calls this weak evidence against the paper, as on made-up data from the paper's own gray matter kw model this code meets the criterion in 7 of 40 sets. The kw age x sex terms of Figure 2 also need a refit without a sex main effect; with one, only that of the temporal lobe stays significant in every reading. `fig1b-gm-kw-no-sex-difference` is not reproduced, with a significant age x sex term in all 24 readings. `fig2-cbf-att-rates-similar-between-sexes` is not reproduced, with 10 of 27 models free of such a term, and the test is the likely cause, as MARS finds false terms in 27 of 40 made-up sets for CBF and 17 of 40 for ATT. `fig5c-att-age-by-sex-clusters` is not reproduced because the effect is found in the same three regions with the opposite sign. Round 1 found that free MARS cannot tell a constant sex offset from an age x sex term, that the rule on both sexes' slopes and the choice of mask were not stated as assumptions, and that several outcomes depend on the seed; in reply these were disclosed, an independent MARS program was added, and the statement that the adopted readings were fixed before any result was seen was corrected, as trial fits had come first. Round 2 found about 15 conclusions quoting numbers the notebook no longer printed. The cause was OpenBLAS picking its routines by processor type, which changed the normalization slightly and then the MARS models; the type is now fixed, but it was chosen after both runs had been seen, and it decides the outcome of `fig2f-hippocampus-cbf-age-by-sex`. Confidence in `fig1d-gm-cbf-higher-in-females` is low, as 4, 0, 1, 1 and 1 of 24 readings hold over the five seeds. The author asked a reader no questions. In early attempts some normalizations failed or were wrong, and after fixes all 186 passed the checks. The clean run took 43 minutes at first and 47 at the end; the repository's own tests were not run, as `pytest` was not installed."""
p2="""Ten of the 186 participants are repeat scans of others (critical): sub-169 to sub-186 are 18 scans of 8 persons, with the same T1w file byte for byte and the same age, sex, race and intracranial volume in each group but different kw maps, so the dataset holds 176 persons. No file says so, and an analysis by subject counts some persons two to four times. In 14 subjects (021, 030 to 035, 096, 165, 171, 172, 174, 177 and 178) the header of the M0 image places it 18 to 101 mm away from the kw, CBF and ATT maps of the same scan, though by voxel index the brains match (major). The other findings on the data are minor. Race code 0, used for 6 subjects (030 to 035), is not defined. kw is cut at exactly 200 per minute, which no file says: 104 scans have voxels at that value, up to 15.5% of the brain in sub-095, and sub-021 alone is not cut, with a maximum of 254.6. The maps of sub-001 to sub-005 have voxels of 3.75 mm in plane, where the paper gives 3.5 mm for all, the T1w images are skull-stripped and no file says so, and age, sex, race and intracranial volume are in MATLAB files for each subject, with no `participants.tsv`. All of these are in both published versions. In the paper, Figure 5C and Supplementary file 1e report that ATT lengthens faster with age in males, while its own whole-brain means show males longer by 105.6 ms in the youngest group, 49.5 ms in the middle and 58.6 ms in the oldest. The Results give the age groups as 36 to 61 and 62 to 92 years, but the printed means equal those of groups of 36 to 63 and 64 to 92. The confidence intervals of three female slopes in Supplementary files 1a and 1b are centred on the male slope. The questions put to the paper's authors are which SAS procedure and settings were used for MARS, how race entered and how the participants of race code 0 were treated, and whether the refit held a sex main effect; which atlas labels and tissue thresholds formed the regions; which mask and cluster connectivity the voxel-wise models used; whether the ANOVA was run on voxels; which voxels the distributions of Figure 3-figure supplement 1 hold and whether measured signals entered its simulation; and whether the sign of the contrast in Figure 5C is reversed."""
p3="""The author's points on the protocol: it is unclear when a substitute for software that cannot be installed is a deviation and when the claim is `not_runnable`, and replacing SPM12 was recorded as a deviation; it is unclear whether an atlas and tissue priors make a claim `with_inputs`, and the claims were left as `dataset` with both listed under `inputs`; the AAL atlas has no DOI or commit and was pinned by checksum; for `supp1b-regional-cbf-lower-in-males` and `supp1c-regional-att-longer-in-males` the criterion lets the fixed model stand in while the method block caps it at partial, and the cap was applied; it is unclear whether to set `assumed` when one reading is enough to match but others disagree, and it was set where the outcome depends on the choice; nothing asks for a check of criteria that a true finding would rarely meet, and a simulation was added; "count each recording once" does not cover two scans of one person, and all 186 were kept, as in the paper, with most results also shown with one scan per person; nothing says what to give as `measured` when the threshold was put in by hand, and the age MARS chose was given, or no list for `supp1a-regional-kw-decline-onset-varies`; and listing 1,488 file ids is impractical, so one subject's ids and a checksum over all were printed."""
w=lambda t: textwrap.fill(t,79,break_long_words=False,break_on_hyphens=False)
open('docs/pilot-notes/shao-2024-01.md','w').write("# shao-2024, Shao et al. 2024\n\n"+"\n\n".join(map(w,(p1,p2,p3)))+"\n")
s="""The paper's central finding held up in part: water exchange across the blood-brain barrier (kw) fell faster with age in males in parietal and temporal regions in voxel-wise maps, but regional spline models showed it only with the paper's own terms put in. The same was true of the gray matter decline after age 62, most likely because the spline settings are not described. Older males had 14.7% lower kw than females, and blood flow fell and arterial transit time lengthened with age, as reported. The absence of a sex difference in gray matter kw did not reproduce, possibly for the same reason. Transit time lengthened more slowly in males, not faster, perhaps because of a reversed sign in the paper."""
open('summaries/shao-2024-01.md','w').write(s+"\n")
import re
print(len(s.split()), len(re.findall(r'\.(?:\s|$)',s)))
for t in (p1,p2,p3,s): print(len(t.split()), '—' in t, re.search(r'\brather\b',t), '**' in t)
E
python3 $TMPDIR/n.py; cat docs/pilot-notes/shao-2024-01.md summaries/shao-2024-01.md; git status --short docs summaries attempts claims entries
```

```
121 5
735 False None False
415 False None False
221 False None False
121 False None False
# shao-2024, Shao et al. 2024

Nineteen claims reproduced on the dataset, 17 partially and three not
reproduced; none is blocked. Twenty outcomes rest on an assumption and four are
marked seed sensitive. The first verification round agreed with all 39 outcomes
of the first version, and in reply to its points the author changed
`fig1d-gm-cbf-higher-in-females` from partially reproduced to reproduced, as
the code had refused models the criterion allows. The second round agreed with
38 and gave `fig2f-hippocampus-cbf-age-by-sex` as reproduced where the record
has partially reproduced; the author kept the outcome with the disagreement
recorded. No change was proposed after it, so there was no third round. It pins
version 1.0.1. The paper, "Age-related decline in blood-brain barrier function
is more pronounced in males than females in parietal and temporal regions"
(eLife, 2024, doi:10.7554/elife.96155), maps water exchange across the
blood-brain barrier (kw), cerebral blood flow (CBF) and arterial transit time
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
t=open('n.py').read()
def r(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
r("though the last rests on a mask","though the sex difference rests on a mask")
r("with diffusion-prepared arterial spin labeling in 186","with DP-pCASL MRI in 186")
i=t.index('s="""'); j=t.index('"""',i+5)
t=t[:i]+'''s="""The paper's central finding held up in part: water exchange across the blood-brain barrier (kw) fell faster with age in males in parietal and temporal regions in voxel-wise maps, but regional spline models showed it only with the paper's own terms put in. The same was true of the gray matter decline after age 62, most likely because the spline settings are not described. Older males had 14.7% lower kw than females, and blood flow fell and arterial transit time lengthened with age, as reported. The reported lack of sex differences in gray matter kw and in rates of blood flow and transit time change did not reproduce, possibly for the same reason. Local transit time effects had the opposite sign.'''+t[j:]
open('n.py','w').write(t)
E
cd  && python3 $TMPDIR/n.py && cat summaries/shao-2024-01.md && sed -n 14,45p docs/pilot-notes/shao-2024-01.md && git status --short docs summaries
```

```
121 5
734 False None False
415 False None False
221 False None False
121 False None False
The paper's central finding held up in part: water exchange across the blood-brain barrier (kw) fell faster with age in males in parietal and temporal regions in voxel-wise maps, but regional spline models showed it only with the paper's own terms put in. The same was true of the gray matter decline after age 62, most likely because the spline settings are not described. Older males had 14.7% lower kw than females, and blood flow fell and arterial transit time lengthened with age, as reported. The reported lack of sex differences in gray matter kw and in rates of blood flow and transit time change did not reproduce, possibly for the same reason. Local transit time effects had the opposite sign.
(eLife, 2024, doi:10.7554/elife.96155), maps water exchange across the
blood-brain barrier (kw), cerebral blood flow (CBF) and arterial transit time
(ATT) with DP-pCASL MRI in 186 cognitively normal people aged 8 to 92, and
reports that kw is stable until about 62 years and falls after it, faster in
males in parietal and temporal regions. The claims were written from the full
text and the supplementary tables, without the figure images; the paper links
no analysis code. Every claim could be tested, but with ANTs in place of SPM12
and a Python version of MARS, the paper's spline method, in place of SAS, and
the 60 ms ATT simulation only on a signal ratio recovered from the maps, as the
signals are not deposited. All 18 whole-brain group means equal the printed
ones to the decimal given, and kw in the oldest group is 14.7% lower in males,
the paper's value, with p = 0.011 across participants where the paper prints p
< 0.001. The longer ATT of males in each age group is significant in all three
only when voxels are the unit of the ANOVA; across participants p = 0.009, 0.31
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cat > summaries/shao-2024-01.md <<'E'
The central finding held up in part: water exchange across the blood-brain barrier (kw) fell faster with age in males in parietal and temporal regions in voxel-wise maps, but regional spline models showed it only with the paper's own terms put in. The same was true of the gray matter decline after age 62, most likely because the spline settings are not described. Older males had 14.7% lower kw than females, and blood flow fell and arterial transit time lengthened with age, as reported. The lack of sex differences in gray matter kw and in rates of blood flow and transit time change did not reproduce, possibly for the same reason. Where transit time was reported to lengthen faster in males, it lengthened more slowly, perhaps a reversed sign.
E
wc -w summaries/shao-2024-01.md
```

```
129 summaries/shao-2024-01.md
```

**Agent calls Bash**

```bash
cat > summaries/shao-2024-01.md <<'E'
The central finding held up in part: water exchange across the blood-brain barrier (kw) fell faster with age in males in parietal and temporal regions in voxel-wise maps, but regional spline models showed it only with the paper's own terms put in. The same was true of the gray matter decline after age 62, most likely because the spline settings are not described. Older males had 14.7% lower kw than females, and blood flow fell and arterial transit time lengthened with age, as reported. The reported lack of sex differences in gray matter kw and in rates of blood flow and transit time change did not reproduce, possibly for the same reason. Regional transit time differences had the opposite sign.
E
python3 - <<'E'
p='summaries/shao-2024-01.md'
t=open(p).read()
t=t.replace("Regional transit time differences had the opposite sign.","In local clusters transit time lengthened more slowly in males, not faster, perhaps from a reversed sign.")
t=t.replace("The reported lack of sex differences in gray matter kw and in rates of blood flow and transit time change did not reproduce, possibly for the same reason.","Equal gray matter kw and equal rates of blood flow and transit time change in both sexes did not reproduce, possibly for that reason.")
t=t.replace("Older males had 14.7% lower kw than females, and blood flow fell and arterial transit time lengthened with age, as reported.","Older males had 14.7% lower kw, and blood flow fell and arterial transit time lengthened with age, as reported.")
t=t.replace(" in parietal and temporal regions in voxel-wise maps, but regional spline models showed it only with the paper's own terms put in."," in parietal and temporal regions in voxel-wise maps, but in regional spline models only with the paper's terms put in.")
t=t.replace("The same was true of the gray matter decline after age 62, most likely because","So did the gray matter decline after age 62, most likely because")
open(p,'w').write(t); print(len(t.split())); print(t)
E
git status --short docs summaries attempts claims entries
```

```
118
The central finding held up in part: water exchange across the blood-brain barrier (kw) fell faster with age in males in parietal and temporal regions in voxel-wise maps, but in regional spline models only with the paper's terms put in. So did the gray matter decline after age 62, most likely because the spline settings are not described. Older males had 14.7% lower kw, and blood flow fell and arterial transit time lengthened with age, as reported. Equal gray matter kw and equal rates of blood flow and transit time change in both sexes did not reproduce, possibly for that reason. In local clusters transit time lengthened more slowly in males, not faster, perhaps from a reversed sign.

?? docs/pilot-notes/shao-2024-01.md
?? summaries/shao-2024-01.md
```

**Agent calls Bash**

```bash
cat > summaries/shao-2024-01.md <<'E'
The central finding held up in part: water exchange across the blood-brain barrier (kw) fell faster with age in males in parietal and temporal regions in voxel-wise maps, but in regional spline models only with the paper's terms put in. The gray matter decline after age 62 also needed those terms, most likely because the spline settings are not described. Older males had 14.7% lower kw, and blood flow fell and arterial transit time lengthened with age, as reported. The similarity of the sexes in gray matter kw and in rates of blood flow and transit time change did not reproduce, possibly for that reason. Local clusters showed transit time lengthening more slowly in males, not faster, perhaps from a reversed sign.
E
wc -w summaries/shao-2024-01.md; cat docs/pilot-notes/shao-2024-01.md | head -12
```

```
122 summaries/shao-2024-01.md
# shao-2024, Shao et al. 2024

Nineteen claims reproduced on the dataset, 17 partially and three not
reproduced; none is blocked. Twenty outcomes rest on an assumption and four are
marked seed sensitive. The first verification round agreed with all 39 outcomes
of the first version, and in reply to its points the author changed
`fig1d-gm-cbf-higher-in-females` from partially reproduced to reproduced, as
the code had refused models the criterion allows. The second round agreed with
38 and gave `fig2f-hippocampus-cbf-age-by-sex` as reproduced where the record
has partially reproduced; the author kept the outcome with the disagreement
recorded. No change was proposed after it, so there was no third round. It pins
version 1.0.1. The paper, "Age-related decline in blood-brain barrier function
```

**Agent calls Bash**

```bash
sed -i -e 's/^The central finding held up in part: water/The central finding partly held up: water/' -e 's/ in rates of blood flow and transit time change did/ in rates of blood flow and transit change did/' -e 's/Local clusters showed transit time lengthening more slowly in males, not faster, perhaps from a reversed sign\./Local clusters showed transit time lengthening more slowly in males, not faster, perhaps a reversed sign./' -e 's/Older males had 14.7% lower kw, and blood flow fell and arterial transit time lengthened with age, as reported/As reported, older males had 14.7% lower kw, blood flow fell and arterial transit time lengthened with age/' summaries/shao-2024-01.md; wc -w summaries/shao-2024-01.md; cat summaries/shao-2024-01.md
```

```
118 summaries/shao-2024-01.md
The central finding partly held up: water exchange across the blood-brain barrier (kw) fell faster with age in males in parietal and temporal regions in voxel-wise maps, but in regional spline models only with the paper's terms put in. The gray matter decline after age 62 also needed those terms, most likely because the spline settings are not described. As reported, older males had 14.7% lower kw, blood flow fell and arterial transit time lengthened with age. The similarity of the sexes in gray matter kw and in rates of blood flow and transit change did not reproduce, possibly for that reason. Local clusters showed transit time lengthening more slowly in males, not faster, perhaps a reversed sign.
```

**Agent calls Bash**

```bash
sed -i 's/blood flow and transit change did/blood flow and transit time change did/' summaries/shao-2024-01.md; wc -w summaries/shao-2024-01.md; git status --short docs summaries attempts claims entries
```

```
119 summaries/shao-2024-01.md
?? docs/pilot-notes/shao-2024-01.md
?? summaries/shao-2024-01.md
```

**Agent**

I wrote both files, `docs/pilot-notes/shao-2024-01.md` and `summaries/shao-2024-01.md`, and changed nothing else. `ds005529` is not in `targets/dandisets.json`. Its entry is in `targets/openneuro.json`, where the `catalystneuro` field is empty, so the notes have no conversion sentence.

# shao-2024, Shao et al. 2024

Nineteen claims reproduced on the dataset, 17 partially and three not reproduced; none is blocked. Twenty outcomes rest on an assumption and four are marked seed sensitive. The first verification round agreed with all 39 outcomes of the first version, and in reply to its points the author changed `fig1d-gm-cbf-higher-in-females` from partially reproduced to reproduced, as the code had refused models the criterion allows. The second round agreed with 38 and gave `fig2f-hippocampus-cbf-age-by-sex` as reproduced where the record has partially reproduced; the author kept the outcome with the disagreement recorded. No change was proposed after it, so there was no third round. It pins version 1.0.1. The paper, "Age-related decline in blood-brain barrier function is more pronounced in males than females in parietal and temporal regions" (eLife, 2024, doi:10.7554/elife.96155), maps water exchange across the blood-brain barrier (kw), cerebral blood flow (CBF) and arterial transit time (ATT) with DP-pCASL MRI in 186 cognitively normal people aged 8 to 92, and reports that kw is stable until about 62 years and falls after it, faster in males in parietal and temporal regions. The claims were written from the full text and the supplementary tables, without the figure images; the paper links no analysis code. Every claim could be tested, but with ANTs in place of SPM12 and a Python version of MARS, the paper's spline method, in place of SAS, and the 60 ms ATT simulation only on a signal ratio recovered from the maps, as the signals are not deposited. All 18 whole-brain group means equal the printed ones to the decimal given, and kw in the oldest group is 14.7% lower in males, the paper's value, with p = 0.011 across participants where the paper prints p < 0.001. The longer ATT of males in each age group is significant in all three only when voxels are the unit of the ANOVA; across participants p = 0.009, 0.31 and 0.10. In the voxel-wise models kw falls with age in all six regions, and faster in males in the prefrontal, parietal and temporal regions, though the sex difference rests on a mask chosen after the results under both masks had been seen. Most MARS claims are partial: with the paper's terms and threshold ages put in, the effects agree (gray matter kw falls by 0.82 per year after 62, as printed), but left free MARS does not choose those models. The record calls this weak evidence against the paper, as on made-up data from the paper's own gray matter kw model this code meets the criterion in 7 of 40 sets. The kw age x sex terms of Figure 2 also need a refit without a sex main effect; with one, only that of the temporal lobe stays significant in every reading. `fig1b-gm-kw-no-sex-difference` is not reproduced, with a significant age x sex term in all 24 readings. `fig2-cbf-att-rates-similar-between-sexes` is not reproduced, with 10 of 27 models free of such a term, and the test is the likely cause, as MARS finds false terms in 27 of 40 made-up sets for CBF and 17 of 40 for ATT. `fig5c-att-age-by-sex-clusters` is not reproduced because the effect is found in the same three regions with the opposite sign. Round 1 found that free MARS cannot tell a constant sex offset from an age x sex term, that the rule on both sexes' slopes and the choice of mask were not stated as assumptions, and that several outcomes depend on the seed; in reply these were disclosed, an independent MARS program was added, and the statement that the adopted readings were fixed before any result was seen was corrected, as trial fits had come first. Round 2 found about 15 conclusions quoting numbers the notebook no longer printed. The cause was OpenBLAS picking its routines by processor type, which changed the normalization slightly and then the MARS models; the type is now fixed, but it was chosen after both runs had been seen, and it decides the outcome of `fig2f-hippocampus-cbf-age-by-sex`. Confidence in `fig1d-gm-cbf-higher-in-females` is low, as 4, 0, 1, 1 and 1 of 24 readings hold over the five seeds. The author asked a reader no questions. In early attempts some normalizations failed or were wrong, and after fixes all 186 passed the checks. The clean run took 43 minutes at first and 47 at the end; the repository's own tests were not run, as `pytest` was not installed.

Ten of the 186 participants are repeat scans of others (critical): sub-169 to sub-186 are 18 scans of 8 persons, with the same T1w file byte for byte and the same age, sex, race and intracranial volume in each group but different kw maps, so the dataset holds 176 persons. No file says so, and an analysis by subject counts some persons two to four times. In 14 subjects (021, 030 to 035, 096, 165, 171, 172, 174, 177 and 178) the header of the M0 image places it 18 to 101 mm away from the kw, CBF and ATT maps of the same scan, though by voxel index the brains match (major). The other findings on the data are minor. Race code 0, used for 6 subjects (030 to 035), is not defined. kw is cut at exactly 200 per minute, which no file says: 104 scans have voxels at that value, up to 15.5% of the brain in sub-095, and sub-021 alone is not cut, with a maximum of 254.6. The maps of sub-001 to sub-005 have voxels of 3.75 mm in plane, where the paper gives 3.5 mm for all, the T1w images are skull-stripped and no file says so, and age, sex, race and intracranial volume are in MATLAB files for each subject, with no `participants.tsv`. All of these are in both published versions. In the paper, Figure 5C and Supplementary file 1e report that ATT lengthens faster with age in males, while its own whole-brain means show males longer by 105.6 ms in the youngest group, 49.5 ms in the middle and 58.6 ms in the oldest. The Results give the age groups as 36 to 61 and 62 to 92 years, but the printed means equal those of groups of 36 to 63 and 64 to 92. The confidence intervals of three female slopes in Supplementary files 1a and 1b are centred on the male slope. The questions put to the paper's authors are which SAS procedure and settings were used for MARS, how race entered and how the participants of race code 0 were treated, and whether the refit held a sex main effect; which atlas labels and tissue thresholds formed the regions; which mask and cluster connectivity the voxel-wise models used; whether the ANOVA was run on voxels; which voxels the distributions of Figure 3-figure supplement 1 hold and whether measured signals entered its simulation; and whether the sign of the contrast in Figure 5C is reversed.

The author's points on the protocol: it is unclear when a substitute for software that cannot be installed is a deviation and when the claim is `not_runnable`, and replacing SPM12 was recorded as a deviation; it is unclear whether an atlas and tissue priors make a claim `with_inputs`, and the claims were left as `dataset` with both listed under `inputs`; the AAL atlas has no DOI or commit and was pinned by checksum; for `supp1b-regional-cbf-lower-in-males` and `supp1c-regional-att-longer-in-males` the criterion lets the fixed model stand in while the method block caps it at partial, and the cap was applied; it is unclear whether to set `assumed` when one reading is enough to match but others disagree, and it was set where the outcome depends on the choice; nothing asks for a check of criteria that a true finding would rarely meet, and a simulation was added; "count each recording once" does not cover two scans of one person, and all 186 were kept, as in the paper, with most results also shown with one scan per person; nothing says what to give as `measured` when the threshold was put in by hand, and the age MARS chose was given, or no list for `supp1a-regional-kw-decline-onset-varies`; and listing 1,488 file ids is impractical, so one subject's ids and a checksum over all were printed.

**Summary**

The central finding partly held up: water exchange across the blood-brain barrier (kw) fell faster with age in males in parietal and temporal regions in voxel-wise maps, but in regional spline models only with the paper's terms put in. The gray matter decline after age 62 also needed those terms, most likely because the spline settings are not described. As reported, older males had 14.7% lower kw, blood flow fell and arterial transit time lengthened with age. The similarity of the sexes in gray matter kw and in rates of blood flow and transit time change did not reproduce, possibly for that reason. Local clusters showed transit time lengthening more slowly in males, not faster, perhaps a reversed sign.

## End of run

19 turns, 2 minutes, $1.81 at API prices, result: success.
