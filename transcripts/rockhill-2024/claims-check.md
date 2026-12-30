# rockhill-2024 · claims-check · run 52655664320

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims | head -50; ls -la paper; for t in paper/*.txt; do echo "== $t"; python tools/claims_check.py claims/rockhill-2024.yaml "$t"; done; wc paper/*.txt; grep -n "Reader" docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/rockhill-2024.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

Result: not kept, because it reads the paper's text.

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

```
1	# Claims for Rockhill et al. (2024), PLOS ONE, "Investigating the Triple Code Model in numerical
2	# cognition using stereotactic electroencephalography", on OpenNeuro ds005415.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read. The version of record from PubMed Central (PMC11614211), in
7	# paper/10.1371-journal.pone.0313155.txt: abstract, Introduction, Methods, Results, legends of
8	# Figures 1 to 9, Table 1, Discussion. The one supporting file (s001.docx) is the response to
9	# reviewers, with small copies of earlier figures; it was read for method details only and no
10	# claim comes from it. No PDF was supplied, so the published figures were not seen. What only
11	# they show (the names and accuracies of the best contacts, the per-region colours) is not known
12	# here, and every claim rests on the text and the legends.
13	#
14	# Code read. github.com/alexrockhill/numbers, commit ccbf7103c0feff096f03bf6c2566906398e47948
15	# (2024-08-19), which the Methods link for the task. It holds the jsPsych task (tasks/numbers) and
16	# also the analysis: params.py, utils.py (loading, rejection, spectrograms), 02_find_ch_pos.py
17	# (contact labels), 08_PCA_SVM_classifier.py (classification), 09_plot_classifier.py (Figure 3
18	# counts, region maps, feature maps, best contacts). The history before the commit cf10e1d
19	# ("publication version") was read where the final code and the text disagree.
20	#
[... 512 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0313155.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd "$TMPDIR" && mkdir -p code docx && git clone -q https://github.com/alexrockhill/numbers code 2>&1 | tail -3; cd code && git log --oneline | head -20; ls; wc -l *.py; cd ../docx && unzip -q -o paper/*.docx && python3 -I -c "
import re
t=open('word/document.xml',encoding='utf8').read()
t=re.sub(r'</w:p>','\n',t);print(re.sub(r'<[^>]+>','',t)[:40000])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -l "checks:" claims/*.yaml | head -4; f=$(grep -l "kind: agent" claims/*.yaml | head -1); echo $f; grep -n -A25 "^checks:" $f; ls papers/author-notes 2>/dev/null | grep rock; cat papers/datasets/rockhill-2024.yaml; grep -n -i "check" schemas/*claim* schema/*claim* 2>/dev/null | head
```

```
claims/abadchi-2020.yaml
claims/abramson-2023.yaml
claims/adams-2017.yaml
claims/agarwal-2018.yaml
claims/abadchi-2020.yaml
909:checks:
910-- date: 2026-12-27
911-  kind: agent
912-  model: "claude-opus-5-6"
913-  ready: true
914-  changes:
915-  - Read against the full text and the figure images on the publisher's site (version 3). The six
916-    p-values the checker does not find were in the file before and are in the text as powers of ten.
917-  - Opening comment, M8, the length of the peri-SWR trace and whether later ripples of a bundle count as
918-    events of their own are open in the Methods and were not named; added, with readings.
919-  - fig1c-voltage-tracks-lfp, Pearson at zero lag was not marked as a choice; the paper names no
920-    coefficient.
921-  - fig1s2-emg-pupil, the 50 ms limit on zero lag was the only reading and is not in the paper; the panel
922-    spans 100 s, so 1 s is added as a reading. The maximum must be positive, as drawn, in place of
923-    the largest absolute value.
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code" && git rev-parse HEAD && cat 08_PCA_SVM_classifier.py params.py && cat 09_plot_classifier.py
```

```
ccbf7103c0feff096f03bf6c2566906398e47948
import sys
import os
import os.path as op
import numpy as np

from scipy import stats
from sklearn.model_selection import KFold
from sklearn.svm import SVC
from sklearn.decomposition import PCA

import mne

from params import BIDS_ROOT as bids_root
from params import SUBJECTS as subjects
from params import ALPHA as alpha
from params import N_COMPONENTS_USE as n_components_use
# from params import N_COMPONENTS_USE_PSD as n_components_use_psd

from utils import load_raw, laplacian_reference, load_df, compute_tfr  # , compute_psd
[... 703 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code" && cat utils.py 02_find_ch_pos.py
```

```
import os
import os.path as op
import numpy as np
import matplotlib.pyplot as plt
from functools import reduce

import mne
import mne_bids
import pandas as pd
from autoreject import get_rejection_threshold

from params import BIDS_ROOT as bids_root
from params import PLOT_DIR as plot_dir
from params import FREQUENCIES as freqs
from params import EVENTS as event_dict

subjects_dir = op.join(bids_root, "derivatives")

DESTRIEUX_DICT = {
    "G_and_S_frontomargin": "Fronto-marginal gyrus (of Wernicke) and sulcus",
[... 745 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code" && sed -n 1,130p 04_hga_brain_plot.py; grep -n -i "durations\|Cue Start\|duration" 00_ieeg_preprocessing.py | head -40; git log --stat --format='%h %ad %s' -- 08_PCA_SVM_classifier.py 09_plot_classifier.py | head -60; for c in $(git log --format=%h -- 08_PCA_SVM_classifier.py params.py| head -12); do echo "== $c"; git show $c:08_PCA_SVM_classifier.py 2>/dev/null | grep -n "n_components\|tmin\|tmax\|KFold\|train_test\|mirror\|\[::-1\]\|concat\|permut" | head -30; done
```

```
import os
import os.path as op
import numpy as np

import mne
import matplotlib.pyplot as plt

from params import PLOT_DIR as plot_dir
from params import BIDS_ROOT as bids_root
from params import TEMPLATE as template
from params import SUBJECTS as subjects

from utils import load_raw, bipolar_reference, load_df, reject_epochs

l_freqs = np.concatenate([np.arange(70, 111, 5), np.arange(125, 151, 5)])

for sub in subjects:
    keep_fname = op.join(bids_root, 'derivatives', f'sub-{sub}', 'ieeg', 'keep.npz')
    if not op.isfile(keep_fname):
        raw = load_raw(sub)
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code" && find tasks -type f | grep -v -i "png\|wav\|mp3\|jpg\|jspsych" | head -30; grep -rn "catch\|beep\|written\|n_trials\|randomInt\|1500\|3500" tasks --include=*.js --include=*.html --include=*.py --include=*.php -i | cut -c1-200 | grep -v jspsych-6 | head -50
```

```
tasks/numbers/index.html
tasks/numbers/symbols/orig/crosswalk.jpeg
tasks/numbers/symbols/orig/pi.jpeg
tasks/numbers/README-numbers-JS.md
tasks/numbers/beeps/silent2.mp4
tasks/numbers/js/jquery-1.7.1.min.js
tasks/numbers/js/rng.js
tasks/numbers/php/save_data_append.php
tasks/numbers/configuration/experiment_variables_fmri.js
tasks/numbers/configuration/text_variables.js
tasks/numbers/configuration/experiment_variables.js
grep: tasks/numbers/js/jspsych/._plugin-categorize-image.js: binary file matches
grep: tasks/numbers/js/jspsych/._plugin-image-keyboard-response.js: binary file matches
grep: tasks/numbers/js/jspsych/._plugin-audio-slider-response.js: binary file matches
grep: tasks/numbers/js/jspsych/._plugin-webgazer-calibrate.js: binary file matches
grep: tasks/numbers/js/jspsych/._plugin-categorize-animation.js: binary file matches
grep: tasks/numbers/js/jspsych/._plugin-audio-button-response.js: binary file matches
grep: tasks/numbers/js/jspsych/._plugin-instructions.js: binary file matches
grep: tasks/numbers/js/jspsych/._plugin-webgazer-init-camera.js: binary file matches
grep: tasks/numbers/js/jspsych/._plugin-external-html.js: binary file matches
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code" && sed -n 30,110p 00_ieeg_preprocessing.py; grep -n "bads\|reject_epochs\|keep" 00*.py 01*.py 03*.py 05*.py 06*.py 07*.py | head -40; echo; git log --oneline | wc -l; for c in $(git log --format=%h); do git show $c:params.py 2>/dev/null | grep -n "baseline=\|cue=\|N_COMPONENTS_USE =\|^ALPHA\|event=\|go=" | tr '\n' '|' ; echo " $c"; done | uniq -c -w 150 | head -60
```

```
"""

"""# fix audio timing
import mne_bids
import pandas as pd
from shutil import copyfile
from params import SUBJECTS as subjects
from utils import load_raw, load_df
bids_root = BIDS_DIR
BEEP_DURATIONS = [0.130612, 0.600816, 1.071020, 1.541224, 2.011429]
SOUND_DURATIONS = [1.175510, 1.097143, 1.123265, 1.201633, 1.280000,
                   1.201633, 1.280000, 1.044898, 1.280000]
for sub in subjects:
    path = mne_bids.BIDSPath(root=bids_root, subject=str(sub), task="numbers", run="1")
    events_fname = path.directory / "ieeg" / (path.basename + "_events.tsv")
    if op.isfile(str(events_fname).replace('events.tsv', 'events2.tsv')):
        copyfile(str(events_fname).replace('events.tsv', 'events2.tsv'), events_fname)
    '''if op.isfile(str(events_fname).replace('events.tsv', 'events2.tsv')):
        continue
    else:
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code" && cat tasks/numbers/configuration/experiment_variables.js | head -60; sed -n 120,260p tasks/numbers/index.html; git log --format='%h %ad %s' --date=short --all -- '*SVM*' '*svm*' '*classif*' | head -30
```

```
/* #########################################################################

  Customize the experiment

########################################################################## */

