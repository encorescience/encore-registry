# polonenko-2025 · claims · run 52680379143

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper; wc paper/*.txt; wc claims/fouke-2025.yaml tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Read**

```json
{
 "file_path": "tools/claims_check.py"
}
```

```
1	"""Check a claims file against the full text of its paper.
2	
3	    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
4	
5	Validates the file against schemas/claims.schema.json, checks every quote word for word
6	(fragments split on "...", found in order) and looks for every recorded p-value and
7	confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
8	files (a paper and its supplement) are searched together. A value printed in a form the
9	checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
10	confirmed by reading. Exits non-zero on any problem.
11	"""
12	
13	from __future__ import annotations
14	
15	import html
16	import re
17	import sys
18	import unicodedata
19	from pathlib import Path
20	
[... 93 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 36,
 "limit": 165
}
```

```
36	[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
37	key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
38	and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
39	([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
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
[... 145 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-eneuro.0561-24.2025.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; ls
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
[... 362 more lines not kept]
```

**Agent**

The text is complete, including the Methods and the extended-data legends. Next is the paper's code.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone -q https://github.com/polonenkolab/peaky_snr 2>&1; cd peaky_snr && git log --format='%H %ad %s' | head; git ls-files | head -100; wc -l $(git ls-files | grep -E '\.(py|R|r|md|m|Rmd)$')
```

**Agent calls Bash**

```bash
ls papers papers/datasets | head -40; cat papers/datasets/polonenko-2025.yaml; grep -n -B2 -A12 'polonenko-2025' papers/keys.yaml; ls questions claims | grep -i polon
```

```
0973db8833a380bb4ee626446bdc406e1cb03210 Fri Jul 10 09:56:33 2026 -0500 Create LICENSE
0f2ea9a9d644f49eba44118343ab40cf47244d52 Fri Jul 10 09:53:42 2026 -0500 Update README.md
e0114f2eb132b4e06bb3d9d33f63249d4289d112 Fri Jul 10 09:53:02 2026 -0500 added the behavioural crm data
b6683eae11bac5d729f49986fd6a028673198904 Fri Jul 10 09:52:12 2026 -0500 added CRM pilot data
190ef92daf08255acc582d523f780a965274f2e6 Fri Jul 10 09:50:39 2026 -0500 Update README.md
13f0685749e66c1956e9719c0b1f827704f9b29c Fri Jul 10 09:44:49 2026 -0500 code for converting to eeg-bids format
37f3ece494799d5fb9586e4e1e648e49686aba7b Fri Jul 10 09:44:27 2026 -0500 added other code (loops and)
c6b6ccc3bba73b85c3fadef9dde6e5a73a12387c Fri Jul 10 09:42:15 2026 -0500 analysis code
41db5b4062ab434ea6883012cd1d65b44c19221b Fri Jul 10 09:38:58 2026 -0500 update files
a6f6dd28215dc207a3cd34eaa7dd76447897bbee Fri Jul 10 09:37:49 2026 -0500 Delete analysis_code directory
LICENSE
README.md
analysis_code/analysis_peaky_snr_crm.py
analysis_code/analysis_peaky_snr_eeg_regressors.py
analysis_code/analysis_peaky_snr_eeg_shuffled.py
analysis_code/analysis_peaky_snr_plotting.py
analysis_code/compile_eeg_responses.py
analysis_code/convert_eeg_bids.py
analysis_code/other_code_loops/analysis_group_snr_eeg.py
analysis_code/other_code_loops/analysis_peaky_snr_eeg_get_trials.py
[... 100 more lines not kept]
```

```
papers:
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml

papers/datasets:
abadchi-2020.yaml
abramson-2023.yaml
adams-2017.yaml
agarwal-2018.yaml
aimon-2019.yaml
aksenov-2026.yaml
alagapan-2016.yaml
alasfour-2024.yaml
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/peaky_snr; cat README.md analysis_code/analysis_peaky_snr_crm.py; cat analysis_code/analysis_peaky_snr_eeg_regressors.py
```

```
<persisted-output>
Output too large (30.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/be9d4638-b25a-40df-97c5-841325520cb3/tool-results/bjq0ncjuc.txt

Preview (first 2KB):
# peaky_snr
This repository contains code for the "peaky_snr" dataset titled "The effect of speech masking on the human subcortical response to continuous speech" available on OpenNeuro at https://openneuro.org/datasets/ds005408

There are folders containing code used for the experiment, to create the regressors (although responses with anm regressors were only given in the Figure 3-3 extended data figure in the paper), and the analysis for the paper.

The analysis code folder also contains the code to convert the files to eeg-bids format for uploading to OpenNeuro, as well as the main analysis files put into a loop to analyze all participants.

This repository also contains the behavioural data for the paper.

Please cite:
code repository: https://github.com/polonenkolab/peaky_snr
data repository: https://openneuro.org/datasets/ds005408
paper: https://www.eneuro.org/content/12/4/ENEURO.0561-24.2025/tab-figures-data
# -*- coding: utf-8 -*-
"""
Created on Tue May  7 14:11:28 2024
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/peaky_snr; cat analysis_code/compile_eeg_responses.py; sed -n 1,620p analysis_code/analysis_peaky_snr_plotting.py
```

```
# -*- coding: utf-8 -*-
"""
Created on Wed May  8 10:57:14 2024

@author: mpolonen
"""

import numpy as np
from expyfun.io import read_hdf5, write_hdf5
import pathlib

src = pathlib.Path(__file__).parents[0].resolve().as_posix()

# %%
exp = 'peaky_snr_speech'
n_subs = 25
subs = np.arange(1, n_subs + 1, 1)
fs = 10e3
dur_token = 10

[... 729 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/peaky_snr; sed -n 620,1178p analysis_code/analysis_peaky_snr_plotting.py; cat analysis_code/other_code_loops/analysis_group_snr_eeg.py
```

```
# plt.text(-4, ylim - 0.1, f'{story}', ha='left', va='top')
        if i < n_stories - 1:
            plt.gca().set_xticklabels([])
        else:
            plt.xlabel('Latency (ms)')
        plt.ylabel(ylab)
        f0_mean = int(f0s[i].mean(-1))
        f0_std = int(f0s[i].std(-1))
        plt.text(16, ylim - 0.01,
                 f'{story}\nF0: {f0_mean} Hz ', ha='right', va='top')
plt.tight_layout()
sns.despine()
# plt.savefig(f'{src}/plots/group_wf_stories.jpg', dpi=300)
plt.savefig(f'{src}/plots/rkm/fig_grandave_bystory.tiff', dpi=dpi_export)

# split by snr -- showing reps and noise floor (shuffled by 1 trial)
# Note: "null" -- ie all 179 trials shuffled and meaned can't see b/c so small
fig = plt.figure(figsize=(12, 6))
ylim = 0.1
ylabs = [r'Potential (μV)', 'Normalized Magnitude (AU)', ]
[... 694 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/polonenko-2024.yaml
```

```
<persisted-output>
Output too large (41.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/be9d4638-b25a-40df-97c5-841325520cb3/tool-results/bwjakfk00.txt

Preview (first 2KB):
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
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/peaky_snr; sed -n 36,177p analysis_code/analysis_peaky_snr_crm.py; sed -n 1,330p analysis_code/analysis_peaky_snr_eeg_regressors.py
```

```
thx_all = np.zeros((n_subs, n_stimuli, n_blocks))   # avg x's after n_skip rvs
th_all.fill(np.nan)
thx_all.fill(np.nan)
x_all = []
max_trials_all = []

# for file, n_blocks in zip(files, n_tracks):
for si, sub in enumerate(subs):
    print(f'sub {sub:03d}')
    file = glob(f'{path_data}{exp}_{sub:03d}*.tab')[0]
    time_took = np.diff([read_tab_raw(file)[i][0] for i in [0, -1]])[0]
    min_took = time_took / 60

    data = reconstruct_dealer(file)
    assert (len(data) >= n_blocks)
    n_train = len(data) - n_blocks
    tds_train = data[:n_train]
    tds = data[n_train:]

    # setup arrays
[... 453 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/peaky_snr; sed -n 330,637p analysis_code/analysis_peaky_snr_eeg_regressors.py; diff analysis_code/analysis_peaky_snr_eeg_regressors.py analysis_code/other_code_loops/analysis_peaky_snr_eeg_regressors_loop.py | head -150
```

```
tok = info[ti, si + 2].astype(int)
                if not tok == tok_nostim:
                    x_tr[ti, count_tr, (
                        (pinds_speech[si][tok] / float(fs_stim) /
                         clock_adjust - tmin) * float(fs)).astype(int)] = 1.
                    anm_tr[ti, count_tr, :, n_pre:n_pre +
                           anm_speech_rs.shape[-1]] = anm_speech_rs[si][tok]
                    count_tr += 1
                    y_st[count_st[si], si] = y_tr[ti]
                    x_st[count_st[si], si, (
                        (pinds_speech[si][tok] / float(fs_stim) /
                         clock_adjust - tmin) * float(fs)).astype(int)] = 1.
                    anm_st[count_st[si], si, :, n_pre:n_pre +
                           anm_speech_rs.shape[-1]] = anm_speech_rs[si][tok]
                    count_st[si] += 1
        y_tr = y_tr[:, None]  # add dimension for n_stories or n_talkers
        x_st = x_st[..., None, :]  # add dimension for n_ch
        x_tr = x_tr[..., None, :]
        anm_st = anm_st[..., None, :]
        anm_tr = anm_tr[..., None, :]
[... 439 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/peaky_snr; cat analysis_code/convert_eeg_bids.py; cat analysis_code/other_code_loops/compile_eeg_responses_all_regressors.py | head -80; git log --stat --format='%h %s' | grep -iE 'csv|\.R|Rmd|hdf5' | sort -u | head
```

```
# -*- coding: utf-8 -*-
"""
Created on Wed May 29 12:42:15 2024

@author: mpolonen
"""

import numpy as np
import mne
from mne_bids import BIDSPath, write_raw_bids, print_dir_tree
from bids_validator import BIDSValidator
from expyfun import binary_to_decimals
import pandas as pd
import json
import os
from glob import glob
import pathlib
# import uuid
# from numpy.testing import assert_array_equal
# from mne_bids.copyfiles import copyfile_brainvision
[... 521 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,330p claims/polonenko-2024.yaml
```

```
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
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/peaky_snr; grep -n -iE 'tracker|n_up|reversal|x_min|start_value|change_ind|train|binom|n_blocks|tmr|threshold|step' exp_code/crm_beh_v2_used.py | head -70
python3 - <<'E'
try:
    from scipy import stats as s
    for f in (371.5,7.2,8.1,1115.1,.02,.18,33.84,7.37,.21): print(f,s.f.sf(f,1,23),f/(f+23))
    for r in (-.09,.13,.15):
        t=r*(23/(1-r*r))**.5; print(r,2*s.t.sf(abs(t),23))
    print(2*s.t.sf(.92,24))
except ImportError as e: print(e)
E
```

```
13:                             TrackerBinom, TrackerDealer, TrackerUD)
105:# MAIN EXPERIMENT (SNR/TMR) TRACKER PARAMETERS
109:n_rvs_threshold = 8
114:step_size_up = [5, 1]
115:step_size_down = step_size_up
117:start_value = [10] * n_stimuli  # Note: TMR in dB (with 2 maskers, SNR = TMR-3)
118:change_indices = [3]
119:change_rule = 'reversals'
120:stop_reversals = np.int(np.diff(change_indices).sum() + change_indices[0] +
121:                        n_rvs_threshold)
122:x_min = stim_db - 80 + 10 * np.log10(n_maskers)
125:# TRACKER DEALER PARAMETERS
127:pace_rule = 'reversals'
130:# TRAINING TRACKER PARAMETERS
136:x_current = [s + 0 for s in start_value]
137:pace_rule_training = 'trials'
138:# passed_train = n_stimuli * [False]
141:# to schedule breaks every 3 trackers
153:instructions_tmr = '''You will hear {} talkers.
160:instructions_training = '''We will begin with some practice.
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/polonenko-2025.yaml <<'EOF'
# Claims for Polonenko & Maddox (2025), eNeuro 12(4), ENEURO.0561-24.2025.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# Text read: the paper as served by PubMed Central (PMC11974362, open access JATS, flattened to
# paper/10.1523-eneuro.0561-24.2025.txt), with main text, Methods, all figure legends, the reviewers'
# synthesis and the authors' response. The extended data are four figures (3-1 to 3-4). Their legends
# are in the text and their images were not supplied; no claim's value rests on them. No PDF was
# supplied, so no figure was seen and no value below is read off a figure.
#
# Code read: github.com/polonenkolab/peaky_snr at commit
# 0973db8833a380bb4ee626446bdc406e1cb03210. It holds the stimulus, experiment and analysis scripts and
# the raw behavioral files (data_beh_crm, not opened). It does not hold the script of the linear
# mixed models (a comment says they were run with lmer in R), its output, the picked peaks or the
# derived responses. Files used below: analysis_peaky_snr_eeg_regressors.py (preprocessing, ABRs),
# analysis_peaky_snr_plotting.py (peak picking, waveform SNR, slopes, correlations, figures; called
# "the plotting code"), analysis_peaky_snr_crm.py (behavior), convert_eeg_bids.py (layout of the
# deposit). The dataset's files were not looked at.
#
# Data the paper used. 25 participants (19 to 37 years, mean 23.4, SD 5.5; 16 female, 9 male), normal
# hearing. EEG at 10 kHz, two bipolar channels (FCz to each earlobe). Peaky speech from five
# audiobooks with five male narrators (Alice, Peter Pan, Pinocchio, Time Machine, Wizard of Oz),
# in 10 s trials in random order, played diotically with each talker at 65 dB SPL. Four conditions of
# 30 min (180 trials) each: clean (1 talker), 0 dB (2), -3 dB (3) and -6 dB (5). Also needed: the
# times of the glottal pulses in every stimulus file (the regressors), start and end triggers, which
# stories played in each trial, and each participant's gender and age. The code also processes 10 min
# of click trials, which the paper never mentions. By a comment in the code one participant lacks one
# trial at -3 dB. Behavior: speech reception thresholds for unaltered and peaky speech, 6 tracks each,
# for the same 25 participants. The paper says all experimental data are on OpenNeuro; the code that
# made the deposit writes EEG, stimuli and participant information only, and the code repository's
# README says that the repository contains the behavioral data.
#
# METHODS COMMON TO THE CLAIMS. Criteria refer to these by letter.
# A. ABR derivation (Methods, Preprocessing and ABR TRF calculation). Raw EEG filtered at 1 to 2000 Hz
#    with first-order causal IIR filters, then causal IIR notches at odd multiples of 60 Hz. Epochs
#    from 1 s before stimulus start to 1 s after its end. Frequency-domain deconvolution with the
#    glottal pulse train as regressor, each trial weighted by the inverse of its EEG variance, the two
#    channels averaged, one response per condition averaged over talkers. Pulse times corrected for
#    clock drift from the start and end triggers. The ABR is then bandpass filtered at 150 to 2000 Hz
#    (causal, first-order, IIR).
#    From the regressors script, where the Methods are silent: Butterworth filters; notches at 60, 180
#    ... 1740 Hz, 5 Hz wide, second-order; the EEG's DC bin set to zero; the triggers 9.98 s apart;
#    weights are the inverse variance of each trial and channel over the sum across trials; the
#    numerator is the weighted sum over trials and the denominator the mean over trials of the
#    regressor's power; within a condition the talkers of a trial fill 1, 2, 3 or 5 slots in story
#    order, one response is derived per slot from all 180 trials, and the slots are averaged. Deriving
#    one response per story and averaging the five is a variant.
#    Tubing delay: the Methods correct 0.9 ms; the code computes 11 inches over 343 m/s, rounded to
#    0.8 ms. The Methods are the main result, the code a variant. It moves all latencies alike by 0.1
#    ms. If the deposit's event times are already corrected, no second correction is made.
# B. Wave V (Methods, ABR analysis). The ABR of A is low-pass filtered at 500 Hz with a zero-phase
#    filter; the peak is the maximum and the trough the minimum from 6.8 to 11.5 ms; latency is the
#    time of the peak; amplitude is peak minus trough. Both authors inspected all picks; the paper
#    reports no changed pick. The Methods give no filter order; the plotting code uses first order,
#    run forward and backward. OPEN: whether the peak and trough voltages are read from the low-passed
#    waveform or from the ABR before that filter. Readings:
#      (B1) from the low-passed waveform, as the order of the Methods suggests;
#      (B2) from the 150 to 2000 Hz ABR at the latencies picked on the low-passed one, as the plotting
#           code does (its v_amp, the measure in its figures).
#    Latency is the same under both. The two would give different amplitudes.
#    Variant, not a reading: the plotting code as deposited differs from the Methods in its numbers. It
#    picks from 7 to 10.8 ms, picks on a 150 to 500 Hz zero-phase bandpass, and filters the ABRs at 150
#    to 1500 Hz, with the comment "2000 for paper so far". (An older block, commented out, has the
#    Methods' 6.8 to 11.5 ms and no low-pass filter.) Show this variant (B3) for every wave V claim.
# C. Mixed models (Methods, ABR analysis; Results). Linear mixed-effects model with fixed effects of
#    SNR, taken as log2 of the number of talkers (0, 1, 1.585, 2.322), gender and their interaction,
#    and a random intercept and slope per participant; an ANOVA on that model gives the F tests, with 1
#    and 23 degrees of freedom. The printed changes "for males" make female the reference level, so the
#    printed intercept and slope are those of female participants, the intercept is at one talker
#    (clean), and the gender main effect is the difference in the clean condition. OPEN, since the R
#    script is not in the repository: the type of ANOVA, the method for the degrees of freedom, and
#    whether random intercept and slope are correlated. Readings: (C1) lmer's plain form, value ~ x *
#    gender + (1 + x | participant), REML, with lmerTest's default ANOVA (type III, Satterthwaite);
#    (C2) the same with uncorrelated intercept and slope, (1 + x || participant). C1 is the one the
#    paper best supports: a comment names lmer, and the defaults give the printed degrees of freedom
#    when the fit is not singular. A type I or II ANOVA is shown as a variant.
#
# How readings combine. A claim resting on a printed number is reproduced when it matches under any
# combination of the readings named (docs/protocol.md, Reader, step 3). A claim resting on a test takes
# the outcome that all readings give; if they differ, the author adopts B1 or B2 and C1 or C2 as an
# assumption. A claim of absence is judged with B1 and C1, the plainest form of the paper's test, and
# the other results are shown. The paper states no alpha; 0.05 is used where a criterion needs one,
# as the paper calls p = 0.013 significant and 0.37 not.
#
# Tolerances. The standard error where the paper prints one, otherwise 10% of the value. The mean wave V
# latencies have 0.1 ms: 10% would be 0.76 ms, six times the whole effect, while 0.1 ms is one sample
# at 10 kHz, the smallest difference the authors say they could detect in one participant (Author
# Response, comment 3), and the size of the tubing delay difference in A.
#
# Notes on the text that bear on the claims.
# - The printed "difference of 0.18 +/- 0.02 dB" between thresholds does not fit t(24) = -0.92 if 0.02 is
#   its standard error (that would give t of about 9). 0.02 is the difference of the two SEMs.
# - The partial eta squared printed for gender in the normalized model (9 x 10^-14 and 7 x 10^-14)
#   does not fit F = 0.02 and 0.18 with 23 degrees of freedom, which give about 9 x 10^-4 and
#   8 x 10^-3. Those of the other models fit their F values.
# - The plotting code's normalized slope for Figure 6B (v_amp_norm_coeffs[:, 1]) is the intercept of
#   numpy.polyfit, not the slope. The printed r = 0.13 may be that of the intercept. See
#   fig6b-normalized-slope-no-correlation.
# - Not claimed: the talkers' pulse rates and f0 (Figure 1B, a description of the stimuli, numbers only
#   in the figure); the responses per story and to the auditory nerve model regressor (Extended Data
#   Figures 3-1, 3-3 and 3-4), about which the text states no finding; the one-talker line of Figure
#   5B, which is the all-talker line minus 10 log10 of the number of talkers and not a measurement.
schema_version: 2
paper: doi:10.1523/eneuro.0561-24.2025
claims:
- id: fig2-peaky-thresholds-same
  statement: Speech reception thresholds in speech maskers do not differ significantly between
    unaltered speech (1.20 ± 0.31 dB, mean ± SEM) and peaky speech (1.38 ± 0.33 dB).
  source: Results, Speech-in-noise thresholds are the same for unaltered and peaky speech, paragraph 1;
    Figure 2
  quote: The mean ± SEM thresholds were 1.20 ± 0.31 and 1.38 ± 0.33 dB for unaltered and peaky speech,
    respectively. This difference of 0.18 ± 0.02 dB was not significant (paired t test; t (24) =
    −0.92; p = 0.37)
  statistics:
  - test: paired t test
    statistic: t(24) = -0.92
    p: 0.37
    n: 25 participants
  data: elsewhere
  where: GitHub polonenkolab/peaky_snr, commit 0973db8833a380bb4ee626446bdc406e1cb03210, folder
    data_beh_crm (the paper itself says all experimental data are in OpenNeuro ds005408)
  expected:
  - quantity: mean threshold, unaltered speech
    value: 1.20
    tolerance: 0.31
    unit: dB TMR
  - quantity: mean threshold, peaky speech
    value: 1.38
    tolerance: 0.33
    unit: dB TMR
  criterion: Per track, the threshold is the mean of the last eight reversals (Methods, Behavioral
    task; the first three are skipped in analysis_peaky_snr_crm.py). Per participant and stimulus
    type, the mean over the six blocks; the code takes the last six track pairs of the file, those
    before being training. Where a participant has several files the code opens the first that its
    file listing returns; a file with fewer than six pairs cannot be used. A claim of absence, judged
    on the paper's test, a paired t test of unaltered against peaky over the 25 participants,
    two-sided as in the plotting code (scipy ttest_rel). Reproduced when p is 0.05 or more and both
    means are within tolerance; partially reproduced when p is 0.05 or more and a mean is outside; not
    reproduced when p < 0.05. The difference is reported either way.
- id: fig3-clear-abr-all-conditions
  statement: Clear ABRs are present in all four SNR conditions, with wave V the prominent peak of the
    grand average at about 7.5 ms.
  source: Results, ABRs change systematically with worsening SNR, paragraph 1; Figure 3
  quote: Clear ABRs were present for all SNR conditions ( Fig. 3 ) ... Wave V is the prominent peak at
    ∼7.5 ms
  expected:
  - quantity: latency of the largest peak of the grand average ABR, each condition
    value: 7.5
    tolerance: 0.75
    unit: ms
  criterion: ABRs by A, averaged over the 25 participants per condition (Figure 3 legend). The paper
    gives no rule for "clear". The one threshold it sets for a complete recording is a waveform SNR of
    0 dB (Results, Responses are quick to record across stimulus SNR conditions), measured as in
    fig5b-waveform-snr, and that is used here. Reproduced when, in every condition, the
    maximum of the grand average from 0 to 16 ms (the span after onset that the plotting code draws)
    is within tolerance of 7.5 ms and every participant's waveform SNR exceeds 0 dB. Partially
    reproduced when the peak holds in every condition and some waveforms do not reach 0 dB.
- id: fig3-waves-i-and-iii-visible
  statement: The earlier waves I (about 3.5 ms) and III (about 5.5 ms) are visible in the grand averages
    and present in most participants, but are less distinct than wave V.
  source: Results, ABRs change systematically with worsening SNR, paragraph 1; Figure 3; Discussion,
    Effects of speech masking on subcortical continuous speech encoding, paragraph 2
  quote: Even though early ABR Waves I and III were present in most participants (visible at ∼3.5 and
    5.5 ms in Fig. 3 ), they were less distinct than Wave V
  criterion: Judged on the grand average ABRs (A), as the paper points to Figure 3. The Discussion
    puts the same waves at about 3 and 6 ms, wave III as a bump on the rise to wave V. The windows are
    the ranges these numbers span widened by 10%, 2.7 to 3.9 ms for wave I and 5.0 to 6.6 ms for
    wave III. A wave is present when the window holds a local maximum, or, for wave III, a shoulder (a
    local minimum of the slope on the rise). Reproduced when both waves are present in the clean
    grand average and both are lower than wave V there; partially reproduced when one is. OPEN, how
    the authors decided that a wave was present in a participant; the paper gives no rule. The number of
    participants with a local maximum in each window is reported, and does not decide the claim, since
    noise also makes maxima. The other three conditions are reported.
- id: fig3-wave-iii-amplitude-not-latency
  statement: In the grand averages wave III seems to fall in amplitude with masking as wave V does,
    without much change in latency.
  source: Discussion, Effects of speech masking on subcortical continuous speech encoding, paragraph
    2; Figure 3
  quote: Wave III, which is generated by the cochlear nucleus ( Burkard et al., 2006 p.5), seems to
    show a similar amplitude change as Wave V without much change in latency
  depends_on:
  - fig3-waves-i-and-iii-visible
  criterion: An impression from Figure 3, with no measure or test in the paper. On the four grand average
    ABRs (A), wave III is found in the window of fig3-waves-i-and-iii-visible (its local maximum, or
    the shoulder where there is none). OPEN, how its amplitude is measured. Readings are (a) the
    voltage at that point; (b) that voltage minus the lowest point before it, back to the wave I
    window. Reproduced when, under both, the amplitude falls at each step from clean to -6 dB and the
    latency change from clean to -6 dB is smaller than that of wave V on the same grand averages.
    Partially reproduced when only the amplitude or only the latency part holds. The fall from clean to
    -6 dB is reported as a percentage for both waves. The outcome rests on an assumption, as the paper
    fixes no measure.
- id: fig4a-amplitude-means
  statement: Mean wave V amplitude falls with decreasing SNR, from 0.15 µV for clean speech to 0.10, 0.08
    and 0.05 µV at 0, −3 and −6 dB.
  source: Results, ABRs change systematically with worsening SNR, paragraph 2; Figure 4A
  quote: The mean amplitude for the clean speech was 0.15 μV, shrinking to 0.10, 0.08, and 0.05 μV for
    the 0, −3, and −6 dB SNR conditions, respectively
  expected:
  - quantity: mean wave V amplitude, clean
    value: 0.15
    tolerance: 0.015
    unit: µV
  - quantity: mean wave V amplitude, 0 dB
    value: 0.10
    tolerance: 0.01
    unit: µV
  - quantity: mean wave V amplitude, -3 dB
    value: 0.08
    tolerance: 0.008
    unit: µV
  - quantity: mean wave V amplitude, -6 dB
    value: 0.05
    tolerance: 0.005
    unit: µV
  criterion: Methods A and B; the mean over the 25 participants per condition (Figure 4 legend).
    Reproduced when all four means are within tolerance under one reading of B (B1 or B2). Partially
    reproduced when that fails but the means fall at each step under both.
- id: fig4a-amplitude-falls-every-participant
  statement: Wave V amplitude falls with decreasing SNR in every one of the 25 participants.
  source: Results, ABRs change systematically with worsening SNR, paragraph 2; Figure 4A
  quote: There was a pronounced and consistent reduction of Wave V amplitude with decreasing SNR for
    every participant
  criterion: Methods A and B. The paper does not say what counts as a reduction in one participant.
    Readings are (a) a negative slope of a line fitted by least squares to the four amplitudes
    against log2 of the number of talkers, the rule the paper states for latency ("when fit with a
    line") and fits in the plotting code; (b) an amplitude that falls at each of the three steps.
    Reproduced when all 25 participants meet one reading, under B1 or B2. Partially reproduced when 23
    or 24 do (at least 90%). The count under each reading is reported.
- id: fig4a-amplitude-snr-effect
  statement: SNR has a strong, significant effect on wave V amplitude, which falls by 0.046 ± 0.002 µV for
    each doubling of the number of talkers from 0.159 ± 0.008 µV for one talker (estimates ± SEM of
    the mixed model).
  source: Results, ABRs change systematically with worsening SNR, paragraph 2; Figure 4A
  quote: shows a strong, significant effect of SNR [ F (1,23) = 371.5; p = 1 × 10 −15 ; η p 2 = 0.94;
    estimated intercept ± SEM, 0.159 ± 0.008 µV; estimated slope ± SEM, −0.046 ± 0.002 µV/log 2 (#
    talkers)]
  statistics:
  - test: ANOVA following a linear mixed-effect model, effect of SNR
    statistic: F(1,23) = 371.5, partial eta squared = 0.94
    p: 1.0e-15
    n: 25 participants, 4 conditions
  expected:
  - quantity: model intercept (one talker, female participants)
    value: 0.159
    tolerance: 0.008
    unit: µV
  - quantity: model slope (female participants)
    value: -0.046
    tolerance: 0.002
    unit: µV per log2(number of talkers)
  criterion: Methods A, B and C on the 100 amplitudes. Reproduced when the SNR effect has p < 0.05 under
    all readings and the intercept and slope are within tolerance under one. Partially reproduced when
    the test holds with a negative slope and an estimate is outside tolerance.
- id: fig4a-amplitude-gender-effect
  statement: Male participants have smaller wave V amplitudes than female participants in the clean
    condition (by 0.037 ± 0.014 µV) and a shallower fall with masking (slope change 0.012 ± 0.004 µV
    per doubling of talkers).
  source: Results, ABRs change systematically with worsening SNR, paragraph 2
  quote: as well as gender (main effect, F (1,23) = 7.2; p = 0.013; η p 2 = 0.24; estimated intercept ±
    SEM change for males, −0.037 ± 0.014; interaction, F (1,23) = 8.1; p = 0.009; η p 2 = 0.26;
    estimated slope ± SEM change for males, 0.012 ± 0.004). Overall, the Wave V amplitudes for males
    were smaller in the clean condition and showed a shallower decrease in amplitude
  statistics:
  - about: main effect of gender
    test: ANOVA following a linear mixed-effect model
    statistic: F(1,23) = 7.2, partial eta squared = 0.24
    p: 0.013
    n: 16 female and 9 male participants
  - about: interaction of gender and SNR
    test: ANOVA following a linear mixed-effect model
    statistic: F(1,23) = 8.1, partial eta squared = 0.26
    p: 0.009
    n: 16 female and 9 male participants
  expected:
  - quantity: change of intercept for males
    value: -0.037
    tolerance: 0.014
    unit: µV
  - quantity: change of slope for males
    value: 0.012
    tolerance: 0.004
    unit: µV per log2(number of talkers)
  criterion: The model of fig4a-amplitude-snr-effect (A, B, C). Reproduced when the main effect and the
    interaction both have p < 0.05 under all readings and both estimates are within tolerance under
    one. Partially reproduced when only one effect is significant in the stated direction, or both are
    and an estimate is outside tolerance.
- id: fig4a-oldest-have-small-responses
  statement: The three oldest participants had three of the four smallest wave V responses of the group.
  source: Results, ABRs change systematically with worsening SNR, paragraph 2
  quote: The three oldest participants had three of the four smallest responses of the group, which is
    consistent with a possible age effect
  criterion: Methods A and B, with each participant's age. The paper does not say which condition ranks
    the responses. Readings are (a) the clean amplitude, which the plotting code draws against age;
    (b) the mean amplitude over the four conditions. Reproduced when the three oldest are all among the
    four smallest under one reading, with B1 or B2. Partially reproduced when two of them are. The
    paper describes three participants in their late 30s, the next oldest being 28, so the three are
    not in doubt if the ages are given. The paper makes no test and says an age effect needs its own
    study.
- id: fig4a-two-thirds-reduction
  statement: Wave V amplitude is reduced by about two thirds between the clean and the −6 dB conditions.
  source: Results, Responses are quick to record across stimulus SNR conditions, paragraph 3
  quote: given the substantial two-thirds reduction in wave V amplitude between them
  depends_on:
  - fig4a-amplitude-means
  expected:
  - quantity: fractional reduction of wave V amplitude, clean to -6 dB
    value: 0.667
    tolerance: 0.067
  criterion: Methods A and B. Readings are (a) one minus the ratio of the two mean amplitudes, as the
    printed means give (0.05 over 0.15); (b) one minus the mean over participants of the amplitude at
    -6 dB normalized to the clean one, as in Figure 4B. Reproduced when the value is within tolerance
    under one reading, with B1 or B2.
- id: fig4b-slope-proportional-to-clean-amplitude
  statement: Wave V amplitude in the clean condition and its change with SNR are highly related;
    participants with larger responses have proportionally steeper slopes.
  source: Results, ABRs change systematically with worsening SNR, paragraph 3
  quote: Closer examination of the data revealed that Wave V amplitude in the clean condition and its
    change with SNR were highly related ... people with larger responses had proportionally steeper
    slopes
  criterion: The paper reports no measure or test for this relation, so it is judged with the paper's own
    tool for relating two values across participants, Pearson's r (Methods, ABR analysis), between
    each participant's clean amplitude and amplitude slope (A, B). Readings of the slope are (a) the
    participant's coefficient from the mixed model C (Methods, ABR analysis); (b) the slope of a line
    fitted to the participant's four amplitudes against log2 of the number of talkers (Results,
    Exploratory analyses; plotting code). Reproduced when r is negative with p < 0.05 under all
    readings. The size of r is reported, as the paper gives none for "highly". The clean amplitude also
    enters the slope, so part of the relation is built in; the notes say so. The outcome rests on an
    assumption, the choice of test.
- id: fig4b-normalized-amplitude-snr-effect
  statement: Wave V amplitude normalized to each participant's clean amplitude falls strongly and
    proportionally with SNR, by 0.286 ± 0.010 for each doubling of the number of talkers from an
    intercept of 0.997 ± 0.022.
  source: Results, ABRs change systematically with worsening SNR, paragraph 3; Figure 4B
  quote: These normalized Wave V amplitudes showed a strong proportional change with SNR [ F (1,23) =
    1,115.1; p < 2 × 10 −16 ; η p 2 = 0.98; estimated intercept ± SEM, 0.997 ± 0.022 AU; estimated
    slope ± SEM, −0.286 ± 0.010 AU/log 2 (# talkers)]
  statistics:
  - test: ANOVA following a linear mixed-effect model, effect of SNR on normalized amplitude
    statistic: F(1,23) = 1,115.1, partial eta squared = 0.98
    p: 2.0e-16
    p_relation: "<"
    n: 25 participants, 3 conditions (clean left out)
  expected:
  - quantity: model intercept, normalized amplitude (female participants)
    value: 0.997
    tolerance: 0.022
  - quantity: model slope, normalized amplitude (female participants)
    value: -0.286
    tolerance: 0.010
    unit: per log2(number of talkers)
  criterion: Methods A and B; each amplitude divided by the same participant's clean amplitude; model C
    on the 0, -3 and -6 dB conditions only, since the paper leaves the clean condition out for a
    violation of homoscedasticity. Reproduced when the SNR effect has p < 0.05 under all readings and
    intercept and slope are within tolerance under one. Partially reproduced when the test holds with a
    negative slope and an estimate is outside tolerance. The model with the clean condition included,
    for which the paper gives an intercept of 0.999 and a slope of -0.287, is shown as a variant.
- id: fig4b-normalized-amplitude-no-gender-effect
  statement: Once amplitude is normalized to the clean condition, gender no longer has an effect, neither
    on the size nor on the slope with SNR.
  source: Results, ABRs change systematically with worsening SNR, paragraph 3; Figure 4B
  quote: but gender no longer had an effect (main effect, F (1,23) = 0.02; p = 0.886; η p 2 = 9 × 10 −14
    ; interaction with SNR, F (1,23) = 0.18; p = 0.674; η p 2 = 7 × 10 −14 )
  statistics:
  - about: main effect of gender
    test: ANOVA following a linear mixed-effect model
    statistic: F(1,23) = 0.02, partial eta squared = 9 x 10^-14
    p: 0.886
    n: 16 female and 9 male participants
  - about: interaction of gender and SNR
    test: ANOVA following a linear mixed-effect model
    statistic: F(1,23) = 0.18, partial eta squared = 7 x 10^-14
    p: 0.674
    n: 16 female and 9 male participants
  depends_on:
  - fig4b-normalized-amplitude-snr-effect
  criterion: A claim of absence, judged on the paper's test, the ANOVA of the model of
    fig4b-normalized-amplitude-snr-effect (three conditions, B1, C1). Reproduced when the main effect
    of gender and its interaction with SNR both have p of 0.05 or more, not reproduced when either is
    below. The two estimates for males with their standard errors are reported either way, as are the
    results under B2 and C2.
- id: fig4c-latency-means
  statement: Mean wave V latency rises with worsening SNR, from 7.60 ms for clean speech to 7.64, 7.68
    and 7.73 ms at 0, −3 and −6 dB.
  source: Results, ABRs change systematically with worsening SNR, paragraph 4; Figure 4C
  quote: The mean latency for clean speech was 7.60 ms, increasing to 7.64, 7.68, and 7.73 ms for 0, −3,
    and −6 dB SNR
  expected:
  - quantity: mean wave V latency, clean
    value: 7.60
    tolerance: 0.1
    unit: ms
  - quantity: mean wave V latency, 0 dB
    value: 7.64
    tolerance: 0.1
    unit: ms
  - quantity: mean wave V latency, -3 dB
    value: 7.68
    tolerance: 0.1
    unit: ms
  - quantity: mean wave V latency, -6 dB
    value: 7.73
    tolerance: 0.1
    unit: ms
  criterion: Methods A and B; the mean over the 25 participants per condition. The tolerance is one
    sample at 10 kHz (top of this file). As it is close to the whole effect (0.13 ms), the order counts
    too. Reproduced when all four means are within tolerance and rise at each step. Partially
    reproduced when they rise at each step and one or more is outside tolerance, or are all within
    tolerance and the mean at -6 dB exceeds the clean one without a rise at every step. The 0.8 ms
    tubing correction of the code (A) is shown as a variant.
- id: fig4c-latency-rises-every-participant
  statement: All 25 participants show an overall increase in wave V latency with worsening SNR when fitted
    with a line.
  source: Results, ABRs change systematically with worsening SNR, paragraph 4; Figure 4C
  quote: all 25 participants showed an overall increase in latency when fit with a line
  criterion: Methods A and B. Per participant, a line fitted by least squares to the four latencies
    against log2 of the number of talkers, as in the plotting code (numpy.polyfit). Reproduced when all
    25 slopes are positive, partially reproduced when 23 or 24 are (at least 90%). The number positive
    is reported.
- id: fig4c-latency-snr-effect
  statement: SNR has a significant effect on wave V latency, which rises by 0.061 ± 0.011 ms for each
    doubling of the number of talkers from 7.458 ± 0.083 ms for one talker (estimates ± SEM of the
    mixed model).
  source: Results, ABRs change systematically with worsening SNR, paragraph 4; Figure 4C
  quote: shows a significant effect of SNR on Wave V latency [ F (1,23) = 33.84; p = 6 × 10 −6 ; η p 2 =
    0.60; estimated intercept ± SEM, 7.458 ± 0.083 ms; estimated slope ± SEM, 0.061 ± 0.011 ms/log 2
    (# talkers)]
  statistics:
  - test: ANOVA following a linear mixed-effect model, effect of SNR
    statistic: F(1,23) = 33.84, partial eta squared = 0.60
    p: 6.0e-06
    n: 25 participants, 4 conditions
  expected:
  - quantity: model intercept (one talker, female participants)
    value: 7.458
    tolerance: 0.083
    unit: ms
  - quantity: model slope (female participants)
    value: 0.061
    tolerance: 0.011
    unit: ms per log2(number of talkers)
  criterion: Methods A, B and C on the 100 latencies. Reproduced when the SNR effect has p < 0.05 under C1
    and C2 and the intercept and slope are within tolerance under one. Partially reproduced when the
    test holds with a positive slope and an estimate is outside tolerance. The 0.8 ms tubing correction
    of the code, which moves the intercept by 0.1 ms, is shown as a variant.
- id: fig4c-latency-longer-in-males
  statement: Male participants have longer wave V latencies than female participants, by 0.375 ± 0.138 ms.
  source: Results, ABRs change systematically with worsening SNR, paragraph 4
  quote: and longer latencies for males ( F (1,23) = 7.37; p = 0.012; η p 2 = 0.24; estimated intercept ±
    SEM change for males, 0.375 ± 0.138 ms)
  statistics:
  - test: ANOVA following a linear mixed-effect model, main effect of gender
    statistic: F(1,23) = 7.37, partial eta squared = 0.24
    p: 0.012
    n: 16 female and 9 male participants
  expected:
  - quantity: change of intercept for males
    value: 0.375
    tolerance: 0.138
    unit: ms
  criterion: The model of fig4c-latency-snr-effect (A, B, C). Reproduced when the main effect of gender has
    p < 0.05 under C1 and C2 and the estimate is within tolerance under one. Partially reproduced when
    the test holds with longer latencies in males and the estimate is outside tolerance.
- id: fig4c-latency-slope-no-gender-difference
  statement: The change of wave V latency with SNR does not differ between male and female participants (no
    interaction between gender and SNR).
  source: Results, ABRs change systematically with worsening SNR, paragraph 4
  quote: but no interaction between gender and SNR [ F (1,23) = 0.21; p = 0.648; η p 2 = 9 × 10 −3 ;
    estimated change in slope ± SEM for males, −0.009 ± 0.019
  statistics:
  - test: ANOVA following a linear mixed-effect model, interaction of gender and SNR
    statistic: F(1,23) = 0.21, partial eta squared = 9 x 10^-3
    p: 0.648
    n: 16 female and 9 male participants
  criterion: A claim of absence, judged on the paper's test, the ANOVA of the model of
    fig4c-latency-snr-effect (C1). Reproduced when the interaction has p of 0.05 or more, not
    reproduced when it is below. The change in slope for males and its standard error (the paper has
    -0.009 ± 0.019 ms per doubling) are reported either way, as is the result under C2.
- id: fig5a-fast-recording-clean-to-minus3
  statement: In the clean, 0 dB and −3 dB conditions, 90% of recordings reach a waveform SNR of 0 dB in
    about 3 min, and all of them in under 5 min.
  source: Results, Responses are quick to record across stimulus SNR conditions, paragraph 1; Figure
    5A
  quote: For clean and 0 and −3 dB conditions, 90% of recordings took ∼3 min, and all were under 5 min
  depends_on:
  - fig5b-waveform-snr
  expected:
  - quantity: time by which 90% of recordings reach 0 dB, clean, 0 and -3 dB conditions
    value: 3
    tolerance: 0.3
    unit: min
  criterion: Waveform SNR as in fig5b-waveform-snr. The Methods do not say how the time to reach 0 dB is
    found, and the Results call it "the point in the acquisition at which the response waveform reaches an
    SNR of 0 dB". The plotting code (derive_cdf) settles it by extrapolation from the full 30 min, the
    SNR in dB growing as 10 log10 of time, so that the time is 30 min divided by the linear waveform
    SNR. That is the measure. Deriving the ABR from growing numbers of trials is shown as a variant.
    The 90% time is the first at which at least 90% of the 25 participants (23) have reached 0 dB. One
    number is printed for three conditions; the readings are (a) it holds for each of them; (b) it is
    the slowest of the three. Reproduced when the 90% time is within tolerance under one reading and
    the longest time is under 5 min in all three. Partially reproduced when only one of these holds.
- id: fig5a-recording-time-minus6
  statement: In the −6 dB condition, 90% of recordings reach a waveform SNR of 0 dB within 8 min and all of
    them within 9 min.
  source: Results, Responses are quick to record across stimulus SNR conditions, paragraph 1; Figure
    5A
  quote: For the −6 dB condition, 90 and 100% of recordings were completed in 8 and 9 min, respectively
  depends_on:
  - fig5b-waveform-snr
  expected:
  - quantity: time by which 90% of recordings reach 0 dB, -6 dB condition
    value: 8
    tolerance: 0.8
    unit: min
  - quantity: time by which all recordings reach 0 dB, -6 dB condition
    value: 9
    tolerance: 0.9
    unit: min
  criterion: Times as in fig5a-fast-recording-clean-to-minus3, by the plotting code's extrapolation from
    the full recording. Reproduced when both times are within tolerance. Partially reproduced when they
    are not but all recordings reach 0 dB in under 10 min, as the Discussion (Practicality for
    clinical measurement, paragraph 2) puts it.
- id: fig5a-median-under-2-min
  statement: The median time to reach a waveform SNR of 0 dB is under 2 min in all four SNR conditions.
  source: Discussion, Practicality for clinical measurement, paragraph 2; Figure 5A
  quote: The median time to reach criterion was under 2 min for all SNR conditions
  depends_on:
  - fig5b-waveform-snr
  criterion: Times as in fig5a-fast-recording-clean-to-minus3, by the plotting code's extrapolation from
    the full recording; the median over the 25 participants per condition. Reproduced when all four
    medians are under 2 min, partially reproduced when three are.
- id: fig5b-waveform-snr
  statement: After 30 min of recording per condition the mean waveform SNR is 15.8, 15.5, 14.7 and 11.8 dB
    for the clean, 0, −3 and −6 dB conditions, a difference of 4 dB between the extremes.
  source: Results, Responses are quick to record across stimulus SNR conditions, paragraphs 2 and 3;
    Figure 5B, dark line
  quote: The average SNRs were 15.8, 15.5, 14.7, and 11.8 for the clean through −6 dB conditions after the
    entire recording time of 30 min each ... The SNR difference of 4 dB between the two extreme
    conditions (clean and −6 dB) is smaller than might be expected
  expected:
  - quantity: mean waveform SNR, clean
    value: 15.8
    tolerance: 1.58
    unit: dB
  - quantity: mean waveform SNR, 0 dB
    value: 15.5
    tolerance: 1.55
    unit: dB
  - quantity: mean waveform SNR, -3 dB
    value: 14.7
    tolerance: 1.47
    unit: dB
  - quantity: mean waveform SNR, -6 dB
    value: 11.8
    tolerance: 1.18
    unit: dB
  - quantity: mean waveform SNR, clean minus -6 dB
    value: 4
    tolerance: 0.4
    unit: dB
  criterion: ABRs by A, all talkers averaged. Signal plus noise variance from 4 to 12 ms; noise variance
    as the mean of the variances of adjacent 8 ms segments of the prestimulus period; SNR is 10 log10
    of their difference over the noise variance (Methods, ABR analysis). The Methods do not give the
    extent of the prestimulus period; the plotting code (derive_cdf) uses 57 segments from -480 to -20
    ms, and that is followed. It also computes the SNR on the bandpass filtered ABR, sets values below
    -10 dB to -10, and averages the dB values over participants. Reproduced when all five values are
    within tolerance. Partially reproduced when they are not but the clean condition has the highest
    and the -6 dB condition the lowest mean. The code's 1500 Hz filter edge (B3) is a variant.
- id: extreme-snrs-amplitude-slope
  statement: The slope of wave V amplitude with SNR can be found from the clean and −6 dB conditions alone;
    these slopes explain 99.7% of the variance of those from all four conditions.
  source: Results, Responses are quick to record across stimulus SNR conditions, paragraph 4
  quote: For Wave V amplitude, the variance explained between the full and reduced datasets was 99.7% ...
    indicating that the intermediate SNRs offer essentially no additional information
  expected:
  - quantity: squared correlation of amplitude slopes, clean and -6 dB against all four conditions
    value: 99.7
    tolerance: 10
    unit: "%"
  criterion: Methods A and B. Per participant, a line with slope and intercept fitted to the four points
    and to the clean and -6 dB points only; the squared correlation of the two sets of slopes over the
    25 participants (Methods, Determining minimum necessary experimental conditions). The x values are
    log2 of the number of talkers, as in the plotting code. Reproduced when the value is within
    tolerance under B1 or B2.
- id: extreme-snrs-latency-slope
  statement: The slope of wave V latency with SNR can be found from the clean and −6 dB conditions alone;
    these slopes explain 97% of the variance of those from all four conditions.
  source: Results, Responses are quick to record across stimulus SNR conditions, paragraph 4
  quote: For latency it was 97%. Both of these are strikingly high, indicating that the intermediate SNRs
    offer essentially no additional information
  expected:
  - quantity: squared correlation of latency slopes, clean and -6 dB against all four conditions
    value: 97
    tolerance: 9.7
    unit: "%"
  criterion: As extreme-snrs-amplitude-slope, with wave V latency (A, B).
- id: inner-snrs-predict-poorly
  statement: Slopes from the two inner conditions alone (0 and −3 dB) explain only 36% (amplitude) and 8%
    (latency) of the variance of those from all four conditions, so the high values for the extreme
    conditions do not come from the shared data points.
  source: Results, Responses are quick to record across stimulus SNR conditions, paragraph 4
  quote: When we follow the same procedure but keep only the inner SNRs instead of the extremes, the
    variance explained by the reduced model is only 36 and 8% for Wave V amplitude and latency,
    respectively
  depends_on:
  - extreme-snrs-amplitude-slope
  - extreme-snrs-latency-slope
  expected:
  - quantity: squared correlation of amplitude slopes, 0 and -3 dB against all four conditions
    value: 36
    tolerance: 3.6
    unit: "%"
  - quantity: squared correlation of latency slopes, 0 and -3 dB against all four conditions
    value: 8
    tolerance: 0.8
    unit: "%"
  criterion: As extreme-snrs-amplitude-slope, with the 0 and -3 dB points as the reduced dataset, for
    amplitude and for latency. Reproduced when both values are within tolerance, the amplitude under B1
    or B2. Partially reproduced when a value is outside tolerance but, for both amplitude and latency,
    the inner conditions explain less than half of the variance and less than the extreme ones do.
- id: fig6a-amplitude-slope-no-correlation
  statement: The change of wave V amplitude with SNR, in microvolts, is not significantly correlated with
    the speech reception threshold across participants (r = −0.09).
  source: Results, Exploratory analyses find no correlation between ABR and behavioral speech-in-noise
    thresholds, paragraph 1; Figure 6A
  quote: The correlation between Wave V amplitude change (computed as the slope term of a first-order fit
    of each subject’s data) and speech reception threshold was not significant when expressed in
    microvolts ( r = −0.09; p = 0.65)
  statistics:
  - test: Pearson's r
    statistic: r = -0.09
    p: 0.65
    n: 25 participants
  data: with_inputs
  depends_on:
  - fig2-peaky-thresholds-same
  criterion: Thresholds for peaky speech (Methods, ABR analysis), measured as in
    fig2-peaky-thresholds-same, from the behavioral files named there. They are needed per participant,
    so they must carry the same participant numbers as the EEG; if that cannot be shown, the claim
    cannot be tested. Slopes from A and B. The Methods take each participant's slope from the mixed
    model; the Results take it from a first-order fit to the participant's data, and so does the
    plotting code for Figure 6 (numpy.polyfit against log2 of the number of talkers). A claim of
    absence, judged on the test as the Results describe it for the printed value, the first-order fit
    with Pearson's r, with B1. Reproduced when p is 0.05 or more, not reproduced when it is below. r is
    reported either way, with the results for B2 and for the mixed model's slopes beside it.
- id: fig6b-normalized-slope-no-correlation
  statement: The change of normalized wave V amplitude with SNR is not significantly correlated with the
    speech reception threshold across participants (r = 0.13).
  source: Results, Exploratory analyses find no correlation between ABR and behavioral speech-in-noise
    thresholds, paragraph 1; Figure 6B
  quote: or when normalized to each subject’s clean Wave V amplitude ( r = 0.13; p = 0.52)
  statistics:
  - test: Pearson's r
    statistic: r = 0.13
    p: 0.52
    n: 25 participants
  data: with_inputs
  depends_on:
  - fig2-peaky-thresholds-same
  criterion: As fig6a-amplitude-slope-no-correlation, with amplitudes divided by the participant's clean
    amplitude and the slope of the first-order fit to all four conditions, as in the plotting code.
    A claim of absence, reproduced when Pearson's r has p of 0.05 or more, not reproduced when it is
    below. The code correlates the second coefficient of numpy.polyfit, which is the intercept and not
    the slope, while the text says slope. The text is the test; the correlation with the intercept is
    shown as a variant, to see which of the two gives the printed r.
- id: fig6c-latency-slope-no-correlation
  statement: The change of wave V latency with SNR is not significantly correlated with the speech
    reception threshold across participants (r = 0.15).
  source: Results, Exploratory analyses find no correlation between ABR and behavioral speech-in-noise
    thresholds, paragraph 1; Figure 6C
  quote: The correlation between Wave V latency change and speech reception threshold was also not
    significant ( r = 0.15; p = 0.47)
  statistics:
  - test: Pearson's r
    statistic: r = 0.15
    p: 0.47
    n: 25 participants
  data: with_inputs
  depends_on:
  - fig2-peaky-thresholds-same
  criterion: As fig6a-amplitude-slope-no-correlation, with the slope of the first-order fit to wave V
    latency. A claim of absence, reproduced when Pearson's r has p of 0.05 or more, not reproduced when
    it is below. r is reported either way.
EOF
python tools/claims_check.py claims/polonenko-2025.yaml paper/10.1523-eneuro.0561-24.2025.txt
grep -nE '—|\brather\b' claims/polonenko-2025.yaml; awk 'length>104' claims/polonenko-2025.yaml
python -c "
import yaml;c=yaml.safe_load(open('claims/polonenko-2025.yaml'))['claims']
ids={x['id'] for x in c}
print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')],[d for x in c for d in x.get('depends_on',[]) if d not in ids])"
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I read the paper and its code and wrote `claims/polonenko-2025.yaml` with 28 claims. The quote checker reports 0 problems.

**Text read**
- I read the version PubMed Central serves (PMC11974362): main text, Methods, all legends, the review synthesis and the author response.
- The extended data are four figures (3-1 to 3-4). Only their legends were supplied, and no claim needs the images.
- There was no PDF, so no figure was seen and no value was read off one.

**Code read**
- `polonenkolab/peaky_snr` at commit `0973db8`.
- I did not open the dataset's files or the behavioral data files in the repository.

**Counts**

| Field | Claims |
|---|---|
| Quote | 28 |
| Statistics | 11 |
| Criterion | 28 |
| Expected values | 16 |

One claim uses only behavioral data (`elsewhere`), three combine EEG and behavior (`with_inputs`), and 24 use the dataset.

**Details left open, with the readings named**
- **Wave V amplitude:** it is read from the 500 Hz low-passed waveform, or from the unsmoothed ABR at the picked latencies, as the code does.
- **Mixed models:** the ANOVA type, degrees-of-freedom method and random-effect correlation are not given. The readings are correlated or uncorrelated intercept and slope, both with lmerTest defaults.
- **Amplitude falls in "every participant":** a negative fitted slope, or a fall at every step.
- **"Smallest responses" of the oldest three:** the clean amplitude, or the mean over conditions.
- **Two-thirds reduction:** the ratio of the means, or the mean of individual ratios.
- **"∼3 min" for three conditions:** it holds for each, or for the slowest.
- **Clean amplitude against slope:** no test is reported. Pearson's r is used, with model or fitted slopes.
- **Waves I and III:** there is no rule for "present" in a participant and no measure of wave III amplitude, which gets two readings.
- **"Clear" ABR:** there is no rule, so the paper's 0 dB waveform SNR threshold is used.

**Where the code and text differ** (the text is followed, the code is a variant)
- **Wave V picking:** the deposited code uses 7 to 10.8 ms and a 1500 Hz filter edge. The Methods say 6.8 to 11.5 ms and 2000 Hz.
- **Tubing delay:** the code corrects 0.8 ms, the Methods 0.9 ms.
- **Figure 6B:** the code correlates the fit's intercept, not its slope, so the printed r = 0.13 may be for the intercept.

**Likely misprints noted in the file**
- The ±0.02 dB on the threshold difference does not fit the printed t value.
- The partial eta squared values for gender in the normalized model do not fit their F values.

**Missing**
- The R script for the mixed models, its output and the picked peaks are not in the repository.
- The paper says all data are on OpenNeuro, but the code that made the deposit writes no behavioral data. The behavioral files are in the GitHub repository, and the correlation claims need them matched to the EEG by participant.

**Tolerance for the checker to review:** mean wave V latencies use 0.1 ms (one sample), because 10% would be about six times the whole effect.

## End of run

21 turns, 4 minutes, $1.83 at API prices, result: success.
