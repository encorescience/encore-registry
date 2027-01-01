# mazor-2020 · author-revise-2 · run 53064492750

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git log --oneline | head -3; ls; ls -R entries/mazor-2020 paper transcripts/mazor-2020 | head -80; wc docs/protocol.md; cat transcripts/mazor-2020/verifier-2-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f1117ae8-75bc-422c-810d-3b5aaee8f6fe/tool-results/be717uedk.txt

Preview (first 2KB):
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
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

```
Fri Jan  1 00:55:25 UTC 2027
124cd091 Agent run on mazor-2020: verifier-2 (success)
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
[... 141 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 420
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 460
}
```

```
460	   by subject, session and condition, and the ranges and units of every
461	   variable used. State each check of the metadata against the data.
462	3. **One section per tested claim.** Quote the claim. The cells that show the
463	   result carry the tag `claim:<id>`.
464	   - Print the numbers the conclusion rests on; a figure alone is not enough.
465	   - Give the range of every plotted quantity, or say how many points fall
466	     outside the axes.
467	   - When cells or trials come from several animals, break the result down by
468	     animal, or by session when there is one subject.
469	   - When a threshold or criterion is a choice, show how the result changes
470	     with it. Give every number its null or reference where the conclusion
471	     compares it with chance.
472	   - Report how much was dropped: units, trials, features, and fits that
473	     failed, did not converge or had nothing to fit.
474	   - Quote a bound or an effect size for every variant you show, not only the
475	     main one.
476	   - End with a short conclusion beginning "**Result: ...**". Every sentence
477	     in it must be backed by a number printed above it. Analyses run outside
478	     the notebook, while preparing, may be mentioned as not run here, but
479	     never decide an outcome or supply a number in the record.
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts attempts/*mazor* questions claims | head -80; cat entries/mazor-2020/entry.yaml entries/mazor-2020/README.md; wc entries/mazor-2020/* attempts/*mazor* questions/mazor*; cat tools/entry.py | head -150
```

```
attempts/mazor-2020-01.yaml

attempts:
abramson-2023-01.yaml
adams-2017-01.yaml
agarwal-2018-01.yaml
aimon-2019-01.yaml
aksenov-2026-01.yaml
alagapan-2016-01.yaml
alasfour-2024-01.yaml
alatorre-cruz-2022-01.yaml
ali-2023-01.yaml
allen-2026-01.yaml
alonso-2020-01.yaml
alvarez-estevez-2022-01.yaml
aminoff-2015-01.yaml
amjad-2025-01.yaml
amjad-2025-02.yaml
ammann-2025-01.yaml
anderson-2025-01.yaml
[... 317 more lines not kept]
```

**Agent calls Bash**

```bash
tail -60 transcripts/mazor-2020/author-revise-1-report.md; git status --short; ls -la executed executed/* | head -40; cat questions/mazor-2020.yaml; df -h . ; nproc; free -g; ls ~/.cache 2>/dev/null
```

```
The round 1 revision is done: one outcome changed, and the verifier's other 37 outcomes agree with mine and stay as they were. The final clean run and `check` pass, the conclusions match the new numbers, and nothing is committed. The totals are now 29 reproduced, 4 partially reproduced, 5 not reproduced and 0 blocked.

## Outcome changed
**`switch-against-repeat`: reproduced → partially reproduced.** The verifier was right that the pairing code was wrong: it split "signal present" trials by grating orientation.
- **Result:** with pairs formed by category, FPl gives t(34) = 1.60, p = 0.12 (paper: 2.03, 0.05), and the other four regions show nothing.
- **Readings:** all four readings in the criterion now give the same outcome. It still rests on an assumption, because the paper names no model.
- **Authors' own values:** I also paired the authors' own single-trial values from their repository. None of the pairings gives their printed t, so how they formed pairs stays open.

## Added
- **Missing readings:** the switch test now has the voxel-mean, slice-timing-first and authors'-physiology readings.
- **Runs with an unsettled clock:** every model is refitted without those six runs. No main outcome changes, but the one surviving quadratic cluster disappears, and several near-threshold results move.
- **Field-map direction:** tested in all 42 participants, and the direction used fits best in every one.
- **Other checks requested:**
  - overlays of the worst normalizations
  - overlap with the authors' pre-SMA cluster, and region tests in this entry's own cluster
  - the authors' settings, participants, runs and code lines, printed from their files
- **Attention model:** over 100 more seeds, its yes/no difference is significant in only 58, though always in the same direction.

## Corrected
- Conclusions now say which outcomes depend on the reading, and that two failures (`rtpj-confidence-by-response` and `wholebrain-quadratic-detection-clusters`) may reflect the missing phys
[... 77 more lines not kept]
```

**Agent**

Now the record, executed notebooks.

**Agent calls Bash**

```bash
sed -n 1,420p attempts/mazor-2020-01.yaml
```

```
schema_version: 3
id: mazor-2020-01
datasets:
- archive: openneuro
  id: ds003669
  version: 1.0.0
  doi: 10.18112/openneuro.ds003669.v1.0.0
  relation: primary
paper: doi:10.7554/elife.53900
date: 2026-12-31
entry: mazor-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,1173p attempts/mazor-2020-01.yaml
```

```
<persisted-output>
Output too large (49KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f1117ae8-75bc-422c-810d-3b5aaee8f6fe/tool-results/bhlk0fqen.txt

Preview (first 2KB):
    50% are variants and agree.
- claim: fpc-no-quadratic-in-discrimination
  outcome: reproduced
  notebook: fmri_mazor_2020.ipynb
  output: claim:fpc-no-quadratic-in-discrimination
  notes: The coefficient in discrimination does not differ from zero in FPm (t(34) = 0.02, p = 0.99) or
    FPl (0.96, p = 0.35), nor in any variant.
  deviations:
  - The confidence rule for excluding participants is applied as the paper's code does, to the last run
    only. It gives the paper's 35 participants and run counts; the rule as the Methods state it gives
    39 (variant).
  - SPM12 (MATLAB) is replaced by a Python pipeline written for this entry. Normalization uses ANTs, unwarping
    leaves out the interaction of motion and field, and one AR(1) coefficient per run is estimated with
    DM-1 and used in every model.
  - No physiological regressors (O4b). The Methods include them, but the dataset has no recordings. A
    variant adds the columns kept in the authors' design files.
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR; cat > $TMPDIR/dump.py <<'E'
import nbformat,sys
nb=nbformat.read(sys.argv[1],4)
for i,c in enumerate(nb.cells):
    print(f"\n##### {i} {c.cell_type} {c.metadata.get('tags','')}")
    print(c.source)
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('--- OUT\n'+t)
E
python $TMPDIR/dump.py executed/mazor-2020/behaviour_mazor_2020.ipynb > $TMPDIR/B.txt
python $TMPDIR/dump.py executed/mazor-2020/fmri_mazor_2020.ipynb > $TMPDIR/F.txt; wc $TMPDIR/*.txt; echo $TMPDIR
```

```
945   9023  60942 /tmp/claude-1001/B.txt
  1677  18895 132455 /tmp/claude-1001/F.txt
  2622  27918 193397 total
/tmp/claude-1001
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml
r=yaml.safe_load(open('attempts/mazor-2020-01.yaml'))
seen={}
for o in r['outcomes'][22:]:
    print('\n==',o['claim'],o['outcome'],{k:v for k,v in o.items() if k not in('claim','outcome','notes','deviations','notebook','output')}); print(o['notes'])
    for d in o['deviations']:
        if d not in seen: seen[d]=len(seen); print('  NEW DEV',seen[d],d)
        else: print('  dev',seen[d])
print('\nFINDINGS')
for i,f in enumerate(r['findings'],1): print(i,f)
print([k for k in r]); v=r['verifications']; print(len(v),{k:x for k,x in v[0].items() if k!='claims'})
E
python $TMPDIR/rec.py
```

```
Exit code 1

== fpc-quadratic-in-detection reproduced {}
The quadratic coefficient in detection is positive in FPm (t(34) = 2.89, p = 0.007; paper 3.04) and FPl (4.35, p = 0.0001; paper 3.90), and in every variant. It is also larger than in discrimination in both (p = 0.019 and 0.013).
  NEW DEV 0 The confidence rule for excluding participants is applied as the paper's code does, to the last run only. It gives the paper's 35 participants and run counts; the rule as the Methods state it gives 39 (variant).
  NEW DEV 1 SPM12 (MATLAB) is replaced by a Python pipeline written for this entry. Normalization uses ANTs, unwarping leaves out the interaction of motion and field, and one AR(1) coefficient per run is estimated with DM-1 and used in every model.
  NEW DEV 2 No physiological regressors (O4b). The Methods include them, but the dataset has no recordings. A variant adds the columns kept in the authors' design files.
  NEW DEV 3 First-level settings (128 s high-pass filter, AR(1), slice order 1 to 48, no orthogonalization of modulators) are read from the design files in the paper's repository.
  NEW DEV 4 Slice timing follows realignment, as in the Methods (fMRI data preprocessing). The design files point to the reverse order, run as a variant.
  NEW DEV 5 Atlas regions use the maximum-probability labels; the paper gives no threshold. The maps at 25% and 50% are variants and agree.

== fpc-no-quadratic-in-discrimination reproduced {}
The coefficient in discrimination does not differ from zero in FPm (t(34) = 0.02, p = 0.99) or FPl (0.96, p = 0.35), nor in any variant.
  dev 0
  dev 1
  dev 2
  dev 3
  dev 4
  dev 5

[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
r=yaml.safe_load(open('attempts/mazor-2020-01.yaml'))
for c in r['verifications'][0]['claims']: print(c)
E
grep -n "verifications" -A25 attempts/mazor-2020-01.yaml | head -50; python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')); print(json.dumps(s['properties']['verifications'],indent=1))
E
for f in $(grep -l "critical" attempts/*.yaml | head -60); do python - $f <<'E'
import yaml,sys
r=yaml.safe_load(open(sys.argv[1]))
for v in r.get('verifications',[]):
    if v.get('findings') and len(r['verifications'])==2:
        print(sys.argv[1],{k:(x if k!='claims' else x[:1]) for k,x in v.items()}); sys.exit()
E
done | head -c 5000
```

