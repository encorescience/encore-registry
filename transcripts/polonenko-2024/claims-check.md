# polonenko-2024 · claims-check · run 52588547918

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims tools docs; wc paper/*.txt; for t in paper/*.txt; do python tools/claims_check.py claims/polonenko-2024.yaml $t; done; cat docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/polonenko-2024.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Polonenko & Maddox (2024), JASA Express Letters 4(11), 114401.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
3	# protocol as stated in docs/protocol.md.
4	#
5	# Text read: the version of record as served by PubMed Central (PMC11558516, open access JATS,
6	# flattened to paper/10.1121-10.0034329.txt), with main text, Methods and the legends of Figures 1
7	# to 4. No PDF was supplied, so no figure was seen; no value below is read off a figure.
8	#
9	# Missing. The supplement was not supplied and was not read. By the paper it holds the ABRs of each
10	# participant with the picked wave V peaks marked (one figure per f0), and the tables of the linear
11	# mixed-effects models of wave V amplitude and latency. Claims are written all the same, because the
12	# Results print the models' estimates, standard errors and p-values for every effect claimed except
13	# one: the slopes of amplitude and latency on f0, of which the Results print only the sign and
14	# p < 0.001 (claims fig3b-amplitude-falls-with-f0 and fig3b-latency-rises-with-f0, which therefore
15	# have no expected value). The Methods give the models and the paper's code runs them.
16	#
17	# Code read: github.com/polonenkolab/peaky_pitchshift at commit
18	# 052235eaf000754ef1899ab59ad8398b0d439568. It holds the stimulus, experiment, model and analysis
19	# scripts; no data, no picked peaks and no printed model output. Used below, by file name:
20	# analysis_eeg.py (preprocessing, ABR derivation), compile_peaks.py (automatic and hand-picked
[... 530 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper/ tools; wc paper/*.txt; for t in paper/*.txt; do python tools/claims_check.py claims/polonenko-2024.yaml $t; done; cat paper/*0034329*.txt | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
wc docs/protocol.md; grep -n '^#' docs/protocol.md; grep -n -i 'reader' docs/protocol.md | head -40; grep -l 'kind: agent' claims/*.yaml | head -3; grep -h -A12 '^checks:' claims/a*.yaml | head -40
```

```
819  8295 50016 docs/protocol.md
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/polonenko-2024.yaml paper/10.1121-10.0034329.txt; sed -n 43,197p docs/protocol.md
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
mkdir -p $TMPDIR/code && cd $TMPDIR/code && curl -sSL -m 60 https://codeload.github.com/polonenkolab/peaky_pitchshift/tar.gz/052235eaf000754ef1899ab59ad8398b0d439568 -o a.tgz; ls -la; tar xzf a.tgz && find . -type f | head -60; echo $TMPDIR
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code/peaky*/code_analysis; cat analysis_eeg.py; cat statistics_lmer.Rmd
```

```
# -*- coding: utf-8 -*-
"""
Created on Fri May 31 19:24:37 2024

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

src = pathlib.Path(__file__).parents[0].resolve().as_posix()
[... 600 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/peaky*/code_analysis; cat compile_peaks.py; grep -n -i 'xlim\|prominen\|t_start\|t_stop\|start\|stop\|mjp\|lp\b\|hp\b' peak_picker_code_pitch2.py | head -60; cat ../code_stimuli/stimulus_isi.py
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
[... 556 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/peaky*/code_analysis; wc -l analysis_plotting.py; sed -n 1,420p analysis_plotting.py
```

```
601 analysis_plotting.py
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
[... 402 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/peaky*/code_model; cat amp_models.py create_model.py; grep -v '^\s*#' ic_cn2018.py | head -150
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
[... 501 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/peaky*/; sed -n 420,601p code_analysis/analysis_plotting.py; echo =====CLICKS; cat code_stimuli/make_clicks.py; echo ====PICK; sed -n 95,190p code_analysis/peak_picker_code_pitch2.py; grep -n "x_min\|window =" code_analysis/peak_picker_code_pitch2*.py; grep -rn "_adj\|opt_params" code_model code_analysis --include=*.py | head -20; head -40 code_analysis/peak_picker_code_pitch2_model.py; cat README.md
```

```
plt.xticks(np.arange(-24, 24, 4))
    plt.yticks(np.arange(-.12, .13, .04))
    plt.xlim(xmin, xmax)
    plt.ylim(ymin, ymax)
    # plt.title(f'{f0} Hz')
    plt.text(xmin + (xmax - xmin) / 2, ymax,
             f'{f0} Hz', ha='center', va='center')
    if fi == 0:
        plt.legend(loc='upper left', **leg_kwargs)
    else:
        plt.gca().set_yticklabels([])
    sns.despine()
fig.text(0.5, 3.1/7, 'Latency (ms)', ha='center', va='top')
fig.text(0, 0.75, ylab_pot, rotation=90, ha='left', va='center')

ms = 6
ymin, ymax = 0.05, 0.2
# plt.subplot2grid((7, 6), (4, 0), colspan=3, rowspan=3)
plt.subplot2grid((7, 12), (4, 0), colspan=5, rowspan=3)
for si, stim in enumerate(stimuli):
[... 446 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n 'with_inputs\|with_labels\|elsewhere' docs/protocol.md; sed -n 320,372p docs/protocol.md; python - <<'E'
import numpy as np
for a in [(1.2,1.6),(1.8,2.3),(4.9,5.4),(0,.4),(.4,.7),(.3,.6)]: print(a,np.arange(*a,.1))
try:
    from scipy import stats
    n=15
    from itertools import product
except Exception as e: print(e)
c=[1]
for r in range(1,16):
    d=c+[0]*r
    for i in range(len(c)): d[i+r]+=c[i]
    c=d
P=[2*sum(c[:w+1])/2**15 for w in (10,28,44)]
print(P,P[0]*3,P[1]*1.5)
E
```

```
Exit code 1
149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
156:     rests on it. A claim on data in none of them is `data: elsewhere`, or
161:     recordings of its own, or on other data, are `data: elsewhere` when they
237:4. Decide what comes from outside the dataset. Data from elsewhere may be
246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
249:   - `with_labels` is for outside sources that only name or map codes the
279:   - `elsewhere` is for a claim whose data the dataset does not hold at
288:   - The notes of a `with_inputs` claim say which side a difference comes
299:     `data: elsewhere` instead (step 4).
   a window, a threshold, what a measure is compared with), take it from the
   paper: the main text, the Methods, the legends, the supplement or the code
   it links. Search all of them, and where they disagree, follow the order of
   reader, step 2. Record each detail taken as a deviation that quotes or
   cites the passage, and cite it too in the notebook or the helper, so that
   the verifier can check it. A detail taken this way never changes the
   claim's statement, expected values or criterion.
   - When the paper allows more than one reading of a detail that could
     change the outcome, run every reading, as for the readings a criterion
[... 47 more lines not kept]
```

**Agent**

Quotes and p-values pass the checker. Next I'm checking the grid arithmetic, the click trains and how the protocol defines `with_inputs`.

**Agent calls Bash**

```bash
sed -n 237,300p docs/protocol.md; python3 - <<'E'
import math
for a,b in [(1.2,1.6),(1.8,2.3),(4.9,5.4),(0,.4),(.4,.7),(.3,.6)]:
    n=math.ceil((b-a)/.1); print(a,b,n,[round(a+i*.1,2) for i in range(n)])
c=[1]
for r in range(1,16):
    d=c+[0]*r
    for i in range(len(c)): d[i+r]+=c[i]
    c=d
P=[2*sum(c[:w+1])/2**15 for w in (10,28,44)]
print(P,P[0]*3,P[1]*1.5)
E
cd $TMPDIR/code/peaky*/; cat code_stimuli/pip_trains_rme.py | head -170; sed -n 60,70p code_analysis/peak_picker_code_pitch2.py; grep -n -i "ear\|diotic" code_stimuli/combine_slices.py code_experiment/exp_peaky_pitch.py | head -40
```

```
4. Decide what comes from outside the dataset. Data from elsewhere may be
   used only when the claims file says the paper relies on it, it is public,
   and it is pinned: a DOI, or a repository at a commit. Record each under
   `inputs` in the attempt. A claim whose outside input is not public is
   blocked with `data_missing`, and its notes say where you looked.

   The registry judges the dataset, so claims that use outside data are
   kept apart:
   - Each claim says what its test uses: `data: dataset` (the default),
     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
     `with_inputs` and `elsewhere` claims are counted apart, each group on
     its own; the others count towards what is said about the dataset.
   - `with_labels` is for outside sources that only name or map codes the
     dataset already holds, such as stimulus names for its stimulus codes.
     They bring in no measurements. A link claim must confirm the names, and
     the missing names are recorded as a finding (`metadata_insufficient`).
   - When outside data has to be matched to the dataset's cells, sessions
     or subjects, a claim of its own (`kind: link`) tests the link. Link
     claims are the registry's checks, not findings of the paper, so the
     author adds them to the claims file; they are the only claims the
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
grep -il 'zilany\|cochlea\|simulat' claims/*.yaml | head -20; grep -n -i -B12 'zilany\|auditory nerve model\|pretrained\|GloVe' claims/*.yaml | grep 'data:' | head -20; grep -n "—\|rather" claims/polonenko-2024.yaml; grep -n "clicks\|n_ears\|\[None\]\|ear" $TMPDIR/code/peaky*/code_experiment/exp_peaky_pitch.py | head -30
```

```
claims/aksenov-2026.yaml
claims/alagapan-2016.yaml
claims/alonso-2020.yaml
claims/andrews-2024.yaml
claims/atanas-2023.yaml
claims/athalye-2023.yaml
claims/azimi-2020.yaml
claims/balakrishnan-2025.yaml
claims/baratham-2022.yaml
claims/belal-2026.yaml
claims/berg-2018.yaml
claims/bezaire-2016.yaml
claims/bianchi-2022.yaml
claims/bierlich-2024.yaml
claims/bonnevie-2013.yaml
claims/bouchard-2013.yaml
claims/brudner-2026.yaml
claims/bruno-2017.yaml
claims/buccino-2020.yaml
claims/buccino-2024.yaml
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
p='claims/polonenko-2024.yaml'
s=open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a)
    s=s.replace(a,b)
r("""#    rounds to 0.8 ms. This moves all latencies alike and changes no claim here.
""","""#    rounds to 0.8 ms. This moves all latencies alike and changes no claim here.
#    One more, in the stimuli. The Methods say all stimuli were played diotically, but the click code
#    (pip_trains_rme.py, exp_peaky_pitch.py) draws an independent click train for each ear. This is
#    why the click cross correlation is computed per ear. Use the trains as they are stored.
""")
r("""#      (B1) the authors' second-pass picks ("mjp"), if the dataset holds them;
""","""#      (B1) the authors' second-pass picks ("mjp"), if the dataset holds them; for the claims read
#           from the means of Figure 3(b) without a test, the average of the two passes, which that
#           figure plots, is shown beside them;
""")
r("""#   The text alone cannot settle this. See the two fig3a-correlation claims.
""","""#   The text alone cannot settle this. The Discussion says the even/odd correlations were high
#   ("(>0.9; see Sec. 3.2 )"). That fits the printed split-half medians at 123 and 150 Hz (0.96, 0.93)
#   but not at 183 Hz (0.83), and fits none of the values printed for male/female (0.89, 0.89, 0.80),
#   so it speaks for the text as printed. See the two fig3a-correlation claims.
# - The paper cites version 1.0.2 of the dataset, the README of its code version 1.0.4.
# - create_model.py as deposited ends at the grid search. The step that applies the chosen settings to
#   all nine stimuli is described in the README and its output (w_model_adj_clicks, w_model_adj_speech)
#   is read by the analysis scripts, but the code of that step is not in the repository.
""")
r("""    judged on the paper's test, a two-sided Mann-Whitney U test of the 11 against the 15 ratios.
""","""    judged on the paper's test, a Mann-Whitney U test of the 11 against the 15 ratios, two-sided as in
    analysis_plotting.py (scipy's default).
""")
r("""the clicks. Reproduced when amplitude falls with f0 for both narrators and the effect has p < 0.05
    under both readings. The slopes in nV/Hz are reported.""","""the clicks. The slope for female speech is the coefficient of rate plus that of female speech by
    rate. Reproduced when both narrators' slopes are negative and the effect has p < 0.05 under both
    readings; if the readings differ, the outcome rests on an assumption. The slopes in nV/Hz are
    reported.""")
r("""of the test. Reproduced when latency rises with f0 for both narrators and the effect has p < 0.05
    under both readings. The slopes in ms/Hz are reported.""","""of the test. Reproduced when both narrators' slopes are positive and the effect has p < 0.05 under
    both readings; if the readings differ, the outcome rests on an assumption. The slopes in ms/Hz are
    reported.""")
r("""than the speech ABRs,
    with waves I and III visible.""","""than the speech ABRs,
    its waves I and III being more distinct.""")
r("""    clicks than for either narrator. Each is""","""    clicks than for either narrator, which is nearest to the Discussion's "less distinct earlier
    component waves" for speech. Each is""")
