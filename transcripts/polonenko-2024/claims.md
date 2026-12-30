# polonenko-2024 · claims · run 52584657633

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^#+ .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md; ls -la paper; ls claims | wc -l; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1121-10.0034329.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls papers/datasets | grep -i polon; cat papers/datasets/polonenko-2024.yaml; grep -rl ds005340 --include=* . 2>/dev/null | grep -v '^./.git/' | head; sed -n 1,60p tools/claims_check.py
```

```
polonenko-2024.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1121/10.0034329
title: Fundamental frequency predominantly drives talker differences in auditory brainstem responses to
  continuous speech
datasets:
- archive: openneuro
  id: ds005340
  relation: primary
./paper/10.1121-10.0034329.txt
./targets/openneuro.json
./papers/manifest.yaml
./papers/match/openneuro-ds005340.yaml
./papers/datasets/polonenko-2024.yaml
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
[... 55 more lines not kept]
```

**Agent**

The paper text points to a supplement holding the mixed-effects model tables, and it isn't under `paper/`. I'll check what the registry records about it before deciding whether the stop rule applies.

**Agent calls Bash**

```bash
grep -n -B3 -A25 'polonenko-2024\|10.1121/10.0034329' papers/manifest.yaml; cat papers/match/openneuro-ds005340.yaml; grep -n -i 'suppl' .github/workflows/papers.yml tools/*.py docs/paper-first.md | head -60; git status --short; find . -iname '*0034329*' -not -path './.git/*'; grep -il 'supplement.*\(not available\|not supplied\|missing\|was not\|not read\|not under\)' claims/*.yaml | head -20
```

```
6617-    pdf: false
6618-    supplements: 0
6619-  openneuro-ds005340:
6620:  - doi: 10.1121/10.0034329
6621-    status: stored
6622-    version: as served by PubMed Central
6623-    source: PubMed Central (PMC11558516, open access JATS)
6624-    pdf: false
6625-    supplements: 0
6626-  openneuro-ds005385:
6627-  - doi: 10.3390/brainsci15060546
6628-    status: stored
6629-    version: as served by PubMed Central
6630-    source: PubMed Central (PMC12191227, JATS)
6631-    pdf: false
6632-    supplements: 0
6633-  openneuro-ds005408:
6634-  - doi: 10.1523/eneuro.0561-24.2025
6635-    status: stored
6636-    version: as served by PubMed Central
[... 80 more lines not kept]
```

**Agent**

Many earlier claims files mention an unread supplement. I'll see how they decided whether the results rested on it.

**Agent calls Bash**

```bash
for f in aimon-2019 aksenov-2026 allen-2026 bai-2025 banjac-2025 bressan-2026 bullock-2026 campbell-2023; do echo "== $f"; awk '/^#/{print;next}{exit}' claims/$f.yaml | grep -i -B2 -A4 supplement | head -30; done; sed -n 205,235p tools/notify.py; grep -n -i 'supplement' docs/*.md | head -40; git log --oneline | head -3
cd $TMPDIR && git clone -q https://github.com/polonenkolab/peaky_pitchshift 2>&1 | tail -3; cd peaky_pitchshift && git log -1 --format='%H %ci' && git ls-files && wc $(git ls-files | grep -E '\.(py|R|md|Rmd)$')
```

```
== aimon-2019
# Text read: the version of record (PMC6395010, open access), as JATS XML flattened to text under
# paper/: main text, Methods, the legends of Figures 1 to 8, of S1 to S29 Figs and of S1 to S7
# Movies. The supplementary figures and movies were not supplied; their legends were read. S1 Data
# (paper/10.1371-journal.pbio.2006732.supp-pbio.2006732.s037.xlsx, the numbers behind S2, S7, S8,
# S14B and S14C, S22 and S23 Figs, per fly) was supplied and read at the check. No PDF was
# supplied. The reference list is empty in the extracted text, so reference 26 (the two-photon data
# of Mann and colleagues) cannot be identified from it. The paper reports no statistical test; its
== aksenov-2026
# flattened to paper/10.1016-j.neuroimage.2025.121676.txt). Main text, Methods, Table 1 and
# the legends of Figures 1 to 5. No PDF was supplied, so the figures were not seen. The
# supplement (Figures S1 to S4, and the "Supplement" the Results cite for the Lasso
# regression) is not under paper/ and was not read. Only one finding rests on it (Figure
# S4, claim figs4-no-total-synchronization), and the main text states that finding; its
# statistics are not in the main text.
#
--
# units; PO2 and the seven bands) for the 43 experiments; the dandiset (86 NWB assets, 0.03
# GB) is described as the data for reproducing this paper's analysis. Whether it holds the
# processed series, the raw signals, or MUA is the author's to find. Supplementary
[... 244 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/peaky_pitchshift; cat README.md code_analysis/statistics_lmer.Rmd code_analysis/analysis_eeg.py
```

```
# peaky_pitchshift code
This repository is the code for the article "Fundamental frequency predominantly drives talker differences in auditory brainstem responses to continuous speech" by Polonenko & Maddox (2024).

Jasa-EL: Melissa J. Polonenko, Ross K. Maddox; Fundamental frequency predominantly drives talker differences in auditory brainstem responses to continuous speech. JASA Express Lett. 1 November 2024; 4 (11): 114401. https://doi.org/10.1121/10.0034329

BioRxiv: 2024.07.12.603125; doi: https://doi.org/10.1101/2024.07.12.603125

The EEG-BIDS format data for the paper are available on OpenNeuro: [https://openneuro.org/datasets/ds005340/versions/1.0.4]

### Abbreviations
- f0: fundamental frequency
- ABR: auditory brainstem response

### Pre-requisite libraries
- `mne`
- `expyfun`
- `parselmouth`
- `cochlea`

## Code descriptions
[... 659 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/peaky_pitchshift; cat code_analysis/compile_peaks.py
```

```
# -*- coding: utf-8 -*-
"""
Created on Fri Jun  7 17:07:42 2024

@author: mpolonen
"""

import numpy as np
import pathlib
import scipy.signal as sig
from expyfun.io import read_hdf5, write_hdf5
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

plt.ion()

src = pathlib.Path(__file__).parents[0].resolve().as_posix()

# %% parameters
[... 423 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/peaky_pitchshift; cat code_analysis/peak_picker_code_pitch2.py; diff code_analysis/peak_picker_code_pitch.py code_analysis/peak_picker_code_pitch2.py | head -150
```

```
# -*- coding: utf-8 -*-
"""
Created on Fri May 24 14:42:38 2024

@author: mpolonen

NOTE: can be used to pick waves I, III, V for both regressors (pulses, anm)
Gives peak and trough amplitudes and latencies, as well as the overall
peak-trough amplitude
Best for plotting chosen peaks on waveforms!
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from expyfun.io import write_hdf5, read_hdf5
import scipy.signal as sig
import datetime
import json
import pathlib
[... 328 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/peaky_pitchshift; sed -n 1,330p code_analysis/analysis_plotting.py
```

```
# -*- coding: utf-8 -*-
"""
Created on Mon Jun  3 09:08:26 2024

@author: mpolonen
"""
import numpy as np
import pathlib
import scipy.signal as sig
from expyfun.io import read_hdf5, write_hdf5
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from scipy import stats
from statsmodels.stats.multitest import fdrcorrection
import copy
plt.ion()

src = pathlib.Path(__file__).parents[0].resolve().as_posix()
# %% parameters
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/peaky_pitchshift; cat code_model/amp_models.py code_model/create_model.py code_analysis/peak_picker_code_pitch2_model.py
```

```
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Mar 10 18:49:13 2021

@author: tom, tong, melissa
"""
# TODO: Correct M1, M3, M5 (probably just scale by 43/401)
# TODO: Test and verify
import numpy as np
import cochlea
from mne.filter import resample
from joblib import Parallel, delayed
import ic_cn2018 as nuclei
import re


def findstring(ref, check):
    r = re.compile("(?:" + "|".join(check) + ")*$")
    if r.match(ref) is not None:
[... 704 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/peaky_pitchshift; sed -n 330,601p code_analysis/analysis_plotting.py; cat code_stimuli/stimulus_isi.py; cat code_analysis/power_analysis.Rmd | head -60; sed -n 1,197p code_stimuli/code_pitchshift_USE.py
```

```
plt.ylim(0, 10000)
    plt.yticks(np.arange(0, 12000, 2000), np.arange(0, 12, 2))
    plt.xticks(np.arange(0, 1.2, 0.1))
    plt.xlim(xmin, xmax)
    plt.gca().spines[['right', 'top']].set_visible(False)
    if ai == 0:
        plt.gca().set_xticklabels([])
    # else:
        # plt.xlabel('Time (s)')

fig.text(0.505, 0.66, 'Frequency (kHz)', ha='left', va='center', rotation=90)
fig.text(0, 0.66, 'Amplitude (AU)', ha='left', va='center', rotation=90)
fig.text(0.25, 0.33, 'Time (s)', ha='center', va='bottom')
fig.text(0.75, 0.33, 'Time (s)', ha='center', va='bottom')
fig.text(0.75, 0.66, 'Yellow = higher amplitude', ha='center', va='bottom')

# eLife m/f abrs
xmin, xmax = -2, 13
ylims = [[-.13, .13], [-.075, .074]]
# ymin, ymax = -.13, .13
[... 630 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json | head -230; grep -n 'with_labels\|with_inputs\|elsewhere' docs/protocol.md | head -40; sed -n '/^### 4\. Data/,/^### 5/p' docs/protocol.md | head -5; sed -n 60,140p tools/claims_check.py
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
    "dataset": {
      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
      "type": "object",
      "additionalProperties": false,
      "required": [
[... 278 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/"\$defs"/,$p' schemas/claims.schema.json; cd $TMPDIR/peaky_pitchshift; cat code_stimuli/make_clicks.py; sed -n 1,135p code_stimuli/pip_trains_rme.py; cat code_stimuli/combine_slices.py; grep -n 'polarity\|invert\|\*= -1\|-1' code_experiment/exp_peaky_pitch.py | head -20; cat code_model/ic_cn2018.py
```

```
"$defs": {
    "expected": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "quantity",
        "value"
      ],
      "properties": {
        "quantity": {
          "type": "string"
        },
        "value": {
          "type": "number"
        },
        "tolerance": {
          "type": "number",
          "minimum": 0
        },
        "unit": {
[... 420 more lines not kept]
```

**Agent calls Bash**

```bash
head -60 claims/bressan-2026.yaml; grep -l '^dataset:' claims/*.yaml | wc -l; ls claims | wc -l; grep -B3 -A12 'with_inputs' claims/*.yaml | head -60
```

```
# Claims for Bressan, Long, Jiang et al. (2026) on dandiset 001790.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: paper/10.1177-0271678x261492627.txt. It opens with the version of record's abstract
# (J Cereb Blood Flow Metab, doi:10.1177/0271678x261492627), followed by the full text of the
# bioRxiv preprint posted June 3, 2026 (doi:10.64898/2026.05.31.729102), with Introduction,
# Materials and Methods, Results, Discussion and figure legends. All claims are from the
# preprint. The version of record's body was not read. Its abstract differs from the preprint in
# two places (it says the effect spans "superficial" cortical regions and drops the statement
# that the effect lasted beyond 24 hours), and it gives 30% for the GENUS against Control
# difference at 30 min where the preprint's Results give 33%. No claim comes from that abstract.
# No PDF was supplied. Equations in the Methods are garbled in the text (the BFI formula, the
# definitions of the response variables, the model formulas' operators and the confidence
# interval formula); the readings used are stated where they matter.
#
# Missing. The supplement (Supplementary Tables ST1 to ST8, Supplementary Figures S1 to S11) is
# not in the text. The main results and their numbers are in the Results and legends, so claims
# are written; the claims that rest on the supplement (VOP across the stimulation hour, S6;
# whisking, S7; isoflurane, S11) are taken from the sentences of the Results that describe them,
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p.py <<'E'
import itertools
from math import comb
# exact signed-rank n=15
c={0:1}
for r in range(1,16):
    d=dict(c)
    for k,v in c.items(): d[k+r]=d.get(k+r,0)+v
    c=d
p=[2*sum(v for k,v in c.items() if k<=w)/2**15 for w in (10,28,44)]
print(p,[p[0]*3,p[1]*1.5,p[2]])
# exact MWU 11,15 U=118 (upper tail)
from functools import lru_cache
@lru_cache(None)
def f(u,m,n):
    if u<0: return 0
    if m==0 or n==0: return int(u==0)
    return f(u-n,m-1,n)+f(u,m,n-1)
print(2*sum(f(u,11,15) for u in range(118,166))/comb(26,11))
E
python3 $TMPDIR/p.py
cat > claims/polonenko-2024.yaml <<'E'
# Claims for Polonenko & Maddox (2024), JASA Express Letters 4(11), 114401.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC11558516, open access JATS,
# flattened to paper/10.1121-10.0034329.txt), with main text, Methods and the legends of Figures 1
# to 4. No PDF was supplied, so no figure was seen; no value below is read off a figure.
#
# Missing. The supplement was not supplied and was not read. By the paper it holds the ABRs of each
# participant with the picked wave V peaks marked (one figure per f0), and the tables of the linear
# mixed-effects models of wave V amplitude and latency. Claims are written all the same, because the
# Results print the models' estimates, standard errors and p-values for every effect claimed except
# one: the slopes of amplitude and latency on f0, of which the Results print only the sign and
# p < 0.001 (claims fig3b-amplitude-falls-with-f0 and fig3b-latency-rises-with-f0, which therefore
# have no expected value). The Methods give the models and the paper's code runs them.
#
# Code read: github.com/polonenkolab/peaky_pitchshift at commit
# 052235eaf000754ef1899ab59ad8398b0d439568. It holds the stimulus, experiment, model and analysis
# scripts; no data, no picked peaks and no printed model output. Used below, by file name:
# analysis_eeg.py (preprocessing, ABR derivation), compile_peaks.py (automatic and hand-picked
# peaks), peak_picker_code_pitch2.py (the hand picker), analysis_plotting.py (correlations, wave V
# ratios, figures), statistics_lmer.Rmd (mixed models), stimulus_isi.py (Figure 2), create_model.py,
# amp_models.py and ic_cn2018.py (modeled ABRs). The dataset's files were not looked at.
#
# Data the paper used. 15 adults (19 to 35 years, 5 male and 10 female, normal hearing), one
# session each. EEG at 10 kHz, two bipolar channels (Fz to each earlobe). Stimuli in 10 s trials,
# played diotically at 65 dB pe SPL. Nine conditions: clicks at 123, 150 and 183 per s (5 min, 30
# trials each), and peaky speech from a male narrator (The Alchemyst, natural f0 123 Hz) and a
# female narrator (A Wrinkle in Time, natural f0 183 Hz), each at mean f0 of 123, 150 and 183 Hz
# (20 min, 120 trials per condition). The code calls these low, mid and high. Also needed: the time
# of every click and glottal pulse (the regressors), the trial triggers and, for the modeled ABRs,
# the audio. Figure 1(b) and one test also use 11 participants of Polonenko and Maddox (2021).
#
# METHODS COMMON TO THE CLAIMS. Criteria refer to these by letter.
# A. ABR derivation (Methods, Preprocessing and ABR derivation). Raw EEG filtered 150 to 2000 Hz
#    with a first-order causal Butterworth bandpass, and with 5 Hz wide second-order IIR notches at
#    odd multiples of 60 Hz. The highest notch is not in the Methods; the code uses 60, 180, 300 and
#    420 Hz. Epochs of 12 s (10 s trial, 1 s before and after). Regressor is a train of unit
#    impulses at the click or glottal pulse times, zero-padded by 1 s at each end. Clicks by cross
#    correlation, speech by deconvolution, in the frequency domain; each trial weighted by its
#    inverse variance over the sum of the inverse variances of the condition's trials; the two
#    channels averaged. From analysis_eeg.py, where the Methods are silent: the speech numerator is
#    the weighted sum over trials and the denominator the mean over trials of the regressor's power;
#    the click cross correlation is divided by the mean number of clicks per trial and is computed
#    for each ear's click train, then averaged over ears; pulse times are corrected for clock drift
#    from the start and end triggers (9.98 s apart).
#    Two differences between Methods and code. (1) The code filters the raw EEG at 1 to 2000 Hz,
#    derives the ABRs, and applies the 150 to 2000 Hz filter to them afterwards. The filters are
#    linear, so only the trial weights change. The Methods are the main result, the code a variant.
#    (2) The Methods correct a 0.9 ms tubing delay; the code computes 11 inches over 343 m/s, which
#    rounds to 0.8 ms. This moves all latencies alike and changes no claim here.
# B. Wave V measure (Methods, Statistical analyses). Amplitude is the most prominent wave V peak
#    minus its following trough; latency is that of the peak. The authors picked both by eye with
#    peak_picker_code_pitch2.py, in two passes ("mp" and "mjp"); statistics_lmer.Rmd uses the
#    second, and the Figure 3(b) code averages the two. The rule is not written down and the picks
#    are not in the paper or its repository. OPEN. Readings, named before the analysis:
#      (B1) the authors' second-pass picks ("mjp"), if the dataset holds them;
#      (B2) the paper's own automatic picker (compile_peaks.py), the maximum and the minimum of the
#           ABR from 6.5 to 10 ms, latency at the maximum;
#      (B3) the maximum from 6.5 to 10 ms, and the lowest point after it up to 12 ms. This follows
#           the Methods' "following trough"; 12 ms is the end of the paper's waveform window.
#    B1 is the paper's own measure and is the one to adopt if it is available. Without it, B3 is
#    nearest to the Methods' wording.
# C. Mixed models (Methods, Statistical analyses; statistics_lmer.Rmd). lme4 and lmerTest, one model
#    for amplitude in nV and one for latency in ms, over 135 values (15 participants, 3 stimuli, 3
#    rates), value ~ stimulus * rate + (1 | participant). The Methods do not give the coding of the
#    terms; the code does: rate is a number, in Hz minus 150, and stimulus is a factor with male
#    speech as the reference. So the stimulus terms are differences from male speech at 150 Hz. The
#    p-values are those of lmerTest's summary (its default, Satterthwaite).
#
# Notes on the text that bear on the claims.
# - The Results call the changes of click and speech ABRs with rate "similar" but print p < 0.001
#   for both slope differences. An amplitude difference of 0.32 with SE 0.21 nV/Hz gives t of about
#   1.5, p of about 0.13, which does not fit p < 0.001. See fig3b-click-slopes-similar.
# - In analysis_plotting.py the loop that prints the correlation medians has its two labels
#   exchanged: the array's first entry is even/odd, and it is printed as "m/f". If the medians in
#   the Results were copied from that print, the male/female and split-half values are exchanged.
#   The text alone cannot settle this. See the two fig3a-correlation claims.
# - The reported tests fit their p-values: with 15 pairs, W of 10, 28 and 44 give exact two-sided p
#   which, FDR-corrected over the three f0s, are 0.008, 0.109 and 0.389.
# - The paper states no alpha. Where a criterion needs one, 0.05 is used; the paper treats adjusted
#   p = 0.008 as significant and 0.109 as not.
# - Tolerances. Where the paper prints a standard error, it is the tolerance (the paper's own
#   uncertainty). Otherwise 10% of the value.
schema_version: 2
paper: doi:10.1121/10.0034329
claims:
- id: fig1b-natural-ratio
  statement: At the narrators' natural f0, wave V of the ABR to male-narrated speech (123 Hz) is
    1.80 ± 0.14 (mean ± SE) times as large as that to female-narrated speech (183 Hz).
  source: Results, The talker effect on speech ABRs is replicated at natural f0, paragraph 1; Figure
    1(b), right
  quote: the responses to male-narrated speech were earlier and 1.80 ± 0.14 [mean ± standard error
    (SE)] times larger than for female-narrated speech
  expected:
  - quantity: mean over participants of the male/female wave V amplitude ratio at natural f0
    value: 1.80
    tolerance: 0.14
  criterion: ABRs by method A for unshifted speech (male at 123 Hz, female at 183 Hz). The ratio is
    taken per participant, then averaged over the 15 participants (analysis_plotting.py). How the
    amplitude of this ratio is measured differs between sources. The readings are (a) the maximum
    minus the minimum of the ABR between 2 and 12 ms, as analysis_plotting.py computes it; (b) the
    picked wave V peak-to-trough amplitude, as the Methods imply, under the readings of B.
    Reproduced when the mean ratio is within tolerance under one reading. Partially reproduced when
    no reading gives that but the mean ratio exceeds 1 by more than its SE under all of them.
- id: fig1b-natural-male-earlier
  statement: At natural f0 the response to male-narrated speech is earlier than that to
    female-narrated speech.
  source: Results, The talker effect on speech ABRs is replicated at natural f0, paragraph 1; Figure
    1(b), right
  quote: They showed similar canonical morphologies, but the responses to male-narrated speech were
    earlier
  criterion: The paper shows this on the grand average ABRs of Figure 1(b) and reports no latency
    and no test for it. The wave V latency (method A, then B) of male speech at 123 Hz is compared
    with that of female speech at 183 Hz. The readings are (a) on the grand average waveforms, as in
    the figure; (b) the mean over participants of the individual latencies. Reproduced when the male
    latency is shorter under both; the difference is reported in ms.
- id: fig1b-ratio-as-in-previous-work
  statement: The male/female wave V ratio at natural f0 (1.80) does not differ significantly from the
    ratio of 1.98 ± 0.10 found with the same stories in earlier recordings from 11 participants.
  source: Results, The talker effect on speech ABRs is replicated at natural f0, paragraph 1; Figure
    1(b), left and right
  quote: The male/female wave V difference was similar to the 1.98 ± 0.10 ratio from previous ABRs
    using the same narrated stories ( Polonenko and Maddox, 2021 ) (Mann-Whitney U test, M = 118, p =
    0.069)
  statistics:
  - test: Mann-Whitney U test
    statistic: M = 118
    p: 0.069
    n: 11 participants of the previous study and 15 of this one
  data: with_inputs
  depends_on:
  - fig1b-natural-ratio
  expected:
  - quantity: mean male/female wave V amplitude ratio in the previous study
    value: 1.98
    tolerance: 0.10
  criterion: Needs the 11 participants' ABRs to the same two stories from Polonenko and Maddox
    (2021), which this paper cites and does not say where to find; the code loads them from a file
    (exp_elife2_data.hdf5) that is not in its repository. They are filtered at 150 to 2000 Hz as in
    A (analysis_plotting.py) and the ratio measured as in fig1b-natural-ratio. A claim of absence,
    judged on the paper's test, a two-sided Mann-Whitney U test of the 11 against the 15 ratios.
    Reproduced when p is 0.05 or more, not reproduced when it is below; the two mean ratios and
    their difference are reported either way.
- id: fig3a-correlation-male-female
  statement: At matched mean f0, the ABR waveforms to male- and female-narrated speech are highly
    correlated over 2 to 12 ms, with median coefficients of 0.89, 0.89 and 0.80 at 123, 150 and 183
    Hz.
  source: Results, Measured ABRs to the same mean f0 or rate are similar, independent of talker,
    paragraph 1; Figure 3(a)
  quote: Over latencies 2–12 ms, the median correlation coefficients between the male/female responses
    for 123, 150, and 183 Hz were high at 0.89, 0.89, and 0.80, respectively
  expected:
  - quantity: median male/female correlation, 123 Hz
    value: 0.89
    tolerance: 0.089
  - quantity: median male/female correlation, 150 Hz
    value: 0.89
    tolerance: 0.089
  - quantity: median male/female correlation, 183 Hz
    value: 0.80
    tolerance: 0.08
  criterion: ABRs by method A. Per participant and f0, the Pearson correlation of the male and female
    ABRs from 2 to 12 ms (Methods, Statistical analyses), and the median over the 15 participants.
    The Methods do not say how each narrator's ABR is formed for this. analysis_plotting.py averages
    the ABRs derived separately from the odd and the even trials; the plain reading is the ABR from
    all trials. Readings (a) the code's and (b) all trials. Reproduced when all three medians are
    within tolerance under one reading, partially reproduced when one or two are. The print loop of
    the code has its labels exchanged (top of this file), so the medians are also compared with the
    split-half values of fig3a-correlation-split-half. A match with those instead is reported and
    is not a reproduction of the claim as printed.
- id: fig3a-correlation-split-half
  statement: The male/female correlations are lower than null split-half correlations (medians 0.96,
    0.93 and 0.83 at 123, 150 and 183 Hz) only at the lowest f0, 123 Hz; at 150 and 183 Hz they do
    not differ significantly.
  source: Results, Measured ABRs to the same mean f0 or rate are similar, independent of talker,
    paragraph 1
  quote: which were only significantly lower than the median null split-half correlations for the lowest
    f0 (123, 150, and 183 Hz, medians 0.96, 0.93, and 0.83, Wilcoxon signed-rank test values W = 10,
    28, and 44, and FDR-adjusted p values 0.008, 0.109, and 0.389 respectively)
  statistics:
  - about: male/female against split-half correlations, 123 Hz
    test: Wilcoxon signed-rank test
    statistic: W = 10
    p: 0.008
    corrected: FDR (Benjamini-Hochberg)
    n: 15 participants
  - about: male/female against split-half correlations, 150 Hz
    test: Wilcoxon signed-rank test
    statistic: W = 28
    p: 0.109
    corrected: FDR (Benjamini-Hochberg)
    n: 15 participants
  - about: male/female against split-half correlations, 183 Hz
    test: Wilcoxon signed-rank test
    statistic: W = 44
    p: 0.389
    corrected: FDR (Benjamini-Hochberg)
    n: 15 participants
  depends_on:
  - fig3a-correlation-male-female
  expected:
  - quantity: median split-half correlation, 123 Hz
    value: 0.96
    tolerance: 0.096
  - quantity: median split-half correlation, 150 Hz
    value: 0.93
    tolerance: 0.093
  - quantity: median split-half correlation, 183 Hz
    value: 0.83
    tolerance: 0.083
  criterion: The null correlations are between ABRs from even and from odd trials, each half with the
    same number of male and female trials (Methods, Statistical analyses). As in analysis_eeg.py and
    analysis_plotting.py, trials of a condition are split in order of presentation, an ABR is
    derived by method A for each narrator and half, the two narrators' ABRs are averaged within each
    half, and the two halves are correlated from 2 to 12 ms. Per f0, a two-sided Wilcoxon signed-rank
    test over participants of these against the male/female correlations of
    fig3a-correlation-male-female, with Benjamini-Hochberg FDR over the three f0s. Reproduced when,
    at 123 Hz, adjusted p < 0.05 with the male/female correlations lower, adjusted p is 0.05 or more
    at 150 and at 183 Hz, and the three medians are within tolerance. Partially reproduced when the
    pattern of tests holds and a median is outside tolerance. If the 123 Hz difference is significant
    in the other direction, the claim is not reproduced and the exchanged labels in the code are
    named as a possible cause.
- id: matched-f0-reduces-talker-difference
  statement: Giving the two narrators the same mean f0 removes much of the difference between the ABRs
    to male- and female-narrated speech seen at their natural f0, leaving small differences.
  source: Results, Measured ABRs to the same mean f0 or rate are similar, independent of talker,
    paragraph 1 (last sentence); Figures 1(b) and 3
  quote: Thus, matching the mean f0 reduced much of the previous differences between male and female ABRs
    ... but some small differences remained
  depends_on:
  - fig1b-natural-ratio
  criterion: The paper compares Figure 1(b) with Figure 3 and names no test and no size for "much".
    Wave V amplitude and latency by methods A and B. The natural difference is male at 123 Hz against
    female at 183 Hz; the matched differences are male against female at each of 123, 150 and 183 Hz.
    Two readings of the difference in amplitude are (a) the mean over participants of male minus
    female, in nV; (b) the mean male/female ratio, as in fig1b-natural-ratio. Latency is compared
    in ms. Reproduced when, under both readings, the matched amplitude difference (for the ratio,
    its distance from 1) and the matched latency difference are smaller in size than the natural ones
    at all three f0s. Partially reproduced when this holds for amplitude or for latency only. The
    percentage of the natural difference that is removed is reported.
- id: fig3b-male-larger
  statement: With matched mean f0, wave V to male-narrated speech is still slightly larger than to
    female-narrated speech, by 16.3 ± 5.1 nV.
  source: Results, Measured ABRs to the same mean f0 or rate are similar, independent of talker,
    paragraph 1; Figure 3(b), left
  quote: male speech wave V peak amplitudes were larger (16.3 ± 5.1 nV, p = 0.002)
  statistics:
  - test: linear mixed-effects regression, male against female speech
    p: 0.002
    n: 15 participants
  expected:
  - quantity: male minus female wave V amplitude (mixed model)
    value: 16.3
    tolerance: 5.1
    unit: nV
  criterion: Methods A and B, then the amplitude model of C. The value is minus the coefficient of
    female speech, the difference at 150 Hz. Reproduced when it is within tolerance and has p < 0.05
    with male larger. Partially reproduced when the test holds and the value is outside tolerance.
- id: fig3b-male-earlier
  statement: With matched mean f0, wave V to male-narrated speech is still slightly earlier than to
    female-narrated speech, by 0.17 ± 0.03 ms.
  source: Results, Measured ABRs to the same mean f0 or rate are similar, independent of talker,
    paragraph 1; Figure 3(b), right
  quote: and earlier (−0.17 ± 0.03 ms, p < 0.001) than the female peaks
  statistics:
  - test: linear mixed-effects regression, male against female speech
    p: 0.001
    p_relation: "<"
    n: 15 participants
  expected:
  - quantity: male minus female wave V latency (mixed model)
    value: -0.17
    tolerance: 0.03
    unit: ms
  criterion: Methods A and B, then the latency model of C. The value is minus the coefficient of
    female speech, the difference at 150 Hz. Reproduced when it is within tolerance and has p < 0.05
    with male earlier. Partially reproduced when the test holds and the value is outside tolerance.
- id: fig3b-talker-difference-largest-at-150
  statement: The remaining difference between the narrators' wave V is largest at the middle f0, 150
    Hz; at 123 and 183 Hz their peaks are more alike in size.
  source: Results, Measured ABRs to the same mean f0 or rate are similar, independent of talker,
    paragraph 1; Figure 3(b); Discussion, Talker differences remain after matching mean f0
  quote: than the female peaks, especially at 150 Hz f0, but were more similarly sized for 123 and 183
    Hz f0s
  criterion: The paper reports no test for this; it is read from the means of Figure 3(b). Methods A
    and B, then the mean over participants of male minus female amplitude at each f0. Reproduced when
    the difference is largest at 150 Hz and positive there. The text says "sized", so amplitude
    decides; the Discussion says the responses were "larger and earlier" at the middle f0, so the
    latency differences are reported beside it.
- id: fig3b-amplitude-falls-with-f0
  statement: Wave V of the speech ABR becomes smaller with increasing f0.
  source: Results, Measured ABRs to the same mean f0 or rate are similar, independent of talker,
    paragraph 1; Figure 3(b), left
  quote: Peaks became smaller and later with increasing f0 (both p < 0.001)
  statistics:
  - test: linear mixed-effects regression, effect of f0 on amplitude
    p: 0.001
    p_relation: "<"
    n: 15 participants
  criterion: Methods A and B, then the amplitude model of C. The slope itself is only in the
    supplement, which was not read. The Results do not say which test of f0 the p-value is. The
    readings are (a) the coefficient of rate, which is the slope for male speech; (b) the main effect
    of rate in the model's ANOVA (lmerTest), which statistics_lmer.Rmd also prints and which takes in
    the clicks. Reproduced when amplitude falls with f0 for both narrators and the effect has p < 0.05
    under both readings. The slopes in nV/Hz are reported.
- id: fig3b-latency-rises-with-f0
  statement: Wave V of the speech ABR becomes later with increasing f0.
  source: Results, Measured ABRs to the same mean f0 or rate are similar, independent of talker,
    paragraph 1; Figure 3(b), right
  quote: Peaks became smaller and later with increasing f0 (both p < 0.001)
  statistics:
  - test: linear mixed-effects regression, effect of f0 on latency
    p: 0.001
    p_relation: "<"
    n: 15 participants
  criterion: As fig3b-amplitude-falls-with-f0, with the latency model of C and the same two readings
    of the test. Reproduced when latency rises with f0 for both narrators and the effect has p < 0.05
    under both readings. The slopes in ms/Hz are reported.
- id: fig3b-narrator-slopes-similar
  statement: The rates at which wave V amplitude and latency change with f0 do not differ between the
    two narrators (slope differences 0.07 ± 0.21 nV/Hz and 0.001 ± 0.001 ms/Hz).
  source: Results, Measured ABRs to the same mean f0 or rate are similar, independent of talker,
    paragraph 1; Figure 3(b)
  quote: the overall rates of change were similar for both narrators (slope differences 0.07 ± 0.21 nV/Hz
    and 0.001 ± 0.001 ms/Hz, p > 0.419)
  statistics:
  - test: linear mixed-effects regression, narrator by f0 interaction (amplitude and latency)
    p: 0.419
    p_relation: ">"
    n: 15 participants
  criterion: Methods A and B, then the models of C. A claim of absence, judged on the paper's test,
    the coefficient of female speech by rate in each model. Reproduced when p is 0.05 or more in both
    models, partially reproduced when it is in one, not reproduced when it is below 0.05 in both. The
    two slope differences are reported beside the paper's.
- id: fig3b-female-smallest-latest
  statement: Of the three stimuli, female-narrated speech gives the smallest and the latest wave V.
  source: Figure 3 legend, panel (b)
  quote: Mean ± SE wave V peak amplitudes (left) decreased and latencies (right) increased with
    increasing rate/f0 and were the smallest and latest for the female-narrated speech
  criterion: Methods A and B, then the mean over the 15 participants per stimulus and rate, as in
    Figure 3(b). The paper reports no test for the ordering. Reproduced when, at each of the three
    rates, the female mean amplitude is the smallest and the female mean latency the longest of the
    three stimuli. Partially reproduced when this holds for the means over the three rates but not at
    every rate.
- id: fig3b-clicks-larger
  statement: At matched mean rate, wave V to clicks is still larger than to speech, by 35.1 ± 5.1 nV.
  source: Results, Measured ABRs to the same mean f0 or rate are similar, independent of talker,
    paragraph 2; Figure 3(b), left
  quote: The click wave V peak amplitudes and latencies shown in Fig. 3(b) were larger (35.1 ± 5.1 nV, p
    < 0.001)
  statistics:
  - test: linear mixed-effects regression, clicks against speech
    p: 0.001
    p_relation: "<"
    n: 15 participants
  expected:
  - quantity: click minus speech wave V amplitude (mixed model)
    value: 35.1
    tolerance: 5.1
    unit: nV
  criterion: Methods A and B, then the amplitude model of C. The text says "speech" and does not say
    which. The readings are (a) male speech, the reference level of the model in statistics_lmer.Rmd,
    so that the value is the coefficient of clicks (its SE, 5.1, is that of the male/female term, as
    this reading gives); (b) the mean of the two narrators, as a contrast at 150 Hz in the same model.
    Reproduced when the value is within tolerance and has p < 0.05 with clicks larger, under one
    reading. Partially reproduced when the test holds and the value is outside tolerance under both.
- id: fig3b-clicks-earlier
  statement: At matched mean rate, wave V to clicks is still earlier than to speech, by 0.35 ± 0.03 ms.
  source: Results, Measured ABRs to the same mean f0 or rate are similar, independent of talker,
    paragraph 2; Figure 3(b), right
  quote: and earlier (–0.35 ± 0.03 ms, p < 0.001) than those of speech
  statistics:
  - test: linear mixed-effects regression, clicks against speech
    p: 0.001
    p_relation: "<"
    n: 15 participants
  expected:
  - quantity: click minus speech wave V latency (mixed model)
    value: -0.35
    tolerance: 0.03
    unit: ms
  criterion: Methods A and B, then the latency model of C, with the two readings of "speech" in
    fig3b-clicks-larger. Reproduced when the value is within tolerance and has p < 0.05 with clicks
    earlier, under one reading. Partially reproduced when the test holds and the value is outside
    tolerance under both.
- id: fig3b-click-slopes-similar
  statement: Wave V changes with click rate much as it does with the f0 of speech, becoming smaller and
    later (slope differences 0.32 ± 0.21 nV/Hz and 0.003 ± 0.001 ms/Hz, both printed with p < 0.001).
  source: Results, Measured ABRs to the same mean f0 or rate are similar, independent of talker,
    paragraph 2; Figure 3(b)
  quote: but the changes with increasing click rate were similar to those with f0 for the speech ABRs
    (slope differences 0.32 ± 0.21 nV/Hz and 0.003 ± 0.001 ms/Hz, both p < 0.001)
  statistics:
  - about: amplitude slope, clicks against speech
    test: linear mixed-effects regression
    p: 0.001
    p_relation: "<"
    n: 15 participants
  - about: latency slope, clicks against speech
    test: linear mixed-effects regression
    p: 0.001
    p_relation: "<"
    n: 15 participants
  expected:
  - quantity: difference in amplitude slope, clicks against speech
    value: 0.32
    tolerance: 0.21
    unit: nV/Hz
  - quantity: difference in latency slope, clicks against speech
    value: 0.003
    tolerance: 0.001
    unit: ms/Hz
  criterion: Methods A and B, then the models of C; the slope differences are the coefficients of
    clicks by rate. The paper says "similar" and prints p < 0.001, so its test cannot judge the word,
    and it gives no other measure of similarity. The claim is judged on direction and size. The sign of
    the differences is not explained; the readings are (a) signed, clicks minus male speech, as the
    model gives them; (b) the size alone. Reproduced when wave V to clicks becomes smaller and later
    with rate (both slopes in the direction of speech) and both slope differences are within
    tolerance under one reading. Partially reproduced when the directions hold and a slope difference
    is outside tolerance under both. The p-values of the interactions and of the clicks' own slopes
    are reported beside the printed p < 0.001 and do not decide the outcome.
- id: fig3a-clicks-distinct-early-waves
  statement: At matched mean rate the click ABR has a more distinct morphology than the speech ABRs,
    with waves I and III visible.
  source: Results, Measured ABRs to the same mean f0 or rate are similar, independent of talker,
    paragraph 2; Figure 3(a)
  quote: the click ABRs are still earlier and larger and have a more distinct morphology (i.e., waves I
    and III) than the speech ABRs
  criterion: Shown on the grand average ABRs of Figure 3(a) (method A). The paper gives no measure of
    distinctness, and neither the paper nor its code gives latency windows for waves I and III, which
    were picked by eye. OPEN. Both readings use the grand average from 0 ms (the start of the hand
    picker's display) to 6.5 ms (the start of the code's wave V window). The readings are (a) the click
    waveform has at least two local maxima there, each followed by a trough, and each speech waveform
    has fewer; (b) the two largest peak-to-following-trough amplitudes there are both larger for
    clicks than for either narrator. Each is applied at each of the three rates. Reproduced when both
    hold at all three rates; when they differ, the outcome rests on an assumption and the waveforms
    are shown.
- id: click-speech-gap-smaller-than-before
  statement: With the click rate matched to the f0 of speech, click and speech ABRs are closer in size
    than in earlier work, where clicks were presented at much lower rates.
  source: Discussion, Speech ABRs are more similar to click ABRs when the mean f0 matches the mean rate,
    paragraph 1; Results, Measured ABRs to the same mean f0 or rate are similar, independent of talker,
    paragraph 2
  quote: matching the mean click rate to the mean speech f0s brought the click and speech ABRs into a
    similar amplitude range, suggesting that stimulation rate may partially account for the previously
    described click-speech ABR differences
  data: with_inputs
  depends_on:
  - fig3b-clicks-larger
  criterion: The comparison is with click and speech ABRs of earlier studies (Maddox and Lee, 2018;
    Polonenko and Maddox, 2021, as cited in the Discussion). This paper prints none of their values,
    runs no test and does not say which study or rate is meant. It can be judged only with those
    studies' click and speech wave V amplitudes. The measure is the ratio of click to speech wave V
    amplitude (methods A and B), averaged over participants, at each matched rate. Reproduced when it
    is nearer to 1 at all three rates than the ratio in each of the two cited studies that reports
    both. Without outside values the matched ratios are reported and the claim is not judged.
- id: fig2-isi-distributions
  statement: The intervals between glottal pulses in the speech stimuli cluster near the inverse of the
    mean f0, while the intervals between clicks follow the distribution of a Poisson process.
  source: Methods, Stimuli, paragraph 3; Figure 2; Discussion, Speech ABRs are more similar to click
    ABRs when the mean f0 matches the mean rate, paragraph 2
  quote: The click ISIs follow the Poisson distribution used to create the randomized click trains,
    whereas the speech ISIs show most ISIs close to the inverse of the mean f0
  criterion: Uses the stimuli's pulse times, not the EEG. As in stimulus_isi.py, intervals are the
    differences of successive pulse times within each 10 s trial, over the 120 trials of a speech
    condition and the 30 of a click condition (both ears' trains pooled), with speech intervals of 80
    ms or more left out; Figure 2 bins each set into 100 equal bins as a density. The paper gives no
    measure of "close" and no test of fit. OPEN. For speech, the readings are (a) the
    fullest bin lies within 10% (the registry's default tolerance) of the inverse of the mean f0
    (8.13, 6.67 and 5.46 ms); (b) more than half of the intervals do ("most"). For clicks, the
    Discussion calls the distribution exponential, which is judged by its shape; the fullest bin is
    among the shortest intervals, not near the inverse of the rate, and the standard deviation is
    within 10% of the mean, as an exponential has. Reproduced when the click condition holds at all
    rates and one speech reading holds in all six speech conditions; partially reproduced when only
    the click or only the speech part holds.
- id: fig4-model-speech-f0-trend
  statement: ABRs modeled from the stimuli reproduce the effect of f0 on speech ABRs, with wave V
    becoming smaller and later as f0 increases, for both narrators.
  source: Results, Modeled ABRs show similar trends to measured ABRs for amplitude but not latency,
    paragraph 1; Figure 4(b)
  quote: Wave V peak amplitudes decreased (left) and latencies (right) increased with increasing rate/f0,
    except the pattern did not hold for click wave V latencies
  depends_on:
  - fig3b-amplitude-falls-with-f0
  - fig3b-latency-rises-with-f0
  criterion: "Modeled ABRs (Methods, Modeled responses; create_model.py, amp_models.py, ic_cn2018.py).
    The audio of each trial at 65 dB drives the Zilany et al. (2014) auditory nerve model (human, high
    spontaneous rate fibers, characteristic frequencies from 125 Hz to 16 kHz in 1/6 octave steps),
    then the Verhulst et al. (2018) framework for waves I, III and V, with default shifts of 1, 2.25
    and 3.5 ms. Scale and shift of each wave are set by grid search to match the grand average measured
    click ABR at 123 per s. The Methods do not give the grid or the error; the code does. It searches
    scale factors m1 1.2 to 1.5, m3 1.8 to 2.2 and m5 4.9 to 5.3 in steps of 0.1, and added shifts of 0
    to 0.3, 0.4 to 0.6 and 0.3 to 0.5 ms in steps of 0.1, and minimizes the summed absolute difference
    from 0 to 8.5 ms after the 150 to 2000 Hz filter. The same settings are used for all nine stimuli.
    The simulated EEG is cross correlated (clicks) or deconvolved (speech) with the pulse trains,
    without trial weights, and filtered at 150 to 2000 Hz. Wave V of the modeled ABR was picked by hand
    (OPEN, as in B). The readings are (a) the authors' picks, if the dataset holds them; (b) the maximum
    and minimum from 6 to 12 ms, the code's automatic picker for modeled ABRs (compile_peaks.py); (c)
    the maximum from 6 to 12 ms and the lowest point after it up to 12 ms. There is one modeled ABR per
    stimulus and no test. Reproduced when, for each narrator, amplitude falls and latency rises from
    123 to 150 to 183 Hz (a tie of one 0.1 ms sample in one step of latency is allowed if the rise from
    123 to 183 Hz holds). Partially reproduced when only amplitude or only latency behaves so. If the
    dataset holds the authors' modeled ABRs, these are used and running the model anew is a variant."
- id: fig4-model-clicks-larger-earlier
  statement: The model reproduces the difference between clicks and speech, with wave V to clicks
    larger and earlier than to either narrator at the same mean rate.
  source: Results, Modeled ABRs show similar trends to measured ABRs for amplitude but not latency,
    paragraph 1; Figure 4(a) and 4(b)
  quote: Modeled click responses were larger and earlier
  depends_on:
  - fig3b-clicks-larger
  - fig3b-clicks-earlier
  criterion: Modeled ABRs and their wave V as in fig4-model-speech-f0-trend, with the same readings of
    the peak. No test, one modeled ABR per stimulus. Reproduced when, at each of the three rates, wave V
    to clicks has a larger amplitude and a shorter latency than wave V to male and to female speech.
    Partially reproduced when only amplitude or only latency behaves so.
- id: fig4-model-click-latency-flat
  statement: The model does not reproduce the lengthening of click wave V latency with rate that the
    measured ABRs show; modeled click latency does not change.
  source: Results, Modeled ABRs show similar trends to measured ABRs for amplitude but not latency,
    paragraph 1; Figure 4(b), right
  quote: but they did not show any latency changes with increasing click rate the measured ABRs showed
  depends_on:
  - fig3b-click-slopes-similar
  criterion: Modeled ABRs and their wave V as in fig4-model-speech-f0-trend. A claim of absence for which
    the paper has no test, as there is one modeled ABR per rate, and no threshold. The readings of "any
    latency changes" are (a) the modeled click latencies at 123, 150 and 183 per s differ by no more
    than one sample (0.1 ms at 10 kHz); (b) they do not rise from each rate to the next, as the Figure 4
    legend's "the pattern did not hold" allows. Reproduced when (a) holds, which includes (b). If only
    (b) holds, the outcome rests on an assumption. The measured change in mean click latency from 123 to
    183 per s is given beside the modeled one.
- id: fig4-model-no-talker-difference
  statement: At matched mean f0 the modeled ABRs to the two narrators are very similar, and the model
    does not reproduce the small amplitude difference between them that was measured.
  source: Results, Modeled ABRs show similar trends to measured ABRs for amplitude but not latency,
    paragraph 1; Figure 4 legend; Discussion, Modeled ABRs reasonably approximate stimulus-f0 effects,
    but not click latencies or small talker differences
  quote: replicated the main changes for speech ABRs, except the small male/female amplitude differences
    were not replicated
  depends_on:
  - fig3b-male-larger
  criterion: Modeled ABRs and their wave V as in fig4-model-speech-f0-trend. A claim of absence for which
    the paper has no test and no threshold. "Not replicated" can be read as (a) male wave V is not
    larger than female at all three f0s in the model; (b) the modeled male minus female amplitude,
    averaged over the three f0s, is smaller than the measured one by more than the SE the paper gives
    for the latter (5.1 nV). Reproduced when both hold. If only one holds, the outcome rests on an
    assumption. The Pearson correlation of the two modeled waveforms from 2 to 12 ms at each f0, the
    paper's measure for the recorded ABRs, is reported for "very similar" and does not decide.
E
python tools/claims_check.py claims/polonenko-2024.yaml paper/10.1121-10.0034329.txt; grep -n '—\|–\|rather' claims/polonenko-2024.yaml; grep -c '^- id' claims/polonenko-2024.yaml; for k in quote statistics criterion expected data; do echo $k $(grep -c "^  $k:" claims/polonenko-2024.yaml); done; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
from math import ceil
for a,b in((1.2,1.6),(1.8,2.3),(4.9,5.4),(0,.4),(.4,.7),(.3,.6)):
    n=ceil((b-a)/.1); print(a,b,[round(a+i*.1,2) for i in range(n)])
p='claims/polonenko-2024.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("""averaged over the three f0s, is smaller than the measured one by more than the SE the paper gives
    for the latter (5.1 nV).""","""averaged over the three f0s, is smaller than the measured one (fig3b-male-larger).""")
r("""It searches
    scale factors m1 1.2 to 1.5, m3 1.8 to 2.2 and m5 4.9 to 5.3 in steps of 0.1, and added shifts of 0
    to 0.3, 0.4 to 0.6 and 0.3 to 0.5 ms in steps of 0.1, and minimizes""","""It searches,
    in steps of 0.1 with numpy's arange (so the end point is nominally left out), scale factors m1 from
    1.2 to 1.6, m3 from 1.8 to 2.3 and m5 from 4.9 to 5.4, and added shifts from 0 to 0.4, 0.4 to 0.7
    and 0.3 to 0.6 ms for waves I, III and V, and minimizes""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/polonenko-2024.yaml paper/10.1121-10.0034329.txt; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/polonenko-2024.yaml'; s=open(p).read()
a="(so the end point is nominally left out)"; assert s.count(a)==1
s=s.replace(a,"(which leaves out the end point, except 1.6 for m1, by rounding)")
open(p,'w').write(s)
E
python tools/claims_check.py claims/polonenko-2024.yaml paper/10.1121-10.0034329.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/polonenko-2024.yaml` with 23 claims, and the checker reports 0 problems. The paper's supplement was missing from `paper/`. I went ahead without it, and you may want to review that choice.

## Text read
- **Paper:** the version of record from PubMed Central (PMC11558516), with main text, Methods and figure legends. There was no PDF, so I saw no figures and took no values from them.
- **Code:** `polonenkolab/peaky_pitchshift` at commit `052235e`. It has no data, picked peaks or model output.

## Missing
- **Supplement:** it holds the mixed-model tables and each participant's ABRs with the picked peaks. I did not stop because the Results print the estimates and p-values for nearly every effect, and the Methods and code give the models. This follows `bressan-2026`.
- **What that costs:** the slopes of wave V amplitude and latency on f0 are only in the supplement. Those two claims are judged on direction and p-value, with no expected value. Adding the supplement would fix this.
- **Earlier recordings:** two claims need data from previous studies (`with_inputs`), and the paper does not say where those data are.

## Counts
All 23 claims have a quote and a criterion. Ten have statistics (13 p-values) and nine have expected values.

## Details left open

| Detail | Readings named |
|---|---|
| Wave V peaks, picked by eye with no written rule | the authors' picks if deposited; the code's automatic 6.5 to 10 ms picker; the maximum, then the following trough up to 12 ms |
| Amplitude behind the 1.80 ratio | the code's 2 to 12 ms range; picked peaks |
| ABRs used for the male/female correlation | mean of the odd and even halves (code); all trials |
| Which test of f0 the p-value is | rate coefficient; ANOVA main effect |
| "Speech" in the click comparison | male speech (the code's reference); mean of both narrators |
| Sign of the click slope difference | signed; size only |
| Modeled wave V peaks | the authors' picks; the code's 6 to 12 ms picker; the maximum, then the following trough |
| Wording with no measure given | readings for "distinct" waves I and III, "close" intervals, "much" reduced, no modeled latency change, and talker difference "not replicated" |

## Problems in the paper or code
- **Click slopes:** the paper calls them "similar" but prints p < 0.001. For amplitude, 0.32 ± 0.21 nV/Hz implies p of about 0.13. The claim is judged on direction and size.
- **Correlation medians:** the code's print loop swaps the male/female and split-half labels, so the printed medians may be exchanged. A swapped match is reported but does not count as reproduced.
- **Filtering and tubing delay:** the Methods and code differ on filter order and on the delay (0.9 against 0.8 ms). The criteria follow the Methods. The code's filter order is a variant, and the delay affects no claim.

## End of run

20 turns, 4 minutes, $1.80 at API prices, result: success.
