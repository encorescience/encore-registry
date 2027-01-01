# rockhill-2023 · claims-check · run 53167991507

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper; wc paper/*.txt; python tools/claims_check.py claims/rockhill-2023.yaml paper/*.txt; cat claims/rockhill-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Grep**

```json
{
 "pattern": "Reader",
 "path": "docs/protocol.md",
 "output_mode": "content",
 "-A": 70
}
```

```
15:  it against the paper. Readers never see the dataset's data.
16-- The **author** tests the claims on the dataset. It reads the paper to
17-  understand the claims, but the claims file binds it: it cannot change a
18-  claim's statement, expected values or criterion. A method detail the file
19-  lacks it takes from the paper, citing the passage, and it asks a reader
20-  only when it believes the file misreads the paper.
21-- The **verifier** checks the author's work and must not be the author.
22-
23-So every claim, the values it must match and how it is judged are fixed from
24-the paper before anyone analyses the data, and every method the analysis uses
25-comes from the paper. Where the paper leaves a method open, the choice made is
26-stated as an assumption, and the outcome is marked as resting on it.
27-
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
29-workflow (roles `claims`, `claims-check` and `answer`), the only runs that
30-write the claims file. The other runs are made with the
31-[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
32-`author`, `author-answers` when a reader answered a question on the claims
33-file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
34-when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
[... 79 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 106,
 "limit": 150
}
```

```
106	   - `expected`: each reported number the claim rests on, with a tolerance.
107	     Use the paper's own uncertainty when it gives one (a confidence
108	     interval, or the stated spread); otherwise 10% of the reported value.
109	     For a reported range ("2 to 13%"), the claim holds inside the range
110	     widened by 10% of each bound. Give the reason for any other tolerance.
111	   - `criterion`: how the claim will be judged, for any claim that is not
112	     settled by its expected values alone ("similar", "many", "tended to").
113	     It is written from the paper alone, before anyone analyses the data.
114	   - When a reported number can be read in more than one way (which trials
115	     form the denominator, which subset is meant), list in the criterion the
116	     readings the paper's text plausibly allows, before the analysis. The
117	     claim is reproduced if the result matches under any of them. The
118	     notebook shows every reading, the notes say which ones match, and the
119	     ambiguity is recorded as a deviation.
120	   - Methods come from the paper, never from the author. Every part of a
121	     criterion's method (the selection, the measure, the test, windows,
122	     bins, thresholds, what a measure is compared with) is taken from the
123	     Methods, the figure legends, the supplement, or the code the paper
124	     links, and the criterion says which. Search all of them before
125	     treating a detail as open.
[... 130 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/rockhill-2023.yaml"
}
```

```
1	# Claims for Rockhill et al. (2023), J. Neural Eng., doi:10.1088/1741-2552/acae0a, "Stereo-EEG
2	# recordings extend known distributions of canonical movement-related oscillations", tested on
3	# OpenNeuro ds004473.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2027-01-01, protocol as stated in docs/protocol.md.
6	#
7	# Text read. The full text served by PubMed Central (PMC9976588, JATS, flattened), in
8	# paper/10.1088-1741-2552-acae0a.txt: abstract, Introduction, Methods, Results, Discussion,
9	# legends of Figures 1 to 11, Table 1, data and code statement. The text cites no supplement. No
10	# PDF was supplied, so the figures could not be looked at; values shown only in them (the mean
11	# accuracies in Figure 3, the accuracies in the titles of Figure 7, the contact counts in Figure
12	# 4d, the CSP values in Figure 6, the label table in Figure 10) are not known here.
13	#
14	# Code read. github.com/alexrockhill/EMU_analysis, the repository the paper links, at commit
15	# 588177d184948ffc2b6d454b3c2ce6986b6f64f1 (2023-05-23). It holds the BIDS conversion and the
16	# behavioral summary (-1_convert_to_bids.py), electrode localization and epoch rejection
17	# (1_preprocess.py), the CSP decoding (2_decoding.py), the SVM and cluster permutation analysis
18	# (3_PCA_SVM_classifier.py), all figures (4_plotting.py), shared functions (utils.py),
19	# parameters (params.py), power spectra (psds.py) and leftovers (scratch.py). Since the commit of
20	# 2022-11-29 (6d87f48), the last before 2023, the SVM and CSP scripts and params.py differ only
[... 707 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1088-1741-2552-acae0a.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The text and claims are read. Next, the code that many of the criteria cite.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/emu && cd $TMPDIR/emu && git clone -q https://github.com/alexrockhill/EMU_analysis.git repo 2>&1 | tail -3; cd repo && git log -3 --format='%H %ad' && git checkout -q 588177d184948ffc2b6d454b3c2ce6986b6f64f1 && find . -name '*.py' -not -path './.git/*' | xargs wc -l && git diff --stat 6d87f48 588177d; cat $(find . -name params.py) $(find . -name utils.py)
```

```
588177d184948ffc2b6d454b3c2ce6986b6f64f1 Tue May 23 16:37:06 2023 -0700
d0dbcc69a9fff6ca38e1ad10f631c3a2128e76a5 Tue May 23 16:36:34 2023 -0700
069ef8bb1f28f06634bea57260c04dd5022ef25e Wed Feb 8 10:23:38 2023 -0800
   425 ./utils.py
    36 ./psds.py
    88 ./2_decoding.py
    33 ./params.py
   218 ./1_preprocess.py
  1513 ./4_plotting.py
   238 ./3_FA_SVM_classifier.py
   117 ./-1_convert_to_bids.py
   538 ./scratch.py
   243 ./3_PCA_SVM_classifier.py
  3449 total
 1_preprocess.py         | 88 ++++++++++++++++++++++++++++++++++++++-----------
 2_decoding.py           |  2 +-
 3_PCA_SVM_classifier.py |  2 +-
 4_plotting.py           | 57 +++++++++++++++++++++-----------
 README.md               |  4 +--
 params.py               |  6 ++--
[... 460 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/emu/repo && cat ./-1_convert_to_bids.py 3_PCA_SVM_classifier.py 2_decoding.py; grep -rn -i "epileptogenic\|exclude_ch\|seizure" *.py README.md; cat README.md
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
[... 448 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/emu/repo && sed -n 1,620p 4_plotting.py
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

[... 602 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/emu/repo && sed -n 620,1513p 4_plotting.py
```

```
<persisted-output>
Output too large (35KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f2056d7d-02de-4ea0-b600-618785a1a99f/tool-results/b20t493xz.txt

Preview (first 2KB):
ax.set_xticklabels([-0.5, 0, 0.5] * 3)
ax.set_xlabel('Time (s)')
ax.set_yticks(np.linspace(1, 0, len(freqs)))
ax.set_yticklabels([f'{f}        ' if i % 2 else f for i, f in
                    enumerate(np.array(freqs).round(
                    ).astype(int))], fontsize=4)
ax.set_ylabel('Frequency (Hz)')
pos = ax.get_position()
ax.set_position((pos.x0, pos.y0 - 0.05, pos.width, pos.height))

fig.subplots_adjust(top=0.98, bottom=0.1, left=0.1, right=0.98)
for ext in exts:
    fig.savefig(op.join(fig_dir, f'schematic.{ext}'), dpi=300,
                pil_kwargs={'compression': 'tiff_lzw'})

# %%
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/emu/repo && sed -n 680,1060p 4_plotting.py
```

```
for (x, y, z) in pos:
            brain._renderer.sphere(center=(x, y, z), color=_CMAP(idx)[:3],
                                   scale=0.005)
    # will add above code to add_sensors eventually
    # brain.add_sensors(info, trans)
    brain.show_view(azimuth=60, elevation=100, distance=0.325)
    axes[i, 0].imshow(brain.screenshot())
    brain.show_view(azimuth=90, elevation=0, distance=0.36)
    axes[i, 1].imshow(brain.screenshot())
    brain.show_view(azimuth=120, elevation=100, distance=0.325)
    axes[i, 2].imshow(brain.screenshot())
    brain.close()


fig.subplots_adjust(left=0.03, right=1, top=0.95, bottom=0.03,
                    wspace=-0.3, hspace=0)
for ax in axes[::2].flatten():
    pos = ax.get_position()
    ax.set_position((pos.x0 - 0.02, pos.y0, pos.width, pos.height))

[... 363 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/emu/repo && sed -n 1060,1513p 4_plotting.py
```

```
# %%
# Figure 7: Contacts of interest

ignore_keywords = ('unknown', '-vent', 'choroid-plexus', 'vessel',
                   'white-matter', 'wm-')

#              pre-movement beta,       gamma,     alpha/post-movement beta
contacts_int = ['sub-1_ch-LPM1', 'sub-5_ch-RPLS4', 'sub-10_ch-LACING6']

views = [dict(azimuth=-170, elevation=85, distance=0.25),
         dict(azimuth=50, elevation=15, distance=0.25),
         dict(azimuth=-160, elevation=30, distance=0.25)]

fig, axes = plt.subplots(len(contacts_int), 2, figsize=(6, 8))
axes[-1, 0].set_xlabel('Time (s)')
for ax in axes[:, 1]:
    ax.axis('off')


for ax in axes[:, 0]:
[... 435 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/emu/repo && cat 1_preprocess.py; cat psds.py; grep -n -i "best\|20\b\|argsort\|bipolar\|roc_auc" scratch.py; grep -n -i "epileptogenic\|exclude_ch\|seizure" -- ./*.py; git diff 6d87f48 588177d -- params.py 2_decoding.py 3_PCA_SVM_classifier.py
```

```
import os
import os.path as op
import numpy as np
import nibabel as nib
import pandas as pd

import mne
import mne_bids

from utils import load_raw, reject_epochs, plot_evoked

from params import BIDS_ROOT as bids_root
from params import SUBJECTS as subjects
from params import TASK as task
from params import TEMPLATE as template

subjects_dir = op.join(bids_root, 'derivatives', 'freesurfer-7.3.2')
ieeg_dir = op.join(bids_root, 'derivatives', 'mne-ieeg')
path = mne_bids.BIDSPath(root=bids_root, task=task)
out_dir = op.join(bids_root, 'derivatives', 'analysis_data')
[... 295 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper papers/match | grep -i "0a\|4473"; grep -rl '^checks:' claims | head -3; f=$(grep -rl '^checks:' claims | head -1); [ -n "$f" ] && sed -n '/^checks:/,$p' "$f" | head -40; grep -n -i "checks\|changes\|ready" tools/claims_check.py docs/protocol.md | head -20; grep -rn '"checks"' --include=*.json . | head; git -C $TMPDIR/emu/repo log --format='%h %ad' --date=short | head -8; cat papers/datasets/rockhill-2023.yaml papers/match/openneuro-ds004473.yaml 2>/dev/null | head -60
```

```
10.1088-1741-2552-acae0a.txt
openneuro-ds004473.yaml
claims/dominguez-alvaro-2019.yaml
claims/dimakopoulos-2022.yaml
claims/quarta-2020.yaml
checks:
- date: 2026-12-27
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Opening comment (shrinkage), table3-control-sas-by-target, table3-ad-sas-by-target, table5-control-sas-by-shape
    and table5-ad-sas-by-shape. The perimeter correction was called open, with an uncorrected reading.
    The Methods write the area factor as p2 = 0.933, which fixes the linear factor as its square root,
    the printed volumes agree, and the tables say all data are corrected. The uncorrected perimeter
    is now a variant only.
  - Opening comment (pooling). Added the p-value floor (0.0005) behind reading the SEM as over synapses.
  - Opening comment (slips). Added that IF2 has the same V/C stage as VK22 in Table 1.
  - fig5-control-single-multiple and fig5-ad-single-multiple. The denominator was left open between synapses
    and spine heads. The SS counts of Table 2 rule out spine heads, so synapses is now the reading and
[... 91 more lines not kept]
```

**Agent**

The criteria hold up well against the paper's code. I'll now fix the points I can show are wrong and add the one missing finding.

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'EOF'
p='claims/rockhill-2023.yaml'
s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70])
    s=s.replace(a,b)
r("""quantile is taken per point over contacts; the code takes one quantile over all points and
#    contacts, which is run as a variant.""","""quantile is taken per point over contacts. The code takes one quantile over all points and
#    contacts, which is run as a variant; the Figure 8 legend ("greater in absolute value than
#    99% of the null distribution of coefficients") fits either.""")
r("""kept first, ties broken by distance to the label on the template.""","""kept first. When several labels remain, the code keeps the one nearest on the template, not
#    the one nearest in the patient; the Methods' closest label is the main one and the code's
#    choice a variant.""")
r("""The patients performed the task well, with""","""The patients performed the task relatively well, with""")
r("""Classification accuracies over contacts form a single continuous distribution, not a
    bimodal one, and it is skewed positively, with a tail of contacts of very high accuracy.""",
"""Classification accuracies over contacts form a distribution that the paper calls normal and
    not bimodal, and that is skewed positively, with some areas classified with very high accuracy.""")
r("""    listed.
  depends_on:""","""    listed. For (i) the contacts are counted as 4_plotting.py counts them for Figure 4d, over all
    localized contacts with a gray matter label, and over each contact set of O1 as a variant; (ii)
    and (iii) use contact set (a) of O1, with (b) as a variant.
  depends_on:""")
r("""    unlabelled, which counts over all localized contacts). Readings are O1 (b) 979 contacts, as the
    code counts, and O1 (a) 925 contacts, as Figure 5 plots. Reproduced when either count is within
    tolerance.""","""    unlabelled). The paper does not say over which contacts the 48 are counted. Readings are (a) all
    localized contacts, as the code counts, without dropping bad channels or those of
    params.EXCLUDE_CH; (b) the 979 contacts of O1 (b); (c) the 925 contacts of O1 (a), as Figure 5
    plots. Reproduced when one of the counts is within tolerance.""")
r("""Per patient, mean CSP score and mean SVM accuracy over contacts are strongly correlated
    (r = 0.966).""","""CSP and SVM accuracies correspond well. Per patient, mean CSP score and mean SVM accuracy
    over contacts are related by a significant linear regression (r = 0.966).""")
r("""- id: fig7-sub1-lpm1
""","""- id: fig6-csp-features-match-svm
  statement: The time-frequency features classified above chance by CSP were nearly identical to the
    features from the SVM coefficient matrices and the cluster permutation analysis.
  source: Results, Support Vector Machine Classification Validation with Common Spatial Pattern
    Analysis, paragraph 1; Figures 6, 7 and 8
  quote: the time-frequency features with above-chance classification accuracy in the CSP analysis,
    were nearly identical to the features from the SVM coefficient matrices and cluster permutation
    analysis
  criterion: The paper compares Figure 6 with Figures 7 and 8 by eye and gives no measure. The CSP
    scores (M13) are averaged over patients into one map and compared with maps a and b of M9,
    averaged within the CSP cells (the frequency bands from 8 Hz up, and the six windows centered
    -0.5 to 0.5 s from the keypress, the outer two over the half that the maps cover), by the Pearson
    correlation over cells. Readings are (a) the mean over all eight patients; (b) the mean without
    Subjects 11 and 12, which the paper says CSP could not classify. Nearly identical is taken as
    at least 0.9, as in fig8-svm-clusters-agree. The measure and the threshold are not the paper's,
    so the outcome rests on an assumption. Reproduced when the correlation reaches 0.9 with both
    maps, partially reproduced when it reaches 0.5 with both; where the readings differ, (a) is the
    best supported, as Figure 8 pools all patients. For each box of M10 above 8 Hz, the number of
    patients with a cell passing O7 in it is reported and does not decide.
  depends_on:
  - fig3-significant-contacts
- id: fig7-sub1-lpm1
""")
r("""paragraph 3;
    Figure 8a and 8b
  quote: This shows prominent""","""paragraph 3;
    Figure 8a and 8b and legend
  quote: This shows prominent""")
r("""Gamma modulation was present in fewer contacts than the other movement-related
    oscillations.""","""Gamma power is strongly associated with movement, although in fewer locations (read as
    fewer contacts than beta, which the sentence before is about).""")
r("""    readings of O6. This is a weak test""","""    readings of O6. The code's table also lists white matter and brain stem as labels; both are kept
    here, and the table without them is a variant. This is a weak test""")
r("""contact having any of the features. Each is run""","""contact having any of the features (the code also lists white matter there, which is not a brain
    area and is left out). Each is run""")
r("""assumption. Both maps are shown.""","""assumption. Both maps are shown. The legend's "similar" has no measure and does not decide.""")
s=s.rstrip('\n')+"""
checks:
- date: 2027-01-01
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - fig6-csp-features-match-svm. Added. The Results state that the CSP features were nearly identical to
    those of the SVM and cluster analyses, a main validation finding that had no claim.
  - fig5-unlabelled-contacts. The criterion said the code counts over the 979 contacts. 4_plotting.py
    counts over every localized contact, without dropping bad channels, so that is now a reading of its
    own beside 979 and 925.
  - fig4-temporal-coverage-and-significance. The criterion did not say which contacts are counted. It now
    follows the code for Figure 4d, and O1 for accuracy and significance.
  - fig8ab-gamma-fewer-locations. The statement compared gamma with all other oscillations. The paper says
    only "in fewer locations", after a sentence on beta, and the criterion tests beta. Reworded.
  - fig3-accuracy-distribution-unimodal-skewed. The statement said "single continuous distribution". The
    paper says normal and not bimodal. Reworded.
  - fig6-csp-svm-correlation. "Strongly correlated" is not in the paper, which says the accuracies
    corresponded well and gives a linear regression. Reworded.
  - table1-task-accuracy. The paper says "relatively well", not "well". Reworded.
  - fig8ab-delta-alpha-beta-prominent. The source now names the legend, which holds the second half of the
    statement.
  - M7. Added that the Figure 8 legend fits both the per-point and the pooled null quantile.
  - M12. The code chooses among several labels by distance on the template, not only for ties, while the
    Methods take the closest label in the patient. The Methods stay the main reading and the code's
    choice is named as a variant.
  - fig10-distinct-anatomy-per-feature and fig9-delta-almost-all-areas. Added that the code's Figure 10
    lists white matter as a label, and how each criterion treats it.
  - fig11-cue-locked-more-smeared. Added that the legend's "similar" has no measure and does not decide.
  - Checked without change. The values of Table 1, the counts, p-values and degrees of freedom match the
    paper. M1 to M13 and the 54 excluded contacts were compared with the code at the commit named above.
  - Open. The paper gives df = 977 and df = 924 for the same t-test, and 979 and 925 contacts. O1 keeps
    both contact sets.
  - Open. The paper gives no threshold for an important or effective CSP band (O7), and no measure for
    "almost exact", "nearly identical", "almost all", "about as many", "similar number" or "smeared". The
    thresholds and measures in those criteria are assumptions and are marked so.
  - Open. The lobe lists (O2) are not in the paper or its code.
  - Open. No PDF was available, so the figures were checked by their legends and plotting code only.
"""
open(p,'w',encoding='utf-8').write(s)
EOF
python $TMPDIR/fix.py && python tools/claims_check.py claims/rockhill-2023.yaml paper/10.1088-1741-2552-acae0a.txt; grep -n -i "rather\|—" claims/rockhill-2023.yaml; git status --short; git diff --stat; awk 'length>104' claims/rockhill-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker result:** `claims/rockhill-2023.yaml: 35 claims, 33 quotes, 3 statistical values, 0 problems`

The claims were checked against the full text and the paper's linked code at the cited commit (588177d).

**Ready:** yes. The check entry is at the end of the file, and nothing was committed.

**Changes by claim**
- **`fig6-csp-features-match-svm` (added):** the Results say the CSP features were "nearly identical" to those of the SVM and cluster analyses. This main validation finding had no claim.
- **`fig5-unlabelled-contacts`:** the criterion said the code counts over 979 contacts. It counts over every localized contact, so that is now a separate reading beside 979 and 925.
- **`fig4-temporal-coverage-and-significance`:** the criterion did not say which contacts are counted. It now does, following the code for Figure 4d.
- **`fig8ab-gamma-fewer-locations`:** the statement claimed more than the paper, which says only "in fewer locations". It now names beta as the comparison read from the context.
- **`fig3-accuracy-distribution-unimodal-skewed`, `fig6-csp-svm-correlation`, `table1-task-accuracy`:** reworded to what the paper says.
- **`fig8ab-delta-alpha-beta-prominent`:** the source now names the legend, which holds half of the statement.
- **`fig10-distinct-anatomy-per-feature`, `fig9-delta-almost-all-areas`:** they now say how white matter is treated, since the code's Figure 10 lists it as a label.
- **`fig11-cue-locked-more-smeared`:** it now says that the legend's "similar" has no measure and does not decide.
- **Shared method notes:**
  - M7 now says the Figure 8 legend fits both null thresholds.
  - M12 now says the code picks among several labels by template distance. The Methods rule stays the main one.

The Table 1 values, other expected values and reported statistics match the paper.

**Still open**
- The paper gives df = 977 and df = 924 for the same test, and both 979 and 925 contacts. Both contact sets are kept as readings.
- The paper gives no threshold for an "important" CSP band and no measure for phrases such as "almost exact", "nearly identical", "almost all" or "smeared". Those criteria rest on marked assumptions, including the 0.9 correlation in the new claim.
- The lobe lists are in neither the paper nor its code.
- No PDF was supplied, so the figures were checked only through their legends and plotting code.

## End of run

15 turns, 2 minutes, $1.43 at API prices, result: success.
