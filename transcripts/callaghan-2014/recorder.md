# callaghan-2014 · recorder · run 53300299120

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "=== $f"; cat $f; done; ls summaries | tail -5; python tools/readme_row.py callaghan-2014; ls -la transcripts/callaghan-2014 attempts/callaghan-2014*; grep -n -B8 -A25 'ds005851' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat attempts/callaghan-2014-01.yaml
```

**Agent calls Bash**

```bash
cat claims/callaghan-2014.yaml
```

```
<persisted-output>
Output too large (39.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1718711a-a9fb-4a62-a774-55cbe82c0733/tool-results/b9ipoi9z9.txt

Preview (first 2KB):
=== docs/pilot-notes/abramson-2023-01.md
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

```
<persisted-output>
Output too large (84.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1718711a-a9fb-4a62-a774-55cbe82c0733/tool-results/brq4dp4oq.txt

Preview (first 2KB):
schema_version: 3
id: callaghan-2014-01
datasets:
- archive: openneuro
  id: ds005851
  version: 1.0.1
  doi: 10.18112/openneuro.ds005851.v1.0.1
  relation: primary
paper: doi:10.1016/j.neurobiolaging.2014.02.008
date: 2027-01-02
entry: callaghan-2014
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 30 more lines not kept]
```

```
<persisted-output>
Output too large (60.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1718711a-a9fb-4a62-a774-55cbe82c0733/tool-results/bh2o4pgqu.txt

Preview (first 2KB):
# Claims for Callaghan et al. (2014), "Widespread age-related differences in the human brain
# microstructure revealed by quantitative magnetic resonance imaging", Neurobiology of Aging,
# doi:10.1016/j.neurobiolaging.2014.02.008, on OpenNeuro dataset ds005851.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md.
#
# Text read: the open access article as served by PubMed Central (PMC4024196, JATS XML flattened to
# text), with the main text, Methods, figure legends, Table 1 and the legends of Supplementary
# Figures 1 to 4. Not supplied: the images of Figures 1 to 10 and of Supplementary Figures 1 to 4, and
# the reference list. The supplement is those four figures. Their legends give the numbers used
# here; the per-region slopes and percentages drawn in the bars could not be read, and no claim
# states them.
# Code: the paper links no code. It names SPM8, "bespoke MATLAB tools", the AAL atlas and the WFU
# toolbox for SPM. So no open detail is settled by code.
# Seen of the dataset: its title ("Processed MPM qMRI aging data") and its description only, which
# says that no raw data are given and that the derivatives were warped into MNI space, smoothed with
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/callaghan-2014/*-report.md; for f in $(ls -t summaries/*.md | head -4); do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (40.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1718711a-a9fb-4a62-a774-55cbe82c0733/tool-results/byd1gu770.txt

Preview (first 2KB):
The attempt on callaghan-2014 is finished: of 42 claims, 27 are reproduced, 8 partially reproduced, 2 not reproduced and 5 blocked. The entry passes its checks, runs from a clean environment in 272 s, and the handover package is built. I have not committed, pushed or verified anything.

## 1. Outcomes

"(A)" marks an outcome that rests on a stated assumption.

| Claim | Outcome | Key result |
|---|---|---|
| all-aal-areas-affected | Partial | 115 of 116 areas; vermis 1-2 misses |
| fig3-gm-atrophy | Reproduced | frontal lobe leads, 31.6% of its grey matter |
| thalamus-atrophy-with-mt-decrease | Reproduced | small volume loss, 84 voxels |
| table1-r2s-khalil | Reproduced | all 4 values within 10% |
| table1-r2s-peran | Partial | 8 of 12 values; red nucleus too high |
| table1-r2s-ordidge | Reproduced | 27.39 (paper 26.70) |
| table1-r2s-lower-than-literature | Reproduced | 17 of 17 lower |
| fig4-r2s-increase-deep-nuclei | Reproduced | all four, both sides |
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1718711a-a9fb-4a62-a774-55cbe82c0733/tool-results/b9ipoi9z9.txt"
}
```

```
1	=== docs/pilot-notes/abramson-2023-01.md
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
[... 555 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1718711a-a9fb-4a62-a774-55cbe82c0733/tool-results/byd1gu770.txt"
}
```

```
1	The attempt on callaghan-2014 is finished: of 42 claims, 27 are reproduced, 8 partially reproduced, 2 not reproduced and 5 blocked. The entry passes its checks, runs from a clean environment in 272 s, and the handover package is built. I have not committed, pushed or verified anything.
2	
3	## 1. Outcomes
4	
5	"(A)" marks an outcome that rests on a stated assumption.
6	
7	| Claim | Outcome | Key result |
8	|---|---|---|
9	| all-aal-areas-affected | Partial | 115 of 116 areas; vermis 1-2 misses |
10	| fig3-gm-atrophy | Reproduced | frontal lobe leads, 31.6% of its grey matter |
11	| thalamus-atrophy-with-mt-decrease | Reproduced | small volume loss, 84 voxels |
12	| table1-r2s-khalil | Reproduced | all 4 values within 10% |
13	| table1-r2s-peran | Partial | 8 of 12 values; red nucleus too high |
14	| table1-r2s-ordidge | Reproduced | 27.39 (paper 26.70) |
15	| table1-r2s-lower-than-literature | Reproduced | 17 of 17 lower |
16	| fig4-r2s-increase-deep-nuclei | Reproduced | all four, both sides |
17	| fig4-r2s-increase-cortex | Reproduced | precentral gyrus 11.7%, lobes up to 5.5% |
18	| fig5-r2s-increase-regions | Reproduced | all 8 regional means rise |
19	| r2s-increase-rate-range | Reproduced | 0.030 to 0.222 (paper 0.03 to 0.22) |
20	| suppfig1-r2s-peak-t | Reproduced | 5.36 to 11.25 (paper 5.4 to 11.2) |
[... 432 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/callaghan-2014-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: callaghan-2014-01
3	datasets:
4	- archive: openneuro
5	  id: ds005851
6	  version: 1.0.1
7	  doi: 10.18112/openneuro.ds005851.v1.0.1
8	  relation: primary
9	paper: doi:10.1016/j.neurobiolaging.2014.02.008
10	date: 2027-01-02
11	entry: callaghan-2014
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-21
20	  runner:
[... 1409 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/callaghan-2014.yaml",
 "allow_large": true
}
```

```
1	# Claims for Callaghan et al. (2014), "Widespread age-related differences in the human brain
2	# microstructure revealed by quantitative magnetic resonance imaging", Neurobiology of Aging,
3	# doi:10.1016/j.neurobiolaging.2014.02.008, on OpenNeuro dataset ds005851.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: the open access article as served by PubMed Central (PMC4024196, JATS XML flattened to
8	# text), with the main text, Methods, figure legends, Table 1 and the legends of Supplementary
9	# Figures 1 to 4. Not supplied: the images of Figures 1 to 10 and of Supplementary Figures 1 to 4, and
10	# the reference list. The supplement is those four figures. Their legends give the numbers used
11	# here; the per-region slopes and percentages drawn in the bars could not be read, and no claim
12	# states them.
13	# Code: the paper links no code. It names SPM8, "bespoke MATLAB tools", the AAL atlas and the WFU
14	# toolbox for SPM. So no open detail is settled by code.
15	# Seen of the dataset: its title ("Processed MPM qMRI aging data") and its description only, which
16	# says that no raw data are given and that the derivatives were warped into MNI space, smoothed with
17	# tissue weighting, and defaced. No file, and no list of files, was seen. No criterion was
18	# changed for that.
19	#
20	# Data the paper used (Methods).
[... 916 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i 'ds005851\|callaghan' targets/* docs/pilot-notes/* -r | cut -c1-600 | head; head -c 1500 targets/dandisets.json; ls targets; git log --format='%ad' --date=iso -3; git status --short; grep -L 'catalystneuro\|CatalystNeuro' $(grep -l 'OpenNeuro' docs/pilot-notes/*) | head -5
```

```
targets/openneuro.json:54778:   "id": "ds005851",
targets/openneuro.json:54780:   "url": "https://openneuro.org/datasets/ds005851/versions/1.0.1",
targets/openneuro.json:54781:   "doi": "10.18112/openneuro.ds005851.v1.0.1",
{
 "schema_version": 1,
 "generated": "2026-12-21T00:16:19+00:00",
 "source": "https://api.dandiarchive.org/api",
 "counts": {
  "public_dandisets": 698,
  "with_a_paper": 425,
  "with_a_published_version": 376,
  "papers": 411,
  "converted_by_catalystneuro": 52
 },
 "targets": [
  {
   "dandiset": "000003",
   "name": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells",
   "published_version": "0.261122.2143",
   "asset_count": 101,
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i 'openneuro' tools/readme_row.py docs/*.md | head; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), len(d)); 
s=json.dumps(d); print('ds005851' in s, 'openneuro' in s.lower())
E
```

```
docs/design.md:230:  archive: dandi          # dandi, ebrains, openneuro, dryad, zenodo, ...
<class 'dict'> 5
False True
```

**Agent calls Bash**

```bash
sed -n 54770,54830p targets/openneuro.json; grep -c catalystneuro targets/openneuro.json; head -30 docs/pilot-notes/gaston-2023-01.md
```

```
"preprint": false,
     "pmid": "40800867",
     "pmcid": "PMC12319941"
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "ds005851",
   "name": "Processed MPM qMRI aging data",
   "url": "https://openneuro.org/datasets/ds005851/versions/1.0.1",
   "doi": "10.18112/openneuro.ds005851.v1.0.1",
   "published_version": "1.0.1",
   "git_commit": "f6da2627a284d53317c870598bdd18a8931e6684",
   "versions": 2,
   "latest": true,
   "published": "2026-04-21",
   "license": "CC0",
   "bids_version": "1.8.0",
   "modalities": [],
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
for k,v in d.items():
    if isinstance(v,list):
        for t in v:
            if isinstance(t,dict) and t.get('id')=='ds005851': print(t.get('catalystneuro'), t.get('papers'))
E
cat > docs/pilot-notes/callaghan-2014-01.md <<'E'
# callaghan-2014, Callaghan et al. 2014

Twenty-five claims reproduced on the dataset, eight partially and three not
reproduced, and five blocked for missing data; the one claim that also uses
published values printed in the paper (`with_inputs`),
`table1-r2s-lower-than-literature`, is counted apart and reproduced. Three
outcomes rest on an assumption: `fig6-r2s-decrease` and `genu-not-splenium`,
that the corpus callosum is its part within 15 mm of the midline, and
`scanner-no-effect-maps`, on the intracranial volume and the smoothness
estimate used. The first verification round agreed with 40 of the 42 outcomes.
It gave `hippocampus-no-r2s-increase` as not reproduced where the record had
reproduced, which the author took, and `genu-not-splenium` as partially
reproduced, where the author kept reproduced with the disagreement recorded.
The second round agreed with all 42 and nothing was proposed after it, so there
was no third round. It pins version 1.0.1. The paper, "Widespread age-related
differences in the human brain microstructure revealed by quantitative magnetic
resonance imaging" (Neurobiology of Aging,
doi:10.1016/j.neurobiolaging.2014.02.008), maps R2*, R1, MT saturation and
effective proton density (PD*) in 138 healthy volunteers aged 19 to 75, and
reports grey matter loss led by the frontal lobe, R2* increases that indicate
iron in the deep nuclei and cortex, and MT decreases that indicate
demyelination, mainly in white matter. The claims were written from the full
text without the figure images, and the paper links no code. Every claim on the
brain could be tested, with SPM8's regression and thresholds re-implemented in
Python; the five on the spinal cord could not. The range of significant R2*
increases is 0.0301 to 0.2217 per second per year against 0.03 to 0.22, and
that of MT decreases 0.00128 to 0.00309 per year against 0.0013 to 0.0031, each
with slopes averaged over the significant voxels of an area. MT falls in 13.38%
of the white matter mask and 6.92% of the grey. Significant voxels occur in 115
of the 116 AAL areas, where the paper has all. `fig7-mt-decrease-white-matter`
is partial because parietal white matter does not lead together with frontal,
and `table1-r2s-peran` because 8 of 12 values are within 10%; the red nucleus is
at 23.83 and 23.46 per second against 17.39 and 16.36, a gap no outline tried
explains. `motor-cortex-iron-not-myelin` is not reproduced, as 12.21% of the
precentral voxels also show an MT decrease, nor is `nonlinear-r2s-putamen`,
whose quadratic age term has p = 0.968 and 0.822. The hippocampus claim fails on
one voxel in the white matter mask (t = 6.18, limit 4.98), and no grey matter
voxel is significant. The two callosum claims pull in opposite directions: with
the whole JHU label and the Juelich tracts `fig6-r2s-decrease` would be
reproduced and `genu-not-splenium` would not, and the 15 mm limit was set after
the results were seen. `scanner-no-effect-maps` is partial by one PD* voxel at F
= 28.222 against a limit of 28.210. Round 1 found that two tract outlines cover
only part of their structure, that the hippocampus result hung on a mask choice
the criterion does not list and that the red nucleus labels were not checked
against the WFU toolbox's; in reply the corticospinal tract was extended, the
callosum was cut at five widths and the red nucleus outline was shifted, eroded
and dilated, but no pinned public copy of the WFU atlas was found. Round 2
found that the scanner limit also depends on how many residual images set the
smoothness, and sentences the outputs did not support; SPM8's limit of 64
images in file order gives 28.092 and keeps the outcome, and the sentences were
corrected, with a count of 604 voxels outside the AAL atlas that became 458.
Neither verifier had the protocol text. The author asked a reader no questions.
The entry ran in 272 s at first and 477 s at the end, with up to 12 GB of
memory, close to the protocol's limit. Early script errors were fixed before the
first full record, one of them a wrong F threshold whose correction changed
`scanner-no-effect-maps` from reproduced to partially reproduced.

The spinal cord is not in the dataset: the maps are in MNI space and end at z =
-72 mm, and there is no table of cord area, MT or R2*, so the paper's five
findings on the cord cannot be tested (major). The other findings on the data
are minor, and all hold for version 1.0.0 too. The parameter maps have no
sidecar files and no stated units; from their values R2* is per millisecond and
R1 per 1000 seconds, where the paper uses per second for both. The 138
`T1w.nii` files hold one zero byte each, and the README says that no raw data
are provided but not that these files are placeholders. The JSON description of
the white matter mask says its threshold is on the probability "to be GM", while
the mask holds white matter. The Dartel flow fields carry two positions with the
same code, the MNI grid in the sform and the head's position in the scanner in
the qform (2 to 32 degrees and 16 to 65 mm away), which is not documented;
software that reads the qform misplaces the fields, but it is the only record of
head position. `participants.json` calls the scanners "quatro machine" and "trio
machine", where the paper says both were Siemens TIM Trio systems. The questions
put to the paper's authors are which atlas or outlines were used for the white
matter structures and lobes and how far from the midline the genu and splenium
extend, whether the hippocampus was judged on its grey matter voxels only, and
whether the intracranial volume in `participants.tsv` is the model's regressor
and in what order the people were entered.

The author's points on the protocol: it does not say whether an atlas is an
outside input that changes a claim's `data` class, and the class was left alone
with the atlases listed under `inputs`; no pinned public copy of the WFU atlas
was found, and FSL's copy of the Talairach labels, its source, was used; the
criteria allow structures "identified anatomically", which an agent can only do
by rule, and only the callosum was drawn this way; for claims of absence the
paper's test alone decides, but it does not say what to do when that test leaves
the voxels or a covariate open; some criteria accept a match under any one
reading while the shared methods need all to agree, and "any" was applied within
a criterion and "all" across the shared methods; it has no rule for an outcome
decided by a tiny margin that is not random, and the criterion was applied with
the margin stated; it does not say when re-implementing software the paper
names, here SPM8, is acceptable, and this was recorded as a deviation; the
OpenNeuro page asks for the id of every file read, over 1,500 here, and only
those of four shared files were printed; and "do not re-run whole notebooks" is
hard to follow when all claims share one load, so the full analysis was run in
memory a few times.
E
cat > summaries/callaghan-2014-01.md <<'E'
Most of the paper's main findings on the ageing brain held up in this data. Grey matter loss led by the frontal lobe, R2* increases (a marker of iron) in the deep nuclei and cortex, and MT decreases (a marker of myelin loss) mainly in white matter all reproduced, with rates of change close to the paper's. The finding that the motor cortex gains iron without losing myelin did not, because MT also falls in 12.2% of its voxels. Where R2* decreases, and whether the splenium is spared, depends on how the white matter tracts are outlined, which the paper does not describe. The spinal cord findings could not be tested, because the cord is not in the dataset.
E
wc -w summaries/callaghan-2014-01.md; wc docs/pilot-notes/callaghan-2014-01.md; grep -n -i 'rather\|—\|\*\*' docs/pilot-notes/callaghan-2014-01.md summaries/callaghan-2014-01.md; git status --short docs summaries
```

```
[] [{'doi': '10.1016/j.neurobiolaging.2014.02.008', 'title': 'Widespread age-related differences in the human brain microstructure revealed by quantitative magnetic resonance imaging', 'relation': 'metadata', 'resource_type': 'JournalArticle', 'preprint': False, 'pmid': '24656835', 'pmcid': 'PMC4024196'}]
119 summaries/callaghan-2014-01.md
  95 1176 6956 docs/pilot-notes/callaghan-2014-01.md
?? docs/pilot-notes/callaghan-2014-01.md
?? summaries/callaghan-2014-01.md
```

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/callaghan-2014-01.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("""smoothness, and sentences the outputs did not support; SPM8's limit of 64
images in file order gives 28.092 and keeps the outcome, and the sentences were
corrected,""","""smoothness, and sentences the outputs did not support; with 64 images in file
order, as SPM8 would take them, the limit is 28.092 and the outcome stays, and
the sentences were corrected,""")
r("""Early script errors were fixed before the
first full record, one""","""Early script errors were fixed before the
author's final run, one""")
open(p,'w').write(s)
E
cat > summaries/callaghan-2014-01.md <<'E'
Most of the paper's main findings on the ageing brain held up in this data. Grey matter loss led by the frontal lobe, R2* increases (a marker of iron) in the deep nuclei and cortex, and MT decreases (a marker of myelin loss) mainly in white matter all reproduced. The finding that the motor cortex gains iron without losing myelin did not, because MT also falls in 12.2% of its voxels. Where R2* decreases, and whether the splenium is spared, depends on how the white matter tracts are outlined, which the paper does not describe. The spinal cord findings could not be tested, because the cord is not in the dataset.
E
wc -w summaries/callaghan-2014-01.md; cat docs/pilot-notes/callaghan-2014-01.md
```

```
111 summaries/callaghan-2014-01.md
# callaghan-2014, Callaghan et al. 2014

Twenty-five claims reproduced on the dataset, eight partially and three not
reproduced, and five blocked for missing data; the one claim that also uses
published values printed in the paper (`with_inputs`),
`table1-r2s-lower-than-literature`, is counted apart and reproduced. Three
outcomes rest on an assumption: `fig6-r2s-decrease` and `genu-not-splenium`,
that the corpus callosum is its part within 15 mm of the midline, and
`scanner-no-effect-maps`, on the intracranial volume and the smoothness
estimate used. The first verification round agreed with 40 of the 42 outcomes.
It gave `hippocampus-no-r2s-increase` as not reproduced where the record had
reproduced, which the author took, and `genu-not-splenium` as partially
reproduced, where the author kept reproduced with the disagreement recorded.
The second round agreed with all 42 and nothing was proposed after it, so there
was no third round. It pins version 1.0.1. The paper, "Widespread age-related
differences in the human brain microstructure revealed by quantitative magnetic
resonance imaging" (Neurobiology of Aging,
doi:10.1016/j.neurobiolaging.2014.02.008), maps R2*, R1, MT saturation and
effective proton density (PD*) in 138 healthy volunteers aged 19 to 75, and
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/callaghan-2014-01.md'
ps=open(p).read().strip().split('\n\n')
open(p,'w').write('\n\n'.join([ps[0]]+[textwrap.fill(' '.join(x.split('\n')),79,break_on_hyphens=False,break_long_words=False) for x in ps[1:]])+'\n')
E
awk 'length>80' docs/pilot-notes/callaghan-2014-01.md; head -5 docs/pilot-notes/callaghan-2014-01.md; git status --short docs summaries
```

```
# callaghan-2014, Callaghan et al. 2014