**Agent calls Bash**

```bash
sed -n 1,500p $TMPDIR/B.txt
```

**Agent calls Bash**

```bash
sed -n 500,945p $TMPDIR/B.txt | cut -c1-600
```

```
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
KeyError: 'claims'
868:verifications:
869-- date: '2026-12-31'
870-  kind: agent
871-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
872-  reviewed: The first executed notebooks with the conclusion cells and the summary removed, the helper
873-    modules and the claims file, with the paper's full text. It ran no analysis on the recordings; it
874-    tested the helper functions on synthetic inputs and queried the archive's file list. Its report is
875-    transcripts/mazor-2020/verifier-1-report.md.
876-  results:
877-  - claim: performance-matched
878-    agrees: true
879-    outcome: reproduced
880-    reason: Accuracy is 75.1% and 76.1%, d' is 1.479 and 1.502. Paired tests give t = -0.90 and -0.30
881-      (B17).
882-    response: No change.
883-  - claim: responses-balanced
884-    agrees: true
[... 183 more lines not kept]
```

```
<persisted-output>
Output too large (29.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f1117ae8-75bc-422c-810d-3b5aaee8f6fe/tool-results/b7egbdjvm.txt

Preview (first 2KB):
##### 0 markdown 
# Mazor, Friston and Fleming (2020) from ds003669, part 1: data checks, behaviour and models

**Paper.** Mazor M, Friston KJ, Fleming SM (2020). Distinct neural contributions to metacognition for detecting,
but not discriminating visual stimuli. *eLife* 9:e53900. [doi:10.7554/elife.53900](https://doi.org/10.7554/elife.53900).
The claims file was written from the published article as PubMed Central serves it (PMC7170652), with its appendices.

**Dataset.** [OPENNEURO:ds003669](https://openneuro.org/datasets/ds003669/versions/1.0.0), snapshot 1.0.0,
doi:10.18112/openneuro.ds003669.v1.0.0. The paper cites no version. This is the only published snapshot. Every file is
read from the address the archive's API gives for that snapshot; the `id` of each kind of file read is printed below.

**What the dataset holds.** 46 participants with a structural image, field maps and five runs of BOLD, and events files
for 47 names. It has no README, no participants table, no description of the events columns and no physiological
recordings. Part 2 (`fmri_mazor_2020.ipynb`) tests the imaging claims.

**Method.** M1, O1 and so on are the numbered notes in the opening comment of `claims/mazor-2020.yaml`. The code of the paper
[... 26 more lines not kept]
```

```
<persisted-output>
Output too large (29.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f1117ae8-75bc-422c-810d-3b5aaee8f6fe/tool-results/b7oogyt8z.txt

Preview (first 2KB):
used = lambda x: x[[r in main.get(s, []) for s, r in zip(x.subject, x.run)]]
print("share with confidence 6, (a) mean over participants:", b[["top yes", "top no"]].mean().round(3).to_dict())
print("share with confidence 6, (b) all trials pooled:      yes", round((used(yes).confidence == 6).mean(), 3), "no", round((used(no).confidence == 6).mean(), 3))
every("share of 6, yes - no", "top yes", "top no")
every("confidence below 6, yes - no", "confidence below 6 yes", "confidence below 6 no")
--- OUT
share with confidence 6, (a) mean over participants: {'top yes': 0.455, 'top no': 0.262}
share with confidence 6, (b) all trials pooled:      yes 0.456 no 0.276
share of 6, yes - no [the paper's 35]          mean   0.1938  t(34) =   5.63  p = 2.61e-06  d = 0.95  BF01 = 0.000138
share of 6, yes - no [confidence rule over all mean   0.1824  t(38) =   5.81  p = 1.05e-06  d = 0.93  BF01 = 6.02e-05
share of 6, yes - no [rates over the whole run mean   0.1824  t(35) =   5.57  p = 2.89e-06  d = 0.93  BF01 = 0.000153
share of 6, yes - no [motion by range (O1b)]   mean   0.1948  t(34) =   5.72  p = 1.99e-06  d = 0.97  BF01 = 0.000107
confidence below 6, yes - no [the paper's 35]  mean   0.2117  t(34) =   2.39  p = 0.0224  d = 0.40  BF01 = 0.575
confidence below 6, yes - no [confidence rule  mean   0.1861  t(38) =   2.03  p = 0.0493  d = 0.33  BF01 = 1.18
confidence below 6, yes - no [rates over the w mean   0.2189  t(35) =   2.53  p = 0.0162  d = 0.42  BF01 = 0.44
confidence below 6, yes - no [motion by range  mean   0.2057  t(34) =   2.26  p = 0.0301  d = 0.38  BF01 = 0.739
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cells.py <<'E'
import sys,re
t=open(sys.argv[1]).read(); parts=re.split(r'\n(?=##### \d+ )',t)
for a in sys.argv[2:]:
    for p in parts:
        if p.startswith(f'##### {a} ') : print(p)
E
python - <<'E'
import yaml
r=yaml.safe_load(open('attempts/mazor-2020-01.yaml'))
for i,f in enumerate(r['findings'],1): print(i,f)
for o in r['outcomes'][-3:]: print(o)
E
```

```
1 {'kind': 'metadata_error', 'statement': 'The onsets in the events files of MP02376 and MP02408 count from the sixth volume and those of all others from the first. The first trial starts at 10.03 or 10.08 s in the ten runs of these two and at 26.83 to 26.89 s elsewhere, a shift of 16.8 s, five volumes. The BOLD signal fits the events best with each set on its own clock. An analysis that takes the files as given places the events of these two participants 16.8 s early.', 'severity': 'critical', 'notebook': 'behaviour_mazor_2020.ipynb', 'output': 'finding-onset-clocks'}
2 {'kind': 'metadata_error', 'statement': "The five events files of sub-MP02340 are identical to those of sub-MP02319 in every value (1664 rows), and sub-MP02340 has no images. One participant's behaviour is deposited under two names, so an analysis of the events alone counts it twice.", 'severity': 'critical', 'notebook': 'behaviour_mazor_2020.ipynb', 'output': 'finding-duplicate-participant'}
3 {'kind': 'data_missing', 'statement': "The dataset has no physiological recordings, though the paper's first-level models include regressors for physiological measures. The authors' design files have such columns for 133 of the 148 runs used here. Adding those columns changes two whole-brain outcomes from not reproduced to partially reproduced.", 'severity': 'major', 'notebook': 'fmri_mazor_2020.ipynb', 'output': 'finding-physiology-missing'}
4 {'kind': 'metadata_error', 'statement': 'SliceTiming is zero for all 48 slices in the sidecars of 103 of the 230 BOLD runs, in 42 participants. The other 127 runs give ascending times from 0 to 3.29 s. The zeros are wrong for a 2D sequence with a repetition time of 3.36 s, and a pipeline that reads them makes no slice timing correction in those runs.', 'severity': 'minor', 'notebook': 'behaviour_mazor_2020.ipynb', 'output': 'finding-slice-timing'}
5 {'kind': 'metadata_insufficient', 'statement': 'sub-MP02523 has events for six runs and images for five. The images of ru
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python cells.py B.txt 1 2 3 4 5 6 7 8 11 12 13 14; cd - >/dev/null
```

```
##### 1 code 
import warnings
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import detconf as dc
import fmri
import models

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 120)

files = dc.list_files()
events = dc.load_events(files)
trials = dc.trials_of(events)
print(f"dataset {dc.DATASET} version {dc.VERSION}: {len(files)} files, {sum(f['size'] for f in files.values()) / 1e9:.1f} GB")
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python cells.py B.txt 15 16 17 18 19 40 66 67 68 69 70; cd - >/dev/null
```

```
##### 15 code ['finding-missing-descriptions']
runs_with = lambda tail: {(n.split("/")[0][4:], int(n.split("run-")[1][:2])) for n in files if n.endswith(tail)}
print("events files without BOLD:", sorted(runs_with("events.tsv") - runs_with("bold.nii")))
print("BOLD files without events:", sorted(runs_with("bold.nii") - runs_with("events.tsv")))
print("described:", [n for n in files if n.endswith(("events.json", "participants.tsv", "README"))] or "no events.json, participants.tsv or README")
print("signal of MP02523's run 5 images explained by its events of run 5 and of run 6:",
      [round(float(explained("MP02523", 5, [-16.8], k)[0]), 4) for k in (5, 6)], "| run 4 images, events of run 4 and 5:",
      [round(float(explained("MP02523", 4, [-16.8], k)[0]), 4) for k in (4, 5)])
--- OUT
events files without BOLD: [('MP02340', 1), ('MP02340', 2), ('MP02340', 3), ('MP02340', 4), ('MP02340', 5), ('MP02523', 6)]
BOLD files without events: []
described: no events.json, participants.tsv or README

--- OUT
signal of MP02523's run 5 images explained by its events of run 5 and of run 6: [0.0409, 0.0364] | run 4 images, events of run 4 and 5: [0.0499, 0.0261]


##### 16 markdown 
`sub-MP02523` has a sixth events file and five runs of images. The fifth images fit the events of run 5 somewhat better than those of run 6, but less clearly
than the fourth fit theirs, so which events belong to them is not settled. This participant is not among the paper's 35.
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python cells.py F.txt 0 1 2 3 4 5 6 7 | cut -c1-1500 ; cd - >/dev/null
```

