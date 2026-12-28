# anderson-2025 · claims-check · run 51724141497

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt claims/anderson-2025.yaml; grep -n -i "reader" docs/protocol.md; for f in paper/*.txt; do python tools/claims_check.py claims/anderson-2025.yaml $f; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/anderson-2025.yaml",
 "allow_large": true
}
```

```
1	# Claims for "Sensorimotor integration enhances temperature stimulus processing" (2025), PLOS
2	# Computational Biology, doi:10.1371/journal.pcbi.1013134, tested on DANDI:000888, 000889, 000485
3	# and 000486.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
5	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
6	#
7	# Text read. The version of record, paper/10.1371-journal.pcbi.1013134.txt (PubMed Central
8	# PMC12151342, JATS XML flattened), with main text, figure legends, Methods and the legends of S1 and
9	# S2 Figs. Its supplement section, and the PDF under paper/, hold a reviewer's report, which is not
10	# used. The flattened text drops the equations and the Data Availability statement, so both were read
11	# in the JATS XML of the same article (Europe PMC). Figures 1 to 4 and S1 and S2 Figs were opened at
12	# the publisher; a value read from a figure by eye is marked as such.
13	#
14	# Seen of the datasets: titles, descriptions, version identifiers and, in the same archive listing,
15	# the asset counts (52, 52, 37 and 36). No file name, file or data was opened.
16	#
17	# Datasets, from the Data Availability statement. Main Plaid experiments 000888, main Replay
18	# experiments 000889, Plaid hyperparameter set 000485, Replay hyperparameter set 000486. The analysis
19	# code reads the lab's raw files and not the NWB files; the raw files are at Zenodo
20	# doi:10.5281/zenodo.13930780 (Plaid) and doi:10.5281/zenodo.13935291 (Replay). The stimulus and
[... 705 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "allow_large": true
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

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1013134.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; grep -l "^checks" claims/*.yaml | head -3; grep -A25 "^checks" claims/adams-2017.yaml; cat papers/datasets/anderson-2025.yaml; mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone -q https://github.com/haesemeyer/plaid_pub && cd plaid_pub && git log -1 --format=%H && ls -la && wc -l *.py; which pdftotext pdftoppm
```

```
Exit code 1
total 220
drwxr-xr-x  2 runner runner   4096 Dec 25 04:38 .
drwxr-xr-x 20 runner runner   4096 Dec 25 04:39 ..
-rw-r--r--  1 runner runner 147464 Dec 25 04:38 10.1371-journal.pcbi.1013134.supp.pdf
-rw-r--r--  1 runner runner  64183 Dec 25 04:38 10.1371-journal.pcbi.1013134.txt
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
checks:
- date: 2026-12-03
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
  - Header, standard choices. Folds were fixed as formed without shuffling, called unable to change the outcome; fold assignment can change it, and Pre-processing paragraph 2 says the data were separated randomly. Folds and split are now drawn at random with the stated seeds.
[... 64 more lines not kept]
```

**Agent**

Code available at the same commit. Reading it.

**Agent calls Bash**

```bash
cd $TMPDIR/code/plaid_pub; cat loading.py processing.py overview_plots.py
```

```
<persisted-output>
Output too large (36.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/eaf30859-5202-46f0-9abc-2ecc81fa61f0/tool-results/byfb750or.txt

Preview (first 2KB):
"""
Utility functions to load relevant experimental data recursively from a root folder
"""

import h5py
import numpy as np
from typing import List, Tuple
from os import path
import os
import pandas as pd


def find_all_exp_paths(root_f: str) -> List[str]:
    """
    Recursively searches for experiments, identified by the presence of .info files
    :param root_f: The folder from which to start the current search
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/plaid_pub; cat utility.py
```

```
"""
Module with helper functions
"""

import numpy as np
import pandas as pd
import h5py
import tensorflow as tf
from typing import Union, Optional, Tuple, Any, List
import model_defs
from dataclasses import dataclass
from sklearn.metrics import roc_auc_score
from scipy.stats import kstest, norm


@dataclass
class InputDataStandard:
    """Class for consistent standardization of input data"""
    stimulus_mean: float
    stimulus_std: float
[... 551 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/plaid_pub; cat fit_models.py model_defs.py trainers.py analysis.py
```

```
"""
Script to analyze difference between Plaid and Replay experiments
"""

import argparse
from typing import Any, List, Tuple, Optional
import os
from os import path
import numpy as np
import pandas as pd
import trainers
import loading
import processing
import multiprocessing as mp
import h5py
from datetime import datetime
import utility


class CheckArgs(argparse.Action):
[... 670 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/plaid_pub; cat rf_analysis.py hyper_param.py epoch_test.py
```

```
"""
Module to analyze receptive fields of fit models
"""

import pandas as pd
import utility as uti
import model_defs as mdf
import h5py
import argparse
from analysis import CheckArgs, boot_plot
import matplotlib as mpl
import numpy as np
from typing import Tuple, Dict, Optional, List
import matplotlib.pyplot as pl
import seaborn as sns
from os import path
import os
import loading
from processing import predict_temperature
from scipy.stats import wilcoxon, ranksums
[... 462 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/plaid_pub; cat save_virtres_input_data.py virtres_analysis.py README.md
```

```
"""
Script to analyze difference between Plaid and Replay experiments
"""

import argparse
from typing import Any, List, Tuple, Optional
import os
from os import path
import numpy as np
import pandas as pd
import trainers
import loading
import processing
import multiprocessing as mp
import h5py
from datetime import datetime
import utility
from fit_models import CheckArgs, load_all


[... 445 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sS -m 60 -o paper.xml https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12151342/fullTextXML; ls -la paper.xml; for i in g001 g002 g003 g004 s001 s002; do case $i in g*) u="https://journals.plos.org/ploscompbiol/article/figure/image?size=large&id=10.1371/journal.pcbi.1013134.$i";; *) u="https://journals.plos.org/ploscompbiol/article/file?type=supplementary&id=10.1371/journal.pcbi.1013134.$i";; esac; curl -sSL -m 60 -o $i.img "$u"; file $i.img; done; python3 -c "import PIL; print('pil')"
```

Result: the fetched text is not kept.

**Agent**

Next I'll read the rest of the code, the equations, and the figures.

**Agent calls Bash**

```bash
cd $TMPDIR/code/plaid_pub; tail -n +55 loading.py; cat processing.py
```

```
def load_exp_data_by_info(info_file_path: str) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """
    Loads and combines all relevant experimental data from .track and _MPB.h5_converted.hdf5 files
    :param info_file_path: Full path to the experiments info file
    :return:
        [0]: Pandas dataframe of per-frame fish information
        [1]: Pandas dataframe of per-frame full tail angle information
    """
    if_path, if_file = path.split(info_file_path)
    base_name = if_file[:if_file.find(".info")]
    track_file = path.join(if_path, f"{base_name}.track")
    mpb_file = path.join(if_path, f"{base_name}_MPB.h5_converted.hdf5")
    track_data = np.genfromtxt(track_file, delimiter="\t")
    indices = track_data[:, 0]
    original_frame = load_at_index(indices, np.arange(indices.size))
    laser_power = load_at_index(indices, track_data[:, -1])
    trial_number = load_at_index(indices, track_data[:, -2])
    exp_phase = load_at_index(indices, track_data[:, -3])
    # consider first 5 minutes (5*60*250 frames) of plaid/replay phase as burn-in
    ix_stim_phase = np.where(exp_phase == 9)[0]
[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/plaid_pub; sed -n 1,230p overview_plots.py
```

```
import argparse
import os
from os import path
import numpy as np
import seaborn as sns
import matplotlib.pyplot as pl
import loading
import matplotlib as mpl
import utility
from fit_models import CheckArgs, load_all
import pandas as pd
from typing import Dict, Tuple, List
from multiprocessing import Pool


def add_fish_data(b_dict: Dict, paradigm: str, bout: pd.DataFrame, rest_norm: bool) -> None:
    """
    Adds the data from one experiment to the analysis dictionary
    :param b_dict: The overall analysis dictionary
    :param paradigm: The name of the paradigm this experiment belongs to
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/plaid_pub; sed -n 230,407p overview_plots.py
```

```
#   when starting at a random timepoint t, assuming that p(left)=p(right)=0.5 would be
    #   P(N_maintain) = p(left)^N * p(right) + p(right)^N * p(left) = 2 * 0.5^(N+1) = 0.5^N | N>=1
    #   P(M_alternate) = p(left)*p(right)*p(left)*... + p(right)*p(left)*p(right)*... = 0.5^M + 0.5^M = 0.5^(M-1) | M>=2
    #   Note the apparent glitch here: The probabilities of all maintain and all alternate streaks sum up to 1 each
    #   even though they should be exclusive (impossible to maintain and alternate at the same time)
    #   This is perhaps explained by "maintain" containing the 1-streak which is alternating and "alternate" not looking
    #   ahead post the end of the streak, i.e. the last element of an M-alternate streak could be the start of any
    #   length N maintain streak. Specifically, if requiring N>=2 maintain would sum up to 0.5 and likewise for
    #   alternate if requiring the next element (M+1) to still be an alternation
    #   Just considering P(N_maintain) [by symmetrie the same argument can be made for alternation], the overall
    #   probability to maintain turn direction, if it is a homogeneous process, is 1-P(1). This can be used to calculate
    #   expected frequencies of turn streaks, calling P(1_maintain) 1-q:
    #   P(N) = (1-q)*q^(N-1) | N>=1
    #   Importantly, if the process is inhomogeneous the real frequencies  won't line up with the expectation
    #   since (P(N|q1) + P(N|q2))/2 != P(N|(q1+q2)/2) except for N=1
    #   This means for each experiment, we can compute q

    def compute_distr_stats(name: str) -> None:
        all_p = [b[name][b["Experiment phase"] == 9] for b in all_plaid_bouts]
        all_r = [b[name][b["Experiment phase"] == 9] for b in all_repl_bouts]
[... 159 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for i in 1 2 3 4; do mv g00$i.img g00$i.png; done; which convert ffmpeg tiffinfo uv; (python3 -m venv v && v/bin/pip -q install pillow && v/bin/python -I -c "
from PIL import Image
for i in ('s001','s002'):
    im=Image.open(i+'.img').convert('RGB'); print(im.size); im.save(i+'.png')
") 2>&1 | tail -5
python3 - <<'E'
import re
s=open('paper.xml').read()
for m in re.findall(r'<disp-formula.*?</disp-formula>',s,re.S): print(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',m))[:600]); print('--')
for k in ('zenodo','DANDI','dandi','github'):
    for m in re.finditer(k,s): print(k, re.sub(r'<[^>]+>',' ',s[max(0,m.start()-250):m.start()+150]).replace('\n',' ')); print()
E
```

**Agent calls Bash**

```bash
cd $TMPDIR; for r in 13930780 13935291 13935648; do curl -sS -m 40 https://zenodo.org/api/records/$r | python3 -c "
import json,sys,re
d=json.load(sys.stdin); m=d['metadata']; print(m['title'],m.get('version'),re.sub('<[^>]+>','',m.get('description',''))[:900]); print([(f['key'],f['size']) for f in d['files']][:8])"; done; for d in 000485 000486 000888 000889; do curl -sS -m 40 https://api.dandiarchive.org/api/dandisets/$d/ | python3 -c "
import json,sys
d=json.load(sys.stdin); v=d.get('most_recent_published_version') or d['draft_version']; print(d['identifier'],v['version'],v['name'],v['asset_count'])"; done
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv

[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
(2296, 1711)
(2114, 822)
 (1) P m W = 750 mW ( 0.5 sin ( 2 π x / 15 ) + 0.5 sin ( 2 π y / 15 ) ) + 1250 mW 
--
 (2) Δ l p ( t ) = k → T s → ( t ) 
--
 (3) l p ¯ = log ( p ¯ 1 − p ¯ ) 
--
 (4) p b o u t ( t ) = 1 e − 1 l p ( t ) − l p ¯ + 1 − p ¯ 
--
 (5) b f H z ( t ) = p b o u t ( t ) 25 s − 1 
--
zenodo does not load the NWB files deposited at DANDI but instead loads the raw experimental data files created by our setup. These are deposited at: Plaid Experiments  https://doi.org/10.5281/zenodo.13930780 . Replay Experiments <ext-link xmlns:xlink="http://www.w3.org/1

zenodo ads the raw experimental data files created by our setup. These are deposited at: Plaid Experiments  https://doi.org/10.5281/zenodo.13930780 . Replay Experiments <ext-link xmlns:xlink="http://www.w3.org/1999/xlink" xlink:href="https://doi.org/10.5281/zenodo.1393529

[... 77 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/g001.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/g003.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/g004.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s001.png"
}
```

Result: no output.

## Prompt

[Image: original 2296x1711, displayed at 2000x1490. Multiply coordinates by 1.15 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s002.png"
}
```

Result: no output.

**Message**

[Image: original 2114x822, displayed at 2000x778. Multiply coordinates by 1.06 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/g002.png"
}
```

Result: no output.

**Agent**

The figure readings hold up. I'll check the two weight references, then make the corrections.

**Agent calls Bash**

```bash
cd 
python3 - <<'E'
import re,os
s=open(os.environ.get('TMPDIR','/tmp/claude-1001')+'/paper.xml').read()
refs=re.findall(r'<ref id=.*?</ref>',s,re.S)
for i in (18,28,29,30): print(i+1, re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',refs[i]))[:350])
p='claims/anderson-2025.yaml'; t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
r("""# experiments 000889, Plaid hyperparameter set 000485, Replay hyperparameter set 000486. The analysis
""","""# experiments 000889, Plaid hyperparameter set 000485, Replay hyperparameter set 000486. It cites version
# 0.241014.2127 of each of the four. The analysis
""")
r("""#   same windows. The interbout interval is a bout's start minus the end of the previous kept bout.
""","""#   same windows. The code's window after the end holds 4 frames, not 5; the Methods are followed. The
#   interbout interval is a bout's start minus the end of the previous bout of 20 to 75 frames, taken in
#   the code before bouts with missing kinematics are dropped.
""")
r("""#   The control rotates bout starts""","""#   How edge bouts (E) leave the network data is open, as the code has no such step. They are taken out of
#   the bout list the code builds its inputs and outputs from, so their frames count as frames without a
#   bout; removing those frames instead is the other reading, and no exclusion the code's variant.
#   The naive networks are the Plaid networks before training, and the control is fit on Plaid data only
#   (fit_models.py).
#   The control rotates bout starts""")
r("""1 s is the main reading, as the published receptive fields are
#   25 points long, and 10 s the variant.""","""1 s is the main reading, as the Results state it, Figure 3A
#   draws it and fit_models.py sets it, and 10 s the variant. The 25 points of the published fields do not
#   settle it, as rf_analysis.py keeps only the last 25 points of a field of any length.""")
r("""    measure is the fraction of stimulus-phase interbout intervals (shared methods P, B, E) below 1 s. The
    paper does not say how it is normalized. The readings are (a) all intervals pooled over the fish of a
    condition; (b) the mean over fish of each fish's fraction; (c) as b, among intervals of 0 to 3 s
    only, as the code's histograms are normalized. Reproduced when the fraction is lower in Replay under
    all three, partially reproduced when under one or two, not reproduced when under none. A bootstrap
    interval over fish of the difference is reported and does not decide the outcome.
""","""    measure is the fraction of stimulus-phase interbout intervals (shared methods P, B, E) below 1 s. The
    text does not say how it is normalized, and the code of the panel does (overview_plots.py). Each
    fish's histogram is normalized over intervals of 0 to 3 s and the histograms are averaged over fish,
    so the measure is the mean over fish of each fish's fraction below 1 s among its intervals of 0 to
    3 s. Reproduced when it is lower in Replay, not reproduced otherwise. Two variants are shown and do
    not decide the outcome, the fraction among all intervals averaged over fish, and the fraction with all
    intervals pooled over the fish of a condition. A bootstrap interval over fish of the difference is
    reported and does not decide the outcome either.
""")
r("""The paper gives no measure of closeness to the identity line. The readings""","""The text cites S1D Fig only for the increased predictability in Plaid;
    the closer match is read from the panel, whose legend says that overlap with the identity line would
    be perfect prediction. The paper gives no measure of closeness to that line. The readings""")
r("""    stimulus phase in 5 Hz bins (Methods and save_virtres_input_data.py) go""","""    stimulus phase (shared methods P, T, B and E) in 5 Hz bins, displacement and turn angle in the bin of
    the bout's start and 0 in bins without one (Methods and save_virtres_input_data.py), go""")
r("""    displacements at 5 Hz) at 1, 5""","""    displacements at 5 Hz, without each experiment's first 49 time points, as in the code, which aligns
    them with the neurons' responses) at 1, 5""")
t=t.rstrip('\n')+"""
checks:
- date: 2026-12-25
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, Datasets. Added the version the paper cites for all four Dandisets, 0.241014.2127 (Data Availability statement), which the author needs to choose the version to pin.
  - Header B. The interbout interval was said to run from the previous kept bout; processing.py computes it after the length filter and before bouts with missing kinematics are dropped. Also named the code's 4-frame window after the bout end, where the Methods say five.
  - Header N, history length. The reason given for 1 s (published fields of 25 points) does not hold, as rf_analysis.py crops any field to its last 25 points. Replaced by the Results text, Figure 3A and fit_models.py; the choice of 1 s stands.
  - Header N, edge bouts. How excluded bouts leave the network data was not named as open; the two readings and the code's variant are now given.
  - Header N, naive and control networks. Added that both are made from Plaid data only (fit_models.py).
  - fig2a-short-ibi-replay. The normalization was called open with three readings, but overview_plots.py fixes it for Figure 2A (per-fish histograms over 0 to 3 s, averaged over fish). That measure now decides, and the other two are variants.
  - figs1d-calibration. The criterion now says that the closer match in Plaid is read from the panel, as the text cites S1D Fig only for increased predictability.
  - fig4-pca-variance. Added the shared methods for phases, temperature, bouts and edge, and the value of bins without a bout (save_virtres_input_data.py), which were not given.
  - fig4d-inputs-need-10s. Added that the inputs drop each experiment's first 49 time points (virtres_analysis.py).
  - Open. History length (1 s or 10 s) and training epochs (100 in S1C Fig, 10 in fit_models.py) conflict within the paper and its code; only the authors can say which made the published fits. Fifty fits at 100 epochs may also be costly for an attempt.
  - Open. The 4 mm edge exclusion of the Methods is in none of the code read, so the published numbers may have been made without it.
  - Open. S1B and S1C Figs disagree on the AUC at a penalty of 1e-5 and 10 epochs (about 0.688 and 0.674); the paper does not explain it.
  - Open. The paper gives no measure or test for figs1a-autocorrelation, figs1b-weight-decay, figs1c-epochs, figs1d-calibration, fig3c-larger-magnitude (whole field), the sharpness in fig3d-refractory-transition and the match in fig4d-inputs-need-10s; the margins and measures there are this file's own, and each criterion says so or names the readings.
"""
open(p,'w').write(t)
E
python tools/claims_check.py claims/anderson-2025.yaml paper/10.1371-journal.pcbi.1013134.txt; git status --short; git diff --stat; grep -nP '\x{2014}|\brather\b' claims/anderson-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/anderson-2025.yaml: 28 claims, 28 quotes, 17 statistical values, 0 problems`

**The file is ready for an attempt** (`ready: true`). I checked it against the full text, the article XML (equations and Data Availability), Figures 1 to 4, S1 and S2 Figs, and the paper's code at the cited commit. I did not open any dataset data. The statements, quotes, statistics and expected values match the paper. Every main finding has a claim, and every claim comes from this paper.

**Changes to the header (shared methods)**
- **Datasets:** added the version the paper cites for all four Dandisets, 0.241014.2127.
- **Bouts (B):** corrected how the interbout interval is computed. It uses the length filter only, before bouts with missing kinematics are dropped. I also noted that the code averages 4 frames after a bout, where the Methods say 5.
- **Networks (N):**
  - The reason given for a 1 s history was wrong, because the code crops every receptive field to its last 25 points. The choice of 1 s stands, on the Results, Figure 3A and the code.
  - How edge bouts leave the network data is now named as open, with its readings.
  - The naive and control networks are now described as made from Plaid data only.

**Changes by claim**
- **`fig2a-short-ibi-replay`:** the code fixes the normalization that the file called open. That measure now decides the outcome, and the other two are variants.
- **`figs1d-calibration`:** now says the closer match in Plaid is read from the panel. The text cites S1D Fig only for increased predictability.
- **`fig4-pca-variance`:** added the missing phase, temperature, bout and edge rules, and how bins without a bout are filled.
- **`fig4d-inputs-need-10s`:** added that the inputs drop each experiment's first 49 time points.

**Still open (recorded under `checks`)**
- **Published fits:** the paper and its code conflict on history length (1 s or 10 s) and training epochs (100 or 10). Only the authors can say which were used, and 50 fits at 100 epochs may be costly to run.
- **Edge exclusion:** the 4 mm rule in the Methods is in none of the code, so the published numbers may have been made without it.
- **S1B and S1C Figs:** they give different AUCs for what should be the same settings (about 0.688 and 0.674), with no explanation.
- **Findings without a measure in the paper:** several criteria use measures or margins set in this file, and each says so or names its readings. They cover S1A to S1D Figs, the overall receptive field magnitude, the sharpness of the refractory transition, and the 10 s match in Figure 4D.

Only `claims/anderson-2025.yaml` was edited, and nothing was committed or pushed.

## End of run

26 turns, 3 minutes, $1.68 at API prices, result: success.
