# anderson-2025 · claims · run 51719969941

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools datasets* | head -80; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims tools | head -90; wc paper/*.txt; grep -n "^#" docs/protocol.md; awk '/^## .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md; ls  grep -rl "00048[56]\|00088[89]" --include=* . 2>/dev/null | grep -v '^./.git/' | head -20
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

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
[... 333 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24001 paper/*.txt | head -c 22000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +46001 paper/*.txt; ls -la paper; cat papers/datasets/anderson-2025.yaml papers/match/00048[56].yaml papers/match/00088[89].yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

The text has the main text, Methods and supplementary legends. Next I need the archive descriptions, the paper's code link, and the supplementary figures.

**Agent calls Bash**

```bash
grep -n -i "github\|zenodo\|dandi" paper/*.txt | head; for d in 000485 000486 000888 000889; do curl -sS -m 60 "https://api.dandiarchive.org/api/dandisets/$d/versions/" | head -c 1500; echo; v=$(curl -s -m 60 "https://api.dandiarchive.org/api/dandisets/$d/versions/" | python3 -c "import json,sys;r=json.load(sys.stdin)['results'];print(r[-1]['version'])"); curl -sS -m 60 "https://api.dandiarchive.org/api/dandisets/$d/versions/$v/" | python3 -c "import json,sys;d=json.load(sys.stdin);print(d.get('version'),d.get('name'),'|',d.get('description'),[ (r.get('url'),r.get('identifier'),r.get('relation')) for r in d.get('relatedResource',[])])"; done
```

**Agent calls Bash**

```bash
cd "$TMPDIR" && curl -sSL -m 90 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12151342/fullTextXML" -o p.xml; ls -la p.xml; grep -o -i '.\{200\}\(github\|zenodo\|dandiarchive\).\{200\}' p.xml | head -20; echo; curl -sSL -m 60 "https://api.github.com/users/haesemeyer/repos?per_page=100" | grep '"full_name"'; curl -sSL -m 60 "https://api.github.com/orgs/haesemeyerlab/repos?per_page=100" | grep '"full_name"'
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd "$TMPDIR" && python3 -I - p.xml <<'E'
import re,sys
t=open(sys.argv[1]).read()
i=t.find('jcostabile/tracking')
s=t[i-2500:i+3500]
print(re.sub(r'<[^>]+>','',s))
for m in re.finditer(r'<disp-formula.*?</disp-formula>',t,re.S): print(re.sub(r'<[^>]+>',' ',m.group())[:600]); print('--')
E
mkdir -p code && cd code && timeout 100 git clone -q --depth 5 https://github.com/haesemeyer/plaid_pub && cd plaid_pub && git log --format='%H %ad' -5 && wc -l *.py *.md; ls; cat README.md
```

```
>A) Stimulus autocorrelation across the 52 Plaid experiments (Replay received same stimulus). Shaded region indicates bootstrap standard error across the 52 experiments. B) Classifier performance as area under the ROC curve when fitting the CNN models with different l2 penalties (weight decay). 10−5 was chosen as the final penalty. Each dot is a separate fit, N = 5 fits. C) Same as B) but for differing amounts of training epochs. 100 training epochs were chosen as the final number. D) QQ-Plot of the true proportion of swim-bouts within experimental frames binned based on the model-predicted probability. Overlap with the identity line (dashed) would indicate perfect prediction. Shaded areas are bootstrap standard error across 50 separate fits.(TIF)S2 FigExtended paradigm and network optimization data.A) Blue dots: For each time point the p-value obtained from a ranksum test comparing the temperature receptive field values of the Plaid and Replay condition (N = 100 model fits). The black lines show p &lt; 0.05; p &lt; 0.01; p &lt; 0.001 significance level after correcting for multiple comparison across 25 time points. B) Blue dots: For each time point the p-value obtained from a ranksum test comparing the bout history receptive field values of the Plaid and Replay condition (N = 100 model fits). The black lines show &lt; 0.05; p &lt; 0.01; p &lt; 0.001 significance level after correcting for multiple comparison across 25 time points.(TIF)AcknowledgmentsWe thank Danica Matovic and Bradley Cutler for valuable comments on the manuscript.Data AvailabilityAll code used in this study is available in the following repositories: Tail tracking of freely swimming fish: https://bitbucket.org/jcostabile/tracking. Live tracking and laser control setup “Zebratrack”: https://github.com/haesemeyer/ZebraTrack. Data analysis: https://github.com/haesemeyer/plaid_pub. Raw experimental data has been deposited to DANDI in NWB format: Plaid Experiments https://doi.org/10.48324/dandi.000888/
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR" && for g in g001 g002 g003 g004; do :; done; for s in s001 s002 s003; do curl -sSL -m 50 "https://journals.plos.org/ploscompbiol/article/file?type=supplementary&id=10.1371/journal.pcbi.1013134.$s" -o $s.tif & done; for g in g001 g002 g003 g004; do curl -sSL -m 50 "https://journals.plos.org/ploscompbiol/article/figure/image?size=large&id=10.1371/journal.pcbi.1013134.$g" -o $g.png & done; wait; file *.tif *.png
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd "$TMPDIR/code/plaid_pub" && cat overview_plots.py processing.py loading.py
```

```
<persisted-output>
Output too large (36.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d6b40c10-50c9-4a61-b644-e91d96639c9a/tool-results/butno99ai.txt

Preview (first 2KB):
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
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/plaid_pub" && cat fit_models.py rf_analysis.py model_defs.py trainers.py
```

```
<persisted-output>
Output too large (36.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d6b40c10-50c9-4a61-b644-e91d96639c9a/tool-results/bu8lqz3ht.txt

Preview (first 2KB):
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
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/plaid_pub" && cat utility.py; cat hyper_param.py epoch_test.py
```

```
<persisted-output>
Output too large (33.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d6b40c10-50c9-4a61-b644-e91d96639c9a/tool-results/bxenonl8c.txt

Preview (first 2KB):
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
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/plaid_pub" && cat virtres_analysis.py save_virtres_input_data.py; cat analysis.py environment.yml | head -230
```

```
"""
Script to see whether activity in mixed selectivity neurons (that are nonlinear and respond to stimulus as well as
bout starts) can be used to classify experiments into Plaid and Replay categories
"""
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.cluster import SpectralClustering
from sklearn.linear_model import LogisticRegressionCV
from sklearn.metrics import roc_auc_score
import numpy as np
import argparse
import h5py
from typing import List, Tuple
import copy
import random
import re
from os import path
from sys import exit
import os
import matplotlib.pyplot as pl
[... 589 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR"; python3 -c "import PIL" || pip install -q pillow; python3 -I -c "
from PIL import Image
for s in ('s001','s002'):
    im=Image.open(s+'.tif').convert('RGB'); im.thumbnail((1800,1800)); im.save(s+'.png')
"; pwd; ls *.png; mkdir -p x && cd x && unzip -qo ../s003.tif -d d && python3 -I -c "
import re;t=open('d/word/document.xml').read();print(re.sub('<[^>]+>','',t.replace('</w:p>','\n'))[:6000])"
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import PIL
ModuleNotFoundError: No module named 'PIL'
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from PIL import Image
ModuleNotFoundError: No module named 'PIL'
/tmp/claude-1001
g001.png
g002.png
g003.png
g004.png

PCOMPBIOL-D-24-01934Sensorimotor integration enhances temperature stimulus processingPLOS Computational BiologyDear Dr. Haesemeyer,Thank you for submitting your manuscript to PLOS Computational Biology. As with all papers, your manuscript was reviewed by members of the editorial board. Based on our assessment, we have decided that the work does not meet our criteria for publication and will therefore be rejected. 
Your analysis of thermoregulatory behaviour is very interesting. However the computational aspect has already been presented in your previous publication Costabile, J. D., Balakrishnan, K. A., Schwinn, S. &amp;Haesemeyer, M. 2023 (n.b. the bibliography is missing the journal and year references), and thus the current manuscript does not meet the journal's criteria for novelty.
We thank the academic editor for finding our analysis “very interesting.” However, we have difficulty understanding the reason for the rejection. It is correct that the method we apply in this paper has been published by us in a previous paper. However, “the computational aspect” we focus on in this manuscript is novel. Specifically, we apply the technique we developed to new behavioral data in order to compare computational strategies larval zebrafish use to thermoregulate across two conditions: One in which the animal receives thermosensory feedback during movements and the other where it passively experiences the same stimulus. This allows us to address a novel question: Do animals adjust how they process temperature stimuli based on sensorimotor feedback.
The referenced ELife paper introduces the technique and in it we identified neurons that have a mixed e
[... 8 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d6b40c10-50c9-4a61-b644-e91d96639c9a/tool-results/butno99ai.txt"
}
```

```
1	import argparse
2	import os
3	from os import path
4	import numpy as np
5	import seaborn as sns
6	import matplotlib.pyplot as pl
7	import loading
8	import matplotlib as mpl
9	import utility
10	from fit_models import CheckArgs, load_all
11	import pandas as pd
12	from typing import Dict, Tuple, List
13	from multiprocessing import Pool
14	
15	
16	def add_fish_data(b_dict: Dict, paradigm: str, bout: pd.DataFrame, rest_norm: bool) -> None:
17	    """
18	    Adds the data from one experiment to the analysis dictionary
19	    :param b_dict: The overall analysis dictionary
20	    :param paradigm: The name of the paradigm this experiment belongs to
[... 724 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d6b40c10-50c9-4a61-b644-e91d96639c9a/tool-results/bu8lqz3ht.txt"
}
```

```
1	"""
2	Script to analyze difference between Plaid and Replay experiments
3	"""
4	
5	import argparse
6	from typing import Any, List, Tuple, Optional
7	import os
8	from os import path
9	import numpy as np
10	import pandas as pd
11	import trainers
12	import loading
13	import processing
14	import multiprocessing as mp
15	import h5py
16	from datetime import datetime
17	import utility
18	
19	
20	class CheckArgs(argparse.Action):
[... 836 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d6b40c10-50c9-4a61-b644-e91d96639c9a/tool-results/bxenonl8c.txt"
}
```

```
1	"""
2	Module with helper functions
3	"""
4	
5	import numpy as np
6	import pandas as pd
7	import h5py
8	import tensorflow as tf
9	from typing import Union, Optional, Tuple, Any, List
10	import model_defs
11	from dataclasses import dataclass
12	from sklearn.metrics import roc_auc_score
13	from scipy.stats import kstest, norm
14	
15	
16	@dataclass
17	class InputDataStandard:
18	    """Class for consistent standardization of input data"""
19	    stimulus_mean: float
20	    stimulus_std: float
[... 734 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR"; which convert magick tiffcp ffmpeg; python3 -m venv v && timeout 100 v/bin/pip install -q pillow; v/bin/python -c "
from PIL import Image
for s in ('s001','s002'):
    im=Image.open(s+'.tif').convert('RGB'); im.thumbnail((1800,1800)); im.save(s+'.png')
"; ls *.png
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
g001.png
g002.png
g003.png
g004.png
s001.png
s002.png
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd "$TMPDIR"; pwd; mkdir -p "$OLDPWD/x" 2>/dev/null; ls -la *.png; sed -n 1,140p code/plaid_pub/convert_MPB.py; cat code/plaid_pub/plot_funs.py | head -5
```

```
/tmp/claude-1001
-rw-r--r-- 1 runner runner 1259491 Dec 25 04:07 g001.png
-rw-r--r-- 1 runner runner  360327 Dec 25 04:07 g002.png
-rw-r--r-- 1 runner runner  604189 Dec 25 04:07 g003.png
-rw-r--r-- 1 runner runner  800388 Dec 25 04:07 g004.png
-rw-r--r-- 1 runner runner  369895 Dec 25 04:08 s001.png
-rw-r--r-- 1 runner runner  293873 Dec 25 04:08 s002.png
import h5py
import numpy as np
import argparse
from typing import Any, List
from os import path
import os
import pandas as pd


class CheckArgs(argparse.Action):
    """
    Check our command line arguments for validity
    """
[... 127 more lines not kept]
```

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
 "file_path": "/tmp/claude-1001/g002.png"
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

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s002.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd "$TMPDIR/code/plaid_pub" && timeout 60 git fetch -q --unshallow; git log --oneline | head -40; git log --oneline -S"edge" | cat; git log --oneline -S"num_epochs" -- fit_models.py | cat; git log --oneline -S"history = " -- fit_models.py | cat; git log -p -S"arena" --oneline -- '*.py' | grep '^[+-]' | grep -i "arena\|edge\|radius" | head
cd .. ; timeout 60 git clone -q --depth 1 https://github.com/haesemeyer/mine_pub; cd mine_pub && git log -1 --format=%H; grep -rli "plaid" . --include=* | grep -v '^./.git/' | head; ls
cd "$TMPDIR"; python3 -I - p.xml <<'E'
import re,sys
t=open(sys.argv[1]).read()
for i in (19,22,23,26,29,30,31):
    m=re.search(r'<ref id="[^"]*0*%d">.*?</ref>'%i,t,re.S)
    if m: print(i,re.sub(r'<[^>]+>',' ',m.group())[:500])
E
```

```
fatal: --unshallow on a complete repository does not make sense
5622720 Code updates for paper revisions
4ff790a Added LICENSE and README.md
bfc83d1 Initial release for BioRxiv v1
bfc83d1 Initial release for BioRxiv v1
bfc83d1 Initial release for BioRxiv v1
+    # for both experiment types plot temperature according to arena position
48c8789739121d84295a833e01ffc6326b7a6cdb
AnatomyClustering.py
LICENSE
README.md
cnn_fit_test.py
cnn_nonlin_test.py
cnn_sta_test.py
environment_utf8.yml
example_train_trajectory.py
experiment.py
mine.py
mine_edf.py
model.py
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR"; grep -o 'date-type="[a-z]*"' p.xml | sort | uniq -c; for r in 13935648; do curl -sS -m 40 https://zenodo.org/api/records/$r | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['metadata']['title'],d['metadata'].get('description'),d['metadata'].get('version'))"; done; cd "$OLDPWD"; head -60 claims/costabile-2023.yaml; grep -n "with_inputs" -A3 claims/*.yaml | head -20; which python; python -c "import yaml,jsonschema"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > claims/anderson-2025.yaml <<'E'
# Claims for "Sensorimotor integration enhances temperature stimulus processing" (2025), PLOS
# Computational Biology, doi:10.1371/journal.pcbi.1013134, tested on DANDI:000888, 000889, 000485
# and 000486.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record, paper/10.1371-journal.pcbi.1013134.txt (PubMed Central
# PMC12151342, JATS XML flattened), with main text, figure legends, Methods and the legends of S1 and
# S2 Figs. Its supplement section, and the PDF under paper/, hold a reviewer's report, which is not
# used. The flattened text drops the equations and the Data Availability statement, so both were read
# in the JATS XML of the same article (Europe PMC). Figures 1 to 4 and S1 and S2 Figs were opened at
# the publisher; a value read from a figure by eye is marked as such.
#
# Seen of the datasets: titles, descriptions, version identifiers and, in the same archive listing,
# the asset counts (52, 52, 37 and 36). No file name, file or data was opened.
#
# Datasets, from the Data Availability statement. Main Plaid experiments 000888, main Replay
# experiments 000889, Plaid hyperparameter set 000485, Replay hyperparameter set 000486. The analysis
# code reads the lab's raw files and not the NWB files; the raw files are at Zenodo
# doi:10.5281/zenodo.13930780 (Plaid) and doi:10.5281/zenodo.13935291 (Replay). The stimulus and
# behavior inputs for the neuron models, with the predicted neural responses according to that
# record's description, are at doi:10.5281/zenodo.13935648. The neuron models were fit in Costabile et
# al. 2023 (reference 19); their weights are the paper's references 29 and 30.
#
# Data the paper used. Larval zebrafish (offspring of mitfa +/-; Elavl3-H2B:GCaMP6s incrosses), one
# experiment per fish, 52 Plaid and 52 Replay fish in yoked pairs. Fish swam freely in a circular arena
# 100 mm across and 4 mm deep, imaged at 250 Hz, heated by a 980 nm laser centered on the head. Each
# had 10 min habituation, 20 min baseline at 500 mW, then 20 min of Plaid or Replay. In Plaid the laser
# power followed the position in the arena; each Replay fish got the laser powers of its Plaid partner.
# Variables used: position, heading, tail angle, laser power at sample, temperature, experiment phase.
#
# Code read. github.com/haesemeyer/plaid_pub at commit 5622720eeef34532c281a56894f0ddc2d6a4b685 (cited
# below as "code"): loading.py and processing.py (loading, temperature model, bouts), overview_plots.py
# (Figures 1 and 2, S1A), utility.py, model_defs.py, trainers.py, fit_models.py (networks), analysis.py
# (Figure 3B, S1D), rf_analysis.py (Figure 3C to 3F, S2), hyper_param.py (S1B), epoch_test.py (S1C),
# save_virtres_input_data.py and virtres_analysis.py (Figure 4). The rank sum tests of Figures 1E and
# 3B are in none of its scripts. The tracking code and ZebraTrack were not read.
#
# SHARED METHODS, cited in the criteria by letter.
#
# (P) Phases. Baseline is the 20 min at 500 mW (phase 1 in the code), stimulus is Plaid or Replay
#   (phase 9). The code drops the first 5 min of the stimulus phase as burn-in (loading.py), leaving
#   15 min. The Methods do not mention this, so the code is followed; the full 20 min is a variant.
#
# (T) Temperature is predicted from laser power and not measured. processing.py, per frame at 250 Hz,
#   T(t) = (1 - 0.0165) T(t-1) + (1/250) 8.8 P(t), P in W, plus 24 C, after filling missing laser
#   values (utility.mean_fill_nan). A temperature trace stored with the data can stand in for it when it
#   is this prediction.
#
# (B) Bouts. Methods, Swim bout identification, and processing.py. Vigor is the SD of the tail angle in
#   a sliding window of 10 frames (code, the tail tip angle, window ending at the frame); a bout starts
#   when vigor crosses 0.1 radians and ends when it falls below. The code also keeps only bouts of 20 to
#   75 frames (80 to 300 ms) and drops bouts with missing kinematics; the Methods do not mention it, so
#   the code is followed. Positions are smoothed with a Gaussian of 7 frames SD and converted at 8
#   pixels per mm; heading jumps above 1 radian are repaired over up to 10 frames (code).
#   Displacement is the distance between the mean position in the 5 frames before the start and the 5
#   frames after the end; turn angle is the signed smallest difference of the average headings in the
#   same windows. The interbout interval is a bout's start minus the end of the previous kept bout.
#
# (E) Edge exclusion. The Methods limit the analysis to bouts at least 4 mm from the arena's edge; the
#   code read has no such step. The Methods are the main result and the code (no exclusion) is the
#   variant. The Methods leave three details open. Where the edge is, read as the circle 100 mm across
#   centered on the middle of the range of tracked positions. Which position counts, read as (a) the
#   bout's start or (b) both its start and its end. Whether interbout intervals are computed (a) before
#   edge bouts are dropped, so that intervals are between consecutive swims, or (b) after.
#   An outcome is the one the readings all give.
#
# (K) Bootstrapped KS test. Methods, Statistics, and utility.ks_bootstrap_test_by_fish. The KS
#   statistic between the values of all bouts pooled over the fish of each group; the null from 10,000
#   resamples, each drawing whole fish with replacement from both groups combined, with the original
#   numbers of fish; p is the fraction of null statistics at least as large as the observed one. When
#   none is, the code estimates p from a normal approximation to the null; that p is used then.
#   Baseline is the baseline phase of all 104 fish, Plaid and Replay together (Figure 2 legend and code).
#
# (N) Networks. Methods, Network model and training, with fit_models.py, model_defs.py and utility.py.
#   Data at 25 Hz (temperature averaged and bout starts and ends taken as maximum over 10 frames).
#   Inputs are temperature and bout ends, z-scored with the mean and SD over all Plaid and Replay
#   experiments; the output is whether the frame holds a bout start. One linear convolutional layer of
#   20 units spanning the whole input, without bias, two dense layers of 64 swish units, dropout 0.5
#   after each, one linear output; binary cross-entropy on logits, L2 penalty 1e-5, Adam at 1e-3, batch
#   256. Training frames are the first 80% of each quarter of each experiment's stimulus phase, test
#   frames the rest. Networks are fit on all 52 Plaid or all 52 Replay experiments, 50 times each.
#   The control rotates bout starts against the inputs by a third of the data (Methods, a third of the
#   20 min period; code, a third of the concatenated data; the Methods are followed).
#   Two details conflict within the paper. History length is 1 s in the Results, Figure 3A, 3C and 3D,
#   the 25 time points of S2 Fig and the code (25 frames), and 10 s in the Figure 3A legend and in
#   Methods, Receptive field extraction. 1 s is the main reading, as the published receptive fields are
#   25 points long, and 10 s the variant. Training epochs are 100 in S1C Fig, the number the paper says
#   it chose, and 10 in fit_models.py. 100 is the main reading and 10, the code's, the variant.
#
# (R) Receptive fields. Methods, Receptive field extraction and effects, with rf_analysis.py. For each
#   fitted network the gradient of its output (the log odds of a bout) with respect to its inputs, at
#   the average input over all Plaid and Replay experiments, giving 25 coefficients for temperature and
#   25 for bout history, at -0.96 to 0 s in steps of 0.04 s (the code's time axis). For display they are
#   divided by the input's SD. Plaid and Replay are compared per time point with a rank sum test over
#   the fits (50 and 50, "N = 100 model fits" in S2 Fig), against 0.05/25 (S2 Fig legend and code).
#
# (F) Effect on bout frequency. Equations 2 to 5 of the Methods and rf_analysis.py. The mean temperature
#   receptive field over the 50 fits (Plaid or Replay) is slid along the z-scored 25 Hz stimulus of each
#   of the 52 Plaid experiments; the log odds of the average bout probability per frame are added, the
#   logistic function applied, the average probability subtracted and the result multiplied by 25 per s.
#   The code takes the average probability as the mean of the binned bout ends over all experiments.
#
# Significance. The paper states no alpha for its tests. Its figures mark p < 0.05 as the weakest level
# (S2 Fig), and 0.05 is used throughout. Random seeds are open and cannot be recovered.
schema_version: 2
paper: doi:10.1371/journal.pcbi.1013134
claims:
- id: fig1c-temperature-position
  statement: In the Plaid condition temperature is set by the fish's position in the arena, while in
    the Replay condition the same temperature sequence is unrelated to position.
  source: Results, A paradigm to probe sensorimotor integration; Figure 1B and 1C; Methods,
    Experimental paradigm (Equation 1)
  quote: This difference in the relationship of the stimulus to the location within the arena ... resulted
    in a difference in sensorimotor feedback between the two conditions, while maintaining the sensory
    stimulus itself
  datasets:
  - '000888'
  - '000889'
  criterion: Equation 1 of the Methods gives the Plaid laser power at sample as 750 mW times (0.5
    sin(2 pi x / 15) + 0.5 sin(2 pi y / 15)) plus 1250 mW, with x and y the fish centroid in mm from the
    top left corner. The paper shows the relationship as a map of temperature by position (Figure 1C)
    and gives no measure of it, so one is fixed here. Over the stimulus phase (shared method P, no
    burn-in removed), the median relative difference between the recorded laser power and Equation 1 at
    the recorded position, per fish. Reproduced when the median over fish is at most 10% (the
    registry's default tolerance) in Plaid and above 10% in Replay, and each Replay fish's laser power
    sequence equals that of one Plaid fish, compared on the original camera frames because dropped
    frames differ between partners (comment in overview_plots.py). Partially reproduced when the Plaid
    and Replay parts hold and the sequences of some pairs differ. The position's origin and scale are
    those of the raw tracking (8 pixels per mm in the code). If the stored positions have another
    origin, one offset common to all Plaid fish may be fitted, and is reported. The map of Figure 1C is
    shown for both conditions.
- id: fig1c-temperature-range
  statement: The thermal plaid spans temperatures from about 25 C at its coolest to 28 C at its warmest
    points.
  source: Results, A paradigm to probe sensorimotor integration; Figure 1C
  quote: forming multiple mini-gradients ranging from 28 ∘ C at the warmest point to 25 ∘ C at the
    coolest over a distance of 21 mm
  datasets:
  - '000888'
  expected:
  - quantity: Warmest temperature in the Plaid stimulus phase
    value: 28
    tolerance: 0.3
    unit: degrees C
  - quantity: Coolest temperature in the Plaid stimulus phase
    value: 25
    tolerance: 0.3
    unit: degrees C
  criterion: The tolerance is 10% of the 3 C range, as 10% of the values themselves would be as large as
    the range. Temperature as in shared method T, over the stimulus phase of all Plaid fish. The paper
    does not say how the extremes are taken. The readings are (a) the minimum and maximum over all
    frames; (b) the mean temperatures at the coolest and warmest points of the position map of Figure
    1C; (c) the steady-state temperatures of the heating model at the lowest and highest recorded laser
    power. Reproduced when both values are within tolerance under one reading. The 21 mm is not tested
    as a separate value. It is the diagonal period of Equation 1, whose period along x and y is 15 mm.
- id: fig1e-plaid-bout-vs-random
  statement: In the Plaid condition the temperature changes more during swim bouts (median 0.15 C) than
    during random intervals of the same length (0.08 C).
  source: Results, A paradigm to probe sensorimotor integration; Figure 1E
  quote: the temperature change experienced during swims was higher than during stationary periods in the
    Plaid condition
  datasets:
  - '000888'
  statistics:
  - about: Plaid, within swim bouts against random intervals
    test: Rank Sum test
    statistic: '-7.81'
    p: 0.001
    p_relation: "<"
    n: 52 fish
  expected:
  - quantity: Median over Plaid fish of the average temperature change per swim bout
    value: 0.15
    tolerance: 0.015
    unit: degrees C
  - quantity: Median over Plaid fish of the average temperature change in random intervals
    value: 0.08
    tolerance: 0.008
    unit: degrees C
  criterion: As compute_inbout_deltatemps in the code. For each bout of the stimulus phase (shared methods
    P, T, B, E), the absolute difference between the temperatures at its end and start frames; for the
    random intervals, the same frames applied to the stimulus-phase temperature rotated by a random 250
    to 25,000 frames (1 to 100 s). Both are averaged over a fish's bouts, and the panel's median is over
    the 52 fish. Rank sum test between the 52 bout and 52 random values. Reproduced when bouts are higher
    at p < 0.05 and both medians are within tolerance; partially reproduced when the test holds and a
    median is out of tolerance. The Results call the comparison "comparable time-intervals during
    inter-bout periods" and the legend "random time-intervals of the same length". The legend and code
    are followed; intervals of matched length placed only between bouts are shown as a variant.
- id: fig1e-plaid-vs-replay
  statement: Swim bouts change the temperature more in the Plaid condition (median 0.15 C) than in the
    Replay condition (0.08 C).
  source: Results, A paradigm to probe sensorimotor integration; Figure 1E
  quote: The paradigm led to a median temperature change of 0.15 ∘ C for each swim bout in the Plaid
    condition, while the median temperature change was 0.08 ∘ C in the Replay condition
  datasets:
  - '000888'
  - '000889'
  statistics:
  - about: within swim bouts, Plaid against Replay
    test: Rank Sum test
    statistic: '-7.98'
    p: 0.001
    p_relation: "<"
    n: 52 fish
  expected:
  - quantity: Median over Plaid fish of the average temperature change per swim bout
    value: 0.15
    tolerance: 0.015
    unit: degrees C
  - quantity: Median over Replay fish of the average temperature change per swim bout
    value: 0.08
    tolerance: 0.008
    unit: degrees C
  criterion: Per-fish averages as in fig1e-plaid-bout-vs-random. Rank sum test between the 52 Plaid and 52
    Replay values (Figure 1E legend). Reproduced when Plaid is higher at p < 0.05 and both medians are
    within tolerance; partially reproduced when the test holds and a median is out of tolerance.
- id: fig1e-replay-no-difference
  statement: In the Replay condition the temperature change during swim bouts does not differ from that
    during random intervals of the same length (both about 0.08 C).
  source: Results, A paradigm to probe sensorimotor integration; Figure 1E
  quote: whereas there was no difference during Replay conditions
  datasets:
  - '000889'
  expected:
  - quantity: Median over Replay fish of the average temperature change per swim bout
    value: 0.08
    tolerance: 0.008
    unit: degrees C
  - quantity: Median over Replay fish of the average temperature change in random intervals
    value: 0.08
    tolerance: 0.008
    unit: degrees C
  criterion: A claim of absence for which the paper reports no test. The test it used for the two other
    comparisons of the panel, a rank sum test, is applied to the 52 bout and 52 random values, computed as
    in fig1e-plaid-bout-vs-random. Reproduced when p >= 0.05 and both medians are within tolerance;
    partially reproduced when p >= 0.05 and a median is out of tolerance; not reproduced when p < 0.05.
    The size of the difference is given either way.
- id: fig2a-ibi-plaid-replay
  statement: The distributions of interbout intervals do not differ significantly between the Plaid and
    Replay conditions.
  source: Results, Sensorimotor feedback increases the stimulus influence on behavior, paragraph 1;
    Figure 2A
  quote: the overall distributions were not significantly different
  datasets:
  - '000888'
  - '000889'
  statistics:
  - test: bootstrapped KS test
    statistic: KS = 0.0486
    p: 0.2548
    n: 104 experiments
  criterion: A claim of absence, judged on the paper's test alone (shared method K) on the interbout
    intervals of the stimulus phase (shared methods P, B, E). Reproduced when p >= 0.05 and not reproduced
    when p < 0.05. The KS statistic is reported beside the paper's.
- id: fig2a-short-ibi-replay
  statement: Interbout intervals shorter than 1 s are less frequent in the Replay than in the Plaid
    condition.
  source: Results, Sensorimotor feedback increases the stimulus influence on behavior, paragraphs 1 and 2;
    Figure 2A
  quote: While there was a reduction in interbout intervals less than 1 s in the Replay condition
  datasets:
  - '000888'
  - '000889'
  criterion: The paper reports no test of this difference and shows it in the densities of Figure 2A. The
    measure is the fraction of stimulus-phase interbout intervals (shared methods P, B, E) below 1 s. The
    paper does not say how it is normalized. The readings are (a) all intervals pooled over the fish of a
    condition; (b) the mean over fish of each fish's fraction; (c) as b, among intervals of 0 to 3 s
    only, as the code's histograms are normalized. Reproduced when the fraction is lower in Replay under
    all three, partially reproduced when under one or two, not reproduced when under none. A bootstrap
    interval over fish of the difference is reported and does not decide the outcome.
- id: fig2a-ibi-vs-baseline
  statement: Interbout intervals are shorter in both the Plaid and the Replay condition than at baseline.
  source: Results, Sensorimotor feedback increases the stimulus influence on behavior, paragraph 1;
    Figure 2A
  quote: in both the Plaid and Replay condition, interbout intervals were shorter and swim distances were
    longer than during baseline conditions
  datasets:
  - '000888'
  - '000889'
  statistics:
  - about: Plaid against baseline
    test: bootstrapped KS test
    statistic: KS = 0.2283
    p: 0.001
    p_relation: "<"
    n: 156 (52 Plaid and 104 baseline)
  - about: Replay against baseline
    test: bootstrapped KS test
    statistic: KS = 0.1897
    p: 0.001
    p_relation: "<"
    n: 156 (52 Replay and 104 baseline)
  criterion: Shared methods P, B, E and K. Reproduced when both comparisons give p < 0.05 and the median
    pooled interval is shorter than at baseline in both conditions; partially reproduced when this holds
    for one condition. The paper names no measure of direction; the pooled median is a standard choice.
- id: fig2b-displacement-plaid-replay
  statement: The distributions of displacement per swim do not differ significantly between the Plaid and
    Replay conditions.
  source: Results, Sensorimotor feedback increases the stimulus influence on behavior, paragraph 1;
    Figure 2B
  quote: Distributions of swim distances and angles turned per swim were highly similar in the Plaid and
    Replay conditions
  datasets:
  - '000888'
  - '000889'
  statistics:
  - test: bootstrapped KS test
    statistic: KS = 0.0664
    p: 0.218
    n: 104 experiments
  criterion: A claim of absence, judged on the paper's test alone (shared method K) on the displacements of
    the stimulus-phase bouts (shared methods P, B, E). Reproduced when p >= 0.05 and not reproduced when
    p < 0.05. The KS statistic is reported beside the paper's.
- id: fig2b-displacement-vs-baseline
  statement: Displacements per swim are longer in both the Plaid and the Replay condition than at baseline.
  source: Results, Sensorimotor feedback increases the stimulus influence on behavior, paragraph 1;
    Figure 2B
  quote: in both the Plaid and Replay condition, interbout intervals were shorter and swim distances were
    longer than during baseline conditions
  datasets:
  - '000888'
  - '000889'
  statistics:
  - about: Plaid against baseline
    test: bootstrapped KS test
    statistic: KS = 0.1975
    p: 0.001
    p_relation: "<"
    n: 156 (52 Plaid and 104 baseline)
  - about: Replay against baseline
    test: bootstrapped KS test
    statistic: KS = 0.1362
    p: 0.002
    n: 156 (52 Replay and 104 baseline)
  criterion: Shared methods P, B, E and K. Reproduced when both comparisons give p < 0.05 and the median
    pooled displacement is longer than at baseline in both conditions; partially reproduced when this
    holds for one condition. The paper names no measure of direction; the pooled median is a standard
    choice.
- id: fig2c-turn-plaid-replay
  statement: The distributions of turn angles per swim do not differ significantly between the Plaid and
    Replay conditions.
  source: Results, Sensorimotor feedback increases the stimulus influence on behavior, paragraph 1;
    Figure 2C
  quote: Distributions of swim distances and angles turned per swim were highly similar in the Plaid and
    Replay conditions
  datasets:
  - '000888'
  - '000889'
  statistics:
  - test: bootstrapped KS test
    statistic: KS = 0.0121
    p: 0.9003
    n: 104 experiments
  criterion: A claim of absence, judged on the paper's test alone (shared method K) on the signed turn
    angles of the stimulus-phase bouts (shared methods P, B, E; signed as in the code and Figure 2C).
    Reproduced when p >= 0.05 and not reproduced when p < 0.05. The KS statistic is reported beside the
    paper's.
- id: fig2c-turn-vs-baseline
  statement: The distributions of turn angles in the Plaid and Replay conditions do not differ
    significantly from baseline.
  source: Figure 2C and its legend
  quote: 'Plaid vs. Baseline: p < 0.067; statistic = 0.0362; N = 156. Replay vs. Baseline: p = 0.109;
    statistic = 0.0338; N = 156'
  datasets:
  - '000888'
  - '000889'
  statistics:
  - about: Plaid against baseline (the legend prints "p < 0.067")
    test: bootstrapped KS test
    statistic: KS = 0.0362
    p: 0.067
    p_relation: "<"
    n: 156 (52 Plaid and 104 baseline)
  - about: Replay against baseline
    test: bootstrapped KS test
    statistic: KS = 0.0338
    p: 0.109
    n: 156 (52 Replay and 104 baseline)
  criterion: A claim of absence, judged on the paper's test alone (shared method K) on signed turn angles
    (shared methods P, B, E). Reproduced when both comparisons give p >= 0.05, partially reproduced when
    one does, not reproduced when neither does. The baseline values are from the baseline phase, as in
    the code's test. The code's histogram for the baseline curve of the panel selects the stimulus phase
    instead, so the drawn curve is not used.
- id: figs1a-autocorrelation
  statement: The temperature stimulus experienced in the Plaid experiments has long autocorrelation times.
  source: Results, Sensorimotor feedback increases the stimulus influence on behavior, paragraph 2; S1A Fig
  quote: we instead faced the challenge of long stimulus autocorrelation times
  datasets:
  - '000888'
  criterion: Per Plaid fish, the autocorrelation of the stimulus-phase temperature (shared methods P and T)
    at 250 Hz, by Fourier transform, with the mean removed and scaled by the variance, for lags of 0 to
    10 s, averaged over the 52 fish (fft_autocorr in the code). The text gives no number. Read by eye
    from S1A Fig, the mean curve falls to 0.5 near 1.4 s and reaches zero near 3.7 s. Reproduced when the
    two lags are within 0.3 s and 0.6 s of these readings (tolerances set here to cover reading by eye);
    partially reproduced when one is.
- id: fig3b-auc-68
  statement: Networks trained on temperature and swim history rank a frame with a swim bout above one
    without in 68% of cases (ROC AUC) on test data, above naive and control networks.
  source: Results, Sensorimotor feedback increases the stimulus influence on behavior, paragraph 3;
    Figure 3B
  quote: in 68% of cases the networks ranked a randomly selected frame with a swim-bout higher than one
    without
  datasets:
  - '000888'
  - '000889'
  expected:
  - quantity: Median test ROC AUC of networks fit on Plaid data
    value: 0.68
    tolerance: 0.068
  - quantity: Median test ROC AUC of networks fit on Replay data
    value: 0.68
    tolerance: 0.068
  criterion: Networks as in shared method N on bouts from shared methods P, T, B and E; the ROC AUC of each
    of the 50 fits per condition on its test frames. The text gives one value for both conditions; by eye
    Figure 3B shows medians near 0.68 for Plaid and 0.67 for Replay. The paper does not say which summary
    the 68% is; the median over fits is used, as the panel's box plots show it. Reproduced when both
    medians are within tolerance and above the medians of the naive networks (before training) and of the
    control networks (rotated outputs), which are near 0.5 in Figure 3B.
- id: fig3b-plaid-better-than-replay
  statement: Swim bouts are predicted slightly better by the networks fit on Plaid data than by those fit
    on Replay data.
  source: Results, Sensorimotor feedback increases the stimulus influence on behavior, paragraph 3;
    Figure 3B
  quote: the prediction was slightly worse for the model fit on Replay data
  datasets:
  - '000888'
  - '000889'
  depends_on:
  - fig3b-auc-68
  statistics:
  - test: Rank Sum test
    statistic: '-8.62'
    p: 0.001
    p_relation: "<"
    n: 50 iterations
  criterion: Rank sum test between the test ROC AUCs of the 50 Plaid and 50 Replay networks (Figure 3B
    legend), each tested on held-out data of its own condition (code). Reproduced when Plaid is higher at
    p < 0.05. The paper's unit is the fit, not the fish, so the test does not measure variation between
    fish; this is noted with the result.
- id: figs1d-calibration
  statement: The bout probabilities the networks predict match the true proportion of frames with a bout
    more closely for the Plaid than for the Replay networks.
  source: S1D Fig; Results, Sensorimotor feedback increases the stimulus influence on behavior,
    paragraph 4
  quote: Just like the increased predictability of swims during the Plaid condition ( Figs 3B and S1D)
  datasets:
  - '000888'
  - '000889'
  depends_on:
  - fig3b-auc-68
  criterion: As analysis.py. For each fit, test frames are binned by predicted probability (199 equal bins
    from 0 to 1) and the proportion of frames with a bout is taken per bin, then averaged over the 50
    fits. The paper gives no measure of closeness to the identity line. The readings are the mean absolute
    distance from identity (a) over the bins that both conditions fill; (b) over the same bins, weighted
    by their number of frames. The outcome is the one they both give. Reproduced when the distance is
    smaller for Plaid under both, partially reproduced under one, not reproduced under neither. By eye,
    S1D Fig shows the curves together up to about 0.06 and Replay leaving the line above it.
- id: fig3c-mixed-sign
  statement: Swim initiation depends on both absolute temperature and temperature change, seen in the
    mixture of positive and negative coefficients of the thermosensory receptive field in both conditions.
  source: Results, Sensorimotor feedback increases the stimulus influence on behavior, paragraph 4;
    Figure 3C
  quote: swim initiation was guided by both absolute temperature and changes in the temperature stimulus
    as evidenced by the mixture of positive and negative coefficients in the receptive fields
  datasets:
  - '000888'
  - '000889'
  depends_on:
  - fig3b-auc-68
  criterion: Temperature receptive fields as in shared method R. The paper judges the mixture from the
    plotted curves, whose errors are bootstrap standard errors over the 50 fits. Reproduced when, in both
    Plaid and Replay, the mean field has at least one coefficient above zero and one below zero by more
    than two bootstrap standard errors (1000 resamples of the fits, as in the code; the factor of two is
    set here); partially reproduced when this holds in one condition.
- id: fig3c-larger-magnitude
  statement: The thermosensory receptive field has a similar structure in the two conditions, and
    sensorimotor feedback significantly increases the magnitude of its coefficients.
  source: Results, Sensorimotor feedback increases the stimulus influence on behavior, paragraph 4;
    Figure 3C; S2A Fig
  quote: had a similar structure under both Plaid and Replay conditions, however sensory coupling
    significantly increased the magnitude of the coefficients
  datasets:
  - '000888'
  - '000889'
  depends_on:
  - fig3b-auc-68
  statistics:
  - about: Plaid against Replay coefficients, per time point (the lines of S2A Fig; several time points
      pass the strictest)
    test: ranksum test
    p: 0.001
    p_relation: "<"
    corrected: for multiple comparison across 25 time points
    n: 100 model fits
  criterion: Shared method R. The paper tests each time point (S2A Fig) and names no summary for the whole
    field. The readings are (a) among the time points with p < 0.05/25, the absolute mean coefficient is
    larger in Plaid at more than half; (b) at least one time point has p < 0.05/25 and the root mean
    square of the mean field is larger in Plaid. The outcome is the one they both give. Reproduced when
    both hold, partially reproduced when one does, not reproduced when neither does or no time point is
    significant. The similar structure is given no measure in the paper; the correlation of the two mean
    fields is reported and does not decide the outcome.
- id: fig3c-600ms-negative
  statement: The temperature coefficients about 600 ms before a swim are considerably more negative in the
    Plaid than in the Replay condition, suggesting a higher sensitivity to temperature change.
  source: Results, Sensorimotor feedback increases the stimulus influence on behavior, paragraph 4;
    Figure 3C; S2A Fig
  quote: Since the coefficients 600 ms before swim initiation were considerably more negative in the Plaid
    condition ( Fig 3C ), we expect that sensorimotor feedback enhances the sensitivity to temperature
    change
  datasets:
  - '000888'
  - '000889'
  depends_on:
  - fig3b-auc-68
  statistics:
  - about: coefficients near -600 ms, read from S2A Fig, where they lie below the lowest line
    test: ranksum test
    p: 0.001
    p_relation: "<"
    corrected: for multiple comparison across 25 time points
    n: 100 model fits
  criterion: Shared method R. Reproduced when, at the -0.60 s time point, the mean Plaid coefficient is
    negative and below the mean Replay coefficient with p < 0.05/25. The neighboring points at -0.64 and
    -0.56 s are reported.
- id: fig3d-refractory-transition
  statement: In both conditions a recent swim suppresses swimming for about 300 ms, after which its
    influence turns positive, and the transition is sharper in the Plaid condition.
  source: Results, Sensorimotor feedback increases the stimulus influence on behavior, paragraph 4;
    Discussion, paragraph 3; Figure 3D
  quote: showed a sharper transition out of the refractory period 300 ms before swim initiation in the
    Plaid condition
  datasets:
  - '000888'
  - '000889'
  depends_on:
  - fig3b-auc-68
  expected:
  - quantity: Time before the swim at which the mean Plaid bout-history field changes sign
    value: 300
    tolerance: 60
    unit: ms
  - quantity: Time before the swim at which the mean Replay bout-history field changes sign
    value: 300
    tolerance: 60
    unit: ms
  criterion: Bout-history receptive fields as in shared method R. The sign change is found by linear
    interpolation between time points. The tolerance is 1.5 time steps of 40 ms, as Figure 3D itself
    places the crossings between about 320 and 360 ms (read by eye) and the text rounds. The paper gives
    no measure of sharpness. The readings are (a) the steepest slope between adjacent points of the mean
    field from -0.6 to 0 s; (b) the difference between the mean coefficient over -0.6 to -0.4 s and that
    over -0.1 to 0 s, the two periods the text compares. Reproduced when both crossings are within
    tolerance and the measure is larger in Plaid under both readings; partially reproduced when the
    crossings hold and the readings disagree, or when the measure is larger under both and a crossing is
    out of tolerance.
- id: fig3d-history-differences
  statement: With sensorimotor feedback, swim generation is significantly more suppressed for interbout
    intervals below 100 ms and significantly more enhanced for intervals of 400 to 600 ms.
  source: Results, Sensorimotor feedback increases the stimulus influence on behavior, paragraph 4;
    Figure 3D; S2B Fig
  quote: swim generation was significantly more suppressed for interbout intervals below 100 ms and
    significantly more enhanced for interbout intervals between 400–600 ms in the presence of sensorimotor
    feedback
  datasets:
  - '000888'
  - '000889'
  depends_on:
  - fig3b-auc-68
  statistics:
  - about: bout-history coefficients below 100 ms and between 400 and 600 ms, read from S2B Fig, where they
      lie below the lowest line
    test: ranksum test
    p: 0.001
    p_relation: "<"
    corrected: for multiple comparison across 25 time points
    n: 100 model fits
  criterion: Shared method R. Reproduced when the mean Plaid coefficient is below the Replay one with p <
    0.05/25 at each of -0.08, -0.04 and 0 s, and above it with p < 0.05/25 at each time point from -0.56
    to -0.44 s, strictly between 400 and 600 ms. Partially reproduced when one of the two periods holds.
    The end points at -0.40 and -0.60 s are reported and not required, as in S2B Fig the point at -0.40 s
    is not significant.
- id: fig3e-wider-modulation
  statement: The thermosensory receptive field of the Plaid condition is predicted to modulate bout
    frequency over a wider range than that of the Replay condition for the same stimuli.
  source: Results, Sensorimotor feedback increases the stimulus influence on behavior, paragraph 5;
    Figure 3E
  quote: a wider distribution signifies that the stimulus induces a larger range of bout frequencies ... in
    the Plaid compared to the Replay condition
  datasets:
  - '000888'
  - '000889'
  depends_on:
  - fig3b-auc-68
  statistics:
  - test: bootstrapped KS test
    statistic: KS = 0.1245
    p: 0.001
    p_relation: "<"
    n: 104 (52 stimuli, each with the Plaid and the Replay receptive field)
  criterion: Effects as in shared method F. The test of shared method K between the Plaid and Replay
    effects, resampling experiments. The Methods state 10,000 resamples and the code uses 1000 here; the
    Methods are followed. Reproduced when p < 0.05 and the SD of the pooled effects is larger for the
    Plaid field. The paper names no measure of width for this panel; the SD is the one it uses in Figure
    3F.
- id: fig3f-sd-per-experiment
  statement: For every experimental stimulus, the SD of the predicted bout frequency modulation is larger
    with the Plaid than with the Replay receptive field.
  source: Results, Sensorimotor feedback increases the stimulus influence on behavior, paragraph 5;
    Figure 3F
  quote: the standard deviation of stimulus bout frequency modulation across time induced by the receptive
    fields is larger for the Plaid than Replay receptive field across all experimental stimuli
  datasets:
  - '000888'
  - '000889'
  depends_on:
  - fig3b-auc-68
  statistics:
  - test: Wilcoxon signed rank test
    statistic: '0.0'
    p: 0.001
    p_relation: "<"
    n: 104 as printed (52 stimuli, paired)
  criterion: Effects as in shared method F, and their SD over time for each of the 52 stimuli. Two-sided
    Wilcoxon signed rank test over the 52 pairs, as in the code. Reproduced when the SD is larger with the
    Plaid field for all 52 stimuli (the statistic of 0 the paper prints) and p < 0.05; partially
    reproduced when p < 0.05 with Plaid larger but not for all.
- id: figs1b-weight-decay
  statement: On the separate hyperparameter dataset, network performance is at chance for the strongest L2
    penalties and reaches its plateau at 1e-5, the penalty chosen.
  source: S1B Fig and its legend; Methods, Network model and training
  quote: 10 −5 was chosen as the final penalty
  datasets:
  - '000485'
  - '000486'
  criterion: As hyper_param.py. Networks of shared method N fit on the Plaid and Replay experiments of the
    hyperparameter set together, five times for each penalty from 1e-1 to 1e-7 in steps of ten, with 10
    epochs and batches of 1024 (code; the paper is silent), and tested by ROC AUC on the held-out 20% of
    each quarter. The paper gives no rule for the choice; the statement is read from the panel. Reproduced
    when the median AUC is within 0.02 of 0.5 at 1e-1 and 1e-2, and the median at 1e-5 exceeds those at all
    stronger penalties and is no more than 0.005 below those at 1e-6 and 1e-7. Partially reproduced when
    only the part on 1e-5 holds. The two margins are set here, from the scatter in the panel. The paper
    does not say whether shared method E was applied to this set; the outcome is the one given with and
    without it.
- id: figs1c-epochs
  statement: On the separate hyperparameter dataset, validation performance rises only slightly with
    training beyond the first epoch and does not gain beyond 100 epochs, the number chosen.
  source: S1C Fig and its legend; Methods, Network model and training
  quote: 100 training epochs were chosen as the final number
  datasets:
  - '000485'
  - '000486'
  criterion: As epoch_test.py. As figs1b-weight-decay, with the L2 penalty at 1e-5 and 1, 2, 5, 10, 100 and
    500 epochs, five fits each. The paper gives no rule for the choice; the statement is read from the
    panel, where all AUCs lie between about 0.669 and 0.675. Reproduced when the median AUC at 100 epochs
    exceeds that at 1 epoch by less than 0.02 (a margin set here) and the median at 500 epochs does not
    exceed that at 100. Partially reproduced when one of the two holds. At 10 epochs and 1e-5 this panel
    and S1B Fig should show the same fits, yet they read near 0.674 and 0.688; the paper does not explain
    this, so the AUC values are not made expected values.
- id: fig4-pca-variance
  statement: The first 10 principal components of the predicted activity of the 1023 nonlinear
    mixed-selectivity neurons explain 91% of its variance.
  source: Methods, Neuron models and classifier, paragraph 2; Results, Mixed selectivity neurons represent
    sensorimotor feedback
  quote: retaining the first 10 components explaining 91% of the total variance
  datasets:
  - '000888'
  - '000889'
  data: with_inputs
  expected:
    quantity: Variance explained by the first 10 principal components
    value: 91
    tolerance: 9.1
    unit: percent
  criterion: Needs, beside the behavior, the neuron models fit in Costabile et al. 2023 (weights in the
    paper's references 29 and 30) or the predicted responses deposited at Zenodo
    doi:10.5281/zenodo.13935648. Temperature (mean), bout starts, displacements and turn angles of the
    stimulus phase in 5 Hz bins (Methods and save_virtres_input_data.py) go through the models of the
    nonlinear mixed-selectivity neurons. The code read standardizes nothing itself and stores the inputs'
    means and SDs for that purpose; the script that ran the models is not in the repository. PCA is fit
    on the neurons by time matrix of all 104 experiments joined in time, with each neuron's mean removed
    and no scaling (reduce_dim_pca). Reproduced when the value is within tolerance. A result from the
    deposited responses alone is a test on that deposit and is marked so.
- id: fig4d-neurons-above-chance
  statement: A linear classifier trained on the predicted activity of mixed-selectivity neurons separates
    Plaid from Replay experiments better than chance.
  source: Results, Mixed selectivity neurons represent sensorimotor feedback, paragraph 3; Figure 4D
  quote: A linear classifier trained on the activity of mixed selectivity neurons was better than chance
    level in separating Plaid and Replay experiments
  datasets:
  - '000888'
  - '000889'
  data: with_inputs
  depends_on:
  - fig4-pca-variance
  criterion: Methods, Neuron models and classifier, with virtres_analysis.py. Samples are single 5 Hz time
    points of the 10 components, every fifth sample kept, z-scored over training and test samples
    together. Logistic regression with a ridge penalty chosen by five-fold cross-validation among 1e-4 to
    1e3 in steps of ten (scikit-learn's C). Two thirds of the 52 yoked pairs (34) train and the rest test,
    over 100 random splits, each scored by test ROC AUC. The paper reports no test against chance. The
    readings are (a) the median AUC over splits is above 0.5; (b) at least three quarters of the splits
    are above 0.5, as the box of Figure 4D shows. The outcome is the one they both give. Reproduced when
    both hold, partially reproduced when one does. By eye the paper's median is about 0.575; it is reported
    beside the result.
- id: fig4d-inputs-need-10s
  statement: The same classifier trained directly on temperature and behavior does not match the neuron
    classifier unless it integrates the inputs over 10 s.
  source: Results, Mixed selectivity neurons represent sensorimotor feedback, paragraph 3; Figure 4D
  quote: The comparison classifier trained on input data however failed to match the performance of the
    neuron classifier unless integration time was extended to 10 s
  datasets:
  - '000888'
  - '000889'
  data: with_inputs
  depends_on:
  - fig4d-neurons-above-chance
  criterion: As fig4d-neurons-above-chance, with the inputs (temperature, bout starts, turn angles and
    displacements at 5 Hz) at 1, 5, 10, 25 and 50 consecutive time points (0.2, 1, 2, 5 and 10 s; 5 to 201
    parameters), 100 random splits each (virtres_analysis.py). The paper compares the medians by eye
    against the dashed line of Figure 4D and reports no test. "Match" is open. The readings are (a) the
    input median reaches the neuron median within 0.005, about the difference visible in the panel; (b) a
    rank sum test between the 100 input and 100 neuron AUCs, the paper's test for such comparisons, does
    not find the neurons higher at p < 0.05. The outcome is the one they both give. Reproduced when, under
    both, the inputs match at 10 s and at no shorter time; partially reproduced when that holds under one
    reading. The medians at all integration times are reported.
E
python tools/claims_check.py claims/anderson-2025.yaml paper/*.txt; grep -n "—\|rather\|genuinely" claims/anderson-2025.yaml; git status --short | head
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/anderson-2025.yaml'))['claims']
print(len(c),sum('quote' in x for x in c),sum('statistics' in x for x in c),sum('criterion' in x for x in c),sum('expected' in x for x in c))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/anderson-2025.yaml` with 28 claims. The checker reports 0 problems: every quote was found, and so was every recorded p-value. Nothing is committed.

**Text read**
- I read the version of record (PMC12151342): main text, Methods and all legends.
- `paper/*.txt` lacks the equations and the Data Availability statement, so I took both from the article's XML at Europe PMC.
- The PDF in `paper/` is only a reviewer's report, so I viewed Figures 1 to 4 and S1 and S2 Figs at the publisher.
- I read the analysis code, `haesemeyer/plaid_pub`, at commit `5622720`.
- I saw the archive titles and descriptions. The same listing also showed asset counts, which the file discloses. I opened no data or file listings.

**Counts**

| | Claims |
|---|---|
| With a quote | 28 |
| With a criterion | 28 |
| With statistics | 14 |
| With expected values | 7 |

**Datasets:** 26 claims rest on 000888 (Plaid), 000889 (Replay) or both. The two hyperparameter claims (S1B and S1C) rest on 000485 and 000486.

**Where the paper and code conflict or are silent**
- **Edge exclusion:** the Methods drop swims within 4 mm of the edge, but the code does not. The Methods are the main reading. Also open are where the edge lies, which swim position counts, and whether interbout intervals are computed before or after the exclusion.
- **Input history:** 1 s (Results, S2, code) is the main reading. 10 s (Figure 3 legend, Methods) is the variant.
- **Training epochs:** 100 (S1C) is the main reading. 10 (code) is the variant.
- **Code-only steps, followed:** a 5 min burn-in, and keeping only swims of 80 to 300 ms.
- **Control rotation and Figure 3E resamples:** the Methods and code differ, and the Methods are followed.

**No measure given in the paper:** each criterion names its readings or a stated margin.
- how closely temperature follows position, and how the temperature extremes are taken
- the share of intervals under 1 s
- S1A lags, which I read by eye, and S1D calibration
- receptive field magnitude and transition sharpness
- "better than chance" and "match" in Figure 4D
- the rules for choosing the penalty and the number of epochs

**Missing or unclear**
- There is no reported test for "no difference" in Replay (Figure 1E). I applied the panel's rank sum test.
- The script that ran the neuron models is not in the repository. The three Figure 4 claims need outside inputs: the 2023 model weights or Zenodo 13935648.
- S1B and S1C appear to disagree for what should be the same fits (about 0.688 against 0.674), so I set no expected AUC values there.

## End of run

31 turns, 5 minutes, $2.18 at API prices, result: success.