```
##### 0 markdown 
# Mazor, Friston and Fleming (2020) from ds003669, part 2: imaging

**Paper.** Mazor M, Friston KJ, Fleming SM (2020). Distinct neural contributions to metacognition for detecting,
but not discriminating visual stimuli. *eLife* 9:e53900. [doi:10.7554/elife.53900](https://doi.org/10.7554/elife.53900).
The claims file was written from the published article as PubMed Central serves it (PMC7170652), with its appendices.

**Dataset.** [OPENNEURO:ds003669](https://openneuro.org/datasets/ds003669/versions/1.0.0), snapshot 1.0.0,
doi:10.18112/openneuro.ds003669.v1.0.0. The paper cites no version. This is the only published snapshot. Every file is
read from the address the archive's API gives for that snapshot; the `id` of each kind of file read is printed below.

**What was done.** The images of 42 participants are preprocessed and modelled from the raw files, in Python, following the Methods (SPM12)
with the settings of the paper's code. Part 1 (`behaviour_mazor_2020.ipynb`) has the data checks, the exclusions, the behaviour and the simulations. M1, O1 and
so on are the numbered notes in the opening comment of `claims/mazor-2020.yaml`.

**Readings.** Where the paper leaves a method open, every reading is run and printed under these names:

- main: the 35 participants; the model fitted to a region's mean series (O7a); contrast weights rebalanced over the regressors a participant has (O6a);
  maximum-probability atlas labels (O8a); slice timing after realignment, as the Methods have it (O3); no physiological regressors, as the dataset has no recordings (O4b);
  modulators not orthogonalized (O5a; the `orth` field of the authors' design files is 0, so this one is settled); the authors' clusters for the four regions defined by clusters (O9b),
[... 201 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python cells.py F.txt 8 9 10 11 12 13 14 15 16| cut -c1-1500; cd - >/dev/null
```

```
##### 8 code ['sanity']
q = pd.DataFrame({r["subject"]: {"runs": len(r["runs"]), "T1 to template r": r["qc"]["t1_corr"], "field-map shift SD, voxels": r["qc"]["shift_sd"],
                                 "largest shift, mm": max(np.abs(m[:, :3]).max() for m in r["motion"].values()),
                                 "mean AR(1)": np.mean(r["rho"]), "voxels without data": int(np.sum(r["bad"]))} for r in done.values()}).T
print(q.describe().loc[["mean", "min", "max"]].round(3).to_string())
print("lowest match to the template:", q["T1 to template r"].nsmallest(3).round(2).to_dict())

clock = {(r["subject"], k): np.array(c) for r in done.values() for k, c in zip(r["runs"], r["clock"])}
best = {k: fmri.SHIFTS[int(np.argmax(c))] for k, c in clock.items()}
print("\nonsets as used, moved by the shift that explains most signal, s (runs):", pd.Series(best).value_counts().to_dict())
print("runs with another best shift:", {k: v for k, v in best.items() if v})
print("MP02376:", [v for k, v in best.items() if k[0] == "MP02376"], "MP02408:", [v for k, v in best.items() if k[0] == "MP02408"])

lack = {r["subject"]: [k for k in fmri.DET + fmri.DIS if k + "*1" not in r["beta"]["DM1"][0]] for r in M}
print("\nDM-1 confidence modulators a participant lacks:", {k: v for k, v in lack.items() if v})

same = {"confidence": 1, "confidence by response": -1, "confidence by task": 1, "quadratic by task": 1, "task": 1}
print("\ncorrelation over the brain with the authors' group t map:")
print({k: round(float(np.corrcoef(group(k, "main")[0], s * author_maps[k][ICV])[0, 1]), 2) for k, s in same.items()})

[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python cells.py F.txt 30 31 32 36 37 38 39 40 41 58 59| cut -c1-1500; cd - >/dev/null
```

```
##### 30 markdown 
### Rtpj confidence by response

`rtpj-confidence-by-response`: In detection, the linear effect of confidence was more negative for "no" than for "yes" responses in the right temporoparietal junction, in a cluster of 101 voxels with its peak at [54,-46,26].

##### 31 code ['claim:rtpj-confidence-by-response']
for sign, way in ((1, "yes above no"), (-1, "no above yes")):
    print(way); whole_brain("confidence by response", sign, [(54, -46, 26)])
print("\nin the authors' cluster (O9b):"); table({"yes - no": "confidence by response"}, ["rTPJ"])
t, e, k = group("confidence by response", "authors' physiology")
for c in fmri.clusters(t, e, ICV, k - 1)[0]:
    if c["p_cluster"] < .05:
        m = c["mask"][ICV]; f = fmri.coefficients(fmri.confidence_curves(P, None, m))
        print(f"\nO9a, the cluster found with the authors' physiology ({c['voxels']} voxels, {int((c['mask'] & rois['rTPJ']).sum())} of them in the authors' cluster), same model:",
              {f"{a}, {b}": f"t {t_p(f[a][b])[0]:+.2f}, p {t_p(f[a][b])[1]:.3g}" for a, b in (("quadratic", "all"), ("quadratic", "task"), ("linear", "response"))})
fig, ax = plt.subplots(1, 2, figsize=(8, 3.6))
b = np.zeros(ICV.shape); b[ICV] = group("confidence by response", "main")[0]
for a, m, title in zip(ax, (b, -author_maps["confidence by response"]), ("this entry", "authors' map")):
    im = a.imshow(m[:, :, at((54, -46, 26))[2]].T, origin="lower", vmin=-6, vmax=6, cmap="RdBu_r"); a.set_title(f"{title}, z = 26 mm, t"); a.axis("off")
    a.plot(*at((54, -46, 26))[:2], "k+", ms=12)
[... 196 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python cells.py F.txt 68 69 70 71 74 75 76 77 78| cut -c1-1500; cd - >/dev/null
```

```
##### 68 markdown 
**Result: reproduced.** The quadratic coefficients of yes and no do not differ in any of the five regions (smallest p = 0.15). One variant finds a difference, in pre-SMA without the unsettled runs (p = 0.047), which would make the claim partially reproduced. The mean coefficients are positive for both responses in all five.

##### 69 markdown 
### Metacognitive efficiency uncorrelated

`metacognitive-efficiency-uncorrelated`: Across participants, metacognitive efficiency (meta-d'/d') was not reliably correlated with the linear or quadratic effect of confidence in any of the three clusters, for either task.

##### 70 code ['claim:metacognitive-efficiency-uncorrelated']
def correlations(measure, pairs, q):
    """measure: {task: values by participant}; Spearman and Pearson with coefficients in the three clusters."""
    rows = []
    for task, x in measure.items():
        for k in pairs:
            for r in ["right STS", "pre-SMA", "right BA10"]:
                y = values((k, task), r, q); ok = ~np.isnan(x) & ~np.isnan(y)
                s, p = stats.spearmanr(x[ok], y[ok]), stats.pearsonr(x[ok], y[ok])
                rows.append(dict(task=task, coefficient=k, region=r, spearman=s.statistic, p_s=s.pvalue, pearson=p.statistic, p_p=p.pvalue))
    return pd.DataFrame(rows)

[... 212 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python cells.py F.txt 79 80 81 82 83 84 85 86 87 88| cut -c1-1500; cd - >/dev/null
```

```
##### 79 markdown 
### Global confidence correct trials

`global-confidence-correct-trials`: In the global confidence model, of the seven ROIs only vmPFC (negative) and BA46 (positive) showed a significant linear effect of confidence in correct responses, opposite to the direction expected.

##### 80 code ['claim:global-confidence-correct-trials']
SEVEN = ["vmPFC", "pMFC", "precuneus", "ventral striatum", "FPl", "FPm", "BA46"]
table({"confidence": "confidence, correct trials", "main effect of correct trials": "correct trials, main effect"}, SEVEN)
print("\nthe paper's table:   vmPFC -3.06, pMFC -2.48, precuneus 2.30, ventral striatum -1.51, FPl 1.52, FPm -1.46, BA46 3.77")
for m, how in ((7, "(a) seven regions"), (5, "(b) five regions")):
    print(how, {k: [r for r in SEVEN if t_p(values(k, r))[1] < .05 / m] for k in ("confidence, correct trials", "correct trials, main effect")})
g = author_maps["global confidence, correct"][ICV]
for k in ("confidence, correct trials", "correct trials, main effect"):
    print(f"authors' map of the global confidence contrast against this entry's '{k}': correlation {np.corrcoef(g, group(k, 'main')[0])[0, 1]:.2f}")
--- OUT
main, confidence: vmPFC t(34) = 3.36, p = 0.00196, mean 0.0428, 27 of 35 above 0; pMFC t(34) = -5.70, p = 2.09e-06, mean -0.0708, 3 of 35 above 0; precuneus t(34) = 1.92, p = 0.0631, mean 0.0168, 24 of 35 above 0; ventral striatum t(34) = 2.91, p = 0.00627, mean 0.0155, 28 of 35 above 0; FPl t(34) = -1.97, p = 0.0565, mean -0.0251, 13 of 35 above 0; FPm t(34) = 0.32, p = 0.75, mean 0.00414, 21 of 35 above 0; BA46 t(34) = -3.64, p = 0.000901, mean -0.032, 8 of 35 above 0
main, main effect of correct trials: vmPFC t(34) = -3.22, p = 0.00283, mean -0.239, 9 of 35 above 0; pMFC t(34) = -2.42, p = 0.0208, mean -0.209, 14 of 35 above 0; precuneus t(34) = 1.05, p = 0.3, mean 0.0515, 19 of 35 above 0; ventral striatum t(34) = -3.11, p = 0.00376, mean -0.0792, 11 of 35 above 0; FPl t(34) = -1.61, p = 0.117, mean -0.15, 15 o
[... 215 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/mazor-2020.yaml'))
for x in c['claims']:
    if x['id'] in ('metacognitive-efficiency-uncorrelated','variance-ratio-uncorrelated','prespecified-rois-no-quadratic','switch-against-repeat','no-main-effect-of-task','cross-classification-visibility','rtpj-linear-interaction-survives','fpm-linear-interactions','global-confidence-correct-trials','confidence-linear-no-interaction-rois'): print(x['id'],'\n ST',x['statement'],'\n CR',x['criterion'],'\n EX',x.get('expected'),'\n')
E
grep -n "M5\|O1 \|O1\.\|O3\b" claims/mazor-2020.yaml | head -20; cat entries/mazor-2020/detconf.py | sed -n 1,200p; git ls-files executed transcripts/mazor-2020 | head
```