r("""    amplitude (methods A and B), averaged over participants, at each matched rate. Reproduced when it
    is nearer to 1 at all three rates than""","""    amplitude (methods A and B), averaged over participants, at each matched rate. The paper does not
    say which narrator's speech is meant. The readings are (a) male speech and (b) female speech, each
    against the same narrator in the earlier study where it reports them apart. Reproduced when it
    is nearer to 1 at all three rates than""")
r("""    fullest bin lies within 10% (the registry's default tolerance) of""","""    centre of the fullest bin lies within 10% (the registry's default tolerance) of""")
r("""which is judged by its shape; the fullest bin is
    among the shortest intervals, not near the inverse of the rate, and the standard deviation is
    within 10% of the mean, as an exponential has.""","""which is judged by its shape with two
    checks that are the registry's, not the paper's. The fullest bin is nearer to zero than to the
    inverse of the rate, and the standard deviation is within 10% of the mean, as the two are equal in
    an exponential.""")
r("""The same settings are used for all nine stimuli.
""","""The same settings are used for all nine stimuli
    (README of the code). The auditory nerve model is run with the Python package cochlea
    (https://pypi.org/project/cochlea/) and the later stages with ic_cn2018.py from
    https://github.com/HearingTechnology/Verhulstetal2018Model, as the README says.
""")
r("""is allowed if the rise from
    123 to 183 Hz holds).""","""is allowed if the rise from
    123 to 183 Hz holds; this allowance is the registry's, for the sampling step).""")