// ----- THE DEFAULT VALUES -----
var subjID = "test";  // the subject identifier code, will be filled in by the survey
var age = "-1";     // will be filled in by survey
var gender = "n/a";  // will be filled in by survey
var stimuli; // the order of the stimuli to be shown, must be decided after trials
var run = "1";
var n_trials = 400;  // the default number of trials
var n_blocks = 4;
var break_interval = 15000;  // 15 s break

// ----- THE STIMULI AND RESPONSES -----
// locate the stimuli that will be used in the experiment
var pd = true;  // whether to add photodiode dark square in the corner during fixation
var r = 20;  // dot size
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code" && for c in cb58c09 6370fa8; do echo "=== $c"; git ls-tree --name-only $c | tr '\n' ' '; for f in $(git ls-tree --name-only $c | grep -i "svm\|plot_class\|classif"); do echo "--- $f"; git show $c:$f | grep -n "comps\b.*=\|baseline\|repeat\|::-1\|KFold\|train_test_split\|n_splits\|permutation\|threshold\|alpha\|sig_thresh =\|image_thresh\|binom\|cluster\|T_corr\|isnan" | head -70; done; done; git show cb58c09:utils.py | grep -n "\-2.5\|::-1\|median\|std"
```

```
=== cb58c09
.gitignore 0_ieeg_preprocessing.py 10_plot_roi_time_course.py 11_plot_roi_classifier.py 1_warp_to_template.py 2_find_ch_pos.py 3_plot_anatomy.py 4_hga_brain_plot.py 5_compute_psds.py 6_a_priori_analysis.py 7_PC_optimization.py 8_PCA_SVM_classifier.py 9_plot_classifier.py LICENSE PCA_SVM_classifier_old.py README-numbers-JS.md README.md anonymize_vid.py beeps beeps_old configuration ieeg_preprocess_old.py index.html index_fmri.html js make_beeps.sh numbers_exp.py numbers_viz.py params.py php plotting.py prelim.py preprocess.py schematic.py sounds sounds_old utils.py worksheet.py x_psd_analysis.py --- 11_plot_roi_classifier.py
15:from params import ALPHA as alpha
22:sig_thresh = 0.95  # stats.binom.ppf(1 - alpha, 20, 0.5) / 20
29:    alpha=0.2,
65:    brain_kwargs, subjects_dir=fs_subjects_dir, alpha=0.2))
68:    alpha=0.25, smooth=0.9
71:comp1 = 'spoken-beeps_baseline'
72:comp2 = 'arabic-dots_baseline'
118:    brain_kwargs, subjects_dir=fs_subjects_dir, alpha=0.1))
121:    alpha=0.25, smooth=0.9
124:comp1 = 'spoken-beeps_baseline'
125:comp2 = 'arabic-dots_baseline'
--- 8_PCA_SVM_classifier.py
8:from sklearn.model_selection import KFold
16:from params import ALPHA as alpha
43:comps = ["number", "magnitude", "symbolic", "modality"]
54:    threshold = stats.distributions.t.ppf(1 - alpha, n_trials - 1)
62:        scores, eigenvectors, pca_vars, svm_coef, clusters, n_epochs = (
86:                # a: cluster permutation statistics
[... 248 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code" && grep -n "raw.info\[.bads\|bads" *.py | head -20; python3 -I - <<'E'
from math import comb
c=0
for k in range(41):
    c+=comb(40,k)/2**40
    if 25<=k<=29: print(k,c)
E
sed -n 200,260p schemas/claims.schema.json; sed -n 80,120p schemas/claims.schema.json
```

```
04_hga_brain_plot.py:77:        raw.drop_channels(raw.info['bads'])
07_PC_optimization.py:37:    raw.drop_channels(raw.info['bads'])
07_PC_optimization.py:108:raw.drop_channels(raw.info['bads'])
07_PC_optimization.py:164:    raw.drop_channels(raw.info['bads'])
07_PC_optimization.py:226:    raw.drop_channels(raw.info['bads'])
07_PC_optimization.py:287:    raw.drop_channels(raw.info['bads'])
08_PCA_SVM_classifier.py:62:    raw.drop_channels(raw.info['bads'])
schematic_tfr.py:49:raw.drop_channels(raw.info['bads'])
utils.py:168:                       if np.isnan(pos).any()] + raw.info['bads'])
utils.py:219:                       if np.isnan(pos).any()] + raw.info['bads'])
utils.py:259:    raw.drop_channels(raw.info['bads'])
utils.py:311:                raw.info["bads"].append(ch)
25 0.9596547661240038
26 0.9807613458578999
27 0.9917054983125126
28 0.9967867119521543
29 0.9988892831133853
            "then": {
              "required": [
                "where"
[... 100 more lines not kept]
```

**Agent**

The old commits hold details the final code dropped, including a one-sample cluster test that matches the Methods' wording. I'm reading that part exactly before editing.

**Agent calls Bash**

```bash
cd "$TMPDIR/code" && git show cb58c09:PCA_SVM_classifier_old.py | sed -n 28,206p; git log -3 --format='%h %ad' --date=short cb58c09 -- PCA_SVM_classifier_old.py; git show cb58c09:utils.py | sed -n 318,366p; git show cb58c09:9_plot_classifier.py | sed -n 262,420p
```

```
# %%
# The main classification
#
# 1) All numbers vs ITI
# 2) By presentation modality

rng = np.random.default_rng(seed=33)

for sub in subjects:
    n_epochs = dict()  # check that the number of epochs is the same
    raw = load_raw(sub)
    keep = reject_epochs(raw)
    n_trials = keep.sum()
    threshold = stats.distributions.t.ppf(1 - alpha, n_trials - 1)
    # use filtered raw for evoked
    raw_filtered = raw.copy().filter(l_freq=0.1, h_freq=40)
    # compute power, do manually for each channel to speed things up
    for i, ch in enumerate(raw.ch_names):
        elec_name = "".join([letter for letter in ch if not letter.isdigit()]).rstrip()
        number = "".join([letter for letter in ch if letter.isdigit()]).rstrip()
[... 260 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code" && for c in $(git log --format=%h -- utils.py); do echo "$c $(git show $c:utils.py | grep -c 'reject_epochs') $(git show $c:utils.py | grep -c 'tfr._data\[:, :, ::-1\]')"; done | head -40; for c in $(git log --format=%h -S'reject_epochs(' ); do echo "$c"; git grep -n "reject_epochs(" $c -- '*.py' | head -5; done | head -40; git log --format='%h %ad %s' --date=short -S'permutation_cluster_1samp_test' | cat; git log --format='%h %ad %s' --date=short -S'image_thresh' | cat
```

```
cf10e1d 1 0
025af16 1 2
5b2aeb2 1 2
744fa8b 1 2
d657adc 1 2
54f88b1 1 2
4f1fe41 1 2
620149c 1 2
f25b4a2 1 2
ccf259b 1 2
b475e1d 1 0
60c6a35 1 0
54539da 1 0
1336504 1 0
1a61f06 1 0
e6b5f13 1 0
3a17c1d 1 0
98fc48a 1 0
9ff69ea 1 0
3b4dd1f 1 0
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cat > "$TMPDIR/ed.py" <<'E'
p='claims/rockhill-2024.yaml'
s=open(p,encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r('''#    channel that exceeds the threshold on more epochs than a quarter of those kept is marked bad,
#    and the threshold is estimated again. Catch trials are left out (code 08, "~df.response_trial"; the
#    text does not say).
''','''#    channel that exceeds the threshold on more epochs than a quarter of those kept is marked bad,
#    and the threshold is estimated again without it. That mark is not saved (code 04 stores only the
#    kept trials), so code 08 still classifies the contact; leaving it out is a variant. Catch trials
#    are left out (code 08, "~df.response_trial"; the text does not say).
''')
r('''#    onset as "Cue Start", with the durations listed in 00_ieeg_preprocessing.py). Variants: the
#    final code's window of -0.25 to 0.75 s, and onset as time zero for the auditory formats.
''','''#    onset as "Cue Start", with the durations listed in 00_ieeg_preprocessing.py). The code before
#    cf10e1d has the -1 to 1 s window (params.py at 7bc383f), and code 09 still draws its maps on
#    2001 samples from -1 to 1 s. Variants: the final code's window of -0.25 to 0.75 s, and onset as
#    time zero for the auditory formats.
''')
r('''#    trial fits this start (1000 + 1500 - 510 ms), the code uses this period, and utils.compute_psd
#    repeats it four times in this way; (b)''','''#    trial fits this start (1000 + 1500 - 510 ms), the code uses this period, and utils.compute_tfr
#    before cf10e1d (at 7bc383f, with the -1 to 1 s window) repeats it four times in this way, as
#    utils.compute_psd still does; (b)''')
r('''#    numerals say "posterior to the postcentral gyrus"); temporal is''','''#    numerals say "posterior to the postcentral gyrus"; for the other claims on the parietal lobe the
#    text does not say, so the lobe with postcentral, as in the standard grouping, is a second
#    reading there); temporal is''')
r('''#    written format in both; the four reported formats are the main result and the code's five are
#    a variant.
''','''#    written format in both; the four reported formats are the main result and the code's five are
#    a variant. The threshold of M7 (40 observations) is kept for (b), as code 09 does.
''')
a=s.index('#    the last fold, which is the one code 08 stores. OPEN'); b=s.index('An increase is a positive image value')
s=s[:a]+'''#    the last fold, which is the one code 08 stores. OPEN: which points count as significant.
#    The Methods name a one-sample cluster permutation test on the coefficient matrices, with a
#    threshold at 99% of a t-distribution and clusters above 99% of the permuted ones, but not what
#    the samples are. Readings: (a) that test on the trial-by-trial differences between stimulus and
#    inter-trial spectrograms, as in the authors' earlier code (PCA_SVM_classifier_old.py at cb58c09:
#    mne permutation_cluster_1samp_test, 1024 permutations, threshold t.ppf(0.99, n - 1) with n the
#    patient's kept trials, clusters at p <= 0.01), whose clusters are then laid over the image; (b)
#    the clusters of code 08's permutation test between the two sets of spectrograms
#    (permutation_cluster_test, 1024 permutations, MNE's default threshold; the red contours of code
#    09), at alpha 0.01 as in the Methods (the final code has 0.05, a variant); (c) points where the
#    image exceeds 0.025 in absolute value (code 09, feature maps of Figure 9). The paper best
#    supports (a), the test the Methods describe; the legends of Figures 5 to 9 and the authors'
#    response to reviewers (s001.docx, on Figure 9) also speak of clusters, not of a cut on the
#    image. '''+s[b:]
r(''' An increase is a positive image value and a decrease a negative one. The paper
#    gives no band limits''',''' An increase is a positive image value and a decrease a negative one, in all
#    readings. The voltage row belongs to no band and is left out of band measures. The paper
#    gives no band limits''')
r('''high-frequency broadband 70-150 Hz,
#    as in code 04_hga_brain_plot.py.''','''high-frequency broadband 70-150 Hz,
#    close to code 04_hga_brain_plot.py (5 Hz bands from 70 to 155 Hz, without 115 to 125).''')
r('''    three match, or when fewer match but each auditory format has more significant contacts than
    each visual format; not reproduced otherwise.''','''    three match, or when fewer match but each auditory format has more significant contacts than
    each visual format; not reproduced otherwise. The total is reported beside its expected value
    and does not decide the outcome.''')
r('''  statement: For every number format, the distribution of classification accuracy across contacts
    differs from chance (it lies above 0.5).''','''  statement: For every number format, the distribution of classification accuracy across contacts
    differs from chance.''')
r('''The legend does not state the
    direction; "above" is read from the red significant contacts lying above the threshold.''','''The legend does not state the
    direction; "above" is read from Results, SVM classifier accuracy ("successfully classified").''')
r('''Reproduced when the left
    lingual cortex and a left parietal region (or, in M8 reading b, the left parietal lobe) take
    the first two ranks; partially''','''Reproduced when the left
    lingual cortex and at least one left parietal region (or, in M8 reading b, the left parietal
    lobe) rank above every region that is neither. The text says "regions", so several left parietal
    labels may lead. Partially''')
r('''Reproduced when the right mean is lower
    under both; when they differ, (a) is adopted as an assumption.''','''Reproduced when the right mean is lower
    under both, not reproduced when it is lower under neither; when they differ, (a) is adopted as
    an assumption.''')
r('''it is read as a mean map value over 4 to 30 Hz
    above the mean over all other frequencies.''','''it is read as a mean map value over 4 to 30 Hz
    above the mean over all other frequencies (without the voltage row).''')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-30
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text, the response to reviewers and the linked code at ccbf710 with its
    history. No PDF or figure image was available, so what only the figures show is unchecked.
  - Opening comment, M2, the bad-channel mark was given without saying that code 04 does not save it and
    code 08 still classifies the contact; added.
  - Opening comment, M4 and M5, the code before cf10e1d has the -1 to 1 s window and repeats the
    inter-trial period four times for the spectrograms; cited as support for the main readings.
  - Opening comment, M8, leaving postcentral out of the parietal lobe rests on a sentence about Arabic
    numerals only; the standard grouping with it is now a second reading for the other claims.
  - Opening comment, M9, the threshold for all trials pooled was not given; code 09 keeps the one for 40
    observations.
  - Opening comment, M11, the Methods' one-sample test was read as a test on six fold images, which is in
    no source and cannot reach alpha 0.01 with 64 sign flips. Replaced by the one-sample test of the
    authors' earlier code, on trial-by-trial differences with the t threshold the Methods give.
  - Opening comment, M11, no reading was named as the best supported, so the outcome could not be settled
    when they differ; the Methods' test is now named. The final code's alpha of 0.05 is given as a
    variant.
  - Opening comment, M11, the high-frequency band was said to be as in code 04, which spans 70 to 155 Hz
    with a gap; corrected. The voltage row is excluded from band measures.
  - fig3-significant-contact-counts, the total has an expected value but no role in the criterion; now
    said to be reported only.
  - fig3-accuracy-above-chance, the statement added a direction the legend does not give; removed. The
    criterion cited the red bars of a figure that was not seen; it now cites the Results.
  - fig4a-left-parietal-lingual-highest, the text says left parietal "regions", so requiring the first two
    ranks failed a result with two parietal labels on top; now no other region may rank above them.
  - fig8a-dots-right-parietal-lower, no outcome was given for a right mean that is not lower; added.
  - fig9-theta-to-beta-well-represented, the voltage row is left out of the other frequencies.
  - Not settled, the abstract says the bilateral parietal lobes had the highest accuracy across formats,
    while the Results name left parietal regions and the left lingual cortex. No claim is made from the
    abstract; the ranks of both lobes are reported under fig4a-parietal-bilateral-left-inferior.
  - Not settled, the text gives two totals of contacts (2,482 and 2,567), and both readings stay.
  - Not settled, the paper defines neither "robust", "highest" for areas of several parcels, "well
    represented", nor the frequency bands; the rules used are the reader's and are named as such.
  - Not settled, the final code (20 components, -0.25 to 0.75 s, five formats) differs from the Methods (50
    components, -1 to 1 s, four formats), and nothing says which made the published figures.
'''
open(p,'w',encoding='utf8').write(s)
E
python3 "$TMPDIR/ed.py" && python tools/claims_check.py claims/rockhill-2024.yaml paper/10.1371-journal.pone.0313155.txt; git show HEAD:claims/rockhill-2024.yaml > "$TMPDIR/old.yaml"; grep -n -i "—\|\brather\b" claims/rockhill-2024.yaml; sed -n 104,142p claims/rockhill-2024.yaml; git -C "$TMPDIR/code" show 7bc383f:utils.py | grep -n -A3 "repeat control"; git status --short; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

Two other readings (M8, M9) also don't say which one is best supported, so I'm fixing those and then rerunning the checker.

**Agent calls Bash**

```bash
cat > "$TMPDIR/ed2.py" <<'E'
p='claims/rockhill-2024.yaml'
s=open(p,encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r('''#    cortical and white matter labels pooled, against every other parcel pooled in the same way.
''','''#    cortical and white matter labels pooled, against every other parcel pooled in the same way.
#    The paper best supports (a), as Figures 4A to 8A colour single parcels.
''')
r('''(code 08, "all"; the figure's title, "all number trials"). The code''','''(code 08, "all"; the figure's title, "all number trials"). The paper best supports (a), as
#    the Results also speak of "classifications that were significant across number representation
#    formats". The code''')
r('''  - Opening comment, M11, no reading was named as the best supported, so''','''  - Opening comment, M8 and M9, no reading was named as the best supported; the single parcels of the
    maps, and the lowest accuracy over the formats, are now named, from the legends and the Results.
  - Opening comment, M11, no reading was named as the best supported, so''')
r('''No PDF or figure image was available, so what only the figures show is unchecked.''','''The published figures were not available, so what only they show is unchecked.''')
open(p,'w',encoding='utf8').write(s)
E
python3 "$TMPDIR/ed2.py" && python tools/claims_check.py claims/rockhill-2024.yaml paper/10.1371-journal.pone.0313155.txt; grep -n -i "—\|\brather\b" claims/rockhill-2024.yaml; python3 - <<'E'
import yaml
a=yaml.safe_load(open('claims/rockhill-2024.yaml'))
c=a['checks'][-1]; print(c['date'],c['ready'],len(c['changes']),all(isinstance(x,str) for x in c['changes']))
E
git diff | grep "^[-+]- id"; sed -n 84,112p claims/rockhill-2024.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/rockhill-2024.yaml: 28 claims, 28 quotes, 1 statistical values, 0 problems` (same result before and after my edits)

**Ready:** yes (`ready: true`). I recorded the check under `checks`, changed no claim ids, and did not commit. I checked against the full text, the response to reviewers, and the linked code with its history.

## Changes to the shared method notes (opening comment)
- **M2 (trial rejection):** the code never saves the bad-channel mark, so those contacts are still classified. Leaving them out is now a variant.
- **M4, M5 (windows):** I cited the authors' earlier code, which uses the -1 to 1 s window and repeats the inter-trial period four times. This supports the main readings.
- **M8 (regions):** leaving postcentral out of the parietal lobe rested on a sentence about Arabic numerals only. Including it is now a second reading for the other parietal claims.
- **M8, M9, M11:** each now names its best supported reading, which the rule for conflicting readings needs.
- **M9 (all formats):** the threshold for pooled trials is now stated.
- **M11 (significant points), the main correction:**
  - The file applied the Methods' one-sample cluster test to six fold images. No source says this, and six samples can never reach alpha 0.01.
  - I replaced it with the test in the authors' earlier code, run on trial-by-trial differences with the t threshold the Methods give.
  - I also corrected the description of the code's high-frequency band and left the voltage row out of band measures.

## Changes by claim
- **`fig3-significant-contact-counts`:** the total number of contacts is reported but does not decide the outcome.
- **`fig3-accuracy-above-chance`:** I removed a direction the legend does not state, and a reference to a figure the first reader had not seen.
- **`fig4a-left-parietal-lingual-highest`:** several left parietal regions may now lead, since the text says "regions".
- **`fig8a-dots-right-parietal-lower`:** I added the missing "not reproduced" outcome.
- **`fig9-theta-to-beta-well-represented`:** the voltage row is excluded from the comparison.

## Still open
- The abstract says the bilateral parietal lobes had the highest accuracy, but the Results name left parietal regions and the left lingual cortex. The protocol bars claims from the abstract, so this has no claim of its own. Both lobes' ranks are reported under `fig4a-parietal-bilateral-left-inferior`.
- The paper gives two contact totals, 2,482 and 2,567. The criteria allow for both.
- "Robust", "well represented", "highest" for multi-parcel areas, and the frequency bands are not defined in the paper. The rules used are labelled as the reader's own.
- The final code (20 components, -0.25 to 0.75 s, five formats) differs from the Methods (50 components, -1 to 1 s, four formats). Nothing says which produced the published figures.
- The published figures were not available, so anything only they show is unchecked.

## End of run

19 turns, 2 minutes, $1.61 at API prices, result: success.