```
confidence-linear-no-interaction-rois 
 ST In the pMFC, vmPFC, ventral striatum and precuneus the linear effect of confidence did not differ between tasks, between the two discrimination responses, or between the two detection responses. 
 CR M1, M4 to M6 and M12, on the confidence modulators of DM-1, under O3, O4 and O6 to O8. A claim of absence, judged on two-tailed one-sample t-tests of the ROI contrast values at p < 0.05, uncorrected, as the printed p-values are. Reproduced when none of the 12 tests is significant, partially reproduced when one is, not reproduced when two or more are. All 12 t-values are reported. 
 EX None 

rtpj-linear-interaction-survives 
 ST In the rTPJ cluster the linear effect of confidence still differed between "yes" and "no" responses when a quadratic term was in the model. 
 CR As for rtpj-quadratic, on the linear coefficients of M10, yes minus no. Reproduced when the difference is positive (more negative for no) at p < 0.05, two-tailed. The 33 degrees of freedom imply that one participant had no fit for one response, which the rule of more than three levels in M10 would explain. The cluster was selected for this same linear difference, so the test is not independent of the selection; the paper uses it to show that the effect outlives the quadratic term. 
 EX None 

prespecified-rois-no-quadratic 
 ST The pMFC, precuneus, ventral striatum and vmPFC showed no quadratic effect of confidence. 
 CR M1, M4, M5, M9, M10 and M12, under O3 to O5, O7 and O8. A claim of absence, judged on the t-test of the overall quadratic coefficient (compareCoefs.m) at p < 0.05, two-tailed, uncorrected as in the legends of Figures 3 and 4. Reproduced when none of the four ROIs is significant, partially reproduced when one is, not reproduced when two or more are. The same for detection and discrimination alone is shown as a variant. 
 EX None 

fpm-linear-interactions 
 ST In FPm the linear effect of confidence was more negative for detection than for discrim
[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://raw.githubusercontent.com/matanmazor/detectionVsDiscrimination_fMRI/300b45439756c90dfc3656255305675b50e60f46/analysis/excludeSubjects.m; sed -n 200,298p entries/mazor-2020/detconf.py; grep -n "excludeSubjects\|last run\|80%" entries/mazor-2020/*.py entries/mazor-2020/*.ipynb entries/mazor-2020/README.md claims/mazor-2020.yaml attempts/mazor-2020-01.yaml | cut -c1-330 | grep -v "deviations" | sort -u -t: -k1,1 -k3 | head -40
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python cells.py F.txt 19 20 22 23 25 26 28 29 34 35| cut -c1-1300; cd - >/dev/null
```

```
##### 19 code ['claim:confidence-linear-rois']
table({"confidence": "confidence"}, ["vmPFC", "pMFC", "precuneus", "ventral striatum"])
print("\n(b) voxels of the group map at p < 0.001 in each region, positive and negative")
for q in WHOLE:
    t, _, k = group("confidence", q); u = stats.t.isf(.001, k - 1)
    print(f"{q:20s}", {r: (int((t[rois[r][ICV]] > u).sum()), int((t[rois[r][ICV]] < -u).sum())) for r in ["vmPFC", "pMFC", "precuneus", "ventral striatum"]})
--- OUT
main, confidence: vmPFC t(34) = 3.37, p = 0.00189, mean 0.0444, 29 of 35 above 0; pMFC t(34) = -6.19, p = 4.86e-07, mean -0.0718, 3 of 35 above 0; precuneus t(34) = 2.87, p = 0.00709, mean 0.0341, 24 of 35 above 0; ventral striatum t(34) = 3.00, p = 0.005, mean 0.0119, 25 of 35 above 0

t (p), * below 0.05
                                             vmPFC            pMFC       precuneus ventral striatum
test       reading                                                                                 
confidence main                     +3.37 (0.002)*  -6.19 (0.000)*  +2.87 (0.007)*   +3.00 (0.005)*
           voxel mean (O7b)         +3.64 (0.001)*  -6.02 (0.000)*  +2.91 (0.006)*   +2.84 (0.008)*
           complete only (O6b)      +3.07 (0.004)*  -5.98 (0.000)*  +2.58 (0.015)*   +3.39 (0.002)*
           authors' physiology      +3.33 (0.002)*  -5.99 (0.000)*  +3.28 (0.002)*   +2.57 (0.015)*
           slice timing first       +3.34 (0.002)*  -6.22 (0.000)*  +2.78 (0.009)*   +3.14 (0.003)*
           unsettled runs left out  +3.75 (0.001)*  -6.47 (0.000)*  +3.44 (0.002)*   +2.49 (0.018)*
           39 participants          +3.76 (0.001)*  -6.86 (0.000)*  +3.27 (0.002)*   +3.79 (0.001)*

[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python cells.py F.txt 43 44 46 47 49 50 52 53 | cut -c1-900; cd - >/dev/null
```

```
##### 43 code ['claim:prespecified-rois-no-interaction-categorical']
table({f"{k}, {v}": (k, v) for k in ("linear", "quadratic") for v in ("task", "response")}, ["vmPFC", "pMFC", "precuneus", "ventral striatum"])
--- OUT
main, linear, task: vmPFC t(34) = -1.14, p = 0.262, mean -0.0214, 16 of 35 above 0; pMFC t(34) = -1.41, p = 0.166, mean -0.0288, 14 of 35 above 0; precuneus t(34) = -0.66, p = 0.513, mean -0.00956, 15 of 35 above 0; ventral striatum t(34) = -0.46, p = 0.646, mean -0.00333, 19 of 35 above 0
main, linear, response: vmPFC t(33) = 1.61, p = 0.117, mean 0.0499, 22 of 34 above 0; pMFC t(33) = -0.38, p = 0.709, mean -0.0112, 14 of 34 above 0; precuneus t(33) = -0.89, p = 0.38, mean -0.0237, 18 of 34 above 0; ventral striatum t(33) = 0.23, p = 0.823, mean 0.00263, 15 of 34 above 0
main, quadratic, task: vmPFC t(34) = 1.46, p = 0.154, mean 0.0252, 21 of 35 above 0; pMFC t(34) = 1.35, p = 0.185, mean 0.0152, 17 of 35 above 0; precuneus t(34) = 1.02, p = 0.314, mean 0.0103, 21 of 35 above 0; ventral striatum t(34) = 0.81, p = 0.424, mean 0.00436, 18 of 35 above 0
main, quadratic, response: vmPFC t(33) = -1.10, p = 0.278, mean -0.0315, 18 of 34 above 0; pMFC t(33) = 0.71, p = 0.483, mean 0.0148, 16 of 34 above 0; precuneus t(33) = 0.67, p = 0.51, mean 0.0103, 17 of 34 above 0; ventral striatum t(33) = 0.85, p = 0.4, mean 0.00652, 18 of 34 above 0

t (p), * below 0.05
                                                      vmPFC            pMFC       precuneus ventral striatum
test                reading                                                                                 
linear, response    main                     +1.61 (0.117)   -0.38 (0.709)   -0.89 (0.380)    +0.23 (0.823) 
                    voxel mean (O7b)         +2.13 (0.041)*  -0.29 (0.770)   -0.86 (0.395)    +0.28 (0.782) 
                    authors' physiology      +2.66 (0.012)*  -0.39 (0.697)   -0.42 (0.676)    +0.68 (0.501) 
                    slice timing first       +1.51 (0.141)  
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python cells.py F.txt 55 56 61 62 64 65 67 73 | cut -c1-900; cd - >/dev/null
```