r("""    the paper has no test and no threshold. "Not replicated" can be read as (a) male wave V is not
    larger than female at all three f0s in the model; (b) the modeled male minus female amplitude,
    averaged over the three f0s, is smaller than the measured one (fig3b-male-larger). Reproduced when both hold. If only one holds, the outcome rests on an
    assumption.""","""    the paper has no test and no threshold. "Not replicated" can be read as (a) in the model, male wave
    V is no larger than female at one f0 or more, so that the measured ordering is not found
    throughout; (b) the modeled male minus female amplitude, averaged over the three f0s, is smaller
    than the measured one (fig3b-male-larger). Reproduced when both hold. If only one holds, the
    outcome rests on an assumption.""")
for i in ["fig4-model-speech-f0-trend","fig4-model-clicks-larger-earlier","fig4-model-click-latency-flat","fig4-model-no-talker-difference"]:
    k=s.index("- id: "+i+"\n"); j=s.index("  depends_on:\n",k)
    s=s[:j]+"  data: with_inputs\n"+s[j:]
if not s.endswith("\n"): s+="\n"
s+='''checks:
- date: 2026-12-29
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text and the paper's code at the commit named in the opening comment. All
    quotes, statistics and expected values agree with the text; none was changed.
  - Header A. Added that the click code draws an independent train for each ear, while the Methods say
    diotic; the file had taken "diotically" as it stands.
  - Header B1. Added the average of the two picking passes for the claims read from Figure 3(b) means,
    because analysis_plotting.py plots that average.
  - Header notes. Added what the Discussion says of the even/odd correlations (above 0.9), which bears
    on the possible exchange of labels and was not mentioned.
  - Header notes. Added that the paper and the README cite different dataset versions, and that the
    step applying the fitted model settings to all stimuli is missing from the deposited code.
  - fig1b-ratio-as-in-previous-work, criterion. The Methods do not say the test is two-sided; the code
    is now cited for it.
  - fig3b-amplitude-falls-with-f0 and fig3b-latency-rises-with-f0, criterion. Said how each narrator's
    slope is read from the model, and what follows if the two readings of the p-value differ.
  - fig3a-clicks-distinct-early-waves, statement. "Visible" replaced by "more distinct"; the paper
    compares distinctness and does not say the waves are absent from speech. The criterion now cites
    the Discussion's wording for reading (b).
  - click-speech-gap-smaller-than-before, criterion. Which narrator's speech enters the ratio was
    neither given nor named as open; two readings added.
  - fig2-isi-distributions, criterion. The place of the fullest bin and "among the shortest intervals"
    were undefined; both are now defined, and the checks of the exponential shape are marked as the
    registry's, since the paper gives none.
  - fig4-model-speech-f0-trend, criterion. Cited the README for the use of one setting for all stimuli
    and for where the two outside models are; marked the one-sample allowance as the registry's.
  - The four fig4 claims, data. Set to with_inputs, because their test runs two outside models
    (Zilany et al., 2014; Verhulst et al., 2018), which the protocol (Reader, step 4) counts as outside
    data.
  - fig4-model-no-talker-difference, criterion. Reading (a), "not larger than female at all three f0s",
    could be taken in two ways; it now says at one f0 or more.
  - Not settled. The supplement (individual ABRs with the picked peaks, mixed model tables) was not
    supplied. The slopes of amplitude and latency on f0 therefore have no expected value, and which
    test their p < 0.001 belongs to stays open.
  - Not settled, fig3a-correlation claims. Whether the printed medians were exchanged between
    male/female and split-half cannot be decided from the text and the code.
  - Not settled, fig3b-click-slopes-similar. The amplitude slope difference (0.32, SE 0.21) does not
    fit its printed p < 0.001, and the text calls the slopes similar. The criterion leaves the p-value
    out of the outcome.
  - Not settled. The rule for picking wave V by eye is not written down, so every wave V claim rests on
    the readings of B unless the authors' picks are available.
'''
open(p,'w',encoding='utf-8').write(s)
E
python3 $TMPDIR/ed.py && python tools/claims_check.py claims/polonenko-2024.yaml paper/10.1121-10.0034329.txt; grep -n "—\|rather" claims/polonenko-2024.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/polonenko-2024.yaml'));print(d['checks'][0]['date'],[type(x).__name__ for x in d['checks'][0]['changes']],[c['id'] for c in d['claims'] if c.get('data')])"; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/polonenko-2024.yaml: 23 claims, 23 quotes, 13 statistical values, 0 problems` (same result before and after my edits)