Twenty-five claims reproduced on the dataset, eight partially and three not
reproduced, and five blocked for missing data; the one claim that also uses
published values printed in the paper (`with_inputs`),
?? docs/pilot-notes/callaghan-2014-01.md
?? summaries/callaghan-2014-01.md
```

**Agent**

I wrote both files and changed nothing else. This dataset has no entry in `targets/dandisets.json`. I read its `catalystneuro` field in `targets/openneuro.json` instead. It is empty, so the notes carry no CatalystNeuro sentence.

`docs/pilot-notes/callaghan-2014-01.md`:

# callaghan-2014, Callaghan et al. 2014

Twenty-five claims reproduced on the dataset, eight partially and three not reproduced, and five blocked for missing data; the one claim that also uses published values printed in the paper (`with_inputs`), `table1-r2s-lower-than-literature`, is counted apart and reproduced. Three outcomes rest on an assumption: `fig6-r2s-decrease` and `genu-not-splenium`, that the corpus callosum is its part within 15 mm of the midline, and `scanner-no-effect-maps`, on the intracranial volume and the smoothness estimate used. The first verification round agreed with 40 of the 42 outcomes. It gave `hippocampus-no-r2s-increase` as not reproduced where the record had reproduced, which the author took, and `genu-not-splenium` as partially reproduced, where the author kept reproduced with the disagreement recorded. The second round agreed with all 42 and nothing was proposed after it, so there was no third round. It pins version 1.0.1. The paper, "Widespread age-related differences in the human brain microstructure revealed by quantitative magnetic resonance imaging" (Neurobiology of Aging, doi:10.1016/j.neurobiolaging.2014.02.008), maps R2*, R1, MT saturation and effective proton density (PD*) in 138 healthy volunteers aged 19 to 75, and reports grey matter loss led by the frontal lobe, R2* increases that indicate iron in the deep nuclei and cortex, and MT decreases that indicate demyelination, mainly in white matter. The claims were written from the full text without the figure images, and the paper links no code. Every claim on the brain could be tested, with SPM8's regression and thresholds re-implemented in Python; the five on the spinal cord could not. The range of significant R2* increases is 0.0301 to 0.2217 per second per year against 0.03 to 0.22, and that of MT decreases 0.00128 to 0.00309 per year against 0.0013 to 0.0031, each with slopes averaged over the significant voxels of an area. MT falls in 13.38% of the white matter mask and 6.92% of the grey. Significant voxels occur in 115 of the 116 AAL areas, where the paper has all. `fig7-mt-decrease-white-matter` is partial because parietal white matter does not lead together with frontal, and `table1-r2s-peran` because 8 of 12 values are within 10%; the red nucleus is at 23.83 and 23.46 per second against 17.39 and 16.36, a gap no outline tried explains. `motor-cortex-iron-not-myelin` is not reproduced, as 12.21% of the precentral voxels also show an MT decrease, nor is `nonlinear-r2s-putamen`, whose quadratic age term has p = 0.968 and 0.822. The hippocampus claim fails on one voxel in the white matter mask (t = 6.18, limit 4.98), and no grey matter voxel is significant. The two callosum claims pull in opposite directions: with the whole JHU label and the Juelich tracts `fig6-r2s-decrease` would be reproduced and `genu-not-splenium` would not, and the 15 mm limit was set after the results were seen. `scanner-no-effect-maps` is partial by one PD* voxel at F = 28.222 against a limit of 28.210. Round 1 found that two tract outlines cover only part of their structure, that the hippocampus result hung on a mask choice the criterion does not list and that the red nucleus labels were not checked against the WFU toolbox's; in reply the corticospinal tract was extended, the callosum was cut at five widths and the red nucleus outline was shifted, eroded and dilated, but no pinned public copy of the WFU atlas was found. Round 2 found that the scanner limit also depends on how many residual images set the smoothness, and sentences the outputs did not support; with 64 images in file order, as SPM8 would take them, the limit is 28.092 and the outcome stays, and the sentences were corrected, with a count of 604 voxels outside the AAL atlas that became 458. Neither verifier had the protocol text. The author asked a reader no questions. The entry ran in 272 s at first and 477 s at the end, with up to 12 GB of memory, close to the protocol's limit. Early script errors were fixed before the author's final run, one of them a wrong F threshold whose correction changed `scanner-no-effect-maps` from reproduced to partially reproduced.

The spinal cord is not in the dataset: the maps are in MNI space and end at z = -72 mm, and there is no table of cord area, MT or R2*, so the paper's five findings on the cord cannot be tested (major). The other findings on the data are minor, and all hold for version 1.0.0 too. The parameter maps have no sidecar files and no stated units; from their values R2* is per millisecond and R1 per 1000 seconds, where the paper uses per second for both. The 138 `T1w.nii` files hold one zero byte each, and the README says that no raw data are provided but not that these files are placeholders. The JSON description of the white matter mask says its threshold is on the probability "to be GM", while the mask holds white matter. The Dartel flow fields carry two positions with the same code, the MNI grid in the sform and the head's position in the scanner in the qform (2 to 32 degrees and 16 to 65 mm away), which is not documented; software that reads the qform misplaces the fields, but it is the only record of head position. `participants.json` calls the scanners "quatro machine" and "trio machine", where the paper says both were Siemens TIM Trio systems. The questions put to the paper's authors are which atlas or outlines were used for the white matter structures and lobes and how far from the midline the genu and splenium extend, whether the hippocampus was judged on its grey matter voxels only, and whether the intracranial volume in `participants.tsv` is the model's regressor and in what order the people were entered.

The author's points on the protocol: it does not say whether an atlas is an outside input that changes a claim's `data` class, and the class was left alone with the atlases listed under `inputs`; no pinned public copy of the WFU atlas was found, and FSL's copy of the Talairach labels, its source, was used; the criteria allow structures "identified anatomically", which an agent can only do by rule, and only the callosum was drawn this way; for claims of absence the paper's test alone decides, but it does not say what to do when that test leaves the voxels or a covariate open; some criteria accept a match under any one reading while the shared methods need all to agree, and "any" was applied within a criterion and "all" across the shared methods; it has no rule for an outcome decided by a tiny margin that is not random, and the criterion was applied with the margin stated; it does not say when re-implementing software the paper names, here SPM8, is acceptable, and this was recorded as a deviation; the OpenNeuro page asks for the id of every file read, over 1,500 here, and only those of four shared files were printed; and "do not re-run whole notebooks" is hard to follow when all claims share one load, so the full analysis was run in memory a few times.

`summaries/callaghan-2014-01.md`:

Most of the paper's main findings on the ageing brain held up in this data. Grey matter loss led by the frontal lobe, R2* increases (a marker of iron) in the deep nuclei and cortex, and MT decreases (a marker of myelin loss) mainly in white matter all reproduced. The finding that the motor cortex gains iron without losing myelin did not, because MT also falls in 12.2% of its voxels. Where R2* decreases, and whether the splenium is spared, depends on how the white matter tracts are outlined, which the paper does not describe. The spinal cord findings could not be tested, because the cord is not in the dataset.

## End of run

15 turns, 1 minutes, $1.27 at API prices, result: success.