```
##### 55 code ['claim:fpm-linear-interactions']
table({"detection - discrimination": ("linear", "task"), "yes - no": ("linear", "response")}, ["FPm"])
--- OUT
main, detection - discrimination: FPm t(34) = -2.50, p = 0.0176, mean -0.0458, 12 of 35 above 0
main, yes - no: FPm t(33) = 0.90, p = 0.377, mean 0.0293, 19 of 34 above 0

t (p), * below 0.05
                                                               FPm
test                       reading                                
detection - discrimination main                     -2.50 (0.018)*
                           voxel mean (O7b)         -2.51 (0.017)*
                           atlas at 25% (O8b)       -2.53 (0.016)*
                           atlas at 50% (O8b)       -2.42 (0.021)*
                           authors' physiology      -2.10 (0.044)*
                           slice timing first       -2.16 (0.038)*
                           unsettled runs left out  -2.35 (0.025)*
                           39 participants          -2.18 (0.035)*
yes - no                   main                     +0.90 (0.377) 
                           voxel mean (O7b)         +0.86 (0.399) 
                           atlas at 25% (O8b)       +0.87 (0.391) 
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json,sys
D='entries/mazor-2020/'
def load(f): return json.load(open(D+f)), open(D+f).read()
def src(c): return ''.join(c['source'])
def put(c,s): c['source']=s.splitlines(True)
def rep(nb,i,a,b):
    s=src(nb['cells'][i]); assert s.count(a)==1,(i,s.count(a),a); put(nb['cells'][i],s.replace(a,b))
B,bt=load('behaviour_mazor_2020.ipynb'); F,ft=load('fmri_mazor_2020.ipynb')
for nb,t in((B,bt),(F,ft)):
    print('format preserved', json.dumps(nb,indent=1,ensure_ascii=False)+'\n'==t)
# ---- behaviour
rep(B,7,'first.round(1).value_counts()','first.round(2).value_counts()')
rep(B,8,"of MP02376, the 0.033 s being the stimulus (part 2 prints this in its data check).","of MP02376, the 0.033 s being the stimulus (part 2 prints this in its data check). They have no file for MP02408, who is not in the paper's sample.")
rep(B,17,'''print("\\nexcludeSubjects.m, the 80% rule:"); print("\\n".join(l for l in rule if "global_conf_matrix" in l))''',
'''start = next(k for k, l in enumerate(rule) if "2. Exclude" in l); k = next(k for k, l in enumerate(rule) if "global_conf_matrix =" in l)
print("\\nexcludeSubjects.m, the 80% rule:"); print("\\n".join(f"{j + 1}: {rule[j]}" for j in range(k, k + 7)))
print("lines after '2. Exclude' that are neither blank nor commented out:", [l for l in rule[start:] if l.strip() and not l.startswith("%")])''')
s=src(B['cells'][17]); put(B['cells'][17], s+'''
limit = dc.run_exclusions(trials[trials.subject != "MP02340"])
limit = limit[(limit.bias - .8).abs() < 1e-9]
print("\\nruns with one response in exactly 80% of a task's trials:")
print(limit.assign(**{"dropped by this rule": limit.x_bias, "participant kept": limit.subject.isin(list(main))})[["subject", "run", "bias", "dropped by this rule", "participant kept"]].to_string(index=False))''')
rep(B,18,'''rule keeps 39 people. `excludeSubjects.m` computes the matrix over all runs but then tests the matrix of the last run, and with that the
35 participants and every count of usable runs in the paper come out.''',
'''rule keeps 39 people. The published `excludeSubjects.m` has the rule in a block that is commented out, so it does not show what was run. There a matrix is computed over
all runs (its row for yes over the last run only), but the matrix tested is that of the last run. With the last run tested, the
35 participants and every count of usable runs in the paper come out.''')
s=src(B['cells'][18]); a=s.index('Two runs lie exactly'); b=s.index('\n\n## Behaviour')
print('OLD:',s[a:b])
put(B['cells'][18], s[:a]+"LIMITTEXT"+s[b:])
rep(B,67,"The sample follows the exclusion rule of the paper's code, which gives the\npaper's counts, and not the rule as the Methods state it.",
"The sample follows the confidence rule found in commented-out lines of the paper's code, which gives the\npaper's counts, and not the rule as the Methods state it.")
# ---- imaging
rep(F,0,"the confidence rule of the Methods in place of the one in the code (part 1)","the confidence rule of the Methods in place of the one in the commented-out lines of the code (part 1)")
rep(F,6,"def whole_brain(name, sign, printed=(), search=None):","def whole_brain(name, sign, printed=(), search=None, within=()):")
rep(F,6,"for p in printed))\n","for p in printed))\n            if within: print(\"      voxels shared with the regions:\", {r: int((c[\"mask\"] & rois[r]).sum()) for r in within})\n")
rep(F,38,"The sign is the paper's in every variant, and p is lowest without the unsettled runs (0.062) and with the authors' physiological columns (0.073).",
"The sign is the paper's in every variant, and in the authors' cluster p is lowest without the unsettled runs (0.062) and with the authors' physiological columns (0.073). In the cluster that the model with those columns finds (O9a, output of `rtpj-confidence-by-response`) it is 0.066.")
rep(F,41,"and under either of these the claim would be reproduced. In the other variants it is significant (p of 0.012 to 0.043).",
"""and under either of these the claim would be reproduced. In the other variants it is significant (p of 0.012 to 0.043).
Slice timing first is more than one variant among others. The authors' design files show that it is the order they used in all 35 participants (data check), so under the paper's actual processing order the claim would be reproduced. The main reading keeps the order the Methods state, as the claims file asks, and the outcome follows it.""")
rep(F,70,'''{int((c.p_p < .05 / 12).sum())}")''','''{int((c.p_p < .05 / 12).sum())}",
          "| outcome by the criterion (uncorrected Spearman):", ("reproduced", "partially reproduced", "not reproduced")[min(2, int((c.p_s < .05).sum()))])
    for _, v in c[(c.p_s < .05) | (c.p_p < .05)].iterrows():
        print(f"      {v.task}, {v.coefficient}, {v.region}: Spearman {v.spearman:.2f} (p {v.p_s:.3f}), Pearson {v.pearson:.2f} (p {v.p_p:.3f})")''')
rep(F,71,"**Result: reproduced.**","**Result: reproduced, depending on the sample.**")
rep(F,71,"Without correction, one Pearson correlation is significant with voxel means and one without the unsettled runs, and one of each kind with 39 participants. None survives correction over the 12.",
"""The criterion judges uncorrected Spearman correlations. With 39 participants one of them is significant, which would make the claim partially reproduced.
Pearson correlations, the other reading, give one below 0.05 with voxel means, one without the unsettled runs and one with 39 participants. None of either kind survives correction over the 12.""")
rep(F,78,"The other three readings of the criterion give the same outcome, with p = 0.24, 0.056 and 0.070 in FPl.",
"In the main sample the other three readings of the criterion give the same outcome, with p = 0.24, 0.056 and 0.070 in FPl. They do not in every variant.")
rep(F,78,"Some variants of reading (b) reach the paper's threshold in FPl with nothing elsewhere (p of 0.039 to 0.054), as does the pairing by orientation in reading (a)(i) (p = 0.0547). With the authors' physiological columns reading (a)(i) gives nothing in FPl (p = 0.76) and a difference in FPm (p = 0.038).",
"Four variants of reading (b) would make the claim reproduced, with FPl at the paper's threshold and nothing elsewhere: (b)(i) with voxel means, with the atlas at 50% and with 39 participants, and (b)(ii) with voxel means (p of 0.039 to 0.054). So would pairing by orientation in reading (a)(i) (p = 0.0547). With the authors' physiological columns reading (a)(i) gives nothing in FPl (p = 0.76) and a difference in FPm (p = 0.038), which would make the claim not reproduced.")
rep(F,81,"where the table has -3.06, -2.48, 2.30, -1.51, 1.52, -1.46 and 3.77, and","where the table has -3.06, -2.48, 2.30, -1.51, 1.52, -1.46 and 3.77. The values are close in vmPFC, pMFC and BA46, and only the signs agree in precuneus, ventral striatum and FPm. Also,")
rep(F,83,'whole_brain("task", sign)','whole_brain("task", sign, within=SEVEN)')
rep(F,84,"None of their peaks is in one of the seven regions.","OVERLAPTEXT")
rep(F,86,'print("\\ncorrected p, main sample")\nfor key in [(a, b) for a in "ab" for b in ("i", "ii")]:\n    for side in ("two-tailed", "one-tailed"):',
'print("\\ncorrected p")\nfor name, key in [(n, (a, b)) for n in ("main", "39 participants") for a in "ab" for b in ("i", "ii")]:\n    for side in ("two-tailed", "one-tailed"):')
rep(F,86,'t_p(acc["main", key, r]); p = p if','t_p(acc[name, key, r]); p = p if')
rep(F,86,'print(key, side, out)','print(name, key, side, out)')
rep(F,87,"Neither region passes the corrected threshold under any reading of the median split, the correction or the sidedness.",
"Neither region passes the corrected threshold under any reading of the median split, the correction or the sidedness. With 39 participants pMFC has p = 0.039 in reading (a)(i) and BA46 p = 0.038 in (b)(i) before correction, and neither passes after it (DECODETEXT).")
rep(F,88,"`quadratic-similar-for-yes-and-no` and `switch-against-repeat` would change under at least one variant. Each result above says which.",
"`quadratic-similar-for-yes-and-no`, `metacognitive-efficiency-uncorrelated` and `switch-against-repeat` would change under at least one variant. Each result above says which. `prespecified-rois-no-quadratic` would be reproduced with slice timing first, the order the authors used.")
rep(F,88,"| metacognitive-efficiency-uncorrelated | reproduced |","| metacognitive-efficiency-uncorrelated | reproduced (one correlation with 39 participants) |")
rep(F,88,"| prespecified-rois-no-quadratic | partially reproduced |","| prespecified-rois-no-quadratic | partially reproduced (near threshold) |")
for nb,f in((B,'behaviour_mazor_2020.ipynb'),(F,'fmri_mazor_2020.ipynb')):
    open(D+f,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
E
python $TMPDIR/edit.py
python - <<'E'
p='entries/mazor-2020/detconf.py'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r("gives the variant of O1: the 80% confidence rule on the last run, as excludeSubjects.m has it.","gives the variant of O1: the 80% confidence rule on the last run, as excludeSubjects.m has it\n    in a block that is commented out there.")
r("is the 80% confidence rule as the paper's code applies it, which gives","is the 80% confidence rule as the commented-out lines of the paper's code have it, which gives")
open(p,'w').write(s)
E
grep -n "commented" -A3 entries/mazor-2020/detconf.py; git diff --stat
V=executed/mazor-2020/.venv/bin/python; cd entries/mazor-2020; PYTHONDONTWRITEBYTECODE=1 ../../$V - <<'E'
import json,numpy as np,pandas as pd,detconf as dc,fmri
files=dc.list_files(); ev=dc.load_events(files); trials=dc.trials_of(ev)
print(trials.groupby(["subject","run"]).onset.min().round(2).value_counts().to_dict())
main=dc.sample(trials)
rule=dc.code_text(fmri.CODE_URL+"analysis/excludeSubjects.m")
src=''.join(json.load(open('behaviour_mazor_2020.ipynb'))['cells'][17]['source'])
exec(src[src.index('start = next'):src.index('others =')]); exec(src[src.index('limit = '):])
E
cd ../..; git status --short entries
```

