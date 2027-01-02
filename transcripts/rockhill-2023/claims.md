# rockhill-2023 · claims · run 53164561101

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-21`. Record this version in the attempt's provenance.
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
[... 860 more lines not kept]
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

**Agent calls Bash**

```bash
ls -la paper tools claims | head -80; wc paper/*.txt; head -c 1500 paper/*.txt; grep -rl ds004473 --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 20,190p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 190,348p paper/*.txt | cut -c1-6000; ls -la paper; cat papers/datasets/rockhill-2023.yaml papers/match/openneuro-ds004473.yaml; grep -n -A12 rockhill papers/manifest.yaml; cat tools/claims_check.py | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1088-1741-2552-acae0a.txt",
 "offset": 16,
 "limit": 175
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p code && cd code && (git clone https://github.com/alexrockhill/EMU_analysis 2>&1 | tail -3); cd EMU_analysis && git log --oneline | head -5; git log -1 --format='%H %cd'; git ls-files | head -100; wc -l $(git ls-files | grep -E 'py$|md$')
```

```
Exit code 1
Cloning into 'EMU_analysis'...
588177d params didn't save
d0dbcc6 fix subjecbjects_dir
069ef8b update paths for new derivatives structure
9342ed6 update dataset URL in README
fa09460 version for reorganized dataset
588177d184948ffc2b6d454b3c2ce6986b6f64f1 Tue May 23 16:37:06 2023 -0700
-1_convert_to_bids.py
.gitignore
1_preprocess.py
2_decoding.py
3_FA_SVM_classifier.py
3_PCA_SVM_classifier.py
4_plotting.py
LICENSE
README.md
params.py
psds.py
requirements.txt
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/EMU_analysis && wc -l ./*.py; cat README.md params.py requirements.txt 1_preprocess.py 2_decoding.py; sed -n 180,350p ./-1_convert_to_bids.py | head -5
```

```
117 ./-1_convert_to_bids.py
   218 ./1_preprocess.py
    88 ./2_decoding.py
   238 ./3_FA_SVM_classifier.py
   243 ./3_PCA_SVM_classifier.py
  1513 ./4_plotting.py
    33 ./params.py
    36 ./psds.py
   538 ./scratch.py
   425 ./utils.py
  3449 total
# Welcome
Welcome to the analysis of intracranial data from epilepsy patients at Oregon Health & Science University written by Alex Rockhill ([removed: an e-mail address]) at the University of Oregon department of Human Physiology. The data that this code analyzes is here: https://openneuro.org/datasets/ds004473.

At this point to replicate and walk through the analysis, you will need to:
1) Install Python (https://www.python.org/downloads/)
2) Install MNE including the development environment, see https://mne.tools/dev/install/mne_python.html
3) Download the Github Respository for this analysis (https://github.com/alexrockhill/EMU_analysis)
   a) Change your working directory to where you want to put the project
   b) Run `git clone https://github.com/alexrockhill/EMU_analysis` in a command window/terminal
[... 371 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/EMU_analysis && cat 3_PCA_SVM_classifier.py utils.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/EMU_analysis && sed -n 1,420p 4_plotting.py
```

```
<persisted-output>
Output too large (29.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/95c51dae-f376-43a3-83c4-08afd25caf09/tool-results/toolu_01KNsrLxGj4GLF9PRnoVixXo.txt

Preview (first 2KB):
import sys
import os
import os.path as op
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from scipy import stats
from scipy.ndimage import gaussian_filter1d
from sklearn.model_selection import KFold, train_test_split
from sklearn.svm import SVC
from sklearn.decomposition import PCA

import mne

from utils import get_subjects, load_raw, compute_tfr, plot_confusion_matrix
[... 40 more lines not kept]
```

```
import os
import os.path as op
import numpy as np
import pandas as pd

import mne
from mne.gui._ieeg_locate import _CMAP
import nibabel as nib
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib import patheffects
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.colors import Normalize

from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.decomposition import PCA

from scipy import stats

[... 402 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/EMU_analysis && sed -n '421,$p' 4_plotting.py
```

```
<persisted-output>
Output too large (44.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/95c51dae-f376-43a3-83c4-08afd25caf09/tool-results/boupmpzo4.txt

Preview (first 2KB):
ax.plot([1.4, 2.05, 2.6], [0.2, 0.5, 0.2], color=(0.4, 0.4, 0.4))  # zoom
ax.fill(1.75 + np.array([0, 0.7, 0.7, 0, 0]),
        0.53 + np.array([0, 0, 0.7 * sr, 0.7 * sr, 0]), color=(0, 0, 0))
ax.fill(1.75 + np.array([0.28, 0.42, 0.42, 0.28]),
        0.53 + sr * np.array([0.35, 0.47, 0.23, 0.35]),
        color=(0.996, 0.996, 0.996))
ax.text(2.5, 0.75, 'Cue\n1.4 or 4 x\npractice RT',
        va='center', ha='left', fontsize=8, color=(0.4, 0.4, 0.4))
# inter-trial interval
ax.plot([2.6, 4.6, 6.6], [0.2, 0.5, 0.2], color=(0.3, 0.3, 0.3))  # zoom
ax.fill(4.25 + np.array([0, 0.7, 0.7, 0, 0]),
        0.53 + np.array([0, 0, 0.7 * sr, 0.7 * sr, 0]), color=(0, 0, 0))
ax.text(5, 0.75, 'Inter-trial inveral\n4000 ms',
        va='center', ha='left', fontsize=8, color=(0.3, 0.3, 0.3))
# analysis markers
rt = 0.324
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/EMU_analysis && sed -n 40,243p 3_PCA_SVM_classifier.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/EMU_analysis && sed -n 1,330p utils.py
```

```
n_epochs = None  # check that the number of epochs is the same
        raw = load_raw(sub)
        keep = np.array(pd.read_csv(op.join(
            subjects_dir, f'sub-{sub}', 'ieeg',
            f'sub-{sub}_reject_mask.tsv'), sep='\t')['keep'])
        # use filtered raw for evoked
        raw_filtered = raw.copy().filter(l_freq=0.1, h_freq=40)
        # compute power, do manually for each channel to speed things up
        # use 5 random channels from each subject to do hyperparameter search
        idxs = rng.choice(np.arange(len(raw.ch_names)), 5)
        for i in idxs:
            ch = raw.ch_names[i]
            elec_name = ''.join([letter for letter in ch if
                                 not letter.isdigit()]).rstrip()
            number = ''.join([letter for letter in ch if
                              letter.isdigit()]).rstrip()
            name_str = f'sub-{sub}_ch-{elec_name}{number}'
            print(f'Computing {ch}')
            tfr_data = compute_tfr(raw, i, raw_filtered, keep)
            # compare baseline to event as well as null to baseline
[... 185 more lines not kept]
```

```
import os
import os.path as op
import numpy as np
import matplotlib.pyplot as plt

import mne
import mne_bids

from params import BIDS_ROOT as bids_root
from params import TASK as task
from params import SUBJECTS as subjects
from params import PLOT_DIR as plot_dir
from params import FREQUENCIES as freqs
from params import EVENTS as event_dict

subjects_dir = op.join(bids_root, 'derivatives')

DESTRIEUX_DICT = {
    'G_and_S_frontomargin': 'Fronto-marginal gyrus (of Wernicke) and sulcus',
    'G_and_S_occipital_inf': 'Inferior occipital gyrus (O3) and sulcus',
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/EMU_analysis && grep -n '^# Figure\|^# %%\|print(\|stats\.\|ttest\|linregress' 4_plotting.py; sed -n 660,960p 4_plotting.py
```

```
75:    print(f'Loading subject {sub} data')
89:            print(f'{name} not found')
98:    print('Event {} variance explained {}+/-{}'.format(
319:# %%
320:# Figure 1: Schematic
635:# %%
636:# Figure 2: Individual implant plots to show sampling
709:# %%
710:# Figure 3: histogram of classification accuracies
743:    print('{} Paired t-test p-value: {}'.format(
745:        stats.ttest_rel(list(scores[event].values()),
747:    print('{} Significant contacts {} / {}'.format(
752:# %%
753:# Figure 4: Plots of electrodes with high classification accuracies
912:# %%
913:# Figure 5: Accuracy by label region of interest
990:# %%
991:# Figure 6: distribution of classification accuracies across
1057:res = stats.linregress(tf_means, scores_means)
1058:print(res)
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/EMU_analysis && sed -n 960,1240p 4_plotting.py
```

```
linewidth=5, foreground=color)])


for tick in ax.get_xticklabels():
    tick.set_color('w')


ax.set_xlabel('Classification Accuracy', color='w')
ax.set_ylabel('Anatomical Label', color='w')

# make legend
ax.text(0.27, len(labels) - 2, 'Right hand', va='center')
ax.scatter([0.5], [len(labels) - 2], color='black')
ax.text(0.27, len(labels) - 3.5, 'Left hand', va='center')
ax.scatter([0.5], [len(labels) - 3.5], marker='^', color='black')
ax.text(0.27, len(labels) - 5, 'Significant', va='center')
ax.scatter([0.5], [len(labels) - 5], color='black')
ax.text(0.27, len(labels) - 6.5, 'Not significant', va='center')
ax.scatter([0.5], [len(labels) - 6.5], facecolors='none', color='black')
ax.plot([0.26, 0.26, 0.52, 0.52, 0.26],
[... 262 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/EMU_analysis && sed -n 1240,1513p 4_plotting.py; git log --format='%h %ad %s' --date=short | head -60
```

```
if center <= -prop_thresh:
            rect.set_color('blue')
    ax.set_ylim([0, 50])
    # plot contacts
    brain = mne.viz.Brain(template, **template_brain_kwargs)
    for name, prop in area_contacts['event'][area].items():
        if abs(prop) > prop_thresh:
            brain._renderer.sphere(
                center=ch_pos['template'][name],
                color='yellow' if prop >= prop_thresh else 'blue',
                scale=0.005)
    for view_idx, view in enumerate(
            (dict(azimuth=60, elevation=100, distance=0.325),
             dict(azimuth=90, elevation=0, distance=0.36),
             dict(azimuth=120, elevation=100, distance=0.325))):
        brain.show_view(**view)
        image = brain.screenshot(mode='rgba')
        image[np.all(image[:, :, :3] == 255, axis=-1), 3] = 0
        axes[idx, view_idx + 2].imshow(image)
    brain.close()
[... 315 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/EMU_analysis && cat ./-1_convert_to_bids.py psds.py; grep -n "bipolar\|regress\|ttest\|rt\b\|accuracy" scratch.py | head -40; git log -p --all -S"bipolar" --oneline -- 3_PCA_SVM_classifier.py utils.py | grep -n "bipolar" | head; git log --all --oneline -S"exclude_ch" -- params.py 4_plotting.py; git show 361af44 --stat | head
```

```
# This script shares the code that was run to generate the BIDS formatted
# data. It is not be executable for a reproduction of the analysis as the
# data without events found is not shared but may be helpful for converting
# other data.
#
# You will need to run ``pip install pd-parser`` for this to work.

'''

Procedure for importing data/converting to BIDS
1. Convert the .mat data file to a tsv using slowfast_mat2csv.m or
   another task-specific conversion
2. Use ``pd-parser`` to find the events and save to BIDS.
3. Convert MRI and CT from DICOM to nii.gz
    Install from https://people.cas.sc.edu/rorden/mricron/install.html
    and add to path.

    example bash commands:
    cd EMU_data/sub-1_raw
    mkdir MRI_nii
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json | head -150; sed -n 80,200p tools/claims_check.py; sed -n 1,90p claims/alasfour-2024.yaml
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
[... 253 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 150,330p schemas/claims.schema.json | grep -v description; cd $TMPDIR/code/EMU_analysis; git diff 6d87f48 HEAD --stat; git diff 6d87f48 HEAD -- params.py utils.py 2_decoding.py 3_PCA_SVM_classifier.py; git diff 40f42b2~3 6d87f48 -- 4_plotting.py 3_PCA_SVM_classifier.py params.py| head -150; git show 361af44 | head -60
```

```
"minLength": 1
          },
          "datasets": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "minItems": 1
          }
        },
        "allOf": [
          {
            "not": {
              "required": [
                "quote",
                "inferred"
              ]
            }
          },
          {
[... 412 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/EMU_analysis; sed -n 100,230p scratch.py; python3 -c "
import numpy as np
f=np.concatenate([np.linspace(1,10,10),np.logspace(np.log(11),np.log(250),40,base=np.e)]);print(len(f),f.round(1))"
```

```
Exit code 1
        con, [''] * len(node_names), node_angles=node_angles, title=name,
        node_colors=node_colors, node_height=4,
        vmin=0, vmax=1, colormap=label_cmap,
        textcolor=name_colors[names.index(name)], colorbar=False, linewidth=1,
        ax=ax, show=False)

brain.show_view(azimuth=120, elevation=100, distance=0.325)
axes[3, 2].remove()  # switch these two out to cartesian
axes[3, 2] = fig.add_subplot(gs[3, 2])
axes[3, 2].imshow(brain.screenshot())
brain.show_view(azimuth=80, elevation=180, distance=0.36)
axes[4, 2].remove()
axes[4, 2] = fig.add_subplot(gs[4, 2])
axes[4, 2].imshow(brain.screenshot())

axes[3, 2].set_title('Left front', color='w')
axes[4, 2].set_title('Bottom up', color='w')

# add plot to bottom left 4 plots
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/rockhill-2023.yaml <<'EOF'
# Claims for Rockhill et al. (2023), J. Neural Eng., doi:10.1088/1741-2552/acae0a, "Stereo-EEG
# recordings extend known distributions of canonical movement-related oscillations", tested on
# OpenNeuro ds004473.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-01, protocol as stated in docs/protocol.md.
#
# Text read. The full text served by PubMed Central (PMC9976588, JATS, flattened), in
# paper/10.1088-1741-2552-acae0a.txt: abstract, Introduction, Methods, Results, Discussion,
# legends of Figures 1 to 11, Table 1, data and code statement. The text cites no supplement. No
# PDF was supplied, so the figures could not be looked at; values shown only in them (the mean
# accuracies in Figure 3, the accuracies in the titles of Figure 7, the contact counts in Figure
# 4d, the CSP values in Figure 6, the label table in Figure 10) are not known here.
#
# Code read. github.com/alexrockhill/EMU_analysis, the repository the paper links, at commit
# 588177d184948ffc2b6d454b3c2ce6986b6f64f1 (2023-05-23). It holds the BIDS conversion and the
# behavioral summary (-1_convert_to_bids.py), electrode localization and epoch rejection
# (1_preprocess.py), the CSP decoding (2_decoding.py), the SVM and cluster permutation analysis
# (3_PCA_SVM_classifier.py), all figures (4_plotting.py), shared functions (utils.py),
# parameters (params.py), power spectra (psds.py) and leftovers (scratch.py). Since the commit of
# 2022-11-29 (6d87f48), the last before 2023, the SVM and CSP scripts and params.py differ only
# in paths.
#
# Dataset. The paper names OpenNeuro ds004085. OpenNeuro redirects it to ds004473 (deleted for
# subject privacy, papers/match/openneuro-ds004473.yaml), and the code's README names ds004473.
#
# Data the paper used. Eight patients with focal epilepsy (Subjects 1, 2, 5, 6, 9, 10, 11 and
# 12), sEEG, 979 contacts analyzed. One task (named SlowFast in the code), a forced two-choice
# reaction with the left and right arrow keys, 300 trials in blocks of 75. A fixation cross for
# 300 to 700 ms, then an arrow cue; the code's Figure 1 also draws a blank of 300 to 700 ms
# before the cue and an inter-trial interval of 4000 ms. Events are Fixation, ISI Onset, Go Cue
# and Response, timed from a photodiode. Two blocks of one patient and one block of another were
# lost (Table 1 notes a displaced photodiode for one block in Subject 1 and two in Subject 11).
# Subjects 2 and 11 are left-handed. Each patient has a T1 MR, a CT, a Freesurfer reconstruction
# and electrode positions, in the patient's space and warped to cvs_avg35_inMNI152. Table 1 gives
# age, sex, hand, response time, accuracy, missed trials and events used.
#
# Outside data. None is needed for the measurements. The template brain cvs_avg35_inMNI152 ships
# with Freesurfer and serves only for display and for breaking ties between labels.
#
# Methods, as the paper and its code fix them. Criteria refer to these by number.
# M1 Signal. Bad channels (marked by hand) dropped, sEEG channels only, average reference
#    (Methods, Preprocessing, paragraph 1; utils.load_raw).
# M2 Trials. Trials without photodiode timing, with the wrong button or with no response are
#    excluded (Methods, Task). Epochs are dropped when any channel exceeds 5 mV peak to peak
#    (Methods, Preprocessing); the code tests -2.5 to 2 s around Fixation, linearly detrended, and
#    applies one mask to all epoch types (utils.reject_epochs).
# M3 Epochs (params.EVENTS). Movement, -0.5 to 0.499 s around Response. Cue, 0 to 1 s after Go
#    Cue. Baseline, -1.5 to -0.5 s before Fixation. Null, -2.499 to -1.5 s before Fixation.
# M4 Spectrogram. Morlet power, 7 cycles, at 50 frequencies, 1 to 10 Hz in steps of 1 and then
#    40 log-spaced from 11 to 250 Hz (params.FREQUENCIES), plus one row of voltage filtered 0.1
#    to 40 Hz with the MNE default FIR, which makes the 51 rows of the Methods. The Methods pad
#    each epoch by 0.5 s and crop; the code transforms the continuous signal and cuts epochs
#    from it. Both avoid edge artifact, and either may be used. Each row of each trial has the
#    median subtracted and is divided by the SD of the whole trial (Methods), -2.5 to 2 s around
#    that trial's Fixation in the code (utils.compute_tfr).
# M5 SVM. Per contact, movement against baseline. 80/20 train and test split, PCA with 50
#    components fitted on the training trials, linear SVM, accuracy on the test trials (Methods,
#    Classification). From the code, train_test_split with random_state=99, not stratified;
#    PCA with the randomized solver and whitening, unseeded; scikit-learn's SVC(kernel='linear')
#    with its default C of 1. The null classification is the same with the null epoch in place of
#    the movement epoch, against the same baseline; the cue classification likewise. The split
#    with random_state=99 is the paper's own and is the main one; the protocol's seeds serve the
#    PCA and the permutations, and other splits are shown as the seed check.
# M6 Significant contact. Accuracy strictly above the 99% quantile of the null accuracies pooled
#    over all contacts (Figure 3 legend, "pooled across all contacts"; 4_plotting.py sig_thresh).
# M7 SVM coefficient map. Per contact, the sum over components of the SVM coefficient times the
#    component (Figure 1b legend; code). A point is significant when its absolute value exceeds
#    the 99% quantile of the absolute null coefficients. The Results (Time-Frequency
#    Dependencies, paragraph 3) take the null "at that particular time-frequency point", so the
#    quantile is taken per point over contacts; the code takes one quantile over all points and
#    contacts, which is run as a variant.
# M8 Cluster map. Per contact, mne.stats.permutation_cluster_1samp_test on movement minus
#    baseline, trial by trial, with the cluster-forming threshold t at 0.99 with 978 degrees of
#    freedom, both signs, clusters significant at p <= 0.01 (Methods, Classification; code), 1024
#    permutations (code).
# M9 Feature maps (Figure 8; 4_plotting.py feature_maps). Over the significant contacts (M6),
#    for each time-frequency point, (a, b) the number of contacts where it is significant,
#    divided by the map's maximum, (c, d) the share of those that are positive, (e, f) their mean
#    accuracy. a, c and e use M7; b, d and f use M8.
# M10 Feature boxes (4_plotting.py areas), in Hz and s from the keypress. Pre-movement beta 22 to
#    37, -0.35 to -0.05. Delta 1 to 4, -0.5 to 0.25. Event-related potential, the voltage row,
#    -0.5 to 0.5. Post-movement high beta 27 to 36, 0.05 to 0.2. Post-movement low beta 14 to
#    23, 0.1 to 0.25. Post-movement gamma 43 to 140, 0.1 to 0.23. Pre-movement alpha 7 to 13,
#    -0.25 to 0. Edges go to the nearest computed frequency and sample.
# M11 Feature contact. Per contact and box, the points in a significant positive cluster minus
#    those in a significant negative cluster, over the points of the box (Figure 9 legend). The
#    contact has the feature as an increase above +1/3 and as a decrease below -1/3 (the outer
#    tertiles of the Results; prop_thresh in the code).
# M12 Labels. Desikan-Killiany (aparc+aseg) in the patient's own space, the closest gray matter
#    label within 2 mm of the contact, else white matter (Methods, Electrode localization). In
#    the code, mne.get_montage_volume_labels with dist=2, unknown labels removed, gray matter
#    kept first, ties broken by distance to the label on the template.
# M13 CSP (2_decoding.py, which fixes what the Methods leave out). Per patient, all channels of
#    M1. 50 log-spaced frequencies from 8 to 250 Hz, each band reaching halfway to its
#    neighbours; ten time windows centered 0.1 to 1.9 s into epochs of -1 to 1 s around Response
#    and -2.5 to -0.5 s around Fixation, each 7 cycles long; MNE's CSP with its defaults and a
#    linear discriminant; stratified shuffled 5-fold cross-validation. The score is the area
#    under the ROC curve (scoring='roc_auc'), although the paper calls it accuracy; plain
#    accuracy is a variant.
#
# Details the paper leaves open, with the readings it allows. Criteria refer to these by number.
# O1 Contact set. The Methods give 979 contacts and the Results test has df = 977, but Figure 3
#    and the significant count use 925 (df = 924). The paper does not explain the difference. The
#    code drops 54 named contacts as epileptogenic (params.EXCLUDE_CH), and 979 - 54 = 925.
#    Readings: (a) 925, without those 54; (b) all 979. Both are run.
# O2 Lobes. The paper names no label lists. Sensorimotor is "primary motor and somatosensory
#    cortex", read as (a) precentral and postcentral; (b) those and paracentral. The Results say
#    "prefrontal", the Figure 4 legend "frontal", read as (a) superior, rostral middle and caudal
#    middle frontal, pars opercularis, triangularis and orbitalis, lateral and medial
#    orbitofrontal, frontal pole; (b) the same without caudal middle frontal. Temporal is (a)
#    superior, middle, inferior and transverse temporal, banks of the superior temporal sulcus,
#    fusiform, entorhinal, parahippocampal, temporal pole; (b) those with hippocampus and
#    amygdala. Parietal is superior and inferior parietal, supramarginal and precuneus.
#    Subcortical is the gray matter labels of aseg outside cortex and cerebellum. Hemispheres are
#    combined. Runs use all (a) together and all (b) together.
# O3 Bands. The abstract gives beta 13 to 30, alpha 8 to 15 and gamma 60 to 90 Hz, and no range
#    for delta (1 to 4 Hz in the code). The boxes of M10 differ. Readings: (a) the boxes of M10;
#    (b) the abstract's bands in the time windows of M10. (a) is what Figure 9 shows.
# O4 Summary of a map. The paper reads Figures 8 and 11 by eye and gives no measure. A region of
#    a map is summarized by (a) its mean; (b) its peak. Points with no significant contact are
#    left out of the share and accuracy maps (they are white in Figure 8).
# O5 Map. The paper states the findings of Figure 8 for both columns. Each is judged on the SVM
#    maps (a, c, e) and on the cluster maps (b, d, f), reported separately.
# O6 Contacts with a feature. The Figure 10 legend limits them to significant SVM
#    classifications; the code applies M11 to every contact. Readings: (a) significant contacts
#    only; (b) all contacts.
# O7 CSP "important", "effectively classified". The paper gives no threshold for Figure 6.
#    Readings: (a) a time-frequency cell is above chance when its five fold scores exceed 0.5 by
#    a one-sided one-sample t-test at the paper's alpha of 0.01; (b) a cell stands out when its
#    score is at least 0.75, the middle of the 0.5 to 1 color scale of Figure 6 (4_plotting.py).
#    Neither is stated by the paper, so an outcome resting on one rests on an assumption.
#
# Inconsistencies in the paper, for the author. df = 977 in the Results against 924 in the Figure
# 3 legend for the same test. Table 1 gives Subject 5 12 missed trials and 291 events used,
# although 300 - 12 = 288 and missed trials are said to be excluded.
#
# Not claimed. The statement that the patients' power spectra were similar (Discussion) supports
# the choice of reference and has no measure; comparisons with the earlier literature ("more
# widespread than previously described") are outside what any dataset can test.
schema_version: 2
paper: doi:10.1088/1741-2552/acae0a
claims:
- id: contacts-analyzed
  statement: The analysis covers 979 sEEG electrode contacts in eight patients, 122 +/- 2 contacts
    per patient.
  source: Methods, Participants
  quote: The total number of electrode contacts analyzed was 979 with 122 +/− 2 contacts per patient
  expected:
  - quantity: contacts analyzed, all patients
    value: 979
    tolerance: 9.79
    unit: contacts
  - quantity: mean contacts per patient
    value: 122
    tolerance: 1.22
    unit: contacts
  criterion: Count, per patient, the sEEG channels left by M1 (bad channels dropped, only channels
    with a position in the localization file, as in utils.load_raw). The tolerance is 1% and not
    10% because this is a count from fixed files with no estimation in it. The paper does not say
    whether the 2 is an SD or a standard error; both are reported and neither decides. The count
    without the 54 contacts of params.EXCLUDE_CH is reported against 925 (O1).
- id: table1-response-times
  statement: Mean response times per patient ranged from 0.401 s (Subject 6) to 1.373 s (Subject 5),
    with the values of Table 1.
  source: Table 1, column Response Time
  inferred: The numbers are in Table 1 only; no sentence of the text states them.
  expected:
  - {quantity: Subject 1 mean response time, value: 0.447, tolerance: 0.0447, unit: s}
  - {quantity: Subject 2 mean response time, value: 0.858, tolerance: 0.0858, unit: s}
  - {quantity: Subject 5 mean response time, value: 1.373, tolerance: 0.1373, unit: s}
  - {quantity: Subject 6 mean response time, value: 0.401, tolerance: 0.0401, unit: s}
  - {quantity: Subject 9 mean response time, value: 0.558, tolerance: 0.0558, unit: s}
  - {quantity: Subject 10 mean response time, value: 0.615, tolerance: 0.0615, unit: s}
  - {quantity: Subject 11 mean response time, value: 0.595, tolerance: 0.0595, unit: s}
  - {quantity: Subject 12 mean response time, value: 0.434, tolerance: 0.0434, unit: s}
  criterion: Mean and SD of the response time over the trials of each patient's behavioral table, as
    in -1_convert_to_bids.py, which for Subject 11 uses only the first 153 trials because the
    patient's hands were on the wrong keys afterwards (a cut the paper does not mention; all
    trials are shown as a variant). The paper does not say which trials the mean is over. Readings
    are (a) all trials with a response time, as the code has it; (b) correct trials only; (c) the
    trials kept for the analysis (M2). Reproduced when all eight means are within tolerance under
    one reading, partially reproduced when at least five are. The tolerance is 10% and not the SD
    printed beside each mean, as that SD is the spread of single trials and not the uncertainty of
    the mean. The SDs of Table 1 (0.118, 0.245, 0.624, 0.058, 0.266, 0.276, 0.485 and 0.118 s, in
    the order above) are compared and reported.
- id: table1-task-accuracy
  statement: The patients performed the task well, with 94.2% to 100% of responses correct and 0 to
    12 missed trials each.
  source: Table 1, column Task Accuracy (Missed trials); Discussion, Limitations, paragraph 1
  quote: The patients were able to perform this behavioral task relatively well
  expected:
  - {quantity: Subject 1 accuracy, value: 98.6, tolerance: 1, unit: percent}
  - {quantity: Subject 2 accuracy, value: 100, tolerance: 1, unit: percent}
  - {quantity: Subject 5 accuracy, value: 99.3, tolerance: 1, unit: percent}
  - {quantity: Subject 6 accuracy, value: 99.0, tolerance: 1, unit: percent}
  - {quantity: Subject 9 accuracy, value: 97.9, tolerance: 1, unit: percent}
  - {quantity: Subject 10 accuracy, value: 94.2, tolerance: 1, unit: percent}
  - {quantity: Subject 11 accuracy, value: 100, tolerance: 1, unit: percent}
  - {quantity: Subject 12 accuracy, value: 98.3, tolerance: 1, unit: percent}
  criterion: Percentage of trials where the key pressed is the one for the arrow shown. The
    denominator is not stated in the text. Readings are (a) trials with a key press, as
    -1_convert_to_bids.py has it, with Subject 11 cut to the first 153 trials; (b) all trials.
    Reproduced when all eight values are within tolerance under one reading, partially reproduced
    when at least five are. The tolerance is 1 percentage point (three trials of 300), since 10%
    would accept any good performance. Missed trials per patient are reported against Table 1 (0,
    1, 12, 0, 8, 7, 0 and 0, in the order above).
- id: table1-events-used
  statement: After exclusions, 202, 280, 291, 298, 286, 289, 134 and 279 trials were used for
    Subjects 1, 2, 5, 6, 9, 10, 11 and 12.
  source: Table 1, column Events Used
  inferred: The numbers are in Table 1 only; no sentence of the text states them.
  expected:
  - {quantity: Subject 1 events used, value: 202, tolerance: 20.2, unit: trials}
  - {quantity: Subject 2 events used, value: 280, tolerance: 28.0, unit: trials}
  - {quantity: Subject 5 events used, value: 291, tolerance: 29.1, unit: trials}
  - {quantity: Subject 6 events used, value: 298, tolerance: 29.8, unit: trials}
  - {quantity: Subject 9 events used, value: 286, tolerance: 28.6, unit: trials}
  - {quantity: Subject 10 events used, value: 289, tolerance: 28.9, unit: trials}
  - {quantity: Subject 11 events used, value: 134, tolerance: 13.4, unit: trials}
  - {quantity: Subject 12 events used, value: 279, tolerance: 27.9, unit: trials}
  criterion: Trials per patient left by M2. Table 1 does not say at which step they are counted.
    Readings are (a) after all exclusions of M2, including the 5 mV rejection; (b) before the 5 mV
    rejection. Reproduced when all eight are within tolerance under one reading, partially
    reproduced when at least five are. The exact differences are reported.
- id: pca-optimal-components
  statement: In a validation analysis on the training data of five randomly chosen contacts per
    patient, classification accuracy was highest with 50 principal components.
  source: Methods, Classification, paragraph 1
  quote: The number of principal components that maximized the classification accuracy in this
    validation analysis was 50
  expected:
    quantity: number of principal components with the highest validation accuracy
    value: 50
    tolerance: 5
    unit: components
  criterion: M1 to M4, then for five random contacts per patient (the code draws them with
    replacement from a generator seeded with 33) and every number of components from 1 to two
    below the number of training trials in a fold, PCA and SVM as in M5 with unshuffled 5-fold
    cross-validation inside the 80% training data, the test data unseen. The Methods do not say how
    contacts are combined. The code takes the median over folds per contact, subtracts the
    contact's median over component numbers, takes the median over contacts, smooths it with a
    Gaussian of SD 5 components and takes the maximum (3_PCA_SVM_classifier.py); this is followed.
    Reproduced when the maximum is within tolerance. The smoothed curve is shown, with the range of
    component numbers whose smoothed accuracy is within 0.01 of the maximum, because a flat curve
    makes the position of its maximum depend on the contacts drawn.
- id: pca-variance-explained
  statement: The 50 principal components explained 60.2 +/- 11.8% of the variance of the
    spectrograms.
  source: Methods, Classification, paragraph 1
  quote: was 50, which explained 60.2 ± 11.8% of the variance in the spectrogram data
  expected:
    quantity: variance explained by 50 components, mean over contacts
    value: 60.2
    tolerance: 6.02
    unit: percent
  criterion: The summed explained variance ratio of the 50 components of M5, per contact, mean and SD
    over contacts, as 4_plotting.py prints it for the movement classification. Readings are O1 (a)
    925 contacts, O1 (b) 979 contacts, and (c) the five validation contacts per patient, which the
    sentence can also mean. Reproduced when the mean is within tolerance under one reading. The
    tolerance is 10% and not the printed 11.8, which is the spread between contacts and not the
    uncertainty of the mean. The SD is reported against 11.8.
- id: fig3-accuracy-above-null
  statement: Over contacts, the mean accuracy of classifying movement spectrograms against the
    inter-trial interval is higher than the mean accuracy of the null classification between two
    parts of the inter-trial interval.
  source: Results, Quantification of the Accuracy of the Support Vector Machine Classifier, paragraph
    1; Figure 3
  quote: The mean of the distribution of scores was unlikely to occur by chance (paired t-test, p <
    0.001, df = 977) compared to the null distribution generated from the classification with a
    separate inter-trial interval period instead of the period during movement
  statistics:
  - about: accuracy of movement against null classification, as given in the Results
    test: paired t-test
    statistic: df = 977
    p: 0.001
    p_relation: "<"
    n: 978 contacts implied by the degrees of freedom
  - about: the same test, as given in the Figure 3 legend
    test: paired t-test
    statistic: df = 924
    p: 0.001
    p_relation: "<"
    n: 925 contacts
  criterion: M1 to M5 for every contact, then a two-sided paired t-test over contacts of movement
    against null accuracy (scipy ttest_rel in 4_plotting.py), for both contact sets of O1.
    Reproduced when the movement mean is higher with p < 0.001 in both sets. Both means and the
    result per patient are reported; the paper prints no means outside the figure.
- id: fig3-significant-contacts
  statement: 384 of 925 contacts (41.5%) had a movement classification accuracy significant at alpha
    0.01 relative to the null distribution.
  source: Results, Quantification of the Accuracy of the Support Vector Machine Classifier, paragraph
    1; Figure 3; Discussion, Interpretation, paragraph 1
  quote: At an alpha =0.01 relative to the null distribution, 384/925 contacts had classification
    probabilities that were significant
  expected:
    quantity: percentage of contacts with significant accuracy
    value: 41.5
    tolerance: 4.15
    unit: percent
  criterion: The percentage of contacts that are significant by M6, after M1 to M5. Readings are O1
    (a) 925 contacts, with the null of the same 925, and O1 (b) 979 contacts. The Figure 6 legend
    takes the null "for that patient"; the Figure 3 legend and the code pool it, which is the main
    result here, and the per-patient null is a variant. Reproduced when the percentage is within
    tolerance under one reading of O1. Partially reproduced when it is outside the tolerance but
    above the 1% the null gives by a one-sided binomial test at p < 0.01. The count is reported
    against 384, with the count per patient. At most 1% of the null accuracies pass by
    construction; this is printed.
  depends_on:
  - fig3-accuracy-above-null
- id: fig3-accuracy-distribution-unimodal-skewed
  statement: Classification accuracies over contacts form a single continuous distribution, not a
    bimodal one, and it is skewed positively, with a tail of contacts of very high accuracy.
  source: Discussion, Interpretation of Movement-Related Oscillatory Patterns, paragraph 2; Figure 3
  quote: We observed a normal distribution of classification accuracies across sEEG contacts ...
    However, the distribution of classification accuracies was skewed positively
  criterion: The movement accuracies of Figure 3 (M5), for both contact sets of O1. The paper names no
    test and reads the histogram (bins of 0.01 in 4_plotting.py). Skew is taken as the sign of the
    sample skewness. Not bimodal is taken as Hartigan's dip test not rejecting a single mode at
    the paper's alpha of 0.01; the dip test is a standard choice that the paper does not make, so
    that part rests on an assumption. Accuracies take few distinct values (test sets of about 54
    to 120 epochs), which the dip test reads as many modes, so it is run on accuracies with uniform
    noise of the width of one test epoch added. Reproduced when skewness is positive and no second
    mode is found in both contact sets, partially reproduced when only one of the two holds. The
    statement also calls the distribution normal, which a positive skew contradicts; normality is
    not tested.
- id: fig4-accuracy-by-lobe
  statement: Contacts in sensorimotor cortex had the highest classification accuracy, followed by
    (pre)frontal areas, with lower accuracy in temporal areas.
  source: Results, Quantification of the Accuracy of the Support Vector Machine Classifier, paragraph
    1; Figure 4b; Figure 5
  quote: The SVM classification showed that sensorimotor areas (primary motor and somatosensory
    cortex) had the highest classification accuracy, followed by prefrontal areas
  criterion: M5 accuracies grouped by the labels of M12 into the lobes of O2, without white matter and
    unlabelled contacts. The paper gives no test, so the order of the means decides. What is averaged
    is open. Readings are (a) all labelled contacts, as 4_plotting.py averages for Figure 4b; (b)
    significant contacts only, as the Figure 4 legend can be read. Contact set (a) of O1, with (b)
    as a variant. Reproduced when sensorimotor mean > frontal mean > temporal mean under every
    combination of these readings with the two lobe lists of O2; where they differ, averaging (a)
    with lobe list (a) is the best supported. Partially reproduced when sensorimotor is highest but
    frontal is not above temporal, or when both are above temporal in the other order. The mean and
    count of every label, and of each patient in each lobe, are reported.
- id: fig4-temporal-coverage-and-significance
  statement: Temporal areas had more contacts than the other areas but generally lower accuracy, and
    some temporal contacts were still classified above chance.
  source: Results, Quantification of the Accuracy of the Support Vector Machine Classifier, paragraph
    1; Figures 2, 4 and 5
  quote: Despite having a greater amount of coverage, temporal areas generally had lower accuracy of
    classifications, but some temporal areas still had contacts with spectrograms that were able to
    be classified at accuracies that were unlikely to occur by chance
  criterion: With the lobes of O2 and the labels of M12. Reproduced when (i) temporal has more
    contacts than sensorimotor and than frontal, (ii) its mean accuracy is below both, and (iii)
    the share of temporal contacts significant by M6 is above 1% by a one-sided binomial test at
    p < 0.01, 1% being the rate under the null. Partially reproduced when (iii) and one of the
    others hold. Both lobe lists of O2 are run. The temporal labels with significant contacts are
    listed.
  depends_on:
  - fig3-significant-contacts
- id: fig5-unlabelled-contacts
  statement: 48 contacts could not be given an anatomical label.
  source: Figure 5 legend
  quote: Note that 48 contacts were unlabelled and are not shown
  expected:
    quantity: contacts without an anatomical label
    value: 48
    tolerance: 4.8
    unit: contacts
  criterion: Contacts with a position whose label list is empty after M12 (4_plotting.py,
    unlabelled, which counts over all localized contacts). Readings are O1 (b) 979 contacts, as the
    code counts, and O1 (a) 925 contacts, as Figure 5 plots. Reproduced when either count is within
    tolerance.
- id: fig6-csp-beta-five-patients
  statement: In the common spatial pattern (CSP) decoding, beta power was an important band for
    classifying movement in five of eight patients.
  source: Results, Support Vector Machine Classification Validation with Common Spatial Pattern
    Analysis, paragraph 1; Figure 6
  quote: The CSP analysis showed that beta power was an important classification band in 5/8 patients
  expected:
    quantity: patients with beta as an important CSP band
    value: 5
    tolerance: 0.5
    unit: patients
  criterion: M13 per patient. A band is important in a patient when a cell of that band (13 to 30 Hz,
    the range in the abstract) passes O7, under (a) and under (b). Reproduced when the number is
    five under one reading, partially reproduced when it is four or six. With 500 cells per
    patient, reading (a) passes about five by chance, so the number of passing cells per band and
    patient is printed beside the 1% expected, and so is the number of patients for score
    thresholds from 0.55 to 0.9. The paper does not list the five patients.
- id: fig6-csp-alpha-four-patients
  statement: In the CSP decoding, four patients were classified by alpha power, and Subject 10 by
    alpha power only.
  source: Results, Support Vector Machine Classification Validation with Common Spatial Pattern
    Analysis, paragraph 1; Figure 6
  quote: four patients were classified by alpha power, with one patient’s classification depending
    exclusively on alpha power (Subject 10)
  expected:
    quantity: patients classified by alpha power
    value: 4
    tolerance: 0.5
    unit: patients
  criterion: As fig6-csp-beta-five-patients, for cells from 8 to 15 Hz (the abstract's range; the CSP
    starts at 8 Hz). Exclusively is read as no cell above 15 Hz passing in Subject 10. Cells from
    13 to 15 Hz fall in both bands of the abstract; they are counted for both, and 8 to 13 Hz is a
    variant. Reproduced when, under one reading of O7, four patients pass and Subject 10 passes in
    alpha only. Partially reproduced when one of the two holds.
- id: fig6-csp-subjects-11-12-not-classified
  statement: Subjects 11 and 12 could not be classified effectively with CSP.
  source: Results, Support Vector Machine Classification Validation with Common Spatial Pattern
    Analysis, paragraph 1; Figure 6
  quote: Two patients (Subjects 11 and 12) were not able to be classified effectively using this
    method at all
  criterion: M13. The paper gives no test for this absence. It is judged under O7, (a) the number of
    cells above chance in the patient is not above the 1% expected by chance (one-sided binomial test
    at p < 0.01), and (b) no cell reaches 0.75. Reproduced when Subjects 11 and 12, and no other
    patient, fail to be classified under (a) or under (b). Partially reproduced when they are the
    two patients with the lowest mean score over all cells but the thresholds do not separate them.
    The mean and maximum score of every patient are printed.
- id: fig6-csp-svm-correlation
  statement: Per patient, mean CSP score and mean SVM accuracy over contacts are strongly correlated
    (r = 0.966).
  source: Results, Support Vector Machine Classification Validation with Common Spatial Pattern
    Analysis, paragraph 1; Figure 6 legend
  quote: patients with worse CSP classification accuracy had fewer contacts that had significant
    classifications (r = 0.966, p < 0.001) for a linear regression between the CSP mean and mean
    contact accuracy per patient
  statistics:
  - test: linear regression
    statistic: r = 0.966
    p: 0.001
    p_relation: "<"
    n: 8 patients
  expected:
    quantity: correlation of mean CSP score with mean SVM accuracy over patients
    value: 0.966
    tolerance: 0.0966
  criterion: For each patient, the mean CSP score over all 50 by 10 cells (M13) and the mean movement
    accuracy over contacts (M5), then a linear regression over the eight patients (scipy linregress
    in 4_plotting.py). Contact set (a) of O1, as the code has it, and (b). Reproduced when r is
    within tolerance with p < 0.001 under either, partially reproduced when r is positive with p <
    0.05 otherwise. The correlation of the mean CSP score with the share of significant contacts
    per patient, which the first half of the sentence describes, is reported as well.
- id: fig7-sub1-lpm1
  statement: Contact LPM 1 of Subject 1 (left premotor target, in white matter) shows pre-movement
    beta desynchronization, a low-beta rebound that is not significant and a negative evoked
    potential, and has one of the highest classification accuracies.
  source: Results, Time-Frequency Dependencies of the Support Vector Machine Classifier, paragraph 2;
    Figure 7, top row
  quote: exhibited a typical pattern for primary motor areas; a pre-movement beta desynchronization
    with low-beta rebound (albeit non-significant) and a negative evoked potential relative to the
    average reference. This pattern had one of the highest test classification accuracies despite
    the contact being in white matter
  criterion: The coefficient map (M7) and clusters (M8) of this contact, with the boxes of M10. Five
    parts. (i) A significant negative cluster covers part of the pre-movement beta box. (ii) In the
    post-movement low-beta box the mean coefficient is positive and no significant positive cluster
    is present. (iii) A significant negative cluster lies in the voltage row. (iv) The accuracy is
    among the 20 highest of all contacts (the paper gives no cut; scratch.py takes the best 20). (v)
    The label by M12 is white matter. Reproduced when all hold, partially reproduced when (i) and
    at least two others hold. Boxes of O3 (b) are shown as a variant.
- id: fig7-sub5-rpls4
  statement: Contact RPLS 4 of Subject 5 (border of right inferior precentral gyrus and pars
    opercularis) shows broad beta desynchronization before and after the keypress and a gamma
    increase just before it.
  source: Results, Time-Frequency Dependencies of the Support Vector Machine Classifier, paragraph 2;
    Figure 7, middle row
  quote: was at the border of the right inferior precentral gyrus and pars opercularis and had a
    broader beta desynchronization both before and after the key press movement as well as an
    increase in gamma power just before the movement
  criterion: M7 and M8 for this contact. (i) Significant negative clusters in beta (13 to 30 Hz, the
    abstract's range) both before and after 0 s. (ii) A significant positive cluster in gamma before
    0 s. The paper gives no window for "just before"; readings are (a) -0.25 to 0 s, the window of
    the pre-movement alpha box, and (b) -0.5 to 0 s. Gamma is 60 to 90 Hz (abstract) or 43 to 140
    Hz (M10); both are run. Reproduced when (i) and (ii) hold, partially reproduced when one does.
    The label by M12 (precentral or pars opercularis expected) is reported.
- id: fig7-sub10-lacing6
  statement: Contact LACING 6 of Subject 10 (left anterior cingulate target) shows an alpha increase
    before the movement and a delta increase before and after it.
  source: Results, Time-Frequency Dependencies of the Support Vector Machine Classifier, paragraph 2;
    Figure 7, bottom row
  quote: The third contact, targeted to the left anterior cingulate (LACING 6) of Subject 10, had an
    increase in alpha power before the movement and an increase in delta power both before and after
    the movement
  criterion: M7 and M8 for this contact. (i) A significant positive cluster in the pre-movement alpha
    box of M10 (and with 8 to 15 Hz, O3 (b)). (ii) Significant positive clusters at 1 to 4 Hz both
    before and after 0 s. Reproduced when both hold, partially reproduced when one does. The label
    by M12 is reported.
- id: fig8-svm-clusters-agree
  statement: The significant time-frequency points of the SVM coefficient matrices correspond almost
    exactly to those of the cluster permutation analysis.
  source: Results, Time-Frequency Dependencies of the Support Vector Machine Classifier, paragraph 3;
    Figure 8, left against right column
  quote: the significant time-frequency points were in almost exact correspondence between the two
    analyses
  criterion: The paper compares the columns of Figure 8 by eye and gives no measure. Readings are (a)
    the Pearson correlation over time-frequency points of map a with map b, c with d, and e with f
    (M9); (b) per significant contact, the Dice overlap of the significant points of M7 and M8,
    signs required to match, median over contacts. Almost exact is taken as at least 0.9, the
    registry's 10% tolerance from perfect agreement, and this threshold is an assumption. (a) is the
    best supported, as the figure compares maps over contacts. Reproduced when all three
    correlations of (a) reach 0.9, partially reproduced when all three reach 0.5. (b) is reported
    beside it and does not decide. The null quantile of M7 is run per point and pooled.
  depends_on:
  - fig3-significant-contacts
- id: fig8ab-delta-alpha-beta-prominent
  statement: Among contacts with significant classifications, delta, alpha and beta points are the
    most often significant, above all pre-response alpha and post-response delta or evoked
    potentials.
  source: Results, Time-Frequency Dependencies of the Support Vector Machine Classifier, paragraph 3;
    Figure 8a and 8b
  quote: This shows prominent delta, alpha, and beta oscillations, an observation concordant with
    previous studies
  criterion: Maps a and b of M9. For delta (1 to 4 Hz), alpha (8 to 15 Hz), beta (13 to 30 Hz) and the
    frequencies above 30 Hz, each over the whole epoch, the summary of O4. Reproduced when delta,
    alpha and beta are each above the frequencies over 30 Hz under both summaries of O4 and in both
    maps of O5. Partially reproduced when this holds in one map, or for two of the three bands in
    both. Also reported, for the legend's sentence, are the mean proportion in the pre-movement
    alpha box of M10 and, after 0 s, in delta and in the voltage row, with the rank of each among
    the rows and half-epochs of the map.
  depends_on:
  - fig3-significant-contacts
- id: fig8ab-alpha-most-contacts
  statement: Alpha modulations were observed in the greatest number of contacts.
  source: Results, Time-Frequency Dependencies of the Support Vector Machine Classifier, paragraph 3;
    Figure 8a and 8b
  quote: alpha modulations were also observed in the greatest number of contacts
  criterion: Maps a and b of M9, summarized as in O4, comparing pre-movement alpha with pre-movement
    beta, post-movement low beta, post-movement high beta and post-movement gamma, with the boxes of
    O3 (a) and the bands of O3 (b). The sentence goes on to compare alpha with beta and gamma, so
    those are the comparisons that decide; delta and the voltage row are reported, since "the
    greatest number" can also include them. Reproduced when alpha is the highest in both maps of O5
    under every reading, and where the readings differ O3 (a) with the peak of O4 is the best
    supported, as "greatest number" refers to the brightest part of the map. Partially reproduced
    when alpha is highest in one of the two maps.
  depends_on:
  - fig3-significant-contacts
- id: fig8ab-gamma-fewer-locations
  statement: Gamma modulation was present in fewer contacts than the other movement-related
    oscillations.
  source: Results, Time-Frequency Dependencies of the Support Vector Machine Classifier, paragraph 3;
    Figure 8a and 8b
  quote: They also suggest that gamma power is strongly associated with movement, although in fewer
    locations, as shown in Figure 8a and 8b
  criterion: Maps a and b of M9. The sentence follows one on beta, so gamma is compared with beta.
    Gamma is (a) the post-movement gamma box of M10, (b) 60 to 90 Hz over the whole epoch; beta is
    (a) the pre-movement beta box, (b) 13 to 30 Hz over the whole epoch. Both summaries of O4.
    Reproduced when gamma is below beta in both maps of O5 under both readings, partially
    reproduced when that holds in one map or under one reading.
  depends_on:
  - fig3-significant-contacts
- id: fig8cd-consistent-directions
  statement: Beta before the response decreases, beta and gamma after it increase and delta
    increases, each with a consistent direction over contacts.
  source: Results, Time-Frequency Dependencies of the Support Vector Machine Classifier, paragraph 3;
    Figure 8c and 8d and legend
  quote: pre-response beta coefficients tended to be negative, post-response beta and gamma tended to
    be positive and all delta tended to be positive very strongly
  criterion: Maps c and d of M9, averaged over the points of each box of M10 that have significant
    contacts (boxes of O3 (b) as the second reading). Tended to is read as the share of positive
    contacts being on the stated side of 0.5, the value the legend gives for equal increases and
    decreases. Five parts, pre-movement beta below 0.5 and post-movement low beta, high beta, gamma
    and delta above 0.5. Reproduced when all five hold in both maps of O5, partially reproduced
    when at least three hold in both. "Very strongly" for delta is reported as its rank among the
    boxes and does not decide.
  depends_on:
  - fig3-significant-contacts
- id: fig8cd-alpha-mixed-direction
  statement: Pre-movement alpha is the only spectral feature without a consistent direction; it
    increased in about as many contacts as it decreased.
  source: Results, Time-Frequency Dependencies of the Support Vector Machine Classifier, paragraph 3;
    Figure 8c and 8d
  quote: pre-movement alpha power was the only spectral feature which did not show a consistent
    directionality; alpha power increased in about as many brain areas as it decreased
  criterion: The share of positive contacts in the pre-movement alpha box, as in
    fig8cd-consistent-directions. The paper gives no test. About as many is read as a share between
    0.4 and 0.6 (0.5, the legend's value for equal numbers, with 0.1 either side, an assumption).
    Reproduced when the share is in that range and is closer to 0.5 than that of the pre-movement
    beta, delta, post-movement beta and gamma boxes, in both maps of O5. Partially reproduced when
    it is the closest to 0.5 but outside the range, or when both hold in one map. Boxes of O3 (a)
    and bands of O3 (b) are run. The paper counts brain areas in this sentence and contacts in the
    figure; the numbers of contacts with alpha increases and decreases by M11 are reported too.
  depends_on:
  - fig3-significant-contacts
- id: fig8ef-beta-gamma-highest-accuracy
  statement: Contacts where beta or gamma points are significant have higher average classification
    accuracy than those where alpha points are.
  source: Results, Time-Frequency Dependencies of the Support Vector Machine Classifier, paragraph 3;
    Figure 8e and 8f
  quote: Beta power around the time of movement as well as gamma power before and during movement,
    were observed in the contacts that were able to be classified with the greatest accuracies ...
    but had lower-accuracy average classification potential than beta and gamma
  criterion: Maps e and f of M9. Mean over the points with significant contacts for alpha in the
    pre-movement box of M10, for beta and for gamma. The Results place beta "around the time of
    movement" and gamma "before and during movement" without windows. Readings are (a) the beta and
    gamma boxes of M10; (b) 13 to 30 Hz and 60 to 90 Hz over the whole epoch, with alpha at 8 to 15
    Hz over the whole epoch; (c) as (b) for gamma but from -0.5 to 0 s only. Reproduced when beta
    and gamma are both above alpha in both maps of O5 under every reading; where they differ, (b)
    is the best supported, since the post-movement gamma box is not before or during movement.
    Partially reproduced when one of beta and gamma is above alpha in both maps.
  depends_on:
  - fig3-significant-contacts
- id: fig9-beta-desynchronization-frontal
  statement: Pre-movement beta desynchronization was found in sensorimotor areas and the inferior
    frontal gyrus, and also in more superior frontal areas.
  source: Discussion, Interpretation of Movement-Related Oscillatory Patterns, paragraph 1; Figures 9
    and 10
  quote: beta desynchronization was observed in sensorimotor areas and the inferior frontal gyrus (
    Swann et al., 2009 ) but also extended to more superior frontal areas than previously described
  criterion: Contacts with a pre-movement beta decrease (M11), labelled by M12. Figure 10 lists a label
    when at least one contact has the feature, and the same rule is used. Reproduced when such
    contacts exist in each of three groups, sensorimotor (O2), inferior frontal gyrus (pars
    opercularis, triangularis, orbitalis) and superior frontal, under both readings of O6. Superior
    frontal is read as (a) the superior frontal label; (b) superior, rostral middle or caudal middle
    frontal. Partially reproduced when two groups have them. Counts per label, patient and contacts
    sampled are printed. The comparison with earlier reports is not tested.
  depends_on:
  - fig3-significant-contacts
- id: fig9-gamma-more-frontal-less-temporal
  statement: The post-movement gamma increase has a different anatomical distribution from beta
    desynchronization, more frontal and less temporal.
  source: Discussion, Interpretation of Movement-Related Oscillatory Patterns, paragraph 1; Figures 9
    and 10
  quote: Higher-frequency (>70 Hz) broadband gamma power ... was observed to have a different
    distribution with greater frontal and less temporal activation
  criterion: Contacts with a post-movement gamma increase and contacts with a pre-movement beta
    decrease (M11), by lobe (O2, sensorimotor counted apart from frontal, and as a second reading
    within it). The sentence follows the one on beta desynchronization, which is taken as the
    comparison. The measure is open. Readings are (a) the share of the feature's labelled contacts
    that lie in the lobe; (b) the share of the lobe's contacts that have the feature, divided by
    the same share over all lobes. Gamma is the box of M10 (43 to 140 Hz), with 70 to 140 Hz as a
    variant for the ">70 Hz" of the sentence. Reproduced when gamma is higher than beta in frontal
    and lower in temporal under both (a) and (b) for O6 (a); partially reproduced when one of the
    two lobes goes as stated. O6 (b) is shown. The paper gives no test; counts are printed.
  depends_on:
  - fig3-significant-contacts
- id: fig9-alpha-distribution
  statement: Alpha power modulations were found in prefrontal, sensorimotor and mid-temporal regions
    and also in subcortical and parietal areas.
  source: Discussion, Interpretation of Movement-Related Oscillatory Patterns, paragraph 1; Figures 9
    and 10
  quote: Alpha power modulations were observed in prefrontal, sensorimotor, and mid-temporal regions,
    as were previously reported, but extended to subcortical and parietal areas
  criterion: Contacts with a pre-movement alpha increase or decrease (M11), labelled by M12.
    Reproduced when at least one such contact (the rule of Figure 10) lies in each of prefrontal,
    sensorimotor, middle temporal, subcortical and parietal (O2), under both readings of O6.
    Mid-temporal is read as (a) the middle temporal label; (b) middle temporal or banks of the
    superior temporal sulcus. Partially reproduced when three or four groups have one. Counts per
    group, direction and contacts sampled are printed.
  depends_on:
  - fig3-significant-contacts
- id: fig9-erp-distribution
  statement: Positive and negative event-related potentials were widely distributed in frontal,
    parietal and superior temporal areas.
  source: Discussion, Interpretation of Movement-Related Oscillatory Patterns, paragraph 1; Figures 9
    and 10
  quote: The positive and negative event-related potentials were widely distributed in frontal,
    parietal and superior temporal areas
  criterion: Contacts with a positive and contacts with a negative event-related potential (M11 on the
    voltage row), labelled by M12. Reproduced when both signs occur (at least one contact each, the
    rule of Figure 10) in each of frontal (O2), parietal (O2) and superior temporal (the superior
    temporal label), under both readings of O6. Partially reproduced when at least four of the six
    combinations occur. Parietal with postcentral included is a variant. Counts are printed.
  depends_on:
  - fig3-significant-contacts
- id: fig9-delta-almost-all-areas
  statement: Delta power increased around the movement in almost all recorded brain areas.
  source: Discussion, Interpretation of Movement-Related Oscillatory Patterns, paragraph 1; Figures 9
    and 10
  quote: the increase in delta power in almost all recorded brain areas during the peri-movement
    period
  criterion: The share of gray matter labels (M12, hemispheres combined as in Figure 10) with at least
    one contact having a delta increase (M11). The denominator is open. Readings are (a) all labels
    with at least one contact; (b) the labels listed in Figure 10, that is those with at least one
    contact having any of the features. Each is run under both readings of O6. Almost all is taken as
    at least 90%, an assumption. Reproduced when the share reaches 90% under one of them, partially
    reproduced when it is at least 50%. The share is also given for labels with five or more
    contacts, since a label with one contact can miss by chance.
  depends_on:
  - fig3-significant-contacts
- id: fig10-distinct-anatomy-per-feature
  statement: The anatomical locations of contacts with significant classifications differed between
    the oscillatory patterns.
  source: Results, Movement-Related Brain Areas using the same Oscillation that may be Networked,
    paragraph 1; Figure 10a
  quote: The distributions of anatomical locations for contacts with significant classifications were
    unique for each oscillatory pattern
  criterion: The table of Figure 10a, label (hemispheres combined) by feature and direction, filled
    where at least one contact has the feature (M11, M12). The nine columns in 4_plotting.py are
    pre-movement beta decrease, delta increase, event-related potential decrease and increase,
    post-movement high-beta, low-beta and gamma increase, pre-movement alpha decrease and increase.
    The paper reports no test. Reproduced when no two columns are the same set of labels, under both
    readings of O6. This is a weak test, as any one contact can make two sets differ, so the
    Jaccard overlap of every pair is printed.
  depends_on:
  - fig3-significant-contacts
- id: fig11-cue-locked-more-smeared
  statement: Time-locked to the go cue, the significant spectral features are similar to those
    time-locked to the response but more spread out in time.
  source: Discussion, Interpretation of Movement-Related Oscillatory Patterns, paragraph 3; Figure 11
  quote: the spectral features important for classifying sEEG data time-locked to the go cue were more
    temporally smeared than for response-locked data (e.g. pre-movement beta)
  criterion: The cluster map b of M9 for the cue epoch (M3, 0 to 1 s after the cue, contacts
    significant in the cue classification, threshold from the same null as in 4_plotting.py) and for
    the movement epoch, each divided by its maximum. The paper compares by eye, pointing at yellow
    areas that are longer in time. Spread is read as (a) for each frequency row, the number of
    samples at or above half the map's maximum, averaged over the rows from 8 to 30 Hz; (b) the same
    at or above half of each row's own maximum. 8 to 30 Hz covers the alpha and beta of the abstract;
    1 to 30 Hz is a variant. Reproduced when the spread is larger for the cue under both readings,
    partially reproduced under one. These measures are not the paper's, so the outcome rests on an
    assumption. Both maps are shown.
  depends_on:
  - fig3-significant-contacts
- id: bipolar-reference-similar-count
  statement: With a bipolar reference in place of the average reference, a similar number of contacts
    had significant classifications.
  source: Discussion, Considerations of sEEG Classification using a Support Vector Machine, paragraph
    1
  quote: When this analysis was rerun with a bipolar referencing scheme, a similar number of contacts
    had significant classifications relative to the null distribution
  criterion: M1 to M6 with utils.bipolar_reference in place of the average reference (each contact
    minus the next on the same electrode, when both are good and within 1 cm). The paper gives no
    numbers. Readings are (a) the number of significant channels; (b) their percentage, as bipolar
    channels are fewer. Similar is taken as within 10% of the average-reference result of this
    attempt (the registry's default tolerance, an assumption). Reproduced when either is within 10%,
    partially reproduced when either is within 25%. The null is recomputed with the bipolar
    reference. Contacts of params.EXCLUDE_CH are excluded with any pair that holds one, under O1
    (a), and kept under O1 (b).
  depends_on:
  - fig3-significant-contacts
EOF
python tools/claims_check.py claims/rockhill-2023.yaml paper/10.1088-1741-2552-acae0a.txt; grep -n "—\|[Rr]ather" claims/rockhill-2023.yaml; git status --short | head; ls tests | head; grep -c "^- id" claims/rockhill-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/rockhill-2023.yaml'))['claims']
for k in('quote','inferred','statistics','expected','criterion','depends_on','data'):print(k,sum(k in x for x in c))
ids={x['id'] for x in c};print(len(ids),[d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
git status --short claims
```

```
quote 32
inferred 2
statistics 2
expected 11
criterion 34
depends_on 17
data 0
34 []
?? claims/rockhill-2023.yaml
```

**Agent**

I wrote `claims/rockhill-2023.yaml` with 34 claims. The quote checker passes it with 0 problems.

**Text read**
- I read the full text as served by PubMed Central (PMC9976588): main text, Methods, all figure legends and Table 1. The text cites no supplement.
- No PDF was supplied, so I could not look at any figure.
- I also read the paper's code, `github.com/alexrockhill/EMU_analysis`, at commit `588177d`. I did not look at the dataset's files.
- The paper names ds004085. The repository's match record says OpenNeuro redirects it to ds004473, and the code's README names ds004473.

**Claims**

| Field | Claims |
|---|---|
| Criterion | 34 |
| Quote | 32 |
| Inferred (numbers only in Table 1) | 2 |
| Expected values | 11 |
| Statistics | 2 |

All claims use the dataset's own data.

**Details the paper leaves open, with the readings named**
- **Contact set:** 925 or 979 contacts. The code drops 54 contacts as epileptogenic, which the paper never mentions.
- **Lobes:** label lists for sensorimotor, frontal and temporal, each in a narrower and a wider version.
- **Frequency bands:** the boxes in the code for Figure 9, or the bands in the abstract.
- **Reading the feature maps (Figures 8 and 11):** mean or peak of a region, judged on both the SVM and the cluster maps.
- **Contacts with a feature:** significant contacts only (Figure 10 legend), or all contacts (code).
- **CSP "important" or "effective" bands:** a fold-wise t-test at 0.01, or a score of at least 0.75. The paper supports neither directly.
- **Table 1:** which trials the mean response time covers, the accuracy denominator, and the step at which events are counted.
- **Words with no number or test:** "almost exact", "about as many", "almost all", "similar number", "smeared" and "not bimodal". Their thresholds or measures are mine and are marked as assumptions.

**Where the paper and code disagree**
- **Null for SVM coefficients:** the paper takes it per time-frequency point, while the code pools all points. The Methods and Results version is the main one, and the code's is a variant.
- **CSP score:** the paper calls it accuracy, but the code computes area under the ROC curve. I followed the code because the Methods do not define the score.

**Inconsistencies in the paper**
- The same t-test has df = 977 in the Results and 924 in the Figure 3 legend.
- Subject 5 has 12 missed trials but 291 events used, out of 300.

**Missing from the paper**
- **Values shown only in figures:** mean accuracies (Figure 3), contact counts per region (Figure 4d), CSP maps (Figure 6), accuracies of the example contacts (Figure 7) and the label table (Figure 10).
- **Numbers not given anywhere in the text:** which five patients showed CSP beta, and the counts from the bipolar rerun.

I left out the statement that patients' power spectra were similar, because it is a supporting remark with no measure. Comparisons with earlier literature are not tested either.

## End of run

23 turns, 4 minutes, $2.11 at API prices, result: success.