I checked the file against the full text and the paper's code at the commit it cites. All quotes, statistics and expected values match the paper, so I changed none of them. Each main finding has a claim, and no claim comes from another source.

**The file is ready for an attempt (`ready: true`).** Nothing was committed.

**Changes**
- **Opening comment:**
  - The click code draws a separate train for each ear, though the Methods say diotic.
  - Figure 3(b) plots the average of the two peak-picking passes.
  - The Discussion says split-half correlations were above 0.9, which favours the medians as printed.
  - The paper and README cite different dataset versions.
  - The code that applies the fitted model settings to all stimuli is not in the repository.
- **`fig1b-ratio-as-in-previous-work`:** the two-sided test is now credited to the code, since the Methods do not state it.
- **`fig3b-amplitude-falls-with-f0`, `fig3b-latency-rises-with-f0`:** the criteria now say how each narrator's slope is read, and what happens if the two p-value readings differ.
- **`fig3a-clicks-distinct-early-waves`:** "visible" is now "more distinct", because the paper does not say these waves are absent from speech.
- **`click-speech-gap-smaller-than-before`:** the paper does not say which narrator's speech is meant, so I added two readings.
- **`fig2-isi-distributions`:** two vague bin criteria are now defined, and the checks of the exponential shape are marked as the registry's.
- **`fig4-model-speech-f0-trend`:** it now cites the README for the shared settings and the sources of the outside models. The one-sample allowance is marked as the registry's.
- **All four `fig4` claims:** now `data: with_inputs`, because they run outside models, which I read protocol step 4 as counting as outside data.
- **`fig4-model-no-talker-difference`:** reworded a reading that could be taken two ways.

**Still open**
- **Supplement:** it was not supplied, so the two slopes on f0 have no expected values, and it is unclear which test their p < 0.001 belongs to.
- **Correlation medians:** the code's print labels are swapped, so the male/female and split-half medians may be exchanged. The text and code cannot settle this.
- **`fig3b-click-slopes-similar`:** the amplitude slope difference (0.32 ± 0.21) does not fit its printed p < 0.001. The p-value does not decide the outcome.
- **Wave V picking:** peaks were picked by eye with no written rule, so these claims rest on the listed readings unless the authors' picks are available.

## End of run

17 turns, 2 minutes, $1.31 at API prices, result: success.
