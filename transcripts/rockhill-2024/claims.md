# rockhill-2024 · claims · run 52653651509

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*.txt; cat docs/protocol.md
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
ls -la paper tools; wc paper/*; ls claims | grep -i rockhill; ls | head -50; wc docs/protocol.md; grep -n '^#' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Grep**

```json
{
 "pattern": "ds005415|rockhill-2024",
 "output_mode": "content",
 "head_limit": 20
}
```

```
papers/datasets/rockhill-2024.yaml:7:  id: ds005415
papers/keys.yaml:561:  10.1371/journal.pone.0313155: rockhill-2024
papers/manifest.yaml:6640:  openneuro-ds005415:
papers/match/openneuro-ds005415.yaml:1:# Whether each paper OpenNeuro:ds005415 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
papers/match/openneuro-ds005415.yaml:5:  id: ds005415
papers/match/openneuro-ds005415.yaml:20:    quote: The dataset used in this study is available on https://openneuro.org/datasets/ds005415
targets/openneuro.json:14430:   "id": "ds005415",
targets/openneuro.json:14432:   "url": "https://openneuro.org/datasets/ds005415/versions/1.0.0",
targets/openneuro.json:14433:   "doi": "10.18112/openneuro.ds005415.v1.0.0",
transcripts/match/openneuro-ds005415/paper-match-report.md:3:- **Deciding evidence:** the Data Availability statement on the PLOS ONE page reads "The dataset used in this study is available on https://openneuro.org/datasets/ds005415". The stored text leaves this statement out, which is why the cheap checks could not settle the paper.
transcripts/match/openneuro-ds005415/paper-match-report.md:6:`papers/match/openneuro-ds005415.yaml` has the verdict and passes validation. I did not open or download any data files, and I did not commit anything.
transcripts/match/openneuro-ds005415/paper-match.md:1:# openneuro-ds005415 · paper-match · run 52649606228
transcripts/match/openneuro-ds005415/paper-match.md:8:cat papers/match/openneuro-ds005415.yaml; ls -la paper | head -30; grep -n "ds005415" -r targets papers docs | cut -c1-3000; sed -n '/[Ss]tep 1/,/[Ss]tep 2/p' docs/pipeline.md | head -80
transcripts/match/openneuro-ds005415/paper-match.md:12:# Whether each paper OpenNeuro:ds005415 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
transcripts/match/openneuro-ds005415/paper-match.md:16:  id: ds005415
transcripts/match/openneuro-ds005415/paper-match.md:31:targets/openneuro.json:14430:   "id": "ds005415",
tra
[... 5 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 375
}
```

**Agent calls Bash**

```bash
head -c 21000 paper/*.txt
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
[... 355 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +21001 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/rockhill-2024.yaml papers/match/openneuro-ds005415.yaml; sed -n 14425,14460p targets/openneuro.json; cat tools/claims_check.py; mkdir -p $TMPDIR/s; cd $TMPDIR/s; unzip -q -o ~/work/encore-registry/encore-registry/paper/*.docx; find . -type f | xargs ls -la; python3 -I -c "
import re
s=open('word/document.xml',encoding='utf8').read()
s=re.sub(r'</w:p>','\n',s);print(re.sub(r'<[^>]+>','',s))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/alexrockhill/numbers.git numrepo; cd numrepo && git log --format='%H %ad %s' | head -20; git ls-files | grep -v node_modules | head -80; wc -c README* *.py *.js 2>/dev/null
```

**Agent calls Bash**

```bash
cd $TMPDIR/s/word/media; file *; cat ../_rels/document.xml.rels | tr '>' '\n' | grep image
```

```
Exit code 1
ccbf7103c0feff096f03bf6c2566906398e47948 Mon Aug 19 13:58:11 2024 -0700 put task in separate directory
cf10e1d5e19872274461d1fb2a6c2d4b2370bcea Mon Aug 19 13:53:16 2024 -0700 publication version
90017ba886e943b4775a22edc96ba8f6173ae71c Tue Nov 21 23:14:33 2023 -0800 Merge branch 'main' of https://github.com/alexrockhill/numbers into main
cb58c09ff5e64550176fd809266510327de443a4 Tue Nov 21 23:13:03 2023 -0800 plotting
025af169b90cab146f35d515604a44399b488e69 Tue Nov 21 23:11:45 2023 -0800 fixation analysis
7bc383f62664826e67efa50ed136814ba3865244 Tue Oct 17 12:45:32 2023 -0700 new controls, forgot some letters
fc793483ad2537d852fcfff87a7c46653847e491 Mon Oct 16 16:29:48 2023 -0700 fix letters
c5809cb5d2ed62f5f53abc3062d2d218558d9833 Mon Oct 16 15:22:42 2023 -0700 hfb
02edcabb141fcb25029ff8c4fff4cee510a24b44 Mon Oct 16 14:39:34 2023 -0700 bug
4a7190146c6c9b068f7c1f517282d418f2ad2b6c Mon Oct 16 14:36:18 2023 -0700 Merge branch 'main' of https://github.com/alexrockhill/numbers
aeb2d124076841ddaeca58a6cda631825ee589f4 Mon Oct 16 14:36:09 2023 -0700 new comparisons
9a7a47ac18bb5798e4914154144b531bc87031de Mon Oct 9 11:08:32 2023 -0700 time course
4542fcdb0e3d093c502627dc473f7692b3dcdb10 Thu Sep 28 10:41:06 2023 -0700 Merge branch 'main' of https://github.com/alexrockhill/numbers into main
8db421ebe5323f6fffadfac04aa81e22ad42e88b Thu Sep 28 10:40:55 2023 -0700 synching
495782407b69b581ee85c470badf6063a417d0e9 Thu Sep 28 10:28:47 2023 -0700 bug
3aedfd0dddbaa4b179602015e36b60429b1e5fb3 Tue Sep 26 11:03:19 2023 -0700 cruft
5b2aeb2b451c30f01e04854a9af7375b51b3ee90 Tue Sep 26 10:59:19 2023 -0700 no decim
4fed8d856d6a107b020154298f8f3a18517fa560 Mon Sep 25 12:29:59 2023 -0700 butterworth
29a822b214c039f6397631043b120a37010f1c40 Mon Sep 25 10:51:35 2023 -0700 fix written
[... 97 more lines not kept]
```

```
image1.jpeg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 220x220, segment length 16, baseline, precision 8, 320x118, components 3
image2.png:  PNG image data, 430 x 288, 8-bit/color RGBA, non-interlaced
image3.png:  PNG image data, 1021 x 298, 8-bit/color RGBA, non-interlaced
image4.png:  PNG image data, 1021 x 298, 8-bit/color RGBA, non-interlaced
image5.png:  PNG image data, 1021 x 298, 8-bit/color RGBA, non-interlaced
image6.png:  PNG image data, 1021 x 298, 8-bit/color RGBA, non-interlaced
image7.png:  PNG image data, 1021 x 298, 8-bit/color RGBA, non-interlaced
image8.png:  PNG image data, 417 x 93, 8-bit/color RGBA, non-interlaced
<Relationship Id="rId8" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/image4.png"/
<Relationship Id="rId7" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/image3.png"/
<Relationship Id="rId12" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/image8.png"/
<Relationship Id="rId6" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/image2.png"/
<Relationship Id="rId11" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/image7.png"/
<Relationship Id="rId5" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/image1.jpeg"/
<Relationship Id="rId10" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/image6.png"/
<Relationship Id="rId9" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/image5.png"/
Shell cwd was reset to
```

**Agent calls Bash**

```bash
ls schemas; cat schemas/claims.schema.json; echo $TMPDIR; grep -ln "autoreject\|SVM" claims/*.yaml | head
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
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
[... 349 more lines not kept]
```

**Agent**

Excellent: the repo holds the analysis code. Reading it.

**Agent calls Bash**

```bash
cd $TMPDIR/numrepo; cat params.py 08_PCA_SVM_classifier.py
```

```
import os
import numpy as np
import mne_bids

BIDS_ROOT = "numbers_BIDS"
PLOT_DIR = "."
EXTENSIONS = ["tiff", "png"]
SUBJECTS = [
    f.replace("sub-", "")
    for f in os.listdir(BIDS_ROOT)
    if "sub-" in f
    and mne_bids.BIDSPath(
        subject=f.replace("sub-", ""), task="numbers", suffix="ieeg", root=BIDS_ROOT
    ).match()
]
TASK = "numbers"
TEMPLATE = "cvs_avg35_inMNI152"
DIST_THRESH = 3  # mm
EVENTS = dict(
    baseline=("FixationOnset", -0.51, -0.01),
[... 239 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/numrepo; cat 09_plot_classifier.py
```

```
import os
import os.path as op
import numpy as np
import pandas as pd
from tqdm import tqdm

import mne
import nibabel as nib
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.colors import Normalize

from scipy import stats

from params import PLOT_DIR as plot_dir
from params import BIDS_ROOT as bids_root
from params import EXTENSIONS as exts
from params import TEMPLATE as template
from params import ALPHA as alpha
from params import FREQUENCIES as freqs
[... 444 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/numrepo; cat utils.py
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
[... 609 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/numrepo; cat 02_find_ch_pos.py 11_plot_roi_classifier.py 10_plot_roi_time_course.py; cat tasks/numbers/configuration/experiment_variables.js; cat tasks/numbers/README*
```

```
import os
import os.path as op
import numpy as np
from tqdm import tqdm

import mne
import mne_bids
import nibabel as nib
import matplotlib.pyplot as plt

from utils import load_raw, bipolar_reference

from params import BIDS_ROOT as bids_root
from params import SUBJECTS as subjects
from params import TEMPLATE as template
from params import DIST_THRESH as dist_thresh
from params import ATLAS as aseg

# get plotting information
subjects_dir = op.join(bids_root, "derivatives")
[... 473 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/numrepo; head -c 28000 00_ieeg_preprocessing.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/word/media/image2.png"
}
```

```
# to run, first run in a terminal (one time only):
# pip install mne mne_bids nibabel dipy pd_parser
# then run in a terminal:
# python /path/to/this/file/ieeg_preprocessing.py

import os
import os.path as op
import json
import numpy as np
import time
from shutil import which, copyfile
from subprocess import run, Popen
import mne
import mne_gui_addons as mne_gui
import mne_bids
import nibabel as nib
from dipy.align import affine_registration, resample
import pd_parser
from pd_parser.parse_pd import _read_tsv, _to_tsv, _load_data
from pandas import read_csv, DataFrame
[... 729 more lines not kept]
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/word/media/image3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/word/media/image4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/word/media/image8.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/numrepo; git log --format='%h %ad %s' --date=short -- params.py 08_PCA_SVM_classifier.py 09_plot_classifier.py 8_PCA_SVM_classifier.py | cat; git show cf10e1d --stat | cat; echo; git show cf10e1d -- params.py utils.py 08_PCA_SVM_classifier.py | head -400
```

```
<persisted-output>
Output too large (37.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3eb0c69d-0f1b-45e8-b19d-53c95fc1659d/tool-results/bmg7hk2up.txt

Preview (first 2KB):
cf10e1d 2024-08-19 publication version
025af16 2023-11-21 fixation analysis
7bc383f 2023-10-17 new controls, forgot some letters
fc79348 2023-10-16 fix letters
02edcab 2023-10-16 bug
aeb2d12 2023-10-16 new comparisons
4957824 2023-09-28 bug
3aedfd0 2023-09-26 cruft
43c103a 2023-09-19 add written vs baseline
d657adc 2023-09-08 decimate, use fewer components
c5b17c3 2023-09-08 HGA plots control number
8ba47f7 2023-09-08 bipolar psd params
9043268 2023-09-08 plotting adjustments
892c4c9 2023-09-07 sync right number of components tfr
686e2dc 2023-09-07 load reject mask
ccf259b 2023-09-07 set n psd comps after check
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/numrepo; git log -p --format='=== %h %ad %s' --date=short -- params.py | grep -E '^===|^[+-].*(baseline=|control=|cue=|event=|null=|N_COMPONENTS|ALPHA|ATLAS|FREQ|DIST)' | cat; cat 07_PC_optimization.py | head -150; python3 -c "
from scipy import stats
for n in (30,35,36,38,40,80,160): print(n,stats.binom.ppf(.99,n,.5)/n)"
```

```
Exit code 1
=== cf10e1d 2024-08-19 publication version
-    # baseline=("FixationOnset", -0.51, -0.01),
+    baseline=("FixationOnset", -0.51, -0.01),
-ALPHA = 0.01
+ALPHA = 0.05
=== 025af16 2023-11-21 fixation analysis
-    baseline=("FixationOnset", -0.51, -0.01),
-    cue=("Cue", -1, 1),
+    # baseline=("FixationOnset", -0.51, -0.01),
+    control=('FixationOnset', -0.25, 0.75),
+    cue=("Cue", -0.25, 0.75),
=== d657adc 2023-09-08 decimate, use fewer components
-N_COMPONENTS_USE = 35
+N_COMPONENTS_USE = 20
=== c5b17c3 2023-09-08 HGA plots control number
-N_COMPONENTS_USE = 18  # from motor task paper (add link)
+N_COMPONENTS_USE = 35
=== 8ba47f7 2023-09-08 bipolar psd params
-N_COMPONENTS_USE_PSD = 9
[... 206 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/numrepo; ls tasks/numbers; ls tasks/numbers/js | head; F=$(ls tasks/numbers/js/*.js | grep -v jquery); grep -v '^\s*$' $F | cut -c1-200 | head -260; head -c 6000 schematic_tfr.py; cat 06_a_priori_analysis.py | head -60
```

```
README-numbers-JS.md
beeps
configuration
index.html
js
php
sounds
symbols
jquery-1.7.1.min.js
jspsych
rng.js
// Random number generator from https://github.com/davidbau/seedrandom
!function(f,a,c){var s,l=256,p="random",d=c.pow(l,6),g=c.pow(2,52),y=2*g,h=l-1;function n(n,t,r){function e(){for(var n=u.g(6),t=d,r=0;n<g;)n=(n+r)*l,t*=l,r=u.g(1);for(;y<=n;)n/=2,t/=2,r>>>=1;return(n
import os
import os.path as op
from functools import reduce
import numpy as np

import mne
import matplotlib.pyplot as plt
[... 242 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/numrepo; git show cf10e1d^:8_PCA_SVM_classifier.py > ../old8.py; git show 025af16^:8_PCA_SVM_classifier.py > ../old8b.py;  grep -n -A60 '^comps\|^for sub in subj' ../old8b.py | head -190; diff ../old8b.py ../old8.py; git grep -n "keep.npz\|reject_epochs" | cat
```

```
43:comps = ["number", "magnitude", "symbolic", "modality"]
44-
45-rng = np.random.default_rng(seed=33)
46-
47:for sub in subjects if len(sys.argv) == 1 else [sys.argv[1]]:
48-    raw = load_raw(sub)
49-    keep = np.load(op.join(bids_root, 'derivatives', f'sub-{sub}', 'ieeg', 'keep.npz'))['keep']
50-    raw.drop_channels(raw.info['bads'])
51-    raw = bipolar_reference(raw)
52-    df = load_df(sub)[keep]
53-    n_trials = keep.sum()
54-    threshold = stats.distributions.t.ppf(1 - alpha, n_trials - 1)
55-    # use filtered raw for evoked
56-    raw_filtered = raw.copy().filter(l_freq=0.1, h_freq=40)
57-    # compute power, do manually for each channel to speed things up
58-    for i, ch in enumerate(raw.ch_names):
59-        name_str = f"sub-{sub}_ch-{ch}".replace(" ", "")
60-        print(str(np.round(100 * i / len(raw.ch_names), 2)) + "% done", ch)
61-        # scores per electrode
62-        scores, eigenvectors, pca_vars, svm_coef, clusters, n_epochs = (
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/numrepo; git show 025af16^:9_plot_classifier.py | grep -n "sig_thresh\|image_thresh\|ignore\|alpha\|comps\|pop(" | head -60; cat tasks/numbers/index.html | grep -v '^\s*$' | cut -c1-160 | sed -n '60,420p'; cat 03_plot_anatomy.py | tail -70
```

```
18:from params import ALPHA as alpha
40:sig_thresh = stats.binom.ppf(1 - alpha, 20, 0.5) / 20
47:    alpha=0.2,
58:ignore_keywords = (
104:              not any([kw in label.lower() for kw in ignore_keywords])]
123:        scores[comp].pop(name)
124:        clusters[comp].pop(name)"""
128:    [kw not in lut_r[i].lower() for kw in ignore_keywords])]
132:norm = Normalize(vmin=sig_thresh, vmax=1)
141:              not any([kw in label.lower() for kw in ignore_keywords])]
143:                             if scores[comp][name] > sig_thresh and
147:              if label_score > sig_thresh]
148:    label_scores = [label_score for label_score in label_scores if label_score > sig_thresh]
154:            brain_kwargs, subjects_dir=fs_subjects_dir, alpha=0.2))
156:            aseg='wmparc', labels=labels, colors=acc_colors, alpha=1, smooth=0.9
168:        brain_kwargs, hemi='rh', subjects_dir=fs_subjects_dir, alpha=0.2))
174:                    if 'rh' in label or 'Right' in label], alpha=1, smooth=0.9
183:        brain_kwargs, hemi='lh', subjects_dir=fs_subjects_dir, alpha=0.2))
189:                    if 'lh' in label or 'Left' in label], alpha=1, smooth=0.9
197:        brain_kwargs, subjects_dir=fs_subjects_dir, alpha=0.0))
[... 438 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/numrepo; sed -n 1,75p 04_hga_brain_plot.py; git log -S"repeat control" --format='%h %ad %s' --date=short | cat; git log --all -S'"baseline", "cue"' --format='%h %ad' --date=short | cat; for c in $(git log --since=2023-09-01 --until=2023-11-22 --format=%h); do echo "== $c"; git show $c:8_PCA_SVM_classifier.py 2>/dev/null | grep -n -i "repeat control\|\[..., ::-1\]\|:-1\]\|reference(raw\|stats.binom"; done | head -80
python3 -c "
from math import comb
for n in (40,80,160,200):
  c=0
  for k in range(n+1):
    c+=comb(n,k)/2**n
    if c>=.99: print(n,k,k/n); break"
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
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/numrepo; sed -n 420,560p <(grep -v '^\s*$' tasks/numbers/index.html | cut -c1-140); git show 025af16^:8_PCA_SVM_classifier.py | sed -n 150,240p; sed -n 60,130p 06_a_priori_analysis.py; cd ~/work/encore-registry/encore-registry; grep -l "openneuro" claims/*.yaml | head; ls claims | wc -l; head -60 claims/alasfour-2024.yaml
```

```
return trial_types[trial_ind] == 'dots' & numbers[trial_ind] > 5 ? 
          2 * stimulus_duration : stimulus_duration;
      }
      return response_trials[trial_ind] ? null : stimulus_duration;
    } else {
      return feedback_duration;
    }
  }
  function get_choices() {
    return response_trials[trial_ind] && trial_correct == null ?
      ['ArrowLeft', 'ArrowRight', 'p'] : ['p'];
  }
  function get_font() {
    return trial_types[trial_ind] == 'roman' ?
             'Times New Roman, serif' : 'Helvetica, sans-serif';
  }
  function unpause() {
    return new Promise((resolve) => {
      document.addEventListener('keydown', key_handler);
      function key_handler(event) {
[... 354 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/rockhill-2024.yaml <<'EOF'
# Claims for Rockhill et al. (2024), PLOS ONE, "Investigating the Triple Code Model in numerical
# cognition using stereotactic electroencephalography", on OpenNeuro ds005415.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC11614211), in
# paper/10.1371-journal.pone.0313155.txt: abstract, Introduction, Methods, Results, legends of
# Figures 1 to 9, Table 1, Discussion. The one supporting file (s001.docx) is the response to
# reviewers, with small copies of earlier figures; it was read for method details only and no
# claim comes from it. No PDF was supplied, so the published figures were not seen. What only
# they show (the names and accuracies of the best contacts, the per-region colours) is not known
# here, and every claim rests on the text and the legends.
#
# Code read. github.com/alexrockhill/numbers, commit ccbf7103c0feff096f03bf6c2566906398e47948
# (2024-08-19), which the Methods link for the task. It holds the jsPsych task (tasks/numbers) and
# also the analysis: params.py, utils.py (loading, rejection, spectrograms), 02_find_ch_pos.py
# (contact labels), 08_PCA_SVM_classifier.py (classification), 09_plot_classifier.py (Figure 3
# counts, region maps, feature maps, best contacts). The history before the commit cf10e1d
# ("publication version") was read where the final code and the text disagree.
#
# Data the paper used. 13 adults with refractory epilepsy (S72, S73, S78, S79, S80, S82, S83, S84,
# S85, S86, S90, S91, S92; 5 female, 8 male, 20 to 69 years, all right-handed) with sEEG. One
# passive number task per patient. Each trial is a fixation cross (500 to 1500 ms), a number from
# one to nine for 1000 ms, and an inter-trial period of 1500 to 3500 ms; 200 number trials, 40 per
# modality, catch trials on 10% of trials. Formats are Arabic numeral, dots, spoken number and
# beeps. 200 trials at 40 per modality makes five modalities; the code's fifth is "written" (number
# words), which the paper does not report. The task code gives beeps the numbers 1 to 5 only.
# Measured variables are the sEEG, photodiode-synchronised event times, trial type, number and
# catch-trial flag, contact positions, and each patient's FreeSurfer reconstruction. The text gives
# two totals of contacts, 2,482 analysed (Methods, Participants) and 2,567 (Results, SVM classifier
# accuracy). The archive's title and description name the same task and formats.
#
# Outside data. None is needed beyond FreeSurfer's label table. Contact labels come from each
# patient's own reconstruction.
#
# Method, cited by the criteria as M1 to M11. Where the Methods and the code differ, the Methods
# are the main result and the code is a named variant (docs/protocol.md, Reader, step 2).
# M1 Contacts. sEEG channels with a position, without those marked bad, resampled to 1000 Hz
#    (utils.load_raw), average reference (Methods, Pre-processing; code 08).
# M2 Trials. Trials with a corrupted photodiode event are excluded (Methods, Behavioral task).
#    Trials whose peak-to-peak amplitude at any contact exceeds the autoreject global threshold are
#    rejected (Methods, Pre-processing, whose sentence lacks its verb). The code settles the rest
#    (utils.reject_epochs): epochs of -2.5 to 2 s around fixation onset, linearly detrended; a
#    channel that alone exceeds the threshold on more than a quarter of the epochs is marked bad and
#    the threshold estimated again. Catch trials are left out (code 08, "~df.response_trial"; the
#    text does not say).
# M3 Spectrograms. Morlet wavelets, 1 to 250 Hz, with the voltage filtered 0.1 to 40 Hz added as one
#    more row (Methods, Electrode localization). From the code: 50 frequencies (1 to 10 Hz in steps
#    of 1, then 40 log-spaced from 11 to 250 Hz), MNE's default of 7 cycles, power, and each trial
#    and row normalised by subtracting its median and dividing by its standard deviation over -2.5
#    to 2 s around fixation onset.
# M4 Stimulus window. -1 to 1 s around the stimulus (Methods, Classification). Time zero is stimulus
#    onset for Arabic and dots. For spoken and beeps it is the end of the sound (Results,
#    Classification of auditory representation formats, paragraph 1, "the end of the audio
#    presentation at 0 s"; the code moves the event "Cue" by the sound's duration and keeps the
#    onset as "Cue Start", with the durations listed in 00_ieeg_preprocessing.py). Variants: the
#    final code's window of -0.25 to 0.75 s, and onset as time zero for the auditory formats.
# M5 Inter-trial window. "Inter-trial interval spectrograms of the same duration" (Methods,
#    Classification). OPEN: how 2 s are obtained. Readings: (a) -0.51 to -0.01 s before fixation
#    onset, mirrored in time and repeated to 2 s; the Figure 2B legend's 1990 ms after the last
#    trial fits this start (1000 + 1500 - 510 ms), the code uses this period, and utils.compute_psd
#    repeats it four times in this way; (b) the unrepeated 2 s that end 0.01 s before fixation
#    onset. The paper best supports (a). The code's variant mirrors the period once, for its 1 s
#    window.
# M6 Classifier. Six-fold cross-validation; PCA fitted on the training spectrograms; the first 50
#    components into a linear SVM (Methods, Classification). From the code: shuffled KFold,
#    whitened components by randomized SVD, scikit-learn's SVC with its default C; a contact's
#    accuracy is the mean over folds. Variant: the final code's 20 components. The seed is a
#    standard choice (the code uses 33).
# M7 Significance. Accuracy above the 99th percentile of a binomial with p = 0.5 and as many
#    observations as presentations of a modality (Methods, Classification; Results, SVM classifier
#    accuracy). That is 40, so accuracy > 27/40 = 0.675, as in code 09 (0.05/5) and as the 0.68 at
#    the foot of the colour scales of Figures 4 to 8.
# M8 Regions. A contact's label is from the patient's own FreeSurfer reconstruction, Desikan-
#    Killiany (Methods, Electrode localization). The code uses wmparc, which has those cortical
#    parcels and the white matter under each, and takes the label with the largest distance-weighted
#    voxel count within 3 mm; it drops unknown, ventricle, cerebellum, brain stem and other labels
#    in its ignore_keywords. A parcel's value is the mean accuracy over its significant contacts;
#    parcels with none have no value (code 09). OPEN: how an area of several parcels is valued.
#    Readings: (a) each wmparc label by itself, as the maps are drawn, where an area has a property
#    when at least one of its labels has it; (b) the mean over all significant contacts in the area,
#    cortical and white matter labels pooled, against every other parcel pooled in the same way.
#    OPEN: what "highest" and "robust" mean, as the paper gives no test between regions. "Highest"
#    is taken as ranking first, and "robust" as having a value above the median value of all
#    regions; the ranks and contact counts are reported.
#    Lobes (not listed in the paper; the standard FreeSurfer grouping, except where noted): frontal is
#    superiorfrontal, rostral and caudal middlefrontal, the three pars, lateral and medial
#    orbitofrontal, precentral, paracentral and frontalpole; parietal is superiorparietal,
#    inferiorparietal, supramarginal and precuneus (without postcentral, as Results on Arabic
#    numerals say "posterior to the postcentral gyrus"); temporal is superior, middle and inferior
#    temporal, bankssts, fusiform, transversetemporal, entorhinal, temporalpole, parahippocampal.
# M9 All formats together. OPEN: what is mapped in Figure 4. Readings: (a) each contact's lowest
#    accuracy over the four formats (code 09, "min"; Figure 4 legend, "significant for all number
#    representation formats"); (b) its accuracy when all number trials are classified together
#    (code 08, "all"; the figure's title, "all number trials"). The code includes the unreported
#    written format in both; the four reported formats are the main result and the code's five are
#    a variant.
# M10 Best contacts. The three contacts with the highest accuracy (code 09). Where accuracies tie, any
#    choice among the tied contacts counts, and the tie is reported.
# M11 Feature images. SVM coefficients times principal components, summed (Figure 2C legend), from
#    the last fold, which is the one code 08 stores. OPEN: which points count as significant.
#    The Methods name a one-sample cluster permutation test on the coefficient matrices with a
#    threshold at 99% of a t-distribution, but not what the samples are. Readings: (a) points
#    where the image exceeds 0.025 in absolute value (code 09, feature maps); (b) points in the
#    clusters of the code's permutation test between stimulus and inter-trial spectrograms (code
#    08, 1024 permutations; the red contours of code 09), at alpha 0.01 as in the Methods; (c) the
#    Methods' test with the six folds' images as samples, noting that six samples allow only 64
#    sign flips. An increase is a positive image value and a decrease a negative one. The paper
#    gives no band limits except gamma above 30 Hz (abstract). Standard limits are used: theta 4-8,
#    alpha 8-13, beta 13-30 (low beta 13-20), gamma above 30; high-frequency broadband 70-150 Hz,
#    as in code 04_hga_brain_plot.py.
# A band is said to "increase" ("decrease") in a contact when more than half of its significant points
# are positive (negative) in the stated window, a rule the paper does not give.
# Unless a criterion says otherwise, every reading named OPEN above is run where it applies; the
# outcome is the one they all give, and where they differ the best supported reading is adopted
# as an assumption (docs/protocol.md, Reader, step 3).
schema_version: 2
paper: doi:10.1371/journal.pone.0313155
claims:
- id: fig3-significant-contact-counts
  statement: Stimulus and inter-trial spectrograms were classified significantly above chance
    (alpha 0.01) at 360 contacts for Arabic numerals, 781 for beeps, 962 for spoken numbers and
    342 for dots, out of 2,567 contacts.
  source: Results, SVM classifier accuracy, paragraph 1; Figure 3
  quote: For our four representation formats, 360, 781, 962, and 342 contacts had significant
    classification values during Arabic, beeps, spoken, and dots, respectively, out of 2,567 total
    contacts
  expected:
  - quantity: contacts significant for Arabic numerals
    value: 360
    tolerance: 36
    unit: contacts
  - quantity: contacts significant for beeps
    value: 781
    tolerance: 78.1
    unit: contacts
  - quantity: contacts significant for spoken numbers
    value: 962
    tolerance: 96.2
    unit: contacts
  - quantity: contacts significant for dots
    value: 342
    tolerance: 34.2
    unit: contacts
  - quantity: total contacts classified
    value: 2567
    tolerance: 256.7
    unit: contacts
  criterion: Accuracies by M1 to M6, counted as significant by M7, per format. The text gives two
    totals (2,567 here, 2,482 in Methods, Participants), so the counts can be read (a) as counts,
    each within 10%, or (b) as fractions of the contacts classified, each within 10% of 14.0%
    (Arabic), 30.4% (beeps), 37.5% (spoken) and 13.3% (dots), the printed counts over 2,567.
    Reproduced when all four formats match under one of these; partially reproduced when two or
    three match, or when none need match but both auditory formats have more significant contacts
    than both visual formats; not reproduced otherwise. The two readings of M5 are both run. The
    code's window and 20 components (M4, M6) are shown as variants.
- id: fig3-accuracy-above-chance
  statement: For every number format, the distribution of classification accuracy across contacts
    differs from chance (it lies above 0.5).
  source: Figure 3 legend
  quote: One sample t-tests comparing the difference between the test distribution and chance resulted
    in p<0.001 for all comparisons.
  statistics:
  - test: one sample t-test of contact accuracies against chance, each format
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig3-significant-contact-counts
  criterion: For each of the four formats, a one-sample t-test of all contacts' accuracies (M1 to M6)
    against 0.5, as in code 09. Reproduced when p < 0.001 with a mean above 0.5 for all four;
    partially reproduced for two or three; not reproduced otherwise. The legend does not state the
    direction; "above" is read from the red significant contacts lying above the threshold.
- id: results-all-four-formats-74
  statement: 74 contacts were significant for all four number formats.
  source: Results, SVM classifier accuracy, paragraph 1
  quote: There were 74 contacts that were significant for all four representation types.
  expected:
    quantity: contacts significant for all four formats
    value: 74
    tolerance: 7.4
    unit: contacts
  depends_on:
  - fig3-significant-contact-counts
  criterion: The number of contacts whose accuracy passes M7 in each of Arabic, dots, spoken and beeps.
    Read (a) as a count, 74 within 10%, or (b) as a fraction of the contacts classified, 2.9%
    (74 of 2,567) within 10%, because the text gives two totals. Reproduced when one matches. The
    count that also requires the written format, as the code's list of formats does, is a variant.
- id: fig4a-left-parietal-lingual-highest
  statement: For all number formats against the inter-trial interval, left parietal regions and the
    left lingual cortex had the highest classification accuracy.
  source: Results, All number formats vs. Inter-trial period, paragraph 1; Figure 4A
  quote: The SVM classification demonstrated that left parietal regions and left lingual cortex had the
    highest classification accuracy
  depends_on:
  - fig3-significant-contact-counts
  criterion: Region values by M8 on the accuracies of M9, both readings of each. Reproduced when the left
    lingual cortex and a left parietal region (or, in M8 reading b, the left parietal lobe) take
    the first two ranks; partially reproduced when both are above the median value of all regions;
    not reproduced otherwise.
- id: fig4a-parietal-bilateral-left-inferior
  statement: Across number formats, both parietal lobes were engaged, with robust engagement of the left
    inferior parietal cortex.
  source: Discussion, Brain regions encoding number processing, paragraph 2; Figure 4A
  quote: we found evidence of bilateral parietal lobe engagement and robust engagement of the left
    inferior parietal cortex
  depends_on:
  - fig3-significant-contact-counts
  criterion: On the accuracies of M9 (both readings), with M7 and M8. Engagement of a lobe is read as at
    least one significant contact in it. Reproduced when the left and the right parietal lobe each
    have one and the left inferiorparietal parcel has a value above the median of all regions;
    partially reproduced when only one of the two parts holds. The abstract's stronger wording
    ("the highest classification accuracy was observed in the bilateral parietal lobes") is
    reported through the ranks of both lobes.
- id: fig4b-top-three-contacts
  statement: The three contacts with the highest classification value across all number stimuli were in
    the left lingual cortex, the right fusiform gyrus and the superior frontal cortex, in that
    order.
  source: Results, All number formats vs. Inter-trial period, paragraph 1; Figure 4B
  quote: The three contacts with the highest classification value across all number stimuli are presented
    on Fig 4B . The first was in the left lingual cortex. The second was in right fusiform gyrus.
    The third was in the superior frontal cortex.
  depends_on:
  - fig3-significant-contact-counts
  criterion: Best contacts by M10 on the accuracies of M9, labelled by M8 (cortical or white matter label
    of the parcel). The paper gives no hemisphere for the third. The claim holds if either reading
    of M9 matches, as the text does not say which accuracy ranks the contacts. Reproduced when the
    three labels match in order; partially reproduced when at least two of the three areas are
    among the three contacts; not reproduced otherwise.
- id: fig4-frontoparietotemporal-network
  statement: Contacts significant for all the number formats were distributed in a
    fronto-parietal-temporal network that matches the Triple Code Model.
  source: Results, All number formats vs. Inter-trial period, paragraph 1; Figure 4
  quote: The contacts found to be significant for Arabic, dots, spoken, and beeps number representation
    formats were observed to be distributed in a fronto-parietal-temporal network that closely
    matches the TCM.
  depends_on:
  - results-all-four-formats-74
  criterion: The contacts significant (M7) in all four formats, assigned to lobes by M8. The paper gives
    no measure of the match. Reproduced when the frontal, parietal and temporal lobes each hold at
    least one of them and together hold more than half; partially reproduced when only one of these
    holds. The share expected from all classified contacts is reported beside it, as the implants
    favour some lobes. The sentence can also be read as contacts significant for any one format;
    that reading is run too.
- id: fig5a-beeps-temporal-parietal
  statement: For beeps, the superior temporal cortex of both hemispheres and the right inferior parietal
    cortex had robust classification values.
  source: Results, Classification of auditory representation formats, paragraph 1; Figure 5A
  quote: SVM classification of beep spectrograms showed that bilateral superior temporal and right
    inferior parietal cortex had robust classification values
  depends_on:
  - fig3-significant-contact-counts
  criterion: Region values by M8 on the beeps accuracies. Reproduced when left superiortemporal, right
    superiortemporal and right inferiorparietal all have values above the median of all regions;
    partially reproduced when two do; not reproduced otherwise.
- id: fig5a-6a-left-putamen-best-subcortical
  statement: For both auditory formats, the left putamen had the best classification value of all
    subcortical structures.
  source: Discussion, Brain regions encoding number processing, paragraph 4; Figures 5A and 6A
  quote: for auditory number representation formats, the left putamen had the best classification value of
    all subcortical structures
  depends_on:
  - fig3-significant-contact-counts
  criterion: Region values by M8, separately for beeps and spoken numbers, over the subcortical labels of
    code 09 (those that start neither with "ctx-" nor with "wm-", after its ignore_keywords).
    Reproduced when Left-Putamen ranks first in both formats; partially reproduced in one; not
    reproduced in neither. The number of significant contacts in each structure, and the right
    putamen's value, are reported.
- id: fig6a-putamen-similar-to-superior-temporal
  statement: For spoken numbers, the left putamen's classification value was similar to that of the
    superior temporal cortices.
  source: Results, Classification of auditory representation formats, paragraph 2; Figure 6A
  quote: Within the subcortex, the left putamen demonstrated a robust classification value similar to
    that of the superior temporal cortices
  depends_on:
  - fig3-significant-contact-counts
  criterion: Region values by M8 on the spoken accuracies. The paper gives no test or margin for
    "similar"; the registry's 10% is used. Reproduced when the Left-Putamen value is within 10% of
    the values of both the left and the right superiortemporal parcels; partially reproduced when
    within 10% of one; not reproduced otherwise. All values lie between 0.675 and 1 by
    construction, so the values themselves are reported.
- id: fig5b-beeps-top-three-contacts
  statement: Of the three contacts with the highest accuracy for beeps, two were in the right superior
    temporal gyrus and the third in the left superior temporal gyrus.
  source: Results, Classification of auditory representation formats, paragraph 1; Figure 5B
  quote: Of the three contacts with the highest classification accuracy, two were in the right superior
    temporal gyrus while the third was in the left superior temporal gyrus
  depends_on:
  - fig3-significant-contact-counts
  criterion: Best contacts by M10 on the beeps accuracies, labelled by M8. Reproduced when two are in
    right and one in left superiortemporal; partially reproduced when at least two of the three are
    in superiortemporal of either hemisphere; not reproduced otherwise. Counting
    transversetemporal (Heschl's gyrus, a parcel of its own in this atlas) as superior temporal is
    shown as a variant.
- id: fig5b-beeps-spectral-features
  statement: In the best contacts for beeps, increases in gamma and in theta to low beta power were used
    for the classification, mostly before the end of the sound.
  source: Results, Classification of auditory representation formats, paragraph 1; Figure 5B
  quote: Gamma and theta to low beta increases were used for classifying beeps in the two right superior
    temporal gyrus contacts. These changes were also present and used for classification in the left
    superior temporal gyrus contact, and both had similar timing with most activity occurring
    before the end of the audio presentation at 0 s.
  depends_on:
  - fig5b-beeps-top-three-contacts
  criterion: Images and significant points by M11 for the three best beeps contacts found here, with time
    zero at the end of the sound (M4). Per contact, (i) gamma (above 30 Hz) and (ii) theta to low
    beta (4 to 20 Hz) each have significant points, more than half of them positive, and (iii) more
    than half of the positive points of the two bands lie before 0 s. Reproduced when all three
    parts hold in all three contacts; partially reproduced when they hold in one or two contacts,
    or when (i) and (ii) hold in all three without (iii); not reproduced otherwise.
- id: fig6a-spoken-superior-temporal-best
  statement: For spoken numbers, the superior temporal cortices of both hemispheres had the best
    classification value.
  source: Results, Classification of auditory representation formats, paragraph 2; Figure 6A
  quote: spoken number trials demonstrated the best classification value in the bilateral superior
    temporal cortices
  depends_on:
  - fig3-significant-contact-counts
  criterion: Region values by M8 on the spoken accuracies, among cortical regions, as the next sentence
    of the text treats the subcortex apart. Reproduced when left and right superiortemporal take
    the first two ranks; partially reproduced when both are above the median of all regions; not
    reproduced otherwise. Joining transversetemporal to superiortemporal is shown as a variant.
- id: fig6b-spoken-top-three-contacts
  statement: The three contacts with the highest accuracy for spoken numbers were in the left superior
    temporal cortex.
  source: Results, Classification of auditory representation formats, paragraph 2; Figure 6B
  quote: The three contacts of highest accuracy were found in left superior temporal cortex
  depends_on:
  - fig3-significant-contact-counts
  criterion: Best contacts by M10 on the spoken accuracies, labelled by M8. Reproduced when all three are
    in left superiortemporal; partially reproduced when two are; not reproduced otherwise. Counting
    transversetemporal as superior temporal is shown as a variant.
- id: fig6b-spoken-spectral-features
  statement: In superior temporal contacts, spoken numbers were classified by increases in
    high-frequency broadband power and by sustained decreases in theta and alpha.
  source: Results, Classification of auditory representation formats, paragraph 2; Figure 6B
  quote: High-frequency broadband increases were used to classify spoken number trials within superior
    temporal cortices. Additionally, sustained theta and alpha decreases were observed to be
    important for classification within both superior temporal cortex contacts.
  depends_on:
  - fig6b-spoken-top-three-contacts
  criterion: Images and significant points by M11 for the best spoken contacts found here that lie in
    superior temporal cortex. The text speaks of three contacts and then of "both", so the readings
    are (a) all of them and (b) at least two of them. Per contact, (i) high-frequency broadband
    points are mostly positive and (ii) theta and alpha points are each mostly negative.
    "Sustained" has no definition in the paper; the time span of the decreases is reported.
    Reproduced when (i) and (ii) hold under one reading; partially reproduced when only (i) or only
    (ii) does; not reproduced otherwise.
- id: fig7a-arabic-regions
  statement: For Arabic numerals, the frontal lobes, the left parietal lobe behind the postcentral gyrus
    and the inferior temporal gyrus of both hemispheres had robust classification values.
  source: Results, Classification of visual representation formats, paragraph 1; Figure 7A
  quote: the frontal lobes, left parietal lobe posterior to the postcentral gyrus and bilateral inferior
    temporal gyrus had robust classification value
  depends_on:
  - fig3-significant-contact-counts
  criterion: Region values by M8 on the Arabic accuracies, for five areas (left frontal lobe, right
    frontal lobe, left parietal lobe, left and right inferiortemporal). Reproduced when all five
    are above the median value of all regions; partially reproduced when three or four are; not
    reproduced otherwise.
- id: fig7b-arabic-top-three-contacts
  statement: The three contacts with the highest accuracy for Arabic numerals were in the
    temporal-occipital junction, the middle temporal cortex and the superior parietal lobule.
  source: Results, Classification of visual representation formats, paragraph 1; Figure 7B
  quote: The three contacts of highest classification accuracy were localized in the temporal-occipital
    junction, middle temporal cortex, and the superior parietal lobule
  depends_on:
  - fig3-significant-contact-counts
  criterion: Best contacts by M10 on the Arabic accuracies, labelled by M8. Middle temporal is
    middletemporal and the superior parietal lobule is superiorparietal, in either hemisphere, as
    the paper names none. The temporal-occipital junction is no parcel of the atlas and the paper
    does not define it. Readings are (a) lateraloccipital, or (b) any parcel at that border
    (lateraloccipital, bankssts, fusiform, inferiortemporal, inferiorparietal). The claim holds if
    either matches. Reproduced when the three contacts cover the three areas, in any order;
    partially reproduced when they cover two; not reproduced otherwise.
- id: fig7b-arabic-spectral-features
  statement: In the best contacts for Arabic numerals, decreases and increases in alpha and increases in
    high-frequency broadband activity were most important for the classification.
  source: Results, Classification of visual representation formats, paragraph 1; Figure 7B
  quote: Decreases and increases in alpha and increases in high-frequency broadband activity were most
    important for classifying Arabic numerals for the contacts located in these areas.
  depends_on:
  - fig7b-arabic-top-three-contacts
  criterion: Images and significant points by M11 for the three best Arabic contacts found here, pooled
    over the three. The text does not say which contact shows which change. Reproduced when alpha
    has both positive and negative significant points and high-frequency broadband points are mostly
    positive; partially reproduced when only one of the two holds; not reproduced otherwise. "Most
    important" is reported as the share of significant points in each band, as the paper gives no
    measure for it.
- id: fig8a-dots-left-parietal-best
  statement: For dots, the left parietal cortex had the best classification value, although it had fewer
    contacts than other regions.
  source: Results, Classification of visual representation formats, paragraph 2; Figure 8A
  quote: Despite having fewer contacts than other regions, the left parietal cortex had the best
    classification value when the SVM classified dot number stimuli spectrograms compared to
    inter-trial interval spectrograms
  depends_on:
  - fig3-significant-contact-counts
  criterion: Region values by M8 on the dots accuracies. Reproduced when a left parietal region (or, in
    M8 reading b, the left parietal lobe) ranks first; partially reproduced when it does not but is
    above the median of all regions; not reproduced otherwise. As a second form of reading b, the
    left parietal lobe is compared with the other lobes of both hemispheres. The number of
    contacts per lobe is reported for the remark on fewer contacts, and does not decide the
    outcome.
- id: fig8a-dots-frontal-robust
  statement: For dots, the frontal lobes of both hemispheres also had robust classification values.
  source: Results, Classification of visual representation formats, paragraph 2; Figure 8A
  quote: The bilateral frontal lobe had robust classification value as well.
  depends_on:
  - fig3-significant-contact-counts
  criterion: Region values by M8 on the dots accuracies. Reproduced when the left and the right frontal
    lobe are both above the median value of all regions; partially reproduced when one is; not
    reproduced otherwise. The Discussion names the left frontal lobe only, so both values are
    reported.
- id: fig8a-dots-right-parietal-lower
  statement: For dots, contacts in the right parietal cortex had lower classification accuracy than those
    in the left.
  source: Discussion, Brain regions encoding number processing, paragraph 3; Figure 8A
  quote: with the notable difference that the right parietal sEEG channels had lower classification
    accuracy
  depends_on:
  - fig3-significant-contact-counts
  criterion: Mean dots accuracy of right against left parietal contacts (lobes by M8). The paper reports
    no test. Readings are (a) the mean over significant contacts, as the maps show, and (b) the
    mean over all parietal contacts, as "channels" allows. Reproduced when the right mean is lower
    under both; when they differ, (a) is adopted as an assumption. Contact and patient counts per
    side are reported.
- id: fig8b-dots-top-three-contacts
  statement: The three contacts with the highest accuracy for dots were in and around the superior
    parietal lobules of both hemispheres.
  source: Results, Classification of visual representation formats, paragraph 2; Figure 8B
  quote: The three contacts with the highest classification accuracies were in and around bilateral
    superior parietal lobule
  depends_on:
  - fig3-significant-contact-counts
  criterion: Best contacts by M10 on the dots accuracies, labelled by M8. "In and around" is not defined;
    it is read as superiorparietal or a parcel that borders it (inferiorparietal, supramarginal,
    precuneus, postcentral, lateraloccipital, cuneus). Reproduced when all three are there, at
    least one is in superiorparietal, and both hemispheres occur; partially reproduced when at
    least two are there; not reproduced otherwise.
- id: fig8b-dots-spectral-features
  statement: In the best contacts for dots, decreases in alpha and beta and increases in high-frequency
    broadband activity were important for the classification.
  source: Results, Classification of visual representation formats, paragraph 2; Figure 8B
  quote: Alpha and beta decreases and high-frequency broadband increases were important for classifying
    dot trials.
  depends_on:
  - fig8b-dots-top-three-contacts
  criterion: Images and significant points by M11 for the three best dots contacts found here, pooled over
    the three. Reproduced when alpha points and beta points are each mostly negative and
    high-frequency broadband points mostly positive; partially reproduced when two of the three
    bands behave so; not reproduced otherwise. The result per contact is reported.
- id: fig9-theta-to-beta-well-represented
  statement: Across all four number formats, significant time-frequency clusters were well represented in
    the theta to beta range.
  source: Results, Spectral features with high classification value for number stimuli, paragraph 1;
    Figure 9, top row
  quote: Across all number representation formats, significant clusters within the theta to beta frequency
    ranges were well represented.
  depends_on:
  - fig3-significant-contact-counts
  criterion: Per format, over its significant contacts, the number of contacts in which each
    time-frequency point is significant (M11), divided by the map's largest value as in code 09.
    "Well represented" has no threshold in the paper; it is read as a mean map value over 4 to 30 Hz
    above the mean over all other frequencies. Reproduced when this holds in all four formats;
    partially reproduced in two or three; not reproduced otherwise.
- id: fig9-auditory-high-frequency-increases
  statement: Spoken numbers and beeps showed significant high-frequency broadband clusters, with more
    power during the stimulus than in the inter-trial interval, less robustly than the lower
    frequencies.
  source: Results, Spectral features with high classification value for number stimuli, paragraph 1;
    Figure 9, top and middle rows
  quote: To a less robust degree, spoken number and beeps demonstrated a number of significant
    high-frequency broadband clusters as well. ... For beeps and spoken number formats, there were
    significant high-frequency broadband clusters with increased power during the experimental
    condition compared to the inter-trial intervals.
  depends_on:
  - fig9-theta-to-beta-well-represented
  criterion: From the maps of fig9-theta-to-beta-well-represented, and the share of positive points among
    the significant ones (code 09, middle row), for spoken and beeps. Reproduced when, in both,
    significant 70 to 150 Hz points exist, more than half are positive, and the mean map value there
    is below that of 4 to 30 Hz; partially reproduced when the increase holds in both without the
    lower map value, or all parts hold in one format; not reproduced otherwise. The same values for
    Arabic and dots are reported.
- id: fig9-theta-beta-direction
  statement: Theta and beta clusters generally increased in power for every format except spoken numbers,
    where beta first increased and then decreased.
  source: Results, Spectral features with high classification value for number stimuli, paragraph 1;
    Figure 9, middle row
  quote: The theta and beta clusters generally increased in power for all representation formats with the
    exception of spoken number, where beta clusters demonstrated an initial increase before a
    decrease.
  depends_on:
  - fig9-theta-to-beta-well-represented
  criterion: The share of positive points among the significant ones (code 09, middle row), averaged over
    theta and over beta. (i) For Arabic, dots and beeps, both are above 0.5 over the whole window.
    (ii) For spoken numbers, theta is above 0.5, and the beta share, averaged over frequencies at
    each time, is above 0.5 first and below 0.5 later. The paper gives no time for the change, so
    any single main change of sign in the window counts, tested as a mean above 0.5 before and below
    0.5 after some time that leaves at least 0.25 s on each side (a choice made here). Reproduced
    when both parts hold; partially reproduced when one does; not reproduced otherwise.
- id: fig9-high-frequency-highest-accuracy
  statement: Increases in high-frequency broadband power had the highest classification accuracy, with
    alpha and beta less closely associated with high accuracy.
  source: Results, Spectral features with high classification value for number stimuli, paragraph 1;
    Figure 9, bottom row
  quote: Increases in high-frequency broadband power had the highest classification accuracy. Alpha and
    beta were less closely associated with high-accuracy classifications
  depends_on:
  - fig9-theta-to-beta-well-represented
  criterion: At each time-frequency point, the mean accuracy of the significant contacts for which the
    point is significant (code 09, bottom row). The band value is its mean over the band's points;
    for high-frequency broadband only points that are mostly positive are used. The text does not say
    whether this is meant per format. Readings are (a) the mean over the four formats and (b) each
    format. Reproduced when high-frequency broadband is above theta, alpha and beta under both;
    partially reproduced when only (a) holds, or when it holds in at least two formats; not
    reproduced otherwise.
- id: fig9-below-30hz-above-chance
  statement: Frequencies below 30 Hz (theta, alpha and beta) had greater than chance classification value
    for number stimuli.
  source: Conclusion, paragraph 1; Figure 9, bottom row
  quote: Analyses of spectral feature maps revealed that theta, alpha and beta frequency bands held
    greater than chance classification value
  depends_on:
  - fig9-theta-to-beta-well-represented
  criterion: From the accuracy maps of fig9-high-frequency-highest-accuracy, chance being the threshold of
    M7 (0.675), the lower end of code 09's colour scale. Reproduced when theta, alpha and beta each
    have significant points with a mean accuracy above it in all four formats; partially reproduced
    when this holds for two of the bands in all formats, or for all bands in two or three formats;
    not reproduced otherwise. The maps hold only contacts already above the threshold, so the test
    turns on whether these bands have significant points at all, and this is to be said with the
    outcome. The paper runs no classifier on these bands alone.
EOF
pip list 2>/dev/null | grep -i -E "yaml|jsonschema"; python tools/claims_check.py claims/rockhill-2024.yaml paper/10.1371-journal.pone.0313155.txt; grep -n -i "rather\|—" claims/rockhill-2024.yaml; git status --short; python3 -c "
for a in (360,781,962,342,74): print(a/2567)"; ls entries | grep -i 005415
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/rockhill-2024.yaml';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("""partially reproduced when two or
    three match, or when none need match but both auditory formats have more significant contacts
    than both visual formats; not""","""partially reproduced when two or
    three match, or when fewer match but each auditory format has more significant contacts than
    each visual format; not""")
r("""channel that alone exceeds the threshold on more than a quarter of the epochs is marked bad and
#    the threshold estimated again.""","""channel that exceeds the threshold on more epochs than a quarter of those kept is marked bad,
#    and the threshold is estimated again.""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/rockhill-2024.yaml paper/10.1371-journal.pone.0313155.txt; grep -c "criterion:" claims/rockhill-2024.yaml; grep -c "expected:" claims/rockhill-2024.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/rockhill-2024.yaml` with 28 claims. The quote checker reports 0 problems.

**Text and code read**
- **Paper:** the version of record from PubMed Central (PMC11614211), including the Methods, legends and Discussion.
- **Supplement:** its one file is the response to reviewers. I used it for method details only, and no claim comes from it.
- **Code:** `github.com/alexrockhill/numbers` at commit `ccbf710`. The paper links it for the task, but it also holds the analysis scripts.

**Counts**
- All 28 claims have a quote and a criterion.
- One claim has statistics: the t-tests against chance, p < 0.001.
- Two claims have expected numbers: the significant contacts per format, and the 74 contacts significant for all four formats.

**Methods and code disagree**

The Methods are the main result and the code is a variant.

| Detail | Methods | Final code |
|---|---|---|
| Stimulus window | -1 to 1 s | -0.25 to 0.75 s |
| PCA components | 50 | 20 |

**Details the paper leaves open, with the readings named**
- **2 s inter-trial window:** either the 0.5 s before fixation, mirrored and repeated (best supported), or an unrepeated 2 s.
- **Totals (2,567 or 2,482 contacts):** match on counts or on fractions.
- **"All formats" accuracy:** each contact's lowest accuracy over the four formats, or all trials classified together.
- **Region values:** each atlas label by itself, or a whole area pooled.
- **Significant time-frequency points:** the code's 0.025 image threshold, the code's cluster test, or the Methods' one-sample test. The Methods do not say what that test's samples are.
- **Single claims:** the temporal-occipital junction, "both" superior temporal contacts, right against left parietal, whether high-frequency accuracy is meant per format, and which contacts form the fronto-parietal-temporal network.

**Rules I had to set**

The paper defines none of these, so the second reader should check them:
- "Highest" means ranked first, or the first two ranks when two areas are named. "Robust" means above the median region.
- "Similar" means within 10%.
- "In and around" the superior parietal lobule means that parcel or one bordering it.
- Lobe groupings and frequency band limits are standard ones. High-frequency broadband is 70 to 150 Hz, from the code.
- An "increase" means more than half of the significant points are positive.
- "Well represented" and the timing of the spoken beta change also have rules set in their criteria.

**Missing from the paper as supplied**
- There was no PDF, so I did not see the published figures. The names and accuracies of the best contacts, and the region colours, are not in the claims.
- The paper reports no tests between regions or frequency bands.
- It describes 200 trials at 40 per modality but reports four formats. The code has a fifth, written number words, which the paper does not mention.

## End of run

30 turns, 4 minutes, $2.05 at API prices, result: success.
