# boran-2019 · verifier-2 · run 52247606885

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -50 | xargs ls -la; cat round-1-report.md; cat *.yaml *.yml 2>/dev/null
```

```
Exit code 1
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 07:25 ./.bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 07:25 ./.bashrc
-rw-r--r-- 1 runner runner       0 Dec 28 08:45 ./.env
-rw-r--r-- 1 runner runner       0 Dec 28 08:45 ./.env.development
-rw-r--r-- 1 runner runner       0 Dec 28 08:45 ./.env.development.local
-rw-r--r-- 1 runner runner       0 Dec 28 08:45 ./.env.local
-rw-r--r-- 1 runner runner       0 Dec 28 08:45 ./.env.production
-rw-r--r-- 1 runner runner       0 Dec 28 08:45 ./.env.production.local
-rw-r--r-- 1 runner runner       0 Dec 28 08:45 ./.env.test
-rw-r--r-- 1 runner runner       0 Dec 28 08:45 ./.env.test.local
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 07:25 ./.gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 07:25 ./.github
-rw-r--r-- 1 runner runner       0 Dec 28 08:45 ./.gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 07:25 ./.idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 07:25 ./.mcp.json
-rw-r--r-- 1 runner runner       0 Dec 28 08:45 ./.npmrc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 07:25 ./.profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 07:25 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 07:25 ./.vscode
[... 126 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "round-1-report.md"
}
```

```
1	## A. Outcomes
2	
3	These are my own readings of the notebook outputs. "Provisional" means a problem in part B could change the outcome.
4	
5	| Claim | Outcome | Reason |
6	|---|---|---|
7	| behavior-accuracy-set-size | reproduced | IN 90.3, OUT 93.1, set sizes 98.4/90.5/85.1%. F(2,72) = 37.28 is inside 40.25 ± 4.03, P = 0.0002. There are 37 sessions, not 36. |
8	| behavior-capacity | reproduced | Reading (c) gives K = 6.67 (6.8 ± 0.68). The other three readings (5.53, 6.01, 4.71) miss. |
9	| behavior-rt-workload | reproduced | 1676 trials; slope 47.0 ms (i) and 48.7 ms (ii); P = 0.0002. |
10	| behavior-rt-correct-incorrect | reproduced | 1.361 against 1.894 s, P = 0.0005. The paired reading agrees. |
11	| electrode-labels-gin | reproduced | 502 of 502 contacts match, with identical labels and 0 mm coordinate difference. |
12	| neurons-recorded | partially_reproduced | All four exact counts fail (1487 total; 640/421/398). The per-session mean over sessions with units is 51.3 (paper 51). |
13	| spike-sorting-quality | partially_reproduced | Rate 2.57 Hz and ISI 1.75% are within tolerance. SNR 5.34 is outside 3.28 ± 1.56 in both readings, so the "all three" rule fails. |
14	| fig2b-maintenance-neurons-hippocampus | reproduced | Hippocampus 20.0% (a) or 20.5% (b), the highest area. Chi-square 45.6 or 47.9; count above null at P = 0.001. |
15	| fig2c-load-dependent-maintenance-neurons | reproduced | Unpaired selection with t test: 22 neurons, P = 0.001; entorhinal P = 0.32, amygdala P = 0.12. In the other three selection/test combinations amygdala is also significant. |
16	| fig3e-probe-neurons-entorhinal | reproduced | Window (b), unpaired: entorhinal highest, 44 neurons, chi-square P = 0.0002, above null. Chi-square is 13.8, not 23.2. |
17	| fig3-probe-onset-not-movement | reproduced (literal, fragile) | Holds only for probe neurons selected with window (a): 7.72 against 6.04 Hz, P = 0.0005. See B10. |
18	| fig3-probe-neurons-few-task-specific | partially_reproduced
[... 82 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "README.md"
}
```

```
1	# Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald & Sarnthein (2019) from dandiset 000574
2	
3	Tests the findings of [Boran et al. (2019)](https://doi.org/10.1126/sciadv.aav3687) on
4	[DANDI:000574](https://dandiarchive.org/dandiset/000574/0.250815.1108), which holds the trials,
5	sorted units, scalp EEG, macroelectrode iEEG and microwire LFP of nine epilepsy patients doing a
6	modified Sternberg task (37 sessions, 8 s stored per trial).
7	
8	| Claim | Outcome |
9	|---|---|
10	| Behavior: accuracy by set size, capacity, RT and workload, RT of errors (4 claims) | Reproduced |
11	| Electrode labels match the G-Node deposit (link) | Reproduced |
12	| 1526 neurons, 676 / 449 / 401 by region, 51 per session | Partially reproduced |
13	| Spike sorting quality | Partially reproduced |
14	| Hippocampal maintenance neurons (Fig. 2B) and their load dependence (Fig. 2C) | Reproduced |
15	| Entorhinal probe neurons (Fig. 3E); probe-aligned peaks above button-aligned | Reproduced |
16	| Few probe neurons task specific | Partially reproduced |
17	| dPCA variance and set-size angles (Fig. 4A) | Not reproduced |
18	| Speed lowest in maintenance (Fig. 4B) | Partially reproduced (under one reading) |
19	| Distance largest in maintenance (Fig. 4C); hippocampal loadings (fig. S3d) | Reproduced |
20	| Encoding decodes later correctness (Fig. 4D) | Not reproduced |
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l *.yaml; head -c 28000 boran-2019-01.yaml
```

```
1349 boran-2019-01.yaml
  1200 boran-2019.yaml
     0 pnpm-lock.yaml
  2549 total
schema_version: 3
id: boran-2019-01
datasets:
- archive: dandi
  id: '000574'
  version: 0.250815.1108
  doi: 10.48324/dandi.000574/0.250815.1108
  relation: primary
paper: doi:10.1126/sciadv.aav3687
date: '2026-10-30'
entry: boran-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 462 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 boran-2019-01.yaml | head -c 27000
```

```
rrected P = 0.024); the other 512 hippocampal neurons give
    71.8% (paper 71 +/- 7.1), below all neurons. The unpaired selection gives 81.8% and 70.9%, and reading
    (b) of the regions 81.4% and 71.4% (paired).
  deviations:
  - >-
    500 resampling runs and 500 null runs for region reading (a), 100 and 250 for reading (b) (runtime).
  - Regions as in fig4e-maintenance-decodes-workload; both readings run in the same notebook.
- claim: fig4e-no-decoding-6-vs-8
  outcome: reproduced
  notebook: reproduce_boran_2019_decoding.ipynb
  output: claim:fig4e-no-decoding-6-vs-8
  notes: >-
    Set size 6 against 8 is decoded from hippocampal neurons at 57.3%, not above the scrambled null (P
    = 0.16); under reading (b) of the regions 56.4% (P = 0.18).
  deviations:
  - Regions as in fig4e-maintenance-decodes-workload; both readings run in the same notebook.
- claim: fig4f-retrieval-decodes-response
  outcome: not_reproduced
  notebook: reproduce_boran_2019_decoding.ipynb
  output: claim:fig4f-retrieval-decodes-response
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +55001 boran-2019-01.yaml
```

```
least 100 spikes in the last 2 s of maintenance
    and in encoding (paper 94 +/- 9.4), on 91 microwires with one more under fusiform gyrus; 73 are hippocampal.
    With P-hat-2 and 3-cycle windows, the percentage of neurons with significant PPC to the LFP of their
    own wire is higher in maintenance than in encoding in all 27 bins from 4 to 30 Hz (means 45.1% against
    37.1%) and in all 40 from 1 to 40 Hz; with 5-cycle windows in 25 of 27 and 33 of 40. With the same
    number of spikes drawn in both periods the difference is smaller and holds in 25 of 27 bins (41.9%
    against 36.4%), so part of it comes from the number of spikes. Coupling to the bundle's iEEG is above
    the 5% chance level in every bin (maintenance means 18.1% and 14.9% over 4 to 30 Hz), so the statement's
    "not to the iEEG" does not hold; to scalp EEG it is near chance on average (6.0% and 6.1%), with single
    bins up to 13.8%. The hippocampal neurons alone give the same picture (25 of 27 bins, 46.8% against
    37.8%).
  deviations:
  - >-
    The neurons are the maintenance neurons of all three areas, as the legend of fig. S6b ("all maintenance
    neurons") says; the hippocampal ones are shown too.
  - >-
    The window around each spike is not given; Hanning-tapered windows of 3 and 5 cycles (the claims file's
    readings) as in FieldTrip's spike-triggered spectrum, on LFP decimated to 1 kHz.
  - >-
    The 100-spike rule is applied to the last 2 s of maintenance and to encoding, the windows the coherence
[... 432 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 boran-2019.yaml
```

```
# Claims for Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald & Sarnthein (2019), Science
# Advances 5, eaav3687, on dandiset 000574.
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-23,
# protocol pilot-10 as stated in docs/protocol.md.
#
# Text read: the version of record as served by Europe PMC (PMC6436923), in
# paper/10.1126-sciadv.aav3687.txt, with its Results, figure legends and Methods, and the
# supplement aav3687_SM.pdf (figs. S1 to S6, table S1 and table S2, the statistics checklist)
# extracted into the same file. Table S1 is garbled by the extraction; it was read by its column
# order (subject, diagnosis, age, hemisphere of the hippocampal electrode with maximal PLV,
# tissue SOZ or non-SOZ, scalp electrode with maximal PLV, PLV peak frequency, individual PLV
# band, maximal PLV, PLV workload dependent and its band, PLV maintenance against encoding,
# EEG workload dependent, iEEG workload dependent, then the median band limits), and the
# medians it prints (6.0 to 11.5 Hz, 7.8 to 10.0 Hz) were recomputed from the rows to confirm
# the reading. The supplement PDF page could not be rendered in this run. Movie S1 was not read.
# The data descriptor for the deposit (Boran et al. 2020, Sci Data 7, 30,
# doi:10.1038/s41597-020-0364-3, paper/10.1038-s41597-020-0364-3.txt) was read for the
# description of the deposited data; it repeats the behavior and spike sorting numbers.
#
# Code read: the paper links no analysis code ("Additional data related to this paper may be
[... 506 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 boran-2019.yaml | head -c 28000
```

**Agent calls Bash**

```bash
tail -c +56001 boran-2019.yaml
```

```
dPCA (Kobak et al. 2016) of all neurons, correct trials, trial-averaged per set size, from
    spikes in 2 ms bins smoothed with a 1000 ms Gaussian kernel and z-scored to the fixation
    period (Methods, dPCA of firing rates), with time and set-size marginalizations, components
    ordered by explained variance. Open, the scale of the z-score; readings (a) mean and SD of
    the fixation rate, (b) fixation mean and SD over the whole trial. Open, the dPCA
    regularization; readings (a) the toolbox's cross-validated lambda, (b) none. Angles are
    those at the centroid between the three set-size points of the dPC2-dPC3 projection,
    averaged over maintenance. Reproduced when, under one reading, both variances and all three
    angles are within tolerance; partially reproduced when the set sizes separate (all
    pairwise maintenance distances exceed those of label-shuffled dPCA runs) but a value is
    outside tolerance.
- id: fig4b-speed-lowest-maintenance
  statement: >-
    In the dPCA state space, the speed of the population trajectory was highest during
    encoding and lowest during maintenance, lower than in each other trial period, including
    fixation.
  source: Results, Attractors in neural population dynamics, paragraph 2; Figure 4B
  quote: >-
    The speed was highest during encoding, when maintenance neurons ramped up their firing. By
    contrast, speed was lowest during maintenance (permutation t test against the other trial
[... 497 more lines not kept]
```

```
ports it as workload dependence (set size 8 against 4) of
    EEG and of iEEG power, so that is the comparison: per subject, the channels of the
    maximal PLV pair, last 2 s of maintenance, multitaper spectra as in
    fig5-subject1-eeg-power-workload, cluster-based permutation test at P < 0.05 over the
    individual band. Reproduced when at least five of nine subjects show no significant
    difference for EEG and at least five for iEEG; not reproduced otherwise. Table S1 has two
    of nine with an EEG difference (subjects 1 and 9) and two with an iEEG difference
    (subjects 1 and 6); the per-subject results are reported against it.
- id: fig6i-plv-posterior-gradient
  statement: >-
    Across subjects, maximal PLV increased from the anterior to the posterior end of the
    hippocampal axis (34 electrode pairs, R2 = 0.118), and PLV to posterior sites (y < -20 mm)
    was higher than to anterior sites.
  source: Figure 6I; Results, Cortico-hippocampal low-frequency coupling in the group of subjects, paragraph 3
  quote: >-
    For the subject group, there was a gradual increase in the PLV from the anterior end to the
    posterior end of the hippocampal axis during maintenance ( R 2 = 0.118, P = 0.0467) and the
    PLV to posterior sites ( y < −20 mm) was higher than to anterior sites (permutation t test, t
    = 2.09, P = 0.0405)
  statistics:
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys,os
for f in sorted(x for x in os.listdir('.') if x.endswith('.ipynb')):
    nb=json.load(open(f)); o=open(os.environ['TMPDIR']+'/'+f+'.txt','w')
    for i,c in enumerate(nb['cells']):
        o.write(f"\n=== [{i}] {c['cell_type']} exec={c.get('execution_count')}\n{''.join(c['source'])}\n")
        for q in c.get('outputs',[]):
            t=''.join(q.get('text',[])) or ''.join(q.get('data',{}).get('text/plain',[])) or str(q.get('evalue',''))
            o.write('--- OUT '+q['output_type']+'\n'+t+'\n')
    o.close(); print(f,len(nb['cells']),os.path.getsize(o.name), nb['metadata'])
E
python3 -I $TMPDIR/dump.py; echo $TMPDIR
```

```
reproduce_boran_2019.ipynb 93 201013 {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}, 'language_info': {'codemirror_mode': {'name': 'ipython', 'version': 3}, 'file_extension': '.py', 'mimetype': 'text/x-python', 'name': 'python', 'nbconvert_exporter': 'python', 'pygments_lexer': 'ipython3', 'version': '3.13.18'}}
reproduce_boran_2019_decoding.ipynb 28 33053 {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}, 'language_info': {'codemirror_mode': {'name': 'ipython', 'version': 3}, 'file_extension': '.py', 'mimetype': 'text/x-python', 'name': 'python', 'nbconvert_exporter': 'python', 'pygments_lexer': 'ipython3', 'version': '3.13.18'}}
reproduce_boran_2019_dpca.ipynb 20 64327 {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}, 'language_info': {'codemirror_mode': {'name': 'ipython', 'version': 3}, 'file_extension': '.py', 'mimetype': 'text/x-python', 'name': 'python', 'nbconvert_exporter': 'python', 'pygments_lexer': 'ipython3', 'version': '3.13.18'}}
reproduce_boran_2019_plv.ipynb 27 55124 {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}, 'language_info': {'codemirror_mode': {'name': 'ipython', 'version': 3}, 'file_extension': '.py', 'mimetype': 'text/x-python', 'name': 'python', 'nbconvert_exporter': 'python', 'pygments_lexer': 'ipython3', 'version': '3.13.18'}}
reproduce_boran_2019_sfc.ipynb 14 25146 {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}, 'language_info': {'codemirror_mode': {'name': 'ipython', 'version': 3}, 'file_extension': '.py', 'mimetype': 'text/x-python', 'name': 'python', 'nbconvert_exporter': 'python', 'pygments_lexer': 'ipython3', 'version': '3.13.18'}}
/tmp/claude-1001
```

**Agent calls Bash**

```bash
cat $TMPDIR/reproduce_boran_2019_dpca.ipynb.txt | cut -c1-1500 | head -c 29500
```

```
=== [0] markdown exec=None
# Population state space (dPCA) claims, Boran et al. (2019), dandiset 000574

