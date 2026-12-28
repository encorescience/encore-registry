# ihlefeld-2019 · author-revise-1 · run 52262164740

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/ihlefeld-2019/verifier-1-report.md; ls -R entries/ihlefeld-2019 | head -60; ls paper transcripts/ihlefeld-2019 questions; git status --short
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/89c56f62-6510-42fb-8611-97e77dadc101/tool-results/b4i1obb4p.txt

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
Mon Dec 28 09:18:15 UTC 2026
## A. Outcomes

The claims file has 18 claims: 17 tested and 1 blocked. My outcomes are 12 reproduced, 1 partially reproduced, 4 not reproduced and 1 blocked. No attempt record was supplied to compare against.

"Main reading" means the -0.5 inside the product, SD over trials, dB SL, and no fixed asymptote.

| Claim | Outcome | Reason |
|---|---|---|
| fig1c-labelled-line-invariant | reproduced (weak test) | Reading (a) holds at the claims file's reference of 70 dB: rho -0.77, p = 0.103 over 10 to 70 dB with the code's token rule (cell 50). SEM at 10 dB exceeds the reference (15.9 vs 5.0 us). See B3. |
| fig1d-rate-medial-bias | partially_reproduced | (1) and (2) hold for every seed over all simulated levels (cell 54). (3) fails in all 30 rows with the bootstrap SE of the RMS difference (about 2 deg against 2 SE of about 1.1). It passes only with the SEM of the curve. See B2. |
| training-criterion | blocked (data_missing) | All 10 deposited listeners have r >= 0.9 under every reading (cell 18). There are no matching files for the two failed listeners. |
| design-trial-count | reproduced | 10 listeners, 1100 trials each, 20 per cell, in both experiments. df is 10986 under O3 a and 10985 under O3 b (cell 16). |
| fig2c-exp1-medial-bias | reproduced | Score rises with ITD at every level. Folded score rises from 0.446 to 0.503, Spearman 1, for raw means and fits and for both ITD sets (cell 21). |
| exp1-nlme-variance | reproduced | 80.58% over trials against 80.6% (cell 25). |
| exp1-itd-slope | reproduced | 2.446, t 46.08 (cell 27). |
| exp1-intensity-laterality | reproduced | 0.0458, t 7.58, p = 3.7e-14 (cell 29). |
| exp1-audibility | not_reproduced | Equation 1 gives 0.116, t 4.60; 0 of 16 readings pass (cell 31). With a fixed asymptote or centred PTA the effect is not significant (p = 0.63 and 0.85). Only the PTA x intensity model gives the printed values. |
| exp1-no-intensity-slope | reproduced | 0.018, t 1.46, p = 0.14; p >= 0.05 in 
[... 382 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,330p docs/protocol.md
```

```
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,900p docs/protocol.md
```

```
- When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/ihlefeld-2019/entry.yaml; cat entries/ihlefeld-2019/README.md; ls attempts claims datasets 2>/dev/null | head; git ls-files | grep ihlefeld
```

```
schema_version: 1
name: ihlefeld-2019
type: reproduction
title: Human sound localization depends on sound intensity (Ihlefeld et al. 2019)
description: Tests the findings of Ihlefeld, Alamatsaz and Shapley (2019) on Dryad t8c381f, which holds
  the lateralization trials of ten listeners in two experiments, their audiograms, sensation thresholds
  and training runs, and the Matlab and R code of the paper. It refits the nonlinear mixed effects
  model of Tables 1 and 2 under each reading of Equation 1, checks the order of the curves in
  Figure 2C and D, and runs the labelled-line and rate models of Figure 1.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_ihlefeld_2019.ipynb
  title: Reproducing Ihlefeld et al. (2019) from Dryad t8c381f
  runtime_minutes: 6
helpers:
- laterality.py
related:
- id: dryad:t8c381f/41502
  relation: uses_data
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/ihlefeld-2019-01.yaml
```

```
schema_version: 3
id: ihlefeld-2019-01
datasets:
- archive: dryad
  id: t8c381f
  version: '41502'
  doi: 10.5061/dryad.t8c381f
  relation: primary
paper: doi:10.7554/elife.47027
date: 2026-12-28
entry: ihlefeld-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 441 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/ihlefeld-2019.yaml
```

```
# Claims for Ihlefeld, Alamatsaz & Shapley (2019), "Population rate-coding predicts correctly
# that human sound localization depends on sound intensity", eLife 8, e47027, on Dryad t8c381f.
#
# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub
# Actions"), 2026-12-21, protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read: the version of record, from Europe PMC (PMC6802950, open access JATS), as
# paper/10.7554-elife.47027.txt: the main text, the figure legends, Tables 1 and 2, and the
# Materials and methods. The paper has no supplement. No PDF was supplied. Equation 1 (the NLME
# model) is missing from the flattened text; it was read from the same JATS XML (Europe PMC
# fullTextXML, disp-formula equ1). It reads
#   response ~ (αy2 × PTA + αy1 × intensity + βy0,listener) /
#              (1 + exp(-[αx2 × intensity + αx1 × (ITD - αx0 - βx0,listener)])) - 0.5
#
# Code: the paper links no repository. Its Data availability says the Matlab model code and the
# R statistical model are deposited with the raw data in Dryad (doi:10.5061/dryad.t8c381f), the
# dataset under test. That deposit was not opened (readers do not open the dataset), so no code
# was read. Where a criterion below names a detail as open, the author follows the deposited R
# or Matlab code when it settles the detail, and says so; when the code and the Methods
# disagree, the Methods are the main reading and the code's choice a variant.
[... 462 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/ihlefeld-2019/laterality.py
```

```
"""Loading and models for Ihlefeld, Alamatsaz & Shapley (2019), Dryad t8c381f, version 41502.

Where the parameters come from
- NLME: Equation 1 of the paper and the deposited `lateralization-analysis.R`. The fit follows the
  algorithm of R's nlme (Lindstrom and Bates 1990; maximum likelihood, the package default, which the R
  script uses): penalized nonlinear least squares alternating with a linear mixed effects step, a
  general covariance of the two random effects, standard errors scaled by N / (N - p), and
  N - listeners - (p - 1) degrees of freedom.
- PTA: "averaged across ears, and across 500 and 1000 Hz" (Quantification and statistical analysis).
- Matched pointer ITD: "averaging the pointer ITDs of the final two reversals" (Training).
- Labelled-line model: the deposited `estimate_owlNL_responses_pena.m`; its published input values are
  read from that file. The readings of the correlation target are named in `owl_repetition`.
- Rate model: the deposited `estimate_monkeyIC_responses_zwiers.m` ("code") and the Methods, Models,
  paragraphs 5 and 6 ("methods"); see `rate_model`.
"""
import io
import re
import warnings
import zipfile
from pathlib import Path
[... 330 more lines not kept]
```

**Agent calls Bash**

```bash
ls executed/ihlefeld-2019 2>/dev/null; python3 - <<'E'
import json,os
p='executed/ihlefeld-2019/reproduce_ihlefeld_2019.ipynb'
if not os.path.exists(p): p='entries/ihlefeld-2019/reproduce_ihlefeld_2019.ipynb'
print(p)
n=json.load(open(p))
out=[]
for i,c in enumerate(n['cells']):
    out.append(f"\n##### [{i}] {c['cell_type']} id={c.get('id')} {c['metadata'].get('tags','')}\n"+''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        out.append('--> '+''.join(t)[:3500])
s='\n'.join(out);open(os.environ['TMPDIR']+'/nb.txt','w').write(s);print(len(s))
E
echo $TMPDIR; which uv python
```

```
reproduce_ihlefeld_2019.ipynb
result.json
executed/ihlefeld-2019/reproduce_ihlefeld_2019.ipynb
99736
/tmp/claude-1001
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/nb.txt
```

```
##### [0] markdown id=e08edacf 
# Reproducing Ihlefeld, Alamatsaz & Shapley (2019) from Dryad t8c381f

**Paper.** Ihlefeld A, Alamatsaz N, Shapley RM (2019). Population rate-coding predicts correctly that
human sound localization depends on sound intensity. *eLife* 8, e47027.
[doi:10.7554/eLife.47027](https://doi.org/10.7554/elife.47027). The claims file was written from the
version of record (Europe PMC, PMC6802950).

**Dataset.** [DRYAD:t8c381f](https://doi.org/10.5061/dryad.t8c381f), version id 41502. The paper cites
the DOI without a version; 41502 is the only version the archive lists. It has one file,
`ihlefeld_alldata.zip` (945234 bytes, MD5 `0e5a27150780e5138d20f7cbf0fc2269`, the only digest the file
list gives), read in place from the staged copy. It holds two zips: the Matlab models of Figure 1 with
their inputs, and the human data with the R script.

**Fitting.** The paper used R's `nlme`. The environment here is Python, so `laterality.py` holds an
implementation of the same algorithm. While preparing, it was compared with R (nlme 3.1.170), which is
not run here; the notebook compares it with the paper's printed tables.

**Seeds.** Only the two models of Figure 1 draw random numbers. Each uses `crc32` of its claim, and is
repeated under four more seeds.
[... 444 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 57000 $TMPDIR/nb.txt | tail -c 28000
```

```
rame(rows, columns=["SID", "file", "Params", "target dB SL", "Reversals", "reversals in tracks", "|stored - mean(2 reversals, end)|", "|stored - mean(2 reversals)|"])
print(m.groupby("Params").agg(files=("file", "size"), listeners=("SID", "nunique"), Reversals=("Reversals", "unique"), found=("reversals in tracks", lambda s: sorted({x for v in s for x in v}))).to_string())
print("\nThe final session's 25 dB SL run whose label is not train5:")
print(m[(m.Params == "itd-noise-train3") & m.SID.eq("TCV")].iloc[:, :6].to_string(index=False))
print("\nLargest difference (us) of Matched_IXD from the mean of the last two reversals and the end point:", round(m.iloc[:, 6].max(), 4),
      "; from the mean of the last two reversals:", round(m.iloc[:, 7].max(), 1))
sens = lat.mats(human_zip, "SENS")
print("\nnRev in the sensation threshold files:", pd.Series([int(d.nRev) for d in sens.values()]).value_counts().to_dict())
-->                   files  listeners Reversals   found
Params                                              
itd-noise-train1     10         10       [2]     [5]
itd-noise-train2     10         10       [2]  [1, 5]
itd-noise-train3     11         10       [2]     [5]
itd-noise-train4     10         10       [2]     [5]
itd-noise-train5      9          9       [6]     [9]
itd-noise-train6     10         10       [6]     [9]

The final session's 25 dB SL run whose label is not train5:
SID                    file           Params  target dB SL  Reversals reversals in tracks
TCV MATCH-TCV-170210-140911 itd-noise-train3            25          2                 [5]
[... 411 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57001 $TMPDIR/nb.txt | head -c 28000
```

```
utside, values, dB SL, O3 b                   80.37                  80.37               98.62                      98.61
outside, values, dB SPL, O3 a                  80.41                  80.41               98.62                      98.61
outside, values, dB SPL, O3 b                  80.41                  80.41               98.61                      98.61
printed, trials, dB SL, O3 a                   79.56                  78.91               97.63                      96.82
printed, trials, dB SL, O3 b                   79.56                  78.91               97.62                      96.82
printed, trials, dB SPL, O3 a                  79.60                  78.94               97.62                      96.82
printed, trials, dB SPL, O3 b                  79.60                  78.94               97.62                      96.82
printed, values, dB SL, O3 a                   79.56                  78.91               97.63                      96.82
printed, values, dB SL, O3 b                   79.56                  78.91               97.62                      96.82
printed, values, dB SPL, O3 a                  79.60                  78.94               97.62                      96.82
printed, values, dB SPL, O3 b                  79.60                  78.94               97.62                      96.82
variant: PTA centred                           80.37                  80.37               98.62                      98.62
variant: PTA z-scored                          80.37                  80.37               98.62                      98.62
variant: R script, active model                80.37                  80.37               98.62                      98.62
variant: PTA x intensity, raw PTA              80.39                  80.39               98.64                      98.64
variant: PTA x intensity, normalized           80.39                  80.39               98.64                      98.64
Within 10% of 80.4: {'(a) r2, tri
[... 389 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +85001 $TMPDIR/nb.txt; cat executed/ihlefeld-2019/result.json | head -40; ls -la /tmp/dryad/t8c381f/41502
```

```
** With the deposited code's levels (10, 30, 50, 70, 90 dB SPL) and 70 dB as the
reference, the RMS difference shows no significant trend with level (Spearman -0.80, exact p = 0.33), and the
SEM of the predicted laterality at 10 dB is three times that at 70 dB (15.9 against 5.0 us). All three readings of
how the simulated curves are matched to the published correlations, both reference levels and all five
seeds give this. With so few levels that test has little power, and the RMS difference is in fact larger at
10 dB (19.1 us) than at 30 dB (9.9 us). The cause is noise: at each level it is about what sampling 100
repetitions gives with no shift of the mean curve (17.2 and 10.3 us), and the slope of the mean
curve is 1.01 to 1.03 at each of the code's levels. On a finer grid of 10 to 70 dB, one of three readings gives a
significant fall (p = 0.017), as this noise shrinks with level. Criterion (b) holds with the SEM of laterality and
mostly fails with the smaller SE of the RMS difference itself.

##### [69] markdown id=3e4e4e38 
## fig1d-rate-medial-bias

Hemispheric-difference model: laterality is biased to the midline at low intensity and invariant at high intensity.

> In contrast, the hemispheric-difference model predicted that as sound intensity decreases to near threshold levels, perceived laterality would become increasingly biased toward the midline reference

Figure 1D; Results, Model Predictions, paragraph 1.

[... 199 more lines not kept]
```

**Agent**

I'll read the deposited code and the paper's model passages next. Several of the verifier's points turn on what they say.

**Agent calls Bash**

```bash
date -u; which R Rscript; mkdir -p $TMPDIR/w && cd $TMPDIR/w && cat > dump.py <<'E'
import sys; sys.path.insert(0,'entries/ihlefeld-2019')
import laterality as lat
m,h=lat.archives()
print(h.read('manuscript-data/lateralization-analysis.R').decode())
print(h.read('manuscript-data/readme.txt').decode())
for n in ('estimate_owlNL_responses_pena.m','estimate_monkeyIC_responses_zwiers.m'):
    print('=====',n)
    for i,l in enumerate(m.read(n).decode('latin1').splitlines(),1): print(i,l)
E
ls -a .venv 2>/dev/null | head -3; python -c "import scipy,pandas,matplotlib;print(scipy.__version__)"; python dump.py
```

```
Exit code 1
Mon Dec 28 09:18:45 UTC 2026
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import scipy,pandas,matplotlib;print(scipy.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'scipy'
Traceback (most recent call last):
  File "/tmp/claude-1001/w/dump.py", line 2, in <module>
    import laterality as lat
  File "entries/ihlefeld-2019/laterality.py", line 22, in <module>
    import numpy as np
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  grep -n -i -E "RMS|root mean|bootstrap|standard error|ribbon|dB SPL|Pearson|NLME|scaled|variance" paper/*.txt | cut -c1-2500; ls tools; ls ~/.cache 2>/dev/null; git log --oneline -3; sed -n 1,30p tools/entry.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv venv -q --python 3.13 v && uv pip install -q --python v/bin/python -r entries/ihlefeld-2019/requirements.lock.txt 2>&1 | tail -3; v/bin/python dump.py > dump.txt; wc dump.txt; head -c 30000 dump.txt
```

```
641  3329 29364 dump.txt
library(nlme)
library(dplyr)
library(ggplot2)
library(xlsx)

# Clear the workspace
rm(list=ls())

# Select stimuli type: 'noise' or 'ianoise' (inverse A-weighted)
stim = 'ianoise'

# Read the data
data <- read.csv(file=sprintf('lateralization-csv/lateralization-data-%s.csv',stim), header=TRUE, sep=",");

# Data subset
# data = subset(data,  (Level %in% c(25,15,5)))
# data = subset(data,  (ITD %in% c(-300,-225,-150,-75,0,75,150,225,300)))
# data = subset(data, (Level %in% c(25,15,5)) & (ITD %in% c(-300,-150,0,150,300)))

[... 624 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t.py <<'E'
import sys; sys.path.insert(0,'entries/ihlefeld-2019')
import laterality as lat, numpy as np
m,h=lat.archives()
for k,d in lat.mats(h,'SENS').items():
    if 'TCW' in k or 'TCY' in k or '-1703' in k: print(k,d.SID,{f:getattr(d,f) for f in d._fieldnames if np.size(getattr(d,f))<3 and not hasattr(getattr(d,f),'_fieldnames')})
for k,d in lat.mats(h,'LAT').items():
    if 'TCW' in k: print(k,d.ThresholdSPL,d.Params,d.Blocks,[f for f in d._fieldnames])
E
v/bin/python t.py | cut -c1-420; grep -n -i "tcy" -r transcripts/ihlefeld-2019/author-report.md
```

```
<persisted-output>
Output too large (40.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/89c56f62-6510-42fb-8611-97e77dadc101/tool-results/b3d1w3ck3.txt

Preview (first 2KB):
SENS-TCW-170208-152906 TCW {'SID': 'TCW', 'Emotiva': 0, 'referenceSPL': 100.3, 'startLevel': 40, 'dwnSteps': 5, 'upSteps': 2.5, 'nRev': 20, 'StimulusDuration': 1, 'Flo': 300, 'Fhi': 1200, 'RampDuration': 0.01, 'Fs': 192000, 'startingEar': 'd', 'run': array([41,  0], dtype=uint8), 'ear': array([], dtype='<U1'), 'rev': array([20,  0], dtype=uint8), 'responsesl': -1, 'levelsl': 40, 'hit': 0, 'atten': -97.8, 'ExperimentN
                              1], dtype=uint32))                                                     ],
             dtype=[('_TypeSystem', 'O'), ('_Class', 'O'), ('_ObjectMetadata', 'O')]), 'ExperimentEndTime': MatlabOpaque([('MCOS', 'datetime', array([3707764736,          2,          1,          1,          2,
                              1], dtype=uint32))                                                     ],
             dtype=[('_TypeSystem', 'O'), ('_Class', 'O'), ('_ObjectMetadata', 'O')]), 'DataFile': 'SENS-TCW-170208-152906.mat', 'medianThresholdr': 7.5, 'stdr': 0.9449111825230678, 'medianThresholdl': nan, 'stdl': nan, 'ThresholdSPL': nan, 'Params': 'noise-diotic'}
SENS-TCW-170208-154823 TCW {'SID': 'TCW', 'Emotiva': 0, 'referenceSPL': 100.3, 'startLevel': 40, 'dwnSteps': 5, 'upSteps': 2.5, 'nRev': 20, 'StimulusDuration': 1, 'Flo': 300, 'Fhi': 1200, 'RampDuration': 0.01, 'Fs': 192000, 'startingEar': 'd', 'run': array([40,  0], dtype=uint8), 'ear': array([], dtype='<U1'), 'rev': array([20,  0], dtype=uint8), 'responsesl': -1, 'levelsl': 40, 'hit': 0, 'atten': -100.3, 'Experiment
                              1], dtype=uint32))                                                     ],
             dtype=[('_TypeSystem', 'O'), ('_Class', 'O'), ('_ObjectMetadata', 'O')]), 'ExperimentEndTime': MatlabOpaque([('MCOS', 'dat
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/ihlefeld-2019/author-report.md; grep -l "verifications:" attempts/*.yaml | head -40 | tail -3; python3 - <<'E'
import glob,re
for p in sorted(glob.glob('attempts/*.yaml'))[::-1]:
    s=open(p).read()
    i=s.find('\nverifications:')
    if i>0: print(p); print(s[i:i+3500]); break
E
grep -n -A60 '"verifications"' schemas/attempt*.json tools/*schema* 2>/dev/null | head -120; ls schemas 2>/dev/null
```

```
I've written the entry, the attempt record and the handover package. All 18 claims have an outcome: 13 are reproduced, 4 are not and 1 is blocked. The final clean run passes with 0 check errors, and nothing is committed.

## 1. Outcomes

"Assumed" means the outcome rests on a stated assumption.

| Claim | Outcome | Obtained (paper) |
|---|---|---|
| fig1c-labelled-line-invariant | reproduced | no significant trend, exact p = 0.33 |
| fig1d-rate-medial-bias | reproduced, assumed | slope 0.02 at the lowest levels, 0.089 at 80 dB |
| training-criterion | blocked, `data_missing` | the ten tested listeners all reach r ≥ 0.9 |
| design-trial-count | reproduced | 10 listeners, 1100 trials, 10986 df |
| fig2c-exp1-medial-bias, fig2d-exp2-medial-bias | reproduced | 9 of 10 listeners in each |
| exp1-nlme-variance, exp2-nlme-variance | reproduced | 80.58% (80.6), 80.37% (80.4) |
| exp1-itd-slope, exp2-itd-slope | reproduced, assumed | 2.446 (2.45), 2.567 (2.57) |
| exp1-intensity-laterality, exp2-intensity-laterality | reproduced, assumed | 0.046 (0.05), 0.043 (0.04) |
| exp1-no-intensity-slope | reproduced | p = 0.14 (0.14) |
| exp2-intensity-slope | reproduced, assumed | 0.065 (0.06) |
| exp1-audibility, exp2-audibility | **not reproduced** | 0.116, 0.117 (0.01) |
| exp1-no-response-bias | **not reproduced** | 0.102, p = 0.004 (0.06, p = 0.11) |
[... 166 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t.py <<'E'
import sys; sys.path.insert(0,'entries/ihlefeld-2019')
import laterality as lat, numpy as np
m,h=lat.archives()
for k,d in lat.mats(h,'SENS').items():
    if 'TCW' in k or 'TCY' in k or d.nRev!=20: print(k,d.SID,d.DataFile,d.medianThresholdr,d.medianThresholdl,d.ThresholdSPL,d.Params,d.nRev)
for kind in('LAT','MATCH'):
  for k,d in lat.mats(h,kind).items():
    if 'TCW' in k: print(k,getattr(d,'ThresholdSPL',None),d.Params)
print(sorted({n.split('/')[-1][:14] for n in h.namelist() if '-1703' in n}))
E
v/bin/python t.py
```

```
SENS-TCK-170206-081542 TCK SENS-TCK-170206-081542.mat 7.5 nan nan noise-diotic 12
SENS-TCW-170208-152906 TCW SENS-TCW-170208-152906.mat 7.5 nan nan noise-diotic 20
SENS-TCW-170208-154823 TCW SENS-TCW-170208-154823.mat 5 nan nan noise-diotic 20
SENS-TCW-170214-171559 TCW SENS-TCW-170214-171559.mat 7.5 nan nan noise-diotic 20
SENS-TCW-170214-174833 TCW SENS-TCW-170214-174833.mat 7.5 nan nan noise-diotic 20
SENS-TCW-170214-181407 TCW SENS-TCW-170214-181407.mat 7.5 nan nan noise-diotic 20
SENS-TCW-170217-170320 TCW SENS-TCW-170217-170320.mat 7.5 nan nan noise-diotic 20
SENS-TCW-170228-150423 TCW SENS-TCW-170228-150423.mat 7.5 nan nan noise-diotic 20
SENS-TCW-170228-152657 TCW SENS-TCW-170228-152657.mat 7.5 nan nan noise-diotic 20
SENS-TCW-170303-164533 TCW SENS-TCW-170303-164533.mat 7.5 nan nan noise-diotic 20
SENS-TCW-170303-172902 TCY SENS-TCY-170303-172902.mat 7.5 nan nan noise-diotic 20
SENS-TCW-171013-103825 TCW SENS-TCW-171013-103825.mat 7.5 nan nan noise-diotic 20
SENS-TCW-171013-104137 TCW SENS-TCW-171013-104137.mat 10 nan nan ianoise-diotic 20
SENS-TCW-171013-112159 TCW SENS-TCW-171013-112159.mat 7.5 nan nan ianoise-diotic 20
LAT-TCW-170214-181703 7.5 itd-noise-bi
LAT-TCW-170228-153026 7.5 itd-noise-bi
LAT-TCW-170303-164929 7.5 itd-noise-bi
LAT-TCW-170303-173237 7.5 itd-noise-bi
LAT-TCW-171013-104444 10 itd-ianoise-bi
LAT-TCW-171013-112533 7.5 itd-ianoise-bi
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > g.py <<'E'
import sys,time,zlib; sys.path.insert(0,'entries/ihlefeld-2019')
import laterality as lat, numpy as np
from concurrent.futures import ProcessPoolExecutor
m,h=lat.archives(); pub=lat.owl_published(m); G=[10,20,30,40,50,60,70,90]; T=lat.owl_targets(pub,G)
t=time.time(); out=[]
with ProcessPoolExecutor(4) as p:
    for k in range(5):
        o=list(p.map(lat.owl_repetition,[(c,T) for c in np.random.SeedSequence(zlib.crc32(b"ihlefeld-2019/fig1c-labelled-line-invariant")+1000*k).spawn(100)]))
        out.append(np.stack([x[0] for x in o]))
np.save('owl.npy',np.stack(out)); print(time.time()-t)
E
v/bin/python g.py; cat > a.py <<'E'
import numpy as np
from scipy.stats import spearmanr
from itertools import permutations
O=np.load('owl.npy');G=[10,20,30,40,50,60,70,90]
def sx(x,y):
    r=spearmanr(x,y)[0]; X=np.argsort(np.argsort(x))-(len(x)-1)/2; Y=np.argsort(np.argsort(y))-(len(y)-1)/2
    return r,np.mean(np.abs(np.array(list(permutations(Y)))@X)>=abs(X@Y)-1e-9)
rng=np.random.default_rng(0)
for k in range(5):
  for i in range(3):
    b=O[k][:,i]; n=len(b); D=b-b[:,:,[6]]; rms=np.sqrt((D.mean(0)**2).mean(0))
    s=rng.choice([-1,1],(4000,n)); null=np.sqrt((np.einsum('sn,nij->sij',s,D)/n)**2).copy(); null=np.sqrt((null**2).mean(1))
    p=(1+(null>=rms-1e-12).sum(0))/4001
    med=np.sqrt((null**2).mean(0))
    r1=sx(G[:6],rms[:6]); r2=sx(G[:6],(rms/med)[:6])
    sem=b.std(0,ddof=1).mean(0)/10
    jack=np.stack([np.sqrt((((D.sum(0)-D[q])/(n-1))**2).mean(0)) for q in range(n)]); se=np.sqrt((n-1)*((jack-jack.mean(0))**2).mean(0))
    print(k,i,'rms',rms[:6].round(1),'ratio',(rms/med)[:6].round(2),'pshift',p[:6].round(3),'trend %.2f %.3f'%r1,'ratio trend %.2f %.3f'%r2,'gap',round(abs(rms[0]-rms[1]),1),'2se',(2*se[0]).round(1),'2sem',(2*sem[0]).round(1), sem[0]>sem[6])
E
v/bin/python a.py; date -u
```

```
249.27324533462524
/tmp/claude-1001/w/a.py:15: RuntimeWarning: invalid value encountered in divide
  r1=sx(G[:6],rms[:6]); r2=sx(G[:6],(rms/med)[:6])
/tmp/claude-1001/w/a.py:18: RuntimeWarning: invalid value encountered in divide
  print(k,i,'rms',rms[:6].round(1),'ratio',(rms/med)[:6].round(2),'pshift',p[:6].round(3),'trend %.2f %.3f'%r1,'ratio trend %.2f %.3f'%r2,'gap',round(abs(rms[0]-rms[1]),1),'2se',(2*se[0]).round(1),'2sem',(2*sem[0]).round(1), sem[0]>sem[6])
0 0 rms [19.1 15.3  9.9  6.   7.5  8.4] ratio [1.12 1.   0.96 0.79 1.09 1.11] pshift [0.137 0.454 0.621 0.952 0.196 0.13 ] trend -0.77 0.103 ratio trend -0.09 0.919 gap 3.8 2se 5.9 2sem 31.7 True
0 1 rms [17.1 12.8  8.   9.3  8.   7.9] ratio [0.96 0.84 0.75 1.13 1.1  1.06] pshift [0.604 0.915 0.971 0.097 0.152 0.27 ] trend -0.94 0.017 ratio trend 0.54 0.297 gap 4.3 2se 5.7 2sem 32.8 True
0 2 rms [11.7 13.3  7.   5.9  5.7  6. ] ratio [0.89 1.17 1.07 1.17 1.18 1.21] pshift [0.844 0.079 0.265 0.059 0.053 0.031] trend -0.77 0.103 ratio trend 0.94 0.017 gap 1.6 2se 4.4 2sem 24.3 True
1 0 rms [19.5 14.5 10.1  7.5  7.8  7.3] ratio [1.06 0.97 0.94 1.03 0.99 1.06] pshift [0.28  0.585 0.682 0.385 0.515 0.279] trend -0.94 0.017 ratio trend 0.03 1.000 gap 5.0 2se 5.5 2sem 34.9 True
1 1 rms [18.4 13.1  8.8  7.1  6.5  8.1] ratio [1.06 0.94 0.93 0.93 0.88 1.09] pshift [0.264 0.691 0.715 0.692 0.863 0.175] trend -0.83 0.058 ratio trend -0.14 0.803 gap 5.2 2se 5.6 2sem 32.5 True
1 2 rms [11.8 11.4  4.1  5.6  5.4  4.8] ratio [0.93 1.03 0.74 1.11 1.16 0.98] pshift [0.707 0.379 0.99  0.158 0.065 0.537] trend -0.66 0.175 ratio trend 0.43 0.419 gap 0.4 2se 4.0 2sem 23.1 True
2 0 rms [21.9 16.3 10.4  8.3  8.7  8.4] ratio [1.15 1.05 1.01 0.96 1.03 1.01] pshift [0.08  0.296 0.452 0.628 0.363 0.443] trend -0.83 0.058 ratio trend -0.54 0.297 gap 5.6 2se 6.2 2sem 34.8 True
2 1 rms [19.1 15.   8.3  6.6  6.7  6.8] ratio [1.06 0.98 0.83 0.83 0.92 0.89] pshift [0.289 0.52  0.92  0.932 0.728 0.805] trend -0.77 0.103 ratio trend -0.54 0.2
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit_lat.py <<'E'
p='entries/ihlefeld-2019/laterality.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('''# ---------------------------------------------------------------- Figure 1C, labelled-line model
''','''def simulate_midline(args):
    """Fit four models to one simulated experiment whose listeners' midlines are known.

    args: seed sequence, the trial table (ITD, Level scaled; PTA; SID), truth (ay0, ax0, ax1, ax2, ay1, the
    two random effects' SDs and the residual SD), and {model name: (PTA values, nlme keywords)}. The random
    asymptote and midline are drawn independently, so the true correlation is zero. Returns one row per
    model: the mean of the listeners' true midlines, and the estimates."""
    seed_sequence, d, true, models = args
    rng = np.random.default_rng(seed_sequence)
    g = pd.factorize(d.SID)[0]
    n = g.max() + 1
    by, bx = rng.normal(0, true["sd_y0"], n), rng.normal(0, true["sd_x0"], n)
    m = true["ay0"] + by[g] + true["ay1"] * d.lev
    y = m * (1 / (1 + np.exp(-(true["ax1"] * (d.itd - true["ax0"] - bx[g]) + true["ax2"] * d.lev))) - 0.5)
    y = y + rng.normal(0, true["sd_residual"], len(d))
    rows = []
    for name, (pta, kw) in models.items():
        f = nlme(y, d.itd, d.lev, pta, d.SID, **kw)
        r = f["table"].loc["ax0"]
        rows.append(dict(model=name, true_midline=true["ax0"] + bx.mean(), ax0=r.value, t=r.t, mean_bx=f["random"][:, 1].mean(),
                         corr=f["corr"], converged=f["converged"]))
    return rows


# ---------------------------------------------------------------- Figure 1C, labelled-line model
''')
rep('''def rate_model(weights, seed, version):
    """Predicted angle (deg) by level and source ITD, for the bootstrap sample of 100 units.
''','''def rate_model(weights, seed, version, spontaneous="each level"):
    """Predicted angle (deg) by level and source ITD, for the bootstrap sample of 100 units.

    Returns the levels, the mean curves, their SEM, the curves of 100 bootstrap samples of the 81 units, and
    `floor`: the RMS difference (deg) of 100 curves at 80 dB, each with the spontaneous rates of that level
    drawn anew, from the curve at 80 dB. It is what the noise alone gives between two equal levels.
    spontaneous: "each level", as the code draws it; "same at all levels" uses one draw per unit and ITD.
''')
rep('''    rate = rate + noise
''','''    if spontaneous == "same at all levels":
        noise = np.repeat(noise[:, :1], len(levels), axis=1)
    driven = rate[:, levels == 80]
    rate = rate + noise
''')
rep('''    est = np.stack([AZIMUTH[np.abs(rate[u][:, :, None] - pooled[u][None, None, :searched]).argmin(2)]
                    for u in range(n)])

    def curve(units):
        m = est[units].mean(0)
        return m - m[:, ::-1]
''','''
    def decode(rate):
        return np.stack([AZIMUTH[np.abs(rate[u][:, :, None] - pooled[u][None, None, :searched]).argmin(2)]
                         for u in range(n)])
    est = decode(rate)

    def curve(units, est=est):
        m = est[units].mean(0)
        return m - m[:, ::-1]
''')
rep('''    return levels, curve(units), sem, resampled''','''    shape = (n, 100, len(AZIMUTH))        # 100 redraws of the spontaneous rates at 80 dB
    again = np.sqrt(5) * rng.standard_normal(shape) + 5 if code else rng.uniform(2, 10, shape)
    redrawn = driven + again
    redrawn = curve(units, decode(np.where(redrawn < 0, again, redrawn)))
    floor = np.sqrt(((redrawn - curve(units)[levels == 80]) ** 2).mean(1))
    return levels, curve(units), sem, resampled, floor''')
open(p,'w').write(s)
E
python3 $TMPDIR/w/edit_lat.py && cd $TMPDIR/w && cat > r.py <<'E'
import sys,time,zlib; sys.path.insert(0,'entries/ihlefeld-2019')
import laterality as lat, numpy as np
from concurrent.futures import ProcessPoolExecutor
m,h=lat.archives(); w=lat.rate_weights(m); S=zlib.crc32(b"ihlefeld-2019/fig1d-rate-medial-bias")
t=time.time()
for v in('methods','code'):
  for k in range(5):
    for sp in("each level","same at all levels"):
      L,c,sem,rs,fl=lat.rate_model(w,S+1000*k,v,sp); i=list(L).index(80)
      rms=np.sqrt(((c-c[i])**2).mean(1)); boot=np.array([np.sqrt(((q-q[i])**2).mean(1)) for q in rs]).std(0,ddof=1)
      at=[list(L).index(x) for x in(10,20,30,40,50,60,70,78,79)]
      print(v,k,sp[:4],rms[at].round(2),'2boot',(2*boot[at[-2:]]).round(2),'floor',fl.mean().round(2),np.percentile(fl,[2.5,97.5]).round(2))
print(time.time()-t)
E
v/bin/python r.py
```

```
methods 0 each [15.54  5.6   2.05  1.91  1.83  1.63  2.07  1.83  1.86] 2boot [1.15 1.18] floor 1.83 [1.62 2.1 ]
methods 0 same [14.66  5.41  1.3   0.    0.    0.    0.    0.    0.  ] 2boot [0. 0.] floor 2.12 [1.89 2.34]
methods 1 each [12.74  4.37  2.12  2.02  2.17  2.26  2.2   2.25  2.46] 2boot [1.26 1.26] floor 2.2 [1.9  2.53]
methods 1 same [11.23  4.2   1.72  0.    0.    0.    0.    0.    0.  ] 2boot [0. 0.] floor 2.28 [1.99 2.6 ]
methods 2 each [15.24  7.96  1.63  1.9   1.85  1.92  1.85  2.    1.86] 2boot [1.03 1.14] floor 1.81 [1.57 2.05]
methods 2 same [14.4   7.67  1.31  0.07  0.    0.    0.    0.    0.  ] 2boot [0. 0.] floor 2.02 [1.75 2.29]
methods 3 each [13.78  3.57  1.82  1.54  1.53  1.55  1.46  1.6   1.82] 2boot [1.21 1.25] floor 1.56 [1.32 1.81]
methods 3 same [1.359e+01 3.390e+00 1.110e+00 1.000e-02 0.000e+00 0.000e+00 0.000e+00
 0.000e+00 0.000e+00] 2boot [0. 0.] floor 1.61 [1.42 1.88]
methods 4 each [16.73  7.54  2.81  2.91  2.8   2.85  2.98  2.9   2.81] 2boot [1.22 1.15] floor 2.82 [2.43 3.17]
methods 4 same [15.74  6.13  1.56  0.07  0.    0.    0.    0.    0.  ] 2boot [0. 0.] floor 2.5 [2.22 2.84]
code 0 each [14.19  4.79  3.27  2.34  1.76  1.98  1.91  2.01  1.97] 2boot [1.03 0.96] floor 1.93 [1.66 2.22]
code 0 same [13.55  4.01  2.28  1.49  0.17  0.    0.    0.    0.  ] 2boot [0. 0.] floor 1.98 [1.72 2.22]
code 1 each [15.92 12.24  4.05  1.9   1.66  1.8   1.71  1.56  1.58] 2boot [1.   1.12] floor 1.67 [1.48 1.88]
code 1 same [14.42 10.96  3.22  1.54  0.65  0.    0.    0.    0.  ] 2boot [0. 0.] floor 1.95 [1.71 2.22]
code 2 each [14.7   7.66  2.22  2.49  2.28  2.25  2.32  2.2   2.23] 2boot [1.1  1.05] floor 2.2 [1.95 2.54]
code 2 same [14.19  7.29  1.17  1.27  0.1   0.    0.    0.    0.  ] 2boot [0. 0.] floor 2.03 [1.77 2.3 ]
code 3 each [16.71  7.91  3.44  2.99  2.72  3.05  2.48  3.08  2.84] 2boot [1.   1.03] floor 2.92 [2.58 3.19]
code 3 same [15.66  6.92  1.93  0.56  0.17  0.    0.    0.    0.  ] 2boot [0. 0.] floor 2.3 [2.   2.63]
code 4 each
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > s.py <<'E'
import sys,time,zlib; sys.path.insert(0,'entries/ihlefeld-2019')
import laterality as lat, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
m,h=lat.archives(); d,_=lat.trials(h,2); aud=lat.audiograms(h)
d['itd']=lat.scaled(d.ITD,'trials'); d['lev']=lat.scaled(d.Level,'trials')
four=aud[["L500","R500","L1000","R1000"]].values
pool=4*(d.PTA-four.mean())/four.std(ddof=1); cen=d.PTA-aud.PTA.mean()
f=lat.nlme(d.Response,d.itd,d.lev,d.PTA,d.SID,pta_term='none',fixed_y0=True); print(f['table'],f['sd'],f['corr'])
T=f['table'].value.to_dict(); T.update(sd_y0=f['sd'][0],sd_x0=f['sd'][1],sd_residual=np.std(d.Response-f['fitted']))
M={'fixed asymptote':(d.PTA,dict(pta_term='none',fixed_y0=True)),'Eq1 raw':(d.PTA,{}),'Eq1 centred':(cen,{}),'PxI':(pool,dict(pta_term='interaction'))}
t=time.time();S=zlib.crc32(b"ihlefeld-2019/exp2-response-bias")
c=[x for k in range(5) for x in np.random.SeedSequence(S+1000*k).spawn(20)]
with ProcessPoolExecutor(4) as p: R=list(p.map(lat.simulate_midline,[(x,d[['itd','lev','SID']],T,M) for x in c]))
r=pd.DataFrame([dict(q,k=i//20) for i,z in enumerate(R) for q in z]); r['err']=r.ax0-r.true_midline; print(time.time()-t)
r['off']=r.err.abs()>.2; r['mid']=(r.ax0+r.mean_bx-r.true_midline).abs()
print(r.groupby('model').agg(min=('ax0','min'),med=('ax0','median'),max=('ax0','max'),off=('off','mean'),tmin=('t','min'),mid=('mid','max'),conv=('converged','mean')))
print(r.groupby(['model','k']).off.mean().unstack())
print(r[r.off].groupby('model')['corr'].describe())
for nm,(p_,kw) in M.items():
  print(nm,[(s0,round(q['table'].loc['ax0','value'],3),round(q['loglik'],3),round(q['corr'],3)) for s0 in(-1,-.6,-.3,0,.3,.6) for q in [lat.nlme(d.Response,d.itd,d.lev,p_,d.SID,start_x0=s0,**kw)]])
E
OPENBLAS_NUM_THREADS=1 v/bin/python s.py
```

```
value        se          t             p
ay0  1.291858  0.027491  46.992143  0.000000e+00
ax0  0.091131  0.033390   2.729269  6.357589e-03
ax1  2.565580  0.055515  46.214359  0.000000e+00
ax2  0.065039  0.013028   4.992102  6.064224e-07
ay1  0.043277  0.006107   7.086806  1.456545e-12 [0.07896665 0.10433381] 0.4257246650203901
11.677382707595825
                          min       med  ...       mid  conv
model                                    ...                
Eq1 centred         -2.621629 -0.084989  ...  0.016724   1.0
Eq1 raw         -19014.150549  0.081927  ...  0.016605   1.0
PxI                 -1.895810  0.101278  ...  0.016717   1.0
fixed asymptote     -0.012520  0.089212  ...  0.016713   1.0

[4 rows x 7 columns]
k                   0     1     2     3     4
model                                        
Eq1 centred      0.85  0.85  0.95  0.85  0.75
Eq1 raw          0.10  0.00  0.00  0.00  0.00
PxI              0.70  0.65  0.80  0.75  0.60
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
git diff --stat -- entries; cat > $TMPDIR/w/edit_nb.py <<'PY'
import json,uuid
P='entries/ihlefeld-2019/reproduce_ihlefeld_2019.ipynb'
import subprocess
nb=json.loads(subprocess.check_output(['git','show','HEAD:'+P])); C=nb['cells']; n0=len(C)
src=lambda i:''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,s.count(a),a); put(i,s.replace(a,b))
new=[]
def cell(after,kind,s,tags=None):
    c=dict(cell_type=kind,id=uuid.uuid5(uuid.NAMESPACE_URL,s).hex[:8],metadata={'tags':tags} if tags else {},source=s.strip('\n').splitlines(keepends=True))
    if kind=='code': c.update(outputs=[],execution_count=None)
    new.append((after,c))

rep(0,"""implementation of the same algorithm. While preparing, it was compared with R (nlme 3.1.170), which is
not run here; the notebook compares it with the paper's printed tables.""","""implementation of the same algorithm. R is not run here, so the support shown for it is indirect: the
paper's printed tables, which came from R, are recovered closely (cell `finding-tables-from-interaction`), and
simulated data return the values they were made with (cell `midline-simulation`).""")
rep(0,"**Seeds.** Only the two models of Figure 1 draw random numbers. Each uses `crc32` of its claim, and is\nrepeated under four more seeds.",
"**Seeds.** The two models of Figure 1 and a simulation of the intercept (exp2-response-bias) draw random\nnumbers. Each uses `crc32` of its claim, and is repeated under four more seeds.")

cell(3,'code','''
names = [n for n in human_zip.namelist() if not n.endswith("/")]
print("Files of the human archive by kind and listener (from the file names):")
print(pd.DataFrame([(n.split("/")[-1].split("-")[1], n.split("/")[-1].split("-")[0]) for n in names if n.endswith(".mat")],
                   columns=["listener", "kind"]).value_counts().unstack("kind", fill_value=0).to_string())
print("Other files:", [n for n in names if not n.endswith(".mat")])
print("Matching files:", *[n.split("/")[-1] for n in names if "/MATCH-" in n], sep="\\n  ")
''',['file-list'])

rep(7,"The main reading is O1 (a)","""**PTA scaling** is part of O1. The claims file takes PTA unscaled as the reading, with centred and z-scored
PTA as variants. Both are run with each of the 16 combinations and counted apart. With a fixed asymptote
(O3 b) centring PTA only moves the asymptote, so it can matter only under O3 (a).

The main reading is O1 (a)""")
rep(7,"commented-out models have PTA, one as PTA × intensity.","commented-out models have PTA, one as PTA × intensity (the script's lines are printed next).")
cell(7,'code','''
lines = human_zip.read("manuscript-data/lateralization-analysis.R").decode().splitlines()
start = next(i for i, l in enumerate(lines) if "This is what is actually fed into NLME" in l)
stop = next(i for i, l in enumerate(lines) if l.startswith("r2 = "))
print("lateralization-analysis.R, scaling, models and variance explained:")
print("\\n".join(f"{i + 1:4d}  {lines[i]}" for i in range(start, stop + 1)))
print("Lines that save the results:")
print("\\n".join(f"{i + 1:4d}  {l}" for i, l in enumerate(lines) if "save_excel(coefs" in l))
''',['r-script'])
cell(7,'markdown','''
The script multiplies the asymptote by `(1/(1 + exp(...)) - 0.5)` in all three models. The last one is
PTA × intensity: `ayAUD*Level*(AUD_L500 + ...)`, with each hearing level normalized by the mean and SD of all of
them. None of the three has a fixed intercept αx0, although the paper's tables have one. The variant "PTA x
intensity, normalized" below is therefore put together here: it is the script's last model **plus a fixed αx0**. No
model in the script has a fixed asymptote.
''')

rep(8,'''variants = {e: {k: fit(e, **v) for k, v in VARIANTS.items()} for e in (1, 2)}
print(f"{sum(map(len, fits.values())) + sum(map(len, variants.values()))} fits''','''variants = {e: {k: fit(e, **v) for k, v in VARIANTS.items()} for e in (1, 2)}
# O1 for PTA: the 16 readings again with PTA centred and z-scored
rescaled = {e: {(p, *k): fit(e, pta=p, **v) for p in ("centred", "z") for k, v in READINGS.items()} for e in (1, 2)}
print(f"{sum(len(e) for s in (fits, variants, rescaled) for e in s.values())} fits''')
rep(8,'for s in (fits, variants) for e in s.values() for f in e.values()))','for s in (fits, variants, rescaled) for e in s.values() for f in e.values()))')
rep(8,'''    print("main reading", MAIN, "->", ok[MAIN])
''','''    print("main reading", MAIN, "->", ok[MAIN])
    by_pta(exp, coef, lambda r: abs(r.value - value) <= tol and abs(r.t - t) <= t_tol and r.p < 0.001, "meet all three")


def by_pta(exp, coef, test, text):
    """Counts with PTA centred and z-scored, apart by O3, as centring matters only without a fixed asymptote."""
    for p in ("centred", "z"):
        for y0 in ("O3 a", "O3 b"):
            r = [f["table"].loc[coef] for k, f in rescaled[exp].items() if k[0] == p and k[4] == y0]
            print(f"PTA {p}, {y0}: {sum(bool(test(x)) for x in r)} of {len(r)} readings {text}; {coef} {min(x.value for x in r):.4f} to",
                  f"{max(x.value for x in r):.4f}, t {min(x.t for x in r):.2f} to {max(x.t for x in r):.2f}, p {min(x.p for x in r):.2g} to {max(x.p for x in r):.2g}")
''')
rep(12,'''    print(t.to_string())''','''    print(t.to_string())
    f = variants[e]["PTA x intensity, normalized"]["table"]
    miss = [(c, q, printed, round(float(f.loc[c, q]), 4)) for c, v in paper[e].items() for q, printed, digits in (("value", v[0], 2), ("t", v[2], 2))
            if abs(round(float(f.loc[c, q]), digits) - printed) > 1e-9]
    print("PTA x intensity, of 10 values and t, not equal to the table at its two decimals:", miss or "none")''')
rep(11,"PTA × intensity model with the script's (also commented-out) normalization of the hearing levels, plus a\nfixed αx0.","PTA × intensity model with the script's (also commented-out) normalization of the hearing levels, plus a\nfixed αx0, which the script does not have.")
rep(13,"""**The published tables come from the PTA × intensity model, not from Equation 1.** With that model all
ten coefficients and t values of Tables 1 and 2 are matched to rounding.""","""**The published tables come from a PTA × intensity model, not from Equation 1.** With that model the
ten coefficients of Tables 1 and 2 are matched at the two decimals printed, and so are nine of the ten t values. The
tenth, αy1 of experiment 2, is 7.092 against a printed 7.10. This is strong evidence, not proof: the script does not hold
this exact model, as its fixed αx0 was added here.""")

cell(14,'markdown','''
**αx0 is not a stable measure of bias without a fixed asymptote.** The random asymptote βy0 is assumed to
have zero mean, but the listeners' values average about 1.3. If its correlation with the random midline βx0 comes out near
1 or -1, the same curves are described by a shifted αx0 and a mean of βx0 that cancels the shift. Three checks follow: the correlation
and the midline in every reading, other starting values, and simulated data whose midline is known.
''')
cell(14,'code','''
rows = []
for e in (1, 2):
    for pta, group in (("raw", fits[e]), ("centred", {k[1:]: f for k, f in rescaled[e].items() if k[0] == "centred"}),
                       ("z", {k[1:]: f for k, f in rescaled[e].items() if k[0] == "z"}), ("-", variants[e])):
        for k, f in group.items():
            if "ax0" in f["table"].index and not (pta == "-" and k.startswith("PTA c") or pta == "-" and k.startswith("PTA z")):
                a, bx = f["table"].loc["ax0"], f["random"][:, 1].mean()
                rows.append([e, ", ".join(k) if isinstance(k, tuple) else k, pta, a.value, a.t, f["corr"], bx, a.value + bx, f["loglik"]])
stab = pd.DataFrame(rows, columns=["exp", "model", "PTA", "ax0", "t", "corr(by, bx)", "mean bx", "ax0 + mean bx", "logLik"])
print(stab.round(3).to_string(index=False))
print("\\nax0 + mean bx, range over all models by experiment:", {e: (round(g.min(), 3), round(g.max(), 3)) for e, g in stab.groupby("exp")["ax0 + mean bx"]})

print("\\nOther starting values of ax0 (-1, -0.6, -0.3, 0.3, 0.6) against the fit from 0:")
START = {"main reading": {}, "PTA centred": dict(pta="centred"), "PTA x intensity, normalized": dict(pta_term="interaction", pta="pooled")}
for e in (1, 2):
    for name, kw in START.items():
        base = fit(e, **kw)
        other = [fit(e, start_x0=s, **kw) for s in (-1, -0.6, -0.3, 0.3, 0.6)]
        print(f"  experiment {e}, {name}: ax0 {base['table'].loc['ax0', 'value']:.4f}, logLik {base['loglik']:.3f}; largest change of ax0",
              f"{max(abs(o['table'].loc['ax0', 'value'] - base['table'].loc['ax0', 'value']) for o in other):.1e}, of logLik {max(abs(o['loglik'] - base['loglik']) for o in other):.1e}")
''',['midline-by-reading'])
cell(14,'code','''
d2 = data[2].assign(itd=lat.scaled(data[2].ITD, "trials"), lev=lat.scaled(data[2].Level, "trials"))
f = fit(2, pta_term="none", fixed_y0=True)
truth = {**f["table"].value.to_dict(), "sd_y0": f["sd"][0], "sd_x0": f["sd"][1], "sd_residual": float(np.std(d2.Response - f["fitted"]))}
print("Simulated from the experiment 2 fit with a fixed asymptote and no PTA effect:", {k: round(float(v), 3) for k, v in truth.items()})
four = aud[["L500", "R500", "L1000", "R1000"]].values
MODELS = {"fixed asymptote, no PTA": (d2.PTA, dict(pta_term="none", fixed_y0=True)), "Equation 1, raw PTA": (d2.PTA, {}),
          "Equation 1, centred PTA": (d2.PTA - aud.PTA.mean(), {}), "PTA x intensity, normalized": (4 * (d2.PTA - four.mean()) / four.std(ddof=1), dict(pta_term="interaction"))}
SIMS = 20
jobs = [(c, d2[["itd", "lev", "SID"]], truth, MODELS) for k in range(5) for c in np.random.SeedSequence(seed("exp2-response-bias", k)).spawn(SIMS)]
with ProcessPoolExecutor(4) as pool:
    sim = pd.DataFrame([dict(r, seed=1000 * (i // SIMS)) for i, rows in enumerate(pool.map(lat.simulate_midline, jobs)) for r in rows])
sim["error"] = sim.ax0 - sim.true_midline
sim["off"], sim["wrong"] = sim.error.abs() > 0.2, (sim.ax0 < 0) & (sim.p < 0.001) & (sim.true_midline > 0)
sim["midline_error"] = (sim.ax0 + sim.mean_bx - sim.true_midline).abs()
print(f"{SIMS} simulated experiments under each of five seeds; all fits converged: {sim.converged.all()}; true midline (mean over the ten listeners) {sim.true_midline.min():.3f} to {sim.true_midline.max():.3f}")
print(sim.groupby("model", sort=False).agg(ax0_median=("ax0", "median"), ax0_min=("ax0", "min"), ax0_max=("ax0", "max"), share_off_by_0_2=("off", "mean"),
                                           share_negative_p_below_001=("wrong", "mean"), largest_error_of_ax0_plus_mean_bx=("midline_error", "max")).round(3).to_string())
print("Share with ax0 off by more than 0.2, by seed:")
print(sim.groupby(["model", "seed"], sort=False).off.mean().unstack().to_string())
''',['midline-simulation'])
cell(14,'markdown','''@@SIMTEXT@@''')

rep(20,"One threshold file of TCW holds the listener name TCY.","""One threshold file, `SENS-TCW-170303-172902`, has TCY both as the
listener and in the file name stored inside it. It was made minutes before the TCW run `LAT-TCW-170303-173237`, and holds the threshold that run uses
(7.5 dB SPL), so a mistyped name fits better than an eleventh listener. No other kind of file has a TCY.""")
rep(19,'''rows = []
for sid in listeners["MATCH"]:''','''odd = lat.mats(human_zip, "SENS")["SENS-TCW-170303-172902"]
print("  that file: name stored inside", odd.DataFile, ", threshold", odd.medianThresholdr, "dB SPL; TCW's lateralization runs of that day:",
      {k: float(d.ThresholdSPL) for k, d in runs.items() if k.startswith("LAT-TCW-170303")})
rows = []
for sid in listeners["MATCH"]:''')

rep(44,'''print("Readings with p >= 0.05:"''','''print("PTA raw, readings with p >= 0.05:"''')
put(44,src(44)+'''
by_pta(1, "ax0", lambda r: r.p >= 0.05, "have p >= 0.05")''')
rep(41,'''print("Readings with p >= 0.05:"''','''print("PTA raw, readings with p >= 0.05:"''')
put(41,src(41)+'''
by_pta(1, "ax2", lambda r: r.p >= 0.05, "have p >= 0.05")''')

# Figure 1C
put(65,'''
The open parts are all run: how the simulated curves are matched to the published values, the reference
level, and the levels compared. The levels come first from the Methods: "sound intensities spanning the range from 10 to
70 dB SPL, similar to previous work" (Models, paragraph 2). They give no step; 10 dB is used, the step of the published
levels in the Matlab file. The reference is then 70 dB, the highest level. The Matlab code simulates 10, 30, 50, 70 and 90 dB SPL,
which is run as a variant. Neither has the 80 dB of the legend. The reference is left out of the trend, as its own difference is zero.

An RMS difference between two noisy curves is never zero, and it grows with the noise. Two outputs separate noise from a
shift of the mean curve. `RMS expected from sampling alone` is what two mean curves over 100 repetitions would show if
they had the same true mean. `p no shift` is a randomization test of that: the sign of each repetition's whole difference curve is
flipped at random, 2000 times, and p is the share of flips with an RMS at least as large.
'''.strip('\n'))
rep(66,'''def owl_summary(best, levels, use, ref):''','''def owl_summary(best, levels, use, ref, k=0):''')
rep(66,'''    t = pd.DataFrame({"level": use,''','''    diff = (best - best[:, :, [r]]).reshape(len(best), -1)
    signs = np.random.default_rng(seed(CLAIM, k) + 1).choice([-1.0, 1.0], (2000, len(best)))
    null = np.sqrt((((signs @ diff) / len(best)).reshape(2000, best.shape[1], -1) ** 2).mean(1))
    p_shift = (1 + (null >= rms - 1e-9).sum(0)) / 2001
    p_shift[r] = np.nan
    t = pd.DataFrame({"level": use,''')
rep(66,'''"mean SEM of laterality": sem.mean(0)[j],''','''"p no shift": p_shift[j], "mean SEM of laterality": sem.mean(0)[j],''')
rep(66,'''USE = {"the code's 10, 30, 50, 70, 90; reference 70": (CODE_LEVELS, 70), "the code's; reference 90": (CODE_LEVELS, 90),
       "10 to 70 in 10 dB; reference 70": (GRID[:7], 70)}''','''METHODS_LEVELS = GRID[:7]
USE = {"of the Methods, 10 to 70 in 10 dB; reference 70": (METHODS_LEVELS, 70), "of the code, 10, 30, 50, 70, 90; reference 70": (CODE_LEVELS, 70),
       "of the code; reference 90": (CODE_LEVELS, 90)}
for n_points in (4, 6):
    print(f"Smallest possible two-sided p of the trend test with {n_points} levels: {spearman_exact(np.arange(n_points), np.arange(n_points))[1]:.4f}")''')
rep(67,'''    best = owl_best[..., [GRID.index(l) for l in CODE_LEVELS]] if k == 0 else owl(k, CODE_LEVELS)[0]
    for i, reading in enumerate(lat.OWL_READINGS):
        t, v = owl_summary(best[:, i], CODE_LEVELS, CODE_LEVELS, 70)
        rows.append([k * 1000, reading, *t["RMS diff (us)"].round(1)[:3], *t["RMS expected from sampling alone"].round(1)[:3], round(v["p"], 3), v["a"], v["b"], v["b_sem"], v["noisier"]])''','''    best = owl_best if k == 0 else owl(k, GRID)[0]
    for name, use in (("Methods", METHODS_LEVELS), ("code", CODE_LEVELS)):
        for i, reading in enumerate(lat.OWL_READINGS):
            t, v = owl_summary(best[:, i], GRID, use, 70, k)
            x = t[t.level != 70]
            rows.append([name, k * 1000, reading, *t["RMS diff (us)"].round(1)[:3], *t["RMS expected from sampling alone"].round(1)[:3], round(x["p no shift"].min(), 3),
                         round(v["rho"], 2), round(v["p"], 3), v["a"], v["b"], v["b_sem"], v["noisier"], (v["a"] or v["b"]) and v["noisier"]])''')
rep(67,'''print(pd.DataFrame(rows, columns=["seed +", "reading", "RMS 10", "RMS 30", "RMS 50", "chance 10", "chance 30", "chance 50", "p", "(a)", "(b) SE of RMS", "(b) SEM", "noisier"]).to_string(index=False))''','''five = pd.DataFrame(rows, columns=["levels", "seed +", "reading", "RMS lowest", "2nd", "3rd", "chance lowest", "2nd ", "3rd ", "min p no shift", "rho", "p", "(a)", "(b) SE of RMS", "(b) SEM", "noisier", "criterion, (b) with SE of RMS"])
print(five.sort_values("levels", ascending=False, kind="stable").to_string(index=False))
print(five.groupby(["levels", "reading"], sort=False)[["(a)", "(b) SE of RMS", "(b) SEM", "noisier", "criterion, (b) with SE of RMS"]].sum().to_string())''')
put(68,'@@FIG1C@@')

# Figure 1D
put(70,'''
The Methods and the deposited code give different parameters (`laterality.rate_model`), so both are run; the
Methods come first. The code does not compute the RMS difference of the inset, so it settles neither the levels compared nor the
standard error of part (3).

- **Standard error.** The criterion asks whether the RMS difference is "within two bootstrap standard errors of zero". That is the
  standard error of the RMS difference: its SD over 100 bootstrap samples of the 81 units. The SEM of the predicted curve, which the
  figure shows as ribbons, is a variant. It holds the spread between units, which two levels share, so it is too lenient for a difference
  between levels.
- **Noise.** The code draws the spontaneous rates anew at each level, so two levels differ even where every unit is saturated.
  `noise floor` is the RMS difference between two such draws at the same 80 dB (mean and 95% range of 100). The model is also run with one
  draw of the spontaneous rates used at all levels.
'''.strip('\n'))
rep(71,'''def rate_summary(version, k):
    levels, mean, sem, resampled = lat.rate_model(weights, seed(CLAIM, k), version)''','''def rate_summary(version, k, spontaneous="each level"):
    levels, mean, sem, resampled, floor = lat.rate_model(weights, seed(CLAIM, k), version, spontaneous)''')
rep(71,'''    return levels, mean, sem, rms, ribbon, boot, slope
''','''    return levels, mean, sem, rms, ribbon, boot, slope, floor
''')
rep(71,'''    levels, mean, sem, rms, ribbon, boot, slope = rate_summary(version, k)
    at =''','''    levels, mean, sem, rms, ribbon, boot, slope, _ = rate_summary(version, k)
    at =''')
rep(71,'''*(2 * boot[j[-2:]]).round(2), one, two, three, strict])''','''*(2 * boot[j[-2:]]).round(2), one, two, strict, three,
                     "reproduced" if one and two and strict else "partially" if one and two else "not"])''')
rep(71,'''"(1)", "(2)", "(3)", "(3) SD of RMS"]''','''"(1)", "(2)", "(3)", "(3) variant, SEM", "criterion"]''')
rep(71,'''    levels, mean, sem, rms, ribbon, boot, slope = rate_summary(v, 0)
''','''    levels, mean, sem, rms, ribbon, boot, slope, _ = rate_summary(v, 0)
''')
rep(71,'''"SEM": ribbon[j]})''','''"SE of RMS": boot[j], "SEM of curve": ribbon[j]})''')
rep(71,'''levels, mean, sem, rms, ribbon, boot, slope = rate_summary("methods", 0)
''','''levels, mean, sem, rms, ribbon, boot, slope, _ = rate_summary("methods", 0)
''')
cell(71,'code','''
rows = []
for v in ("methods", "code"):
    for k in range(5):
        for spontaneous in ("each level", "same at all levels"):
            levels, *_, rms, ribbon, boot, slope, floor = rate_summary(v, k, spontaneous)
            high = (levels >= 60) & (levels != 80)
            lo, hi = np.percentile(floor, [2.5, 97.5])
            at = [int(np.flatnonzero(levels == l)[0]) for l in (10, 20, 30, 40, 60, 78, 79)]
            rows.append([v, 1000 * k, spontaneous, *rms[at], rms[high].min(), rms[high].max(), *((floor.mean(), lo, hi) if spontaneous == "each level" else (0.0, 0.0, 0.0))])
floors = pd.DataFrame(rows, columns=["version", "seed +", "spontaneous rate drawn", *[f"RMS {l}" for l in (10, 20, 30, 40, 60, 78, 79)], "min, 60 up", "max, 60 up", "noise floor", "2.5%", "97.5%"])
print("RMS difference from the curve at 80 dB (deg):")
print(floors.round(2).to_string(index=False))
''',['claim:fig1d-rate-medial-bias'])
put(72,'@@FIG1D@@')
cell(74,'code','''
print("estimate_owlNL_responses_pena.m, lines 80 to 186 (stimulus, reference, search for the token, best ITD):")
print("\\n".join(f"{i:4d} {l.rstrip()}" for i, l in enumerate(owl_code, 1) if 80 <= i <= 186 and l.strip()))
print("\\nestimate_monkeyIC_responses_zwiers.m, lines 47 to 130 (rates, thresholds, decoder, bootstrap):")
print("\\n".join(f"{i:4d} {l.rstrip()}" for i, l in enumerate(rate_code, 1) if 47 <= i <= 130 and l.strip()))
print("\\nLines of either file that compute an RMS difference between levels:", [l.strip() for l in owl_code + rate_code if "rms" in l.lower() and "rms(n)" not in l and "%" not in l] or "none")
''',['matlab-code'])
text=json.load(open('TMP/text.json')) if False else None
import os
T=os.environ['TMPDIR']+'/w/text.json'
if os.path.exists(T):
    t=json.load(open(T))
    for i in (68,72): put(i,t[str(i)])
    for a,c in new:
        if ''.join(c['source'])=='@@SIMTEXT@@': c['source']=t['sim'].splitlines(keepends=True)
    for i,a,b in t['reps']: rep(i,a,b)
for a in sorted({a for a,_ in new},reverse=True):
    C[a+1:a+1]=[c for q,c in new if q==a]
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
print(n0,len(C))
PY
sed -i 's/corr=f\["corr"\], converged=f\["converged"\]))/corr=f["corr"], converged=f["converged"], p=r.p))/; s/ax0=r.value, t=r.t, mean_bx/ax0=r.value, t=r.t, mean_bx/' entries/ihlefeld-2019/laterality.py
python3 $TMPDIR/w/edit_nb.py && git diff -- entries/ihlefeld-2019/laterality.py | head -120
```

```
entries/ihlefeld-2019/laterality.py | 50 +++++++++++++++++++++++++++++++++----
 1 file changed, 45 insertions(+), 5 deletions(-)
77 86
diff --git a/entries/ihlefeld-2019/laterality.py b/entries/ihlefeld-2019/laterality.py
index e57288a0..6c07b83d 100644
--- a/entries/ihlefeld-2019/laterality.py
+++ b/entries/ihlefeld-2019/laterality.py
@@ -222,6 +222,30 @@ def nlme(y, itd, lev, pta, listener, form="outside", pta_term="main", fixed_y0=F
                 explained=1 - ((y - f) ** 2).sum() / ((y - y.mean()) ** 2).sum())
 
 
+def simulate_midline(args):
+    """Fit four models to one simulated experiment whose listeners' midlines are known.
+
+    args: seed sequence, the trial table (ITD, Level scaled; PTA; SID), truth (ay0, ax0, ax1, ax2, ay1, the
+    two random effects' SDs and the residual SD), and {model name: (PTA values, nlme keywords)}. The random
+    asymptote and midline are drawn independently, so the true correlation is zero. Returns one row per
+    model: the mean of the listeners' true midlines, and the estimates."""
+    seed_sequence, d, true, models = args
+    rng = np.random.default_rng(seed_sequence)
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/dev.py <<'E'
import sys,json,io,contextlib,traceback,time
R='entries/ihlefeld-2019/'
sys.path.insert(0,R)
import matplotlib; matplotlib.use('Agg')
import numpy as np
nb=json.load(open(R+'reproduce_ihlefeld_2019.ipynb')); g=globals()
O=np.load('owl.npy')
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    s=''.join(c['source'])
    if 'def owl(k, levels)' in s:
        s=s.replace('t0 = time.time()\nGRID','''def owl(k, levels):
    return O[k][...,[[10,20,30,40,50,60,70,90].index(l) for l in levels]], np.zeros((1,3,1,len(levels))), lat.owl_targets(published, levels)
t0 = time.time()
GRID''')
    t=time.time(); print(f'##### [{i}]',c['metadata'].get('tags')); exec(compile(s,f'cell{i}','exec'),g); print(f'({time.time()-t:.0f}s)',flush=True)
E
cd $TMPDIR/w && time OPENBLAS_NUM_THREADS=1 v/bin/python dev.py > dev.txt 2>err.txt; tail -5 err.txt; grep -n '^#####\|^(' dev.txt | awk -F'[()]' '/s\)/{print}' | sort -t'(' -k2 -n | tail -4
awk '/^##### \[4\]/{p=1} /^##### \[8\]/{p=0} p' dev.txt | cut -c1-200; awk '/^##### \[11\]/{p=1} /^##### \[23\]/{p=0} p' dev.txt | cut -c1-260
```

```
real	0m11.753s
user	0m7.796s
sys	0m0.165s
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/linalg/_linalg.py", line 463, in solve
    r = gufunc(a, b, signature=signature)
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/linalg/_linalg.py", line 144, in _raise_linalgerror_singular
    raise LinAlgError("Singular matrix")
numpy.linalg.LinAlgError: Singular matrix
139:(0s)
207:(0s)
40:(2s)
12:(5s)
##### [4] ['file-list']
Files of the human archive by kind and listener (from the file names):
kind      AUD  MATCH  SENS  LAT
listener                       
TCH         1      6    12    6
TCV         1      6    12    6
TCU         1      6    13    6
TCI         1      6    12    6
[... 162 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "File\|cell" err.txt | head; cat > q.py <<'E'
import sys,io
s=open('dev.py').read().split('for i,c in')[0]; exec(s)
c=[''.join(x['source']) for x in nb['cells'] if x['cell_type']=='code']
import contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(c[0],g); exec(next(x for x in c if x.startswith('runs = lat')),g)
    f8=next(x for x in c if x.startswith('def fit(exp'))
    exec(f8.split('t0 = time.time()')[0],g)
for e in(1,2):
  for p in('centred','z'):
    for k,v in READINGS.items():
      try: r=fit(e,pta=p,**v); t=r['table'].loc['ax0']; print(e,p,k,round(t.value,3),round(t.t,1),round(r['corr'],4),round(r['loglik'],2),r['converged'],r['iterations'])
      except Exception as x: print(e,p,k,'FAIL',x)
E
v/bin/python q.py 2>&1 | tail -70
```

```
2:  File "/tmp/claude-1001/w/dev.py", line 16, in <module>
3:    t=time.time(); print(f'##### [{i}]',c['metadata'].get('tags')); exec(compile(s,f'cell{i}','exec'),g); print(f'({time.time()-t:.0f}s)',flush=True)
5:  File "cell11", line 29, in <module>
6:  File "cell11", line 10, in fit
9:  File "entries/ihlefeld-2019/laterality.py", line 194, in nlme
12:  File "entries/ihlefeld-2019/laterality.py", line 177, in lme
14:  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/linalg/_linalg.py", line 463, in solve
16:  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/linalg/_linalg.py", line 144, in _raise_linalgerror_singular
entries/ihlefeld-2019/laterality.py:157: RuntimeWarning: overflow encountered in exp
  s = 1 / (1 + np.exp(-(c["ax1"] * x + c["ax2"] * lev)))
1 centred ('outside', 'trials', 'dB SL', 'O3 a') 0.027 0.8 0.5905 355.43 True 12
1 centred ('outside', 'trials', 'dB SL', 'O3 b') 0.108 3.0 0.0609 378.06 True 5
1 centred ('outside', 'trials', 'dB SPL', 'O3 a') 0.066 1.8 0.3576 356.01 True 7
1 centred ('outside', 'trials', 'dB SPL', 'O3 b') 0.108 3.0 0.0342 378.35 True 4
1 centred ('outside', 'values', 'dB SL', 'O3 a') 0.026 0.8 0.5908 355.43 True 10
1 centred ('outside', 'values', 'dB SL', 'O3 b') 0.103 3.0 0.0609 378.06 True 4
1 centred ('outside', 'values', 'dB SPL', 'O3 a') 0.061 1.8 0.3609 355.91 True 5
1 centred ('outside', 'values', 'dB SPL', 'O3 b') 0.102 3.0 0.0342 378.35 True 4
1 centred ('printed', 'trials', 'dB SL', 'O3 a') -0.363 -11.8 0.9847 -85.56 True 16
1 centred ('printed', 'trials', 'dB SL', 'O3 b') 0.178 5.3 0.3521 -59.22 True 6
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p='edit_nb.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('''rescaled = {e: {(p, *k): fit(e, pta=p, **v) for p in ("centred", "z") for k, v in READINGS.items()} for e in (1, 2)}
''','''rescaled, failed = {1: {}, 2: {}}, []
for e, p, (k, v) in product((1, 2), ("centred", "z"), READINGS.items()):
    try:
        rescaled[e][(p, *k)] = fit(e, pta=p, **v)
    except np.linalg.LinAlgError:      # the estimates ran off to a singular system: no result
        failed.append((e, p, *k))
''')
rep('''fits''\')
rep(8,'for s in''','''fits''\')
rep(8,'for e in (1, 2):\\n    print(f"\\\\nExperiment {e}, main reading','print("fits that ended in a singular system (experiment, PTA, reading), left out below:", failed or "none")\\nfor e in (1, 2):\\n    print(f"\\\\nExperiment {e}, main reading')
rep(8,'for s in''')
rep('''print("Files of the human''','''names = sorted(names)
print("Files of the human''')
rep('''print("Matching files:", *[n.split("/")[-1] for n in names if "/MATCH-" in n], sep="\\\\n  ")''','''print("Matching files, by listener:")
for sid in sorted(data[1].SID.unique()):
    print(" ", sid, [n.split("/")[-1][10:-4] for n in names if f"/MATCH-{sid}-" in n])''')
open(p,'w').write(s)
E
cd  && python3 $TMPDIR/w/edit_nb.py && cd $TMPDIR/w && (time OPENBLAS_NUM_THREADS=1 v/bin/python dev.py > dev.txt 2>err.txt); tail -3 err.txt
awk '/^##### \[4\]/{p=1} /^##### \[6\]/{p=0} p' dev.txt | cut -c1-220; awk '/^##### \[11\]/{p=1} /^##### \[23\]/{p=0} p' dev.txt | cut -c1-260
```

```
77 86

real	0m10.913s
user	0m10.766s
sys	0m0.147s
    t=time.time(); print(f'##### [{i}]',c['metadata'].get('tags')); exec(compile(s,f'cell{i}','exec'),g); print(f'({time.time()-t:.0f}s)',flush=True)
                                                                                                                   ^^^^^^^^^^^^^^^^^^^
TypeError: unsupported format string passed to DataFrame.__format__
##### [4] ['file-list']
Files of the human archive by kind and listener (from the file names):
kind      AUD  LAT  MATCH  SENS
listener                       
TCH         1    6      6    12
TCI         1    6      6    12
TCK         1    6      6    13
TCU         1    6      6    13
TCV         1    6      6    12
TCW         1    6      6    13
TCX         1    8      6    13
TDI         1    6      6    14
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat err.txt | head -20; grep -n "lambda\|^  *for .* p in\|for n_points" edit_nb.py | head
```

```
entries/ihlefeld-2019/laterality.py:157: RuntimeWarning: overflow encountered in exp
  s = 1 / (1 + np.exp(-(c["ax1"] * x + c["ax2"] * lev)))
Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev.py", line 16, in <module>
    t=time.time(); print(f'##### [{i}]',c['metadata'].get('tags')); exec(compile(s,f'cell{i}','exec'),g); print(f'({time.time()-t:.0f}s)',flush=True)
                                                                                                                   ^^^^^^^^^^^^^^^^^^^
TypeError: unsupported format string passed to DataFrame.__format__
5:src=lambda i:''.join(C[i]['source'])
71:    by_pta(exp, coef, lambda r: abs(r.value - value) <= tol and abs(r.t - t) <= t_tol and r.p < 0.001, "meet all three")
157:by_pta(1, "ax0", lambda r: r.p >= 0.05, "have p >= 0.05")''')
160:by_pta(1, "ax2", lambda r: r.p >= 0.05, "have p >= 0.05")''')
187:for n_points in (4, 6):
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open('dev.py').read()
a,b=s.split('for i,c in',1)
s=a+'def _run():\n'+'\n'.join('    '+l for l in ('for i,c in'+b).splitlines())+'\n_run()\n'
s=s.replace("t0 = time.time()\n    GRID''')","t0 = time.time()\nGRID''')").replace("\n        return O[k]","\n    return O[k]").replace("\n    t0 = time.time()\nGRID","\nt0 = time.time()\nGRID")
open('dev.py','w').write(s)
p='edit_nb.py'; s=open(p).read()
s=s.replace("        rescaled[e][(p, *k)] = fit(e, pta=p, **v)\n","        with np.errstate(over=\"ignore\"):\n            rescaled[e][(p, *k)] = fit(e, pta=p, **v)\n")
s=s.replace('''With that model the
ten coefficients of Tables 1 and 2 are matched at the two decimals printed, and so are nine of the ten t values. The
tenth, αy1 of experiment 2, is 7.092 against a printed 7.10. This is''','''With that model 18 of the
20 coefficients and t values of Tables 1 and 2 are matched at the two decimals printed. The other two, in experiment 2, are off by less
than 0.01: αx0 is -0.594 against a printed -0.60, and the t of αy1 is 7.092 against 7.10. This is''')
open(p,'w').write(s)
E
cat dev.py; cd - >/dev/null; python3 $TMPDIR/w/edit_nb.py && cd $TMPDIR/w && (time OPENBLAS_NUM_THREADS=1 v/bin/python dev.py > dev.txt 2>err.txt); tail -3 err.txt
awk '/^##### \[17\]/{p=1} /^##### \[23\]/{p=0} p' dev.txt | cut -c1-260
```

```
import sys,json,io,contextlib,traceback,time
R='entries/ihlefeld-2019/'
sys.path.insert(0,R)
import matplotlib; matplotlib.use('Agg')
import numpy as np
nb=json.load(open(R+'reproduce_ihlefeld_2019.ipynb')); g=globals()
O=np.load('owl.npy')
def _run():
    for i,c in enumerate(nb['cells']):
        if c['cell_type']!='code': continue
        s=''.join(c['source'])
        if 'def owl(k, levels)' in s:
            s=s.replace('t0 = time.time()\nGRID','''def owl(k, levels):
    return O[k][...,[[10,20,30,40,50,60,70,90].index(l) for l in levels]], np.zeros((1,3,1,len(levels))), lat.owl_targets(published, levels)
t0 = time.time()
GRID''')
        t=time.time(); print(f'##### [{i}]',c['metadata'].get('tags')); exec(compile(s,f'cell{i}','exec'),g); print(f'({time.time()-t:.0f}s)',flush=True)
_run()
77 86

[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "PTA centred,\|PTA z,\|PTA raw,\|^#####\|(adopted)\|to the letter\|main reading (" dev.txt | cut -c1-330 | sed -n '14,80p'; awk "/claim:fig1c/{p=1} /'finding-model-code'/{p=0} p" dev.txt | cut -c1-330; grep -n "RMS difference between levels" dev.txt; grep -A6 "that file:" dev.txt
```

```
<persisted-output>
Output too large (34.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/89c56f62-6510-42fb-8611-97e77dadc101/tool-results/bag0zqd4g.txt

Preview (first 2KB):
329:##### [20] ['midline-simulation']
346:##### [23] ['claim:design-trial-count']
353:##### [26] ['training-ten-listeners', 'finding-failed-listeners']
370:##### [28] ['finding-matching-labels']
389:##### [30] ['claim:fig2c-exp1-medial-bias']
404:##### [33] ['claim:fig2d-exp2-medial-bias']
419:##### [36] ['claim:exp1-nlme-variance']
446:##### [39] ['claim:exp1-itd-slope']
469:-0.5 inside the product (adopted): 4 of 8 readings have value 2.45 +/- 0.05, t 46.15 +/- 4.6 and p < 0.001
470:Equation 1 to the letter: 0 of 8 readings have value 2.45 +/- 0.05, t 46.15 +/- 4.6 and p < 0.001
471:main reading ('outside', 'trials', 'dB SL', 'O3 a') -> True
472:PTA centred, O3 a: 2 of 7 readings meet all three; ax1 2.4455 to 3.4937, t 46.08 to 50.97, p 0 to 0
473:PTA centred, O3 b: 2 of 8 readings meet all three; ax1 2.4444 to 3.4934, t 46.07 to 50.98, p 0 to 0
474:PTA z, O3 a: 2 of 7 readings meet all three; ax1 2.4455 to 3.4937, t 46.08 to 50.97, p 0 to 0
475:PTA z, O3 b: 2 of 8 readings meet all three; ax1 2.4444 to 3.4934, t 46.07 to 50.98, p 0 to 0
477:##### [42] ['claim:exp1-intensity-laterality']
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '531,900p' dev.txt | grep "PTA centred,\|PTA z,\|PTA raw,\|^#####" | cut -c1-300; grep -A1 -n "that file:" dev.txt | cut -c1-300
```

```
PTA centred, O3 a: 0 of 7 readings meet all three; ay2 -0.0011 to 0.0123, t -0.09 to 0.20, p 0.85 to 0.97
PTA centred, O3 b: 0 of 8 readings meet all three; ay2 -0.0013 to 0.0039, t -0.16 to 0.76, p 0.44 to 0.87
PTA z, O3 a: 0 of 7 readings meet all three; ay2 -0.0061 to 0.0681, t -0.09 to 0.20, p 0.84 to 0.97
PTA z, O3 b: 0 of 8 readings meet all three; ay2 -0.0074 to 0.0217, t -0.16 to 0.76, p 0.44 to 0.87
##### [48] ['claim:exp1-no-intensity-slope']
PTA raw, readings with p >= 0.05: 16 of 16 ; smallest p 0.14 largest 0.52
PTA centred, O3 a: 7 of 7 readings have p >= 0.05; ax2 -0.0248 to 0.0202, t -0.97 to 1.46, p 0.14 to 0.51
PTA centred, O3 b: 8 of 8 readings have p >= 0.05; ax2 -0.0321 to 0.0202, t -0.95 to 1.46, p 0.14 to 0.52
PTA z, O3 a: 7 of 7 readings have p >= 0.05; ax2 -0.0248 to 0.0202, t -0.97 to 1.46, p 0.14 to 0.51
PTA z, O3 b: 8 of 8 readings have p >= 0.05; ax2 -0.0321 to 0.0202, t -0.95 to 1.46, p 0.14 to 0.52
##### [51] ['claim:exp1-no-response-bias']
PTA raw, readings with p >= 0.05: 0 of 16 ; smallest p 5.5e-08 largest 0.0043
PTA centred, O3 a: 4 of 7 readings have p >= 0.05; ax0 -0.3626 to 0.0658, t -11.76 to 1.85, p 9.6e-32 to 0.44
PTA centred, O3 b: 0 of 8 readings have p >= 0.05; ax0 0.1021 to 0.1780, t 3.00 to 5.39, p 7.4e-08 to 0.0027
PTA z, O3 a: 4 of 7 readings have p >= 0.05; ax0 -0.3626 to 0.0660, t -11.76 to 1.85, p 9.6e-32 to 0.44
PTA z, O3 b: 0 of 8 readings have p >= 0.05; ax0 0.1021 to 0.1780, t 3.00 to 5.39, p 7.4e-08 to 0.0027
##### [54] ['claim:exp2-nlme-variance']
##### [57] ['claim:exp2-response-bias']
PTA centred, O3 a: 1 of 8 readings meet all three; ax0 -1.5243 to -0.5653, t -53.28 to -20.55, p 0 to 3.9e-92
PTA centred, O3 b: 0 of 8 readings meet all three; ax0 0.0837 to 0.1745, t 2.73 to 4.96, p 7.2e-07 to 0.0064
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; awk "/claim:fig1c/{p=1} /claim:fig1d/{p=0} p" dev.txt | cut -c1-300 | head -135
```

```
##### [73] ['claim:fig1c-labelled-line-invariant']
Published levels (dB SPL) and R2 (Pena et al. 1996, Figure 5B), from the Matlab file: [20. 30. 40. 70.] [0.47 0.82 0.92 0.91]
100 repetitions at [10, 20, 30, 40, 50, 60, 70, 90] dB SPL in 0 s; target correlations [0.3   0.47  0.82  0.92  0.938 0.928 0.91  0.868]
Mean correlation reached:
                                        10   20   30   40   50   60   70   90
code (r = R2, least correlated token)  0.0  0.0  0.0  0.0  0.0  0.0  0.0  0.0
r = R2, closest token                  0.0  0.0  0.0  0.0  0.0  0.0  0.0  0.0
r = sqrt(R2), closest token            0.0  0.0  0.0  0.0  0.0  0.0  0.0  0.0
Smallest possible two-sided p of the trend test with 4 levels: 0.0833
Smallest possible two-sided p of the trend test with 6 levels: 0.0028

code (r = R2, least correlated token); levels of the Methods, 10 to 70 in 10 dB; reference 70
 level  RMS diff (us)  SE of RMS  RMS expected from sampling alone  p no shift  mean SEM of laterality  slope
    10          19.12       2.95                             17.25        0.16                   15.86   1.03
    20          15.32       2.82                             15.21        0.46                   13.62   1.03
    30           9.94       1.73                             10.31        0.61                    7.91   1.01
    40           6.00       1.51                              7.63        0.95                    4.79   1.02
    50           7.50       1.18                              6.95        0.19                    4.06   1.02
    60           8.40       1.23                              7.62        0.13                    4.80   1.03
    70           0.00       0.00                              7.67         NaN                    4.96   1.02
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; awk "/claim:fig1d/{p=1} /'finding-model-code'/{p=0} p" dev.txt | cut -c1-330; grep -n "RMS difference between levels" dev.txt
```

```
##### [78] ['claim:fig1d-rate-medial-bias']
Units: 81 ; intensity weights -1.54 to 5.93 ; azimuth weights -1.52 to 0.4
version  seed +                       levels  slope lowest  slope next  slope 80   rho       p  RMS 2nd highest  RMS highest  2 SEM  2 SEM   2 SD(RMS)  2 SD(RMS)    (1)   (2)   (3)  (3) variant, SEM criterion
methods       0 every simulated level (1 dB)         0.020       0.021     0.089 -0.80 7.3e-19             1.83         1.86   4.34    4.33       1.15        1.18  True  True False              True partially
methods       0                  10 dB steps         0.020       0.019     0.089 -0.74   0.046             1.63         2.07   4.33    4.33       1.16        1.06  True  True False              True partially
methods       0    the code's 10, 30, 50, 70         0.019       0.094     0.089 -0.40    0.75             1.83         2.07   4.35    4.33       1.19        1.06 False False False              True       not
methods    1000 every simulated level (1 dB)         0.013       0.012     0.069 -0.67 9.9e-12             2.25         2.46   4.46    4.47       1.26        1.26  True  True False              True partially
methods    1000                  10 dB steps         0.013       0.012     0.069 -0.55    0.17             2.26         2.20   4.43    4.45       1.13        1.13  True False False              True       not
methods    1000    the code's 10, 30, 50, 70         0.012       0.068     0.069 -0.20    0.92             2.17         2.20   4.45    4.45       1.17        1.13  True False False              True       not
methods    2000 every simulated level (1 dB)         0.008       0.007     0.075 -0.74 5.7e-15             2.00         1.86   4.54    4.56       1.03        1.14  True  True False              True partially
methods    2000                  10 dB steps         0.008       0.007     0.075 -0.62    0.11             1.92         1.85   4.53    4.55       1.08        1.05  True False False              True       not

[... 74 more lines not kept]
```

**Agent**

All the numbers are in. Now I'll write the conclusions to match them, tidy two outputs, and start the clean run.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import json
p='edit_nb.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('''                       ("z", {k[1:]: f for k, f in rescaled[e].items() if k[0] == "z"}), ("-", variants[e])):''','''                       ("-", variants[e])):      # z-scored PTA gives the fits of centred PTA''')
rep('''not (pta == "-" and k.startswith("PTA c") or pta == "-" and k.startswith("PTA z")):''','''k not in ("PTA centred", "PTA z-scored"):''')
rep('''{e: (round(g.min(), 3), round(g.max(), 3)) for e, g in stab.groupby("exp")["ax0 + mean bx"]})''','''{e: (round(float(g.min()), 3), round(float(g.max()), 3)) for e, g in stab.groupby("exp")["ax0 + mean bx"]})
print("Models with |corr(by, bx)| above 0.95:"); print(stab[stab["corr(by, bx)"].abs() > 0.95].groupby("exp").ax0.agg(["size", "min", "max"]).round(3).to_string())
print("Gain in logLik from a fixed asymptote (main reading, O3 b minus O3 a):", {e: round(fits[e][MAIN[:3] + ("O3 b",)]["loglik"] - fits[e][MAIN]["loglik"], 1) for e in (1, 2)})''')
rep('else (0.0, 0.0, 0.0))])','else (np.nan,) * 3)])')
open(p,'w').write(s)
t={}
t['sim']='''In every model, αx0 plus the mean random midline is the same positive midline: 0.10 to 0.18 in experiment 1 and 0.08 to
0.17 in experiment 2. αx0 alone runs from -0.36 to 0.18 and from -1.52 to 0.18. The negative values come only from models without a
fixed asymptote in which the two random effects correlate at 0.98 or more. Other starting values lead to the same fits, so this is not a failure
to converge. A fixed asymptote improves the log-likelihood by 17 and 23.

In simulated experiments whose true midline is known, the model with a fixed asymptote always recovers it. With centred PTA, αx0 is off by more than 0.2 in
85% of them, and it is negative with p < 0.001 although the true midline is positive in 49%. With PTA × intensity these are 70% and 37%.
Equation 1 with raw PTA is off in 2%, and then wildly, because raw PTA partly stands in for the fixed asymptote. The printed -0.60 is
therefore best read as an artefact of the model, not as a leftward bias of 142 us.
'''
t['68']='''**Result: reproduced, on a weak test.** With the Methods' levels, the first way of matching the correlations and 70 dB as the reference, the RMS
difference has no significant trend with level (reading a: Spearman -0.77, exact p = 0.10). Its value at 10 dB (19.1 us) is within two standard errors of that at
20 dB (15.3 us; reading b). The SEM of the predicted laterality is three times larger at 10 dB than at 70 dB (15.9 against 5.0 us).

Reading (a) is not a stable result on these levels. It fails (p < 0.05) for one of the three ways of matching under the claim's seed (rho -0.94, p = 0.017), and in 6 of
the 15 runs over five seeds. The criterion is still met in 14 of the 15, because reading (b) holds in those 14 with the SE of the RMS difference, and in all 15 with the SEM of
laterality. Under the first way of matching it is met with all five seeds. On the code's levels only four points remain, so p cannot be below
0.083 and reading (a) cannot fail there. That agreement says nothing. On those levels reading (b) mostly fails with the SE of the RMS difference.

The RMS difference does get larger at low levels, about twofold from the highest levels to 10 dB. The better evidence for equal means is
that this is the size sampling noise gives: 19.1 us against 17.2 expected at 10 dB, and 9.9 against 10.3 at 30 dB. The test for a shift of the
mean curve finds none at any level in the first way of matching (smallest p 0.13; 0.08 over five seeds), and the slope of the mean curve stays at
1.01 to 1.03. One of the 18 tests of the claim's seed on the Methods' levels has p < 0.05 (0.03, at 60 dB, third way of matching).
'''
t['72']='''**Result: partially reproduced.** Parts (1) and (2) hold and part (3) does not. With the Methods' parameters and the claim's seed, the slope of
predicted angle against ITD is 0.020 and 0.021 deg/us at the two lowest intensities and 0.089 at 80 dB SPL. The RMS difference from 80 dB
falls with intensity (Spearman -0.80, p = 7e-19 over the 1 dB steps the code simulates; these are many levels that are not independent, so
the p-value overstates the evidence). At the two highest intensities the RMS difference is 1.83 and 1.86 deg, more than two bootstrap standard
errors (1.15 and 1.18). The outcome is the same with the code's parameters and under all five seeds.

**Part (3) fails because of noise, not because the prediction depends on level.** The code draws spontaneous rates anew at each level.
Two such draws at the same 80 dB differ by 1.83 deg on average (95% range 1.62 to 2.10), the same as the difference between levels. With one draw used at all levels the RMS
difference is 0.00 from 60 dB up in every run, while at 10 dB it stays at 11 to 16 deg. So the simulation supports the paper's statement that the
prediction is invariant at high intensities, but the criterion as written is not met. With the more lenient SEM of the curve (two SEM are 4.3 deg) part (3) would hold in every run.

This rests on an **assumption**, as the paper does not say which intensities it compares. With 10 dB steps part (2) fails in three of five seeds with the
Methods' parameters and in one of five with the code's, as the RMS is flat from 30 or 40 dB up. With only the code's four plotted levels it cannot hold (the smallest
possible p is 0.083), and part (1) then fails in some seeds, as the slope at 30 dB is already about that at 80 dB.
'''
R=[]
R.append((39,"not significant either (p = 0.85).","not significant either (p of 0.84 or more in all 14 fits with PTA centred or z-scored and no fixed asymptote)."))
R.append((45,"SE 0.036, t = 2.86, p = 0.004) and in all 16 readings.","SE 0.036, t = 2.86, p = 0.004) and in all 16 readings with PTA as Equation 1 has it."))
R.append((45,"asymptote, the same model gives 0.108, t = 3.04 (cell `finding-intercept`).","""asymptote, the same model gives 0.108, t = 3.04 (cell `finding-intercept`).

**The result is split by the scaling of PTA**, which the paper does not state. With PTA centred or z-scored and no fixed asymptote, αx0 is not
significant in the four readings with the -0.5 inside the product (0.026 to 0.066, p 0.06 to 0.44), and is -0.35 to -0.36 with t near -11 in the three printed-form readings
that could be fitted. With a fixed asymptote it is significant in all 8, whatever the scaling. Raw PTA is kept, as an **assumption**: the paper names only ITD and
intensity as scaled. The simulation above also shows that αx0 with centred PTA does not measure the midline. The
midline of the fitted curves is the same 0.10 to 0.18 in every model."""))
R.append((51,"asymptote, αx0 is 0.091 (cell `finding-intercept`).","asymptote, αx0 is 0.091 (cell `finding-intercept`)."))
R.append((51,"mean\nresponse at 0 us is -0.085), so the paper's words fit the data, but not its number or sign.","""mean
response at 0 us is -0.085), so the paper's words fit the data, but not its number or sign.

**One variant does meet both tolerances.** With PTA centred or z-scored, intensity in dB SPL, the SD over trials and the -0.5 inside the product,
αx0 is -0.586, t = -20.6. The other seven combinations without a fixed asymptote give -0.57 to -1.52, and all eight with one give 0.08 to 0.17. The claims file takes
unscaled PTA as the reading and centred PTA as a variant, and the paper names only ITD and intensity as scaled, so this does not count as a
reading that matches. That choice is an **assumption**. The match is also not evidence of a bias: in the simulated data above, whose true midline is slightly
positive, centred PTA gives a significantly negative αx0 in about half of the experiments."""))
R.append((63,"with p of 0.033\nat the lowest.","with p of 0.033\nat the lowest. With PTA centred or z-scored and no fixed asymptote it is not significant either (p of 0.49 or more)."))
R.append((57,"p of 0.31 or more, no effect.","p of 0.31 or more, so the finding depends on\nthe form of the model."))
R.append((76,"| fig1c-labelled-line-invariant | reproduced |","| fig1c-labelled-line-invariant | reproduced (weak test) |"))
R.append((76,"| fig1d-rate-medial-bias | reproduced (on an assumption) |","| fig1d-rate-medial-bias | partially reproduced (on an assumption) |"))
R.append((76,"| exp1-no-response-bias | not reproduced |","| exp1-no-response-bias | not reproduced (on an assumption) |"))
R.append((76,"| exp2-response-bias | not reproduced |","| exp2-response-bias | not reproduced (on an assumption) |"))
R.append((76,"printed numbers can be recovered from the deposited data, but with a model other than Equation 1.","""printed numbers can be recovered from the deposited data, but with a model other than Equation 1. The rate model of Figure 1D shows the
bias to the midline at low intensity. It misses the criterion's test of invariance at high intensity only by the noise of its spontaneous rates.

All claims about the size of a coefficient depend on the place of the -0.5: with Equation 1 to the letter none of the paper's values is matched."""))
R.append((76,"- Tables 1 and 2 come from a PTA × intensity model that is commented out in the script;","- Tables 1 and 2 very likely come from a PTA × intensity model, commented out in the script, with a fixed αx0 added;"))
R.append((76,"is a product of modelling the asymptote as a zero-mean random effect correlated with the midline.","is an artefact of modelling the asymptote as a zero-mean random effect that can correlate with the midline. Simulated data show the same."))
t['reps']=R
json.dump(t,open('text.json','w'))
E
cd  python3 $TMPDIR/w/edit_nb.py && sed -i 's/runtime_minutes: 6/runtime_minutes: 8/' entries/ihlefeld-2019/entry.yaml && date -u && (python tools/entry.py all entries/ihlefeld-2019 2>&1 | tail -15); date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/edit_nb.py", line 270, in <module>
    for i,a,b in t['reps']: rep(i,a,b)
                            ~~~^^^^^^^
  File "/tmp/claude-1001/w/edit_nb.py", line 8, in rep
    s=src(i); assert s.count(a)==1,(i,s.count(a),a); put(i,s.replace(a,b))
                     ^^^^^^^^^^^^^
AssertionError: (39, 0, 'not significant either (p = 0.85).')
Mon Dec 28 09:28:35 UTC 2026
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,os,subprocess,re
W=os.environ['TMPDIR']+'/w/'
t=json.load(open(W+'text.json'))
nb=json.loads(subprocess.check_output(['git','show','HEAD:entries/ihlefeld-2019/reproduce_ihlefeld_2019.ipynb']))
out=[]
for i,a,b in t['reps']:
    s=''.join(nb['cells'][i]['source'])
    if s.count(a)!=1:
        # whitespace-tolerant match
        m=list(re.finditer(r'\s+'.join(map(re.escape,a.split())),s))
        print(i,len(m),repr(a[:50])); assert len(m)==1
        a=m[0].group(0)
    out.append([i,a,b])
t['reps']=[r for r in out if r[1]!=r[2]]; json.dump(t,open(W+'text.json','w'))
E
python3 $TMPDIR/w/edit_nb.py && git diff -U0 -- entries/ihlefeld-2019/reproduce_ihlefeld_2019.ipynb | grep -c '^+'; date -u; python tools/entry.py all entries/ihlefeld-2019 2>&1 | tail -15; date -u
```

```
39 1 'not significant either (p = 0.85).'
77 86
351
Mon Dec 28 09:28:40 UTC 2026
Installed kernelspec registry-ihlefeld-2019 in executed/ihlefeld-2019/.venv/share/jupyter/kernels/registry-ihlefeld-2019
0 error(s)
pass  reproduce_ihlefeld_2019.ipynb  (356 s)
Mon Dec 28 09:34:48 UTC 2026
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/x.py <<'E'
import json,sys
n=json.load(open('executed/ihlefeld-2019/reproduce_ihlefeld_2019.ipynb'))
for i,c in enumerate(n['cells']):
    for o in c.get('outputs',[]):
        if o.get('name')=='stderr' or o['output_type']=='error': print('STDERR',i,''.join(o.get('text',''))[:300])
def out(tag): 
    return '\n'.join(''.join(o.get('text',[])) for c in n['cells'] if tag in c['metadata'].get('tags',[]) for o in c['outputs'])
print(out('midline-by-reading')[-1900:]); print(out('midline-simulation')[:1500])
f=out('claim:fig1c-labelled-line-invariant'); print(f[:900]); i=f.find('Five seeds'); print(f[i:i+30]); print(f[-1100:])
print(out('claim:exp1-no-response-bias')[-3000:])
print(out('claim:fig1d-rate-medial-bias')[-3200:-2200])
print(''.join(n['cells'][-2]['outputs'][0]['text']))
E
python3 $TMPDIR/w/x.py; for c in 45 63 76; do :; done; grep -n "0.27\|p no" /dev/null
```

```
ntred -1.524 -53.064         0.999    1.699          0.174 -342.495
   2 printed, trials, dB SPL, O3 b centred  0.174   4.959         0.576    0.000          0.174 -309.574
   2  printed, values, dB SL, O3 a centred -1.410 -47.613         0.998    1.576          0.166 -351.993
   2  printed, values, dB SL, O3 b centred  0.166   4.921         0.480    0.000          0.166 -317.652
   2 printed, values, dB SPL, O3 a centred -1.460 -53.282         0.999    1.625          0.165 -342.531
   2 printed, values, dB SPL, O3 b centred  0.166   4.937         0.576   -0.000          0.166 -309.574
   2      PTA x intensity, raw PTA       - -0.594 -19.278         0.991    0.685          0.091   48.573
   2   PTA x intensity, normalized       - -0.594 -19.278         0.991    0.685          0.091   48.573

ax0 + mean bx, range over all models by experiment: {1: (0.102, 0.178), 2: (0.084, 0.174)}
Models with |corr(by, bx)| above 0.95:
     size    min    max
exp                    
1       3 -0.363 -0.346
2      10 -1.524 -0.565
Gain in logLik from a fixed asymptote (main reading, O3 b minus O3 a): {1: np.float64(16.9), 2: np.float64(23.3)}

Other starting values of ax0 (-1, -0.6, -0.3, 0.3, 0.6) against the fit from 0:

  experiment 1, main reading: ax0 0.1018, logLik 361.117; largest change of ax0 4.2e-06, of logLik 1.9e-07
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,os
W=os.environ['TMPDIR']+'/w/'
t=json.load(open(W+'text.json'))
def r(a,b):
    n=0
    for x in t['reps']:
        if a in x[2]: x[2]=x[2].replace(a,b); n+=1
    assert n==1,(n,a)
r("and is -0.35 to -0.36 with t near -11 in the three","and is -0.35 to -0.36 (t -11.4 to -11.8) in the three")
r("All claims about the size of a coefficient depend on the place of the -0.5: with Equation 1 to the letter none of the paper's values is matched.","The claims with a tolerance on a coefficient that are reproduced depend on the place of the -0.5: with Equation 1 to the letter none of them is.")
t['reps'].append([45,"(0.056, t = 1.57, p = 0.12)","(0.056, t = 1.58, p = 0.11)"])
json.dump(t,open(W+'text.json','w'))
p=W+'edit_nb.py'; s=open(p).read()
a="simulated data return the values they were made with"; assert s.count(a)==1
s=s.replace(a,"simulated data return the midline they were made with"); open(p,'w').write(s)
E
python3 $TMPDIR/w/edit_nb.py
cat > $TMPDIR/w/rec.py <<'E'
import yaml,subprocess
P='attempts/ihlefeld-2019-01.yaml'
raw=subprocess.check_output(['git','show','HEAD:'+P]).decode()
R=yaml.safe_load(raw)
dump=lambda d: yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100)
print('roundtrip identical:',dump(R)==raw)
O={o['claim']:o for o in R['outcomes']}
def rep(c,a,b,k='notes'):
    assert O[c][k].count(a)==1,(c,a); O[c][k]=O[c][k].replace(a,b)
def key(c,k,v,after='output'):
    o=O[c]; items=[(q,x) for q,x in o.items() if q!=k]; o.clear()
    for q,x in items:
        o[q]=x
        if q==after: o[k]=v
# fig1c
o=O['fig1c-labelled-line-invariant']
o['notes']=("A weak test. With the Methods' levels (10 to 70 dB SPL, in 10 dB steps) and 70 dB as reference, the RMS difference has no significant trend with level "
"(Spearman -0.77, exact p = 0.10), its value at 10 dB (19.1 us) is within two standard errors of that at 20 dB (15.3 us), and the SEM of predicted laterality is 15.9 us at 10 dB against 5.0 us at 70 dB. "
"Reading (a) is not stable. It fails for one of the three ways of matching the published correlations under the claim's seed (p = 0.017) and in 6 of 15 runs over the five seeds (rho -1.00 to -0.66). "
"The criterion is still met in 14 of the 15, through reading (b) with the SE of the RMS difference, and in all 15 with the SEM of laterality. In the first way of matching it is met with every seed. "
"The RMS difference at 10 dB is 18.7 to 21.9 us over the seeds in that way of matching. On the code's levels (10, 30, 50, 70, 90 dB) only four points remain, p cannot be below 0.083, and reading (a) cannot fail. "
"The better evidence for equal means is that the RMS difference is about what sampling 100 repetitions gives with no shift of the mean (17.2 us at 10 dB, 10.3 at 30 dB where 9.9 is found), "
"that a randomization test finds no shift at any level in the first way of matching (p of 0.13 or more; 0.08 or more over the seeds), and that the slope of the mean curve is 1.01 to 1.03.")
o['deviations'][1]=("The levels are those of the Methods, \"sound intensities spanning the range from 10 to 70 dB SPL\" (Models, paragraph 2). The Methods give no step, and 10 dB is used, the step of the published levels in the Matlab file. "
"The reference is 70 dB, the highest. The code's levels are a variant, with 70 or 90 dB as reference; the legend's 80 dB is simulated in neither.")
o['deviations'][2]=o['deviations'][2].replace("Three readings are run and agree.","Three readings are run. All meet the criterion under the claim's seed, one of them through reading (b) only.")
# fig1d
o=O['fig1d-rate-medial-bias']; o['outcome']='partially_reproduced'
o['notes']=("Parts (1) and (2) hold and part (3) does not. With the Methods' parameters, the slope of predicted angle against ITD is 0.020 and 0.021 deg/us at the two lowest intensities and 0.089 at 80 dB SPL. "
"The RMS difference from 80 dB falls with intensity (Spearman -0.80, p = 7e-19 over 1 dB steps, which are not independent; -0.82 to -0.67 over the five seeds). "
"At the two highest intensities it is 1.83 and 1.86 deg, above two bootstrap standard errors of the RMS difference (1.15 and 1.18). The code's parameters and all five seeds give the same outcome. "
"Part (3) fails because of noise. The code draws spontaneous rates anew at each level, and two such draws at the same 80 dB differ by 1.83 deg on average (95% range 1.62 to 2.10). "
"With one draw used at all levels, the RMS difference is 0.00 from 60 dB up in every run and still 11 to 16 deg at 10 dB, so the model itself is invariant at high intensities, as the paper says. "
"With the SEM of the curve in place of the SE of the RMS difference (two SEM are 4.3 deg), part (3) holds in every run. "
"With 10 dB steps part (2) fails in three of five seeds with the Methods' parameters and one of five with the code's. With only the four levels the code plots it cannot hold, and part (1) fails in some seeds. "
"Question for the paper's authors: which intensities and which standard error do Figure 1D and its inset show?")
o['deviations'][1]=("The bootstrap standard error of part (3) is the SD of the RMS difference over 100 bootstrap samples of the 81 units. The deposited code computes no RMS difference, so it does not settle this. The SEM of the curve over the 100 units drawn, which the figure shows as ribbons, is a variant.")
# finding wording on R comparison is kept
for c in O.values():
    c['deviations']=[d.replace("While preparing, it gave the same estimates as nlme 3.1.170 to about three digits; that comparison is not in the notebook.",
     "R is not run in the notebook. The support shown there is that the paper's tables, made with R, are recovered closely with the PTA times intensity model.") for d in c.get('deviations',[])] or c.get('deviations')
    if c['deviations'] is None: del c['deviations']
pta=("Assumption. The paper does not say whether PTA is scaled. It is used unscaled, as in the claims file (O1), because the text names only \"ITD and sound intensity parameters\" as scaled. Centred and z-scored PTA are run with all 16 readings and counted apart.")
for c in ('exp1-no-response-bias','exp2-response-bias'):
    key(c,'assumed',True,after='measured'); O[c]['deviations'].insert(1,pta)
rep('exp1-audibility',"and with PTA centred p = 0.85.","and with PTA centred or z-scored and no fixed asymptote p is 0.84 or more.")
rep('exp2-audibility',"(p 0.033 to 0.76).","(p 0.033 to 0.76), and with PTA centred or z-scored and no fixed asymptote p is 0.49 or more.")
rep('exp1-no-response-bias',"(0.056, t = 1.57, p = 0.12)","(0.056, t = 1.58, p = 0.11)")
rep('exp1-no-response-bias',"and p is below 0.005 in all 16 readings.","and p is below 0.005 in all 16 readings with PTA unscaled.")
rep('exp1-no-response-bias',"With PTA centred in Equation 1 it is 0.027, p = 0.44, for the same reason.",
"The result is split by the scaling of PTA. With PTA centred or z-scored and no fixed asymptote, αx0 is not significant in the four readings with the -0.5 inside the product (0.026 to 0.066, p 0.06 to 0.44; 0.027, p = 0.44 in the main one), and is about -0.35 (t below -11) in the three fits of the printed form that could be made. With a fixed asymptote it is significant in all 8. "
"αx0 does not measure the midline in the centred fits: αx0 plus the mean random midline is 0.10 to 0.18 in every model, and in simulated data αx0 with centred PTA is off by more than 0.2 in 85% of 100 experiments.")
rep('exp2-response-bias',"and it is positive in all 16 readings.","and it is positive in all 16 readings with PTA unscaled.")
rep('exp2-response-bias',"Question for the paper's",
"One variant meets both tolerances: PTA centred or z-scored, intensity in dB SPL, no fixed asymptote (-0.586, t = -20.6). The other combinations without a fixed asymptote give -0.57 to -1.52, those with one 0.08 to 0.17. It is not counted, as the claims file makes centred PTA a variant. "
"Nor is it evidence of a leftward midline: in 100 simulated experiments (20 under each of five seeds) with a slightly positive true midline, αx0 is negative with p < 0.001 in 49% with centred PTA and in 37% with PTA times intensity, and never with a fixed asymptote. Question for the paper's")
F=R['findings']
F[2]['statement']=F[2]['statement'].rstrip('.')+". The name inside is that of the file's DataFile field too. The time and threshold fit TCW's run three minutes later, so a mistyped name is likelier than another listener."
F[6]['statement']=("Tables 1 and 2 do not match Equation 1. With a model that has PTA times intensity, normalized hearing levels and a fixed αx0, 18 of their 20 coefficients and t values are matched at the printed decimals and the other two are off by less than 0.01. "
"The interaction is commented out in the deposited script, and no model there has a fixed αx0, so this exact model was put together here. The αy2 of the tables is then an interaction, not the contribution of PTA the text describes.")
F[7]['statement']=F[7]['statement'].replace("comes from modelling","is best read as an artefact of modelling")+" In simulated data with a known positive midline, the same model often gives a strongly negative αx0."
F[10]['statement']=F[10]['statement'].replace("using normalized hearing levels? Is","using normalized hearing levels and a fixed αx0? Was PTA scaled? Is")
def v(c,agrees,outcome,reason,response): return dict(claim=c,agrees=agrees,outcome=outcome,reason=reason,response=response)
form="(Problem 4) Placing the -0.5 inside the product is the author's assumption, not the printed equation. It is stated and reasonable; under the printed form, every coefficient claim with a tolerance on its value fails."
scal="(Problem 5) PTA scaling is part of O1, but centred and z-scored PTA are run only with the main reading and are left out of the \"x of 16\" counts."
runs="Centred and z-scored PTA are now run with all 16 readings and counted apart, by whether there is a fixed asymptote. "
keep="Outcome kept. The assumption was already marked, and the printed form is still shown. "+runs+"They do not change the outcome."
res=[
v('fig1c-labelled-line-invariant',True,'reproduced',"Reproduced (weak test). Reading (a) holds at the claims file's reference of 70 dB: rho -0.77, p = 0.103 over 10 to 70 dB with the code's token rule. SEM at 10 dB exceeds the reference (15.9 vs 5.0 us). (Problem 3) The \"no trend\" test has little power: with the code's levels only four points remain, so the smallest possible two-sided p is 0.083 and reading (a) cannot fail there, including in the five-seed table. With six points, one matching rule does fail (rho -0.94, p = 0.017). The better evidence for equal means is that the RMS difference tracks the RMS expected from sampling (19.1 against 17.3) and that slopes stay at 1.01 to 1.03. Reading (b) also depends on the choice of standard error.",
"The Methods' levels (10 to 70 dB) are now the main ones and the code's a variant, and the five seeds are run on both. This shows that reading (a) fails in 6 of 15 runs on the Methods' levels, while the criterion is met in 14 of 15 through reading (b). A randomization test for a shift of the mean curve and the smallest possible p are printed. The conclusion calls the test weak and rests the case for equal means on the noise comparison."),
v('fig1d-rate-medial-bias',False,'partially_reproduced',"(1) and (2) hold for every seed over all simulated levels. (3) fails in all 30 rows with the bootstrap SE of the RMS difference (about 2 deg against 2 SE of about 1.1). It passes only with the SEM of the curve. (Problem 2) The SEM of the curve includes between-unit spread common to both levels, so it is lenient for a difference between levels; the criterion's \"two bootstrap standard errors\" of the RMS difference fits the notebook's \"variant\" better. The failure does not show real level dependence: every unit is saturated by 40 dB, so the remaining 1.5 to 3 deg is the random spontaneous rate. A noise-only expected RMS is missing. (Problem 8) For the 10 dB grid, part (2) fails for some seeds, and the very small p values over 1 dB steps come from many non-independent levels.",
"Outcome changed from reproduced to partially_reproduced. The bootstrap SE of the RMS difference is now the standard error of part (3) and the SEM of the curve the variant. The noise floor (two draws of the spontaneous rates at 80 dB) and a run with one draw at all levels are added, and confirm that the remaining difference is noise. The conclusion gives the counts of seeds for the 10 dB grid and says that the 1 dB levels are not independent."),
v('training-criterion',True,'blocked',"Blocked (data_missing). All 10 deposited listeners have r >= 0.9 under every reading. There are no matching files for the two failed listeners. (Problem 9) One sensation file named TCW has the ID \"TCY\" inside, printed without explanation. It could be a mislabel or an eleventh listener, but it holds no matching data either way.",
"The files are now listed by kind and listener, and every matching file by its time. The TCY file is explained: its stored file name also says TCY, and it was made about three minutes before a TCW run that uses the same threshold, so a mistyped name is likelier."),
v('design-trial-count',True,'reproduced',"10 listeners, 1100 trials each, 20 per cell, in both experiments. df is 10986 under O3 a and 10985 under O3 b.","No change."),
v('fig2c-exp1-medial-bias',True,'reproduced',"Score rises with ITD at every level. Folded score rises from 0.446 to 0.503, Spearman 1, for raw means and fits and for both ITD sets.","No change."),
v('exp1-nlme-variance',True,'reproduced',"80.58% over trials against 80.6%.","No change."),
v('exp1-itd-slope',True,'reproduced',"2.446, t 46.08. "+form,keep),
v('exp1-intensity-laterality',True,'reproduced',"0.0458, t 7.58, p = 3.7e-14. "+form,keep),
v('exp1-audibility',True,'not_reproduced',"Equation 1 gives 0.116, t 4.60; 0 of 16 readings pass. With a fixed asymptote or centred PTA the effect is not significant (p = 0.63 and 0.85). Only the PTA x intensity model gives the printed values. The printed numbers do come out of the deposited data, from a model the paper does not describe, so any conclusion should state both facts. (Problem 6) The PTA x intensity model is assembled by the author from commented-out code plus an added fixed αx0, and \"matched to rounding\" is slightly overstated.",
runs+"None meets the criterion. The script's model lines are printed, the text says that the fixed αx0 was added here, and \"to rounding\" is replaced by a printed comparison, which finds 18 of 20 values equal at the printed decimals (αx0 of experiment 2 also misses, by 0.006). The conclusion states both facts."),
v('exp1-no-intensity-slope',True,'reproduced',"0.018, t 1.46, p = 0.14; p >= 0.05 in 16 of 16 readings.",runs+"p is above 0.05 in all of them."),
v('exp1-no-response-bias',True,'not_reproduced',"Not reproduced (split). p <= 0.0043 in all 16 readings, main 0.102, t 2.86. Centred or z-scored PTA, which O1 names as variants, gives p = 0.44. PTA x intensity gives p = 0.11. "+scal+" The \"0 of 16\" line therefore hides the split. (Problem 1) αx0 is not a stable measure of bias in models without a fixed asymptote.",
"Outcome kept, and now marked as resting on an assumption (PTA unscaled). "+runs+"The conclusion states the split. The correlation of the random effects and the midline are printed for every reading, with other starting values and a simulation, which show that αx0 with centred PTA does not measure the midline."),
v('fig2d-exp2-medial-bias',True,'reproduced',"Folded score rises from 0.460 to 0.515, Spearman 1, under all readings. The lowest ITD Spearman is 0.991.","No change."),
v('exp2-nlme-variance',True,'reproduced',"80.37% against 80.4%.","No change."),
v('exp2-response-bias',True,'not_reproduced',"Equation 1 gives +0.084, the opposite sign; 0 of 16 readings pass. Centred PTA gives -0.667, t -21.8, outside both tolerances. PTA x intensity gives -0.594, t -19.28. (Problem 1) αx0 is not a stable measure of bias in models without a fixed asymptote: when the correlation of βy0 with βx0 nears 1, αx0 shifts and the mean of βx0 compensates. In data simulated with a true αx0 of +0.1, the centred-PTA fit gave values down to -0.66 with t = -21, in 5 of 6 simulated sets. The printed -0.60 is therefore best read as a model artefact, not a leftward bias of 142 us. The positive midpoint does itself mean slightly leftward responses at 0 us (mean -0.085). "+scal,
"Outcome kept, and now marked as resting on an assumption (PTA unscaled). "+runs+"This shows something the verifier could not see: centred PTA with intensity in dB SPL gives -0.586, t = -20.6, inside both tolerances. It is stated in the conclusion and not counted, as the claims file makes centred PTA a variant. A simulation of 100 experiments, the random-effect correlations of every reading and fits from other starting values are added and support the verifier's reading of -0.60 as an artefact."),
v('exp2-itd-slope',True,'reproduced',"2.567, t 46.22. "+form,keep),
v('exp2-intensity-slope',True,'reproduced',"Reproduced (form-dependent). 0.065, t 5.00, p = 5.9e-07. With Equation 1 to the letter, p = 0.31 to 0.33. "+form,keep+" The conclusion says that the finding depends on the form of the model."),
v('exp2-intensity-laterality',True,'reproduced',"0.0433, t 7.09. "+form,keep),
v('exp2-audibility',True,'not_reproduced',"Equation 1 gives 0.117, t 4.65; 0 of 16 readings pass. It is not significant with centred PTA (p = 0.56). PTA x intensity gives 0.0056, t 3.30.",runs+"None meets the criterion."),
]
assert [r['claim'] for r in res]==list(O)
R['verifications']=[dict(date='2026-12-28',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
reviewed=("The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper's full text. The verifier tested nlme on synthetic data and checked the file list with the Dryad API. It had no attempt record and gave its own outcomes; agrees says whether they equal those of the first version. "
"Its report is transcripts/ihlefeld-2019/verifier-1-report.md. It found no place where the claims file misreads the paper. Of what it could not check, the R and Matlab code, the file list, the noise floor, the random-effect correlations and fits from several starting values are now in the notebook. A table from R's nlme is not, as the entry's environment has no R (problem 7), and Equation 1 is not in the supplied text."),results=res)]
open(P,'w').write(dump(R))
E
v=$TMPDIR/w/v; uv pip install -q --python $v/bin/python pyyaml; $v/bin/python $TMPDIR/w/rec.py; git diff --stat; date -u
```

```
77 86
roundtrip identical: True
 attempts/ihlefeld-2019-01.yaml                     | 399 ++++++++---
 entries/ihlefeld-2019/laterality.py                |  50 +-
 .../ihlefeld-2019/reproduce_ihlefeld_2019.ipynb    | 424 +++++++++--
 tools/api_schemas/common.schema.json               |   6 +-
 tools/backfill_summaries.py                        |   2 +-
 tools/build_site.py                                | 792 ++++++++++++++-------
 tools/site_assets/app.css                          |  47 +-
 tools/site_assets/list.js                          |  31 +-
 8 files changed, 1302 insertions(+), 449 deletions(-)
Mon Dec 28 09:36:00 UTC 2026
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='entries/ihlefeld-2019/README.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("(Figure 1C) | Reproduced |","(Figure 1C) | Reproduced, on a weak test |")
r("(Figure 1D) | Reproduced, on an assumption |","(Figure 1D) | Partially reproduced, on an assumption |")
r("a leftward one (-0.60) in experiment 2 | Not reproduced |","a leftward one (-0.60) in experiment 2 | Not reproduced, on an assumption |")
r("""The numbers of Tables 1 and 2 that Equation 1 does not give come back with another model, which is
commented out in the deposited R script and has the pure tone threshold multiplied by intensity.
""","""The numbers of Tables 1 and 2 that Equation 1 does not give come back with another model. It has the pure tone
threshold multiplied by intensity, as in a model commented out in the deposited R script, and a fixed intercept, which
was added here. The intercept of -0.60 is best read as an artefact of that model: simulated data with a known midline show the same.

The rate model of Figure 1D shows the bias to the midline at low intensity. It misses the test of invariance at high
intensity because its spontaneous rates are drawn anew at each level: that noise alone gives the difference found.
""")
r("It takes about six minutes, most of it the\n  labelled-line simulation","It takes about six minutes, most of it the\n  labelled-line simulation") if "It takes about six minutes, most of it the\n  labelled-line simulation" in s else None
open(p,'w').write(s)
E
python tools/entry.py all entries/ihlefeld-2019 2>&1 | tail -6; python3 $TMPDIR/w/x.py > $TMPDIR/w/x.txt; tail -2 $TMPDIR/w/x.txt; grep STDERR $TMPDIR/w/x.txt
grep -n -i "rather\|—" entries/ihlefeld-2019/* attempts/ihlefeld-2019-01.yaml | cut -c1-160 | head; git status --short | grep -v '^??'; date -u
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,re
n=json.load(open('executed/ihlefeld-2019/reproduce_ihlefeld_2019.ipynb'))
for i,c in enumerate(n['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and ('Result' in s or 'stable measure' in s or 'every model, αx0' in s or 'Summary' in s): print(f'--[{i}]',s,'\n')
E
```

```
Installed kernelspec registry-ihlefeld-2019 in executed/ihlefeld-2019/.venv/share/jupyter/kernels/registry-ihlefeld-2019
0 error(s)
pass  reproduce_ihlefeld_2019.ipynb  (359 s)
Notebook time: 5.9 min

grep: entries/ihlefeld-2019/__pycache__: Is a directory
 M attempts/ihlefeld-2019-01.yaml
 M entries/ihlefeld-2019/README.md
 M entries/ihlefeld-2019/laterality.py
 M entries/ihlefeld-2019/reproduce_ihlefeld_2019.ipynb
 M tools/api_schemas/common.schema.json
 M tools/backfill_summaries.py
 M tools/build_site.py
 M tools/site_assets/app.css
 M tools/site_assets/list.js
Mon Dec 28 09:42:20 UTC 2026
```

```
--[18] **αx0 is not a stable measure of bias without a fixed asymptote.** The random asymptote βy0 is assumed to
have zero mean, but the listeners' values average about 1.3. If its correlation with the random midline βx0 comes out near
1 or -1, the same curves are described by a shifted αx0 and a mean of βx0 that cancels the shift. Three checks follow: the correlation
and the midline in every reading, other starting values, and simulated data whose midline is known. 

--[21] In every model, αx0 plus the mean random midline is the same positive midline: 0.10 to 0.18 in experiment 1 and 0.08 to
0.17 in experiment 2. αx0 alone runs from -0.36 to 0.18 and from -1.52 to 0.18. The negative values come only from models without a
fixed asymptote in which the two random effects correlate at 0.98 or more. Other starting values lead to the same fits, so this is not a failure
to converge. A fixed asymptote improves the log-likelihood by 17 and 23.

In simulated experiments whose true midline is known, the model with a fixed asymptote always recovers it. With centred PTA, αx0 is off by more than 0.2 in
85% of them, and it is negative with p < 0.001 although the true midline is positive in 49%. With PTA × intensity these are 70% and 37%.
Equation 1 with raw PTA is off in 2%, and then wildly, because raw PTA partly stands in for the fixed asymptote. The printed -0.60 is
therefore best read as an artefact of the model, not as a leftward bias of 142 us.
 

--[24] **Result: reproduced.** Ten listeners each have 1100 trials in both experiments, one per ITD and intensity
in each of 20 blocks and 20 per combination, and the listeners are the same. Equation 1 as printed (O3 a)
has 10986 degrees of freedom in both; with a fixed asymptote (O3 b) it has 10985. 

[... 213 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > b.py <<'E'
import sys,time,zlib; sys.path.insert(0,'entries/ihlefeld-2019')
import laterality as lat, numpy as np
from concurrent.futures import ProcessPoolExecutor
m,h=lat.archives(); G=[10,20,30,40,50,60,70,90]; T=lat.owl_targets(lat.owl_published(m),G)
c=[(x,T) for x in np.random.SeedSequence(zlib.crc32(b"ihlefeld-2019/fig1c-labelled-line-invariant")).spawn(100)[:16]]
t=time.time()
with ProcessPoolExecutor(4) as p: o=np.stack([x[0] for x in p.map(lat.owl_repetition,c)])
print(round(time.time()-t,1),'same as before:',np.array_equal(o,np.load('owl.npy')[0][:16]))
E
v/bin/python b.py; OPENBLAS_NUM_THREADS=1 v/bin/python b.py
```

```
8.3 same as before: True
8.2 same as before: True
Shell cwd was reset to
```

**Agent**

Threads make no difference (8.3 s against 8.2 s, same results), so the simulation is already as fast as this machine allows. I'll do one final clean run with the wording fix.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,os
W=os.environ['TMPDIR']+'/w/text.json'; t=json.load(open(W))
a="85% of them, and it is negative with p < 0.001 although the true midline is positive in 49%. With PTA × intensity these are 70% and 37%."
assert a in t['sim']
t['sim']=t['sim'].replace(a,"85% of them. In 49% of them it is negative with p < 0.001 although the true midline is positive. With PTA × intensity these shares are 70% and 37%.")
json.dump(t,open(W,'w'))
E
python3 $TMPDIR/w/edit_nb.py; python tools/entry.py all entries/ihlefeld-2019 2>&1 | tail -3
cp $TMPDIR/w/x.txt $TMPDIR/w/x0.txt; python3 $TMPDIR/w/x.py > $TMPDIR/w/x.txt; diff $TMPDIR/w/x0.txt $TMPDIR/w/x.txt
python tools/entry.py check entries/ihlefeld-2019; python tools/entry.py handover entries/ihlefeld-2019 | tail -3; git status --short | grep -v '^??'; date -u
```

```
77 86
Installed kernelspec registry-ihlefeld-2019 in executed/ihlefeld-2019/.venv/share/jupyter/kernels/registry-ihlefeld-2019
0 error(s)
pass  reproduce_ihlefeld_2019.ipynb  (364 s)
59c59
< Five seeds, 203 s
---
> Five seeds, 205 s
111c111
< Notebook time: 5.9 min
---
> Notebook time: 6.0 min
0 error(s)
wrote executed/ihlefeld-2019/handover
 M attempts/ihlefeld-2019-01.yaml
 M entries/ihlefeld-2019/README.md
 M entries/ihlefeld-2019/laterality.py
 M entries/ihlefeld-2019/reproduce_ihlefeld_2019.ipynb
 M tools/api_schemas/common.schema.json
 M tools/backfill_summaries.py
[... 4 more lines not kept]
```

**Agent**

The round-1 revision is done, and one outcome changed. The final clean run passes with 0 check errors, and nothing is committed. The attempt now has 12 claims reproduced, 1 partially reproduced, 4 not reproduced and 1 blocked, the same outcomes the verifier gave.

## What changed in the outcomes
- **`fig1d-rate-medial-bias`: reproduced → partially reproduced.** I had used too lenient a standard error for part (3). With the bootstrap standard error of the RMS difference, which the criterion asks for, part (3) fails under every seed.
- **The failure is noise, not a level effect.** Two random draws at the same 80 dB differ by 1.83 deg on average, as much as the two highest levels differ from 80 dB (1.83 and 1.86 deg).
- **`exp1-no-response-bias` and `exp2-response-bias`** stay not reproduced, but are now marked as resting on an assumption: that pure tone thresholds (PTA) enter unscaled.

## For round 2 to look at
- **One variant matches the paper's −0.60 intercept.** With PTA centred and intensity in dB SPL, experiment 2 gives −0.586 (t = −20.6), inside both tolerances. I did not count it, because the claims file makes centred PTA a variant. The notebook and the record both say so.
- **The Figure 1C trend test is weaker than I had reported.** On the Methods' levels, now the main ones, the "no trend" reading fails in 6 of 15 runs. The criterion is still met in 14 of 15, through its second reading.

## Added or corrected
- **Intercept:** 100 simulated experiments, fits from other starting values, and the random-effect correlations for nearly every fit. They support the verifier's view that −0.60 is an artefact of the model.
- **PTA scaling:** centred and z-scored PTA are now run with all 16 readings and counted separately. Two of those 64 fits (one combination in experiment 1) failed and are reported.
- **Origin of the tables:** "matched to rounding" was overstated. 18 of 20 values match at the printed decimals, and the other two are off by less than 0.01. The text now says that I added the fixed intercept to the script's model.
- **Printed for checking:** the R script's models, the main parts of the Matlab code, and the file list.
- **The TCY file:** it is explained as a likely mistyped name.

## Not done
- **No comparison with R's `nlme`:** R is not in the entry's environment. I removed the earlier statement that the two agreed, since the notebook does not show it.
- **Equation 1 could not be checked against the supplied text**, which lacks it.
- **No question for a reader:** the verifier found no misreading in the claims file.
- **No `findings` block in the verification round:** no finding is rated critical.

The modified files under `tools/` were already changed before this run, and I left them alone.

## End of run

41 turns, 32 minutes, $3.73 at API prices, result: success.