```
format preserved True
format preserved True
OLD: Two runs lie exactly on the 80%
limit for one response; the code's comparison in floating point drops one (MP02332, run 4) and keeps the other (MP02333, run 3).
122:    in a block that is commented out there.
123-    """
124-    rows = []
125-    for s, g in t.groupby("subject"):
--
148:    `last_run_only` is the 80% confidence rule as the commented-out lines of the paper's code have it, which gives the paper's 35
149-    participants; False gives the rule as the Methods state it. `motion` is {(subject, run): mm}. sub-MP02340
150-    repeats the events of sub-MP02319 and has no images, so it is left out.
151-    """
 entries/mazor-2020/behaviour_mazor_2020.ipynb | 22 +++++++++-----
 entries/mazor-2020/detconf.py                 |  5 +--
 entries/mazor-2020/fmri_mazor_2020.ipynb      | 44 +++++++++++++++------------
 3 files changed, 42 insertions(+), 29 deletions(-)
{26.83: 191, 26.86: 9, 26.84: 9, 10.03: 9, 26.87: 8, 26.88: 3, 26.85: 3, 26.89: 3, 10.08: 1}

excludeSubjects.m, the 80% rule:
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
D='entries/mazor-2020/'
def r(f,a,b):
    s=open(D+f).read(); assert s.count(a)==1,(f,a,s.count(a)); open(D+f,'w').write(s.replace(a,b))
r('behaviour_mazor_2020.ipynb','LIMITTEXT','''Four runs lie exactly on the 80%\\n",
    "limit for one response, two of them in participants who are kept (printed above). The code's comparison in floating point drops one of these two (MP02332, run 4) and keeps the other (MP02333, run 3).''')
r('detconf.py',"""    Two runs lie exactly on the limit, and there floating point decides: 0.8 is out and 0.2 is not. MP02332 run 4
    (80% anticlockwise) is therefore dropped and MP02333 run 3 kept,""","""    Four runs lie exactly on the limit, and there floating point decides: 0.8 is out and 0.2 is not. Of the two in
    participants who are kept, MP02332 run 4 (80% anticlockwise) is therefore dropped and MP02333 run 3 kept,""")
r('fmri_mazor_2020.ipynb','OVERLAPTEXT','None of the three shares a voxel with any of the seven regions.')
r('fmri_mazor_2020.ipynb','neither passes after it (DECODETEXT).','neither passes after it (corrected p above 0.05 in every reading).')
# README
r('README.md',"and the group maps follow the authors' maps,\nbut","and the group maps of four confidence contrasts follow the authors' maps\n(correlations of 0.60 to 0.85),\nbut")
r('README.md',"`fpc-positive-quadratic`, `rba10-linear-by-task`, `quadratic-similar-for-yes-and-no` and `switch-against-repeat`. The notebook says which variants.",
"`fpc-positive-quadratic`, `rba10-linear-by-task`, `quadratic-similar-for-yes-and-no`, `metacognitive-efficiency-uncorrelated` and `switch-against-repeat`. The notebook says which variants.\n`prespecified-rois-no-quadratic` would be reproduced with slice timing first, which is the order the authors used although the Methods state the reverse.")
r('README.md',"field-map correction in every participant;","field-map correction in the 42 participants whose images are modelled;")
E
grep -n "precuneus\|pMFC" entries/mazor-2020/fmri.py | head; sed -n 52,75p entries/mazor-2020/README.md
python - <<'E'
import json,ast
for f in('behaviour','fmri'):
    nb=json.load(open(f'entries/mazor-2020/{f}_mazor_2020.ipynb'))
    for c in nb['cells']:
        if c['cell_type']=='code': ast.parse(''.join(c['source']))
E
grep -n "two maps\|Two of the group\|NeuroVault" entries/mazor-2020/README.md
git diff entries/mazor-2020/*.ipynb | grep '^[+-]' | cut -c1-420; date -u
```