Third notebook of the entry: the demixed principal component claims (fig4a, fig4b, fig4c, figs3d).
Dataset version 0.250815.1108 (see the first notebook's header for why).

Regions of units, as in the first notebook: the tip contact of the unit's electrode, (a) by its
updated anatomical label (main), (b) by its Brainnetome label, which leaves out 25 units; and as a
variant the 28 units under fusiform gyrus counted as entorhinal (`region_fug`).

=== [1] code exec=1
import os
os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"   # the repetitions run in parallel processes; set before numpy loads
import time
import warnings
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt
import sternberg as S
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/reproduce_boran_2019_dpca.ipynb.txt | cut -c1-1500 | tail -c +29501 | head -c 29500
```

```
= 0.0005; fixation, kernel inside t = -30.4, P = 0.0005; encoding t = -48.5, P = 0.0005; retrieval_a t = -84.0, P = 0.0005; retrieval_b t = -61.1, P = 0.0005; lowest maintenance (a), maintenance (b); highest retrieval_a (a), retrieval_b (b)
  200 runs, distance: fixation 29.157, fixation, kernel inside 27.219, encoding 28.064, maintenance 26.254, retrieval_a 23.101, retrieval_b 25.180
     maintenance against fixation t = -15.4, P = 0.0005; fixation, kernel inside t = -4.7, P = 0.0005; encoding t = -11.9, P = 0.0005; retrieval_a t = 17.1, P = 0.0005; retrieval_b t = 6.9, P = 0.0005; lowest retrieval_a (a), retrieval_b (b); highest fixation (a), fixation (b)

--- OUT stream
  2000 runs, speed: fixation 2.331, fixation, kernel inside 2.719, encoding 2.683, maintenance 2.042, retrieval_a 3.364, retrieval_b 2.795
     maintenance against fixation t = -54.4, P = 0.0005; fixation, kernel inside t = -97.4, P = 0.0005; encoding t = -154.6, P = 0.0005; retrieval_a t = -256.7, P = 0.0005; retrieval_b t = -186.1, P = 0.0005; lowest maintenance (a), maintenance (b); highest retrieval_a (a), retrieval_b (b)

--- OUT stream
  2000 runs, distance: fixation 28.977, fixation, kernel inside 27.050, encoding 28.020, maintenance 26.133, retrieval_a 22.835, retrieval_b 25.048
     maintenance against fixation t = -49.1, P = 0.0005; fixation, kernel inside t = -14.9, P = 0.0005; encoding t = -40.5, P = 0.0005; retrieval_a t = 56.0, P = 0.0005; retrieval_b t = 21.4, P = 0.0005; lowest retrieval_a (a), retrieval_b (b); highest fixation (a), fixation (b)

--- OUT stream
== SD 200 ms, z-score (a), lambda none, regions (a)
  200 runs, speed: fixation 0.454, fixation, kernel inside 0.524, encoding 0.818, maintenance 0.632, retrieval_a 1.222, retrieval_b 0.919
     maintenance against fixation t = 24.8, P = 0.0005; fixation, kernel inside t = 14.1, P = 0.0005; encoding t = -22.5, P = 0.0005; retrieval_a t = -41.7, P = 0.0005; retrieval_b t = -29.1, P = 0.0005; lowest fixation (a), fixation (b);
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/reproduce_boran_2019_dpca.ipynb.txt | cut -c1-1500 | tail -c +59001
```

```
nks (Wilcoxon P = 1.4e-34), above amygdala at 200; highest at ranks 1 to 3: ['hippocampus', 'hippocampus', 'hippocampus']
SD 250 ms, regions (a), set-size component 2 (dPC6) [set size], absolute: hippocampus above entorhinal at 200 of 200 ranks (Wilcoxon P = 1.4e-34), above amygdala at 200; highest at ranks 1 to 3: ['hippocampus', 'hippocampus', 'hippocampus']
SD 250 ms, regions (a), set-size component 2 (dPC6) [set size], signed: hippocampus above entorhinal at 200 of 200 ranks (Wilcoxon P = 1.4e-34), above amygdala at 200; highest at ranks 1 to 3: ['hippocampus', 'hippocampus', 'hippocampus']
SD 250 ms, regions (a), set-size component 2 (dPC6) [set size], signed, component flipped: hippocampus above entorhinal at 200 of 200 ranks (Wilcoxon P = 1.4e-34), above amygdala at 200; highest at ranks 1 to 3: ['hippocampus', 'hippocampus', 'hippocampus']
FWHM 1000 ms, regions (a), (a) dPC2 [set size], absolute: hippocampus above entorhinal at 200 of 200 ranks (Wilcoxon P = 1.4e-34), above amygdala at 200; highest at ranks 1 to 3: ['hippocampus', 'hippocampus', 'hippocampus']
FWHM 1000 ms, regions (a), (a) dPC2 [set size], signed: hippocampus above entorhinal at 199 of 200 ranks (Wilcoxon P = 1.5e-34), above amygdala at 200; highest at ranks 1 to 3: ['entorhinal', 'hippocampus', 'hippocampus']
FWHM 1000 ms, regions (a), (a) dPC2 [set size], signed, component flipped: hippocampus above entorhinal at 200 of 200 ranks (Wilcoxon P = 1.4e-34), above amygdala at 200; highest at ranks 1 to 3: ['hippocampus', 'hippocampus', 'hippocampus']
FWHM 1000 ms, regions (a), (b) dPC3 [time], absolute: hippocampus above entorhinal at 193 of 200 ranks (Wilcoxon P = 8.3e-33), above amygdala at 200; highest at ranks 1 to 3: ['hippocampus', 'hippocampus', 'entorhinal']
FWHM 1000 ms, regions (a), (b) dPC3 [time], signed: hippocampus above entorhinal at 191 of 200 ranks (Wilcoxon P = 2.3e-29), above amygdala at 200; highest at ranks 1 to 3: ['hippocampus', 'hippocampus', 'entorhinal']
FWHM 1000 ms,
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/reproduce_boran_2019_decoding.ipynb.txt
```

```
=== [0] markdown exec=None
# Population decoding claims, Boran et al. (2019), dandiset 000574

Second notebook of the entry: the claims on decoding workload, later correctness and the response
from firing rates (fig4d, fig4e, fig4f). Dataset version 0.250815.1108 (see the first notebook's header for why).

Regions of units, as in the first notebook: the tip contact of the unit's electrode, (a) by its
updated anatomical label (main), (b) by its Brainnetome label, which leaves out the 25 units of the tip
contacts the G-Node deposit flags as labelled by hand. Two variants: the 28 units under fusiform
gyrus counted as entorhinal (`region_fug`), which gives the paper's entorhinal count, and the electrode name.

=== [1] code exec=1
import time
import warnings
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt
import sternberg as S
warnings.filterwarnings("ignore", category=RuntimeWarning)
[... 501 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/reproduce_boran_2019_decoding.ipynb.txt; cat $TMPDIR/reproduce_boran_2019_sfc.ipynb.txt
```

```
'P_a_bonf': 0.1916, 'P_b': 0.016, 'P_b_bonf': 0.1916}

--- OUT stream
region_atlas_b hippocampus, z-scored True: 615 neurons, 500 and 500 null runs; {'median_a': 70.0, 'median_b': 70.0, 'null_median': 50.0, 'null_95': 75.0, 'P_a': 0.1158, 'P_a_bonf': 1.0, 'P_b': 0.1158, 'P_b_bonf': 1.0}

--- OUT stream
region_atlas_b all, z-scored True: 1434 neurons, 500 and 500 null runs; {'median_a': 80.0, 'median_b': 80.0, 'null_median': 50.0, 'null_95': 75.0, 'P_a': 0.0399, 'P_a_bonf': 0.479, 'P_b': 0.0399, 'P_b_bonf': 0.479}

--- OUT stream
region_fug entorhinal, z-scored True: 449 neurons, 500 and 500 null runs; {'median_a': 70.0, 'median_b': 70.0, 'null_median': 50.0, 'null_95': 70.0, 'P_a': 0.0918, 'P_a_bonf': 1.0, 'P_b': 0.0918, 'P_b_bonf': 1.0}

--- OUT stream
region_fug all, z-scored True: 1487 neurons, 500 and 500 null runs; {'median_a': 80.0, 'median_b': 80.0, 'null_median': 50.0, 'null_95': 70.0, 'P_a': 0.02, 'P_a_bonf': 0.2395, 'P_b': 0.02, 'P_b_bonf': 0.2395}

--- OUT stream
region_atlas hippocampus, z-scored False: 640 neurons, 500 and 500 null runs; {'median_a': 50.0, 'median_b': 50.0, 'null_median': 50.0, 'null_95': 70.0, 'P_a': 0.5928, 'P_a_bonf': 1.0, 'P_b': 0.5928, 'P_b_bonf': 1.0}

--- OUT stream
region_atlas entorhinal, z-scored False: 421 neurons, 500 and 500 null runs; {'median_a': 65.0, 'median_b': 65.0, 'null_median': 50.0, 'null_95': 75.0, 'P_a': 0.1796, 'P_a_bonf': 1.0, 'P_b': 0.1796, 'P_b_bonf': 1.0}

[... 327 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 $TMPDIR/reproduce_boran_2019_plv.ipynb.txt
```

```
=== [0] markdown exec=None
# Phase locking under every open detail, Boran et al. (2019), dandiset 000574

Fourth notebook of the entry. The first notebook tests the phase locking (PLV) claims with one set of
choices (its adopted reading); this one reruns them over the choices the paper leaves open, together:

- Tapers: the cross-spectrum of a trial averaged over tapers and then normalized ("average", as in
  FieldTrip's `ft_connectivityanalysis`, adopted), or each taper normalized on its own ("per taper").
- Hippocampal channels: electrodes named AH or PH with contacts 1 and 2 (adopted; 31 channels), the
  same with subject 8's AHL from contacts 1 and 3 (32), or every electrode whose contact 1 is labelled
  hippocampus (36). The paper has 34.
- Trials (correct, or all without artifacts) and frequency range (4 to 30 Hz, or 1 to 40 Hz), as in the claims file.
- Individual band: the run of significant PLV bins around the peak (claims file, from the Results, "we used
  the frequency bins of significant PLV to define an individual frequency band"), or the workload band inside
  it, because the Methods (Phase-locking value) give that name to the band where the PLV differs between
  set sizes ("The edges of this individual frequency band ... are presented in table S1, and further
  analysis focused on this individual frequency band").

It also gives the tip label of every depth electrode, the rate at which the tests are passed without
any phase locking, and the tests at the paper's own electrode pairs (table S1). Dataset version
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/reproduce_boran_2019_plv.ipynb.txt
```

```
-31     5          2.5       3            2.5       4         1         4          4           6            7
  average     name     all (1, 40)     8        3.1 10.75-11.00   1.5-31     6          3.3       5            3.3       4         2         4          7           5            9
  average    name+ correct (4, 30)     5        2.1   8.50-8.50     4-15     4          2.1       3            2.1       3         1         4          6           6            6
  average    name+ correct (1, 40)     7        2.8  8.50-11.50     1-33     5          2.8       6            2.8       3         2         5          7           5            7
  average    name+     all (4, 30)     6        2.5   6.75-7.75 3.5-20.5     5          2.7       4            2.5       3         2         4          4           6            7
  average    name+     all (1, 40)     9        3.3 14.50-14.50 1.5-33.5     6          3.3       5            3.0       4         2         4          7           5            8
  average    label correct (4, 30)     5        2.2   8.50-8.50     4-16     4          2.3       3            2.2       3         1         4          6           5            7
  average    label correct (1, 40)     8        2.6 11.50-13.75     1-34     5          2.9       4            2.4       3         1         5          7           6            8
  average    label     all (4, 30)     7        2.8   7.00-8.00     4-31     5          2.8       3            2.4       3         2         4          4           6            7
  average    label     all (1, 40)     8        3.6 10.25-11.00   1.5-34     6          3.5       6            3.4       4         3         4          7           6            9
per taper     name correct (4, 30)     7        2.9  8.50-11.00 3.5-31.5     3          2.9       3            3.0       2         2         5          7           6            7
per taper     name correct (1, 40)     8        3.4   8.00-9.50   2.5-33     4          3.7       5 
[... 256 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/reproduce_boran_2019.ipynb.txt
```

```
=== [0] markdown exec=None
# Reproducing Boran et al. (2019) from dandiset 000574

Paper: Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald & Sarnthein (2019), "Persistent
hippocampal neural firing and hippocampal-cortical coupling predict verbal working memory
load", Science Advances 5, eaav3687, doi:10.1126/sciadv.aav3687.

Dataset: [DANDI:000574](https://dandiarchive.org/dandiset/000574/0.250815.1108), version
0.250815.1108 (doi:10.48324/dandi.000574/0.250815.1108). The paper cites no version of the
dandiset (it predates it and points to the authors on request), so the most recent published
version is pinned. Version 0.250610.0938 holds the same 37 assets (identical asset ids). The
earlier version 0.231010.1809 held 45 files, with sessions of subjects 2, 5, 7 and 9 deposited
more than once under `obj-` names; it matches the claims file's description no better.

Claims file: `claims/boran-2019.yaml`, written from the version of record
(Europe PMC, PMC6436923) with its supplement, and the data descriptor (Boran et al. 2020,
Sci Data 7, 30). Its `neurons-recorded` criterion was amended on 2026-10-30, after a question
to a reader (`questions/boran-2019.yaml`): the region of a unit is that of the tip contact of its
depth electrode, (a) by the anatomical label updated after visual inspection of MRI, (b) by the
Brainnetome label, for every claim that groups neurons by region. The link claim
[... 427 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/reproduce_boran_2019.ipynb.txt | head -c 29000
```

**Agent calls Bash**

```bash
tail -c +58001 $TMPDIR/reproduce_boran_2019.ipynb.txt | head -c 29000
```

```
("sess").apply(lambda x: pd.Series({
    "IN": 100 * x[x.solution].correct.mean(), "OUT": 100 * x[~x.solution].correct.mean(),
    **{f"ss{k}": 100 * x[x.set_size == k].correct.mean() for k in (4, 6, 8)}}))
pooled = {"IN": 100 * T[T.solution].correct.mean(), "OUT": 100 * T[~T.solution].correct.mean(),
          **{f"ss{k}": 100 * T[T.set_size == k].correct.mean() for k in (4, 6, 8)}}
print("(a) mean of per-session percentages:", per.mean().round(2).to_dict())
print("    SD over sessions:", per.std().round(2).to_dict())
print("(b) trials pooled:", {k: round(v, 2) for k, v in pooled.items()})


def rm_anova_F(Y):
    """One-way repeated-measures F; Y is sessions x conditions."""
    n, k = Y.shape
    gm = Y.mean()
    ss_c = n * ((Y.mean(0) - gm) ** 2).sum()
    ss_s = k * ((Y.mean(1) - gm) ** 2).sum()
    ss_e = ((Y - gm) ** 2).sum() - ss_c - ss_s
    return (ss_c / (k - 1)) / (ss_e / ((n - 1) * (k - 1))), (k - 1, (n - 1) * (k - 1))


[... 463 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +87001 $TMPDIR/reproduce_boran_2019.ipynb.txt | head -c 29000
```

```
i-square hippocampus against the other two: 42.88 (P = 5.8e-11); Yates 41.78 (P = 1e-10); table [[96, 350], [95, 946]]
per subject, hippocampal maintenance neurons (atlas, paired):
subject  01  02  03  04  05  06  07   08  09
sum      30  14  12   4   0  22   6   37   3
count    54  75  47  76  11  66  39  232  40


=== [36] markdown exec=None
**Result: Reproduced.** With reading (a) of the regions and the paired test, 128 of 640 hippocampal neurons (20.0%, paper 20.6 +/- 2.06) are maintenance neurons, against 9.98% in entorhinal cortex and 5.78% in amygdala; chi-square 45.55 (paper 47.30 +/- 4.73), P = 1.5e-11; each area exceeds its scrambled null (P = 0.001 with 1000 repetitions, 0.002 with 499). Reading (b) gives 126 of 615 (20.5%) and chi-square 47.93, also within both tolerances. Counting the fusiform units as entorhinal gives chi-square 44.57 (paired). The unpaired test and the electrode-name regions give 19.2 to 22.2% in hippocampus and chi-square 40.8 to 45.0.

=== [37] markdown exec=None
### fig2c-load-dependent-maintenance-neurons

> During maintenance, 15% of hippocampal maintenance neurons (21 neurons) increased their
> firing rate with workload (set size 4 against set sizes 6 and 8), a significant percentage
> against scrambled data; the percentage was not significant in entorhinal cortex or amygdala.

Maintenance neurons of each fig2b reading, correct trials, set size 6 and 8 against 4.
Readings: (a) permutation t test of maintenance rates (2000 permutations); (b) cluster-based
permutation test on rates in 500 ms windows at 20 ms steps (centres -2.75 to -0.25 s, inside
[... 418 more lines not kept]
```

```
3; button windows covered 0.55
regions (b), probe neurons b/unpaired (n = 95 of 95), window (a) 0 to 1 s: probe-aligned 7.22 +/- 5.72 Hz, button-aligned 6.66 +/- 6.14 Hz; paired t(94) = 1.11, P = 0.2639; button windows covered 0.55

--- OUT stream
regions (a), probe neurons b/unpaired (n = 97 of 97), window (b) -1 to 1 s: probe-aligned 7.26 +/- 5.79 Hz, button-aligned 8.29 +/- 6.54 Hz; paired t(96) = -2.52, P = 0.0140; button windows covered 0.75
regions (b), probe neurons b/unpaired (n = 95 of 95), window (b) -1 to 1 s: probe-aligned 7.22 +/- 5.72 Hz, button-aligned 8.21 +/- 6.42 Hz; paired t(94) = -2.40, P = 0.0150; button windows covered 0.75

--- OUT stream
regions (a), probe neurons a/paired (n = 97 of 97), window (a) 0 to 1 s: probe-aligned 7.72 +/- 5.91 Hz, button-aligned 6.04 +/- 5.61 Hz; paired t(96) = 5.07, P = 0.0005; button windows covered 0.59
regions (b), probe neurons a/paired (n = 97 of 97), window (a) 0 to 1 s: probe-aligned 7.72 +/- 5.91 Hz, button-aligned 6.04 +/- 5.61 Hz; paired t(96) = 5.07, P = 0.0005; button windows covered 0.59

--- OUT stream
regions (a), probe neurons a/paired (n = 97 of 97), window (b) -1 to 1 s: probe-aligned 7.72 +/- 5.91 Hz, button-aligned 7.29 +/- 5.92 Hz; paired t(96) = 2.16, P = 0.0390; button windows covered 0.77
regions (b), probe neurons a/paired (n = 97 of 97), window (b) -1 to 1 s: probe-aligned 7.72 +/- 5.91 Hz, button-aligned 7.29 +/- 5.92 Hz; paired t(96) = 2.16, P = 0.0340; button windows covered 0.77

--- OUT stream
regions (a), probe neurons a/unpaired (n = 93 of 93), window (a) 0 to 1 s: probe-aligned 7.75 +/- 5.95 Hz, button-aligned 6.05 +/- 5.67 Hz; paired t(92) = 4.95, P = 0.0005; button windows covered 0.59
regions (b), probe neurons a/unpaired (n = 93 of 93), window (a) 0 to 1 s: probe-aligned 7.75 +/- 5.95 Hz, button-aligned 6.05 +/- 5.67 Hz; paired t(92) = 4.95, P = 0.0005; button windows covered 0.59

--- OUT stream
[... 382 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +116001 $TMPDIR/reproduce_boran_2019.ipynb.txt | head -c 29000
```

```
PAIR_TABLES = {}
for which, fr in READINGS:
    rows = []
    for sid, sj in SUBJ.items():
        best, tab = select_pair(sj, which, fr, rng)
        PAIRS[(which, fr, sid)] = best
        PAIR_TABLES[(which, fr, sid)] = tab
        rows.append({"subject": sid, **({k: v for k, v in best.items() if k not in ("hi", "ei")} if best else {"hipp": None}),
                     "pairs_significant": f"{int(tab.significant.sum())}/{len(tab)}"})
    R6 = pd.DataFrame(rows)
    lo = R6.band.dropna().map(lambda b: b[0])
    hi = R6.band.dropna().map(lambda b: b[1])
    print(f"== trials {which}, range {fr} Hz: subjects with a significant pair {R6.hipp.notna().sum()} of {len(R6)}; "
          f"median band limits {np.median(lo):.2f} to {np.median(hi):.2f} Hz; band edges range {lo.min():.1f} to {hi.max():.1f} Hz")
    print(R6.to_string(index=False))
--- OUT stream
== trials correct, range (4, 30) Hz: subjects with a significant pair 9 of 9; median band limits 4.00 to 9.50 Hz; band edges range 4.0 to 30.0 Hz
subject hipp scalp      plv  peak_f         band  n_trials pairs_significant
     01  PHL    O2 0.741414     9.0  (4.0, 11.5)        55             51/51
     02  PHR    F4 0.470102    15.0 (13.0, 18.0)        75             24/24
[... 415 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +145001 $TMPDIR/reproduce_boran_2019.ipynb.txt | head -c 29000
```

```
ne = int(((R.EEG_P_up >= 0.05) & (R.EEG_P_down >= 0.05)).sum())
    ni = int(((R.iEEG_P_up >= 0.05) & (R.iEEG_P_down >= 0.05)).sum())
    print(f"== trials {which}, range {fr}: subjects without an EEG power difference {ne} of 9, without an iEEG difference {ni} of 9")
    print(R.round(4).to_string(index=False))
--- OUT stream
== trials correct, range (4, 30): subjects without an EEG power difference 4 of 9, without an iEEG difference 6 of 9
subject    pair         band  EEG_P_up  EEG_P_down  EEG_log10_ratio  iEEG_P_up  iEEG_P_down  iEEG_log10_ratio
     01  PHL-O2  (4.0, 11.5)    0.0100      1.0000           0.1610     0.0779         1.00            0.0254
     02  PHR-F4 (13.0, 18.0)    0.0010      1.0000           0.2417     1.0000         1.00           -0.0157
     03  AHR-F4 (29.5, 30.0)    1.0000      1.0000          -0.0815     1.0000         1.00           -0.1290
     04  AHR-O2   (4.0, 6.0)    1.0000      0.0629          -0.0785     1.0000         1.00            0.0348
     05  AHL-T5   (4.0, 8.0)    0.1499      1.0000           0.1409     0.0040         1.00            0.5823
     06 PHL-Fp1   (4.0, 5.0)    0.0010      1.0000           0.1199     0.0010         1.00            0.1926
     07  AHR-O2   (4.0, 9.5)    1.0000      0.0380          -0.0452     1.0000         1.00           -0.1129
     08  PHL-Cz  (7.0, 17.0)    0.1858      1.0000           0.0689     1.0000         0.04           -0.0374
     09  PHL-O1   (4.0, 8.0)    1.0000      0.0030          -0.1284     1.0000         1.00            0.0144

--- OUT stream
== trials correct, range (1, 40): subjects without an EEG power difference 6 of 9, without an iEEG difference 7 of 9
subject    pair         band  EEG_P_up  EEG_P_down  EEG_log10_ratio  iEEG_P_up  iEEG_P_down  iEEG_log10_ratio
[... 300 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +174001 $TMPDIR/reproduce_boran_2019.ipynb.txt
```

```
ze 8): significant positive clusters [(-4.75, -1.29, 638.8, np.float64(0.000999000999000999)), (-0.87, -0.25, 99.2, np.float64(0.012987012987012988))]; in encoding True, in maintenance True
maintenance neurons paired, regions region_bundle: 30 in subject 1 hippocampus, 14 with > 100 spikes in both periods; (a) trials (n = 70, 25 of set size 8): significant positive clusters [(-4.67, -1.57, 508.8, np.float64(0.000999000999000999))]; in encoding True, in maintenance True

--- OUT stream
maintenance neurons paired, regions region_bundle: 30 in subject 1 hippocampus, 14 with > 100 spikes in both periods; (b) neuron-trials (n = 490, 175 of set size 8): significant positive clusters [(-4.75, -1.29, 638.8, np.float64(0.000999000999000999)), (-0.87, -0.25, 99.2, np.float64(0.017982017982017984))]; in encoding True, in maintenance True
maintenance neurons unpaired, regions region_atlas: 31 in subject 1 hippocampus, 15 with > 100 spikes in both periods; (a) trials (n = 70, 25 of set size 8): significant positive clusters [(-4.67, -1.59, 513.4, np.float64(0.000999000999000999))]; in encoding True, in maintenance True
maintenance neurons unpaired, regions region_atlas: 31 in subject 1 hippocampus, 15 with > 100 spikes in both periods; (b) neuron-trials (n = 524, 188 of set size 8): significant positive clusters [(-4.75, -1.29, 663.5, np.float64(0.000999000999000999)), (-0.89, -0.25, 103.1, np.float64(0.016983016983016984))]; in encoding True, in maintenance True
maintenance neurons unpaired, regions region_atlas_b: 31 in subject 1 hippocampus, 15 with > 100 spikes in both periods; (a) trials (n = 70, 25 of set size 8): significant positive clusters [(-4.67, -1.59, 513.4, np.float64(0.000999000999000999))]; in encoding True, in maintenance True
maintenance neurons unpaired, regions region_atlas_b: 31 in subject 1 hippocampus, 15 with > 100 spikes in both periods; (b) neuron-trials (n = 524, 188 of set size 8): significant positive clusters [(-4.75, -1.29, 663.5, np.float64(0.000
[... 364 more lines not kept]
```

**Agent**

Every notebook output is read. Next I'm checking the helper fixes on synthetic data, then a few record statements against the paper.

**Agent calls Bash**

```bash
grep -c '^- id:' boran-2019.yaml; sed -n '/^outcomes:/,/^findings:/p' boran-2019-01.yaml | grep -c '^- claim:'; sed -n '/^outcomes:/,/^findings:/p' boran-2019-01.yaml | grep -E '^  outcome:' | sort | uniq -c; sed -n '/^verifications:/,$p' boran-2019-01.yaml | grep -c '  - claim:'
sed -n '/^verifications:/,$p' boran-2019-01.yaml | grep -c 'agrees: false'
echo; sed -n '/^outcomes:/,/^verifications:/p' boran-2019-01.yaml | grep -n -i 'development\|cached\|cut off\|not been run'; grep -n -i 'development\|cached data\|tools/entry' $TMPDIR/*.txt README.md
grep -n '^def \|^DPCA\|^LAMB' sternberg.py
grep -n -i 'individual frequency band\|gaussian kernel\|encoding and mainten' paper/*.txt | cut -c1-900
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '/^def smooth_rates/,/^def dpca_repeat/p' sternberg.py; sed -n '/^def dpca_repeat/,/^def /p' sternberg.py; sed -n '/^def ppc/,$p' sternberg.py
```

```
def smooth_rates(counts, bin_s, sd_s, half_s):
    """Rates (Hz) of spike counts (trials x bins) smoothed with a Gaussian of SD `sd_s` cut at
    +/- `half_s`. The kernel is renormalized over the bins inside the stored trial, so a constant
    rate stays constant at the trial's edges (a plain convolution pads with zeros and halves it)."""
    from scipy.ndimage import convolve1d
    h = int(round(half_s / bin_s))
    k = np.exp(-0.5 * (np.arange(-h, h + 1) * bin_s / sd_s) ** 2)
    x = convolve1d(np.asarray(counts, float), k, axis=1, mode="constant")
    w = convolve1d(np.ones((1, counts.shape[1])), k, axis=1, mode="constant")
    return x / w / bin_s


# "smoothed the rates in a window of 1000 ms with a Gaussian kernel" (Methods, dPCA of firing
# rates) does not give the kernel's width. Readings, as (SD, half width) in s: the window as +/- 3 SD;
# the window as MATLAB's smoothdata and gausswin take it (SD a fifth of the window; the toolboxes the
# Methods name are MATLAB ones); a quarter; and 1000 ms as the full width at half maximum.
DPCA_KERNELS = {"SD 167 ms": (1 / 6, 0.5), "SD 200 ms": (0.2, 0.5), "SD 250 ms": (0.25, 0.5),
                "FWHM 1000 ms": (1 / 2.3548, 3 / 2.3548)}


[... 324 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^def plv/,/^def /p;/^def pair_vectors/,/^def /p;/^def cross_vectors/,/^def /p;/^def plv_difference/,/^def /p' sternberg.py; grep -n -i 'dPCA\|z-scored\|table S1\|No\. *$' paper/*.txt | cut -c1-600 | head -40; grep -n -i 'maximal PLV\|SOZ' paper/*.txt | cut -c1-700
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np, sternberg as S
f=np.full((3,400),2)
for n,(sd,h) in S.DPCA_KERNELS.items():
    r=S.smooth_rates(f,.02,sd,h); print(n,r.min(),r.max())
# constant-rate noise neurons: speed by period
rng=np.random.default_rng(1)
us=[dict(bins=rng.poisson(rng.uniform(1,8)*.02,(48,400)),correct=np.ones(48,bool),set_size=np.repeat([4,6,8],16)) for _ in range(300)]
for sc in 'ab':
    c=S.dpca(S.dpca_input(S.dpca_rates(us,"SD 200 ms",sc)),15,.0025)[0]
    print(sc,{k:round(v,3) for k,v in S.speed_distance(c).items()})
# SFC: identical rate and coupling in both periods
fs=1000; T=8000; res={}
units=[];W={}
for i in range(60):
    ntr=40; t=np.arange(T)/fs
    ph=rng.uniform(0,2*np.pi,(ntr,1)); x=np.sin(2*np.pi*8*t+ph)+rng.normal(0,1.5,(ntr,T))
    p=4/fs*(1+.35*np.sin(2*np.pi*8*t+ph)); sp=rng.random((ntr,T))<p
    units.append(dict(aligned=[np.flatnonzero(s)/fs-6 for s in sp],correct=np.ones(ntr,bool),wire=i)); W[i]={'lfp':x}
R=S.sfc_significance(units,W,rng,np.array([1,4,8,20]))
for cy in (3,5):
  for est in ("P-hat-2","P-hat-2, matched counts"):
    print(cy,est,{p:np.mean([r['lfp',cy,est,p] for r in R],0).round(2).tolist() for p in ("maintenance","encoding")})
E
python3 -I $TMPDIR/t.py "$PWD"
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 2, in <module>
    import numpy as np, sternberg as S
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
python3 -I - <<'E'
import re
t=open('paper/10.1126-sciadv.aav3687.txt').read()
for k in ['individual frequency band','window of 1000','speed was','no differences in the iEEG','taper','smoothed','did not appear in the other']:
    for m in re.finditer(k,t):
        print('##',k,'::',t[max(0,m.start()-350):m.end()+350].replace('\n',' '),'\n')
E
sed -n 440,520p paper/*.txt; sed -n 520,760p paper/*.txt | tr '\n' ' '
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i 'same zeros\|G-Node.*zero\|240\|Contact 2\|next trial\|timestamps match\|78%' $TMPDIR/*.txt boran-2019-01.yaml README.md | cut -c1-260; ls docs questions 2>&1
```

```
Exit code 2
/tmp/claude-1001/reproduce_boran_2019.ipynb.txt:350:04       13.224022  27.684438
/tmp/claude-1001/reproduce_boran_2019.ipynb.txt:937:**Result: Reproduced.** With reading (a) of the regions and the paired test, 128 of 640 hippocampal neurons (20.0%, paper 20.6 +/- 2.06) are maintenance neurons, against 9.98% in entorhinal cortex and 5.78% i
/tmp/claude-1001/reproduce_boran_2019.ipynb.txt:1556:(named AH or PH; contact 1 minus contact 2; other readings in
/tmp/claude-1001/reproduce_boran_2019.ipynb.txt:2887:- EEG and iEEG are labelled volts but hold values of about +/- 150 and +/- 240, consistent with
/tmp/claude-1001/reproduce_boran_2019.ipynb.txt:2892:- In subject 2 session 5 the microwire LFP lacks the last two of the 46 trials, and contact 2 of subject
boran-2019-01.yaml:171:    20.6 +/- 2.06) are maintenance neurons, against 9.98% in entorhinal cortex and 5.78% in amygdala;
boran-2019-01.yaml:280:    (55 to 78% of windows covered).
boran-2019-01.yaml:946:    LFP are present. The G-Node deposit holds the same zeros.
boran-2019-01.yaml:949:    Contact 2 of subject 8's AHL electrode is not deposited (contacts 1 and 3 are), so the bipolar signal
boran-2019-01.yaml:982:    In the ttl_stage table the Probe stage of each trial carries the next trial's number, and seven files
boran-2019-01.yaml:986:    The EEG and iEEG series are labelled volts but hold values of about +/- 150 and +/- 240 (1st to 99th
boran-2019-01.yaml:1006:    samples, 44 trials of 8 s at 32 kHz, and its timestamps match the first 44 trials. The EEG and iEEG
ls: cannot access 'docs': No such file or directory
ls: cannot access 'questions': No such file or directory
```

**Agent calls Bash**

```bash
for p in python3 /usr/bin/python3 $(ls -d /opt/hostedtoolcache/Python/*/x64/bin/python3 2>/dev/null) ; do echo $p; $p -c 'import numpy,scipy,pandas;print(numpy.__version__)' 2>&1 | tail -1; done; which uv pip pip3; sed -n 1,78p sternberg.py | grep import; python3 -m venv $TMPDIR/v && timeout 300 $TMPDIR/v/bin/pip install -q numpy scipy pandas 2>&1 | tail -3
```

```
python3
ModuleNotFoundError: No module named 'numpy'
/usr/bin/python3
ModuleNotFoundError: No module named 'numpy'
/opt/hostedtoolcache/Python/3.11.18/x64/bin/python3
ModuleNotFoundError: No module named 'numpy'
/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3
ModuleNotFoundError: No module named 'numpy'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
ModuleNotFoundError: No module named 'numpy'
/opt/hostedtoolcache/Python/3.14.11/x64/bin/python3
ModuleNotFoundError: No module named 'numpy'
/opt/hostedtoolcache/Python/3.15.3/x64/bin/python3
ModuleNotFoundError: No module named 'numpy'. Did you mean: 'runpy'?
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip3
from __future__ import annotations
import re
from concurrent.futures import ThreadPoolExecutor
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
timeout 200 $TMPDIR/v/bin/pip install -q h5py remfile requests 2>&1 | grep -v notice | tail -3; sed -i 's/range(60)/range(40)/' $TMPDIR/t.py; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; time timeout 150 $TMPDIR/v/bin/python -I $TMPDIR/t.py "$PWD" 2>&1 | grep -v -i warning | tail -20
```

```
SD 167 ms 100.0 100.0
SD 200 ms 100.0 100.0
SD 250 ms 100.0 100.0
FWHM 1000 ms 100.0 100.0
a {'V_fixation': np.float64(0.416), 'D_fixation': np.float64(5.447), 'V_fixation, kernel inside': np.float64(0.524), 'D_fixation, kernel inside': np.float64(4.902), 'V_encoding': np.float64(0.433), 'D_encoding': np.float64(5.127), 'V_maintenance': np.float64(0.491), 'D_maintenance': np.float64(5.551), 'V_retrieval_a': np.float64(0.502), 'D_retrieval_a': np.float64(5.529), 'V_retrieval_b': np.float64(0.492), 'D_retrieval_b': np.float64(5.886)}
b {'V_fixation': np.float64(2.896), 'D_fixation': np.float64(37.274), 'V_fixation, kernel inside': np.float64(3.603), 'D_fixation, kernel inside': np.float64(32.036), 'V_encoding': np.float64(2.767), 'D_encoding': np.float64(32.955), 'V_maintenance': np.float64(2.918), 'D_maintenance': np.float64(34.465), 'V_retrieval_a': np.float64(3.259), 'D_retrieval_a': np.float64(35.517), 'V_retrieval_b': np.float64(3.188), 'D_retrieval_b': np.float64(37.805)}
  Z = Z / np.abs(Z)
  Z = Z / np.abs(Z)
  Z = Z / np.abs(Z)
  Z = Z / np.abs(Z)
3 P-hat-2 {'maintenance': [0.02, 0.05, 0.9, 0.18], 'encoding': [0.1, 0.05, 1.0, 0.08]}
3 P-hat-2, matched counts {'maintenance': [0.02, 0.05, 0.9, 0.2], 'encoding': [0.1, 0.05, 0.98, 0.08]}
5 P-hat-2 {'maintenance': [0.02, 0.05, 0.9, 0.18], 'encoding': [0.08, 0.05, 1.0, 0.08]}
5 P-hat-2, matched counts {'maintenance': [0.02, 0.05, 0.92, 0.15], 'encoding': [0.05, 0.05, 0.95, 0.05]}

real	0m4.620s
user	0m8.173s
sys	0m2.114s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np, sternberg as S
from concurrent.futures import ProcessPoolExecutor
def f(s):
    rng=np.random.default_rng(s); o=[]
    us=[dict(bins=rng.poisson(rng.uniform(1,8)*.02,(48,400)),correct=np.ones(48,bool),set_size=np.repeat([4,6,8],16)) for _ in range(250)]
    for k in ("SD 200 ms","FWHM 1000 ms"):
        for sc in 'ab':
            d=S.speed_distance(S.dpca(S.dpca_input(S.dpca_rates(us,k,sc)),15,.0025)[0])
            o.append([d['V_fixation']/d['V_maintenance'],d['V_fixation, kernel inside']/d['V_maintenance']])
    return o
if __name__=='__main__':
    with ProcessPoolExecutor(3) as ex: r=np.array(list(ex.map(f,range(18))))
    print("rows SD200 a,b, FWHM a,b; cols fix/maint, inside/maint"); print(r.mean(0).round(3)); print((r.std(0)/18**.5).round(3))
E
time timeout 120 $TMPDIR/v/bin/python -I $TMPDIR/e.py "$PWD"
```

```
rows SD200 a,b, FWHM a,b; cols fix/maint, inside/maint
[[0.942 1.066]
 [0.95  1.089]
 [0.761 0.964]
 [0.793 0.984]]
[[0.026 0.034]
 [0.021 0.03 ]
 [0.019 0.025]
 [0.026 0.032]]

real	0m44.752s
user	2m47.658s
sys	0m2.116s
```

**Agent**

# Verifier report, round 2: boran-2019-01

I read the saved outputs, the record, the claims file and the paper text. I also ran the revised helpers on synthetic data. I did not re-run any notebook. The claims file has 36 claims and the record has 36 outcomes: 18 reproduced, 10 partially reproduced, 7 not reproduced, 1 blocked.

**Main open problem.** The four dPCA outcomes (fig4a, fig4b, fig4c, figs3d) do not come from a completed run of the submitted notebook.
- The README and the record's responses say the numbers come from a development run on cached data. The final run was cut off, and cell 1 was edited afterwards.
- The dPCA notebook does not say this, and neither do the notes or deviations of those four outcomes.
- I can confirm only that the outcomes follow from the saved outputs. The notebook needs one complete run before they count as verified.

## 1. Outcomes and assumptions

I agree with all 36 stated outcomes, with these qualifications.

| Claim | Qualification |
|---|---|
| fig4a, fig4b, fig4c, figs3d | Conditional on a complete run, as above. |
| fig4b and fig4c | They rest on opposite z-score readings. fig4b is partial only with (b), and fig4c is reproduced only with (a). No single dPCA run gives both, and neither the notebook nor the record says so. |
| fig6-power-unchanged (not reproduced) | I said partially reproduced in round 1. The criterion has no partial outcome, so I accept the author's reading. It fails by one subject. |
| fig5-subject1-plv (partial) | The criterion gives "partial" when the Pz parts hold and Fz fails. Under the adopted averaged tapers, a Pz part (the maximal pair) fails. Only per-taper PLV meets the partial rule literally, and the record should say so. |
| neurons-recorded (partial) | The criterion does not define a partial outcome. The reason given is acceptable. |
| fig2c (reproduced) | Holds in one of four selection/test combinations. |

**Outcomes marked `assumed: true`**
- **fig4b, kernel SD 200 ms:** stated and reasonable.
  - The FWHM 1000 ms exception may be partly an edge effect. On constant-rate noise, the renormalized kernel gave a whole-fixation speed of about 0.79 of maintenance (0.95 at SD 200 ms). The data give 0.96.
  - The z-score choice also decides this outcome. It is stated.
- **fig6-plv-maintenance-over-encoding, averaged tapers:** stated and reasonable.
- **fig6-power-unchanged, correct trials and 4 to 30 Hz:** stated and reasonable. Correct trials give subject 1 the 116 trials of table S2.
- **soz-plv-no-difference, averaged tapers:** reasonable but incomplete. The outcome also rests on the band definition. With averaged tapers and the workload band, the smallest P is 0.0385, 0.0215 and 0.0320 for all trials, 1 to 40 Hz (PLV notebook, cell 18).

## 2. Sentences the outputs do not support

**Notebooks**
- **dPCA, cell 15:** "the fixation speed (0.45, or 0.52 for the part whose smoothing window lies inside the trial) is below maintenance (0.63) under every kernel". This fails for the inside part at FWHM 1000 ms (0.352 against 0.334, 2000 runs).
- **dPCA, cell 15:** "That part of the earlier result came from zero padding." No printed output shows the earlier result.
- **dPCA, cell 14:** "with 200 runs in most (not with SD 167 ms, P = 0.22)". It also fails without regularization at SD 200 ms (P = 0.1999).
- **PLV, cell 16:** "so the outcome is partial under all of them". Readings with 5 or 6 subjects do not meet the partial rule (seven or nine). Cell 26 says "the same or not met", which is correct.
- **PLV, cell 16:** the adopted power reading "is one of a minority". This is true of all 24 readings. Among the 12 with the adopted averaged tapers, 9 fail, so it is in the majority there.
- **PLV, cells 19 and 26, and main, cell 90:** they name only the tapers as deciding the SOZ result. The band also matters.
- **Main, cell 60:** "With the PLV the Methods define, values are in the paper's range (0.47 to 0.88)". The Methods do not define the taper handling, and table S1 runs from 0.40 to 0.85.
- **Main, cell 92 (Summary):** "+/- 240". Cell 53 prints -222.8 and 204.7 for the iEEG.

**README**
- The table and numbers are supported. I cannot check the run times.

**Attempt record**
- **figs3d deviation:** "no regularization" is wrong. Cell 17 uses the adopted fit, which has cross-validated regularization.
- **fig4b, fig4c, soz and fig6-plv-all-subjects:** the notes and findings repeat the problems above, except that the fig6-plv-all-subjects note is supported. The voltage finding also repeats "+/- 240".
- **fig3-probe-onset deviation:** "55 to 78%". The highest printed value is 0.77.
- **fig3e note:** it omits that the reproducing reading is the unpaired test. The paired test gives 46 neurons, outside 41 ± 4.1.
- **fig2c note:** it omits that the unpaired selection with the cluster test also makes amygdala significant (P = 0.045).
- **Findings with no printed output:**
  - the Probe stage "carries the next trial's number"
  - the G-Node deposit "holds the same zeros"
  - the subject 2 session 5 timestamps match the first 44 trials

**My round-1 reasons.** They are stated in my words, shortened, with outcomes and agreement flags correct. Two omissions matter:
- B15, on the individual band, is missing from the encoding, power and gradient reasons.
- The fig3-probe-onset reason drops that the button-aligned peak was higher for window (b) (P = 0.014).

**Claims file, reported and not corrected**
- The Results and the Methods define the individual band differently. Table S1 labels the significant-PLV band "Individual PLV frequency band", which supports the claims file's reading. My B15 is therefore weaker than I put it.
- The sfc criterion lists N = 94 ± 9.4 but does not judge it. The attempt has 121, outside tolerance.
- The fig2c 15% is still listed and not judged.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 SFC bias and estimator | Resolved. The notebook's P-hat-2 matches the written-out definition. In my test with equal coupling, encoding was no longer disadvantaged. |
| B2 edge padding | Resolved in code: a constant rate stays constant. A smaller opposite edge effect remains (see fig4b). |
| B3 kernel width, B4 angles and lambda | Resolved in code and saved outputs, pending the complete run. |
| B5 EEG electrodes | Resolved. |
| B6 SFC population | Resolved. My guess that it explained N = 94 was wrong. |
| B7 channel set | Resolved. Labels give 36 channels, not my 34, and no maximal pair changes. |
| B8 tapers | Resolved as a stated assumption. |
| B9 chance rates | Resolved. |
| B10 circular selection | Mostly resolved by the held-out test. For window (b), one half alone is not significant, and button-window coverage stays at 55 to 59%. |
| B11 missing units | Resolved. G-Node holds 39 more units, and the counts then match exactly with the fusiform units as entorhinal. |
| B12 decoding runs, B13 unnormalized fig4f | Resolved. The runs still reduced are stated. |
| B14 fig3e null | Resolved by disclosure. |
| B15 claims file | Band reading run. The record says a question is open, but I was not given the questions file. |

**What remains that bears on a conclusion**
1. Run the dPCA notebook in full through `tools/entry.py` and compare its numbers. Until then, state the provenance in the notebook and in the four outcomes.
2. State that fig4b and fig4c need opposite z-score readings.
3. Add the band definition to the assumption behind soz-plv-no-difference.
4. State that fig5-subject1-plv meets the partial rule literally only with per-taper PLV.
5. Correct the sentences in section 2. None of them changes an outcome.

## End of run

34 turns, 4 minutes, $3.15 at API prices, result: success.
