# seleznov-2019 · recorder · run 52248110633

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; cat docs/pilot-notes/knierim-2000-02.md | head -5; ls transcripts/seleznov-2019; python tools/readme_row.py seleznov-2019; ls summaries | tail -5; for f in $(ls -t summaries/*.md | head -3); do echo "== $f"; cat $f; done
```

**Agent calls Bash**

```bash
cat attempts/seleznov-2019-01.yaml
```

**Agent calls Bash**

```bash
cat claims/seleznov-2019.yaml; grep -n -i -B3 -A25 'eegmat' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat transcripts/seleznov-2019/author-report.md
```

```
<persisted-output>
Output too large (39KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27eb4bdc-a11a-467c-8860-4ffec830856a/tool-results/bf9kn1wfd.txt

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
Output too large (59.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27eb4bdc-a11a-467c-8860-4ffec830856a/tool-results/bz7e6n8wg.txt

Preview (first 2KB):
schema_version: 3
id: seleznov-2019-01
datasets:
- archive: physionet
  id: eegmat
  version: 1.0.0
  doi: 10.13026/c2jq1p
  relation: primary
paper: doi:10.3389/fnhum.2019.00270
date: 2026-12-20
entry: seleznov-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 38 more lines not kept]
```

```
<persisted-output>
Output too large (40.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27eb4bdc-a11a-467c-8860-4ffec830856a/tool-results/bt6f5v430.txt

Preview (first 2KB):
# Claims for Seleznov, Zyma, Kiyono, Tukaev, Popov, Chernykh & Shpenkov (2019), Front. Hum.
# Neurosci. 13:270, tested on PhysioNet eegmat.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-20, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access JATS from Europe PMC (PMC6694837), flattened to
# paper/10.3389-fnhum.2019.00270.txt: main text, Methods and figure legends. The paper has no
# supplement. It links no code; it says only that the analysis was written in Python 3.6 and the
# tests run with SciPy (Methods, EEG Recordings and Preprocessing; Statistical Analysis). The
# PDF was not needed. The data are described in more detail in Zyma et al. (2019), cited by the
# paper and not read here.
#
# Data, as the paper reports them (Methods, Participants to Experiment Design): 36 healthy
# right-handed students (of 66 recorded; 30 rejected for poor task performance or EEG quality).
# Monopolar EEG, Neurocom 23-channel system, 19 sites of the 10-20 scheme (Fp1, Fp2, F3, F4, Fz,
# F7, F8, C3, C4, Cz, P3, P4, Pz, O1, O2, T3, T4, T5, T6), linked-ear reference, 500 Hz. Two
[... 12 more lines not kept]
```

```
The run is finished: all 26 claims have an outcome, the record is in `attempts/seleznov-2019-01.yaml`, and the handover package is in `executed/seleznov-2019/handover/`. Seven claims are blocked, one finding is rated major, and no reader questions were asked. Nothing is committed.

**1. Outcomes** (groups taken as the 12 subjects with the fewest subtractions; see 2)

| Claim | Outcome |
|---|---|
| groups-task-performance | reproduced (12 lowest-ranked: means 7.16 and 22.84, SDs 3.76 and 7.13) |
| dfa-orders-converge | not reproduced |
| rest-psd-g-theta | partially reproduced |
| rest-psd-beta-groups | not reproduced |
| rest-coherence-groups-similar | reproduced |
| rest-dfa-g-near-half, rest-dfa-b-theta, rest-dfa-b-beta | blocked (methods_underspecified) |
| count-psd-g-theta1 | partially reproduced |
| count-psd-g-theta2 | not reproduced (falls at 13/19 sites, but rises significantly at Fp1) |
| count-psd-g-beta1 | partially reproduced (not reproduced with the dataset's own labels) |
| count-coh-g-theta1 / theta2 / beta1 / beta2 | not / partially / not / partially reproduced |
| count-dfa-g-theta, count-dfa-g-beta, count-dfa-b-theta, count-dfa-b-beta | blocked (methods_underspecified) |
| count-psd-b-theta | partially reproduced (only under the claims file's group-G reading) |
| count-psd-b-beta | not reproduced |
| count-coh-b-theta | partially reproduced |
[... 36 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27eb4bdc-a11a-467c-8860-4ffec830856a/tool-results/bf9kn1wfd.txt"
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
[... 526 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/seleznov-2019-01.yaml"
}
```

```
1	schema_version: 3
2	id: seleznov-2019-01
3	datasets:
4	- archive: physionet
5	  id: eegmat
6	  version: 1.0.0
7	  doi: 10.13026/c2jq1p
8	  relation: primary
9	paper: doi:10.3389/fnhum.2019.00270
10	date: 2026-12-20
11	entry: seleznov-2019
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 967 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/seleznov-2019.yaml"
}
```

```
1	# Claims for Seleznov, Zyma, Kiyono, Tukaev, Popov, Chernykh & Shpenkov (2019), Front. Hum.
2	# Neurosci. 13:270, tested on PhysioNet eegmat.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
4	# 2026-12-20, protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access JATS from Europe PMC (PMC6694837), flattened to
7	# paper/10.3389-fnhum.2019.00270.txt: main text, Methods and figure legends. The paper has no
8	# supplement. It links no code; it says only that the analysis was written in Python 3.6 and the
9	# tests run with SciPy (Methods, EEG Recordings and Preprocessing; Statistical Analysis). The
10	# PDF was not needed. The data are described in more detail in Zyma et al. (2019), cited by the
11	# paper and not read here.
12	#
13	# Data, as the paper reports them (Methods, Participants to Experiment Design): 36 healthy
14	# right-handed students (of 66 recorded; 30 rejected for poor task performance or EEG quality).
15	# Monopolar EEG, Neurocom 23-channel system, 19 sites of the 10-20 scheme (Fp1, Fp2, F3, F4, Fz,
16	# F7, F8, C3, C4, Cz, P3, P4, Pz, O1, O2, T3, T4, T5, T6), linked-ear reference, 500 Hz. Two
17	# conditions per subject: the last minute of a 3 min eyes-closed rest ("Background") and the
18	# first minute of a 4 min serial subtraction task ("Count"). Behaviour: the number of
19	# subtractions; subjects are split into group B (task difficult, 12) and group G (task managed,
20	# 24). Frequency subbands: theta1 4.1 to 5.8 Hz, theta2 5.9 to 7.4 Hz, beta1 13 to 19.9 Hz,
[... 593 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/seleznov-2019; ls; wc -c *-report.md; for f in *-report.md; do [ $f = author-report.md ] || { echo "=== $f"; head -c 14000 $f; }; done
```

```
<persisted-output>
Output too large (31.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27eb4bdc-a11a-467c-8860-4ffec830856a/tool-results/brzb9acez.txt

Preview (first 2KB):
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
 5665 author-report.md
 3586 author-revise-1-report.md
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'eegmat' in v for v in o.values()): print(json.dumps(o,indent=1)[:5000]); return
        for k,v in o.items():
            if 'eegmat' in k: print(k,json.dumps(v,indent=1)[:5000])
            else: w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(json.load(open('targets/dandisets.json')))
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 10, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'targets/dandisets.json'
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27eb4bdc-a11a-467c-8860-4ffec830856a/tool-results/brzb9acez.txt"
}
```

```
1	author-report.md
2	author-revise-1-report.md
3	author-revise-1.md
4	author-revise-2-report.md
5	author-revise-2.md
6	author.md
7	claims-check-report.md
8	claims-check.md
9	claims-report.md
10	claims.md
11	verifier-1-report.md
12	verifier-1.md
13	verifier-2-report.md
14	verifier-2.md
15	 5665 author-report.md
16	 3586 author-revise-1-report.md
17	 2322 author-revise-2-report.md
18	 2664 claims-check-report.md
19	 3621 claims-report.md
20	10482 verifier-1-report.md
[... 278 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
def w(o,p=''):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'eegmat' in v for v in o.values()): print(p,json.dumps(o,indent=1)[:4000]); return
        for k,v in o.items():
            if 'eegmat' in k: print(p,k,json.dumps(v,indent=1)[:4000])
            else: w(v,p+'/'+k)
    elif isinstance(o,list):
        for v in o: w(v,p)
w(json.load(open('targets/dandisets.json')))
E
grep -n 'Reproduced\|reproduced |' README.md | head -5; head -60 tools/readme_row.py; cat questions/seleznov-2019.yaml; git status --short; grep -L converted $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 20)
```

```
"""The README's table row for a paper, from its latest attempt.

    python tools/readme_row.py PAPER              # print the row (a paper key, or a dataset listed for one)

Counts are of the paper's findings on the dandiset, including those that name its codes from
elsewhere (`with_labels`); findings that also use outside data (`with_inputs`) are shown in brackets;
findings on data in other archives (`elsewhere`) and the registry's link checks (`kind: link`) are
left out, as the README says. A deprecated attempt's row has no counts.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i 'eegmat\|seleznov' -r targets | cut -c1-600; ls targets; head -c 900 targets/dandisets.json; grep -il 'physionet' docs/pilot-notes/*.md | head; grep -rn 'converted by CatalystNeuro' docs/pilot-notes | head -3; python3 -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d),len(d), list(d)[:3] if isinstance(d,dict) else d[0])" | cut -c1-900
```

```
targets/physionet.json:32957:   "id": "eegmat",
targets/physionet.json:32959:   "url": "https://physionet.org/content/eegmat/1.0.0/",
targets/physionet.json:32984:    "url": "https://physionet.org/files/eegmat/1.0.0/SHA256SUMS.txt",
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
{
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
for f in adams-2017 alvarez-estevez-2022 aimon-2019 abramson-2023; do echo "== $f"; cat summaries/$f-01.md; done
```

```
== adams-2017
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
== alvarez-estevez-2022
The paper's finding that semi-automatic scoring raises inter-scorer kappa for sleep staging, leg movements, respiratory events and EEG arousals held up in this data, with the paper's medians and effect sizes. Its main finding that semi-automatic scoring saves time could not be tested, as the dataset holds none of the logged scoring times. Agreement on the derived indices held for leg movements and arousals and in part for respiratory events, where the oxygen desaturation index cannot be computed without desaturation events. The sleep index result did not reproduce because the paper does not define WASO: the readings tested give a manual ICC of 0.914 against the paper's 0.99, while total wake in time in bed matches the paper.
== aimon-2019
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLi
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 32950,33000p targets/physionet.json; grep -c catalystneuro targets/physionet.json; grep -c 'assumed: true' attempts/seleznov-2019-01.yaml; grep -n -i 'catalystneuro' docs/pilot-notes/alvarez-estevez-2022-01.md docs/pilot-notes/behar-2018-01.md | head; grep -c 'agrees: false' attempts/seleznov-2019-01.yaml
```

```
"resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "eegmat",
   "name": "EEG During Mental Arithmetic Tasks",
   "url": "https://physionet.org/content/eegmat/1.0.0/",
   "doi": "10.13026/c2jq1p",
   "published_version": "1.0.0",
   "core_doi": "",
   "versions": [
    "1.0.0"
   ],
   "version_dois": [
    "10.13026/c2jq1p"
   ],
   "resource_type": "Database",
[... 34 more lines not kept]
```

**Agent**

The dataset isn't in `targets/dandisets.json`; its entry is in `targets/physionet.json`. I'll check the `catalystneuro` field and paper title there before writing.

**Agent calls Bash**

```bash
python3 -c "
import json
for t in json.load(open('targets/physionet.json'))['targets']:
    if t['id']=='eegmat': print(t.get('catalystneuro','MISSING'), json.dumps(t['papers'],indent=1))"
```

```
[] [
 {
  "doi": "10.3389/fnhum.2019.00270",
  "title": "Detrended Fluctuation, Coherence, and Spectral Power Analysis of Activation Rearrangement in EEG Dynamics During Cognitive Workload",
  "relation": "given",
  "resource_type": "JournalArticle",
  "preprint": false
 }
]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/seleznov-2019-01.md <<'E'
# seleznov-2019, Seleznov et al. 2019

Two claims reproduced on the dataset, seven partially and six not reproduced;
eleven are blocked as `methods_underspecified`. Fourteen outcomes rest on an
assumption, that group B (task difficult) is the 12 subjects with the fewest
subtractions, and `count-psd-g-beta1` also on the choice of 10 s Hamming
segments and raw power. The first verification round agreed with 18 of the 26
outcomes: it gave the seven claims then blocked as not reproduced and
`dfa-g-stronger-theta-right` as partially reproduced where the record had not
reproduced. The author kept the seven blocked and, as the verifier had found
the handling inconsistent, blocked the other four claims on detrended
fluctuation analysis (DFA) too. The second round agreed with all 26 and nothing
was proposed after it, so there was no third round. It pins version 1.0.0. The
paper, Seleznov, Zyma, Kiyono, Tukaev, Popov, Chernykh and Shpenkov, "Detrended
Fluctuation, Coherence, and Spectral Power Analysis of Activation Rearrangement
in EEG Dynamics During Cognitive Workload" (Frontiers in Human Neuroscience
13:270), records 19-channel EEG in 36 students at rest and during serial
subtraction, and describes how theta and beta power, coherence and DFA
exponents differ between the states in those who managed the task (G, 24) and
those who found it difficult (B, 12). The claims were written from the version
of record; the paper has no supplement and links no code, and it gives most
topographic findings only as maps, so the rule for how many sites must agree is
the claims file's. The power, coherence and behaviour claims could be tested
and the DFA claims could not: the pipeline of the Methods, read as 10 s windows
advanced by 0.1 s, gives exponents near 2 for white noise (about 1.4 to 1.5
with DFA windows up to half of the series), where the paper gives 0.5 for an
uncorrelated signal and reports 0.5 to 0.85, and a literal 0.1 s overlap leaves
6 frames per minute. The group sizes, means and SDs reproduce under the
assumed grouping (7.16 and 3.76 for B, 22.84 and 7.13 for G), and coherence is
similar between the groups, with at most 3 of 171 pairs differing per band. G
does not have higher resting beta power than B. During the task, theta1 power
in G rises at 3 of 8 named sites, and theta2 power falls at 13 of 19 sites,
significantly at 7, but is not reproduced because it rises at Fp1 (p = 0.018).
The partial outcome of `count-psd-g-beta1` is the weakest: it rests on T5,
where the group median rises but 16 of 24 subjects fall, so no paired evidence
supports it. `count-psd-b-theta` is partial only when read as group G, by 3 of
11 sites against 2 of 8. The theta1 coherence increases in G centre on C4, O1
and F3, not on T3 and O2, and no beta1 pair increases; frontal theta2 coherence
falls in both groups, without the reported part of T5. Round 1 also found that
taking the best of many readings inflated partial outcomes, and in reply the
power claims adopt one reading where the readings differ. Round 2 found ten
sentences or groups of sentences that the outputs did not support, which were
corrected, and asked for the paired direction at T5; no outcome changed. Two
questions went to a reader in `questions/seleznov-2019.yaml`, on the reading of
the DFA step and on the theta2 criterion, which has no partial outcome for a
stronger but mixed result. The notebook ran in 20.2 minutes at first, with peak
memory 1.6 GB, and in 685 s at the end. Nothing failed in the first run; in the
first revision physionet.org timed out throughout, so the files were read from
PhysioNet's open-data bucket on S3 and checked against the version's SHA-256
list.

The `Count quality` column labels 10 subjects as group B and 26 as G, where the
README and the paper give 12 and 24 (major). Taking the 12 subjects with the
fewest subtractions gives the paper's sizes, means and SDs and moves Subject16
and Subject35 from G to B, but which subjects the paper put in group B cannot
be read from the files, and three outcomes change with the grouping
(`groups-task-performance`, `count-psd-g-beta1` and `count-coh-b-beta`). The
other findings on the data are minor. The README says a high-pass filter with a
30 Hz cut-off was used, which would remove the theta and beta1 bands, while the
EDF headers give 0.5 to 45 Hz and a 50 Hz notch, and 94% to 99% of the 1 to 45
Hz power lies below 30 Hz in all 72 analysed minutes. It says all recordings
last 60 seconds, but the count files hold 62 s and the rest files 182 s, except
Subject04 (170 s), Subject10 (188 s) and Subject31 (80 s, shorter than the 3
min rest the paper describes), and it names the subject table
`subjects_info.xlsx` where the file is `subject-info.csv`. `Number of
subtractions` is per 4 minutes in the README and per minute in the paper, and
24 of 36 values are not whole numbers, with no description of how they were
computed. The files carry no events, so task onset cannot be checked, and the
last 60 s of rest and first 60 s of the count were taken as the analysed
minutes. In the paper, the Methods apply a Bonferroni correction to the
coherence tests (0.05 divided by 4), while the Figure 5 legend gives p < 0.05;
the Fp1-Fz beta2 decrease it names has p = 0.018 here, significant only at the
uncorrected level. The questions put to the paper's authors are which window
step, series length, window sizes and crossover fit gave the DFA exponents and
whether the 0.5 reference was checked on uncorrelated input, which 12 subjects
formed group B, which segment lengths were used for the Welch spectra and the
coherence (the SciPy default of 256 samples puts no bin inside either theta
band), what form the surrogate t-test took and how coherences that failed it
entered the group test, which median was classed into the low, middle and high
ranges, and which test, if any, compared the groups.

The author's points on the protocol: the rule on chance levels is written for
selection procedures, and it was applied to the DFA reference for uncorrelated
input, at first only for the claims on exponent levels; seeds are set per claim
but one computation of coherence surrogates feeds seven claims, and the seed of
the first coherence claim was used for all, with four extra seeds run; it does
not say how to handle an assumption that applies to every claim, here the
grouping, and each was marked `assumed: true` with the effect of the label
grouping in its notes; some readings the claims file offers cannot be computed,
such as theta with 256-sample segments, and only the workable ones were run;
the claims header lists readings without saying that a match under any of them
counts, and the best outcome over the listed readings was taken; and the check
that files share a clock has no events to work with here, so lower occipital
alpha during the count than at rest, in 29 of 36 subjects, was used and
reported as consistent with the state labels, not as proof.
E
cat > summaries/seleznov-2019-01.md <<'E'
The paper's main findings on EEG during mental arithmetic held up only in part in this data, and those on long-range temporal correlation could not be tested. Students who managed the task showed the reported theta1 power rise and frontal theta2 coherence loss at only some of the named sites. Their posterior beta1 power increase had no support within subjects, and their theta1 coherence increases centred on other sites than reported, which the verifiers confirmed. The fluctuation analysis as described gives exponents near 2 for white noise, where the paper gives 0.5, so its procedure could not be recovered. Resting coherence was similar in good and poor performers, as reported, but good performers did not have higher resting beta power.
E
wc -w summaries/seleznov-2019-01.md; grep -n -i '—\|rather\|\*\*' docs/pilot-notes/seleznov-2019-01.md summaries/seleznov-2019-01.md; awk 'length>80' docs/pilot-notes/seleznov-2019-01.md; git status --short docs summaries attempts claims entries
grep -n "it names has" docs/pilot-notes/seleznov-2019-01.md
```

```
120 summaries/seleznov-2019-01.md
?? docs/pilot-notes/seleznov-2019-01.md
?? summaries/seleznov-2019-01.md
72:the Fp1-Fz beta2 decrease it names has p = 0.018 here, significant only at the
```

**Agent calls Bash**

```bash
sed -i 's/^the Fp1-Fz beta2 decrease it names has p = 0.018 here, significant only at the$/the Fp1-Fz beta2 decrease of the Results has p = 0.018 here, significant only at the/' docs/pilot-notes/seleznov-2019-01.md
python3 - <<'E'
p='docs/pilot-notes/seleznov-2019-01.md';s=open(p).read()
s=s.replace("the Fp1-Fz beta2 decrease of the Results has p = 0.018 here, significant only at the\nuncorrected level.","the Fp1-Fz beta2 decrease of the Results has p = 0.018 here, significant only at\nthe uncorrected level.")
open(p,'w').write(s)
p='summaries/seleznov-2019-01.md';s=open(p).read()
s=s.replace("so its procedure could not be recovered","so its procedure is unclear").replace("Resting coherence was similar in good and poor performers, as reported,","As reported, resting coherence was similar in good and poor performers,")
open(p,'w').write(s)
E
wc -w summaries/seleznov-2019-01.md; awk 'length>80' docs/pilot-notes/seleznov-2019-01.md; cat docs/pilot-notes/seleznov-2019-01.md summaries/seleznov-2019-01.md
```

```
118 summaries/seleznov-2019-01.md
# seleznov-2019, Seleznov et al. 2019

Two claims reproduced on the dataset, seven partially and six not reproduced;
eleven are blocked as `methods_underspecified`. Fourteen outcomes rest on an
assumption, that group B (task difficult) is the 12 subjects with the fewest
subtractions, and `count-psd-g-beta1` also on the choice of 10 s Hamming
segments and raw power. The first verification round agreed with 18 of the 26
outcomes: it gave the seven claims then blocked as not reproduced and
`dfa-g-stronger-theta-right` as partially reproduced where the record had not
reproduced. The author kept the seven blocked and, as the verifier had found
the handling inconsistent, blocked the other four claims on detrended
fluctuation analysis (DFA) too. The second round agreed with all 26 and nothing
was proposed after it, so there was no third round. It pins version 1.0.0. The
paper, Seleznov, Zyma, Kiyono, Tukaev, Popov, Chernykh and Shpenkov, "Detrended
Fluctuation, Coherence, and Spectral Power Analysis of Activation Rearrangement
in EEG Dynamics During Cognitive Workload" (Frontiers in Human Neuroscience
13:270), records 19-channel EEG in 36 students at rest and during serial
subtraction, and describes how theta and beta power, coherence and DFA
exponents differ between the states in those who managed the task (G, 24) and
[... 77 more lines not kept]
```

**Agent**

I wrote both files, `docs/pilot-notes/seleznov-2019-01.md` and `summaries/seleznov-2019-01.md`, and changed and committed nothing else.

- **Source file:** `targets/dandisets.json` has no entry for this dataset. I used its entry in `targets/physionet.json`, where the `catalystneuro` field is empty, so the CatalystNeuro sentence is left out. The paper's title also comes from there.
- **Count mismatch:** `author-revise-1-report.md` gives 6 partially and 7 not reproduced. The record, the row tool and the second-round reports all give 7 and 6, and the notes follow those.

---

# seleznov-2019, Seleznov et al. 2019

Two claims reproduced on the dataset, seven partially and six not reproduced; eleven are blocked as `methods_underspecified`. Fourteen outcomes rest on an assumption, that group B (task difficult) is the 12 subjects with the fewest subtractions, and `count-psd-g-beta1` also on the choice of 10 s Hamming segments and raw power. The first verification round agreed with 18 of the 26 outcomes: it gave the seven claims then blocked as not reproduced and `dfa-g-stronger-theta-right` as partially reproduced where the record had not reproduced. The author kept the seven blocked and, as the verifier had found the handling inconsistent, blocked the other four claims on detrended fluctuation analysis (DFA) too. The second round agreed with all 26 and nothing was proposed after it, so there was no third round. It pins version 1.0.0. The paper, Seleznov, Zyma, Kiyono, Tukaev, Popov, Chernykh and Shpenkov, "Detrended Fluctuation, Coherence, and Spectral Power Analysis of Activation Rearrangement in EEG Dynamics During Cognitive Workload" (Frontiers in Human Neuroscience 13:270), records 19-channel EEG in 36 students at rest and during serial subtraction, and describes how theta and beta power, coherence and DFA exponents differ between the states in those who managed the task (G, 24) and those who found it difficult (B, 12). The claims were written from the version of record; the paper has no supplement and links no code, and it gives most topographic findings only as maps, so the rule for how many sites must agree is the claims file's. The power, coherence and behaviour claims could be tested and the DFA claims could not: the pipeline of the Methods, read as 10 s windows advanced by 0.1 s, gives exponents near 2 for white noise (about 1.4 to 1.5 with DFA windows up to half of the series), where the paper gives 0.5 for an uncorrelated signal and reports 0.5 to 0.85, and a literal 0.1 s overlap leaves 6 frames per minute. The group sizes, means and SDs reproduce under the assumed grouping (7.16 and 3.76 for B, 22.84 and 7.13 for G), and coherence is similar between the groups, with at most 3 of 171 pairs differing per band. G does not have higher resting beta power than B. During the task, theta1 power in G rises at 3 of 8 named sites, and theta2 power falls at 13 of 19 sites, significantly at 7, but is not reproduced because it rises at Fp1 (p = 0.018). The partial outcome of `count-psd-g-beta1` is the weakest: it rests on T5, where the group median rises but 16 of 24 subjects fall, so no paired evidence supports it. `count-psd-b-theta` is partial only when read as group G, by 3 of 11 sites against 2 of 8. The theta1 coherence increases in G centre on C4, O1 and F3, not on T3 and O2, and no beta1 pair increases; frontal theta2 coherence falls in both groups, without the reported part of T5. Round 1 also found that taking the best of many readings inflated partial outcomes, and in reply the power claims adopt one reading where the readings differ. Round 2 found ten sentences or groups of sentences that the outputs did not support, which were corrected, and asked for the paired direction at T5; no outcome changed. Two questions went to a reader in `questions/seleznov-2019.yaml`, on the reading of the DFA step and on the theta2 criterion, which has no partial outcome for a stronger but mixed result. The notebook ran in 20.2 minutes at first, with peak memory 1.6 GB, and in 685 s at the end. Nothing failed in the first run; in the first revision physionet.org timed out throughout, so the files were read from PhysioNet's open-data bucket on S3 and checked against the version's SHA-256 list.

The `Count quality` column labels 10 subjects as group B and 26 as G, where the README and the paper give 12 and 24 (major). Taking the 12 subjects with the fewest subtractions gives the paper's sizes, means and SDs and moves Subject16 and Subject35 from G to B, but which subjects the paper put in group B cannot be read from the files, and three outcomes change with the grouping (`groups-task-performance`, `count-psd-g-beta1` and `count-coh-b-beta`). The other findings on the data are minor. The README says a high-pass filter with a 30 Hz cut-off was used, which would remove the theta and beta1 bands, while the EDF headers give 0.5 to 45 Hz and a 50 Hz notch, and 94% to 99% of the 1 to 45 Hz power lies below 30 Hz in all 72 analysed minutes. It says all recordings last 60 seconds, but the count files hold 62 s and the rest files 182 s, except Subject04 (170 s), Subject10 (188 s) and Subject31 (80 s, shorter than the 3 min rest the paper describes), and it names the subject table `subjects_info.xlsx` where the file is `subject-info.csv`. `Number of subtractions` is per 4 minutes in the README and per minute in the paper, and 24 of 36 values are not whole numbers, with no description of how they were computed. The files carry no events, so task onset cannot be checked, and the last 60 s of rest and first 60 s of the count were taken as the analysed minutes. In the paper, the Methods apply a Bonferroni correction to the coherence tests (0.05 divided by 4), while the Figure 5 legend gives p < 0.05; the Fp1-Fz beta2 decrease of the Results has p = 0.018 here, significant only at the uncorrected level. The questions put to the paper's authors are which window step, series length, window sizes and crossover fit gave the DFA exponents and whether the 0.5 reference was checked on uncorrelated input, which 12 subjects formed group B, which segment lengths were used for the Welch spectra and the coherence (the SciPy default of 256 samples puts no bin inside either theta band), what form the surrogate t-test took and how coherences that failed it entered the group test, which median was classed into the low, middle and high ranges, and which test, if any, compared the groups.

The author's points on the protocol: the rule on chance levels is written for selection procedures, and it was applied to the DFA reference for uncorrelated input, at first only for the claims on exponent levels; seeds are set per claim but one computation of coherence surrogates feeds seven claims, and the seed of the first coherence claim was used for all, with four extra seeds run; it does not say how to handle an assumption that applies to every claim, here the grouping, and each was marked `assumed: true` with the effect of the label grouping in its notes; some readings the claims file offers cannot be computed, such as theta with 256-sample segments, and only the workable ones were run; the claims header lists readings without saying that a match under any of them counts, and the best outcome over the listed readings was taken; and the check that files share a clock has no events to work with here, so lower occipital alpha during the count than at rest, in 29 of 36 subjects, was used and reported as consistent with the state labels, not as proof.

---

The paper's main findings on EEG during mental arithmetic held up only in part in this data, and those on long-range temporal correlation could not be tested. Students who managed the task showed the reported theta1 power rise and frontal theta2 coherence loss at only some of the named sites. Their posterior beta1 power increase had no support within subjects, and their theta1 coherence increases centred on other sites than reported, which the verifiers confirmed. The fluctuation analysis as described gives exponents near 2 for white noise, where the paper gives 0.5, so its procedure is unclear. As reported, resting coherence was similar in good and poor performers, but good performers did not have higher resting beta power.

## End of run

18 turns, 1 minutes, $1.15 at API prices, result: success.