```
152:    out = {"vmPFC": sphere((0, 46, -7)), "pMFC": sphere((0, 17, 46)), "precuneus": sphere((0, -57, 18)),
(correlations of 0.60 to 0.85),
but the whole-brain clusters are smaller. The paper's models include physiological measures that are not in the dataset. With the columns the authors' own
design files hold, two of the whole-brain outcomes (`rtpj-confidence-by-response` and `wholebrain-quadratic-detection-clusters`) would change from not reproduced to partially reproduced,
so these failures may reflect missing data.

Some outcomes lie near a threshold and would change under one or more of the variants: `rtpj-quadratic`, `prespecified-rois-no-quadratic`, `prespecified-rois-no-interaction-categorical`,
`fpc-positive-quadratic`, `rba10-linear-by-task`, `quadratic-similar-for-yes-and-no`, `metacognitive-efficiency-uncorrelated` and `switch-against-repeat`. The notebook says which variants.
`prespecified-rois-no-quadratic` would be reproduced with slice timing first, which is the order the authors used although the Methods state the reverse. `model-sdt` and `model-attention-monitoring` depend on the random seed.
The regions defined by clusters are the authors' own, cut from their group maps of the same participants, so tests in them are not independent of their selection.

Checks made on the data: counts and ranges of the events; the clock of the events against the images, run by run; repeated runs; slice times; readout times; motion; the
direction of the field-map correction in the 42 participants whose images are modelled; the normalized images; the settings, participants and runs in the authors' design files; and the 35 participants and their usable runs against the paper. The problems found are in the notebooks' `finding-` cells and in the attempt record,
[`attempts/mazor-2020-01.yaml`](../../attempts/mazor-2020-01.yaml).

- `behaviour_mazor_2020.ipynb`: data checks, exclusions, behaviour and the three simulated models. About twenty minutes.
- `fmri_mazor_2020.i
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/mazor-2020/README.md'; s=open(p).read()
a="(correlations of 0.60 to 0.85),\nbut the whole-brain clusters are smaller."
assert s.count(a)==1
s=s.replace(a,"(correlations of 0.60 to 0.85), but the whole-brain clusters are smaller. Two other maps of the authors do not match the contrast they are named for, the main effect of task (0.06) and\nglobal confidence (-0.04); the attempt record lists both as findings about the paper.")
open(p,'w').write(s)
E
rm -rf entries/mazor-2020/__pycache__
python tools/entry.py all entries/mazor-2020 2>&1 | tail -40; date -u
```

```
Installed kernelspec registry-mazor-2020 in executed/mazor-2020/.venv/share/jupyter/kernels/registry-mazor-2020
0 error(s)
pass  behaviour_mazor_2020.ipynb  (1317 s)
pass  fmri_mazor_2020.ipynb  (3481 s)
Fri Jan  1 02:18:00 UTC 2027
```

**Agent calls Bash**

```bash
cd $TMPDIR; cp B.txt B0.txt; cp F.txt F0.txt; R= for x in B:behaviour F:fmri; do python dump.py $R/executed/mazor-2020/${x#*:}_mazor_2020.ipynb | grep -v '^--- OUT$' | grep -v '^$' > ${x%:*}.txt; grep -v '^--- OUT$' ${x%:*}0.txt | grep -v '^$' | diff - ${x%:*}.txt | cut -c1-420; done; cd $R; grep -n "def entry_hash" -A32 tools/entry.py; git status --short entries
```

```
125c125
< print("first onset of a run, s:", first.round(1).value_counts().to_dict())
---
> print("first onset of a run, s:", first.round(2).value_counts().to_dict())
149c149
< first onset of a run, s: {26.8: 203, 26.9: 23, 10.0: 9, 10.1: 1}
---
> first onset of a run, s: {26.83: 191, 26.86: 9, 26.84: 9, 10.03: 9, 26.87: 8, 26.88: 3, 26.85: 3, 26.89: 3, 10.08: 1}
161c161
< of MP02376, the 0.033 s being the stimulus (part 2 prints this in its data check). M5 of the claims file, read from the experiment's code, has every onset counted
---
> of MP02376, the 0.033 s being the stimulus (part 2 prints this in its data check). They have no file for MP02408, who is not in the paper's sample. M5 of the claims file, read from the experiment's code, has every onset counted
252c252,254
< print("\nexcludeSubjects.m, the 80% rule:"); print("\n".join(l for l in rule if "global_conf_matrix" in l))
---
> start = next(k for k, l in enumerate(rule) if "2. Exclude" in l); k = next(k for k, l in enumerate(rule) if "global_conf_matrix =" in l)
> print("\nexcludeSubjects.m, the 80% rule:"); print("\n".join(f"{j + 1}: {rule[j]}" for j in range(k, k + 7)))
> print("lines after '2. Exclude' that are neither blank nor commented out:", [l for l in rule[start:] if l.strip() and not l.startswith("%")])
263a266,269
> limit = dc.run_exclusions(trials[trials.subject != "MP02340"])
[... 218 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/record.py <<'E'
import yaml,re
P='attempts/mazor-2020-01.yaml'; t=open(P).read(); r=yaml.safe_load(t)
class D(yaml.SafeDumper): pass
def dump(x): return yaml.dump(x,Dumper=yaml.SafeDumper,sort_keys=False,width=100,allow_unicode=True)
print('roundtrip same:',dump(r)==t)
O={o['claim']:o for o in r['outcomes']}
def rep(c,a,b):
    assert O[c]['notes'].count(a)==1,(c,a); O[c]['notes']=O[c]['notes'].replace(a,b)
old="The confidence rule for excluding participants is applied as the paper's code does, to the last run only."
new="The confidence rule for excluding participants is applied to the last run only, as commented-out lines of the paper's excludeSubjects.m have it."
n=0
for o in r['outcomes']:
    for i,d in enumerate(o.get('deviations',[])):
        if old in d: o['deviations'][i]=d.replace(old,new); n+=1
print('deviation replaced',n)
rep('metacognitive-efficiency-uncorrelated',"Without correction, one Pearson correlation is significant with voxel means and one without the six runs with an unsettled clock, and one of each kind with 39 participants; none survives correction over the 12.",
"The criterion judges uncorrected Spearman correlations, and with 39 participants one is significant (linear effect in discrimination in pre-SMA, 0.38, p = 0.019), which would make the claim partially reproduced. Pearson correlations, the other reading, give one below 0.05 with voxel means, one without the six runs with an unsettled clock and one with 39 participants. None of either kind survives correction over the 12.")
s='switch-against-repeat'
rep(s,"The other three readings of the criterion give the same outcome, with p = 0.24, 0.056 and 0.070 in FPl. Four variants of reading (b) reach the paper's threshold in FPl with nothing elsewhere (p of 0.039 to 0.054).",
"In the main sample the other three readings of the criterion give the same outcome, with p = 0.24, 0.056 and 0.070 in FPl. Four variants of reading (b) reach the paper's threshold in FPl with nothing elsewhere (p of 0.039 to 0.054) and would make the claim reproduced. They are (b)(i) with voxel means, with the atlas at 50% and with 39 participants, and (b)(ii) with voxel means.")
rep(s,"and a difference in FPm (p = 0.038).","and a difference in FPm (p = 0.038), which would make it not reproduced.")
k=0
for i,d in enumerate(O[s]['deviations']):
    if d.startswith('Atlas regions use'):
        O[s]['deviations'][i]="Atlas regions use the maximum-probability labels; the paper gives no threshold. The maps at 25% and 50% are variants. They agree for the four readings of the criterion except (b)(i) at 50%, which gives reproduced."; k+=1
    if 'The other three readings of the criterion give the same outcome, and some region and sample variants give reproduced.' in d:
        O[s]['deviations'][i]=d.replace('The other three readings of the criterion give the same outcome, and some region and sample variants give reproduced.',"In the main sample the other three readings of the criterion give the same outcome. Some region and sample variants give reproduced, and reading (a)(i) with the authors' physiological columns gives not reproduced."); k+=1
assert k==2
rep('rtpj-linear-interaction-survives',"The sign is the paper's in every variant and p is lowest without the six runs with an unsettled clock (0.062) and with the authors' physiological columns (0.073).",
"The sign is the paper's in every variant, and in the authors' cluster p is lowest without the six runs with an unsettled clock (0.062) and with the authors' physiological columns (0.073). In the cluster found with those columns (O9a) it is 0.066.")
rep('prespecified-rois-no-quadratic',"In the other variants it is significant.","In the other variants it is significant. The authors' design files show that slice timing first is the order they used in all 35 participants, so under the paper's actual processing order the claim would be reproduced. The outcome follows the order the Methods state, as the claims file asks.")
rep('no-main-effect-of-task',"outside the seven regions (","sharing no voxel with the seven regions (")
rep('global-confidence-correct-trials',"-1.46 and 3.77, and the authors' own map","-1.46 and 3.77. The values are close in vmPFC, pMFC and BA46, and only the signs agree in precuneus, ventral striatum and FPm. The authors' own map")
rep('cross-classification-visibility',"Neither region passes the corrected threshold under any reading of the median split, the correction or the sidedness.",
"Neither region passes the corrected threshold under any reading of the median split, the correction or the sidedness (lowest corrected p = 0.147). With 39 participants pMFC has p = 0.039 in reading (a)(i) and BA46 p = 0.038 in (b)(i) before correction, and neither passes after it (lowest corrected p = 0.078 and 0.057).")
f=r['findings']
def frep(i,a,b): 
    assert f[i-1]['statement'].count(a)==1,(i,a); f[i-1]['statement']=f[i-1]['statement'].replace(a,b)
frep(8,"excludeSubjects.m computes this over all runs but tests the matrix of the last run. The code's rule gives",
"In the published excludeSubjects.m the whole exclusion block is commented out, so it does not show what was run. Its lines compute a matrix over all runs (the row for yes over the last run only) and then test the matrix of the last run. That rule gives")
frep(10,"in six of seven regions with similar values, and correlates","in six of seven regions, with similar values in vmPFC, pMFC and BA46, and correlates")
frep(15,"gives accuracy above chance in pMFC or BA46.","gives accuracy above chance in pMFC or BA46 after correction.")
frep(16,"The thresholds tried for the frontopolar regions give the same outcomes.","The thresholds tried for the frontopolar regions give the same outcomes, except that one reading of switch-against-repeat, (b)(i), gives reproduced at 50% and partially reproduced otherwise.")
r['verifications'][0]['reviewed']=r['verifications'][0]['reviewed'].rstrip()+" The cell numbers in its reasons are those of the first notebooks."

G="No change to the outcome."
SAMPLE=" The deviation now says that the confidence rule comes from commented-out lines of excludeSubjects.m."
B={'performance-matched':21,'responses-balanced':24,'highest-confidence-most-common':27,'confidence-higher-for-yes':30,'maximum-confidence-share':33,'auroc2-yes-above-no':36,'auroc2-equal-for-orientations':42,'rt-correct-faster':45,'rt-yes-faster':48,'button-presses-equal':51,'zroc-slopes':54,'model-sdt':59,'model-dynamic-criterion':62,'model-attention-monitoring':65}
F={'confidence-linear-rois':19,'confidence-linear-no-interaction-rois':22,'confidence-linear-no-interaction-fpc':25,'wholebrain-no-task-by-confidence':28,'rtpj-quadratic':34,'prespecified-rois-no-interaction-categorical':43,'fpc-positive-quadratic':46,'fpc-quadratic-in-detection':49,'fpc-no-quadratic-in-discrimination':52,'wholebrain-no-quadratic-discrimination':61,'rba10-linear-by-task':64,'quadratic-similar-for-yes-and-no':67,'metacognitive-efficiency-uncorrelated':70,'variance-ratio-uncorrelated':73,'no-main-effect-of-task':83}
R={c:f"Agreed as reproduced (B{n})." for c,n in B.items()}|{c:f"Agreed as reproduced (F{n})." for c,n in F.items()}
R['model-attention-monitoring']+=" Seed dependence is resolved. 100 more seeds: the linear difference is significant in 58 and negative in all (B65)."
R['rtpj-quadratic']+=" Near-threshold outcomes are resolved for the five named in round 1."
R['metacognitive-efficiency-uncorrelated']+=" With 39 participants, F70 prints one Spearman correlation below 0.05. The criterion judges uncorrected Spearman, so that variant gives \"partially reproduced\". F71 and the record's note say only that \"none survives correction\". They should say that the outcome would change, and the near-threshold lists of F88 and the README lack the claim."
R['no-main-effect-of-task']+=" The note says the variant clusters lie \"outside the seven regions\". F83 prints only peaks, not overlap. F84's wording, about peaks, is safer."
R['auroc2-no-below-discrimination']="\"No\" is below the baseline, but \"yes\" is significantly above it (t = 4.03 and 4.21) (B39). The round-1 point on AUROC2 zeros is resolved. B40 says \"only in part\"."
R['prespecified-rois-no-quadratic']="Only the ventral striatum is significant (p = 0.025) (F40). It would be reproduced with slice timing first (p = 0.055). F8 and F10 show that this is the order the authors actually used in all 35 participants. The conclusion treats it as one variant among others and should say this. The main reading follows the Methods and the claims file, so the outcome stands."
R['fpm-linear-interactions']="The task part holds (p = 0.018); the response part does not (p = 0.38) (F55)."
R['switch-against-repeat']="FPl has p = 0.119 and the other four regions show nothing. All four readings of the criterion give \"partially\" (F76). The assumption, that pairs are immediately successive trials, in one model with a switch and a repeat regressor, is stated and reasonable, and the outcome barely depends on it, since all four readings agree in the main sample. F76 also prints \"not\" for reading (a)(i) with the authors' physiology; F78 and the note give the p-values but not that outcome. \"The maps at 25% and 50% are variants and agree\" does not always hold for this claim, as (b)(i) is \"partially\" in main and \"reproduced\" at 50%. The question to a reader on \"the same stimulus\" is appropriate."
R['rtpj-confidence-by-response']="14 voxels, p = 0.615 (F31). F32, F59, F88 and the README say the failures may reflect missing data."
R['rtpj-linear-interaction-survives']="p = 0.425 (F37). F38 and its note say p \"is lowest without the unsettled runs (0.062) and with the authors' physiological columns (0.073)\". F31 also prints p = 0.0656 for this test in the cluster found with the authors' columns."
R['wholebrain-quadratic-detection-clusters']="The one surviving cluster holds no printed peak (F58). Tests in this entry's own clusters are added, and the variant without the six unsettled runs removes the medial frontal cluster (F58), and F59 says so."
R['global-confidence-correct-trials']="vmPFC and BA46 have signs opposite to the paper's (F80). Finding 10's \"with similar values\" holds for vmPFC, pMFC and BA46. It is loose for precuneus (1.05 against 2.30), ventral striatum (-3.11 against -1.51) and FPm (-2.64 against -1.46). F81 says \"strong evidence … and not proof\" and names FPl."
R['cross-classification-visibility']="The smallest corrected p is 0.147 (F86). Finding 15 should say \"after correction\". With 39 participants, pMFC has p = 0.039 and BA46 p = 0.038, uncorrected."
X={
'metacognitive-efficiency-uncorrelated':"The outcome stays. The notebook now prints the outcome of each variant and which correlation is significant (Spearman 0.38, p = 0.019, linear effect in discrimination in pre-SMA, with 39 participants). The conclusion, the note, the Summary and the README say that this variant would make the claim partially reproduced.",
'no-main-effect-of-task':"The outcome stays. The notebook now prints the voxels that each surviving variant cluster shares with the seven regions. It is 0 for all three clusters and all seven regions, and the conclusion and the note say so.",
'prespecified-rois-no-quadratic':"The outcome stays. The conclusion, the note, the Summary and the README now say that slice timing first is the order the authors used in all 35 participants and that the claim would be reproduced under it. The main reading keeps the order of the Methods.",
'switch-against-repeat':"The outcome stays. The conclusion and the note now name the four variants that give reproduced and say that reading (a)(i) with the authors' physiological columns gives not reproduced. The deviations and finding 16 state the exception at 50%.",
'rtpj-linear-interaction-survives':"The outcome stays. The conclusion and the note now limit the sentence to the authors' cluster and add the value in the cluster found with the authors' columns (p = 0.066).",
'global-confidence-correct-trials':"The outcome stays. Finding 10, the conclusion and the note now say that the values are close in vmPFC, pMFC and BA46 and that only the signs agree in precuneus, ventral striatum and FPm.",
'cross-classification-visibility':"The outcome stays. Finding 15 says \"after correction\". The notebook now prints the corrected p with 39 participants as well. The lowest are 0.078 in pMFC and 0.057 in BA46, and the conclusion and the note say that neither passes.",
}
res=[]
for o in r['outcomes']:
    c=o['claim']; x=X.get(c,G)
    if any(new in d for d in o.get('deviations',[])): x+=SAMPLE
    res.append({'claim':c,'agrees':True,'outcome':o['outcome'],'reason':R.pop(c),'response':x})
assert not R and len(res)==38
v={'date':'2027-01-01','kind':'agent','by':r['verifications'][0]['by'],
'reviewed':"The full executed notebooks after the first revision, with their conclusions and summaries, the helper modules, the claims file, the README and the attempt record, with the paper's full text. It did not re-run the notebooks or download data. It fetched the authors' excludeSubjects.m at the cited commit to check a finding. It agreed with all 38 outcomes and listed ten sentences the outputs do not support, two of them bearing on a conclusion. Cell numbers are 0-based, B for the behaviour notebook and F for the imaging notebook. Its report is transcripts/mazor-2020/verifier-2-report.md.",
'results':res,
'findings':[
{'finding':1,'agrees':True,'reason':"Shown, and `critical` is right. B7 prints first onsets near 10.0 to 10.1 s in ten runs, all from MP02376 and MP02408, and near 26.8 to 26.9 s in the other 226. The signal fits best at a shift of 0 for those two and at -16.8 s for the two comparison participants. B7 tests two runs in each of four participants. F8 supports the rest, as with the corrected onsets 174 of 180 runs fit best within one volume. The authors' design files confirm it for MP02376 only, as MP02408 is not in their sample. The exact values 10.08, 26.83 and 26.89 s are printed only in rounded form. This is a case of signals on different clocks, with nothing in the files to say so.",
'response':"The rating stays. The cell now prints the first onsets to two decimals (10.03 and 10.08 s against 26.83 to 26.89 s), and the text below it says that the authors' design files have none for MP02408."},
{'finding':2,'agrees':True,'reason':"Shown, and `critical` is right. B5 prints 1664 rows in each, every value identical, five events files each, and no image files for MP02340. The missing images are a hint, but nothing marks the events as a copy. An analysis of behaviour alone would count one person twice. Imaging analyses are unaffected.",
'response':"The rating stays. No change."}]}
r['verifications'].append(v)
out=dump(r)
open(P,'w').write(out)
E
python $TMPDIR/record.py; git diff --stat; python tools/entry.py check entries/mazor-2020; grep -n "—\|rather" attempts/mazor-2020-01.yaml entries/mazor-2020/{README.md,*.ipynb,*.py} | head; cat entries/mazor-2020/entry.yaml | grep runtime
```

**Agent calls Bash**

```bash
ls tests tools | head -60; grep -n "schema\|description" schemas/attempt.schema.json | grep -i "url\|runner" | head; grep -rn "author_revise\|author-revise-2" docs/agents 2>/dev/null | head -5; python tools/entry.py all entries/mazor-2020 2>&1 | tail -5; git status --short | grep -v '^??'; date -u
```

```
roundtrip same: True
deviation replaced 35
 attempts/mazor-2020-01.yaml                   | 584 ++++++++++++++++++++------
 entries/mazor-2020/README.md                  |  10 +-
 entries/mazor-2020/behaviour_mazor_2020.ipynb |  23 +-
 entries/mazor-2020/detconf.py                 |   9 +-
 entries/mazor-2020/fmri_mazor_2020.ipynb      |  44 +-
 5 files changed, 497 insertions(+), 173 deletions(-)
0 error(s)
  runtime_minutes: 20
  runtime_minutes: 50
```

```
tests:
conftest.py
test_build_site.py
test_build_targets.py
test_intake.py
test_notify.py
test_protocol_pin.py
test_publish_site.py
test_readme_row.py
test_replicates.py
test_reuse_targets.py
test_run_entry.py
test_run_requests.py
test_runner.py

tools:
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
git show HEAD:attempts/mazor-2020-01.yaml > $TMPDIR/old.yaml; python - <<'E'
import yaml,os,collections
a=yaml.safe_load(open(os.environ['TMPDIR']+'/old.yaml')); b=yaml.safe_load(open('attempts/mazor-2020-01.yaml'))
k=lambda r:[(o['claim'],o['outcome'],o.get('measured'),o.get('seed_sensitive'),o.get('assumed')) for o in r['outcomes']]
print('outcomes unchanged',k(a)==k(b),collections.Counter(o['outcome'] for o in b['outcomes']))
print('findings order',[(x['kind'],x.get('severity'))for x in a['findings']]==[(x['kind'],x.get('severity'))for x in b['findings']],len(b['findings']),'rounds',len(b['verifications']))
E
git diff --quiet HEAD -- claims questions && echo claims and questions untouched
```

```
outcomes unchanged True Counter({'reproduced': 29, 'not_reproduced': 5, 'partially_reproduced': 4})
findings order True 17 rounds 2
claims and questions untouched
```

**Agent**

The round 2 revision is done and no outcome changed: 29 claims reproduced, 4 partially reproduced, 5 not reproduced and 0 blocked. The verifier agreed with all 38 outcomes, and I found no reason to propose a change. The full re-run passed, and its numbers match the previous run apart from two shifts in the third decimal. Nothing is committed.

## Corrected, bearing on a conclusion
- **`metacognitive-efficiency-uncorrelated`**: with 39 participants, one Spearman correlation is significant (0.38, p = 0.019), which would make the claim partially reproduced. The conclusion, note, Summary and README now say so.
- **`switch-against-repeat`**: the text now names the four variants that give "reproduced" and the one with the authors' physiology that gives "not reproduced". The sentences saying the atlas thresholds always agree are corrected.
- **`prespecified-rois-no-quadratic`**: the text now says that slice timing first is the order the authors used, and that the claim would be reproduced under it. The main reading keeps the order in the Methods.

## Corrected, other wording
- **Exclusion rule:** the text now says it comes from commented-out lines of `excludeSubjects.m`.
- **Runs on the 80% limit:** the new output shows four runs exactly on the limit, not two as I had written. Two of the four are in participants who are kept.
- **Smaller points:** findings 10, 15 and 16, the `rtpj-linear-interaction-survives` text, and two README sentences on the field maps and group maps.

## Outputs added
- **Exclusion code:** the relevant lines are printed, with a check that the whole block is commented out.
- **First onsets:** now given to two decimals.
- **`no-main-effect-of-task`:** the clusters found in the variants share no voxels with the seven regions.
- **`cross-classification-visibility`:** corrected p-values with 39 participants are at lowest 0.078 in pMFC and 0.057 in BA46, so neither passes.

## Critical findings
The verifier agreed that both are shown and rightly rated `critical`: the onset clocks of two participants and the participant deposited twice. Both ratings stay.

## Not done
- **Questions for a reader:** I added none. The two claims-file points in the report were already in `questions/mazor-2020.yaml` and still await an answer.
- **Imaging notebook run time:** it took 58 minutes this time, against 45 before and a limit of 60. `entry.yaml` and the README still say about fifty, because editing either would have forced another full run.

## End of run

34 turns, 84 minutes, $3.61 at API prices, result: success.
