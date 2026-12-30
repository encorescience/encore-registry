# polonenko-2025 · claims-check · run 52684008660

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims tools docs; wc paper/*.txt; python tools/claims_check.py claims/polonenko-2025.yaml paper/*.txt; cat docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/polonenko-2025.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Polonenko & Maddox (2025), eNeuro 12(4), ENEURO.0561-24.2025.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
3	# protocol as stated in docs/protocol.md.
4	#
5	# Text read: the paper as served by PubMed Central (PMC11974362, open access JATS, flattened to
6	# paper/10.1523-eneuro.0561-24.2025.txt), with main text, Methods, all figure legends, the reviewers'
7	# synthesis and the authors' response. The extended data are four figures (3-1 to 3-4). Their legends
8	# are in the text and their images were not supplied; no claim's value rests on them. No PDF was
9	# supplied, so no figure was seen and no value below is read off a figure.
10	#
11	# Code read: github.com/polonenkolab/peaky_snr at commit
12	# 0973db8833a380bb4ee626446bdc406e1cb03210. It holds the stimulus, experiment and analysis scripts and
13	# the raw behavioral files (data_beh_crm, not opened). It does not hold the script of the linear
14	# mixed models (a comment says they were run with lmer in R), its output, the picked peaks or the
15	# derived responses. Files used below: analysis_peaky_snr_eeg_regressors.py (preprocessing, ABRs),
16	# analysis_peaky_snr_plotting.py (peak picking, waveform SNR, slopes, correlations, figures; called
17	# "the plotting code"), analysis_peaky_snr_crm.py (behavior), convert_eeg_bids.py (layout of the
18	# deposit). The dataset's files were not looked at.
19	#
20	# Data the paper used. 25 participants (19 to 37 years, mean 23.4, SD 5.5; 16 female, 9 male), normal
[... 662 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper tools docs; wc paper/*.txt; python tools/claims_check.py claims/polonenko-2025.yaml paper/*polonenko* paper/*0561*.txt 2>&1 | tail -20; wc docs/protocol.md; ls; git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 800 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/polonenko-2025.yaml paper/10.1523-eneuro.0561-24.2025.txt; head -c 27000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +27001 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -ln "^checks:" claims/*.yaml | head -3; f=$(grep -ln "^checks:" claims/*.yaml | head -1); grep -n -A25 "^checks:" $f; ls schemas; mkdir -p $TMPDIR/c && cd $TMPDIR/c && for f in analysis_peaky_snr_plotting.py analysis_peaky_snr_eeg_regressors.py analysis_peaky_snr_crm.py README.md convert_eeg_bids.py; do curl -sSf -O https://raw.githubusercontent.com/polonenkolab/peaky_snr/0973db8833a380bb4ee626446bdc406e1cb03210/$f || echo fail $f; done; wc -l *
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/c && cat README.md; git clone -q --filter=blob:none --no-checkout https://github.com/polonenkolab/peaky_snr r && cd r && git ls-tree -r --name-only 0973db88 | grep -v data_beh | head -60; for f in $(git ls-tree -r --name-only 0973db88 | grep '\.py$'); do git show 0973db88:$f > ../$(basename $f); done; wc -l ../*.py; cat ../analysis_peaky_snr_plotting.py
```

**Agent calls Bash**

```bash
sed -n 1,111p tools/claims_check.py; cat papers/datasets/polonenko-2025.yaml
```

```
<persisted-output>
Output too large (47.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/671a06dd-1c51-48c4-8a92-ff17ab15ead8/tool-results/bvfukxx9x.txt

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
LICENSE
README.md
analysis_code/analysis_peaky_snr_crm.py
[... 26 more lines not kept]
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/c; wc -l *.py; sed -n 1,420p analysis_peaky_snr_plotting.py
```

```
183 amp_models.py
   154 analysis_group_snr_eeg.py
   177 analysis_peaky_snr_crm.py
   246 analysis_peaky_snr_eeg_get_trials.py
   637 analysis_peaky_snr_eeg_regressors.py
   656 analysis_peaky_snr_eeg_regressors_loop.py
   334 analysis_peaky_snr_eeg_shuffled.py
   334 analysis_peaky_snr_eeg_shuffled_loop.py
  1178 analysis_peaky_snr_plotting.py
   127 compile_eeg_responses.py
   142 compile_eeg_responses_all_regressors.py
   458 convert_eeg_bids.py
    70 create_regressors.py
   451 crm_beh_2stim.py
   419 crm_beh_v2_used.py
   369 exp_peaky_snr.py
   370 exp_peaky_snr_v2.py
    69 ic_cn2018.py
   127 stim_info.py
  6501 total
[... 421 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/c; sed -n '421,$p' analysis_peaky_snr_plotting.py | head -c 29000
```

```
# df_vmd = pd.read_csv(f'{src}/group_data/v_model_coef.csv')
# v_lat_slope = np.moveaxis(np.array([
#     df_vmd[df_vmd['regressor'] == 'pulses']['lat_slope'],
#     df_vmd[df_vmd['regressor'] == 'anm-phase']['lat_slope']]), 0, 1)
# v_amp_slope = np.moveaxis(np.array([
#     df_vmd[df_vmd['regressor'] == 'pulses']['amp_slope'],
#     df_vmd[df_vmd['regressor'] == 'anm-phase']['amp_slope']]), 0, 1)

# %% AUTO wave V picks
# setup memory
v_lat = np.zeros((n_subs, n_regress, n_snrs))
v_latn = np.zeros((n_subs, n_regress, n_snrs))
v_ampp = np.zeros((n_subs, n_regress, n_snrs))
v_ampn = np.zeros((n_subs, n_regress, n_snrs))
v_ampp_lp = np.zeros((n_subs, n_regress, n_snrs))
v_ampn_lp = np.zeros((n_subs, n_regress, n_snrs))

# pick V latency based on low-pass filtered waveforms
# checked with 2, but this better for v'
w_pick = zero_filter(w_speech_filt, 150, 500, order=1)
[... 681 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/c; cat analysis_peaky_snr_eeg_regressors.py | head -c 29000
```

```
# -*- coding: utf-8 -*-
"""
Created on Fri Apr 19 17:31:17 2024

@author: mpolonen
"""

import numpy as np
import mne
import pathlib
from glob import glob
import scipy.signal as sig
from scipy.fftpack import fft, ifft
from expyfun.io import read_hdf5, write_hdf5
from expyfun import binary_to_decimals
import matplotlib.pyplot as plt
from mne.filter import resample
plt.ion()

# %% paths
[... 618 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/c; cat analysis_peaky_snr_crm.py | head -c 20000; grep -n -i "crm\|age\|sex\|gender\|trial" convert_eeg_bids.py | head -50
```

```
# -*- coding: utf-8 -*-
"""
Created on Tue May  7 14:11:28 2024

@author: mpolonen
"""

from expyfun.io import reconstruct_dealer, read_tab_raw, write_hdf5, read_hdf5
import numpy as np
import pathlib
from glob import glob
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
plt.ion()

# %% paths
src = pathlib.Path(__file__).parents[0].resolve().as_posix()
path_data = f'{src}/data/crm_beh/'
path_save = f'{src}/responses/crm/'
[... 189 more lines not kept]
```

**Agent**

The quotes and printed statistics hold up so far. One thing left to check is whether the linked code has a rule for "waves I and III present", because the claims file says no such rule exists.

**Agent calls Bash**

```bash
cd $TMPDIR/c; sed -n '1085,$p' analysis_peaky_snr_plotting.py; echo =====; grep -n -i "miss\|sub 19\|sub == 19" *.py; grep -rn -i "lmer\|wave i\b\|wave_i\|amp_lp" *.py; cd r; git ls-tree -r --name-only 0973db88 | sed 's#/[^/]*$##' | sort | uniq -c; git ls-tree -r --name-only 0973db88 | grep -i '\.R$\|csv\|group_data'; git ls-tree -r --name-only 0973db88 | grep data_beh | head -5; cd ..; sed -n 225,275p convert_eeg_bids.py; sed -n 85,160p analysis_group_snr_eeg.py
```

```
plt.plot(f, hw_freq)
    hw = np.fft.irfft(hw_freq)
    n_filt = int(100e-3 * fs)
    n_filt += (1 - n_filt % 2)
    hw = sig.windows.hann(n_filt) * np.roll(hw, n_filt // 2)[:n_filt]
    w_speech_wfilt = sig.fftconvolve(
        w_speech, hw[np.newaxis, np.newaxis, np.newaxis, :], 'same', axes=-1)
    plt.close('all')
    plt.plot(t_ms, w_speech[:, ri].mean(0).T)
    plt.plot(t_ms, w_speech_wfilt[:, ri].mean(0).T * w_speech[:, ri].mean(0)[
             :int(fs)].std() / w_speech_wfilt[:, ri].mean(0)[:int(fs)].std() - 0.2)

# %% See if cortical difference is related to behavior
if False:
    cort_diff = w_speech[..., len(t_ms) // 2:].var(-1) - \
        w_speech[..., :len(t_ms) // 2].var(-1)
    cort_diff = cort_diff[..., 3] / cort_diff[..., 0]
    plt.plot(cort_diff[:, 0], crm_th[:, 0].mean(-1), 'o')  # not correlated

# %% TO DO
[... 233 more lines not kept]
```

**Agent**

The claims file is sound overall. I'm now correcting the few places where the paper or its code shows it is wrong or incomplete.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/polonenko-2025.yaml'
s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
r("""#           code does (its v_amp, the measure in its figures).
""","""#           code does (its v_amp, the measure in its figures).
#    The code exports both for the mixed models (columns amp and amp_lp) and does not say which the
#    paper's models used.
""")
r("""#    when the fit is not singular. A type I or II ANOVA is shown as a variant.
""","""#    when the fit is not singular. A type I or II ANOVA is shown as a variant.
#    A participant's coefficient (Methods, "each participant's change") is the fixed slope, plus the
#    male change of slope for male participants, plus the participant's random slope. In R, coef() keeps
#    the male change in a column of its own, and its slope column alone leaves it out. That column alone
#    is a variant.
""")
r("""# - Not claimed: the talkers'""","""# - The Results say that males showed a shallower decrease in amplitude "with increasing SNR". The
#   amplitude decreases with decreasing SNR (same paragraph, and the signs of the estimates), so this
#   is read as a slip.
# - The Methods say that wave V latency, amplitude and normalized amplitude, and not only their slopes,
#   were tested against the CRM thresholds, and the legend of Figure 6 says that no wave V parameter
#   correlated. The paper prints no r or p for these and does not say in which condition they were
#   taken, and Figure 6 plots the slopes only, so only the slopes are claimed.
# - Not claimed: the talkers'""")
r("""    fig5b-waveform-snr, and that is used here. Reproduced when""","""    fig5b-waveform-snr, and that is used here, for each participant, as the Discussion calls wave V a
    large and distinct peak in each participant's response (Effects of speech masking on subcortical
    continuous speech encoding, paragraph 2). The outcome rests on an assumption, the use of this
    threshold for "clear". Reproduced when""")
r("""    the authors decided that a wave was present in a participant; the paper gives no rule. The number of
""","""    the authors decided that a wave was present in a participant; the paper gives no rule. The plotting
    code has a section meant "to see how often early waves are there", which keeps the wavelet
    coefficients that exceed those of responses to shuffled regressors (p of 0.05 or less) and plots the
    result, but it counts nothing and has no rule for a wave. The number of
""")
r("""number is printed for three conditions; the readings are (a) it holds for each of them; (b) it is
    the slowest of the three. Reproduced""","""number is printed for three conditions; the readings are (a) it holds for each of them; (b) it is
    the slowest of the three; (c) it is that of the 75 recordings of the three conditions taken
    together (the first time at which 68 have reached 0 dB). Reproduced""")
r("    value: 99.7\n    tolerance: 10\n","    value: 99.7\n    tolerance: 9.97\n")
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-30
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text and the linked code at the commit named (the plotting, regressors and
    behavior scripts in full or in the parts used, the others by search). Statements, sources, quotes,
    statistics and expected values agree with the paper. No figure image was supplied, so none was seen.
  - Opening comment, B, added that the plotting code exports both amplitudes (amp and amp_lp) for the
    mixed models, which bears on readings B1 and B2 and was not said.
  - Opening comment, C, added what a participant's coefficient is for a male participant, since the
    Methods take each participant's change from the model and the slope column of coef() leaves out the
    male change. It bears on fig4b-slope-proportional-to-clean-amplitude and the variants of Figure 6.
  - Opening comment, notes, added the slip "with increasing SNR" in the Results, and the untabulated
    correlations of wave V latency and amplitude with the thresholds, which the file passed over.
  - fig3-clear-abr-all-conditions, the use of 0 dB waveform SNR for "clear" is not the paper's, and the
    criterion did not say that the outcome rests on it; now marked as an assumption. The passage of the
    Discussion that supports judging each participant is cited.
  - fig3-waves-i-and-iii-visible, the criterion did not mention the wavelet section of the plotting
    code, the only place that addresses how often early waves are present; added, with what it lacks.
  - fig5a-fast-recording-clean-to-minus3, "90% of recordings" for three conditions can also mean the
    recordings of the three taken together; added as reading (c).
  - extreme-snrs-amplitude-slope, tolerance 10 changed to 9.97, 10% of the value as the file states.
  - Not settled, which amplitude (B1 or B2) and which picking window and filter edge gave the printed
    values; the Methods and the deposited code differ. Both readings and the variant B3 stay.
  - Not settled, the ANOVA type, degrees of freedom method and random-effect correlation of the mixed
    models; the R script is not in the repository.
  - Not settled, whether the printed r of Figure 6B is that of the slope or of the intercept; the code
    takes the intercept, the text says slope.
  - Not settled, how the authors judged waves I and III present in a participant, and how they compared
    wave III across conditions; the criteria of those two claims rest on choices named there.
'''
open(p,'w',encoding='utf-8').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/polonenko-2025.yaml paper/10.1523-eneuro.0561-24.2025.txt
grep -n -i "rather\|—" claims/polonenko-2025.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/polonenko-2025.yaml'));print(d['checks'][0]['date'],[type(x).__name__ for x in d['checks'][0]['changes']])"
rm -rf $TMPDIR/c $TMPDIR/e.py; git status --short claims; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file for `polonenko-2025` is **ready for an attempt** (`ready: true`). I corrected a few gaps in the criteria and opening notes, and no statement, quote, source, printed statistic or expected value was wrong.

**Checker, after my edits:** `claims/polonenko-2025.yaml: 28 claims, 28 quotes, 13 statistical values, 0 problems`

I checked it against the full text and the linked code at the pinned commit. No figure images were supplied, so I saw none. I did not open any data.

**Changes by claim**
- **`fig3-clear-abr-all-conditions`**: the paper gives no rule for "clear", so using a 0 dB waveform SNR is now marked as an assumption. I also cited the Discussion passage that supports judging each participant.
- **`fig3-waves-i-and-iii-visible`**: the criterion now mentions the wavelet section of the plotting code. It is meant to show how often early waves appear, but it counts nothing and sets no rule.
- **`fig5a-fast-recording-clean-to-minus3`**: I added a third reading, that "90% of recordings" pools the 75 recordings of the three conditions.
- **`extreme-snrs-amplitude-slope`**: the tolerance goes from 10 to 9.97, which is the 10% the file says it uses.
- **Opening comment**:
  - The code exports both wave V amplitudes for the mixed models.
  - A male participant's slope must include the male change of slope. This affects `fig4b-slope-proportional-to-clean-amplitude` and the Figure 6 variants.
  - The paper's "with increasing SNR" is noted as a slip for decreasing SNR.
  - The Methods also test latency and amplitude themselves against the speech thresholds. The paper prints no values for these, so they stay unclaimed.

**Still open**
- **Wave V amplitudes:** the Methods and the deposited code differ on how wave V is picked and filtered, so it is unclear which gave the printed values. The readings and the code variant stay in the file.
- **Mixed models:** the type of ANOVA, the degrees of freedom method and the random-effect correlation are unknown, because the R script is not in the repository.
- **Figure 6B:** the printed r = 0.13 may be for the intercept, which the code uses, and not the slope, which the text names.
- **Waves I and III:** the paper does not say how it judged them present in a participant, or how it compared wave III across conditions.

Only the claims file was changed, and nothing was committed.

## End of run

16 turns, 2 minutes, $1.39 at API prices, result: success.
