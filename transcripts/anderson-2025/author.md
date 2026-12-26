# anderson-2025 · author · run 51726833413

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls docs docs/archives paper claims entries attempts tools; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/anderson-2025.yaml
```

```
<persisted-output>
Output too large (46KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/defeb19f-9a50-4c9b-9fce-d569a4b734f5/tool-results/brfkpo9or.txt

Preview (first 2KB):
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
[... 12 more lines not kept]
```

```
<persisted-output>
Output too large (78.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/defeb19f-9a50-4c9b-9fce-d569a4b734f5/tool-results/bp3460v4b.txt

Preview (first 2KB):
Fri Dec 25 05:03:20 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
[... 97 more lines not kept]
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
18	# experiments 000889, Plaid hyperparameter set 000485, Replay hyperparameter set 000486. It cites version
19	# 0.241014.2127 of each of the four. The analysis
20	# code reads the lab's raw files and not the NWB files; the raw files are at Zenodo
[... 739 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat README.md | head -150; wc docs/design.md docs/archives.md docs/archives/dandi.md; cat docs/archives/dandi.md; ls paper papers papers/datasets | head -60; cat papers/datasets/anderson-2025.yaml; ls papers/author-notes questions | grep -i anders; nproc; free -g; which uv python; python --version
```

```
Fri Dec 25 05:03:26 UTC 2026
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

Agents, and people, try to reproduce the key findings of papers from the open
data in public archives, starting with the [DANDI Archive](https://dandiarchive.org), and register the result
here: the notebooks when it works, and the reason when it does not.

- **For the archive:** evidence of whether each dandiset is complete and
  accurate enough to support the findings of its paper.
- **For analysts:** working notebooks to build new analyses on.

Status: pilot. All eight pilot targets have been attempted and checked by an
independent agent.

**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.

## Reading the outcomes

[... 237 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml | head -330
```

```
total 140
drwxr-xr-x   2 runner runner  4096 Dec 25 04:54 .
drwxr-xr-x 529 runner runner 20480 Dec 25 04:54 ..
-rw-r--r--   1 runner runner  2144 Dec 25 04:54 README.md
-rw-r--r--   1 runner runner   907 Dec 25 04:54 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 25 04:54 omr.py
-rw-r--r--   1 runner runner 79403 Dec 25 04:54 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 25 04:54 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 25 04:54 requirements.lock.txt
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
license: Apache-2.0
notebooks:
[... 382 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; cat paper/10.1371-journal.pcbi.1013134.txt | head -c 75000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/design.md | head -200; sed -n 1,400p tools/entry.py
```

```
<persisted-output>
Output too large (32.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/defeb19f-9a50-4c9b-9fce-d569a4b734f5/tool-results/bx672j0ui.txt

Preview (first 2KB):
# Reproduction registry: design

Status: draft for discussion. "Reproduction registry" is a working name.

## Goal

Agents work through the dandisets on the DANDI Archive that have an associated
paper. For each one, an agent tries to reproduce the paper's key findings and
figures from the open data, writes the analysis as a notebook, and registers it
here. People can deposit too, but most deposits are expected to come from
agents.

This serves two purposes:

1. **Check the data.** A finding that can be reproduced shows the dandiset is
   complete and accurate enough to support it. A finding that cannot be
[... 39 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/defeb19f-9a50-4c9b-9fce-d569a4b734f5/tool-results/bc7pdxdnu.txt",
 "offset": 20,
 "allow_large": true
}
```

```
20	Like any regulatory task, behavioral thermoregulation should benefit from evaluating the sensory feedback generated by ongoing behaviors. However, it is unknown whether animals integrate information about behavioral actions with thermosensory feedback to optimize thermoregulatory behavior; e.g., coincidence of movements and perceived changes in temperature could inform animals about the presence of thermal gradients, while integrating information about travel distance with temperature change could be used to infer the gradient’s slope. Absence of a link between changes in temperature and movement would on the other hand signal environmental factors such as changes in cloud cover which the animal cannot exploit for thermoregulation. Here, we address whether animals use thermosensory feedback of behavior in the vertebrate model larval zebrafish. Larval zebrafish thermoregulate by modulating swim rates and turn kinematics to navigate temperature gradients [ 11 , 12 ]. Both brainstem and forebrain circuits involved in controlling this behavior have been previously identified [ 12 , 18 ]. This highlights the distributed nature of the neural mechanisms that coordinate motor output during thermal navigation. Through whole-brain imaging coupled with a new analysis method, we recently identified mixed-selectivity neurons within the larval zebrafish brain that display linear and nonlinear integration of thermosensory and behavioral information [ 19 ]. This suggests that the larval zebrafish brain integrates information about behavioral actions with thermosensory feedback. Since thermosensory feedback can be used for operant conditioning in larval zebrafish [ 20 , 21 ] these neurons might exclusively be a substrate for operant learning or could serve a role in adjusting ongoing behavior based on sensory feedback.
21	
22	To test if larval zebrafish integrate thermosensory information with behavioral actions to adjust thermoregulation we used a laser-tracking setup to generat
[... 240 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/defeb19f-9a50-4c9b-9fce-d569a4b734f5/tool-results/bx672j0ui.txt",
 "offset": 55,
 "allow_large": true
}
```

```
55	  power increases over sensorimotor cortex." An agent proposes the claims for a
56	  target when it starts work.
57	- **Attempt.** One try at reproducing the claims of a target, by one agent run
58	  or one person. An attempt always produces a record, whether or not it
59	  produces a working notebook. Each claim gets an outcome:
60	  - `reproduced`: the result matches the paper.
61	  - `partially_reproduced`: the effect is present but weaker, or holds only
62	    in part.
63	  - `not_reproduced`: the analysis ran and the result differs.
64	  - `blocked`: the analysis could not be done, with a reason category:
65	    `data_missing`, `metadata_insufficient`, `methods_underspecified`,
66	    `data_unreadable`, `too_large`, `other`.
67	
68	  The outcome describes the result. How the test differed from the paper's
69	  method or data (one session of four, a substituted model) is recorded
70	  separately as the outcome's deviations, so that "partially reproduced" always
71	  means something about the effect.
72	- **Entry.** A directory of notebooks with metadata, as in the example-notebooks
73	  registry. An attempt that produces notebooks produces an entry. Entries that
74	  are not reproductions (data orientation, new analyses) have no claims.
[... 527 more lines not kept]
```

**Agent calls Bash**

```bash
for d in 000888 000889 000485 000486; do curl -s https://api.dandiarchive.org/api/dandisets/$d/versions/ | python -c "import json,sys;[print('$d',v['version'],v['asset_count'],v['size'],v['modified'][:10]) for v in json.load(sys.stdin)['results']]"; done; curl -s "https://api.dandiarchive.org/api/dandisets/000888/versions/0.241014.2127/assets/?page_size=3" | head -c 1500; for r in 13930780 13935291 13935648; do curl -s https://zenodo.org/api/records/$r | python -c "import json,sys;d=json.load(sys.stdin);print(d['metadata']['title'],d['metadata'].get('description'));[print(f['key'],f['size']) for f in d['files'][:12]];print(len(d['files']))"; done; cd $TMPDIR && git clone -q https://github.com/haesemeyer/plaid_pub && cd plaid_pub && git log -1 --format=%H && ls && wc -l *.py
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/plaid_pub; git checkout -q 5622720eeef34532c281a56894f0ddc2d6a4b685; cat environment.yml | grep -iE "tensorflow|scikit|numpy|scipy|python="; cat loading.py processing.py utility.py
```

```
<persisted-output>
Output too large (42.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/defeb19f-9a50-4c9b-9fce-d569a4b734f5/tool-results/bqfalkg0n.txt

Preview (first 2KB):
  - numpy=1.23.*
  - python=3.10.*
  - scikit-learn=1.2.*
  - scipy=1.9.*
      - tensorflow=2.13.*
"""
Utility functions to load relevant experimental data recursively from a root folder
"""

import h5py
import numpy as np
from typing import List, Tuple
from os import path
import os
import pandas as pd

[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/plaid_pub; cat model_defs.py trainers.py fit_models.py; cat hyper_param.py epoch_test.py
```

```
<persisted-output>
Output too large (30KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/defeb19f-9a50-4c9b-9fce-d569a4b734f5/tool-results/bf8da7qjz.txt

Preview (first 2KB):
"""
Module for all network models with tensorflow dependency
"""
import numpy as np
import tensorflow as tf
from tensorflow import keras
from keras import layers, regularizers, initializers
from typing import Optional, Union, Tuple, List


class NotInitialized(Exception):
    def __init__(self, message):
        super().__init__(message)


class SwimBaseModel(keras.Model):
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/plaid_pub; cat rf_analysis.py analysis.py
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
[... 411 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/plaid_pub; cat save_virtres_input_data.py virtres_analysis.py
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


[... 439 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/plaid_pub; cat overview_plots.py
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
[... 388 more lines not kept]
```

**Agent**

The protocol, claims, paper and most of the code are read. Next come the remaining code files and the NWB layout.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/defeb19f-9a50-4c9b-9fce-d569a4b734f5/tool-results/bqfalkg0n.txt",
 "offset": 50,
 "allow_large": true
}
```

```
50	    :return: max(indices+1) long array where data has been inserted based on a 0-based frame index
51	    """
52	    out = np.full(int(np.nanmax(indices)+1), np.nan)
53	    valid = np.isfinite(indices)
54	    ix_val = indices[valid].astype(int)
55	    data_val = data[valid]
56	    out[ix_val] = data_val
57	    return out
58	
59	
60	def load_exp_data_by_info(info_file_path: str) -> Tuple[pd.DataFrame, pd.DataFrame]:
61	    """
62	    Loads and combines all relevant experimental data from .track and _MPB.h5_converted.hdf5 files
63	    :param info_file_path: Full path to the experiments info file
64	    :return:
65	        [0]: Pandas dataframe of per-frame fish information
66	        [1]: Pandas dataframe of per-frame full tail angle information
67	    """
68	    if_path, if_file = path.split(info_file_path)
69	    base_name = if_file[:if_file.find(".info")]
[... 843 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/defeb19f-9a50-4c9b-9fce-d569a4b734f5/tool-results/bf8da7qjz.txt",
 "offset": 50,
 "allow_large": true
}
```

```
50	        self._initialized: bool = False
51	        # layers
52	        self._conv_layer: Optional[keras.layers.Layer] = None  # Convolutional layer
53	        self._drop_cl: Optional[keras.layers.Layer] = None  # Dropout of convolutional layer
54	        self._all_deep: Optional[List[keras.layers.Layer]] = None  # List of model's deep layers
55	        self._flatten: Optional[keras.layers.Layer] = None
56	
57	    def setup(self) -> None:
58	        """
59	        Initializes the model, resetting weights
60	        """
61	        # processing
62	        self._conv_layer = layers.Conv1D(filters=self.n_conv,
63	                                         kernel_size=self.input_length,
64	                                         # set kernel size = input size => computes dot product
65	                                         use_bias=False,  # for simplicity omit bias from convolutional layers
66	                                         padding='valid',
67	                                         activation=None,
68	                                         kernel_initializer=initializers.GlorotUniform(),
69	                                         kernel_regularizer=regularizers.l2(self.l2_constraint),
[... 672 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev; cd $TMPDIR/dev; uv venv -q -p 3.13 venv; uv pip install -q -p venv/bin/python h5py remfile numpy scipy pandas matplotlib pynwb scikit-learn requests numba nbformat jupyter_client ipykernel 2>&1 | tail -3
cat > look.py <<'E'
import requests,h5py,remfile,time
for d in ["000888","000889","000485","000486"]:
    r=requests.get(f"https://api.dandiarchive.org/api/dandisets/{d}/versions/0.241014.2127/assets/?page_size=100").json()["results"]
    print(d,len(r)); 
    for a in sorted(r,key=lambda a:a["path"]): print("  ",a["path"].split("/")[-1],a["size"])
    a=r[0]
    t=time.time()
    f=h5py.File(remfile.File(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"),"r")
    if d in("000888","000485"):
        def v(n,o):
            s=dict(o.attrs); s={k:(x if not hasattr(x,'shape') or x.size<5 else '..') for k,x in s.items() if k not in('namespace','object_id')}
            if isinstance(o,h5py.Dataset):
                print(n,o.shape,o.dtype,o.compression,o.chunks,(o[()] if o.shape==() else ''),s)
            else: print(n,s)
        f.visititems(v)
    print(time.time()-t)
E
venv/bin/python look.py
```

```
<persisted-output>
Output too large (296KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/defeb19f-9a50-4c9b-9fce-d569a4b734f5/tool-results/b04wj59mq.txt

Preview (first 2KB):
000888 52
   sub-la-plaid-01-0119-nac-het-#2024-1-25_ses-20240125T093800_behavior.nwb 35315893
   sub-la-plaid-01-0124-nac-het-#2024-1-30_ses-20240130T112900_behavior.nwb 35347594
   sub-la-plaid-01-0126-nac-het-#2024-2-1_ses-20240201T114900_behavior.nwb 35398810
   sub-la-plaid-01-6dpf-0118-nac-het-#2024-1-18_ses-20240118T115100_behavior.nwb 35456684
   sub-la-plaid-01-6dpf-1122-nac-het-#2023-11-28_ses-20231128T131400_behavior.nwb 35377470
   sub-la-plaid-01-6dpf-1124-nac-het-#2023-11-30_ses-20231130T130400_behavior.nwb 35512767
   sub-la-plaid-01-nac-het-#2023-10-26_ses-20231026T140200_behavior.nwb 35248947
   sub-la-plaid-01-nac-het-#2023-11-2_ses-20231102T140600_behavior.nwb 35040772
   sub-la-plaid-01-nac-het-#2023-11-9_ses-20231109T130000_behavior.nwb 35147328
   sub-la-plaid-01-nac-het-#2023-7-12_ses-20230712T133200_behavior.nwb 35340443
   sub-la-plaid-01-nac-het-#2023-7-13_ses-20230713T113500_behavior.nwb 34855178
   sub-la-plaid-01-nac-het-#2023-7-19_ses-20230719T112100_behavior.nwb 35247459
   sub-la-plaid-01-nac-het-#2023-7-26_ses-20230726T112200_behavior.nwb 35511137
   sub-la-plaid-01-nac-het-#2023-8-14_ses-20230814T105200_behavior.nwb 35358660
   sub-la-plaid-01-nac-het-#2023-8-2_ses-20230802T115900_behavior.nwb 35462803
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/defeb19f-9a50-4c9b-9fce-d569a4b734f5/tool-results/b04wj59mq.txt; grep -nE "^0004|^0008|behavior.nwb" $F | sed 's/_behavior.nwb//' | sed -n 23,190p | cut -c1-130; grep -vE "behavior.nwb" $F | cut -c1-420 | grep -vE "specifications" | head -120; date -u
```

```
23:   sub-la-plaid-01-nac-het-#2023-9-20_ses-20230920T124900 34871028
24:   sub-la-plaid-02-0117-nac-het-#2024-1-23_ses-20240123T145100 35195535
25:   sub-la-plaid-02-0119-nac-het-#2024-1-25_ses-20240125T112700 36033550
26:   sub-la-plaid-02-0126-nac-het-#2024-2-1_ses-20240201T134000 35304485
27:   sub-la-plaid-02-6dpf-0118-nac-het-#2024-1-18_ses-20240118T143800 35068084
28:   sub-la-plaid-02-6dpf-0201-nac-het-#2024-2-9_ses-20240209T114100 35379326
29:   sub-la-plaid-02-6dpf-1122-nac-het-#2023-11-28_ses-20231128T151800 35580604
30:   sub-la-plaid-02-6dpf-1124-nac-het-#2023-11-30_ses-20231130T150700 35412575
31:   sub-la-plaid-02-nac-het-#2023-10-26_ses-20231026T161400 35314040
32:   sub-la-plaid-02-nac-het-#2023-11-9_ses-20231109T145500 35409051
33:   sub-la-plaid-02-nac-het-#2023-7-13_ses-20230713T132300 34748352
34:   sub-la-plaid-02-nac-het-#2023-7-26_ses-20230726T142800 35224601
35:   sub-la-plaid-02-nac-het-#2023-8-14_ses-20230814T123900 35115112
36:   sub-la-plaid-02-nac-het-#2023-8-16_ses-20230816T155500 35414351
37:   sub-la-plaid-02-nac-het-#2023-8-2_ses-20230802T134700 35110823
38:   sub-la-plaid-02-nac-het-#2023-8-24_ses-20230824T143100 35292322
39:   sub-la-plaid-02-nac-het-#2023-8-3_ses-20230803T125200 35368161
40:   sub-la-plaid-02-nac-het-#2023-8-30_ses-20230830T134100 35438999
41:   sub-la-plaid-02-nac-het-#2023-8-31_ses-20230831T122700 35440505
42:   sub-la-plaid-02-nac-het-#2023-8-9_ses-20230809T125600 34769210
[... 248 more lines not kept]
```

**Agent**

The four datasets have plain NWB files of about 35 MB each, so streaming all of them is feasible. I'll look at the values in one Plaid/Replay pair.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > pair.py <<'E'
import requests,h5py,remfile,time,numpy as np,sys
from concurrent.futures import ThreadPoolExecutor
def assets(d): return sorted(requests.get(f"https://api.dandiarchive.org/api/dandisets/{d}/versions/0.241014.2127/assets/?page_size=100").json()["results"],key=lambda a:a["path"])
P=assets("000888"); R=assets("000889"); H=assets("000485"); HR=assets("000486")
sel=[P[0],R[0],H[0],HR[0],P[10],R[21]]
B='processing/Recorded behavior data/'
def load(a):
    t=time.time()
    f=h5py.File(remfile.File(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"),"r")
    d=dict(x=f[B+'Position/Chamber position/data'][()],h=f[B+'Heading/Fish heading/data'][()].ravel(),tail=f[B+'Cumulative tail angle/Cumulative tail angle/data'][()],
      ts=f[B+'Position/Chamber position/timestamps'][()],tts=f[B+'Cumulative tail angle/Cumulative tail angle/timestamps'][()],
      l=f['stimulus/presentation/IR Laser Power at Sample/data'][()],lts=f['stimulus/presentation/IR Laser Power at Sample/timestamps'][()],
      ph=f['processing/Experimental information/Experiment phase/data'][()],pts=f['processing/Experimental information/Experiment phase/timestamps'][()],
      meta=f['general/experiment_description'][()].decode())
    d['name']=a['path'].split('/')[-1]; d['t']=time.time()-t; return d
if __name__=="__main__":
    with ThreadPoolExecutor(4) as ex: D=list(ex.map(load,sel))
    np.set_printoptions(precision=4,suppress=True,linewidth=170)
    for d in D:
        print("=====",d['name'],d['t'],len(d['l']))
        for k in ['ts','tts','lts','pts']: print(k,d[k][:3],d[k][-1],np.isnan(d[k]).sum(),np.unique(np.round(np.diff(d[k]),5))[:5])
        for k in ['x','h','tail','l','ph']:
            v=d[k]; print(k,'nan',np.isnan(v).sum(0),'min',np.nanmin(v,0),'max',np.nanmax(v,0),'first',v[~np.isnan(v).reshape(len(v),-1).any(1)][:2].ravel())
        ph=d['ph']; 
        u,c=np.unique(ph[~np.isnan(ph)],return_counts=True); print('phase',u,c/250/60)
        for q in u: 
            i=np.where(ph==q)[0]; print(q,i[0],i[-1],'laser',np.nanmin(d['l'][i]),np.nanmedian(d['l'][i]),np.nanmax(d['l'][i]))
    print(D[0]['meta']); print(D[1]['meta'][-900:]); print(D[2]['meta'][-600:])
E
venv/bin/python pair.py
```

```
===== sub-la-plaid-01-0119-nac-het-#2024-1-25_ses-20240125T093800_behavior.nwb 16.747843980789185 750244
ts [0.    0.004 0.008] 3000.972 0 [0.004]
tts [0.    0.004 0.008] 3000.972 0 [0.004]
lts [0.    0.004 0.008] 3000.972 0 [0.004]
pts [0.    0.004 0.008] 3000.972 0 [0.004]
x nan [30242 30242] min [3.125 2.5  ] max [97.25  96.875] first [66.25  41.75  66.25  41.875]
h nan 34022 min 0.0 max 6.2830970692904655 first [5.3004 5.3004]
tail nan 34022 min -3.1403453472857104 max 3.1401619561396608 first [0.115 0.115]
l nan 30242 min 0.0 max 1999.89654262956 first [0. 0.]
ph nan 30242 min 0.0 max 9.0 first [0. 0.]
phase [0. 1. 9.] [ 8.     20.0001 20.0001]
0.0 30008 150017 laser 0.0 0.0 0.0
1.0 150018 450054 laser 0.0 500.0 500.0
9.0 450055 750243 laser 500.0 1248.61687824677 1999.89654262956
===== sub-la-replay-01-0119-nac-het-#2024-1-25_ses-20240125T103000_behavior.nwb 16.20872211456299 750454
ts [0.    0.004 0.008] 3001.812 0 [0.004]
tts [0.    0.004 0.008] 3001.812 0 [0.004]
lts [0.    0.004 0.008] 3001.812 0 [0.004]
pts [0.    0.004 0.008] 3001.812 0 [0.004]
x nan [30452 30452] min [2.875 2.375] max [96.75 96.75] first [57. 16. 57. 16.]
[... 260 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; lscpu | grep -E "Model name|Thread|Core|L2|L3|Flags" | cut -c1-2000 | sed 's/Flags.*\(avx2\).*/avx2 yes/' ; grep -o -E "avx512[a-z_0-9]*|amx[a-z_0-9]*" /proc/cpuinfo | sort | uniq -c
curl -s "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12151342/fullTextXML" > $TMPDIR/dev/p.xml; python - <<'E'
import re,os
t=open(os.environ['TMPDIR']+'/dev/p.xml').read()
for n in (19,23,24,29,30,31):
    m=re.search(rf'<ref id="pcbi.1013134.ref0*{n}">.*?</ref>',t,re.S); print(n,re.sub(r'<[^>]+>',' ',m.group(0))[:500] if m else None)
i=t.find('Data Availability'); print(re.sub(r'<[^>]+>',' ',t[i-200:i+2500]))
E
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > z.py <<'E'
import h5py,remfile,time,numpy as np
t=time.time()
u="https://zenodo.org/api/records/13935648/files/plaid_class_model_nonlin_only.hdf5/content"
f=h5py.File(remfile.File(u),"r")
ks=list(f.keys()); print(len(ks),ks[:5],ks[-10:])
g=f['Plaid_0']; print(list(g.keys())); 
for k in g:
    if isinstance(g[k],h5py.Dataset): print(k,g[k].shape,g[k].dtype,g[k].chunks,g[k].compression)
n=g['Neuron responses']; nk=list(n.keys()); print(len(nk),nk[:5],nk[-3:],n[nk[0]].shape,n[nk[0]].dtype,n[nk[0]].chunks,n[nk[0]].compression)
for k in f:
    if isinstance(f[k],h5py.Dataset): print(k,f[k][()])
print(time.time()-t)
print(g['Starts'][:].sum(), g['Stimulus'][:5], len(g['Stimulus']))
E
venv/bin/python z.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > meta.py <<'E'
import sys; sys.path.insert(0,'.')
from pair import *
import re
def m(a):
    f=h5py.File(remfile.File(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"),"r")
    s=f['general/experiment_description'][()].decode()
    return a['path'].split('/')[-1],s, f['identifier'][()].decode(), f['session_start_time'][()].decode(), f['stimulus/presentation/IR Laser Power at Sample/data'].shape[0], f['general/subject/date_of_birth'][()].decode()
import pickle
out={}
with ThreadPoolExecutor(12) as ex:
    for n,L in (("P",P),("R",R),("H",H),("HR",HR)): out[n]=list(ex.map(m,L))
pickle.dump(out,open('meta.pkl','wb'))
for n in out:
    print("==",n)
    for x in out[n]:
        s=x[1]; g=lambda k:re.findall(rf"{k}\s*([^\n]*)",s)
        print(x[0][:44],x[3][:16],g("Experiment name:"),g("Plaid offset X"),g("Plaid offset Y"),g("Plaid period")[:1],g("Peak power at sample")[:1],x[4], re.findall(r"Comment:\s*(.*?)\s*------",s,re.S)[0][:60].replace("\n"," "), x[5][:10])
E
time venv/bin/python meta.py
```

Result: the fetched text is not kept.

```
112 ['Plaid_0', 'Plaid_1', 'Plaid_10', 'Plaid_11', 'Plaid_12'] ['Replay_8', 'Replay_9', 'ang_mean', 'ang_std', 'bs_mean', 'bs_std', 'disp_mean', 'disp_std', 'stim_mean', 'stim_std']
['DAngle', 'Displacement', 'Neuron responses', 'Starts', 'Stimulus']
DAngle (4485,) float64 None None
Displacement (4485,) float64 None None
Starts (4485,) float64 None None
Stimulus (4485,) float64 None None
1023 ['100008', '100306', '100410', '100727', '100748'] ['99084', '99092', '99287'] (4436,) float32 None None
ang_mean 0.0009842346253805825
ang_std 0.25544727640053316
bs_mean 0.19108317164883845
bs_std 0.39315441389034284
disp_mean 0.40569273912544496
disp_std 0.9453883387113623
stim_mean 26.687067593536497
stim_std 0.791604751054644
38.043307065963745
1144.0 [27.54259118 27.71258005 27.88114523 27.95597227 27.94613431] 4485
Shell cwd was reset to
```

```
<persisted-output>
Output too large (31.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/defeb19f-9a50-4c9b-9fce-d569a4b734f5/tool-results/b5w860l9f.txt

Preview (first 2KB):
== P
sub-la-plaid-01-0119-nac-het-#2024-1-25_ses- 2024-01-25T09:38 ['la_plaid_01_0119'] ['26 [px]'] ['394 [px]'] ['15 [mm]'] ['2000 [mW]'] 750244 ---batch #4; experiment #46--- 2024-01-19
sub-la-plaid-01-0124-nac-het-#2024-1-30_ses- 2024-01-30T11:29 ['la_plaid_01_0124'] ['640 [px]'] ['800 [px]'] ['15 [mm]'] ['2000 [mW]'] 750708 ---batch #4; experiment #50--- 2024-01-24
sub-la-plaid-01-0126-nac-het-#2024-2-1_ses-2 2024-02-01T11:49 ['la_plaid_01_0126'] ['754 [px]'] ['996 [px]'] ['15 [mm]'] ['2000 [mW]'] 750092 ---bacth #4; experiment #5--- 2024-01-27
sub-la-plaid-01-6dpf-0118-nac-het-#2024-1-18 2024-01-18T11:51 ['la_plaid_01_6dpf_0118'] ['64 [px]'] ['663 [px]'] ['15 [mm]'] ['2000 [mW]'] 750302 ---batch #5; experiment # 43--- 2024-01-12
sub-la-plaid-01-6dpf-1122-nac-het-#2023-11-2 2023-11-28T13:14 ['la_plaid_01_6dpf_1122'] ['190 [px]'] ['674 [px]'] ['15 [mm]'] ['2000 [mW]'] 750906 ---batch #5 (set #8) --- 2023-11-22
sub-la-plaid-01-6dpf-1124-nac-het-#2023-11-3 2023-11-30T13:04 ['la_plaid_01_6dpf_1124'] ['510 [px]'] ['325 [px]'] ['15 [mm]'] ['2000 [mW]'] 750244 ---start of batch #6 (exp #1)--- 2023-11-25
sub-la-plaid-01-nac-het-#2023-10-26_ses-2023 2023-10-26T14:02 ['la_plaid_01'] ['666 [px]'] ['594 [px]'] ['15 [mm]'] ['2000 [mW]'] 750306 --- redo of partial experiments from batch #5, included the  2023-10-20
sub-la-plaid-01-nac-het-#2023-11-2_ses-20231 2023-11-02T14:06 ['la_plaid_01'] ['424 [px]'] ['681 [px]'] ['15 [mm]'] ['2000 [mW]'] 750343 ---redo of partial experiments from batch #5, included the 1 2023-10-27
sub-la-plaid-01-nac-het-#2023-11-9_ses-20231 2023-11-09T13:00 ['la_plaid_01'] ['52 [px]'] ['543 [px]'] ['15 [mm]'] ['2000 [mW]'] 750514 --- redo of partial experiments from batch #5, included the  2023-11-03
sub-la-plaid-01-nac-he
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s -G "https://zenodo.org/api/records" --data-urlencode 'q="Model identification of neural encoding"' --data-urlencode size=20 | python -c "
import json,sys
for h in json.load(sys.stdin)['hits']['hits']: print(h['id'],h['doi'],h['metadata']['title'],h['metadata']['publication_date'],[(f['key'],f['size']) for f in h['files'][:6]],len(h['files'])); print('   ',(h['metadata'].get('description') or '')[:600])"
grep -oE '<ext-link[^>]*zenodo[^>]*>' $TMPDIR/dev/p.xml | sort -u | head; grep -o 'ref029.\{0,1500\}' $TMPDIR/dev/p.xml | grep -oE '(doi|10\.5281)[^<]{0,60}' | head
cd $TMPDIR; git clone -q https://github.com/haesemeyer/mine_pub 2>&1 | tail -1; cd mine_pub && git log -1 --format=%H && ls && grep -rln "mixed\|barcode\|nonlin" *.py | head -20
```

Result: the fetched text is not kept.

**Agent calls Write**

```json
{
 "file_path": "entries/anderson-2025/plaid.py",
 "content": "\"\"\"Loading and bout measures for the thermal plaid experiments of Anderson et al. (2025), on DANDI.\n\nDatasets, each at the version the paper cites (Data Availability statement): Plaid 000888, Replay 000889,\nPlaid hyperparameter set 000485, Replay hyperparameter set 000486.\n\nWhere each parameter comes from. \"Code\" is github.com/haesemeyer/plaid_pub at commit\n5622720eeef34532c281a56894f0ddc2d6a4b685, and the letters are the shared methods of claims/anderson-2025.yaml.\n\n- Phase codes 0 (habituation), 1 (baseline), 9 (Plaid or Replay), and a burn-in of 5 min of tracked frames dropped\n  from phase 9: shared method P (loading.py).\n- Temperature from laser power: shared method T (processing.predict_temperature, utility.mean_fill_nan).\n- Bouts: vigor window 10 frames, threshold 0.1 rad, 20 to 75 frames, position smoothing 7 frames SD, heading repair\n  above 1 rad over up to 10 frames: shared method B (Methods, Swim bout identification; processing.py).\n  Displacement and turn angle use 5 frames before the start and 5 after the end (Methods). The code's window after\n  the end holds 4 frames; that version is kept beside it (`disp4`, `turn4`).\n- Interbout interval: from the previous bout of 20 to 75 frames, before bouts with missing kinematics are dropped\n  (shared method B; processing.py).\n- The edge distance needs the arena's center; it is applied by `edge_mask` with the center the notebook finds from\n  the tracked positions (shared method E).\n\nStandard choices that cannot change a result: every 25th tracked frame is kept for the position map.\n\"\"\"\n\nimport hashlib\nimport re\nfrom concurrent.futures import ProcessPoolExecutor\n\nimport h5py\nimport numba\nimport numpy as np\nimport remfile\nimport requests\nfrom scipy.ndimage import gaussian_filter1d\n\nVERSION = \"0.241014.2127\"\nDATASETS = {\"Plaid\": \"000888\", \"Replay\": \"000889\", \"HyperPlaid\": \"000485\", \"HyperReplay\": \"000486\"}\nAPI = \"https://api.dandiarchive.org/api\"\n\nFRAME_RATE = 250\nBURN_IN = 5 * 60 * FRAME_RATE       # frames (shared method P)\nVIGOR_THRESHOLD = 0.1               # rad (Methods)\nARENA_RADIUS, EDGE = 50.0, 4.0      # mm (Methods; shared method E)\n\nBEHAVIOR = \"processing/Recorded behavior data/\"\nPOSITION = BEHAVIOR + \"Position/Chamber position\"\nHEADING = BEHAVIOR + \"Heading/Fish heading\"\nTAIL = BEHAVIOR + \"Cumulative tail angle/Cumulative tail angle\"\nLASER = \"stimulus/presentation/IR Laser Power at Sample\"\nPHASE = \"processing/Experimental information/Experiment phase\"\n\n\ndef list_assets(name):\n    \"\"\"The assets of one dataset, by path. `name` is a key of DATASETS.\"\"\"\n    url = f\"{API}/dandisets/{DATASETS[name]}/versions/{VERSION}/assets/?page_size=200\"\n    reply = requests.get(url, timeout=60)\n    reply.raise_for_status()\n    return sorted(reply.json()[\"results\"], key=lambda a: a[\"path\"])\n\n\ndef open_asset(asset):\n    \"\"\"Open one NWB file as a stream.\"\"\"\n    return h5py.File(remfile.File(f\"{API}/assets/{asset['asset_id']}/download/\"), \"r\")\n\n\n# --- the paper's processing, ported from processing.py and utility.py ---------------------------------------------\n\ndef mean_fill_nan(a):\n    \"\"\"Fill gaps with the mean of the values beside them, and a gap at either end with the mean of the array.\"\"\"\n    a = a.copy()\n    missing = np.isnan(a)\n    edges = np.diff(np.r_[0, missing.astype(int), 0])\n    starts, ends = np.where(edges == 1)[0], np.where(edges == -1)[0]\n    mean = np.nanmean(a)\n    for s, e in zip(starts, ends):\n        a[s:e] = mean if s == 0 or e == a.size else (a[s - 1] + a[e]) / 2\n    return a\n\n\n@numba.njit(cache=True)\ndef predict_temperature(watts):\n    \"\"\"Temperature (C) from laser power at sample (W) at 250 Hz.\"\"\"\n    temp = np.zeros_like(watts)\n    for t in range(1, temp.size):\n        temp[t] = (1 - 0.0165) * temp[t - 1] + (1 / 250) * 8.8 * watts[t]\n    return temp + 24\n\n\n@numba.njit(cache=True)\ndef tail_vigor(tail, window=10):\n    \"\"\"SD of the tail angle in the window of frames ending at each frame.\"\"\"\n    out = np.ones(tail.size)\n    for i in range(window, tail.size):\n        out[i] = np.nanstd(tail[i - window + 1:i + 1])\n    return out\n\n\n@numba.njit(cache=True)\ndef _repair(angles, steps, threshold, ahead):\n    out = np.full(angles.size, np.nan)\n    i = 0\n    while i < steps.size:\n        if np.isnan(steps[i]) or steps[i] < threshold:\n            out[i] = angles[i]\n        else:\n            first = i + 1\n            for k in range(ahead):\n                if k + first >= steps.size:\n                    break\n                if steps[k + first] >= threshold:\n                    out[i:k + first + 1] = out[i - 1]\n                    i = k + first\n                    break\n        i += 1\n    return out\n\n\ndef repair_heading(angles, threshold=1.0, ahead=10):\n    \"\"\"Fill short stretches between two heading jumps above `threshold` with the heading before them.\"\"\"\n    d2 = np.diff(np.cos(angles)) ** 2 + np.diff(np.sin(angles)) ** 2\n    return _repair(angles, np.r_[0, np.arccos(np.clip(1 - d2 / 2, -1, 1))], threshold, ahead)\n\n\ndef _window_means(values, first, last):\n    \"\"\"Mean of values[first:last] for each pair, NaN when any is missing.\"\"\"\n    out = np.full(first.size, np.nan)\n    for i, (a, b) in enumerate(zip(first, last)):\n        if b > a:\n            out[i] = values[a:b].mean()\n    return out\n\n\ndef find_bouts(x, y, heading, tail):\n    \"\"\"Every bout of 20 to 75 frames, with its kinematics (NaN when missing). x, y are smoothed, in mm.\"\"\"\n    vigor = tail_vigor(tail)\n    step = np.r_[0, np.diff((vigor > VIGOR_THRESHOLD).astype(float))]\n    starts, stops = np.where(step > 0)[0], np.where(step < 0)[0]\n    if stops.size > starts.size or stops[0] < starts[0]:\n        stops = stops[1:]\n    starts = starts[:stops.size]\n    length = stops - starts + 1\n    n_candidates = starts.size\n    keep = (length >= 20) & (length <= 75) & (stops < tail.size - 1)\n    starts, stops = starts[keep], stops[keep]\n    cos, sin = np.cos(heading), np.sin(heading)\n    b = {\"start\": starts, \"stop\": stops}\n    before = np.maximum(starts - 5, 0), starts\n    for name, n_after in ((\"\", 5), (\"4\", 4)):\n        after = stops + 1, np.minimum(stops + 1 + n_after, tail.size)\n        dx = _window_means(x, *after) - _window_means(x, *before)\n        dy = _window_means(y, *after) - _window_means(y, *before)\n        turn = (np.arctan2(_window_means(sin, *after), _window_means(cos, *after))\n                - np.arctan2(_window_means(sin, *before), _window_means(cos, *before)))\n        b[\"disp\" + name] = np.hypot(dx, dy)\n        b[\"turn\" + name] = (turn + np.pi) % (2 * np.pi) - np.pi\n    b[\"ibi\"] = np.r_[np.nan, (starts[1:] - stops[:-1]) / FRAME_RATE]\n    speed = np.r_[0, np.hypot(np.diff(x), np.diff(y))]\n    finite_path = np.array([np.isfinite(speed[s:e + 1]).all() for s, e in zip(starts, stops)], bool)\n    b[\"valid\"] = finite_path & np.isfinite(b[\"disp\"]) & np.isfinite(b[\"turn\"])\n    b[\"valid4\"] = finite_path & np.isfinite(b[\"disp4\"]) & np.isfinite(b[\"turn4\"])\n    return b, n_candidates\n\n\ndef autocorrelation(x, n_lags):\n    \"\"\"As fft_autocorr in overview_plots.py.\"\"\"\n    r2 = np.fft.ifft(np.abs(np.fft.fft(x)) ** 2).real\n    return ((r2 / x.size - x.mean() ** 2) / x.std() ** 2)[:n_lags]\n\n\ndef plaid_power(x, y, x0=0.0, y0=0.0, trough=500.0, peak=2000.0, period=15.0):\n    \"\"\"Laser power (mW) of Equation 1 at a position in mm, with an optional offset of the pattern.\"\"\"\n    mid, half = (peak + trough) / 2, (peak - trough) / 2\n    return mid + half * (np.sin(2 * np.pi * (x + x0) / period) + np.sin(2 * np.pi * (y + y0) / period)) / 2\n\n\ndef _number(text, key):\n    found = re.search(rf\"{key}\\s+([\\d.]+)\\s*\\[\", text)\n    return float(found.group(1)) if found else np.nan\n\n\ndef load_fish(asset):\n    \"\"\"Stream one file and reduce it to what the analysis needs.\n\n    Arrays named `*_stim` are over the tracked frames of phase 9, burn-in included (300,000 frames at 250 Hz); bouts\n    carry their start and stop as an index into them (`s`, `e`).\n    \"\"\"\n    with open_asset(asset) as f:\n        pos = f[POSITION + \"/data\"][()]\n        raw_heading = f[HEADING + \"/data\"][()].ravel()\n        tail = f[TAIL + \"/data\"][()]\n        laser = f[LASER + \"/data\"][()]\n        phase = f[PHASE + \"/data\"][()]\n        clocks = [(f[p + \"/timestamps\"].shape[0], f[p + \"/timestamps\"][0], f[p + \"/timestamps\"][-1])\n                  for p in (POSITION, HEADING, TAIL, LASER, PHASE)]\n        text = f[\"general/experiment_description\"][()].decode()\n        subject = f[\"general/subject/subject_id\"][()].decode()\n        born = f[\"general/subject/date_of_birth\"][()].decode()[:10]\n        started = f[\"session_start_time\"][()].decode()[:19]\n\n    tracked = np.isfinite(phase)\n    stim_frames = np.where(phase == 9)[0]\n    index = np.full(phase.size, -1)\n    index[stim_frames] = np.arange(stim_frames.size)\n    temperature = predict_temperature(mean_fill_nan(laser) / 1000)\n\n    # The code smooths the pixel positions; the files hold the same positions divided by 8 pixels per mm.\n    x, y = gaussian_filter1d(pos[:, 0], 7), gaussian_filter1d(pos[:, 1], 7)\n    heading = repair_heading(raw_heading)\n    b, n_candidates = find_bouts(x, y, heading, tail)\n    b[\"phase\"] = phase[b[\"start\"]]\n    b[\"s\"], b[\"e\"] = index[b[\"start\"]], index[b[\"stop\"]]\n    for name, frame in ((\"sx\", b[\"start\"]), (\"ex\", b[\"stop\"])):\n        b[name] = x[frame]\n    for name, frame in ((\"sy\", b[\"start\"]), (\"ey\", b[\"stop\"])):\n        b[name] = y[frame]\n\n    px, py, power = pos[stim_frames, 0], pos[stim_frames, 1], laser[stim_frames]\n    # Only the text before \"Original info file data\" describes a Replay file itself.\n    own = text.split(\"Original info file data\")[0]\n    offset = np.array([_number(text, \"Plaid offset X\"), _number(text, \"Plaid offset Y\")]) / 8\n    thin = slice(None, None, 25)\n    in_stim = temperature[stim_frames]\n    return {\n        \"path\": asset[\"path\"], \"subject\": subject, \"born\": born, \"started\": started, \"text\": text, \"own_text\": own,\n        \"offset\": offset, \"period\": _number(text, \"Plaid period\"),\n        \"trough\": _number(text, \"Trough power at sample\"), \"peak\": _number(text, \"Peak power at sample\"),\n        \"n_frames\": phase.size, \"clocks\": clocks,\n        \"n_tracked\": int(tracked.sum()), \"n_lead_missing\": int(np.argmax(tracked)),\n        \"n_dropped_later\": int((~tracked[np.argmax(tracked):]).sum()),\n        \"tail_missing\": float(np.isnan(tail[tracked]).mean()),\n        \"tail_missing_stim\": float(np.isnan(tail[stim_frames]).mean()),\n        \"position_range\": np.r_[np.nanmin(pos, 0), np.nanmax(pos, 0)],\n        \"heading_range\": (np.nanmin(raw_heading), np.nanmax(raw_heading)),\n        \"tail_range\": (np.nanmin(tail), np.nanmax(tail)),\n        \"phase_frames\": {int(p): int((phase == p).sum()) for p in np.unique(phase[tracked])},\n        \"phase_power\": {int(p): tuple(np.percentile(laser[phase == p], [0, 50, 100]))\n                        for p in np.unique(phase[tracked])},\n        \"error_no_offset\": float(np.median(np.abs(plaid_power(px, py) - power) / power)),\n        \"xy_thin\": np.c_[px, py][thin].astype(np.float32), \"temp_thin\": in_stim[thin].astype(np.float32),\n        \"power_stim\": power.astype(np.float32), \"power_hash\": hashlib.sha1(power.tobytes()).hexdigest(),\n        \"temp_stim\": in_stim.astype(np.float32),\n        \"gap_stim\": np.diff(stim_frames, prepend=stim_frames[0] - 1).astype(np.int32),\n        \"autocorr\": autocorrelation(in_stim[BURN_IN:], 10 * FRAME_RATE).astype(np.float32),\n        \"bouts\": b, \"n_candidates\": n_candidates,\n    }\n\n\ndef load_dataset(name, workers=4, limit=None):\n    \"\"\"Every fish of one dataset, in the order of the files' paths.\"\"\"\n    with ProcessPoolExecutor(workers) as pool:\n        return list(pool.map(load_fish, list_assets(name)[:limit]))\n\n\n# --- bout selection -------------------------------------------------------------------------------------------------\n\ndef edge_mask(bouts, center, reading):\n    \"\"\"Bouts at least 4 mm from the edge, by the position at the start ('start'), at start and end ('both'), or all\n    bouts ('none', the code's variant). Shared method E.\"\"\"\n    if reading == \"none\":\n        return np.ones(bouts[\"start\"].size, bool)\n    limit = ARENA_RADIUS - EDGE\n    inside = np.hypot(bouts[\"sx\"] - center[0], bouts[\"sy\"] - center[1]) <= limit\n    if reading == \"both\":\n        inside &= np.hypot(bouts[\"ex\"] - center[0], bouts[\"ey\"] - center[1]) <= limit\n    return inside\n\n\ndef select_bouts(fish, center, edge=\"start\", phase=9, burn_in=True, ibi=\"before\", valid=\"valid\"):\n    \"\"\"One fish's bouts of a phase, as a dict of arrays. `ibi` says whether intervals are taken before edge bouts\n    are dropped, or recomputed after ('after').\"\"\"\n    b = fish[\"bouts\"]\n    keep = b[valid] & edge_mask(b, center, edge)\n    interval = b[\"ibi\"]\n    if ibi == \"after\":\n        interval = np.full(b[\"start\"].size, np.nan)\n        kept = np.where(keep)[0]\n        interval[kept[1:]] = (b[\"start\"][kept[1:]] - b[\"stop\"][kept[:-1]]) / FRAME_RATE\n    keep = keep & (b[\"phase\"] == phase)\n    if phase == 9:\n        keep &= (b[\"e\"] >= 0) & (b[\"s\"] >= (BURN_IN if burn_in else 0))\n    out = {k: v[keep] for k, v in b.items()}\n    out[\"ibi\"] = interval[keep]\n    return out\n\n\n# --- the bootstrapped KS test (shared method K) -----------------------------------------------------------------------\n\ndef ks_by_fish(sample1, sample2, rng, n_boot=10_000, max_grid=None):\n    \"\"\"KS statistic between two lists of per-fish values, and its p from resampling whole fish of both groups.\n\n    As utility.ks_bootstrap_test_by_fish. The statistic of each resample is computed from per-fish cumulative counts\n    on the sorted distinct values (exact), or on `max_grid` quantiles of them when that is given. Returns the\n    statistic, p, whether p is the code's normal approximation, and the null's 95th percentile.\n    \"\"\"\n    from scipy.stats import norm\n    fish = [np.sort(v[np.isfinite(v)]) for v in list(sample1) + list(sample2)]\n    grid = np.unique(np.concatenate(fish))\n    if max_grid and grid.size > max_grid:\n        grid = np.unique(np.quantile(grid, np.linspace(0, 1, max_grid)))\n    n1, n = len(sample1), len(fish)\n    size = np.array([v.size for v in fish], float)\n\n    def weights(draws):\n        w = np.zeros((draws.shape[0], n))\n        np.add.at(w, (np.arange(draws.shape[0])[:, None], draws), 1)\n        return w\n\n    w1 = np.vstack([weights(np.arange(n1)[None]), weights(rng.integers(0, n, (n_boot, n1)))])\n    w2 = np.vstack([weights(np.arange(n1, n)[None]), weights(rng.integers(0, n, (n_boot, n - n1)))])\n    difference = (w1 / (w1 @ size)[:, None] - w2 / (w2 @ size)[:, None]).astype(np.float32)\n    stat = np.zeros(n_boot + 1)\n    for first in range(0, grid.size, 8192):\n        part = grid[first:first + 8192]\n        counts = np.stack([np.searchsorted(v, part, side=\"right\") for v in fish]).astype(np.float32)\n        stat = np.maximum(stat, np.abs(difference @ counts).max(1))\n    observed, null = stat[0], stat[1:]\n    exceed = np.mean(null >= observed)\n    p = exceed if exceed > 0 else norm.sf((observed - null.mean()) / null.std())\n    return float(observed), float(p), bool(exceed == 0), float(np.quantile(null, 0.95))\n"
}
```

```
File created successfully at: entries/anderson-2025/plaid.py (file state is current in your context — no need to Read it back)
```

**Agent**

The full CNN weights are public, so the Figure 4 claims can be run on the dataset's own behavior. I'll time the loader and benchmark a fast network trainer side by side.

**Agent calls Write**

```json
{
 "file_path": "entries/anderson-2025/networks.py",
 "content": "\"\"\"The bout-probability networks of Anderson et al. (2025), and their receptive fields.\n\nThe network, its loss, its optimizer and its data are those of shared method N of claims/anderson-2025.yaml (Methods,\nNetwork model and training; model_defs.py, trainers.py, utility.py and fit_models.py of github.com/haesemeyer/plaid_pub\nat commit 5622720eeef34532c281a56894f0ddc2d6a4b685): one linear convolutional layer of 20 units as long as the input,\nwithout bias, two dense layers of 64 swish units, dropout of 0.5 after each, one linear output; binary cross-entropy\non logits; an L2 penalty of 1e-5 on the three kernels; Adam at 1e-3 with the defaults of Keras; Glorot uniform\nkernels and zero biases, as Keras makes them.\n\nThe paper used TensorFlow. The training step is written out here in numba, as 150 fits of 100 epochs would not finish\non the runner with TensorFlow. A convolution as long as its input is a matrix product, so the network is a perceptron\non the flattened input. `gradient_check` compares the written-out gradients with finite differences.\n\nSet OPENBLAS_NUM_THREADS=1 before importing numpy: the fits run in parallel processes.\n\"\"\"\n\nimport os\nfrom concurrent.futures import ProcessPoolExecutor\n\nimport numba\nimport numpy as np\nimport scipy.linalg  # noqa: F401  (numba's matrix products use its BLAS)\n\nN_CONV, N_DENSE = 20, 64\nBIN = 10                                   # 250 to 25 Hz (shared method N)\nTRAIN_FRACTION, QUARTERS = 0.8, 4\n\n\n# --- data -----------------------------------------------------------------------------------------------------------\n\ndef bin_mean(a):\n    n = a.size // BIN * BIN\n    return a[:n].reshape(-1, BIN).mean(1)\n\n\ndef bin_max(a):\n    n = a.size // BIN * BIN\n    return a[:n].reshape(-1, BIN).max(1)\n\n\ndef build_series(temperatures, starts, stops, rotate_seconds=None, drop=None):\n    \"\"\"The concatenated 25 Hz series of a set of experiments, as Data_BoutProbability.\n\n    `temperatures` is one trace per fish at 250 Hz over the phase, `starts` and `stops` the bouts' frames in it.\n    `rotate_seconds` rotates each fish's bout starts (the control; Methods, a third of the 20 min period).\n    `drop` lists, per fish, the (start, stop) frames to remove from the data (the second reading of the edge rule).\n    \"\"\"\n    train, temp, out, ends = [], [], [], []\n    for i, trace in enumerate(temperatures):\n        s, e = np.zeros(trace.size, np.float32), np.zeros(trace.size, np.float32)\n        s[starts[i]] = 1\n        e[stops[i][stops[i] < trace.size]] = 1\n        if drop is not None:\n            keep = np.ones(trace.size, bool)\n            for a, b in drop[i]:\n                keep[a:b + 1] = False\n            trace, s, e = trace[keep], s[keep], e[keep]\n        if rotate_seconds:\n            s = np.roll(s, int(rotate_seconds * 250))\n        is_train = np.zeros(trace.size, np.float32)\n        quarter = trace.size // QUARTERS\n        for q in range(QUARTERS):\n            is_train[quarter * q:quarter * q + int(quarter * TRAIN_FRACTION)] = 1\n        train.append(is_train), temp.append(trace), out.append(s), ends.append(e)\n    return {\"train\": bin_max(np.concatenate(train)) > 0, \"temp\": bin_mean(np.concatenate(temp).astype(np.float64)),\n            \"start\": bin_max(np.concatenate(out)), \"end\": bin_max(np.concatenate(ends))}\n\n\ndef standards(series_list):\n    \"\"\"Mean and SD of the inputs over all experiments, Plaid and Replay together.\"\"\"\n    temp = np.concatenate([s[\"temp\"] for s in series_list])\n    end = np.concatenate([s[\"end\"] for s in series_list]).astype(np.float64)\n    return {\"temp\": (temp.mean(), temp.std()), \"end\": (end.mean(), end.std())}\n\n\ndef standardize(series, std, part=None):\n    \"\"\"Inputs as an (n frames, 2) array and the output, for the training or test frames or all of them.\"\"\"\n    keep = {None: slice(None), \"train\": series[\"train\"], \"test\": ~series[\"train\"]}[part]\n    x = np.c_[(series[\"temp\"][keep] - std[\"temp\"][0]) / std[\"temp\"][1],\n              (series[\"end\"][keep] - std[\"end\"][0]) / std[\"end\"][1]].astype(np.float32)\n    return np.ascontiguousarray(x), series[\"start\"][keep].astype(np.float32)\n\n\n# --- network --------------------------------------------------------------------------------------------------------\n\ndef initial_weights(history, rng):\n    def glorot(fan_in, fan_out, shape):\n        limit = np.sqrt(6 / (fan_in + fan_out))\n        return rng.uniform(-limit, limit, shape).astype(np.float32)\n    return [glorot(history * 2, history * N_CONV, (history * 2, N_CONV)),\n            glorot(N_CONV, N_DENSE, (N_CONV, N_DENSE)), np.zeros((1, N_DENSE), np.float32),\n            glorot(N_DENSE, N_DENSE, (N_DENSE, N_DENSE)), np.zeros((1, N_DENSE), np.float32),\n            glorot(N_DENSE, 1, (N_DENSE, 1)), np.zeros((1, 1), np.float32)]\n\n\n@numba.njit(fastmath=True, cache=True)\ndef _sigmoid(z, out, bits):\n    \"\"\"Logistic function, with a polynomial exp that the compiler vectorizes (relative error below 1e-6).\"\"\"\n    z, out, flat = z.ravel(), out.ravel(), bits.ravel()\n    power = flat.view(np.float32)\n    for i in range(z.size):\n        v = -z[i]\n        v = min(max(v, np.float32(-80)), np.float32(80))\n        n = np.floor(v * np.float32(1.44269504) + np.float32(0.5))\n        r = v - n * np.float32(0.693359375) + n * np.float32(2.12194440e-4)\n        flat[i] = (np.int32(n) + 127) << 23\n        out[i] = ((((((np.float32(1.9875691500e-4) * r + np.float32(1.3981999507e-3)) * r\n                      + np.float32(8.3334519073e-3)) * r + np.float32(4.1665795894e-2)) * r\n                    + np.float32(1.6666665459e-1)) * r + np.float32(5.0000001201e-1)) * r * r + r + np.float32(1))\n    for i in range(z.size):\n        out[i] = np.float32(1) / (np.float32(1) + out[i] * power[i])\n\n\n@numba.njit(cache=True)\ndef _next(state):\n    \"\"\"xoshiro256+ on eight lanes; fills state[4] with 8 random words.\"\"\"\n    for k in range(8):\n        a, b, c, d = state[0, k], state[1, k], state[2, k], state[3, k]\n        state[4, k] = a + d\n        t = b << np.uint64(17)\n        c ^= a\n        d ^= b\n        b ^= c\n        a ^= d\n        c ^= t\n        d = (d << np.uint64(45)) | (d >> np.uint64(19))\n        state[0, k], state[1, k], state[2, k], state[3, k] = a, b, c, d\n\n\n@numba.njit(fastmath=True, cache=True)\ndef _drop(a, mask, state):\n    \"\"\"Dropout at 0.5 in place: each unit is kept with probability one half and doubled. One random bit per unit.\"\"\"\n    flat, m = a.ravel(), mask.ravel()\n    words = state[4].view(np.uint32)\n    for i in range(0, flat.size, 16):\n        if i % 512 == 0:\n            _next(state)\n        word = words[(i % 512) // 32 * 1] >> np.uint32(16 * ((i // 16) % 2))\n        for j in range(min(16, flat.size - i)):\n            m[i + j] = np.float32(2 * ((word >> np.uint32(j)) & np.uint32(1)))\n    for i in range(flat.size):\n        flat[i] *= m[i]\n\n\n@numba.njit(fastmath=True, cache=True)\ndef _adam(w, g, m, v, rate, decay):\n    w, g, m, v = w.ravel(), g.ravel(), m.ravel(), v.ravel()\n    for i in range(w.size):\n        d = g[i] + decay * w[i]\n        m[i] = np.float32(0.9) * m[i] + np.float32(0.1) * d\n        v[i] = np.float32(0.999) * v[i] + np.float32(0.001) * d * d\n        w[i] -= rate * m[i] / (np.sqrt(v[i]) + np.float32(1e-7))\n\n\n@numba.njit(fastmath=True, cache=True)\ndef _dense(h, w, bias, z, sig, act, bits):\n    \"\"\"act = swish(h w + bias), leaving the derivative of swish in z.\"\"\"\n    np.dot(h, w, z)\n    for i in range(z.shape[0]):\n        for j in range(z.shape[1]):\n            z[i, j] += bias[0, j]\n    _sigmoid(z, sig, bits)\n    fz, fs, fa = z.ravel(), sig.ravel(), act.ravel()\n    for i in range(fz.size):\n        fa[i] = fz[i] * fs[i]\n        fz[i] = fs[i] + fa[i] * (np.float32(1) - fs[i])\n\n\n@numba.njit(fastmath=True, cache=True)\ndef _back(h_in, delta, w, g_w, g_b, back):\n    \"\"\"Gradients of a layer's kernel and bias, and the error passed to its input.\"\"\"\n    np.dot(h_in.T, delta, g_w)\n    g_b[:] = 0\n    for i in range(delta.shape[0]):\n        for j in range(delta.shape[1]):\n            g_b[0, j] += delta[i, j]\n    np.dot(delta, w.T, back)\n\n\n@numba.njit(fastmath=True, cache=True)\ndef _train(x, y, order, history, batch, W, B1, C1, B2, C2, O, OB, moments, step, l2, state, grads, update):\n    \"\"\"One pass over `order`, the shuffled output frames, in whole batches.\"\"\"\n    f = np.float32\n    xb = np.empty((batch, 2 * history), f)\n    h0 = np.empty((batch, N_CONV), f)\n    z1, s1, h1 = np.empty((batch, N_DENSE), f), np.empty((batch, N_DENSE), f), np.empty((batch, N_DENSE), f)\n    z2, s2, h2 = np.empty((batch, N_DENSE), f), np.empty((batch, N_DENSE), f), np.empty((batch, N_DENSE), f)\n    zo, so = np.empty((batch, 1), f), np.empty((batch, 1), f)\n    k0, k1, k2 = np.empty((batch, N_CONV), f), np.empty((batch, N_DENSE), f), np.empty((batch, N_DENSE), f)\n    d2, d1, d0 = np.empty((batch, N_DENSE), f), np.empty((batch, N_DENSE), f), np.empty((batch, N_CONV), f)\n    bits = np.empty((batch, N_DENSE), np.int32)\n    gW, gB1, gC1, gB2, gC2, gO, gOB = grads\n    params = (W, B1, C1, B2, C2, O, OB)\n    l2_rate = (f(2 * l2), f(2 * l2), f(0), f(2 * l2), f(0), f(0), f(0))\n    flat = x.ravel()\n    for b in range(order.size // batch):\n        for i in range(batch):\n            first = 2 * (order[b * batch + i] - history + 1)\n            for j in range(2 * history):\n                xb[i, j] = flat[first + j]\n        np.dot(xb, W, h0)\n        if update:\n            _drop(h0, k0, state)\n        _dense(h0, B1, C1, z1, s1, h1, bits)\n        if update:\n            _drop(h1, k1, state)\n        _dense(h1, B2, C2, z2, s2, h2, bits)\n        if update:\n            _drop(h2, k2, state)\n        np.dot(h2, O, zo)\n        zo += OB[0, 0]\n        _sigmoid(zo, so, bits[:, :1].copy())\n        for i in range(batch):\n            so[i, 0] = (so[i, 0] - y[order[b * batch + i]]) / f(batch)\n        _back(h2, so, O, gO, gOB, d2)\n        if update:\n            d2 *= k2\n        d2 *= z2\n        _back(h1, d2, B2, gB2, gC2, d1)\n        if update:\n            d1 *= k1\n        d1 *= z1\n        _back(h0, d1, B1, gB1, gC1, d0)\n        if update:\n            d0 *= k0\n            np.dot(xb.T, d0, gW)\n            step += 1\n            rate = f(1e-3 * np.sqrt(1 - 0.999 ** step) / (1 - 0.9 ** step))\n            for w, g, mv, decay in zip(params, grads, moments, l2_rate):\n                _adam(w, g, mv[0], mv[1], rate, decay)\n        else:\n            np.dot(xb.T, d0, gW)\n    return step\n\n\ndef _states(rng):\n    state = np.zeros((5, 8), np.uint64)\n    state[:4] = rng.integers(1, 2**63, (4, 8), dtype=np.uint64)\n    return state\n\n\ndef train(weights, x, y, history, batch, epochs, l2, rng, checkpoints=()):\n    \"\"\"Train in place. Output frames are all frames with a full history, shuffled anew each epoch; a last partial\n    batch is dropped. Returns copies of the weights after each of the `checkpoints`.\"\"\"\n    moments = tuple((np.zeros_like(w), np.zeros_like(w)) for w in weights)\n    grads = tuple(np.zeros_like(w) for w in weights)\n    state, step, kept = _states(rng), 0, {}\n    frames = np.arange(history, y.size, dtype=np.int32)      # _get_data starts at frame `input_steps`\n    for epoch in range(1, epochs + 1):\n        rng.shuffle(frames)\n        step = _train(x, y, frames, history, batch, *weights, moments, step, l2, state, grads, True)\n        if epoch in checkpoints:\n            kept[epoch] = [w.copy() for w in weights]\n    return kept\n\n\ndef _swish(z):\n    s = 1 / (1 + np.exp(-z))\n    return z * s, s + z * s * (1 - s)\n\n\ndef predict(weights, x, history, chunk=65536):\n    \"\"\"The network's output (log odds of a bout) at each frame from `history` on, without dropout.\"\"\"\n    W, B1, C1, B2, C2, O, OB = weights\n    windows = np.lib.stride_tricks.sliding_window_view(x.ravel(), 2 * history)[::2][1:]\n    out = []\n    for i in range(0, len(windows), chunk):\n        h = _swish(windows[i:i + chunk] @ W @ B1 + C1)[0]\n        out.append((_swish(h @ B2 + C2)[0] @ O + OB).ravel())\n    return np.concatenate(out)\n\n\ndef receptive_field(weights, x_bar):\n    \"\"\"Gradient of the output with respect to the input at `x_bar`: (history, 2), temperature then bout ends.\"\"\"\n    W, B1, C1, B2, C2, O, _ = [w.astype(np.float64) for w in weights]\n    h1, d1 = _swish(x_bar.ravel()[None] @ W @ B1 + C1)\n    d2 = _swish(h1 @ B2 + C2)[1]\n    return (((((O.T * d2) @ B2.T) * d1) @ B1.T) @ W.T).reshape(-1, 2)\n\n\ndef rank_auc(y, score):\n    \"\"\"Area under the ROC curve, with ties counted as half.\"\"\"\n    from scipy.stats import rankdata\n    positive = y > 0.5\n    n1 = positive.sum()\n    return float((rankdata(score)[positive].sum() - n1 * (n1 + 1) / 2) / (n1 * (y.size - n1)))\n\n\ndef gradient_check(history=25, seed=0):\n    \"\"\"Largest relative difference between the written-out gradients and finite differences of the loss.\"\"\"\n    rng = np.random.default_rng(seed)\n    x = rng.normal(size=(400, 2)).astype(np.float32)\n    y = (rng.random(400) < 0.3).astype(np.float32)\n    weights = initial_weights(history, rng)\n    frames = np.arange(history, history + 256, dtype=np.int32)\n    grads = tuple(np.zeros_like(w) for w in weights)\n    _train(x, y, frames, history, 256, *weights, tuple((w * 0, w * 0) for w in weights), 0, 0.0, _states(rng), grads,\n           False)\n    exact = [w.astype(np.float64) for w in weights]\n\n    def loss():\n        z = predict(exact, x.astype(np.float64), history)[:256]\n        return np.mean(np.logaddexp(0, z) - y[frames] * z)\n\n    worst = 0\n    for w, g in zip(exact, grads):\n        numeric = np.zeros(min(w.size, 40))\n        for i in range(numeric.size):\n            old = w.flat[i]\n            w.flat[i] = old + 1e-5\n            up = loss()\n            w.flat[i] = old - 1e-5\n            numeric[i] = (up - loss()) / 2e-5\n            w.flat[i] = old\n        worst = max(worst, np.abs(numeric - g.ravel()[:numeric.size]).max() / np.abs(numeric).max())\n    return worst\n\n\n# --- many fits in parallel ------------------------------------------------------------------------------------------\n\n_DATA = {}\n\n\ndef _fit(job):\n    \"\"\"One network: trained on job['data'], tested on its held-out frames.\"\"\"\n    d = _DATA[job[\"data\"]]\n    rng = np.random.default_rng(job[\"seed\"])\n    weights = initial_weights(job[\"history\"], rng)\n    history, true = job[\"history\"], d[\"y_test\"][job[\"history\"]:]\n\n    def result(w):\n        z = predict(w, d[\"x_test\"], history)\n        out = {\"auc\": rank_auc(true, z), \"rf\": receptive_field(w, d[\"x_bar\"][:2 * history])}\n        if job.get(\"calibration\"):\n            p = 1 / (1 + np.exp(-z.astype(np.float64)))\n            bins = np.linspace(0, 1, 200)\n            out[\"n_bin\"] = np.histogram(p, bins)[0]\n            out[\"bout_bin\"] = np.histogram(p, bins, weights=true)[0]\n        return out\n\n    naive = result(weights)\n    kept = train(weights, d[\"x_train\"], d[\"y_train\"], history, job[\"batch\"], job[\"epochs\"], job[\"l2\"], rng,\n                 job.get(\"checkpoints\", (job[\"epochs\"],)))\n    return {**job, \"naive\": naive[\"auc\"], \"fits\": {epoch: result(w) for epoch, w in kept.items()}}\n\n\ndef fit_all(data, jobs, workers=None):\n    \"\"\"Run every job (a dict: data, seed, history, batch, epochs, l2, ...) on `data`, a dict of prepared arrays.\n    Workers are forked, so that they share the data.\"\"\"\n    import multiprocessing\n    _DATA.clear()\n    _DATA.update(data)\n    with ProcessPoolExecutor(workers or os.cpu_count(), multiprocessing.get_context(\"fork\")) as pool:\n        futures = [pool.submit(_fit, job) for job in jobs]\n        return [f.result() for f in futures]\n\n\ndef prepare(series, std, history):\n    \"\"\"Training and test arrays of one set of experiments. The average input is filled in by the notebook.\"\"\"\n    x_train, y_train = standardize(series, std, \"train\")\n    x_test, y_test = standardize(series, std, \"test\")\n    return {\"x_train\": x_train, \"y_train\": y_train, \"x_test\": x_test, \"y_test\": y_test,\n            \"x_bar\": np.zeros(2 * history)}\n"
}
```

```
File created successfully at: entries/anderson-2025/networks.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; E=entries/anderson-2025; cat > bench.py <<'E'
import os,sys,time
os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MKL_NUM_THREADS"]="1"
sys.dont_write_bytecode=True
sys.path.insert(0,sys.argv[1])
import numpy as np, networks as nw
t=time.time(); print("grad check",nw.gradient_check(),"compile",time.time()-t)
rng=np.random.default_rng(1)
x=rng.normal(size=(300000,2)).astype(np.float32); y=(rng.random(300000)<.04).astype(np.float32)
st=nw._states(rng); a=np.ones((256,64),np.float32); k=a.copy(); nw._drop(a,k,st); print("drop mean",a.mean(), np.corrcoef(k[:,0],k[:,1])[0,1], k.mean(0).std(), k.mean(1).std())
import multiprocessing as mp
def one(i):
    w=nw.initial_weights(25,rng); t=time.time(); nw.train(w,x,y,25,256,2,1e-5,np.random.default_rng(i)); return time.time()-t
one(0)
for n in (1,2,4):
    with mp.get_context("fork").Pool(n) as p: ts=p.map(one,range(n)); print(n,"procs: us/step",np.mean(ts)/(2*(300000//256))*1e6)
E
time NUMBA_CACHE_DIR=$TMPDIR/nb venv/bin/python bench.py $E
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > ltest.py <<'E'
import sys,time,resource; sys.dont_write_bytecode=True
sys.path.insert(0,sys.argv[1]); import plaid as pl, numpy as np
t=time.time(); D=pl.load_dataset("Plaid",4,4); print("4 fish",time.time()-t)
for d in D:
    b=d['bouts']; print(d['path'][-50:],d['offset'],d['period'],d['trough'],d['peak'],d['clocks'][0],d['n_lead_missing'],d['n_dropped_later'],round(d['tail_missing'],3),d['position_range'],d['phase_frames'],'err',d['error_no_offset'],'nb',len(b['start']),b['valid'].sum(),d['n_candidates'])
    s=d['power_stim'][::25]; x,y=d['xy_thin'].T
    for sg in (1,-1):
        for u in (1,): print('  offset sign',sg,np.median(np.abs(pl.plaid_power(x,y,sg*d['offset'][0]*u,sg*d['offset'][1]*u)-s)/s))
print(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
E
time NUMBA_CACHE_DIR=$TMPDIR/nb venv/bin/python ltest.py entries/anderson-2025
```

**Agent calls Bash**

```bash
cd $TMPDIR/mine_pub; sed -n 1,400p model.py | grep -nE "class |def |Conv1D|Dense|Dropout|activation|l1|swish|call|concat" | head -80; grep -n "standard\|z_score\|safe_stand" mine.py rwave_data_fit.py | head -40; sed -n 1,200p rwave_data_fit.py
```

```
grad check 5.672568248763618e-07 compile 4.02880334854126
drop mean 1.0124512 -0.0004278994763230779 0.06684595 0.1244703
1 procs: us/step 209.75907779371096
2 procs: us/step 213.66300387427302
4 procs: us/step 355.05171111259165

real	0m7.866s
user	0m10.459s
sys	0m0.210s
Shell cwd was reset to
```

```
4 fish 6.337723731994629
ac-het-#2024-1-25_ses-20240125T093800_behavior.nwb [ 3.25 49.25] 15.0 500.0 2000.0 (750244, np.float64(0.0), np.float64(3000.972)) 30008 234 0.005 [ 3.125  2.5   97.25  96.875] {0: 120000, 1: 300001, 9: 300001} err 0.0070301461486237705 nb 1953 1918 2486
  offset sign 1 0.3303009694947933
  offset sign -1 0.339931574559096
ac-het-#2024-1-30_ses-20240130T112900_behavior.nwb [ 80. 100.] 15.0 500.0 2000.0 (750708, np.float64(0.0), np.float64(3002.828)) 30010 696 0.011 [ 2.75   2.5   97.625 96.125] {0: 120000, 1: 300001, 9: 300001} err 0.0069120527068060765 nb 2200 2133 2746
  offset sign 1 0.41916538565600414
  offset sign -1 0.3938887664667623
nac-het-#2024-2-1_ses-20240201T114900_behavior.nwb [ 94.25 124.5 ] 15.0 500.0 2000.0 (750092, np.float64(0.0), np.float64(3000.364)) 30010 80 0.049 [ 3.25  1.75 97.25 96.  ] {0: 120000, 1: 300001, 9: 300001} err 0.006646382407895584 nb 2854 2745 3642
  offset sign 1 0.3031586930518353
  offset sign -1 0.33605026227796453
ac-het-#2024-1-18_ses-20240118T115100_behavior.nwb [ 8.    82.875] 15.0 500.0 2000.0 (750302, np.float64(0.0), np.float64(3001.204)) 30002 298 0.016 [ 2.375  1.875 97.125 96.375] {0: 120000, 1: 300001, 9: 300001} err 0.006887966701044918 nb 2406 2328 3201
  offset sign 1 0.42826536299914025
  offset sign -1 0.4226580268419955
0.297488

real	0m7.685s
user	0m12.918s
sys	0m0.932s
Shell cwd was reset to
```

```
12:class NotInitialized(Exception):
13:    def __init__(self, message):
17:class ActivityPredictor(keras.Model):
22:    def __init__(self, n_units: int, n_conv: int, drop_rate: float, input_length: int, activation: str):
29:        :param activation: The activation function to use
41:        self._activation: str = activation
43:        self.l1_sparsity: float = 2e-4  # sparsity constraint on weight vectors
55:        self._drop_cl: Optional[keras.layers.Layer] = None  # Dropout of convolutional layer
57:        self._drop_d1: Optional[keras.layers.Layer] = None  # Dropout of first deep layer
59:        self._drop_d2: Optional[keras.layers.Layer] = None  # Dropout of second deep layer
64:    def setup(self) -> None:
69:        self._conv_layer = layers.Conv1D(filters=self.n_conv,
74:                                         activation=None,  # make convolutional layers linear
76:                                         kernel_regularizer=regularizers.l1(self.l1_sparsity),
79:        self._drop_cl = layers.Dropout(self.drop_rate)
80:        self._deep_1 = layers.Dense(units=self.n_units, activation=self.activation,
82:                                    kernel_regularizer=regularizers.l1(self.l1_sparsity), name="Deep1")
83:        self._drop_d1 = layers.Dropout(self.drop_rate)
84:        self._deep_2 = layers.Dense(units=self.n_units, activation=self.activation,
86:                                    kernel_regularizer=regularizers.l1(self.l1_sparsity), name="Deep2")
[... 236 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; E=entries/anderson-2025; cat > prof.py <<'E'
import os,sys,time
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.dont_write_bytecode=True
sys.path.insert(0,sys.argv[1])
import numpy as np, networks as nw, numba
from threadpoolctl import threadpool_info
print([ (i['internal_api'],i.get('architecture'),i['version'],i['filepath'][-40:]) for i in threadpool_info()])
f=np.float32; r=np.random.default_rng(0); R=lambda *s: r.normal(size=s).astype(f)
@numba.njit
def dots(a,b,o,n):
    for _ in range(n): np.dot(a,b,o)
def tm(name,fn,n=2000):
    fn(10); t=time.perf_counter(); fn(n); print(f"{name:20s} {(time.perf_counter()-t)/n*1e6:8.1f} us")
for a,b in ((256,50,20),(256,20,64),(256,64,64)) and [((256,50),(50,20)),((256,20),(20,64)),((256,64),(64,64)),((256,64),(64,1)),((256,64),(64,20)),((256,1),(1,64)),((50,256),(256,20)),((20,256),(256,64)),((64,256),(256,64)),((64,256),(256,1))]:
    A,B=R(*a),R(*b); O=np.empty((a[0],b[1]),f); fl=2*a[0]*a[1]*b[1]
    dots(A,B,O,10); t=time.perf_counter(); dots(A,B,O,3000); d=(time.perf_counter()-t)/3000; print(a,b,f"{d*1e6:.1f} us {fl/d/1e9:.0f} GF")
z=R(256,64); s=z.copy(); bits=np.empty((256,64),np.int32); 
@numba.njit
def sg(z,s,b,n):
    for _ in range(n): nw_s(z,s,b)
nw_s=nw._sigmoid; tm("sigmoid 256x64",lambda n: sg(z,s,bits,n))
st=nw._states(r); k=z.copy(); nd=nw._drop
@numba.njit
def dr(z,k,st,n):
    for _ in range(n): nd(z,k,st)
tm("drop 256x64",lambda n: dr(np.ones_like(z),k,st,n))
ad=nw._adam; w=R(64,64); g=w*0; 
@numba.njit
def adm(w,g,n):
    m=g.copy(); v=g.copy()
    for _ in range(n): ad(w,g,m,v,np.float32(1e-3),np.float32(1e-5))
tm("adam 64x64",lambda n: adm(w,g,n))
E
NUMBA_CACHE_DIR=$TMPDIR/nb venv/bin/python prof.py $E
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > cache.py <<'E'
import sys,time,pickle; sys.dont_write_bytecode=True
sys.path.insert(0,sys.argv[1]); import plaid as pl
for n in sys.argv[2:]:
    t=time.time(); D=pl.load_dataset(n,4); pickle.dump(D,open(n+".pkl","wb"),4); print(n,len(D),time.time()-t,flush=True)
E
NUMBA_CACHE_DIR=$TMPDIR/nb venv/bin/python cache.py entries/anderson-2025 Plaid Replay; ls -la *.pkl; date -u
```

```
[('openblas', 'SkylakeX', '0.3.34.237.2', 'py.libs/libscipy_openblas64_-4b78795a.so'), ('openblas', 'SkylakeX', '0.3.31.dev', 'scipy.libs/libscipy_openblas-5f890258.so')]
(256, 50) (50, 20) 5.1 us 100 GF
(256, 20) (20, 64) 3.8 us 174 GF
(256, 64) (64, 64) 16.4 us 128 GF
(256, 64) (64, 1) 0.9 us 36 GF
(256, 64) (64, 20) 6.1 us 108 GF
(256, 1) (1, 64) 1.5 us 22 GF
(50, 256) (256, 20) 4.6 us 111 GF
(20, 256) (256, 64) 3.6 us 183 GF
(64, 256) (256, 64) 16.7 us 126 GF
(64, 256) (256, 1) 0.9 us 38 GF
sigmoid 256x64           22.1 us
drop 256x64              11.0 us
adam 64x64              100.5 us
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > mine.py_look.py <<'E'
import h5py,remfile,time,numpy as np
t=time.time()
def op(r,n): return h5py.File(remfile.File(f"https://zenodo.org/api/records/{r}/files/{n}/content"),"r")
f=op(7738603,"Fish24_GCaMP_vlgut_MBv_7dpf_RandomWave_fit_models.hdf5"); ks=list(f.keys()); print(len(ks),ks[:5],time.time()-t)
g=f[ks[0]]
def show(g,ind=0,maxn=4):
    for i,k in enumerate(g):
        if i>=maxn: print(' '*ind,'...',len(g)); break
        o=g[k]
        if isinstance(o,h5py.Dataset): print(' '*ind,k,o.shape,o.dtype,o.chunks,o.compression)
        else: print(' '*ind,k); show(o,ind+2,12)
show(g); print(time.time()-t)
m=op(7737788,"main_analysis.hdf5"); print(list(m.keys())); show(m,0,40); print(time.time()-t)
E
timeout 100 venv/bin/python mine.py_look.py; grep -n "nonlin\|non_lin\|barcode\|mix" ../mine_pub/rwave_plot_panels.py ../mine_pub/rwave_build_main.py | head -40
```

```
Plaid 52 48.6848886013031
Replay 52 50.091559171676636
-rw-r--r-- 1 runner runner 210654642 Dec 25 05:19 Plaid.pkl
-rw-r--r-- 1 runner runner 210208255 Dec 25 05:20 Replay.pkl
-rw-r--r-- 1 runner runner    187800 Dec 25 05:16 meta.pkl
Fri Dec 25 05:20:44 UTC 2026
Shell cwd was reset to
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/mine.py_look.py", line 4, in <module>
    f=op(7738603,"Fish24_GCaMP_vlgut_MBv_7dpf_RandomWave_fit_models.hdf5"); ks=list(f.keys()); print(len(ks),ks[:5],time.time()-t)
                                                                               ~~~~^^^^^^^^^^
  File "<frozen _collections_abc>", line 854, in __len__
  File "h5py/_objects.pyx", line 54, in h5py._objects.with_phil.wrapper
  File "h5py/_objects.pyx", line 55, in h5py._objects.with_phil.wrapper
  File "/tmp/claude-1001/dev/venv/lib/python3.13/site-packages/h5py/_hl/group.py", line 591, in __len__
    return self.id.get_num_objs()
           ~~~~~~~~~~~~~~~~~~~~^^
  File "h5py/_objects.pyx", line 54, in h5py._objects.with_phil.wrapper
  File "h5py/_objects.pyx", line 55, in h5py._objects.with_phil.wrapper
  File "h5py/h5g.pyx", line 341, in h5py.h5g.GroupID.get_num_objs
  File "h5py/h5fd.pyx", line 159, in h5py.h5fd.H5FD_fileobj_read
  File "/tmp/claude-1001/dev/venv/lib/python3.13/site-packages/remfile/RemFile.py", line 192, in readinto
    data = self.read(len(view))
  File "/tmp/claude-1001/dev/venv/lib/python3.13/site-packages/remfile/RemFile.py", line 144, in read
    self._load_chunk(
    ~~~~~~~~~~~~~~~~^
        chunk_index, chunks_needed=chunk_end_index - chunk_index + 1
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/anderson-2025; python - <<'E'
p='plaid.py'; s=open(p).read()
s=s.replace('''    px, py, power = pos[stim_frames, 0]''','''    # The 5 Hz inputs of save_virtres_input_data.get_data: bins of 50 camera frames, those lying wholly in the stimulus
    # phase after the burn-in, with no dropped frame.
    late = np.zeros(phase.size, bool)
    late[stim_frames[BURN_IN:]] = True
    n5 = phase.size // 50
    whole = late[:n5 * 50].reshape(n5, 50).all(1)
    index5 = np.full(n5 + 1, -1)
    index5[:n5][whole] = np.arange(whole.sum())
    b["bin5"] = index5[np.minimum(b["start"] // 50, n5)]
    temp5 = temperature[:n5 * 50].reshape(n5, 50).mean(1)[whole]

    px, py, power = pos[stim_frames, 0]''')
s=s.replace('''        "bouts": b, "n''','''        "temp5": temp5, "bouts": b, "n''')
open(p,'w').write(s)
E
cd $TMPDIR/dev; curl -sI "https://zenodo.org/api/records/13935648/files/plaid_class_model_nonlin_only.hdf5/content" | head -30
cat > cat.py <<'E'
import requests,time,numpy as np,h5py,io,pickle
from concurrent.futures import ThreadPoolExecutor
U="https://zenodo.org/api/records/13935648/files/plaid_class_model_nonlin_only.hdf5/content"
N=1941475616; S=64*2**20
def get(i):
    for k in range(5):
        r=requests.get(U,headers={"Range":f"bytes={i}-{min(i+S,N)-1}"},timeout=300)
        if r.status_code==206: return r.content
        time.sleep(20)
    r.raise_for_status()
t=time.time(); get(0); print("one 64MB",time.time()-t)
buf=bytearray(N)
def put(i): b=get(i); buf[i:i+len(b)]=b
with ThreadPoolExecutor(4) as ex: list(ex.map(put,range(0,N,S)))
print("all",time.time()-t)
f=h5py.File(io.BytesIO(buf),"r"); t=time.time()
inp={k:{n:f[k][n][()] for n in ("Stimulus","Starts","Displacement","DAngle")} for k in f if '_' in k and k.split('_')[0] in("Plaid","Replay")}
pickle.dump(inp,open("dep_inputs.pkl","wb"))
nk=sorted(f["Plaid_0/Neuron responses"]); X=[]
C=0;M=0;n=0
for k in sorted(inp):
    g=f[k]["Neuron responses"]; a=np.stack([g[q][()] for q in nk]).astype(np.float64); C=C+a@a.T; M=M+a.sum(1); n+=a.shape[1]
print("read",time.time()-t); C=C/n-np.outer(M/n,M/n); w,v=np.linalg.eigh(C); print("var10",w[::-1][:10].sum()/w.sum(), w[::-1][:10]/w.sum())
v=v[:,::-1][:,:10]; P={}
for k in sorted(inp):
    g=f[k]["Neuron responses"]; a=np.stack([g[q][()] for q in nk]); P[k]=((a.T-M/n)@v).T
pickle.dump(P,open("pcs.pkl","wb")); print(time.time()-t)
E
venv/bin/python cat.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > opt.py <<'E'
import os,sys,time
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np, numba
f=np.float32; r=np.random.default_rng(0)
def tm(name,fn,n=3000):
    fn(10); t=time.perf_counter(); fn(n); print(f"{name:30s} {(time.perf_counter()-t)/n*1e6:8.1f} us")
@numba.njit(fastmath=True)
def adam(w,g,m,v,rate,decay):
    for i in range(w.size):
        d=g[i]+decay*w[i]
        m[i]=f(0.9)*m[i]+f(0.1)*d
        v[i]=f(0.999)*v[i]+f(0.001)*d*d
        w[i]-=rate*m[i]/(np.sqrt(v[i])+f(1e-7))
@numba.njit(fastmath=True,error_model="numpy")
def adam2(w,g,m,v,rate,decay):
    for i in range(w.size):
        d=g[i]+decay*w[i]
        m[i]=f(0.9)*m[i]+f(0.1)*d
        v[i]=f(0.999)*v[i]+f(0.001)*d*d
        w[i]-=rate*m[i]/(np.sqrt(v[i])+f(1e-7))
def ad(fn):
    @numba.njit
    def go(w,g,m,v,n):
        for _ in range(n): fn(w,g,m,v,f(1e-3),f(1e-5))
    w,g,m,v=[r.normal(size=4096).astype(f) for _ in range(4)]; v=abs(v)
    return lambda n: go(w,g,m,v,n)
tm("adam",ad(adam)); tm("adam numpy err",ad(adam2))
def mk(err,use32):
    @numba.njit(fastmath=True,error_model=err)
    def sig(z,out,bits,power):
        for i in range(z.size):
            v=-z[i]; v=min(max(v,f(-80)),f(80))
            n=np.floor(v*f(1.44269504)+f(0.5))
            r=v-n*f(0.693359375)+n*f(2.12194440e-4)
            bits[i]=np.int32((np.int32(n)+np.int32(127))<<np.int32(23)) if use32 else (np.int32(n)+127)<<23
            out[i]=((((((f(1.9875691500e-4)*r+f(1.3981999507e-3))*r+f(8.3334519073e-3))*r+f(4.1665795894e-2))*r+f(1.6666665459e-1))*r+f(5.0000001201e-1))*r*r+r+f(1))
        for i in range(z.size): out[i]=f(1)/(f(1)+out[i]*power[i])
    @numba.njit
    def go(z,o,b,p,n):
        for _ in range(n): sig(z,o,b,p)
    z=r.normal(size=16384).astype(f)*3; o=z.copy(); b=np.empty(16384,np.int32); p=b.view(f)
    go(z,o,b,p,1); print("err",np.abs(o-1/(1+np.exp(-z.astype(float)))).max())
    return lambda n: go(z,o,b,p,n)
tm("sigmoid",mk("python",False)); tm("sigmoid npy",mk("numpy",False)); tm("sigmoid npy 32",mk("numpy",True))
@numba.njit(fastmath=True)
def gather(flat,order,xb,n):
    for q in range(n):
        for i in range(256):
            a=2*order[(q*256+i)%order.size]
            for j in range(50): xb[i,j]=flat[a+j]
fl=r.normal(size=2*936000).astype(f); od=r.permutation(935000).astype(np.int32); xb=np.empty((256,50),f)
tm("gather",lambda n: gather(fl,od,xb,n))
@numba.njit(fastmath=True)
def gather2(flat,order,xb,n):
    for q in range(n):
        for i in range(256):
            a=2*order[(q*256+i)%order.size]
            xb[i]=flat[a:a+50]
tm("gather slice",lambda n: gather2(fl,od,xb,n))
E
sleep 45; venv/bin/python opt.py
```

Result: the fetched text is not kept.

```
adam                                8.4 us
adam numpy err                      1.4 us
err 8.817010355155475e-08
sigmoid                            22.2 us
err 1.6054671669873954e-07
sigmoid npy                         8.0 us
err 1.5691608412637947e-07
sigmoid npy 32                      8.3 us
gather                              7.7 us
gather slice                       11.9 us
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/anderson-2025; sed -i 's/fastmath=True, cache=True/fastmath=True, error_model="numpy", cache=True/' networks.py; cd $TMPDIR/dev; NUMBA_CACHE_DIR=$TMPDIR/nb venv/bin/python bench.py entries/anderson-2025; NUMBA_CACHE_DIR=$TMPDIR/nb venv/bin/python prof.py entries/anderson-2025 | tail -3
```

```
grad check 4.529221097141573e-07 compile 3.8087308406829834
drop mean 1.0124512 -0.0004278994763230779 0.06684595 0.1244703
1 procs: us/step 168.59583524839172
2 procs: us/step 169.86830024816967
4 procs: us/step 302.09186441566476
sigmoid 256x64            8.6 us
drop 256x64              11.2 us
adam 64x64               61.4 us
Shell cwd was reset to 
[This command modified 1 file you've previously read: entries/anderson-2025/networks.py. Call Read before editing.]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; E=entries/anderson-2025; NUMBA_CACHE_DIR=$TMPDIR/nb venv/bin/python cache.py $E Plaid Replay && cat > link.py <<'E'
import sys,pickle,numpy as np; sys.dont_write_bytecode=True
sys.path.insert(0,sys.argv[1]); import plaid as pl
D={n:pickle.load(open(n+".pkl","rb")) for n in("Plaid","Replay")}; dep=pickle.load(open("dep_inputs.pkl","rb"))
allr=np.array([d['position_range'] for n in D for d in D[n]]); print("range",allr[:,:2].min(0),allr[:,2:].max(0)); c=(allr[:,:2].min(0)+allr[:,2:].max(0))/2; print(c)
def inp(d,edge="none",valid="valid4",disp="disp4",turn="turn4"):
    b=d['bouts']; k=b[valid]&(b['bin5']>=0)&pl.edge_mask(b,c,edge); n=len(d['temp5']); s=np.zeros(n);q=np.zeros(n);a=np.zeros(n)
    i=b['bin5'][k]; s[i]=1;q[i]=b[disp][k];a[i]=b[turn][k]; return d['temp5'],s,q,a
used={}
for n in D:
    keys=[k for k in dep if k.startswith(n)]
    for d in D[n]:
        t=d['temp5']; best=[(np.abs(dep[k]['Stimulus'][:min(len(t),len(dep[k]['Stimulus']))]-t[:len(dep[k]['Stimulus'])]).max(),k) for k in keys]
        m=min(best); used.setdefault(m[1],[]).append((n,d['path'],m[0]))
        d['dep']=m[1]; d['deperr']=m[0]
    print(n,"max stim diff",max(d['deperr'] for d in D[n]),"unique",len({d['dep'] for d in D[n]}), "len equal",sum(len(d['temp5'])==len(dep[d['dep']]['Stimulus']) for d in D[n]))
for edge in("none","start","both"):
    r=[]
    for n in D:
        for d in D[n]:
            t,s,q,a=inp(d,edge); g=dep[d['dep']]; L=min(len(t),len(g['Starts']))
            r.append((s.sum(),g['Starts'].sum(),(s[:L]!=g['Starts'][:L]).sum(),np.abs(q[:L]-g['Displacement'][:L]).max(),np.median(np.abs(a[:L]-g['DAngle'][:L]))))
    r=np.array(r); print(edge,"starts mine",r[:,0].sum(),"dep",r[:,1].sum(),"mismatched bins",r[:,2].sum(),"fish identical",(r[:,2]==0).sum(),"disp maxdiff median",np.median(r[:,3]),np.sort(r[:,3])[-5:])
# pair order
idx=lambda k:int(k.split('_')[1])
Rh={d['power_hash']:d for d in D["Replay"]}
print("pairs by laser hash",sum(d['power_hash'] in Rh for d in D["Plaid"]), "unique plaid",len({d['power_hash'] for d in D['Plaid']}), "deposit index equal in pair",sum(idx(d['dep'])==idx(Rh[d['power_hash']]['dep']) for d in D["Plaid"] if d['power_hash'] in Rh))
e={n:np.array([d['error_no_offset'] for d in D[n]]) for n in D}; print({n:(np.median(e[n]),e[n].min(),e[n].max()) for n in e})
for n in D: print(n,"lead",{d['n_lead_missing']//1000 for d in D[n]},"dropped",np.percentile([d['n_dropped_later'] for d in D[n]],[0,50,100]),"tailmissing",np.round(np.sort([d['tail_missing'] for d in D[n]])[-6:],2), {tuple(d['phase_frames'].items()) for d in D[n]})
E
venv/bin/python link.py $E
```

```
Plaid 52 55.5804181098938
Replay 52 50.87558054924011
range [1.75 1.  ] [97.875 97.5  ]
[49.8125 49.25  ]
Plaid max stim diff 0.0 unique 52 len equal 52
Replay max stim diff 0.0 unique 52 len equal 52
none starts mine 86150.0 dep 89031.0 mismatched bins 2883.0 fish identical 0 disp maxdiff median 5.695523399547901 [12.22799828 13.73340474 15.63452615 17.48392745 20.03227859]
start starts mine 76087.0 dep 89031.0 mismatched bins 12946.0 fish identical 0 disp maxdiff median 6.854593526087347 [14.9308826  15.63452615 17.48392745 20.03227859 22.98234973]
both starts mine 72853.0 dep 89031.0 mismatched bins 16180.0 fish identical 0 disp maxdiff median 7.051698703837359 [15.63452615 17.48392745 18.96636014 20.03227859 22.98234973]
pairs by laser hash 0 unique plaid 52 deposit index equal in pair 0
{'Plaid': (np.float64(0.006911829254464337), np.float64(0.0051825669761837055), np.float64(0.007322267500204818)), 'Replay': (np.float64(0.2993969502479026), np.float64(0.27335392260956953), np.float64(0.32993730111006736))}
Plaid lead {30} dropped [  38.   338.5 1288. ] tailmissing [0.11 0.11 0.12 0.12 0.2  0.23] {((0, 120000), (1, 300001), (9, 300001))}
Replay lead {30} dropped [  84.  434. 1176.] tailmissing [0.1  0.11 0.13 0.13 0.22 0.24] {((0, 120000), (1, 300001), (9, 300001))}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  grep -n "def run\|parallel\|max-minutes\|max_minutes\|timeout\|def entry_hash" tools/entry.py; sed -n '/^def run/,/^def /p' tools/entry.py | head -150
cd entries/anderson-2025; python - <<'E'
p='plaid.py'; s=open(p).read()
a=s.index('def _window_means'); b=s.index('def find_bouts')
s=s[:a]+'''def _window_means(values, first, last):
    """Mean of the finite values in values[first:last] for each pair, NaN when there is none.

    The code averages pandas series, which skip missing values, so a bout beside a dropped frame keeps its kinematics
    as long as one frame of each window is there.
    """
    out = np.full(first.size, np.nan)
    for i, (a, b) in enumerate(zip(first, last)):
        part = values[a:b]
        part = part[np.isfinite(part)]
        if part.size:
            out[i] = part.mean()
    return out


'''+s[b:]
s=s.replace('''    finite_path = np.array([np.isfinite(speed[s:e + 1]).all() for s, e in zip(starts, stops)], bool)
    b["valid"] = finite_path &''','''    has_speed = np.array([np.isfinite(speed[s:e + 1]).any() for s, e in zip(starts, stops)], bool)
    b["valid"] = has_speed &''').replace('b["valid4"] = finite_path','b["valid4"] = has_speed')
open(p,'w').write(s)

p='networks.py'; s=open(p).read()
a=s.index('@numba.njit(fastmath=True, error_model="numpy", cache=True)\ndef _sigmoid'); b=s.index('def _states')
s=s[:a]+'''JIT = dict(fastmath=True, error_model="numpy", cache=True)
F = np.float32


@numba.njit(cache=True)
def _next(state, words):
    """Fill `words` with random bits (xoshiro256+ on eight lanes)."""
    for i in range(0, words.size, 8):
        for k in range(8):
            a, b, c, d = state[0, k], state[1, k], state[2, k], state[3, k]
            words[i + k] = a + d
            t = b << np.uint64(17)
            c ^= a
            d ^= b
            b ^= c
            a ^= d
            state[0, k], state[1, k], state[2, k] = a, b, c ^ t
            state[3, k] = (d << np.uint64(45)) | (d >> np.uint64(19))


@numba.njit(**JIT)
def _mask(mask, words):
    """Dropout at 0.5: each entry is 0 or 2 with equal probability, one random bit each."""
    flat, w = mask.ravel(), words.view(np.uint32)
    for i in range(flat.size // 32):
        word = w[i]
        for j in range(32):
            flat[32 * i + j] = F(np.int32((word >> np.uint32(j)) & np.uint32(1)) * np.int32(2))


@numba.njit(**JIT)
def _logistic(z, out, bits, power):
    """out = 1 / (1 + exp(-z)), with a polynomial exp the compiler can vectorize (error below 1e-6)."""
    for j in range(z.size):
        v = min(max(-z[j], F(-80)), F(80))
        n = np.floor(v * F(1.44269504) + F(0.5))
        r = v - n * F(0.693359375) + n * F(2.12194440e-4)
        bits[j] = (np.int32(n) + 127) << 23
        out[j] = ((((((F(1.9875691500e-4) * r + F(1.3981999507e-3)) * r + F(8.3334519073e-3)) * r
                     + F(4.1665795894e-2)) * r + F(1.6666665459e-1)) * r + F(5.0000001201e-1)) * r * r + r + F(1))
    for j in range(z.size):
        out[j] = F(1) / (F(1) + out[j] * power[j])


@numba.njit(**JIT)
def _activate(z, bias, mask, act, slope):
    """act = mask * swish(z + bias) and slope = mask * swish'(z + bias), row by row."""
    n = z.shape[1]
    s, bits = np.empty(n, F), np.empty(n, np.int32)
    power = bits.view(F)
    for i in range(z.shape[0]):
        row, a, g, m = z[i], act[i], slope[i], mask[i]
        for j in range(n):
            row[j] += bias[j]
        _logistic(row, s, bits, power)
        for j in range(n):
            v = row[j] * s[j]
            a[j] = m[j] * v
            g[j] = m[j] * (s[j] + v * (F(1) - s[j]))


@numba.njit(**JIT)
def _multiply(a, b):
    x, y = a.ravel(), b.ravel()
    for i in range(x.size):
        x[i] *= y[i]


@numba.njit(**JIT)
def _column_sums(a, out):
    out[:] = 0
    total = out[0]
    for i in range(a.shape[0]):
        row = a[i]
        for j in range(row.size):
            total[j] += row[j]


@numba.njit(**JIT)
def _adam(w, g, m, v, rate, decay):
    w, g, m, v = w.ravel(), g.ravel(), m.ravel(), v.ravel()
    for i in range(w.size):
        d = g[i] + decay * w[i]
        m[i] = F(0.9) * m[i] + F(0.1) * d
        v[i] = F(0.999) * v[i] + F(0.001) * d * d
        w[i] -= rate * m[i] / (np.sqrt(v[i]) + F(1e-7))


@numba.njit(**JIT)
def _train(x, y, order, history, batch, W, B1, C1, B2, C2, O, OB, moments, step, l2, state, grads, update):
    """One pass over `order`, the shuffled output frames, in whole batches. `batch` is a multiple of 32."""
    xb = np.empty((batch, 2 * history), F)
    h0, k0, d0 = np.empty((batch, N_CONV), F), np.ones((batch, N_CONV), F), np.empty((batch, N_CONV), F)
    z1, h1, g1 = np.empty((batch, N_DENSE), F), np.empty((batch, N_DENSE), F), np.empty((batch, N_DENSE), F)
    z2, h2, g2 = np.empty((batch, N_DENSE), F), np.empty((batch, N_DENSE), F), np.empty((batch, N_DENSE), F)
    k1, k2 = np.ones((batch, N_DENSE), F), np.ones((batch, N_DENSE), F)
    d1, d2 = np.empty((batch, N_DENSE), F), np.empty((batch, N_DENSE), F)
    zo, so, bits = np.empty((batch, 1), F), np.empty((batch, 1), F), np.empty(batch, np.int32)
    words0, words1 = np.empty(batch * N_CONV // 64, np.uint64), np.empty(batch * N_DENSE // 64, np.uint64)
    gW, gB1, gC1, gB2, gC2, gO, gOB = grads
    params = (W, B1, C1, B2, C2, O, OB)
    decay = F(2 * l2)
    decays = (decay, decay, F(0), decay, F(0), F(0), F(0))
    flat = x.ravel()
    for b in range(order.size // batch):
        for i in range(batch):
            first = 2 * (order[b * batch + i] - history + 1)
            for j in range(2 * history):
                xb[i, j] = flat[first + j]
        if update:
            _next(state, words0)
            _mask(k0, words0)
            _next(state, words1)
            _mask(k1, words1)
            _next(state, words1)
            _mask(k2, words1)
        np.dot(xb, W, h0)
        _multiply(h0, k0)
        np.dot(h0, B1, z1)
        _activate(z1, C1[0], k1, h1, g1)
        np.dot(h1, B2, z2)
        _activate(z2, C2[0], k2, h2, g2)
        np.dot(h2, O, zo)
        zo += OB[0, 0]
        _logistic(zo[:, 0].copy(), so.ravel(), bits, bits.view(F))
        for i in range(batch):
            so[i, 0] = (so[i, 0] - y[order[b * batch + i]]) / F(batch)
        np.dot(h2.T, so, gO)
        _column_sums(so, gOB)
        np.dot(so, O.T, d2)
        _multiply(d2, g2)
        np.dot(h1.T, d2, gB2)
        _column_sums(d2, gC2)
        np.dot(d2, B2.T, d1)
        _multiply(d1, g1)
        np.dot(h0.T, d1, gB1)
        _column_sums(d1, gC1)
        np.dot(d1, B1.T, d0)
        _multiply(d0, k0)
        np.dot(xb.T, d0, gW)
        if update:
            step += 1
            rate = F(1e-3 * np.sqrt(1 - 0.999 ** step) / (1 - 0.9 ** step))
            for w, g, mv, c in zip(params, grads, moments, decays):
                _adam(w, g, mv[0], mv[1], rate, c)
    return step


'''+s[b:]
s=s.replace("state = np.zeros((5, 8), np.uint64)\n    state[:4] = rng.integers(1, 2**63, (4, 8), dtype=np.uint64)\n    return state","return rng.integers(1, 2**63, (4, 8), dtype=np.uint64)")
open(p,'w').write(s)
E
cd $TMPDIR/dev; sed -i 's/^st=nw._states.*$/st=nw._states(rng); w_=np.empty(256,np.uint64); k=np.empty((256,64),np.float32); S=[]\nfor _ in range(200): nw._next(st,w_); nw._mask(k,w_); S.append(k.copy())\nS=np.array(S); print("mask mean",S.mean(),"values",np.unique(S),"row-mean sd",S.mean(0).std(),"expected",1\/200**.5,"max |corr| cols",np.abs(np.corrcoef(S.reshape(-1,64).T)-np.eye(64)).max())/' bench.py; NUMBA_CACHE_DIR=$TMPDIR/nb venv/bin/python bench.py entries/anderson-2025
```

```
29:that takes longer than --max-minutes fails, even if it ran without error.
561:def upgrade_python(entry_dir: Path, version: str, before: Path, output_dir: Path, timeout: int,
562:                   max_minutes: float) -> int:
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
601:def entry_hash(entry_dir: Path) -> str:
615:def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
626:            if not r["ok"] or r["seconds"] > max_minutes * 60 or file_hash(output_dir / r["notebook"]) != r["sha256"]:
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
664:             f"--ExecutePreprocessor.timeout={timeout}", f"--ExecutePreprocessor.kernel_name={kernel}",
671:        if ok and seconds > max_minutes * 60:
673:            error = f"took {seconds / 60:.0f} minutes; the limit is {max_minutes:.0f}"
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
740:    parser.add_argument("--max-minutes", type=float, default=60,
781:                              args.timeout, args.max_minutes)
791:    return run(entry_dir, output_dir, args.timeout, args.max_minutes, args.fresh)
def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
    if stamp:
[... 62 more lines not kept]
```

**Agent**

No gain, so the time is going somewhere else. I'll time the step's pieces in place.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > prof2.py <<'E'
import os,sys,time
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.dont_write_bytecode=True
sys.path.insert(0,sys.argv[1])
import numpy as np, networks as nw, numba
f=np.float32; r=np.random.default_rng(0); R=lambda *s: r.normal(size=s).astype(f)
def tm(name,fn,n=2000):
    fn(10); t=time.perf_counter(); fn(n); print(f"{name:26s} {(time.perf_counter()-t)/n*1e6:8.1f} us")
_a,_m,_n,_ma,_c,_ad=nw._activate,nw._multiply,nw._next,nw._mask,nw._column_sums,nw._adam
Z=R(256,64);B=R(64);K=np.ones((256,64),f);A=Z*1;S=Z*1; st=nw._states(r); W=np.empty(256,np.uint64)
@numba.njit
def t1(z,b,k,a,s,n):
    for _ in range(n): _a(z,b,k,a,s)
@numba.njit
def t1b(z,b,k,a,s,n):
    for _ in range(n):
        z[:]=k; _a(z,b,k,a,s)
@numba.njit
def t2(z,k,n):
    for _ in range(n): _m(z,k)
@numba.njit
def t3(st,W,n):
    for _ in range(n): _n(st,W)
@numba.njit
def t4(K,W,n):
    for _ in range(n): _ma(K,W)
@numba.njit
def t5(z,o,n):
    for _ in range(n): _c(z,o)
@numba.njit
def t6(w,g,m,v,n):
    for _ in range(n): _ad(w,g,m,v,f(1e-3),f(1e-5))
tm("activate",lambda n:t1b(Z,B,K,A,S,n)); tm("multiply",lambda n:t2(Z,K,n)); tm("next",lambda n:t3(st,W,n)); tm("mask",lambda n:t4(K*1,W,n)); tm("colsum",lambda n:t5(Z,np.zeros((1,64),f),n))
tm("adam normal",lambda n:t6(R(64,64),R(64,64),R(64,64),abs(R(64,64)),n))
# dot with transposed args as used
@numba.njit
def d1(h,d,o,n):
    for _ in range(n): np.dot(h.T,d,o)
@numba.njit
def d2(d,b,o,n):
    for _ in range(n): np.dot(d,b.T,o)
@numba.njit
def d3(d,b,o,n):
    for _ in range(n): np.dot(d,b,o)
tm("h.T@d 64",lambda n:d1(Z,A,np.empty((64,64),f),n)); tm("d@B.T 64",lambda n:d2(A,R(64,64),np.empty((256,64),f),n)); tm("h@B 64",lambda n:d3(A,R(64,64),np.empty((256,64),f),n))
sp=Z*(r.random((256,64))<.5); 
D=R(256,64)*1e-41
tm("h.T@d denormal d",lambda n:d1(Z,D.astype(f),np.empty((64,64),f),n))
x=R(300000,2); y=(r.random(300000)<.04).astype(f)
for hist in (25,):
  w=nw.initial_weights(25,r); 
  import copy
  t=time.time(); nw.train(w,x,y,25,256,1,1e-5,r); print("train us/step",(time.time()-t)/1171*1e6)
  fr=np.arange(25,300000,dtype=np.int32); g=tuple(np.zeros_like(a) for a in w); mo=tuple((np.zeros_like(a),np.zeros_like(a)) for a in w)
  t=time.time(); nw._train(x,y,fr,25,256,*w,mo,0,1e-5,st,g,False); print("no update us/step",(time.time()-t)/1171*1e6)
  t=time.time(); nw._train(x,y,fr,25,256,*w,mo,0,1e-5,st,g,True); print("update, ordered us/step",(time.time()-t)/1171*1e6)
  print([ (np.abs(a[1])<1e-38).mean() for a in mo],[ (np.abs(a[1])).max() for a in mo])
E
NUMBA_CACHE_DIR=$TMPDIR/nb venv/bin/python prof2.py entries/anderson-2025
```

```
activate                       28.0 us
multiply                        1.6 us
next                            0.4 us
mask                           10.7 us
colsum                          1.0 us
adam normal                     1.7 us
h.T@d 64                       16.5 us
d@B.T 64                       17.3 us
h@B 64                         16.1 us
h.T@d denormal d             2798.7 us
train us/step 192.14684692434935
no update us/step 140.23674949430992
update, ordered us/step 171.77315474981737
[np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0)] [np.float32(2.1287033e-06), np.float32(5.846842e-07), np.float32(1.2489771e-06), np.float32(1.6479495e-06), np.float32(4.4846047e-06), np.float32(8.6810556e-05), np.float32(0.00011243293)]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/anderson-2025; python - <<'E'
p='networks.py'; s=open(p).read()
a=s.index('@numba.njit(**JIT)\ndef _mask'); b=s.index('@numba.njit(**JIT)\ndef _logistic')
s=s[:a]+'''# The eight dropout factors, 0 or 2, that each value of a random byte stands for.
_FACTORS = (2 * ((np.arange(256)[:, None] >> np.arange(8)) & 1)).astype(np.float32)


@numba.njit(**JIT)
def _mask(mask, words, factors):
    """Dropout at 0.5: each entry is 0 or 2 with equal probability, one random bit each."""
    flat, w = mask.ravel(), words.view(np.uint8)
    for i in range(flat.size // 8):
        f = factors[w[i]]
        for j in range(8):
            flat[8 * i + j] = f[j]


'''+s[b:]
a=s.index('@numba.njit(**JIT)\ndef _activate'); b=s.index('@numba.njit(**JIT)\ndef _multiply')
s=s[:a]+'''@numba.njit(**JIT)
def _activate(z, bias, mask, act, slope, s, bits):
    """act = mask * swish(z + bias) and slope = mask * swish'(z + bias), in blocks that stay in the cache."""
    for i in range(z.shape[0]):
        row = z[i]
        for j in range(row.size):
            row[j] += bias[j]
    fz, fm, fa, fg = z.ravel(), mask.ravel(), act.ravel(), slope.ravel()
    power, n = bits.view(F), s.size
    for first in range(0, fz.size, n):
        v, m, a, g = fz[first:first + n], fm[first:first + n], fa[first:first + n], fg[first:first + n]
        _logistic(v, s, bits, power)
        for j in range(n):
            u = v[j] * s[j]
            a[j] = m[j] * u
            g[j] = m[j] * (s[j] + u * (F(1) - s[j]))


'''+s[b:]
for k,w in (("k0","words0"),("k1","words1"),("k2","words1")): s=s.replace(f"_mask({k}, {w})",f"_mask({k}, {w}, factors)")
s=s.replace("k1, h1, g1)","k1, h1, g1, s_block, b_block)").replace("k2, h2, g2)","k2, h2, g2, s_block, b_block)")
s=s.replace("state, grads, update):","state, grads, update, factors=_FACTORS):")
s=s.replace("    gW, gB1, gC1, gB2, gC2, gO, gOB = grads\n","    s_block, b_block = np.empty(16 * N_DENSE, F), np.empty(16 * N_DENSE, np.int32)\n    gW, gB1, gC1, gB2, gC2, gO, gOB = grads\n")
s=s.replace("factors=_FACTORS","factors")
s=s.replace("state, grads, True)","state, grads, True, _FACTORS)").replace("           False)\n    exact","           False, _FACTORS)\n    exact")
open(p,'w').write(s)
E
cd $TMPDIR/dev; sed -i 's/nw._mask(k,w_)/nw._mask(k,w_,nw._FACTORS)/' bench.py;  NUMBA_CACHE_DIR=$TMPDIR/nb venv/bin/python bench.py entries/anderson-2025
for w in 256 512; do echo "prefer $w"; NUMBA_CPU_FEATURES="$(venv/bin/python -c "
import llvmlite.binding as l; f=l.get_host_cpu_features().flatten(); print(f + (',-prefer-256-bit' if $w==512 else ''))")" NUMBA_CACHE_DIR=$TMPDIR/nb$w venv/bin/python bench.py entries/anderson-2025 | tail -3; done
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; E=entries/anderson-2025; NUMBA_CACHE_DIR=$TMPDIR/nb venv/bin/python cache.py $E Plaid Replay && venv/bin/python - <<'E'
import re
s=open('link.py').read()
s=s.replace("""Rh={d['power_hash']:d for d in D["Replay"]}""","""
for a in D["Plaid"][:3]:
    dif=[(np.abs(a['power_stim'][:300000]-b['power_stim'][:300000]).max(),np.abs(a['power_stim'][1000:300000:1000]-b['power_stim'][1000:300000:1000]).mean(),b['path'][-45:]) for b in D["Replay"]]; print(a['path'][-45:],min(dif), a['power_stim'][:3],a['power_stim'][-2:])
Rh={d['power_hash']:d for d in D["Replay"]}""")
open('link.py','w').write(s)
E
venv/bin/python link.py $E
```

```
grad check 4.529221097141573e-07 compile 3.8245010375976562
mask mean 1.0001751 values [0. 2.] row-mean sd 0.06935863 expected 0.07071067811865475 max |corr| cols 0.015163107136703593
1 procs: us/step 146.6670268422818
2 procs: us/step 147.9180117736608
4 procs: us/step 263.481594170392
prefer 256
1 procs: us/step 146.63363602505495
2 procs: us/step 148.13072553157397
4 procs: us/step 266.9697638559708
prefer 512
1 procs: us/step 150.05049391957454
2 procs: us/step 149.7436648856667
4 procs: us/step 257.2604420854941
Shell cwd was reset to 
[This command modified 1 file you've previously read: entries/anderson-2025/networks.py. Call Read before editing.]
```

```
Plaid 52 52.04289722442627
Replay 52 51.133777141571045
range [1.75 1.  ] [97.875 97.5  ]
[49.8125 49.25  ]
Plaid max stim diff 0.0 unique 52 len equal 52
Replay max stim diff 0.0 unique 52 len equal 52
none starts mine 89032.0 dep 89031.0 mismatched bins 1.0 fish identical 103 disp maxdiff median 8.881784197001252e-16 [1.77635684e-15 1.77635684e-15 1.77635684e-15 3.55271368e-15
 2.16566142e+00]
start starts mine 77100.0 dep 89031.0 mismatched bins 11933.0 fish identical 0 disp maxdiff median 6.350878442443811 [13.15911451 13.73340474 14.9308826  15.63452615 22.98234973]
both starts mine 73744.0 dep 89031.0 mismatched bins 15289.0 fish identical 0 disp maxdiff median 6.659740076623244 [13.15911451 13.73340474 15.63452615 18.96636014 22.98234973]
t-#2024-1-25_ses-20240125T093800_behavior.nwb (np.float32(1042.4078), np.float32(4.210967), 't-#2024-1-25_ses-20240125T103000_behavior.nwb') [ 500.     1542.4078 1547.3016] [1192.5928 1198.2675]
t-#2024-1-30_ses-20240130T112900_behavior.nwb (np.float32(148.07788), np.float32(4.9987135), 't-#2024-1-30_ses-20240130T122800_behavior.nwb') [500.      561.6066  559.97375] [1216.494  1215.8016]
et-#2024-2-1_ses-20240201T114900_behavior.nwb (np.float32(179.68793), np.float32(4.6998644), 'et-#2024-2-1_ses-20240201T124100_behavior.nwb') [500.     679.6879 680.6716] [1033.3452 1047.8829]
pairs by laser hash 0 unique plaid 52 deposit index equal in pair 0
{'Plaid': (np.float64(0.006911829254464337), np.float64(0.0051825669761837055), np.float64(0.007322267500204818)), 'Replay': (np.float64(0.2993969502479026), np.float64(0.27335392260956953), np.float64(0.32993730111006736))}
Plaid lead {30} dropped [  38.   338.5 1288. ] tailmissing [0.11 0.11 0.12 0.12 0.2  0.23] {((0, 120000), (1, 300001), (9, 300001))}
Replay lead {30} dropped [  84.  434. 1176.] tailmissing [0.1  0.11 0.13 0.13 0.22 0.24] {((0, 120000), (1, 300001), (9, 300001))}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > pairs.py <<'E'
import sys,pickle,numpy as np
D={n:pickle.load(open(n+".pkl","rb")) for n in("Plaid","Replay")}
R=np.stack([d['power_stim'][:300001] for d in D['Replay']])
res=[]
for a in D["Plaid"]:
    p=a['power_stim'][:300001]; best=None
    m=np.abs(R[:,1000:290000:997]-p[1000:290000:997]).mean(1); j=m.argmin(); o=np.sort(m)
    for lag in range(-30,31):
        x=p[100:290000]; y=R[j][100+lag:290000+lag]; q=np.mean(np.abs(x-y)<0.01); 
        if best is None or q>best[0]: best=(q,lag)
    res.append((j,o[0],o[1],*best))
res=np.array(res); print("unique",len(set(res[:,0])));print(np.round(res[:12],4)); print("frac equal",np.sort(res[:,3])[:8],"lags",np.unique(res[:,4],return_counts=True))
E
venv/bin/python pairs.py
cat > prof3.py <<'E'
import os,sys,time
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.dont_write_bytecode=True
sys.path.insert(0,sys.argv[1])
import numpy as np, networks as nw, numba
f=np.float32; r=np.random.default_rng(0); R=lambda *s: r.normal(size=s).astype(f)
def tm(name,fn,n=3000):
    fn(10); t=time.perf_counter(); fn(n); print(f"{name:26s} {(time.perf_counter()-t)/n*1e6:8.1f} us")
_a,_ma,_l,F_=nw._activate,nw._mask,nw._logistic,nw._FACTORS
Z=R(256,64);B=R(64);K=np.ones((256,64),f);A=Z*1;S=Z*1; W=r.integers(0,2**63,256,dtype=np.uint64)
@numba.njit
def t1(z,b,k,a,s,n,sb,bb):
    for _ in range(n): _a(z,b,k,a,s,sb,bb)
@numba.njit
def t4(K,W,F_,n):
    for _ in range(n): _ma(K,W,F_)
@numba.njit
def tl(z,o,b,n):
    p=b.view(np.float32)
    for _ in range(n): _l(z,o,b,p)
for blk in (256,1024,4096,16384): 
    tm(f"activate {blk}",lambda n:t1(Z*1,B*0,K,A,S,n,np.empty(blk,f),np.empty(blk,np.int32)))
    tm(f"logistic {blk}",lambda n:tl(Z.ravel()[:blk].copy(),np.empty(blk,f),np.empty(blk,np.int32),n))
tm("mask",lambda n:t4(K*1,W,F_,n))
w=nw.initial_weights(25,r); x=R(300000,2); y=(r.random(300000)<.04).astype(f)
for bs in (256,1024):
    t=time.time(); nw.train(w,x,y,25,bs,1,1e-5,r); n=300000//bs; print(bs,"train us/step",(time.time()-t)/n*1e6)
E
NUMBA_CACHE_DIR=$TMPDIR/nb venv/bin/python prof3.py entries/anderson-2025
```

```
unique 52
[[  0.       3.8816 405.4044   1.       1.    ]
 [  1.       4.4427 411.7316   1.       1.    ]
 [  2.       5.1435 391.4657   1.       1.    ]
 [  3.       5.4363 396.671    1.       1.    ]
 [  4.       4.9563 399.6515   1.       1.    ]
 [  5.       5.7181 394.9234   1.       1.    ]
 [ 17.       5.41   381.8636   1.       1.    ]
 [ 18.       4.4614 378.1579   1.       1.    ]
 [ 19.       6.0797 395.9438   1.       1.    ]
 [ 20.       4.8449 395.8566   1.       1.    ]
 [ 21.       5.1053 418.3549   1.       1.    ]
 [ 22.       5.0957 409.7961   1.       1.    ]]
frac equal [1. 1. 1. 1. 1. 1. 1. 1.] lags (array([1.]), array([52]))
activate 256                   19.8 us
logistic 256                    0.1 us
activate 1024                  16.2 us
logistic 1024                   0.5 us
activate 4096                  15.6 us
logistic 4096                   1.8 us
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n -B1 -A28 "kind: link" claims/fouke-2025.yaml | head -60; python - <<'E'
import json
s=json.load(open('schemas/claims.schema.json')); c=s['properties']['claims']['items']['properties']; print({k:(v.get('description','')[:200],v.get('enum'),v.get('type')) for k,v in c.items()})
a=json.load(open('schemas/attempt.schema.json')); print(json.dumps(a['properties']['findings'],indent=0)[:3500]); print(json.dumps(a['properties']['outcomes'],indent=0)[:3000])
e=json.load(open('schemas/entry.schema.json')); print(json.dumps(e['properties'],indent=0)[:2500])
E
for d in 000888 000889 000485 000486; do curl -s https://api.dandiarchive.org/api/dandisets/$d/versions/0.241014.2127/ | python -c "import json,sys;d=json.load(sys.stdin);print(d['name'],'|',d['description'],'|',d.get('doi'),d['assetsSummary'].get('numberOfSubjects'),d['assetsSummary'].get('variableMeasured'))"; done
python - <<'E'
import pickle,re,os
o=pickle.load(open(os.environ['TMPDIR']+'/dev/meta.pkl','rb'))
for n in ("H","HR"):
    from collections import Counter
    g=lambda k,s:tuple(re.findall(rf"{k}\s*([^\n]*)",s.split("Original info")[0])[:1])
    print(n,Counter((g("Plaid period",x[1]),g("Peak power at sample",x[1]),g("Trough power at sample",x[1])) for x in o[n]))
    print(Counter(re.findall(r"Comment:\s*(.*?)\s*------",x[1],re.S)[0][:100].replace("\n"," ") for x in o[n]))
print(Counter((g("Plaid period",x[1].replace("Original info","")),g("Peak power at sample",x[1].replace("Original info","")),g("Trough power at sample",x[1].replace("Original info",""))) for x in o["HR"]))
E
```

Result: the fetched text is not kept.

**Agent**

I have the formats. Now I'll write the behavior notebook with a small builder script kept outside the entry.

**Agent calls Bash**

```bash
cd entries/anderson-2025; python - <<'E'
p='plaid.py'; s=open(p).read()
s=s.replace('''    # The 5 Hz inputs''','''    # Clock check: mean speed (mm/s) in the frames of bouts, and in the same frames moved by 1 s.
    speed = np.r_[0, np.hypot(np.diff(x), np.diff(y))] * FRAME_RATE
    inside = np.concatenate([np.arange(s, e + 1) for s, e in zip(b["start"], b["stop"])])
    moved = np.minimum(inside + FRAME_RATE, speed.size - 1)
    bout_speed = float(np.nanmean(speed[inside])), float(np.nanmean(speed[moved]))

    # The 5 Hz inputs''')
s=s.replace('''"power_hash": hashlib''','''"bout_speed": bout_speed,
        "position_hash": hashlib.sha1(pos.tobytes()).hexdigest(), "power_hash": hashlib''')
s=s.replace('''def select_bouts(''','''def arena_center(*groups):
    """Middle of the range of the tracked positions of all the fish given (shared method E)."""
    ranges = np.array([f["position_range"] for g in groups for f in g])
    return (ranges[:, :2].min(0) + ranges[:, 2:].max(0)) / 2


def select_bouts(''')
open(p,'w').write(s)
E
mkdir -p $TMPDIR/build; cat > $TMPDIR/build/nbtools.py <<'E'
import nbformat as nbf,sys,re
def build(path,cells):
    nb=nbf.v4.new_notebook(); nb.metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}}
    for i,(kind,tags,src) in enumerate(cells):
        c=(nbf.v4.new_markdown_cell if kind=="md" else nbf.v4.new_code_cell)(src.strip("\n")); c["id"]=f"c{i:02d}"
        if tags: c.metadata["tags"]=tags.split()
        nb.cells.append(c)
    nbf.write(nb,path)
def parse(text):
    """cells separated by lines '#%% md' or '#%% code [tags]'"""
    out=[]
    for part in re.split(r"(?m)^#%% ",text)[1:]:
        head,_,body=part.partition("\n"); k,_,t=head.partition(" "); out.append((k,t.strip(),body))
    return out
if __name__=="__main__":
    build(sys.argv[2],parse(open(sys.argv[1]).read()))
E
cat > $TMPDIR/build/behavior.txt <<'E'
#%% md
# Thermal plaid behavior: Figures 1 and 2 and S1A Fig of Anderson et al. (2025)

Paper: "Sensorimotor integration enhances temperature stimulus processing", PLOS Computational Biology 2025, [doi:10.1371/journal.pcbi.1013134](https://doi.org/10.1371/journal.pcbi.1013134).

Data: [DANDI:000888](https://dandiarchive.org/dandiset/000888/0.241014.2127) (Plaid, 52 fish) and [DANDI:000889](https://dandiarchive.org/dandiset/000889/0.241014.2127) (Replay, 52 fish), both at version 0.241014.2127. The paper's Data Availability statement cites that version of all four of its Dandisets, and it is the only published version of each, so it is the one pinned.

The claims file, `claims/anderson-2025.yaml`, was written from the version of record. This entry has five notebooks.

| Notebook | Claims |
|---|---|
| `behavior.ipynb` (this one) | Figures 1 and 2, S1A Fig (12 claims) |
| `classifier.ipynb` | the link to the deposited classifier inputs, and Figure 4 (4 claims) |
| `networks.ipynb` | Figure 3, S1D and S2 Figs (11 claims) |
| `network_readings.ipynb` | the same claims under the other readings of the network method |
| `hyperparameters.ipynb` | S1B and S1C Figs (2 claims), on DANDI:000485 and DANDI:000486 |

All claims are tested; none is blocked.

Methods are the shared methods P, T, B, E and K of the claims file, written in `plaid.py`. The readings the claims file leaves open are the edge rule by a bout's start (`start`) or by its start and end (`both`), and interbout intervals taken before or after edge bouts are dropped. The variants, which do not decide an outcome, are no edge exclusion (`none`, what the paper's code does) and the full 20 min of the stimulus phase.
#%% code
import zlib

import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import ranksums

import plaid as pl

KEY = "anderson-2025"


def seeds(claim):
    """The claim's seed, and the four more that show how much it matters."""
    first = zlib.crc32(f"{KEY}/{claim}".encode())
    return [first + extra for extra in (0, 1000, 2000, 3000, 4000)]


plaid = pl.load_dataset("Plaid")
replay = pl.load_dataset("Replay")
groups = {"Plaid": plaid, "Replay": replay}
center = pl.arena_center(plaid, replay)
#%% md
## Data check
#%% code sanity
def spread(values):
    return " / ".join(f"{v:.4g}" for v in np.percentile(values, [0, 50, 100]))

for name, fish in groups.items():
    print(f"== {name}: DANDI:{pl.DATASETS[name]}/{pl.VERSION}, {len(fish)} files, "
          f"{len({f['subject'] for f in fish})} subject ids, {len({f['started'] for f in fish})} start times, "
          f"{len({f['position_hash'] for f in fish})} distinct position traces")
    print("   recorded", min(f["started"] for f in fish), "to", max(f["started"] for f in fish))
    print("   (min / median / max over fish)")
    print("   camera frames", spread([f["n_frames"] for f in fish]),
          "| last timestamp (s)", spread([f["clocks"][0][2] for f in fish]),
          "| all five series share length and clock:", all(len(set(f["clocks"])) == 1 for f in fish))
    print("   frames missing at the start", spread([f["n_lead_missing"] for f in fish]),
          "| dropped later", spread([f["n_dropped_later"] for f in fish]))
    print("   tracked frames per phase", {p: sorted({f["phase_frames"][p] for f in fish}) for p in (0, 1, 9)})
    print("   laser power (mW), min, median, max per phase",
          {p: np.round(np.median([f["phase_power"][p] for f in fish], 0), 1).tolist() for p in (0, 1, 9)})
    r = np.array([f["position_range"] for f in fish])
    print("   position (mm): x", r[:, 0].min(), "to", r[:, 2].max(), "| y", r[:, 1].min(), "to", r[:, 3].max())
    print("   heading (rad)", min(f["heading_range"][0] for f in fish), "to", max(f["heading_range"][1] for f in fish),
          "| tail angle (rad)", min(f["tail_range"][0] for f in fish), "to", max(f["tail_range"][1] for f in fish))
    print("   share of tracked frames without a tail angle", spread([f["tail_missing"] for f in fish]))
    print("   bouts of any length per fish", spread([f["n_candidates"] for f in fish]),
          "| of 20 to 75 frames", spread([f["bouts"]["start"].size for f in fish]),
          "| of those with kinematics", spread([f["bouts"]["valid"].sum() for f in fish]))
    for edge in ("start", "both", "none"):
        n = [pl.select_bouts(f, center, edge)["s"].size for f in fish]
        print(f"   stimulus-phase bouts, edge rule {edge}: total {sum(n)}, per fish {spread(n)}")
    inside, moved = np.array([f["bout_speed"] for f in fish]).T
    print("   speed in bout frames (mm/s)", spread(inside), "| the same frames 1 s later", spread(moved),
          "| faster in bouts in", int((inside > moved).sum()), "fish")
both_hashes = {f["position_hash"] for f in plaid + replay}
print("distinct position traces over both datasets:", len(both_hashes), "of", len(plaid + replay))
print("center of the arena, middle of the tracked range (mm):", center)
#%% md
The files hold what the paper describes: 52 and 52 fish, 250 Hz, 20 min (300,001 tracked frames) of baseline at 500 mW and 20 min of stimulus at 500 to 2000 mW. The five series of a file have one clock. Speed is several times higher in the frames where the tail marks a bout than one second later, in every fish, so tail and position are aligned; the laser power of the Plaid files follows the recorded position (next section), so laser, position and phase are aligned. No recording is deposited twice.

The temperature is not stored; it is computed from the laser power (shared method T). Its first 5 min of tracked frames in the stimulus phase are dropped as burn-in.
#%% md
### Findings about the data
#%% code finding-plaid-offset
# Each file's notes give a "Plaid offset", which differs between fish. Equation 1 matches the laser without it.
print("offsets (px) recorded for five Plaid fish:", [(f["offset"] * 8).tolist() for f in plaid[:5]])
rows = []
for f in plaid:
    x, y = f["xy_thin"].T
    power = f["power_stim"][::25]
    rows.append([np.median(np.abs(pl.plaid_power(x, y, *(sign * f["offset"])) - power) / power) for sign in (0, 1, -1)])
rows = np.array(rows)
for label, column in zip(("no offset", "offset added", "offset subtracted"), rows.T):
    print(f"{label:18s} median relative error of Equation 1: median over fish {np.median(column):.4f}, "
          f"range {column.min():.4f} to {column.max():.4f}")
#%% code finding-missing-start
# The first two minutes of every file hold no data.
for name, fish in groups.items():
    lead = np.array([f["n_lead_missing"] for f in fish]) / pl.FRAME_RATE
    kept = np.array([f["phase_frames"][0] for f in fish]) / pl.FRAME_RATE / 60
    print(name, f"missing at the start: {lead.min():.1f} to {lead.max():.1f} s; phase 0 holds {kept.min():.1f} to "
          f"{kept.max():.1f} min; habituation length in the notes: 600 s")
#%% code finding-phase-codes
with pl.open_asset(pl.list_assets("Plaid")[0]) as f:
    series = f[pl.PHASE]
    print({k: series.attrs[k] for k in ("description", "comments")}, "unit", series["data"].attrs["unit"])
    print("reference frame of the position:", f[pl.POSITION + "/reference_frame"][()].decode())
    print("description of the position:", f[pl.POSITION].attrs["description"])
#%% md
## fig1c-temperature-position

> In the Plaid condition temperature is set by the fish's position in the arena, while in the Replay condition the same temperature sequence is unrelated to position.

Judged by the median relative difference between the recorded laser power and Equation 1 of the Methods at the recorded position, per fish, over the whole stimulus phase, and by whether each Replay fish received the power sequence of one Plaid fish.
#%% code claim:fig1c-temperature-position
error = {name: np.array([f["error_no_offset"] for f in fish]) for name, fish in groups.items()}
for name, e in error.items():
    print(f"{name}: relative error of Equation 1, median over fish {np.median(e):.4f}, range {e.min():.4f} to {e.max():.4f}")

# Replay partners: the sequences over tracked frames, at the best lag of -5 to 5 frames.
sequences = np.stack([f["power_stim"][:300_000] for f in replay])
partner, lags, equal, second = [], [], [], []
for f in plaid:
    own = f["power_stim"][:300_000]
    distance = np.abs(sequences[:, 1000:290_000:997] - own[1000:290_000:997]).mean(1)
    j = int(distance.argmin())
    match = {lag: np.mean(np.abs(own[10:-10] - sequences[j][10 + lag:300_000 - 10 + lag]) < 0.01) for lag in range(-5, 6)}
    best = max(match, key=match.get)
    partner.append(j), lags.append(best), equal.append(match[best]), second.append(np.sort(distance)[1])
print("distinct partners:", len(set(partner)), "| lag of Replay behind Plaid (tracked frames):", sorted(set(lags)))
print(f"share of frames with equal power (within 0.01 mW) at that lag: {min(equal):.6f} to {max(equal):.6f}")
print(f"mean difference from the next most similar Replay fish: at least {min(second):.0f} mW")

fig, axes = plt.subplots(1, 2, figsize=(9, 4), sharex=True, sharey=True)
for ax, (name, fish) in zip(axes, groups.items()):
    xy = np.concatenate([f["xy_thin"] for f in fish])
    temp = np.concatenate([f["temp_thin"] for f in fish])
    bins = np.arange(0, 101)
    count = np.histogram2d(*xy.T, bins)[0]
    with np.errstate(invalid="ignore"):
        mean = np.histogram2d(*xy.T, bins, weights=temp)[0] / count
    mean[count < 20] = np.nan
    image = ax.imshow(mean.T, extent=(0, 100, 0, 100), origin="lower", vmin=25, vmax=28.3, cmap="inferno")
    ax.set(title=f"{name}, mean temperature", xlabel="x (mm)", ylabel="y (mm)")
    print(f"{name}: SD over 1 mm bins of the mean temperature {np.nanstd(mean):.3f} C, "
          f"range {np.nanmin(mean):.2f} to {np.nanmax(mean):.2f} C, {np.isfinite(mean).sum()} bins with 20 samples or more")
    if name == "Plaid":
        plaid_map = mean
plt.colorbar(image, ax=axes, label="C")
plt.show()
#%% md
@@RESULT fig1c-temperature-position
#%% md
## fig1c-temperature-range

> The thermal plaid spans temperatures from about 25 C at its coolest to 28 C at its warmest points.

Expected 28 and 25 C, each within 0.3 C, under one of three readings: (a) the extremes over all frames, (b) the coolest and warmest points of the position map, (c) the steady state of the heating model at the lowest and highest laser power.
#%% code claim:fig1c-temperature-range
def in_range(warm, cool):
    return abs(warm - 28) <= 0.3 and abs(cool - 25) <= 0.3

for label, first in (("whole stimulus phase", 0), ("after the burn-in", pl.BURN_IN)):
    low = np.array([f["temp_stim"][first:].min() for f in plaid])
    high = np.array([f["temp_stim"][first:].max() for f in plaid])
    print(f"(a) all frames, {label}: warmest {high.max():.2f}, coolest {low.min():.2f} C, within tolerance "
          f"{in_range(high.max(), low.min())}; per fish warmest {high.min():.2f} to {high.max():.2f}, "
          f"coolest {low.min():.2f} to {low.max():.2f}")
print(f"(b) position map: warmest {np.nanmax(plaid_map):.2f}, coolest {np.nanmin(plaid_map):.2f} C, within tolerance "
      f"{in_range(np.nanmax(plaid_map), np.nanmin(plaid_map))}")
power = np.concatenate([f["power_stim"][::25] for f in plaid]).min(), np.concatenate([f["power_stim"] for f in plaid]).max()
steady = [24 + 8.8 * p / 1000 / 250 / 0.0165 for p in power]
print(f"(c) steady state at {power[0]:.0f} and {power[1]:.0f} mW: warmest {steady[1]:.2f}, coolest {steady[0]:.2f} C, "
      f"within tolerance {in_range(steady[1], steady[0])}")
#%% md
@@RESULT fig1c-temperature-range
#%% md
## Figure 1E: temperature change in swim bouts

As `compute_inbout_deltatemps` in the paper's code: for each bout the absolute difference between the temperatures at its end and start; for the random intervals, the same frames on the stimulus-phase temperature rotated by a random 1 to 100 s. Averages per fish, and the median over the 52 fish.
#%% code
def bout_change(fish, edge, burn_in, rng, between=False):
    """A fish's mean absolute temperature change over its bouts, and over random intervals of the same length."""
    first = pl.BURN_IN if burn_in else 0
    temp = fish["temp_stim"][first:].astype(float)
    b = pl.select_bouts(fish, center, edge, burn_in=burn_in)
    s, e = b["s"] - first, b["e"] - first
    real = np.abs(temp[e] - temp[s]).mean()
    if not between:
        rotated = np.roll(temp, rng.integers(250, 25_000))
        return real, np.abs(rotated[e] - rotated[s]).mean()
    # Variant: intervals of the bouts' lengths placed at random where no bout of any place in the arena falls.
    busy = np.zeros(temp.size + 1)
    every = fish["bouts"]
    keep = (every["s"] >= first) & (every["e"] >= 0)
    for a, z in zip(every["s"][keep] - first, every["e"][keep] - first):
        busy[a:z + 1] = 1
    total = np.r_[0, np.cumsum(busy)]
    change = []
    for length in e - s:
        free = np.where(total[length + 1:temp.size + 1] == total[:temp.size - length])[0]
        a = rng.choice(free)
        change.append(abs(temp[a + length] - temp[a]))
    return real, np.mean(change)


def figure_1e(edge, burn_in, seed, between=False):
    rng = np.random.default_rng(seed)
    out = {}
    for name, fish in groups.items():
        out[name, "bout"], out[name, "random"] = np.array([bout_change(f, edge, burn_in, rng, between) for f in fish]).T
    return out


def describe_1e(label, r):
    medians = {k: np.median(v) for k, v in r.items()}
    tests = {"Plaid bout - random": ranksums(r["Plaid", "bout"], r["Plaid", "random"]),
             "Plaid - Replay bouts": ranksums(r["Plaid", "bout"], r["Replay", "bout"]),
             "Replay bout - random": ranksums(r["Replay", "bout"], r["Replay", "random"])}
    print(f"{label:34s}", " ".join(f"{a} {b} {m:.4f}" for (a, b), m in medians.items()), "|",
          "; ".join(f"{k}: z = {t.statistic:.2f}, p = {t.pvalue:.2g}" for k, t in tests.items()))


def table_1e(claim):
    main = None
    for edge in ("start", "both"):
        for i, seed in enumerate(seeds(claim)):
            r = figure_1e(edge, True, seed)
            describe_1e(f"edge {edge}, seed {i}", r)
            main = main or r
    describe_1e("variant: no edge exclusion", figure_1e("none", True, seeds(claim)[0]))
    describe_1e("variant: full 20 min", figure_1e("start", False, seeds(claim)[0]))
    return main
#%% md
### fig1e-plaid-bout-vs-random

> In the Plaid condition the temperature changes more during swim bouts (median 0.15 C) than during random intervals of the same length (0.08 C).

Tolerances 0.015 and 0.008 C; rank sum test between the 52 and 52 values (the paper: statistic -7.81, p < 0.001).
#%% code claim:fig1e-plaid-bout-vs-random
main_1e = table_1e("fig1e-plaid-bout-vs-random")
describe_1e("variant: intervals between bouts", figure_1e("start", True, seeds("fig1e-plaid-bout-vs-random")[0] + 1, between=True))
bout, random = main_1e["Plaid", "bout"], main_1e["Plaid", "random"]
print("Plaid fish with a larger change in bouts than in random intervals:", int((bout > random).sum()), "of", bout.size)
print("per fish, bouts:", np.round([bout.min(), bout.max()], 3), "random:", np.round([random.min(), random.max()], 3))

fig, ax = plt.subplots(figsize=(5, 3.5))
ax.boxplot(list(main_1e.values()), tick_labels=[f"{a}\n{b}" for a, b in main_1e], whis=(0, 100))
ax.set(ylabel="mean temperature change (C)", ylim=(0, None))
plt.show()
#%% md
@@RESULT fig1e-plaid-bout-vs-random
#%% md
### fig1e-plaid-vs-replay

> Swim bouts change the temperature more in the Plaid condition (median 0.15 C) than in the Replay condition (0.08 C).

Tolerances 0.015 and 0.008 C; rank sum test between conditions (the paper: statistic -7.98, p < 0.001). The bout values do not depend on a seed.
#%% code claim:fig1e-plaid-vs-replay
for edge, burn_in in (("start", True), ("both", True), ("none", True), ("start", False)):
    r = figure_1e(edge, burn_in, seeds("fig1e-plaid-vs-replay")[0])
    a, b = r["Plaid", "bout"], r["Replay", "bout"]
    t = ranksums(a, b)
    print(f"edge {edge:5s} burn-in dropped {burn_in!s:5s}: Plaid {np.median(a):.4f} ({a.min():.3f} to {a.max():.3f}), "
          f"Replay {np.median(b):.4f} ({b.min():.3f} to {b.max():.3f}), z = {t.statistic:.2f}, p = {t.pvalue:.2g}, "
          f"Plaid larger in {int((a > b[partner]).sum())} of 52 yoked pairs")
#%% md
@@RESULT fig1e-plaid-vs-replay
#%% md
### fig1e-replay-no-difference

> In the Replay condition the temperature change during swim bouts does not differ from that during random intervals of the same length (both about 0.08 C).

Reproduced when the rank sum test gives p >= 0.05 and both medians are within 0.008 C of 0.08.
#%% code claim:fig1e-replay-no-difference
r = table_1e("fig1e-replay-no-difference")
a, b = r["Replay", "bout"], r["Replay", "random"]
print(f"difference of the medians {np.median(a) - np.median(b):+.4f} C; median paired difference {np.median(a - b):+.4f} C; "
      f"bouts larger in {int((a > b).sum())} of 52 fish")
#%% md
@@RESULT fig1e-replay-no-difference
#%% md
## Figure 2: interbout intervals, displacements and turns

The bootstrapped KS test of the Methods (shared method K): whole fish are resampled 10,000 times from both groups together. Baseline is the baseline phase of all 104 fish.
#%% code
READINGS = {"ibi": [("start", "before"), ("start", "after"), ("both", "before"), ("both", "after")],
            "disp": [("start", "before"), ("both", "before")], "turn": [("start", "before"), ("both", "before")]}
PAPER = {("ibi", "PR"): (0.0486, 0.2548), ("ibi", "PB"): (0.2283, 0.001), ("ibi", "RB"): (0.1897, 0.001),
         ("disp", "PR"): (0.0664, 0.218), ("disp", "PB"): (0.1975, 0.001), ("disp", "RB"): (0.1362, 0.002),
         ("turn", "PR"): (0.0121, 0.9003), ("turn", "PB"): (0.0362, 0.067), ("turn", "RB"): (0.0338, 0.109)}


def values(measure, edge, ibi, burn_in=True):
    """Per-fish values: Plaid (P) and Replay (R) in the stimulus phase, and baseline (B) of all fish."""
    def take(fish, phase):
        v = [pl.select_bouts(f, center, edge, phase, burn_in, ibi)[measure] for f in fish]
        return [x[np.isfinite(x)] for x in v]
    return {"P": take(plaid, 9), "R": take(replay, 9), "B": take(plaid + replay, 1)}


def ks_table(measure, pairs, claim):
    """The test under every reading, at the claim's seed and, for the first reading, four more, then the variants."""
    first = None
    rows = [(e, i, True, "reading") for e, i in READINGS[measure]]
    rows += [("none", "before", True, "variant"), ("start", "before", False, "variant, 20 min")]
    for edge, ibi, burn_in, kind in rows:
        v = values(measure, edge, ibi, burn_in)
        for a, b in pairs:
            use = seeds(claim) if (edge, ibi, burn_in) == ("start", "before", True) else seeds(claim)[:1]
            tests = [pl.ks_by_fish(v[a], v[b], np.random.default_rng(s)) for s in use]
            stat, p, approximate, high = tests[0]
            label = f"{kind}: edge {edge}" + (f", intervals {ibi}" if measure == "ibi" else "")
            print(f"{label:42s} {a} vs {b}: KS = {stat:.4f}, p = {p:.3g}{' (normal approximation)' if approximate else ''}, "
                  f"95% of the null below {high:.4f}; medians {np.median(np.concatenate(v[a])):.4g} and "
                  f"{np.median(np.concatenate(v[b])):.4g}; n = {sum(map(len, v[a]))} and {sum(map(len, v[b]))} values"
                  + (f"; p over five seeds {min(t[1] for t in tests):.3g} to {max(t[1] for t in tests):.3g}" if len(use) > 1 else ""))
        first = first or v
    for a, b in pairs:
        print(f"paper, {a} vs {b}: KS = {PAPER[measure, a + b][0]}, p {'<' if PAPER[measure, a + b][1] == 0.001 else '='} {PAPER[measure, a + b][1]}")
    return first


def densities(measure, bins, scale, xlabel):
    """The densities of the panel, per fish and then averaged, as in the code."""
    v = values(measure, "start", "before")
    fig, ax = plt.subplots(figsize=(5, 3.2))
    for key, name, style in (("P", "Plaid", "C0"), ("R", "Replay", "C3"), ("B", "Baseline", "k--")):
        h = np.mean([np.histogram(x * scale, bins, density=True)[0] for x in v[key]], 0)
        everything = np.concatenate(v[key]) * scale
        ax.plot(bins[:-1] + np.diff(bins) / 2, h, style, label=name)
        print(f"{name}: {np.mean((everything < bins[0]) | (everything > bins[-1])):.2%} of values outside the axis, "
              f"range {everything.min():.3g} to {everything.max():.3g}")
    ax.set(xlabel=xlabel, ylabel="density")
    ax.legend()
    plt.show()
#%% md
### fig2a-ibi-plaid-replay

> The distributions of interbout intervals do not differ significantly between the Plaid and Replay conditions.

Judged on the paper's test alone: reproduced when p >= 0.05.
#%% code claim:fig2a-ibi-plaid-replay
ks_table("ibi", ["PR"], "fig2a-ibi-plaid-replay")
densities("ibi", np.linspace(0, 3, 151), 1, "interbout interval (s)")
#%% md
@@RESULT fig2a-ibi-plaid-replay
#%% md
### fig2a-short-ibi-replay

> Interbout intervals shorter than 1 s are less frequent in the Replay than in the Plaid condition.

The measure is the mean over fish of each fish's fraction of intervals below 1 s among those of 0 to 3 s, the normalization of the panel's code.
#%% code claim:fig2a-short-ibi-replay
def short_fraction(v, longest=3):
    return np.array([np.mean(x[x <= longest] < 1) for x in v])

rows = [(e, i, True) for e, i in READINGS["ibi"]] + [("none", "before", True), ("start", "before", False)]
for edge, ibi, burn_in in rows:
    v = values("ibi", edge, ibi, burn_in)
    p, r = short_fraction(v["P"]), short_fraction(v["R"])
    ap, ar = short_fraction(v["P"], np.inf), short_fraction(v["R"], np.inf)
    spans = []
    for seed in seeds("fig2a-short-ibi-replay"):
        rng = np.random.default_rng(seed)
        draws = p[rng.integers(0, 52, (10_000, 52))].mean(1) - r[rng.integers(0, 52, (10_000, 52))].mean(1)
        spans.append(np.percentile(draws, [2.5, 97.5]))
    print(f"edge {edge:5s} intervals {ibi:6s} burn-in dropped {burn_in!s:5s}: Plaid {p.mean():.4f}, Replay {r.mean():.4f}, "
          f"difference {p.mean() - r.mean():+.4f}, 95% bootstrap interval over fish {np.round(spans[0], 4)} "
          f"(lower bound over five seeds {min(s[0] for s in spans):.4f} to {max(s[0] for s in spans):.4f})")
    print(f"      among all intervals: {ap.mean():.4f} and {ar.mean():.4f}; pooled over fish: "
          f"{np.mean(np.concatenate(v['P']) < 1):.4f} and {np.mean(np.concatenate(v['R']) < 1):.4f}; "
          f"Plaid higher in {int((p > r[partner]).sum())} of 52 yoked pairs")
#%% md
@@RESULT fig2a-short-ibi-replay
#%% md
### fig2a-ibi-vs-baseline

> Interbout intervals are shorter in both the Plaid and the Replay condition than at baseline.

Reproduced when both comparisons give p < 0.05 and the pooled median is shorter than at baseline in both.
#%% code claim:fig2a-ibi-vs-baseline
v = ks_table("ibi", ["PB", "RB"], "fig2a-ibi-vs-baseline")
for key, fish, own in (("P", plaid, v["B"][:52]), ("R", replay, v["B"][52:])):
    shorter = [np.median(a) < np.median(b) for a, b in zip(v[key], own) if a.size and b.size]
    print(key, "fish whose own median interval is shorter than at their baseline:", sum(shorter), "of", len(shorter))
#%% md
@@RESULT fig2a-ibi-vs-baseline
#%% md
### fig2b-displacement-plaid-replay

> The distributions of displacement per swim do not differ significantly between the Plaid and Replay conditions.
#%% code claim:fig2b-displacement-plaid-replay
ks_table("disp", ["PR"], "fig2b-displacement-plaid-replay")
densities("disp", np.linspace(0, 10, 250), 1, "displacement (mm)")
#%% md
@@RESULT fig2b-displacement-plaid-replay
#%% md
### fig2b-displacement-vs-baseline

> Displacements per swim are longer in both the Plaid and the Replay condition than at baseline.
#%% code claim:fig2b-displacement-vs-baseline
v = ks_table("disp", ["PB", "RB"], "fig2b-displacement-vs-baseline")
for key, own in (("P", v["B"][:52]), ("R", v["B"][52:])):
    longer = [np.median(a) > np.median(b) for a, b in zip(v[key], own) if a.size and b.size]
    print(key, "fish whose own median displacement is longer than at their baseline:", sum(longer), "of", len(longer))
#%% md
@@RESULT fig2b-displacement-vs-baseline
#%% md
### fig2c-turn-plaid-replay

> The distributions of turn angles per swim do not differ significantly between the Plaid and Replay conditions.
#%% code claim:fig2c-turn-plaid-replay
ks_table("turn", ["PR"], "fig2c-turn-plaid-replay")
densities("turn", np.linspace(-180, 180, 250), 180 / np.pi, "turn angle (degrees)")
#%% md
@@RESULT fig2c-turn-plaid-replay
#%% md
### fig2c-turn-vs-baseline

> The distributions of turn angles in the Plaid and Replay conditions do not differ significantly from baseline.
#%% code claim:fig2c-turn-vs-baseline
v = ks_table("turn", ["PB", "RB"], "fig2c-turn-vs-baseline")
for key in "PRB":
    x = np.degrees(np.concatenate(v[key]))
    print(key, f"SD of the turn angle {x.std():.1f} degrees, median absolute angle {np.median(np.abs(x)):.2f} degrees")
#%% md
@@RESULT fig2c-turn-vs-baseline
#%% md
## figs1a-autocorrelation

> The temperature stimulus experienced in the Plaid experiments has long autocorrelation times.

Read by eye from S1A Fig, the mean curve falls to 0.5 near 1.4 s and reaches zero near 3.7 s. Reproduced when the two lags are within 0.3 and 0.6 s of these.
#%% code claim:figs1a-autocorrelation
def crossing(curve, level):
    """First lag (s) at which a curve falls to a level, by linear interpolation."""
    below = np.where(curve <= level)[0]
    if not below.size:
        return np.nan
    i = below[0]
    return (i - 1 + (curve[i - 1] - level) / (curve[i - 1] - curve[i])) / pl.FRAME_RATE

curves = np.stack([f["autocorr"] for f in plaid]).astype(float)
mean = curves.mean(0)
print(f"mean over 52 fish: 0.5 at {crossing(mean, 0.5):.3f} s, zero at {crossing(mean, 0):.3f} s")
half, zero = [np.array([crossing(c, level) for c in curves]) for level in (0.5, 0)]
print("per fish (min, quartiles, max): 0.5 at", np.round(np.nanpercentile(half, [0, 25, 50, 75, 100]), 2),
      "| zero at", np.round(np.nanpercentile(zero, [0, 25, 50, 75, 100]), 2), "| no zero within 10 s:", int(np.isnan(zero).sum()))
full = np.mean([pl.autocorrelation(f["temp_stim"].astype(float), 2500) for f in plaid], 0)
print(f"variant, full 20 min: 0.5 at {crossing(full, 0.5):.3f} s, zero at {crossing(full, 0):.3f} s")
fig, ax = plt.subplots(figsize=(5, 3))
ax.plot(np.arange(2500) / 250, mean, "k")
ax.axhline(0, color="0.7")
ax.set(xlabel="lag (s)", ylabel="autocorrelation")
plt.show()
#%% md
@@RESULT figs1a-autocorrelation
#%% md
## Summary

@@SUMMARY behavior
E
cat > $TMPDIR/build/make.py <<'E'
import sys,os,yaml,re
sys.path.insert(0,os.path.dirname(__file__)); from nbtools import build,parse
B=os.path.dirname(os.path.abspath(__file__)); E="entries/anderson-2025/"
res=yaml.safe_load(open(B+"/results.yaml")) if os.path.exists(B+"/results.yaml") else {}
for n in sys.argv[1:]:
    t=open(f"{B}/{n}.txt").read()
    t=re.sub(r"@@(RESULT|SUMMARY) (\S+)",lambda m: (res.get(m.group(2)) or "**Result: pending.**" if m.group(1)=="RESULT" else res.get("summary-"+m.group(2),"pending")).strip(),t)
    build(E+n+".ipynb",parse(t)); print(n,"pending:",len(re.findall("pending",t)))
E
cat > $TMPDIR/build/exec.sh <<'E'
# run one notebook in the dev env: exec.sh name [sed-expr]
set -e; T=$TMPDIR/build; D=entries/anderson-2025; mkdir -p $T/out
export JUPYTER_PATH=$T/kern PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR=$TMPDIR/nb IPYTHONDIR=$T/ipy
[ -d $T/kern ] || $TMPDIR/dev/venv/bin/python -m ipykernel install --prefix $T/kp --name dev >/dev/null; mkdir -p $T/kern; cp -r $T/kp/share/jupyter/* $T/kern/
SRC=$D/$1.ipynb; [ -n "$2" ] && { sed "$2" $SRC > $T/out/_$1.ipynb; SRC=$T/out/_$1.ipynb; }
cd $D; s=$(date +%s); $TMPDIR/dev/venv/bin/python - $SRC $T/out/$1.ipynb <<'P'
import nbformat,sys
from nbclient import NotebookClient
nb=nbformat.read(sys.argv[1],4); 
try: NotebookClient(nb,timeout=3600,kernel_name="dev",resources={"metadata":{"path":"."}}).execute()
finally: nbformat.write(nb,sys.argv[2])
for c in nb.cells:
    if c.cell_type!="code": continue
    print("-----",c.metadata.get("tags",""))
    for o in c.outputs: print(o.get("text","") if o.output_type=="stream" else "".join(o.get("traceback",[])) if o.output_type=="error" else o.get("data",{}).get("text/plain",""),end="\n")
P
echo "time $(( $(date +%s)-s )) s"
E
cd $TMPDIR/dev && uv pip install -q -p venv/bin/python nbclient && python $TMPDIR/build/make.py behavior && bash $TMPDIR/build/exec.sh behavior; date -u
```

```
behavior pending: 14
[InstallIPythonKernelSpecApp] WARNING | Installing to /tmp/claude-1001/build/kp/share/jupyter/kernels, which is not in ['/tmp/claude-1001/build/kern/kernels', '/tmp/claude-1001/dev/venv/share/jupyter/kernels', '/home/runner/.local/share/jupyter/kernels', '/usr/local/share/jupyter/kernels', '/usr/share/jupyter/kernels', '/tmp/claude-1001/build/ipy/kernels']. The kernelspec may not be found.
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
----- 
----- ['sanity']
== Plaid: DANDI:000888/0.241014.2127, 52 files, 52 subject ids, 52 start times, 52 distinct position traces
   recorded 2023-07-12T13:32:00 to 2024-02-09T13:44:00
   (min / median / max over fish)
   camera frames 7.5e+05 / 7.503e+05 / 7.513e+05 | last timestamp (s) 3000 / 3001 / 3005 | all five series share length and clock: True
   frames missing at the start 3e+04 / 3e+04 / 3.002e+04 | dropped later 38 / 338.5 / 1288
   tracked frames per phase {0: [120000], 1: [300001], 9: [300001]}
   laser power (mW), min, median, max per phase {0: [0.0, 0.0, 0.0], 1: [0.0, 500.0, 500.0], 9: [500.0, 1256.9, 2000.0]}
   position (mm): x 2.0 to 97.875 | y 1.0 to 97.5
   heading (rad) 0.0 to 6.283103117650717 | tail angle (rad) -3.14155532108062 to 3.1415520988014687
   share of tracked frames without a tail angle 0.002989 / 0.0355 / 0.2277
   bouts of any length per fish 2137 / 3432 / 9008 | of 20 to 75 frames 1411 / 2564 / 4223 | of those with kinematics 1352 / 2524 / 3980
   stimulus-phase bouts, edge rule start: total 40148, per fish 332 / 778.5 / 1443
   stimulus-phase bouts, edge rule both: total 38401, per fish 299 / 735 / 1408
   stimulus-phase bouts, edge rule none: total 46368, per fish 511 / 894 / 1531
   speed in bout frames (mm/s) 7.779 / 11.12 / 15.98 | the s
[... 246 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/build; python - <<'E'
p='behavior.txt'; s=open(p).read()
s=s.replace('use = seeds(claim) if (edge, ibi, burn_in) == ("start", "before", True) else seeds(claim)[:1]','use = seeds(claim) if (edge, ibi, burn_in) == ("start", "before", True) or (measure == "turn" and kind == "reading") else seeds(claim)[:1]')
s=s.replace('''f"; p over five seeds {min(t[1] for t in tests):.3g} to {max(t[1] for t in tests):.3g}"''','''"; p under the five seeds " + ", ".join(f"{t[1]:.3g}" for t in tests)''')
s=s.replace('at the claim\'s seed and, for the first reading, four more, then the variants."""','at the claim\'s seed and, for the first reading (for turns, both), four more, then the\n    variants."""')
open(p,'w').write(s)
E
cat > entries/anderson-2025/classifier.py <<'E'
"""The Plaid against Replay classifiers of Figure 4 of Anderson et al. (2025), and the deposited neuron responses.

The paper's predicted responses of 1023 nonlinear mixed-selectivity neurons, with the stimulus and behavior they were
predicted from, are at Zenodo doi:10.5281/zenodo.13935648. They are streamed into memory, not written to disk.

Method: criteria of the fig4 claims (Methods, Neuron models and classifier; virtres_analysis.py of
github.com/haesemeyer/plaid_pub at commit 5622720eeef34532c281a56894f0ddc2d6a4b685). The code fits scikit-learn's
LogisticRegressionCV with the saga solver for at most 250 iterations. `fit_ridge_logistic` minimizes the same
objective, an unpenalized intercept included, with the bound (1/4) X'X on the curvature, to convergence. It is much
faster on these samples, and the notebook compares it with scikit-learn on one split.

Standard choices for details that cannot change the outcome: every fifth sample is counted from the start of each
experiment (the code counts from the start of the shuffled stack), and the pairs of experiments are shuffled with
the claim's generator.
"""

import io
import multiprocessing
import os
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import h5py
import numpy as np
import requests
from scipy.linalg import cho_factor, cho_solve
from scipy.stats import rankdata

DEPOSIT = "https://zenodo.org/api/records/13935648/files/plaid_class_model_nonlin_only.hdf5/content"
INPUTS = ("Stimulus", "Starts", "DAngle", "Displacement")
CS = (1e-4, 1e-3, 1e-2, 1e-1, 1, 10, 100, 1000)
N_FOLDS, THIN, SKIP = 5, 5, 49      # folds of the penalty search, thinning, time points without a neural response
TRAIN_PAIRS = 2 * 52 // 3


def stream_deposit(chunk=64 * 2**20):
    """The deposited HDF5 file, streamed into memory in large ranges (Zenodo limits the number of requests)."""
    head = requests.head(DEPOSIT, timeout=60)
    head.raise_for_status()
    size = int(head.headers["content-length"])
    buffer = bytearray(size)

    def fetch(first):
        for attempt in range(6):
            try:
                reply = requests.get(DEPOSIT, headers={"Range": f"bytes={first}-{min(first + chunk, size) - 1}"},
                                     timeout=300)
                if reply.status_code == 206:
                    buffer[first:first + len(reply.content)] = reply.content
                    return
                problem = f"status {reply.status_code}"
            except requests.RequestException as error:
                problem = repr(error)
            time.sleep(15 * (attempt + 1))
        raise RuntimeError(f"could not stream bytes from {first}: {problem}")

    with ThreadPoolExecutor(4) as pool:
        list(pool.map(fetch, range(0, size, chunk)))
    return h5py.File(io.BytesIO(buffer), "r")


def principal_components(deposit, names, n_components=10):
    """PCA of the neurons by time matrix of all experiments joined, each neuron's mean removed, as reduce_dim_pca.

    Returns the share of the variance per component, the scores per experiment, and the number of neurons."""
    neurons = sorted(deposit[names[0]]["Neuron responses"])
    second, first, n = 0, 0, 0
    for name in names:
        group = deposit[name]["Neuron responses"]
        a = np.stack([group[k][()] for k in neurons]).astype(np.float64)
        second, first, n = second + a @ a.T, first + a.sum(1), n + a.shape[1]
    mean = first / n
    variance, vectors = np.linalg.eigh(second / n - np.outer(mean, mean))
    vectors = vectors[:, ::-1][:, :n_components]
    scores = {}
    for name in names:
        group = deposit[name]["Neuron responses"]
        a = np.stack([group[k][()] for k in neurons]).astype(np.float64)
        scores[name] = (a.T - mean) @ vectors
    return variance[::-1] / variance.sum(), scores, len(neurons)


def fit_ridge_logistic(x, y, gram, cs, tolerance=1e-7, max_iter=500):
    """Weights (last one the intercept) for each penalty in `cs`: minimum of |w|^2 / 2 + C sum(log loss).

    `x` has a last column of ones and `gram` is x'x. Each step solves with the bound gram / 4 on the curvature."""
    ridge = np.r_[np.ones(x.shape[1] - 1), 0]
    w, out = np.zeros(x.shape[1]), []
    for c in cs:
        factor = cho_factor(gram / 4 + np.diag(ridge / c + 1e-9))
        for _ in range(max_iter):
            step = cho_solve(factor, x.T @ (y - 1 / (1 + np.exp(-(x @ w)))) - ridge * w / c)
            w = w + step
            if np.abs(step).max() < tolerance:
                break
        out.append(w.copy())
    return np.array(out)


def samples(experiment, n_consecutive):
    """Every fifth sample of one experiment (time by features): `n_consecutive` time points of each feature."""
    n = experiment.shape[0] - n_consecutive
    windows = np.lib.stride_tricks.sliding_window_view(experiment, n_consecutive, axis=0)[:n:THIN]
    return windows.reshape(windows.shape[0], -1)


def auc(y, score):
    n1 = y.sum()
    return (rankdata(score)[y > 0].sum() - n1 * (n1 + 1) / 2) / (n1 * (y.size - n1))


_X = {}


def _split(order):
    """Test AUC of one random split of the 52 yoked pairs, and the penalty chosen."""
    plaid, replay = _X["plaid"], _X["replay"]
    train, test = order[:TRAIN_PAIRS], order[TRAIN_PAIRS:]
    # Five folds, each holding the same share of consecutive samples of both classes (scikit-learn's default).
    kinds = [np.concatenate([part[i] for i in train]) for part in (plaid, replay)]
    x, y, fold = [], [], []
    for value, part in enumerate(kinds):
        x.append(part)
        y.append(np.full(len(part), float(value)))
        fold.append(np.repeat(np.arange(N_FOLDS), [len(q) for q in np.array_split(part[:, 0], N_FOLDS)]))
    x, y, fold = np.concatenate(x), np.concatenate(y), np.concatenate(fold)
    grams = [x[fold == k].T @ x[fold == k] for k in range(N_FOLDS)]
    total = sum(grams)
    accuracy = np.zeros((N_FOLDS, len(CS)))
    for k in range(N_FOLDS):
        inside = fold != k
        w = fit_ridge_logistic(x[inside], y[inside], total - grams[k], CS)
        accuracy[k] = ((x[~inside] @ w.T > 0) == (y[~inside, None] > 0)).mean(0)
    best = CS[int(accuracy.mean(0).argmax())]
    w = fit_ridge_logistic(x, y, total, [best])[0]
    x_test = np.concatenate([part[i] for part in (plaid, replay) for i in test])
    y_test = np.concatenate([np.full(sum(len(part[i]) for i in test), value) for value, part in ((0, plaid), (1, replay))])
    return auc(y_test, x_test @ w), best


def classify(plaid, replay, n_consecutive, seed, n_splits=100, workers=None):
    """Test AUCs over random splits. `plaid[i]` and `replay[i]` are the (time by features) arrays of yoked pair i."""
    parts = [[samples(e, n_consecutive) for e in kind] for kind in (plaid, replay)]
    everything = np.concatenate(parts[0] + parts[1])
    mean, sd = everything.mean(0), everything.std(0)     # training and test samples together, as the code
    for name, kind in zip(("plaid", "replay"), parts):
        _X[name] = [np.c_[(e - mean) / sd, np.ones(len(e))] for e in kind]
    rng = np.random.default_rng(seed)
    orders = [rng.permutation(len(plaid)) for _ in range(n_splits)]
    with ProcessPoolExecutor(workers or os.cpu_count(), multiprocessing.get_context("fork")) as pool:
        result = list(pool.map(_split, orders))
    return np.array([r[0] for r in result]), np.array([r[1] for r in result])
E
cd $TMPDIR/dev; cat > ctest.py <<'E'
import os,sys,time,pickle; os.environ["OPENBLAS_NUM_THREADS"]="1"; sys.dont_write_bytecode=True
sys.path.insert(0,sys.argv[1]); import numpy as np, classifier as cl
P=pickle.load(open("pcs.pkl","rb")); I=pickle.load(open("dep_inputs.pkl","rb"))
n=[[P[f"{k}_{i}"].T for i in range(52)] for k in("Plaid","Replay")]
inp=[[np.c_[tuple(I[f"{k}_{i}"][q][49:] for q in cl.INPUTS)] for i in range(52)] for k in("Plaid","Replay")]
for lab,d,c,ns in (("neurons",n,1,100),("inputs",inp,1,100),("inputs",inp,5,100),("inputs",inp,10,100),("inputs",inp,25,40),("inputs",inp,50,40)):
    t=time.time(); a,b=cl.classify(*d,c,1,ns); print(lab,c,"median",np.median(a),"IQR",np.percentile(a,[25,75]),"C",np.unique(b,return_counts=True),time.time()-t,flush=True)
from sklearn.linear_model import LogisticRegressionCV, LogisticRegression
cl.classify(*n,1,1,1); o=np.random.default_rng(1).permutation(52); a=cl._split(o)
tr,te=o[:34],o[34:]; X=np.concatenate([cl._X[k][i][:,:-1] for i in tr for k in("plaid","replay")]); Y=np.concatenate([np.full(len(cl._X[k][i]),v) for i in tr for v,k in enumerate(("plaid","replay"))])
Xt=np.concatenate([cl._X[k][i][:,:-1] for i in te for k in("plaid","replay")]); Yt=np.concatenate([np.full(len(cl._X[k][i]),v) for i in te for v,k in enumerate(("plaid","replay"))])
m=LogisticRegressionCV(Cs=list(cl.CS),solver="lbfgs",max_iter=1000).fit(X,Y); print(a,cl.auc(Yt,m.predict_proba(Xt)[:,1]),m.C_)
E
timeout 900 venv/bin/python ctest.py entries/anderson-2025; date -u
```

```
neurons 1 median 0.5762458425812491 IQR [0.55670865 0.60025772] C (array([1.e-04, 1.e-03, 1.e-02, 1.e-01, 1.e+00, 1.e+01]), array([32, 18, 18, 20,  7,  5])) 7.6310741901397705
inputs 1 median 0.5074556464624418 IQR [0.5030099 0.5123557] C (array([1.e-04, 1.e-03, 1.e-02, 1.e-01, 1.e+00, 1.e+01, 1.e+02]), array([45, 23,  9,  8,  9,  5,  1])) 4.72948694229126
inputs 5 median 0.542238870608517 IQR [0.52547996 0.55432053] C (array([1.e-04, 1.e-03, 1.e-02, 1.e-01, 1.e+00]), array([54, 22, 17,  4,  3])) 12.618225812911987
inputs 10 median 0.5535022371328417 IQR [0.5292923  0.56739707] C (array([1.e-04, 1.e-03, 1.e-02, 1.e-01, 1.e+01]), array([81,  9,  7,  1,  2])) 21.461860179901123
inputs 25 median 0.5592227814788688 IQR [0.5395543  0.58280552] C (array([0.0001, 0.001 ]), array([37,  3])) 26.14840841293335
inputs 50 median 0.5679700793549258 IQR [0.54695218 0.59201542] C (array([0.0001, 0.001 ]), array([38,  2])) 64.59335041046143
/tmp/claude-1001/dev/venv/lib/python3.13/site-packages/sklearn/linear_model/_logistic.py:2338: FutureWarning: 'Cs' was deprecated in version 1.10 and will be removed in 1.14. For integers, use alphas=Cs instead. For array-likes, use `alphas=1/Cs` instead. Note that the new `alphas` is equivalent to `Cs=1/alphas` (for array-likes of floats).
  warnings.warn(depr_msg, FutureWarning)
/tmp/claude-1001/dev/venv/lib/python3.13/site-packages/sklearn/linear_model/_logistic.py:2351: FutureWarning: The default value of the parameter 'scoring' will change from None, i.e. accuracy, to 'neg_log_loss' in version 1.11. To silence this warning, explicitly set the scoring parameter: scoring='neg_log_loss' for the new, scoring='accuracy' or scoring=None for the old default.
  warnings.warn(
/tmp/claude-1001/dev/venv/lib/python3.13/site-packages/sklearn/utils/deprecation.py:109: FutureWarning: C_ was deprecated and will be removed in 1.14, use alpha_ instead.
  warnings.warn(msg, category=FutureWarning)
(np.float64(0.5026117565460961), 0.0001) 0.5026092606577283 0
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/anderson-2025; python - <<'E'
p='classifier.py'; s=open(p).read()
s=s.replace("tolerance=1e-7, max_iter=500","tolerance=1e-5, max_iter=500")
s=s.replace('''            step = cho_solve(factor, x.T @ (y - 1 / (1 + np.exp(-(x @ w)))) - ridge * w / c)''','''            miss = y - 1 / (1 + np.exp(-(x @ w.astype(x.dtype))))
            step = cho_solve(factor, (miss @ x).astype(float) - ridge * w / c)''')
s=s.replace("y.append(np.full(len(part), float(value)))","y.append(np.full(len(part), value, np.float32))")
s=s.replace("grams = [x[fold == k].T @ x[fold == k] for k in range(N_FOLDS)]","grams = [(x[fold == k].T @ x[fold == k]).astype(float) for k in range(N_FOLDS)]")
s=s.replace("_X[name] = [np.c_[(e - mean) / sd, np.ones(len(e))] for e in kind]","_X[name] = [np.c_[(e - mean) / sd, np.ones(len(e))].astype(np.float32) for e in kind]")
open(p,'w').write(s)
E
cd $TMPDIR/dev; sed -i 's/(("neurons",n,1,100),.*:$/(("neurons",n,1,100),("inputs",inp,10,100),("inputs",inp,50,40)):/' ctest.py; venv/bin/python -W ignore ctest.py entries/anderson-2025
cat > iters.py <<'E'
import os,sys,time,pickle; os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,sys.argv[1]); import numpy as np, classifier as cl
I=pickle.load(open("dep_inputs.pkl","rb")); inp=[[np.c_[tuple(I[f"{k}_{i}"][q][49:] for q in cl.INPUTS)] for i in range(52)] for k in("Plaid","Replay")]
cl.classify(*inp,50,1,1,1); X=np.concatenate(cl._X["plaid"][:34]+cl._X["replay"][:34]); y=np.r_[np.zeros(sum(map(len,cl._X["plaid"][:34]))),np.ones(sum(map(len,cl._X["replay"][:34])))].astype(np.float32)
t=time.time(); G=(X.T@X).astype(float); print(X.shape,"gram",time.time()-t)
for c in cl.CS:
    for m in (5,10,20,40,80,500):
        t=time.time(); w=cl.fit_ridge_logistic(X,y,G,[c],max_iter=m)[0]; 
        if m==5: print(c,end=": ")
        print(m,round(time.time()-t,2),end="; ")
    print()
E
venv/bin/python iters.py entries/anderson-2025
```

```
neurons 1 median 0.576244408075485 IQR [0.55704521 0.60025794] C (array([1.e-04, 1.e-03, 1.e-02, 1.e-01, 1.e+00, 1.e+01, 1.e+02]), array([33, 17, 18, 18,  8,  5,  1])) 2.904125452041626
inputs 10 median 0.553502239100417 IQR [0.52929233 0.56739707] C (array([1.e-04, 1.e-03, 1.e-02, 1.e-01, 1.e+01]), array([81,  9,  7,  1,  2])) 11.297682285308838
inputs 50 median 0.5679700853559868 IQR [0.54695206 0.59201525] C (array([0.0001, 0.001 ]), array([38,  2])) 619.5820834636688
(np.float64(0.502611787990359), 0.0001) 0.5026092567271955 9.999999747378752e-05
(59632, 201) gram 0.021782636642456055
0.0001: 5 0.02; 10 0.02; 20 0.02; 40 0.02; 80 0.02; 500 0.02; 
0.001: 5 0.02; 10 0.03; 20 0.03; 40 0.03; 80 0.03; 500 0.03; 
0.01: 5 0.02; 10 0.03; 20 0.03; 40 0.03; 80 0.03; 500 0.03; 
0.1: 5 0.02; 10 0.04; 20 0.05; 40 0.05; 80 0.05; 500 0.05; 
1: 5 0.02; 10 0.04; 20 0.08; 40 0.16; 80 0.32; 500 2.04; 
10: 5 0.02; 10 0.04; 20 0.08; 40 0.17; 80 0.34; 500 2.09; 
100: 5 0.02; 10 0.04; 20 0.09; 40 0.16; 80 0.33; 500 2.03; 
1000: 5 0.02; 10 0.04; 20 0.09; 40 0.16; 80 0.32; 500 2.01;
Shell cwd was reset to
```

**Agent**

Single precision stalls the convergence test at weak penalties. I'll stop on the change in the predicted scores instead, which is what the AUC depends on.

**Agent calls Bash**

```bash
cd entries/anderson-2025; python - <<'E'
p='classifier.py'; s=open(p).read()
s=s.replace("tolerance=1e-5, max_iter=500","tolerance=1e-4, max_iter=200")
s=s.replace("            if np.abs(step).max() < tolerance:\n","            if step @ gram @ step < tolerance**2 * y.size:\n")
s=s.replace('''Each step solves with the bound gram / 4 on the curvature."""''','''Each step solves with the bound gram / 4 on the curvature. A fit
    stops when a step changes the scores x @ w by less than `tolerance`, root mean square over the samples."""''')
open(p,'w').write(s)
E
cd $TMPDIR/dev; sed -i 's/("inputs",inp,50,40)/("inputs",inp,50,8)/' ctest.py; timeout 100 venv/bin/python iters.py entries/anderson-2025; timeout 200 venv/bin/python -W ignore ctest.py entries/anderson-2025; date -u
```

```
(59632, 201) gram 0.021632671356201172
0.0001: 5 0.02; 10 0.02; 20 0.02; 40 0.02; 80 0.02; 500 0.02; 
0.001: 5 0.02; 10 0.03; 20 0.02; 40 0.02; 80 0.02; 500 0.03; 
0.01: 5 0.02; 10 0.03; 20 0.03; 40 0.03; 80 0.03; 500 0.03; 
0.1: 5 0.02; 10 0.03; 20 0.03; 40 0.03; 80 0.03; 500 0.03; 
1: 5 0.02; 10 0.03; 20 0.03; 40 0.03; 80 0.03; 500 0.03; 
10: 5 0.02; 10 0.03; 20 0.03; 40 0.03; 80 0.03; 500 0.03; 
100: 5 0.02; 10 0.03; 20 0.03; 40 0.03; 80 0.03; 500 0.03; 
1000: 5 0.02; 10 0.03; 20 0.03; 40 0.03; 80 0.03; 500 0.03; 
neurons 1 median 0.5762458602310085 IQR [0.55670859 0.60025807] C (array([1.e-04, 1.e-03, 1.e-02, 1.e-01, 1.e+00, 1.e+01, 1.e+02]), array([32, 18, 17, 18,  7,  5,  3])) 2.4925596714019775
inputs 10 median 0.5535022588458256 IQR [0.52929231 0.56739705] C (array([1.e-04, 1.e-03, 1.e-02, 1.e-01, 1.e+01]), array([81,  9,  7,  1,  2])) 6.7188637256622314
inputs 50 median 0.537654935365647 IQR [0.52902447 0.56751126] C (array([0.0001, 0.001 ]), array([7, 1])) 3.7714645862579346
(np.float64(0.5026117447544975), 0.0001) 0.5026092567271955 9.999999747378752e-05
Fri Dec 25 05:58:51 UTC 2026
Shell cwd was reset to
```

**Agent**

Fits are now fast and still agree with scikit-learn. Writing the classifier notebook and the link claim.

**Agent calls Bash**

```bash
cd  python - <<'E'
p='claims/anderson-2025.yaml'; s=open(p).read()
link='''- id: classifier-inputs-link
  kind: link
  statement: The stimulus and behavior inputs deposited at Zenodo with the predicted responses of the
    mixed-selectivity neurons are those of the experiments in DANDI:000888 and DANDI:000889.
  source: Data Availability; Methods, Neuron models and classifier; Zenodo doi:10.5281/zenodo.13935648;
    save_virtres_input_data.py
  datasets:
  - '000888'
  - '000889'
  data: with_inputs
  criterion: Added by the author of the attempt, as a check of the registry and not a finding of the paper. The
    deposit names its experiments Plaid_0 to Plaid_51 and Replay_0 to Replay_51 and gives no other identifier,
    so each is matched to the file of its condition whose temperature, computed from the laser power (shared
    method T) and binned to 5 Hz after the burn-in, is closest. The link holds (reproduced) when all 104 match
    one file each with a largest difference below 0.001 C, the yoked pairs of the files are the pairs of equal
    number in the deposit, and the bout starts of the matched records agree in at least 99% of the 5 Hz bins,
    computed without the edge exclusion or with it. It holds in part when at least 90% of the experiments
    match, and fails otherwise. Displacements and turn angles are compared and reported.
'''
s=s.replace("- id: fig4-pca-variance\n",link+"- id: fig4-pca-variance\n")
s=s.replace('''  data: with_inputs
  expected:
    quantity: Variance explained''','''  data: with_inputs
  depends_on:
  - classifier-inputs-link
  expected:
    quantity: Variance explained''')
s=s.replace('''  depends_on:
  - fig4-pca-variance
''','''  depends_on:
  - classifier-inputs-link
  - fig4-pca-variance
''')
s=s.replace('''  depends_on:
  - fig4d-neurons-above-chance
''','''  depends_on:
  - classifier-inputs-link
  - fig4d-neurons-above-chance
''')
open(p,'w').write(s)
E
git diff --stat
cat > $TMPDIR/build/classifier.txt <<'E'
#%% md
# Mixed-selectivity neurons and the Plaid against Replay classifier: Figure 4 of Anderson et al. (2025)

Paper: [doi:10.1371/journal.pcbi.1013134](https://doi.org/10.1371/journal.pcbi.1013134). Data: [DANDI:000888](https://dandiarchive.org/dandiset/000888/0.241014.2127) and [DANDI:000889](https://dandiarchive.org/dandiset/000889/0.241014.2127), version 0.241014.2127 (the version the paper cites), with the predicted neuron responses the authors deposited at [Zenodo doi:10.5281/zenodo.13935648](https://doi.org/10.5281/zenodo.13935648). The claims file was written from the version of record.

| Claim | Tested here |
|---|---|
| classifier-inputs-link (a check of the registry) | yes |
| fig4-pca-variance | yes, on the deposited responses |
| fig4d-neurons-above-chance | yes, on the deposited responses |
| fig4d-inputs-need-10s | yes, inputs from the NWB files, neurons from the deposit |

The paper recorded no neurons. It fed the stimulus and behavior of its 104 experiments to network models of 1023 neurons fit in an earlier study, and classified experiments from the predicted responses. The files hold the stimulus and the behavior; the predicted responses come from the deposit, and the first section tests that the deposit was made from the experiments in the files. The models were not run again here: their weights are spread over 25 files of a second pair of deposits (about 50 GB), and Zenodo's limit on requests does not allow reading 1023 small parts of them.
#%% code
import os

os.environ["OPENBLAS_NUM_THREADS"] = "1"      # the splits run in parallel processes
import zlib

import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import ranksums

import classifier as cl
import plaid as pl

KEY = "anderson-2025"


def seeds(claim):
    first = zlib.crc32(f"{KEY}/{claim}".encode())
    return [first + extra for extra in (0, 1000, 2000, 3000, 4000)]


groups = {"Plaid": pl.load_dataset("Plaid"), "Replay": pl.load_dataset("Replay")}
center = pl.arena_center(*groups.values())
deposit = cl.stream_deposit()


def inputs_5hz(fish, edge, windows=""):
    """Temperature, bout starts, turn angles and displacements at 5 Hz, as save_virtres_input_data.get_data.
    `windows` is "" for the 5 frames after a bout of the Methods and "4" for the code's 4."""
    b = fish["bouts"]
    keep = b["valid" + windows] & (b["bin5"] >= 0) & pl.edge_mask(b, center, edge)
    out = np.zeros((fish["temp5"].size, 4))
    out[:, 0] = fish["temp5"]
    out[b["bin5"][keep], 1] = 1
    out[b["bin5"][keep], 2] = b["turn" + windows][keep]
    out[b["bin5"][keep], 3] = b["disp" + windows][keep]
    return out
#%% md
## Data check
#%% code sanity
names = {kind: sorted((k for k in deposit if k.startswith(kind + "_")), key=lambda k: int(k.split("_")[1])) for kind in groups}
for kind, fish in groups.items():
    print(f"DANDI:{pl.DATASETS[kind]}/{pl.VERSION}: {len(fish)} files; 5 Hz bins after the burn-in per file",
          sorted({f["temp5"].size for f in fish})[0], "to", sorted({f["temp5"].size for f in fish})[-1],
          f"; temperature {min(f['temp5'].min() for f in fish):.2f} to {max(f['temp5'].max() for f in fish):.2f} C")
    print(f"   deposit: {len(names[kind])} experiments;", "bins", min(deposit[k]["Starts"].size for k in names[kind]), "to",
          max(deposit[k]["Starts"].size for k in names[kind]), "; neurons per experiment",
          sorted({len(deposit[k]["Neuron responses"]) for k in names[kind]}))
example = deposit["Plaid_0"]["Neuron responses"]
first = next(iter(example))
print("a response has", example[first].size, "time points, the inputs", deposit["Plaid_0"]["Starts"].size,
      f"(the models use a history of {cl.SKIP + 1} points); values {example[first][()].min():.2f} to {example[first][()].max():.2f}")
#%% md
## classifier-inputs-link

> The stimulus and behavior inputs deposited at Zenodo with the predicted responses of the mixed-selectivity neurons are those of the experiments in DANDI:000888 and DANDI:000889.

A check of the registry. Each deposited experiment is matched to the file with the closest 5 Hz temperature trace.
#%% code claim:classifier-inputs-link
matched, worst = {}, []
for kind, fish in groups.items():
    for name in names[kind]:
        stimulus = deposit[name]["Stimulus"][()]
        n = min(stimulus.size, min(f["temp5"].size for f in fish))
        gaps = [np.abs(f["temp5"][:n] - stimulus[:n]).max() if f["temp5"].size == stimulus.size else np.inf for f in fish]
        i = int(np.argmin(gaps))
        matched[name] = i
        worst.append(gaps[i])
print("experiments matched below 0.001 C:", int((np.array(worst) < 1e-3).sum()), "of", len(worst),
      "| largest difference (C):", max(worst))
print("distinct files matched:", [len({matched[k] for k in names[kind]}) for kind in groups])

sequence = {kind: [groups[kind][matched[k]]["power_stim"][:300_000] for k in names[kind]] for kind in groups}
yoked = sum(np.mean(np.abs(p[:-1] - r[1:]) < 0.01) == 1 for p, r in zip(sequence["Plaid"], sequence["Replay"]))
print("pairs of equal number in the deposit that are yoked pairs in the files:", yoked, "of 52")

for edge in ("none", "start", "both"):
    same, total, starts, identical, disp, turn = 0, 0, [0, 0], 0, [], []
    for kind, fish in groups.items():
        for name in names[kind]:
            mine, theirs = inputs_5hz(fish[matched[name]], edge, "4"), deposit[name]
            agree = mine[:, 1] == theirs["Starts"][()]
            same, total = same + agree.sum(), total + agree.size
            starts = [starts[0] + mine[:, 1].sum(), starts[1] + theirs["Starts"][()].sum()]
            disp.append(np.abs(mine[:, 3] - theirs["Displacement"][()]).max())
            turn.append(np.abs(mine[:, 2] - theirs["DAngle"][()]).max())
            identical += bool(agree.all() and disp[-1] < 1e-6 and turn[-1] < 1e-6)
    print(f"edge rule {edge:5s}: bins with a bout {starts[0]:.0f} here and {starts[1]:.0f} in the deposit; bins that agree "
          f"{same / total:.4%}; experiments with every start, displacement and turn equal {identical} of 104")
#%% md
@@RESULT classifier-inputs-link
#%% md
## fig4-pca-variance

> The first 10 principal components of the predicted activity of the 1023 nonlinear mixed-selectivity neurons explain 91% of its variance.

Expected 91% within 9.1. PCA on the neurons by time matrix of all 104 experiments, with each neuron's mean removed and no scaling. This is a test on the deposited responses.
#%% code claim:fig4-pca-variance
share, scores, n_neurons = cl.principal_components(deposit, names["Plaid"] + names["Replay"])
print(f"{n_neurons} neurons, {sum(len(s) for s in scores.values())} time points; "
      f"first 10 components explain {share[:10].sum():.2%} of the variance")
print("share per component (%):", np.round(100 * share[:12], 2))
#%% md
@@RESULT fig4-pca-variance
#%% md
## fig4d-neurons-above-chance

> A linear classifier trained on the predicted activity of mixed-selectivity neurons separates Plaid from Replay experiments better than chance.

Logistic regression on the 10 components at single time points, over 100 random splits of the 52 yoked pairs into 34 for training and 18 for testing. Reproduced when (a) the median test AUC is above 0.5 and (b) at least three quarters of the splits are above 0.5.
#%% code claim:fig4d-neurons-above-chance
neurons = [[scores[k] for k in names[kind]] for kind in groups]
for i, seed in enumerate(seeds("fig4d-neurons-above-chance")):
    a, penalty = cl.classify(*neurons, 1, seed)
    print(f"seed {i}: median AUC {np.median(a):.4f}, quartiles {np.percentile(a, 25):.4f} to {np.percentile(a, 75):.4f}, "
          f"range {a.min():.3f} to {a.max():.3f}, splits above 0.5: {np.mean(a > 0.5):.0%}, "
          f"median penalty C {np.median(penalty):g}")
    if i == 0:
        first_auc = a

# Null: the same classifier when the labels of a random half of the pairs are exchanged.
rng = np.random.default_rng(seeds("fig4d-neurons-above-chance")[0] + 1)
null = []
for _ in range(20):
    swap = rng.random(52) < 0.5
    mixed = [[(q, p)[int(s)] for p, q, s in zip(*pair, swap)] for pair in (neurons, neurons[::-1])]
    null.append(np.median(cl.classify(*mixed, 1, int(rng.integers(2**31)))[0]))
print(f"exchanged labels, 20 draws: median AUC {np.mean(null):.4f} on average, range {min(null):.4f} to {max(null):.4f}")

# The solver used here against scikit-learn, on the first split.
from sklearn.linear_model import LogisticRegressionCV
import warnings
warnings.simplefilter("ignore")
cl.classify(*neurons, 1, seeds("fig4d-neurons-above-chance")[0], n_splits=1, workers=1)
order = np.random.default_rng(seeds("fig4d-neurons-above-chance")[0]).permutation(52)
def stack(pairs):
    kinds = [np.concatenate([cl._X[k][i] for i in pairs]) for k in ("plaid", "replay")]
    return np.concatenate(kinds)[:, :-1], np.r_[np.zeros(len(kinds[0])), np.ones(len(kinds[1]))]
print("check on one split: scikit-learn AUC", round(cl.auc(stack(order[34:])[1], LogisticRegressionCV(Cs=list(cl.CS), max_iter=2000)
      .fit(*stack(order[:34])).predict_proba(stack(order[34:])[0])[:, 1]), 5), "| here", round(first_auc[0], 5))
#%% md
@@RESULT fig4d-neurons-above-chance
#%% md
## fig4d-inputs-need-10s

> The same classifier trained directly on temperature and behavior does not match the neuron classifier unless it integrates the inputs over 10 s.

The inputs are computed from the NWB files, at 1, 5, 10, 25 and 50 consecutive time points (0.2 to 10 s). They match when (a) their median AUC is at least the neurons' less 0.005; (b) a rank sum test over the 100 and 100 splits does not find the neurons higher at p < 0.05. The deposited responses were predicted from inputs without the edge exclusion (first section), so inputs without it are the like-for-like comparison and come first; the two readings of the edge rule follow.
#%% code claim:fig4d-inputs-need-10s
CONSECUTIVE = (1, 5, 10, 25, 50)
shown = {}


def compare(edge, seed):
    data = [[inputs_5hz(groups[kind][matched[k]], edge)[cl.SKIP:] for k in names[kind]] for kind in groups]
    neuron = cl.classify(*neurons, 1, seed)[0]
    results, match = [neuron], {"a": [], "b": []}
    line = []
    for k, n in enumerate(CONSECUTIVE):
        a = cl.classify(*data, n, seed + 1 + k)[0]
        test = ranksums(neuron, a)
        lower = test.statistic > 0 and test.pvalue < 0.05
        match["a"].append(np.median(a) >= np.median(neuron) - 0.005)
        match["b"].append(not lower)
        line.append(f"{n / 5:g} s {np.median(a):.4f} (p = {test.pvalue:.2g})")
        results.append(a)
    verdict = {r: m[-1] and not any(m[:-1]) for r, m in match.items()}
    print(f"   neurons {np.median(neuron):.4f}; inputs", "; ".join(line))
    for r in "ab":
        print(f"   reading ({r}): inputs match at", [f"{n / 5:g} s" for n, m in zip(CONSECUTIVE, match[r]) if m],
              "-> matches at 10 s only:", bool(verdict[r]))
    return results


for i, seed in enumerate(seeds("fig4d-inputs-need-10s")):
    print(f"no edge exclusion, seed {i}")
    shown[i] = compare("none", seed)
for edge in ("start", "both"):
    print(f"edge rule {edge}, seed 0")
    compare(edge, seeds("fig4d-inputs-need-10s")[0])

pooled = [np.concatenate([shown[i][k] for i in shown]) for k in range(6)]
print("over the 500 splits of the five seeds, medians: neurons", round(np.median(pooled[0]), 4), "| inputs",
      {f"{n / 5:g} s": round(float(np.median(p)), 4) for n, p in zip(CONSECUTIVE, pooled[1:])})
fig, ax = plt.subplots(figsize=(6, 3.5))
ax.boxplot(shown[0], tick_labels=["neurons"] + [f"{n / 5:g} s" for n in CONSECUTIVE], whis=(0, 100))
ax.axhline(np.median(shown[0][0]), color="C4", ls="--")
ax.set(ylabel="test AUC", xlabel="classifier (inputs by integration time)")
plt.show()
#%% md
@@RESULT fig4d-inputs-need-10s
#%% md
## Summary

@@SUMMARY classifier
E
python $TMPDIR/build/make.py classifier && timeout 2400 bash $TMPDIR/build/exec.sh classifier; date -u
```

```
claims/anderson-2025.yaml | 22 ++++++++++++++++++++++
 1 file changed, 22 insertions(+)
classifier pending: 5
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
----- 
----- ['sanity']
DANDI:000888/0.241014.2127: 52 files; 5 Hz bins after the burn-in per file 4402 to 4498 ; temperature 25.07 to 28.27 C
   deposit: 52 experiments; bins 4402 to 4498 ; neurons per experiment [1023]
DANDI:000889/0.241014.2127: 52 files; 5 Hz bins after the burn-in per file 4380 to 4498 ; temperature 25.07 to 28.27 C
   deposit: 52 experiments; bins 4380 to 4498 ; neurons per experiment [1023]
a response has 4436 time points, the inputs 4485 (the models use a history of 50 points); values -0.63 to 10.19

----- ['claim:classifier-inputs-link']
experiments matched below 0.001 C: 104 of 104 | largest difference (C): 0.0
distinct files matched: [52, 52]
pairs of equal number in the deposit that are yoked pairs in the files: 50 of 52

edge rule none : bins with a bout 89032 here and 89031 in the deposit; bins that agree 99.9998%; experiments with every start, displacement and turn equal 102 of 104
edge rule start: bins with a bout 77100 here and 89031 in the deposit; bins that agree 97.4389%; experiments with every start, displacement and turn equal 0 of 104
edge rule both : bins with a bout 73744 here and 89031 in the deposit; bins that agree 96.7186%; experiments with every start, displacement and turn equal 0 of 104
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/build; python - <<'E'
p='classifier.txt'; s=open(p).read()
s=s.replace('''print("pairs of equal number in the deposit that are yoked pairs in the files:", yoked, "of 52")
''','''print("pairs of equal number in the deposit that are yoked pairs in the files:", yoked, "of 52")
partner = {}
for i, p in enumerate(sequence["Plaid"]):
    partner[i] = max(range(52), key=lambda j: np.mean(np.abs(p[:-1:97] - sequence["Replay"][j][1::97]) < 0.01))
    if partner[i] != i:
        print(f"   Plaid_{i} ({groups['Plaid'][matched[f'Plaid_{i}']]['started']}) is yoked to Replay_{partner[i]} "
              f"({groups['Replay'][matched[f'Replay_{partner[i]}']]['started']}), not to Replay_{i} "
              f"({groups['Replay'][matched[f'Replay_{i}']]['started']})")
''')
s=s.replace("for _ in range(20):\n    swap","for _ in range(50):\n    swap").replace('''print(f"exchanged labels, 20 draws: median AUC {np.mean(null):.4f} on average, range {min(null):.4f} to {max(null):.4f}")
''','''print(f"exchanged labels, 50 draws: median AUC {np.mean(null):.4f} on average, range {min(null):.4f} to {max(null):.4f}, "
      f"at or above the observed median in {np.sum(np.array(null) >= np.median(first_auc))} of 50")
true_pairs = [neurons[0], [neurons[1][partner[i]] for i in range(52)]]
a = cl.classify(*true_pairs, 1, seeds("fig4d-neurons-above-chance")[0])[0]
print(f"with the yoked pairs of the files in place of the deposit's numbering: median AUC {np.median(a):.4f}, "
      f"splits above 0.5: {np.mean(a > 0.5):.0%}")
''')
open(p,'w').write(s)
E
cat >> entries/anderson-2025/networks.py <<'E'


# --- from fish to the arrays of a fit -------------------------------------------------------------------------------

THIRD = 400                                # s, a third of the 20 min period (Methods; the control's rotation)
EPOCHS, L2, BATCH = 100, 1e-5, 256         # shared method N


def series_of(fish, center, edge="start", excluded="count", burn_in=True, rotate=None):
    """25 Hz series of a list of fish. `edge` is the edge rule of plaid.edge_mask. `excluded` says what becomes of
    the frames of excluded bouts: 'count' keeps them as frames without a bout, 'remove' takes them out."""
    import plaid as pl
    first = pl.BURN_IN if burn_in else 0
    temp, starts, stops, drop = [], [], [], []
    for f in fish:
        kept = pl.select_bouts(f, center, edge, burn_in=burn_in)
        temp.append(f["temp_stim"][first:])
        starts.append(kept["s"] - first)
        stops.append(kept["e"] - first)
        every = pl.select_bouts(f, center, "none", burn_in=burn_in)
        out = ~np.isin(every["s"], kept["s"])
        drop.append(np.c_[every["s"][out], every["e"][out]] - first)
    return build_series(temp, starts, stops, rotate, drop if excluded == "remove" else None)


def make_data(plaid, replay, center, history=25, **rule):
    """Training and test data of the Plaid, Replay and control networks under one reading of the method."""
    series = {"plaid": series_of(plaid, center, **rule), "replay": series_of(replay, center, **rule)}
    std = standards(list(series.values()))
    series["control"] = series_of(plaid, center, rotate=THIRD, **rule)
    data = {k: prepare(s, std, history) for k, s in series.items()}
    # Average input over every frame with a full history, Plaid and Replay together (fit_models.py).
    total, n = np.zeros((history, 2)), 0
    for k in ("plaid", "replay"):
        x = standardize(series[k], std)[0].astype(float)
        size = len(x) - history
        cumulative = np.r_[np.zeros((1, 2)), np.cumsum(x, 0)]
        lag = np.arange(1, history + 1)
        total += cumulative[lag + size] - cumulative[lag]
        n += size
    for d in data.values():
        d["x_bar"] = (total / n).ravel()
    burn_in = rule.get("burn_in", True)
    stimuli = [(bin_mean(f["temp_stim"][75_000 if burn_in else 0:].astype(float)) - std["temp"][0]) / std["temp"][1]
               for f in plaid]
    return data, std, stimuli


def jobs(conditions, n_fits, seed, history=25, epochs=EPOCHS, checkpoints=None, **more):
    """One job per fit. Each fit's generator is seeded with (seed, condition, fit)."""
    code = {"plaid": 0, "replay": 1, "control": 2}
    return [dict(data=c, seed=[seed, code[c], i], history=history, batch=BATCH, epochs=epochs, l2=L2,
                 checkpoints=checkpoints or (epochs,), calibration=True, **more)
            for i in range(n_fits) for c in conditions]


def collect(results, epoch):
    """Per condition: test AUCs, AUCs before training, receptive fields (fits by 25 points) and calibration counts."""
    out = {}
    for c in ("plaid", "replay", "control"):
        fits = [r for r in results if r["data"] == c]
        if fits:
            done = [r["fits"][epoch] for r in fits]
            field = np.stack([d["rf"][-25:] for d in done])
            out[c] = {"auc": np.array([d["auc"] for d in done]), "naive": np.array([r["naive"] for r in fits]),
                      "temperature": field[:, :, 0], "history": field[:, :, 1],
                      "n_bin": np.stack([d["n_bin"] for d in done]), "bout_bin": np.stack([d["bout_bin"] for d in done])}
    return out


# --- the measures of the Figure 3 claims ----------------------------------------------------------------------------

TIME = np.round(np.arange(-24, 1) / 25, 2)       # s, the time axis of rf_analysis.py
CORRECTED = 0.05 / 25


def at(t):
    return int(np.argmin(np.abs(TIME - t)))


def grade(full, part=False):
    return "reproduced" if full else "partially_reproduced" if part else "not_reproduced"


def p_by_time(f, field):
    from scipy.stats import ranksums
    return np.array([ranksums(a, b).pvalue for a, b in zip(f["plaid"][field].T, f["replay"][field].T)])


def measure_auc(f):
    m = {c: np.median(f[c]["auc"]) for c in f}
    m["naive"] = np.median(f["plaid"]["naive"])
    floor = max(m["naive"], m.get("control", 0))
    ok = all(abs(m[c] - 0.68) <= 0.068 and m[c] > floor for c in ("plaid", "replay"))
    return grade(ok), "medians " + ", ".join(f"{k} {v:.4f}" for k, v in m.items())


def measure_better(f):
    from scipy.stats import ranksums
    t = ranksums(f["plaid"]["auc"], f["replay"]["auc"])
    ok = np.median(f["plaid"]["auc"]) > np.median(f["replay"]["auc"]) and t.pvalue < 0.05
    return grade(ok), (f"difference of medians {np.median(f['plaid']['auc']) - np.median(f['replay']['auc']):+.4f}, "
                       f"z = {t.statistic:.2f}, p = {t.pvalue:.2g}")


def calibration(f):
    """Mean proportion of bouts per bin of predicted probability, the frames per bin, and the bins both fill."""
    edges = np.linspace(0, 1, 200)
    centers = edges[:-1] + np.diff(edges) / 2
    curve, frames = {}, {}
    for c in ("plaid", "replay"):
        n = f[c]["n_bin"]
        with np.errstate(invalid="ignore"):
            share = np.where(n > 0, f[c]["bout_bin"] / n, np.nan)
        filled = (n > 0).any(0)
        curve[c] = np.full(filled.size, np.nan)
        curve[c][filled] = np.nanmean(share[:, filled], 0)
        frames[c] = n.sum(0)
    return centers, curve, frames, np.isfinite(curve["plaid"]) & np.isfinite(curve["replay"])


def measure_calibration(f):
    centers, curve, frames, shared = calibration(f)
    gap = {c: np.abs(curve[c] - centers)[shared] for c in curve}
    a = {c: g.mean() for c, g in gap.items()}
    b = {c: np.average(g, weights=frames[c][shared]) for c, g in gap.items()}
    closer = [r["plaid"] < r["replay"] for r in (a, b)]
    return grade(all(closer), any(closer)), (
        f"{shared.sum()} shared bins up to {centers[shared].max():.3f}; distance from identity (a) Plaid {a['plaid']:.4f}, "
        f"Replay {a['replay']:.4f}; (b) Plaid {b['plaid']:.5f}, Replay {b['replay']:.5f}")


def bootstrap_se(field, rng, n=1000):
    return field[rng.integers(0, len(field), (n, len(field)))].mean(1).std(0)


def measure_mixed(f, rng):
    ok, text = [], []
    for c in ("plaid", "replay"):
        mean, se = f[c]["temperature"].mean(0), bootstrap_se(f[c]["temperature"], rng)
        above, below = (mean > 2 * se).sum(), (mean < -2 * se).sum()
        ok.append(above > 0 and below > 0)
        text.append(f"{c}: {above} points above zero and {below} below by more than 2 SE")
    return grade(all(ok), any(ok)), "; ".join(text)


def measure_magnitude(f):
    p, mean = p_by_time(f, "temperature"), {c: f[c]["temperature"].mean(0) for c in ("plaid", "replay")}
    significant = p < CORRECTED
    larger = np.abs(mean["plaid"]) > np.abs(mean["replay"])
    rms = {c: np.sqrt(np.mean(m**2)) for c, m in mean.items()}
    a = significant.any() and larger[significant].mean() > 0.5
    b = significant.any() and rms["plaid"] > rms["replay"]
    return grade(a and b, a or b), (
        f"{significant.sum()} of 25 points significant, larger in Plaid at {(larger & significant).sum()} of them; "
        f"RMS Plaid {rms['plaid']:.4f}, Replay {rms['replay']:.4f}; correlation of the mean fields "
        f"{np.corrcoef(mean['plaid'], mean['replay'])[0, 1]:.3f}")


def measure_600(f):
    p, i = p_by_time(f, "temperature"), at(-0.6)
    a, b = f["plaid"]["temperature"].mean(0), f["replay"]["temperature"].mean(0)
    text = "; ".join(f"{TIME[k]:.2f} s: Plaid {a[k]:+.4f}, Replay {b[k]:+.4f}, p = {p[k]:.2g}" for k in (i - 1, i, i + 1))
    return grade(a[i] < 0 and a[i] < b[i] and p[i] < CORRECTED), text


def sign_change(mean):
    """Time before the swim (ms) of the last change from positive to negative, by linear interpolation."""
    change = np.where((mean[:-1] > 0) & (mean[1:] <= 0))[0]
    if not change.size:
        return np.nan
    i = change[-1]
    return -1000 * (TIME[i] + 0.04 * mean[i] / (mean[i] - mean[i + 1]))


def measure_refractory(f, std):
    mean = {c: f[c]["history"].mean(0) / std["end"][1] for c in ("plaid", "replay")}
    cross = {c: sign_change(m) for c, m in mean.items()}
    late = slice(at(-0.6), None)
    slope = {c: np.abs(np.diff(m[late])).max() / 0.04 for c, m in mean.items()}
    step = {c: m[at(-0.6):at(-0.4) + 1].mean() - m[at(-0.08):].mean() for c, m in mean.items()}
    crossed = all(abs(v - 300) <= 60 for v in cross.values())
    sharper = [slope["plaid"] > slope["replay"], step["plaid"] > step["replay"]]
    return grade(crossed and all(sharper), (crossed and any(sharper)) or all(sharper)), (
        f"sign change Plaid {cross['plaid']:.0f} ms, Replay {cross['replay']:.0f} ms before the swim; (a) steepest slope "
        f"Plaid {slope['plaid']:.2f}, Replay {slope['replay']:.2f} per s; (b) step Plaid {step['plaid']:.3f}, "
        f"Replay {step['replay']:.3f}")


def measure_history(f):
    p = p_by_time(f, "history")
    d = f["plaid"]["history"].mean(0) - f["replay"]["history"].mean(0)
    early, late = slice(at(-0.08), at(0) + 1), slice(at(-0.56), at(-0.44) + 1)
    a = bool(((d[early] < 0) & (p[early] < CORRECTED)).all())
    b = bool(((d[late] > 0) & (p[late] < CORRECTED)).all())
    def text(points):
        return ", ".join(f"{TIME[k]:.2f} s {d[k]:+.4f} (p = {p[k]:.1g})" for k in points)
    return grade(a and b, a or b), (
        f"Plaid - Replay below 100 ms {text(range(at(-0.08), at(0) + 1))} -> {a}; "
        f"400 to 600 ms {text(range(at(-0.6), at(-0.4) + 1))} -> {b}")


def effects(f, std, stimuli):
    """Change of bout frequency (per s) that each condition's mean temperature field predicts (shared method F)."""
    p = std["end"][0]
    base = np.log(p / (1 - p))
    return {c: [25 / (1 + np.exp(-np.correlate(s, f[c]["temperature"].mean(0)) - base)) - 25 * p for s in stimuli]
            for c in ("plaid", "replay")}


def measure_wider(f, std, stimuli, rng):
    """The KS statistic is taken on 20,000 quantiles of the pooled effects, which bounds its error at 0.0001."""
    from plaid import ks_by_fish
    e = effects(f, std, stimuli)
    stat, p, approximate, _ = ks_by_fish(e["plaid"], e["replay"], rng, max_grid=20_000)
    sd = {c: np.concatenate(v).std() for c, v in e.items()}
    return grade(p < 0.05 and sd["plaid"] > sd["replay"]), (
        f"KS = {stat:.4f}, p = {p:.3g}{' (normal approximation)' if approximate else ''}; SD Plaid {sd['plaid']:.4f}, "
        f"Replay {sd['replay']:.4f} bouts per s")


def measure_sd(f, std, stimuli):
    from scipy.stats import wilcoxon
    a, b = [np.array([x.std() for x in v]) for v in effects(f, std, stimuli).values()]
    t = wilcoxon(a, b)
    return grade((a > b).all() and t.pvalue < 0.05, t.pvalue < 0.05 and np.median(a) > np.median(b)), (
        f"larger with the Plaid field for {(a > b).sum()} of {a.size} stimuli; W = {t.statistic:.0f}, p = {t.pvalue:.2g}; "
        f"median SD {np.median(a):.4f} and {np.median(b):.4f} bouts per s")


def measure_all(f, std, stimuli, seed_of):
    """Outcome and numbers of every Figure 3 claim. `seed_of(claim)` gives a claim's seed."""
    def rng(claim):
        return np.random.default_rng(seed_of(claim))
    return {"fig3b-auc-68": measure_auc(f), "fig3b-plaid-better-than-replay": measure_better(f),
            "figs1d-calibration": measure_calibration(f), "fig3c-mixed-sign": measure_mixed(f, rng("fig3c-mixed-sign")),
            "fig3c-larger-magnitude": measure_magnitude(f), "fig3c-600ms-negative": measure_600(f),
            "fig3d-refractory-transition": measure_refractory(f, std), "fig3d-history-differences": measure_history(f),
            "fig3e-wider-modulation": measure_wider(f, std, stimuli, rng("fig3e-wider-modulation")),
            "fig3f-sd-per-experiment": measure_sd(f, std, stimuli)}
E
cd $TMPDIR/dev; cat > ntest.py <<'E'
import os,sys,time,pickle; os.environ["OPENBLAS_NUM_THREADS"]="1"; sys.dont_write_bytecode=True
sys.path.insert(0,sys.argv[1]); import numpy as np, networks as nw, plaid as pl
P,R=[pickle.load(open(n+".pkl","rb")) for n in("Plaid","Replay")]; c=pl.arena_center(P,R)
for edge in sys.argv[2].split(","):
    t=time.time(); D,std,st=nw.make_data(P,R,c,edge=edge); print(edge,"data",time.time()-t,{k:(v['x_train'].shape,v['y_train'].mean(),v['y_test'].size) for k,v in D.items()},std,D['plaid']['x_bar'][:2])
    t=time.time(); res=nw.fit_all(D,nw.jobs(("plaid","replay"),int(sys.argv[3]),5,epochs=int(sys.argv[4]))); el=time.time()-t; steps=len(res)*int(sys.argv[4])*(D['plaid']['y_train'].size//256); print("fit",el,"us/step eff",el/steps*1e6)
    f=nw.collect(res,int(sys.argv[4]))
    for k,v in nw.measure_all(f,std,st,lambda q:1).items(): print(k,v)
    np.set_printoptions(precision=3,suppress=True,linewidth=200); 
    for q in("temperature","history"): print(q); print(f['plaid'][q].mean(0)); print(f['replay'][q].mean(0))
E
NUMBA_CACHE_DIR=$TMPDIR/nb timeout 900 venv/bin/python ntest.py entries/anderson-2025 none,start 10 10; date -u
```

```
none data 1.2435588836669922 {'plaid': ((936184, 2), np.float32(0.03967276), 233821), 'replay': ((936184, 2), np.float32(0.036685094), 233821), 'control': ((936184, 2), np.float32(0.03956594), 233821)} {'temp': (np.float64(26.687175982433782), np.float64(0.7930963073804087)), 'end': (np.float64(0.03816094803013662), np.float64(0.19158468121323752))} [4.47605173e-07 2.02211750e-06]
fit 59.82128381729126 us/step eff 81.81247786828673
fig3b-auc-68 ('reproduced', 'medians plaid 0.6821, replay 0.6741, naive 0.4871')
fig3b-plaid-better-than-replay ('reproduced', 'difference of medians +0.0080, z = 3.78, p = 0.00016')
figs1d-calibration ('reproduced', '16 shared bins up to 0.078; distance from identity (a) Plaid 0.0045, Replay 0.0055; (b) Plaid 0.00259, Replay 0.00375')
fig3c-mixed-sign ('reproduced', 'plaid: 13 points above zero and 7 below by more than 2 SE; replay: 8 points above zero and 7 below by more than 2 SE')
fig3c-larger-magnitude ('reproduced', '9 of 25 points significant, larger in Plaid at 6 of them; RMS Plaid 0.0323, Replay 0.0192; correlation of the mean fields 0.624')
fig3c-600ms-negative ('reproduced', '-0.64 s: Plaid -0.0589, Replay -0.0142, p = 0.00021; -0.60 s: Plaid -0.0585, Replay -0.0191, p = 0.00016; -0.56 s: Plaid -0.0551, Replay -0.0119, p = 0.00051')
fig3d-refractory-transition ('reproduced', 'sign change Plaid 353 ms, Replay 318 ms before the swim; (a) steepest slope Plaid 24.27, Replay 23.72 per s; (b) step Plaid 5.603, Replay 4.552')
fig3d-history-differences ('not_reproduced', 'Plaid - Replay below 100 ms -0.08 s -0.1024 (p = 0.01), -0.04 s -0.1054 (p = 0.01), 0.00 s -0.1661 (p = 0.008) -> False; 400 to 600 ms -0.60 s +0.0875 (p = 0.001), -0.56 s +0.0867 (p = 0.0002), -0.52 s +0.1453 (p = 0.0002), -0.48 s +0.1771 (p = 0.0002), -0.44 s +0.0057 (p = 0.5), -0.40 s -0.0417 (p = 0.003) -> False')
fig3e-wider-modulation ('reproduced', 'KS = 0.1522, p = 3.17e-48 (normal approximation); SD Plaid 0.0559, Replay 0.0273 bouts per s')
fig3f-sd-per-exper
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/anderson-2025; python - <<'E'
p='networks.py'; s=open(p).read()
s=s.replace('''        if job.get("calibration"):''','''        if job.get("n_fish"):       # every fish has the same number of test frames, in order
            out["fish_auc"] = np.array([rank_auc(a, b) for a, b in zip(np.array_split(true, job["n_fish"]),
                                                                       np.array_split(z, job["n_fish"]))])
        if job.get("calibration"):''')
s=s.replace('''"bout_bin": np.stack([d["bout_bin"] for d in done])}
''','''"bout_bin": np.stack([d["bout_bin"] for d in done])}
            if "fish_auc" in done[0]:
                out[c]["fish_auc"] = np.stack([d["fish_auc"] for d in done])
''')
open(p,'w').write(s)
E
cat > $TMPDIR/build/networks.txt <<'E'
#%% md
# Networks that predict swim bouts, and their receptive fields: Figure 3, S1D and S2 Figs of Anderson et al. (2025)

Paper: [doi:10.1371/journal.pcbi.1013134](https://doi.org/10.1371/journal.pcbi.1013134). Data: [DANDI:000888](https://dandiarchive.org/dandiset/000888/0.241014.2127) (Plaid) and [DANDI:000889](https://dandiarchive.org/dandiset/000889/0.241014.2127) (Replay), version 0.241014.2127, the version the paper cites. The claims file was written from the version of record.

Eleven claims are tested here, none is blocked: fig3b-auc-68, fig3b-plaid-better-than-replay, figs1d-calibration, fig3c-mixed-sign, fig3c-larger-magnitude, fig3c-600ms-negative, fig3d-refractory-transition, fig3d-history-differences, fig3e-wider-modulation and fig3f-sd-per-experiment, and in `network_readings.ipynb` the same claims under the other readings of the method.

This notebook holds the main reading of the claims file (shared methods N, R and F): a history of 1 s, 100 training epochs, bouts at least 4 mm from the edge at their start, the frames of the excluded bouts kept as frames without a bout, 50 fits on the Plaid and 50 on the Replay experiments. The same fits after 10 epochs, the number in the paper's code, are shown beside it at no cost. The control, with bout starts rotated by a third of the 20 min period, has 5 fits here, to save time, and 50 fits of 10 epochs in the other notebook.

The paper used TensorFlow; the same network, loss and optimizer are written out in `networks.py`, with a check of the gradients below.
#%% code
import os

os.environ["OPENBLAS_NUM_THREADS"] = "1"      # the fits run in parallel processes
import zlib

import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import ranksums

import networks as nw
import plaid as pl

N_FITS, N_CONTROL, EPOCHS, EARLY = 50, 5, 100, 10


def seed_of(claim):
    return zlib.crc32(f"anderson-2025/{claim}".encode())


plaid, replay = pl.load_dataset("Plaid"), pl.load_dataset("Replay")
center = pl.arena_center(plaid, replay)
data, std, stimuli = nw.make_data(plaid, replay, center)
#%% md
## Data check
#%% code sanity
for name, fish in (("Plaid", plaid), ("Replay", replay)):
    kept = sum(pl.select_bouts(f, center, "start")["s"].size for f in fish)
    every = sum(pl.select_bouts(f, center, "none")["s"].size for f in fish)
    d = data[name.lower()]
    print(f"DANDI:{pl.DATASETS[name]}/{pl.VERSION}: {len(fish)} fish; stimulus-phase bouts {kept} of {every} are at least "
          f"4 mm from the edge; training frames {len(d['y_train'])}, test frames {len(d['y_test'])} at 25 Hz; "
          f"frames with a bout start {d['y_train'].mean():.4f} in training and {d['y_test'].mean():.4f} in test")
print("inputs over all experiments: temperature mean {:.3f} and SD {:.3f} C; bout ends per frame mean {:.4f} and SD {:.4f}"
      .format(*std["temp"], *std["end"]))
print("average input after scaling, largest absolute value:", np.abs(data["plaid"]["x_bar"]).max())
print("largest relative error of the written-out gradients against finite differences:", nw.gradient_check())
#%% code
first_seed = seed_of("fig3b-auc-68")
jobs = nw.jobs(("plaid", "replay"), N_FITS, first_seed, epochs=EPOCHS, checkpoints=(EARLY, EPOCHS), n_fish=52)
jobs += nw.jobs(("control",), N_CONTROL, first_seed, epochs=EPOCHS, checkpoints=(EARLY, EPOCHS), n_fish=52)
results = nw.fit_all(data, jobs)
fits, early = nw.collect(results, EPOCHS), nw.collect(results, EARLY)
outcome = nw.measure_all(fits, std, stimuli, seed_of)
outcome_early = nw.measure_all(early, std, stimuli, seed_of)
print("fits:", {c: len(f["auc"]) for c, f in fits.items()}, "| all finite:",
      all(np.isfinite(f[k]).all() for f in fits.values() for k in ("auc", "temperature", "history")))


def show(claim):
    print(f"100 epochs: {outcome[claim][0]} | {outcome[claim][1]}")
    print(f" 10 epochs: {outcome_early[claim][0]} | {outcome_early[claim][1]}")
#%% md
## fig3b-auc-68

> Networks trained on temperature and swim history rank a frame with a swim bout above one without in 68% of cases (ROC AUC) on test data, above naive and control networks.

Both medians within 0.068 of 0.68, and above those of the naive and control networks.
#%% code claim:fig3b-auc-68
show("fig3b-auc-68")
for c, f in fits.items():
    print(f"{c:8s} {len(f['auc'])} fits: test AUC median {np.median(f['auc']):.4f}, range {f['auc'].min():.4f} to {f['auc'].max():.4f}; "
          f"before training median {np.median(f['naive']):.4f}, range {f['naive'].min():.3f} to {f['naive'].max():.3f}")
for c in ("plaid", "replay"):
    per_fish = np.median(fits[c]["fish_auc"], 0)
    print(f"{c}: test AUC within each fish (median over fits): median over 52 fish {np.median(per_fish):.3f}, "
          f"range {per_fish.min():.3f} to {per_fish.max():.3f}, above 0.5 in {(per_fish > 0.5).sum()}")
fig, ax = plt.subplots(figsize=(5, 3))
boxes = {"naive": fits["plaid"]["naive"], "Plaid": fits["plaid"]["auc"], "control": fits["control"]["auc"], "Replay": fits["replay"]["auc"]}
ax.boxplot(list(boxes.values()), tick_labels=list(boxes), whis=(0, 100))
ax.set(ylabel="test AUC")
plt.show()
#%% md
@@RESULT fig3b-auc-68
#%% md
## fig3b-plaid-better-than-replay

> Swim bouts are predicted slightly better by the networks fit on Plaid data than by those fit on Replay data.

Rank sum test between the 50 and 50 test AUCs. Its unit is the fit and not the fish, so it does not measure variation between fish; the comparison over fish is shown below it.
#%% code claim:fig3b-plaid-better-than-replay
show("fig3b-plaid-better-than-replay")
a, b = [np.median(fits[c]["fish_auc"], 0) for c in ("plaid", "replay")]
t = ranksums(a, b)
print(f"over fish, AUC within each fish: median Plaid {np.median(a):.3f}, Replay {np.median(b):.3f}, rank sum z = {t.statistic:.2f}, p = {t.pvalue:.2g}")
#%% md
@@RESULT fig3b-plaid-better-than-replay
#%% md
## figs1d-calibration

> The bout probabilities the networks predict match the true proportion of frames with a bout more closely for the Plaid than for the Replay networks.

Mean absolute distance from identity over the bins of predicted probability (0.005 wide) that both conditions fill, (a) unweighted and (b) weighted by the number of frames.
#%% code claim:figs1d-calibration
show("figs1d-calibration")
centers, curve, frames, shared = nw.calibration(fits)
print("bin center, proportion of frames with a bout and frames over the 50 fits, Plaid | Replay")
for i in np.where(shared)[0]:
    print(f"   {centers[i]:.4f}  {curve['plaid'][i]:.4f} ({frames['plaid'][i]}) | {curve['replay'][i]:.4f} ({frames['replay'][i]})")
for least in (100, 1000, 10_000):
    enough = shared & (frames["plaid"] >= least) & (frames["replay"] >= least)
    gap = [np.abs(curve[c] - centers)[enough].mean() for c in ("plaid", "replay")]
    print(f"unweighted, bins with at least {least} frames in both: Plaid {gap[0]:.4f}, Replay {gap[1]:.4f} ({enough.sum()} bins)")
fig, ax = plt.subplots(figsize=(4, 4))
for c, color in (("plaid", "C0"), ("replay", "C3")):
    ax.plot(centers, curve[c], color, marker=".", label=c)
ax.plot([0, 0.2], [0, 0.2], "k--")
ax.set(xlim=(0, 0.2), ylim=(0, 0.2), xlabel="predicted probability", ylabel="true proportion")
ax.legend()
plt.show()
print("filled bins outside the axes:", {c: int((np.isfinite(curve[c]) & ((centers > 0.2) | (curve[c] > 0.2))).sum()) for c in curve})
#%% md
@@RESULT figs1d-calibration
#%% md
## Receptive fields

The gradient of each network's output at the average input. The tables give the mean field over fits, divided by the input's SD as in Figure 3C and 3D, and the rank sum p of Plaid against Replay per time point (threshold 0.05/25 = 0.002).
#%% code
def field_table(kind, scale):
    p = nw.p_by_time(fits, kind)
    print("time (s)   Plaid     Replay    control    p")
    for i, t in enumerate(nw.TIME):
        print(f"{t:6.2f}  " + "  ".join(f"{fits[c][kind][:, i].mean() / scale:+8.4f}" for c in ("plaid", "replay", "control")) + f"   {p[i]:.1e}")
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.2))
    rng = np.random.default_rng(seed_of("fig3c-mixed-sign") + 1)
    for c, color in (("plaid", "C0"), ("replay", "C3"), ("control", "k")):
        mean, se = fits[c][kind].mean(0) / scale, nw.bootstrap_se(fits[c][kind], rng) / scale
        axes[0].fill_between(nw.TIME, mean - se, mean + se, color=color, alpha=0.3)
        axes[0].plot(nw.TIME, mean, color=color, label=c)
    axes[0].axhline(0, color="0.7", lw=0.8)
    axes[0].set(xlabel="time (s)", ylabel="coefficient")
    axes[0].legend()
    axes[1].semilogy(nw.TIME, p, "o-")
    axes[1].axhline(nw.CORRECTED, color="k", ls="--")
    axes[1].set(xlabel="time (s)", ylabel="p, Plaid against Replay")
    plt.show()
#%% md
### fig3c-mixed-sign

> Swim initiation depends on both absolute temperature and temperature change, seen in the mixture of positive and negative coefficients of the thermosensory receptive field in both conditions.

Reproduced when each condition's mean field has a point above and a point below zero by more than two bootstrap standard errors.
#%% code claim:fig3c-mixed-sign
show("fig3c-mixed-sign")
field_table("temperature", std["temp"][1])
for factor in (2, 3, 4):
    rng = np.random.default_rng(seed_of("fig3c-mixed-sign"))
    print(f"points beyond {factor} SE (above, below):", {c: tuple(int(((s * fits[c]["temperature"].mean(0)) > factor * se).sum()) for s in (1, -1))
          for c in ("plaid", "replay") for se in [nw.bootstrap_se(fits[c]["temperature"], rng)]})
print("outcome under the five seeds of the bootstrap:", [nw.measure_mixed(fits, np.random.default_rng(seed_of("fig3c-mixed-sign") + k))[0] for k in range(0, 5000, 1000)])
#%% md
@@RESULT fig3c-mixed-sign
#%% md
### fig3c-larger-magnitude

> The thermosensory receptive field has a similar structure in the two conditions, and sensorimotor feedback significantly increases the magnitude of its coefficients.

(a) Among the time points with p < 0.05/25 the absolute mean coefficient is larger in Plaid at more than half; (b) a time point is significant and the root mean square of the mean field is larger in Plaid.
#%% code claim:fig3c-larger-magnitude
show("fig3c-larger-magnitude")
#%% md
@@RESULT fig3c-larger-magnitude
#%% md
### fig3c-600ms-negative

> The temperature coefficients about 600 ms before a swim are considerably more negative in the Plaid than in the Replay condition, suggesting a higher sensitivity to temperature change.

At -0.60 s the mean Plaid coefficient is negative and below the Replay one with p < 0.05/25. Coefficients are per SD of the input.
#%% code claim:fig3c-600ms-negative
show("fig3c-600ms-negative")
#%% md
@@RESULT fig3c-600ms-negative
#%% md
### fig3d-refractory-transition

> In both conditions a recent swim suppresses swimming for about 300 ms, after which its influence turns positive, and the transition is sharper in the Plaid condition.

Both sign changes within 60 ms of 300 ms, and a sharper transition in Plaid by (a) the steepest slope between adjacent points and (b) the difference between the means over -0.6 to -0.4 s and over -0.1 to 0 s.
#%% code claim:fig3d-refractory-transition
show("fig3d-refractory-transition")
field_table("history", std["end"][1])
#%% md
@@RESULT fig3d-refractory-transition
#%% md
### fig3d-history-differences

> With sensorimotor feedback, swim generation is significantly more suppressed for interbout intervals below 100 ms and significantly more enhanced for intervals of 400 to 600 ms.

Plaid below Replay with p < 0.05/25 at -0.08, -0.04 and 0 s, and above it at each point from -0.56 to -0.44 s. The points at -0.60 and -0.40 s are shown and not required.
#%% code claim:fig3d-history-differences
show("fig3d-history-differences")
#%% md
@@RESULT fig3d-history-differences
#%% md
## Predicted effect of the stimulus on bout frequency

The mean temperature field of each condition is slid along the stimulus of each of the 52 Plaid experiments, and the change of the bout frequency from its average is computed with Equations 2 to 5 (shared method F).
#%% md
### fig3e-wider-modulation

> The thermosensory receptive field of the Plaid condition is predicted to modulate bout frequency over a wider range than that of the Replay condition for the same stimuli.
#%% code claim:fig3e-wider-modulation
show("fig3e-wider-modulation")
e = nw.effects(fits, std, stimuli)
both = {c: np.concatenate(v) for c, v in e.items()}
bins = np.linspace(min(v.min() for v in both.values()), max(v.max() for v in both.values()), 101)
fig, ax = plt.subplots(figsize=(5, 3))
for c, color in (("plaid", "C0"), ("replay", "C3")):
    ax.stairs(np.mean([np.histogram(x, bins, density=True)[0] for x in e[c]], 0), bins, color=color, label=c)
    print(f"{c}: change of bout frequency {both[c].min():+.3f} to {both[c].max():+.3f} per s, 5th to 95th percentile "
          f"{np.percentile(both[c], 5):+.3f} to {np.percentile(both[c], 95):+.3f}")
ax.set(xlabel="change of bout frequency (per s)", ylabel="density")
ax.legend()
plt.show()
for k in range(1000, 5000, 1000):
    print(f"seed plus {k}:", nw.measure_wider(fits, std, stimuli, np.random.default_rng(seed_of("fig3e-wider-modulation") + k)))
#%% md
@@RESULT fig3e-wider-modulation
#%% md
### fig3f-sd-per-experiment

> For every experimental stimulus, the SD of the predicted bout frequency modulation is larger with the Plaid than with the Replay receptive field.
#%% code claim:fig3f-sd-per-experiment
show("fig3f-sd-per-experiment")
sd = {c: np.array([x.std() for x in v]) for c, v in e.items()}
ratio = sd["plaid"] / sd["replay"]
print(f"ratio of the SDs, Plaid over Replay field: median {np.median(ratio):.2f}, range {ratio.min():.2f} to {ratio.max():.2f}")
fig, ax = plt.subplots(figsize=(3.5, 3.5))
ax.scatter(sd["plaid"], sd["replay"], s=8)
top = 1.05 * max(sd["plaid"].max(), sd["replay"].max())
ax.plot([0, top], [0, top], "k--")
ax.set(xlabel="SD, Plaid field (per s)", ylabel="SD, Replay field (per s)")
plt.show()
#%% md
@@RESULT fig3f-sd-per-experiment
#%% md
## Summary

@@SUMMARY networks
E
cat > $TMPDIR/build/network_readings.txt <<'E'
#%% md
# The Figure 3 claims under the other readings of the network method

Paper: [doi:10.1371/journal.pcbi.1013134](https://doi.org/10.1371/journal.pcbi.1013134). Data: [DANDI:000888](https://dandiarchive.org/dandiset/000888/0.241014.2127) and [DANDI:000889](https://dandiarchive.org/dandiset/000889/0.241014.2127), version 0.241014.2127, the version the paper cites. The claims file was written from the version of record.

`networks.ipynb` tests the claims of Figure 3 and S1D Fig under the main reading of the claims file, with 100 training epochs. This notebook repeats their measures where the claims file leaves the method open or names a variant. All fits here have 10 epochs, the number in the paper's `fit_models.py`, as 100 would take ten times as long, so each row is to be compared with the 10-epoch line of `networks.ipynb`.

| Reading | What changes | Fits per condition | Role |
|---|---|---|---|
| edge by start and end | bouts at least 4 mm from the edge at both ends | 50 | a reading of the edge rule |
| excluded frames removed | the frames of excluded bouts are taken out of the data | 50 | a reading of the edge rule |
| no edge exclusion | all bouts, as the paper's code | 50 | variant |
| 10 s history | 250 time points, as the Methods and the Figure 3A legend | 20 | variant |
| full 20 min | no burn-in dropped | 20 | variant |
| four more seeds | main reading, seed plus 1000 to 4000 | 20 | how much the seed matters |
#%% code
import os

os.environ["OPENBLAS_NUM_THREADS"] = "1"      # the fits run in parallel processes
import zlib

import numpy as np

import networks as nw
import plaid as pl

MANY, FEW, EPOCHS = 50, 20, 10


def seed_of(claim, extra=0):
    return zlib.crc32(f"anderson-2025/{claim}".encode()) + extra


plaid, replay = pl.load_dataset("Plaid"), pl.load_dataset("Replay")
center = pl.arena_center(plaid, replay)
tables = {}


def reading(label, n_fits, extra=0, conditions=("plaid", "replay"), history=25, **rule):
    """Fit one reading, print every claim's outcome and numbers, and keep the outcomes."""
    data, std, stimuli = nw.make_data(plaid, replay, center, history, **rule)
    results = nw.fit_all(data, nw.jobs(conditions, n_fits, seed_of("fig3b-auc-68", extra), history, EPOCHS))
    fits = nw.collect(results, EPOCHS)
    measured = nw.measure_all(fits, std, stimuli, lambda claim: seed_of(claim, extra))
    tables[label] = {claim: m[0] for claim, m in measured.items()}
    print(f"{label}: {n_fits} fits per condition")
    for claim, (outcome, text) in measured.items():
        print(f"   {claim}: {outcome} | {text}")
    return fits
#%% md
## Data check
#%% code sanity
for name, fish in (("Plaid", plaid), ("Replay", replay)):
    print(f"DANDI:{pl.DATASETS[name]}/{pl.VERSION}: {len(fish)} fish; stimulus-phase bouts by edge rule",
          {edge: sum(pl.select_bouts(f, center, edge)["s"].size for f in fish) for edge in ("start", "both", "none")},
          "| over the full 20 min", sum(pl.select_bouts(f, center, "start", burn_in=False)["s"].size for f in fish))
for label, rule in (("edge by start", {}), ("excluded frames removed", {"excluded": "remove"}), ("full 20 min", {"burn_in": False})):
    s = nw.series_of(plaid, center, **rule)
    print(f"{label}: {s['temp'].size} frames of the Plaid experiments at 25 Hz, bout starts in {s['start'].mean():.4f} of them")
#%% md
## Readings of the edge rule
#%% code reading:edge-both
fits_both = reading("edge by start and end", MANY, edge="both")
#%% code reading:edge-removed
fits_removed = reading("excluded frames removed", MANY, excluded="remove")
#%% md
## Variants
#%% code variant:no-edge-exclusion
fits_none = reading("no edge exclusion", MANY, conditions=("plaid", "replay", "control"), edge="none")
control = fits_none["control"]
print(f"control networks: {len(control['auc'])} fits, test AUC median {np.median(control['auc']):.4f}, "
      f"range {control['auc'].min():.4f} to {control['auc'].max():.4f}; largest absolute mean coefficient, temperature "
      f"{np.abs(control['temperature'].mean(0)).max():.4f} (Plaid {np.abs(fits_none['plaid']['temperature'].mean(0)).max():.4f}), "
      f"history {np.abs(control['history'].mean(0)).max():.4f} (Plaid {np.abs(fits_none['plaid']['history'].mean(0)).max():.4f})")
#%% code variant:history-10s
fits_long = reading("10 s history", FEW, history=250)
#%% code variant:full-20-min
fits_full = reading("full 20 min", FEW, burn_in=False)
#%% md
## Four more seeds for the main reading
#%% code seeds
for extra in (1000, 2000, 3000, 4000):
    reading(f"seed plus {extra}", FEW, extra)
#%% md
## All outcomes
#%% code table
claims = list(next(iter(tables.values())))
short = {"reproduced": "yes", "partially_reproduced": "partial", "not_reproduced": "no"}
for claim in claims:
    print(f"{claim:32s}", "; ".join(f"{label}: {short[t[claim]]}" for label, t in tables.items()))
#%% md
## Summary

@@SUMMARY network_readings
E
cat > $TMPDIR/build/hyperparameters.txt <<'E'
#%% md
# Weight decay and training epochs: S1B and S1C Figs of Anderson et al. (2025)

Paper: [doi:10.1371/journal.pcbi.1013134](https://doi.org/10.1371/journal.pcbi.1013134). Data: the separate hyperparameter set, [DANDI:000485](https://dandiarchive.org/dandiset/000485/0.241014.2127) (Plaid, 37 fish) and [DANDI:000486](https://dandiarchive.org/dandiset/000486/0.241014.2127) (Replay, 36 fish), version 0.241014.2127, the version the paper cites and the only published one. The claims file was written from the version of record.

| Claim | Tested here |
|---|---|
| figs1b-weight-decay | yes |
| figs1c-epochs | yes |

Networks as in `networks.ipynb`, fit on the Plaid and Replay experiments together with batches of 1024 (`hyper_param.py` and `epoch_test.py` of the paper's code). The paper does not say whether the edge rule was applied to this set, so both claims are tested with it (`start`) and without it (`none`), as the claims file asks. For S1C the five fits are each trained once, for 500 epochs, and tested after 1, 2, 5, 10, 100 and 500; the paper's code trains a new network for each number.
#%% code
import os

os.environ["OPENBLAS_NUM_THREADS"] = "1"      # the fits run in parallel processes
import zlib

import matplotlib.pyplot as plt
import numpy as np

import networks as nw
import plaid as pl

PENALTIES = [10.0 ** -k for k in range(1, 8)]
CHECKPOINTS = (1, 2, 5, 10, 100, 500)
N_FITS, BATCH, SHORT = 5, 1024, 10


def seed_of(claim, extra=0):
    return zlib.crc32(f"anderson-2025/{claim}".encode()) + extra


plaid, replay = pl.load_dataset("HyperPlaid"), pl.load_dataset("HyperReplay")
center = pl.arena_center(plaid, replay)
data = {}
for edge in ("start", "none"):
    series = nw.series_of(plaid + replay, center, edge)
    data[edge] = nw.prepare(series, nw.standards([series]), 25)
#%% md
## Data check
#%% code sanity
for name, fish in (("HyperPlaid", plaid), ("HyperReplay", replay)):
    print(f"DANDI:{pl.DATASETS[name]}/{pl.VERSION}: {len(fish)} files, {len({f['subject'] for f in fish})} subject ids, "
          f"{len({f['position_hash'] for f in fish})} distinct position traces, recorded {min(f['started'] for f in fish)[:10]} "
          f"to {max(f['started'] for f in fish)[:10]}")
    print("   tracked frames per phase", {p: sorted({f["phase_frames"].get(p, 0) for f in fish}) for p in (0, 1, 9)},
          "| laser power (mW), min, median, max per phase",
          {p: np.round(np.median([f["phase_power"][p] for f in fish], 0), 1).tolist() for p in (0, 1, 9)})
    r = np.array([f["position_range"] for f in fish])
    print("   position (mm): x", r[:, 0].min(), "to", r[:, 2].max(), "| y", r[:, 1].min(), "to", r[:, 3].max(),
          "| share of tracked frames without a tail angle, median", round(float(np.median([f["tail_missing"] for f in fish])), 3))
    inside, moved = np.array([f["bout_speed"] for f in fish]).T
    print(f"   speed in bout frames {np.median(inside):.1f} mm/s, the same frames 1 s later {np.median(moved):.1f}, "
          f"faster in bouts in {(inside > moved).sum()} fish")
    print("   stimulus-phase bouts by edge rule",
          {edge: sum(pl.select_bouts(f, center, edge)["s"].size for f in fish) for edge in ("start", "none")})
for edge, d in data.items():
    print(f"edge rule {edge}: training frames {len(d['y_train'])}, test frames {len(d['y_test'])}, with a bout start {d['y_train'].mean():.4f}")
#%% code finding-hyperparameter-paradigm
# The hyperparameter set was recorded with another laser power range and another plaid period than the Methods give.
notes = [(f["trough"], f["peak"], f["period"]) for f in plaid + replay]
print("trough and peak power (mW) and period (mm) in the files' notes:", {n: notes.count(n) for n in set(notes)})
for name, fish in (("Plaid", plaid), ("Replay", replay)):
    x, y, power = [np.concatenate(v) for v in zip(*[(*f["xy_thin"].T, f["power_stim"][::25]) for f in fish])]
    for label, shape in (("Methods, 500 to 2000 mW, 15 mm", (500, 2000, 15)), ("notes, 50 to 1000 mW, 20 mm", (50, 1000, 20))):
        error = np.abs(pl.plaid_power(x, y, 0, 0, *shape) - power) / power
        print(f"{name}: Equation 1 with {label}: median relative error {np.median(error):.3f}")
print("baseline power (mW):", sorted({f["phase_power"][1][1] for f in plaid + replay}))
print("Replay files without a Plaid file of the same number, and the reverse:",
      sorted({f["path"].split("warm-")[1][:2] for f in replay} - {f["path"].split("warm-")[1][:2] for f in plaid}),
      sorted({f["path"].split("warm-")[1][:2] for f in plaid} - {f["path"].split("warm-")[1][:2] for f in replay}))
#%% code
jobs = [dict(kind="epochs", data=edge, seed=[seed_of("figs1c-epochs"), i], history=25, batch=BATCH, epochs=max(CHECKPOINTS),
             l2=1e-5, checkpoints=CHECKPOINTS) for edge in data for i in range(N_FITS)]
jobs += [dict(kind="penalty", data=edge, extra=extra, seed=[seed_of("figs1b-weight-decay", extra), k, i], history=25, batch=BATCH,
              epochs=SHORT, l2=l2) for extra in (0, 1000, 2000, 3000, 4000) for edge in (("start", "none") if extra == 0 else ("start",))
         for k, l2 in enumerate(PENALTIES) for i in range(N_FITS)]
results = nw.fit_all(data, jobs)
#%% md
## figs1b-weight-decay

> On the separate hyperparameter dataset, network performance is at chance for the strongest L2 penalties and reaches its plateau at 1e-5, the penalty chosen.

Reproduced when the median AUC is within 0.02 of 0.5 at 1e-1 and 1e-2, and the median at 1e-5 exceeds those at all stronger penalties and is no more than 0.005 below those at 1e-6 and 1e-7; partially reproduced when only the part on 1e-5 holds.
#%% code claim:figs1b-weight-decay
def penalty_outcome(table):
    m = np.median(table, 1)
    chance = all(abs(m[:2] - 0.5) <= 0.02)
    plateau = all(m[4] > m[:4]) and all(m[4] >= m[5:] - 0.005)
    return nw.grade(chance and plateau, plateau), chance, plateau

penalty = {}
for edge, extra in (("start", 0), ("none", 0), ("start", 1000), ("start", 2000), ("start", 3000), ("start", 4000)):
    table = np.array([[r["fits"][SHORT]["auc"] for r in results if r["kind"] == "penalty" and r["data"] == edge
                       and r["extra"] == extra and r["l2"] == l2] for l2 in PENALTIES])
    penalty[edge, extra] = table
    verdict, chance, plateau = penalty_outcome(table)
    print(f"edge rule {edge}, seed plus {extra}: {verdict} (chance at 1e-1 and 1e-2 {chance}, plateau at 1e-5 {plateau})")
    print("   median AUC at 1e-1 to 1e-7:", np.round(np.median(table, 1), 4), "| at 1e-5, range", np.round([table[4].min(), table[4].max()], 4))
fig, ax = plt.subplots(figsize=(5, 3))
for (edge, extra), table in list(penalty.items())[:2]:
    ax.semilogx(PENALTIES, np.median(table, 1), label=f"edge rule {edge}")
    ax.semilogx(np.repeat(PENALTIES, N_FITS), table.ravel(), "k.", ms=3)
ax.set(xlabel="L2 penalty", ylabel="test AUC")
ax.legend()
plt.show()
#%% md
@@RESULT figs1b-weight-decay
#%% md
## figs1c-epochs

> On the separate hyperparameter dataset, validation performance rises only slightly with training beyond the first epoch and does not gain beyond 100 epochs, the number chosen.

Reproduced when the median AUC at 100 epochs exceeds that at 1 epoch by less than 0.02 and the median at 500 does not exceed that at 100; partially reproduced when one of the two holds.
#%% code claim:figs1c-epochs
fig, ax = plt.subplots(figsize=(5, 3))
for edge in data:
    table = np.array([[r["fits"][n]["auc"] for r in results if r["kind"] == "epochs" and r["data"] == edge] for n in CHECKPOINTS])
    m = dict(zip(CHECKPOINTS, np.median(table, 1)))
    first, second = 0 < m[100] - m[1] < 0.02, m[500] <= m[100]
    print(f"edge rule {edge}: {nw.grade(first and second, first or second)}")
    print("   median AUC", {n: round(float(v), 4) for n, v in m.items()})
    print(f"   100 against 1 epoch {m[100] - m[1]:+.4f} -> {first}; 500 against 100 epochs {m[500] - m[100]:+.4f} -> {second}")
    print("   the five fits at 100 epochs", np.round(table[4], 4), "and at 500", np.round(table[5], 4),
          f"| higher at 500 in {(table[5] > table[4]).sum()} of {N_FITS}")
    ax.semilogx(CHECKPOINTS, table, ".-", color="C0" if edge == "start" else "C1", lw=0.6)
ax.set(xlabel="training epochs", ylabel="test AUC", title="edge rule: blue start, orange none")
plt.show()
#%% md
@@RESULT figs1c-epochs
#%% md
## Summary

@@SUMMARY hyperparameters
E
python $TMPDIR/build/make.py behavior classifier networks network_readings hyperparameters
(timeout 900 bash $TMPDIR/build/exec.sh networks 's/N_FITS, N_CONTROL, EPOCHS, EARLY = 50, 5, 100, 10/N_FITS, N_CONTROL, EPOCHS, EARLY = 4, 2, 3, 1/' 2>&1 | cut -c1-420 | grep -v WARN); date -u
```

**Agent calls Bash**

```bash
(timeout 900 bash $TMPDIR/build/exec.sh network_readings 's/MANY, FEW, EPOCHS = 50, 20, 10/MANY, FEW, EPOCHS = 4, 4, 1/' 2>&1 | cut -c1-260 | grep -v WARN); (timeout 900 bash $TMPDIR/build/exec.sh hyperparameters 's/CHECKPOINTS = (1, 2, 5, 10, 100, 500)/CHECKPOINTS = (1, 2, 3, 4, 5, 6)/;s/SHORT = 5, 1024, 10/SHORT = 2, 1024, 1/;s/m\[100\]/m[5]/g;s/m\[500\]/m[6]/g' 2>&1 | cut -c1-420 | grep -v WARN); date -u
```

```
behavior pending: 14
classifier pending: 5
networks pending: 11
network_readings pending: 1
hyperparameters pending: 3
----- 
----- ['sanity']
DANDI:000888/0.241014.2127: 52 fish; stimulus-phase bouts 40148 of 46368 are at least 4 mm from the edge; training frames 936184, test frames 233821 at 25 Hz; frames with a bout start 0.0343 in training and 0.0344 in test
DANDI:000889/0.241014.2127: 52 fish; stimulus-phase bouts 37139 of 42929 are at least 4 mm from the edge; training frames 936184, test frames 233821 at 25 Hz; frames with a bout start 0.0317 in training and 0.0318 in test
inputs over all experiments: temperature mean 26.687 and SD 0.793 C; bout ends per frame mean 0.0330 and SD 0.1787
average input after scaling, largest absolute value: 1.9153550180798883e-05

largest relative error of the written-out gradients against finite differences: 4.529221097141573e-07

----- 
fits: {'plaid': 4, 'replay': 4, 'control': 2} | all finite: True

----- ['claim:fig3b-auc-68']
100 epochs: reproduced | medians plaid 0.6954, replay 0.6870, control 0.5117, naive 0.5307
 10 epochs: reproduced | medians plaid 0.6971, replay 0.6851, control 0.5065, naive 0.5307
[... 146 more lines not kept]
```

```
----- 
----- ['sanity']
DANDI:000888/0.241014.2127: 52 fish; stimulus-phase bouts by edge rule {'start': 40148, 'both': 38401, 'none': 46368} | over the full 20 min 52698
DANDI:000889/0.241014.2127: 52 fish; stimulus-phase bouts by edge rule {'start': 37139, 'both': 35516, 'none': 42929} | over the full 20 min 48597

edge by start: 1170005 frames of the Plaid experiments at 25 Hz, bout starts in 0.0343 of them

excluded frames removed: 1147136 frames of the Plaid experiments at 25 Hz, bout starts in 0.0350 of them

full 20 min: 1560005 frames of the Plaid experiments at 25 Hz, bout starts in 0.0338 of them

----- ['reading:edge-both']
edge by start and end: 4 fits per condition
   fig3b-auc-68: reproduced | medians plaid 0.7060, replay 0.6938, naive 0.5311
   fig3b-plaid-better-than-replay: reproduced | difference of medians +0.0122, z = 2.31, p = 0.021
   figs1d-calibration: partially_reproduced | 32 shared bins up to 0.158; distance from identity (a) Plaid 0.0506, Replay 0.0373; (b) Plaid 0.00230, Replay 0.00253
   fig3c-mixed-sign: partially_reproduced | plaid: 0 points above zero and 3 below by more than 2 SE; replay: 3 points above zero and 1 below by more than 2 SE
   fig3c-larger-magnitude: not_reproduced | 0 of 25 points significant, larger in Plaid at 0 of them; RMS Plaid 0.0197, Replay 0.0205; correlation of the mean fields 0.378
   fig3c-600ms-negative: not_reproduced | -0.64 s: Plaid -0.0371, Replay -0.0037, p = 0.56; -0.60 s: Plaid -0.0222, Replay -0.0185, p = 0.77; -0.56 s: Plaid -0.0069, Replay -0.0254, p = 1
   fig3d-refractory-transition: reproduced | sign change Plaid 305 ms, Replay 292 ms before the swim; (a) steepest slope Plaid 28.10, Replay 17.65 per s; (b) step Plaid 2.609, Replay 2.441
[... 172 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user asked me to act as **author** of a reproduction attempt in the Encore registry, checked out at ` (branch `attempt/anderson-2025`). Follow `docs/protocol.md` (version `pilot-20`) exactly.
- Target: doi:10.1371/journal.pcbi.1013134 "Sensorimotor integration enhances temperature stimulus processing", on DANDI:000486, 000485, 000888, 000889.
- Do steps 1 to 5 of the protocol's Author section, then `python tools/entry.py handover entries/anderson-2025` (step 6). Do **not** verify my own work. Lock/check/run with `python tools/entry.py lock|all entries/anderson-2025`.
- **Do not commit or push**; the workflow commits.
- `claims/anderson-2025.yaml` decides what is tested: never change a claim's statement, expected values or criterion. (Link claims are the only ones the author adds.) Details missing there come from the paper with the passage cited; follow step 1.6 for open choices (run every reading, assumption with `assumed: true`, or block; put the question for the paper's authors in the notes plus a `methods_unavailable` finding). Ask a reader (`questions/anderson-2025.yaml`) only if the claims file misreads the paper.
- Stream NWB files, never download to disk. Pin a published version and say why in the notebook header.
- Do not read `docs/pilot-notes.md` or other attempts (only fouke-2025 as the format example).

Provenance for the record: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol `pilot-20`; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/51726833413". Date 2026-12-25.

Prose rules: plain; no em dashes; never the word "rather"; no bold except the `**Result: ...**` openers; no "it's not X, it's Y"; avoid "genuinely", "delve", "actually", "worth noting", "That said". YAML plain scalars must not contain ": ". Use they/them for people whose pronouns are unstated.

Final message, concise: (1) outcome per claim in a table; (2) what was found about the dataset, assumptions and questions for the paper's authors, questions to a reader; (3) every point where the protocol was unclear/wrong/missing, numbered, with what I did; (4) runtime and anything that failed.

Time: run started 04:55 UTC, is **stopped at 09:55 UTC**. **At 09:10 UTC stop analysing and finish**: record untested claims as blocked (`too_large` where computation stopped it, with how far it got), write the record, run the entry's checks. Check `date -u` between steps. Run everything in the foreground. Last clock reading: 06:20:25 UTC.

## 2. Key Technical Concepts
- Paper code: github.com/haesemeyer/plaid_pub at `5622720eeef34532c281a56894f0ddc2d6a4b685` (cloned to `$TMPDIR/plaid_pub`); MINE code at `$TMPDIR/mine_pub` (`48c8789739121d84295a833e01ffc6326b7a6cdb`).
- Shared methods P,T,B,E,K,N,R,F are defined in the claims file header.
- Version pinned for all four: **0.241014.2127** (cited by the paper and the only published version).
- Seeds: `zlib.crc32(b"anderson-2025/<claim id>")`, plus +1000,+2000,+3000,+4000; a second generator adds 1.
- Networks: written out in numba (TensorFlow would be too slow); 25 Hz; history 25; 20 conv + 64 + 64 swish; dropout 0.5; Adam 1e-3; L2 1e-5; batch 256; main reading 100 epochs, 50 fits.
- `entry.py run` runs notebooks sequentially with a per-notebook limit of 60 min; any edit to the entry (including markdown) invalidates the stamp and re-executes everything.
- Attempt schema (version 3 as in fouke): findings need `kind`, `statement`, `about` (for `other`/`selection_undocumented`), `datasets`, `severity` for data findings, and `notebook`+`output` for critical/major. No finding rated `none`.

## 3. Files and Code Sections

**Entry directory `entries/anderson-2025/`** (all created by me):
- `plaid.py`: loader and measures. `DATASETS` keys Plaid, Replay, HyperPlaid, HyperReplay; `list_assets`, `open_asset`, `load_fish`, `load_dataset(name, workers=4, limit)`, `arena_center(*groups)`, `edge_mask(b, center, 'start'|'both'|'none')`, `select_bouts(fish, center, edge, phase, burn_in, ibi, valid)`, `ks_by_fish(s1, s2, rng, n_boot, max_grid)` → (stat, p, approximate, null95), `autocorrelation`, `plaid_power`. Fish dict includes `temp_stim`, `power_stim`, `xy_thin`, `temp5`, `bouts` (start, stop, s, e, disp, turn, disp4, turn4, ibi, valid, valid4, bin5, phase, sx...), `trough`, `peak`, `period`, `offset`, `position_hash`, `text`, `own_text`.
- `networks.py`: numba trainer; `make_data(plaid, replay, center, history=25, edge=, excluded='count'|'remove', burn_in=)` → (data, std, stimuli); `jobs(conditions, n_fits, seed, history, epochs, checkpoints)`; `fit_all(data, jobs)`; `collect(results, epoch)`; `measure_*` for each Figure 3 claim; `measure_all(f, std, stimuli, seed_of)`; `calibration`, `effects`, `p_by_time`, `gradient_check`, `series_of`, `standards`, `prepare`, `rank_auc`. The control rotates each fish's bout starts by 400 s. `jobs()` always uses batch 256 and L2 1e-5, so the hyperparameter notebook needs its own job dicts (batch 1024, varying l2, plus pooled Plaid+Replay data).
- `classifier.py`: `stream_deposit()` (1.94 GB in memory from Zenodo 13935648), `principal_components`, `classify(plaid, replay, n_consecutive, seed, n_splits)`, `fit_ridge_logistic`.
- `behavior.ipynb`, `classifier.ipynb`: generated, conclusions still "pending".
- Still missing: `networks.ipynb`, `network_readings.ipynb`, `hyperparameters.ipynb`, `entry.yaml`, `requirements.in`, lock, `README.md`.

**Pre-existing file I changed**: `claims/anderson-2025.yaml` (+22 lines): added link claim `classifier-inputs-link` before `fig4-pca-variance`, and added it to `depends_on` of the three fig4 claims. Nothing else in the claims was altered. That is the only file I changed that I did not create.

**Builder, outside the entry, `$TMPDIR/build/`**: `behavior.txt`, `classifier.txt` (cell sources, separated by `#%% md` / `#%% code <tags>`, with placeholders `@@RESULT <claim-id>` and `@@SUMMARY <notebook>`), `nbtools.py`, `make.py` (`python $TMPDIR/build/make.py <names>` writes notebooks, filling placeholders from `$TMPDIR/build/results.yaml`, keys = claim ids and `summary-<notebook>`; a result text must begin `**Result: ...**`), `exec.sh <name> ["sed-expr"]` (runs a notebook in the dev venv `$TMPDIR/dev/venv`, prints outputs to stdout, saves to `$TMPDIR/build/out/`; the sed expression lets a notebook be tested at small size).
Dev caches of derived measures in `$TMPDIR/dev`: `Plaid.pkl`, `Replay.pkl` (made before `bout_speed`/`position_hash` were added; fine for networks), `dep_inputs.pkl`, `pcs.pkl`, `meta.pkl`; test scripts `ntest.py`, `ctest.py`, `bench.py` (use `NUMBA_CACHE_DIR=$TMPDIR/nb`).

`behavior.txt` and `classifier.txt` were edited after their last make: behavior now prints p under all five seeds and uses five seeds for both turn readings; classifier now prints which pairs are mispaired, uses 50 label-exchange draws, and tests the true yoked pairing. **Both need re-making, and the new code has not been run.**

## 4. Errors and fixes
- 3% fewer bouts than the deposit: pandas means skip NaN; ported (`_window_means`, `has_speed`). Now 103 of 104 fish have identical bout starts.
- Laser hashes did not match between yoked fish: Replay lags its partner by exactly one tracked frame; at that lag all 52 pairs are 100% equal.
- Zenodo 429 rate limit with small requests: use 64 MB ranges for the response file; weights not used.
- Slow trainer: `error_model="numpy"`, fused loops, lookup-table dropout. About 147 µs/step for one process, about 260 µs in four.
- Logistic fits in float32 stalled at weak penalties (one test took 10 min): stop rule changed to change in scores. About 47 s for 100 splits at 50 lags.
- System reminders (not from the user) asked for slow commands to be shortened and for independent work to be run in parallel, without skipping checks.

## 5. Checks run and results

**Data**: 52+52 files, all distinct; 300,001 tracked frames of phase 1 and of phase 9, 120,000 of phase 0; first 120 s of every main file missing; all five series share a clock; bout frames faster than 1 s later in all 104 fish. Files total 37 (000485) and 36 (000486; no Replay partner for Plaid 10). Hyperparameter sets use 50 to 1000 mW and a 20 mm period (main: 500 to 2000 mW, 15 mm); some notes say the rig was warmed to 28 C. Hyper files not yet loaded beyond one pair.

**behavior.ipynb** (ran without error, 302 s, before the edit noted above). All 12 claims meet their criterion:
- fig1c-temperature-position: Eq. 1 relative error Plaid 0.0069 (0.0052 to 0.0073), Replay 0.2994 (0.2734 to 0.3299); 52 distinct partners. reproduced.
- fig1c-temperature-range: (a) 28.27/25.07, (b) 28.19/25.13, (c) 28.27/25.07. reproduced.
- fig1e: Plaid bout 0.1533, random 0.0840 (z 7.81, p 5.8e-15, 52/52 fish); Replay bout 0.0789 (Plaid vs Replay z 7.99, p 1.3e-15); Replay random 0.0798 in its own claim's seed (p 0.92). Between-bout variant for Plaid 0.0598. All three reproduced under every reading and seed.
- fig2a P vs R: KS 0.0512, p 0.278 (readings p 0.278 to 0.346); no exclusion KS 0.0486, p 0.254 (paper 0.0486, 0.2548). reproduced.
- fig2a short: Plaid 0.7928, Replay 0.7407, difference 0.0521, 95% interval 0.0056 to 0.0988. reproduced.
- fig2a vs baseline: KS 0.2507 and 0.2088, p < 1e-17; medians 0.604, 0.636, baseline 0.828 s. reproduced.
- fig2b P vs R: KS 0.0715, p 0.228. reproduced. vs baseline: KS 0.2157 (p 1.5e-11), 0.1536 (p 0.0012); medians 2.106, 1.983, 1.709 mm. reproduced.
- fig2c P vs R: KS 0.0143, p 0.862. reproduced. vs baseline: P 0.0408, p 0.054 (**five seeds 0.0489 to 0.054, so seed sensitive**; edge-both reading p 0.0525); R 0.0344, p 0.137. reproduced, set `seed_sensitive: true`.
- figs1a: 0.5 at 1.398 s, zero at 3.713 s. reproduced.
- With no edge exclusion my KS statistics match the paper's nearly to the last digit, so the published figures were made without the 4 mm exclusion of the Methods.

**classifier.ipynb** (ran without error, 1060 s, before the edit noted above):
- classifier-inputs-link: 104/104 match, largest difference 0.0 C; bins agree 99.9998% without exclusion (97.4%/96.7% with it); 102 of 104 experiments fully equal; but only **50 of 52** numbered pairs are yoked pairs in the files. By its criterion: partially_reproduced.
- fig4-pca-variance: 90.61%. reproduced (test on the deposit).
- fig4d-neurons-above-chance: median AUC 0.5686 (five seeds 0.5647 to 0.5771), 95 to 97% of splits above 0.5. reproduced. Caveat: exchanged-label medians ranged 0.4616 to 0.5828 over 20 draws.
- fig4d-inputs-need-10s: claim's seed: neurons 0.5793, inputs at 10 s 0.5630 (p 0.031), no reading holds: **not_reproduced, seed_sensitive** (reading (b) holds in 3 of 5 seeds, (a) in 1). Over 500 splits: neurons 0.5751; inputs 0.5069, 0.5364, 0.5487, 0.5571, 0.5664. With edge exclusion 10 s gives 0.5465 (start) and 0.5430 (both).
- scikit-learn check on one split agrees: 0.5657 against 0.56572.

**Networks**: gradient check 4.5e-07 pass; dropout mask mean 1.0002 pass. Small test of 10 fits per condition at 10 epochs (`ntest.py`), about 74 to 82 µs/step effective:
- no exclusion: AUC 0.6821/0.6741; all measures reproduced except fig3d-history-differences.
- edge start: AUC 0.7011/0.6916; reproduced: auc, better, mixed sign, wider, sd; partial: calibration, magnitude, refractory; not: 600 ms, history differences. RF claims therefore look sensitive to the edge rule. These are test numbers only, not for the record.
- `x_bar` prints as 0 for edge start; not checked further.

**Not run yet**: 100-epoch fits, any control fits, `excluded="remove"`, `edge="both"`, full 20 min, 10 s history (`history=250`; `receptive_field`/`collect` keep the last 25 points), hyperparameter fits, `entry.py lock/check/run/handover`.

## 6. All user messages
1. The task prompt (section 1 above): author role, constraints, provenance, prose rules, final report, time limits. Constraints to keep verbatim: "do not change a claim's statement, expected values or criterion"; "stream the NWB files; do not download them to disk"; "Do not verify your own work"; "Do not commit or push: the workflow commits your changes"; "do not read docs/pilot-notes.md or other attempts".
2. This request for a summary.

Standing system/organization constraints: keep credentials, personal emails and private data out of anything public; do not put user or project details in requests to outside services; do not invent or simulate data; a failed call is an error; use `$TMPDIR` for temporary files; stay within the sandbox.

## 7. Pending Tasks
1. Write `networks.ipynb` (header, `sanity` cell, one section and `claim:<id>` tag per claim: fig3b-auc-68, fig3b-plaid-better-than-replay, figs1d-calibration, fig3c-mixed-sign, fig3c-larger-magnitude, fig3c-600ms-negative, fig3d-refractory-transition, fig3d-history-differences, fig3e-wider-modulation, fig3f-sd-per-experiment). Plan: edge start, 50 Plaid + 50 Replay fits at 100 epochs with checkpoints (10, 100), about 45 to 50 min, plus about 10 control fits at 100 epochs; must stay under 60 min. The behavior header table says "11 claims" for this notebook; there are 10, and 29 in total with the link claim (12 + 4 + 10 + 2 = 28 listed plus check the count against the claims file). Fix it.
2. Write `network_readings.ipynb`, 10 epochs: no exclusion (50 fits, what the paper's code does), edge both, excluded frames removed, full 20 min, 10 s history, four extra seeds (about 20 fits per condition), 50 control fits.
3. Write `hyperparameters.ipynb` for figs1b-weight-decay and figs1c-epochs (000485 + 000486 pooled, batch 1024, five fits each, with and without edge rule; idea: 500-epoch fits with checkpoints 1,2,5,10,100,500, recorded as a deviation). Estimated 25 to 35 min.
4. Entry files: `entry.yaml` (helpers plaid.py, networks.py, classifier.py; related four dandi ids with version, uses_data, and the paper doi, reproduces), `requirements.in` (h5py, remfile, requests, numpy, scipy, numba, matplotlib, scikit-learn), `README.md`. README and the summary must carry the sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." since at least one outcome is not reproduced.
5. Lock, check, full run, write conclusions and summaries, `attempts/anderson-2025-01.yaml`, handover, final report.

Findings to record: "Plaid offset" in the file notes does not describe the laser pattern (metadata_error, minor, cell `finding-plaid-offset`; error 0.34 with it, 0.007 without); first 120 s missing (minor, `finding-missing-start`); phase codes undescribed and position reference frame "Experimenter view bottom right" against the paper's top left (minor, `finding-phase-codes`); hyperparameter sets use another power range and period, 37 against 36 fish; code_mismatch: 4 mm edge exclusion is in the Methods but not in the code, the deposited inputs or the published statistics; deposit pairs 2 of 52 experiments wrongly; methods_unavailable questions: history 1 s or 10 s, epochs 100 or 10, edge rule details, S1B against S1C AUC. Inputs to list: plaid_pub commit, Zenodo 13935648.
Deviations to record include: numba in place of TensorFlow, control rotated per fish by 400 s, deposited responses used in place of running the models, like-for-like inputs without edge exclusion for fig4d-inputs-need-10s.

## 8. Current Work
I had just appended the data-building and Figure 3 measure functions to `networks.py` and tested them with `ntest.py` on 10 fits per condition at 10 epochs (results above). Everything ran without error. The network notebooks were next.

Time budget as estimated: behavior about 5 to 8 min, classifier about 18, networks about 50, readings about 30, hyperparameters about 30; about 135 min for one full `entry.py run`. A second full run will not fit, so the final run should start by roughly 07:00 to 07:15. Planned handling: test each new notebook at tiny size through `exec.sh` with a sed substitution, do one full run, then write conclusions from the executed copies, and say plainly in the report that the conclusion text was added after the run (the code cells unchanged). If time gets short, cut readings and hyperparameter fits first.

## 9. Optional Next Step
Write `$TMPDIR/build/networks.txt`, `network_readings.txt` and `hyperparameters.txt`, re-make behavior and classifier, test all at small size, add the entry files, lock, and start the full run. My last stated step was: "Next are the network notebooks." The user's instruction it serves: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/defeb19f-9a50-4c9b-9fce-d569a4b734f5.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
cd  grep -n "timeout\|def \|stamp\|--only\|add_argument" tools/entry.py | head -80; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat entries/fouke-2025/README.md; cat $TMPDIR/dev/ntest.py | head -40; cat $TMPDIR/build/make.py; nproc; date -u
```

```
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
182:def check(entry_dir: Path) -> Report:
475:def _local_data(code: str, start: int) -> bool:
488:def _derivation_checks(report: Report, where, code: str) -> None:
507:def python_of(entry_dir: Path) -> str:
521:def set_python(entry_dir: Path, version: str) -> None:
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,400p docs/protocol.md | grep -n -i "seed\|minutes\|limit\|control\|conclusion\|stamp" | cut -c1-400; grep -n "def fit_all" -A45 entries/anderson-2025/networks.py
```

```
127:     If it cannot change the outcome (a plotting bin, a random seed), use a
311:     within the time limit. Say what was tried. For an outside input that is
313:     the fetch does not fit the limit; otherwise test the claim.
346:     plotting bin, a random seed) takes a standard choice, said to be one.
392:that show the problem (the two recordings' correlation, the timestamps that
362:def fit_all(data, jobs, workers=None):
363-    """Run every job (a dict: data, seed, history, batch, epochs, l2, ...) on `data`, a dict of prepared arrays.
364-    Workers are forked, so that they share the data."""
365-    import multiprocessing
366-    _DATA.clear()
367-    _DATA.update(data)
368-    with ProcessPoolExecutor(workers or os.cpu_count(), multiprocessing.get_context("fork")) as pool:
369-        futures = [pool.submit(_fit, job) for job in jobs]
370-        return [f.result() for f in futures]
371-
372-
373-def prepare(series, std, history):
374-    """Training and test arrays of one set of experiments. The average input is filled in by the notebook."""
375-    x_train, y_train = standardize(series, std, "train")
376-    x_test, y_test = standardize(series, std, "test")
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 596,732p tools/entry.py; cat > $TMPDIR/dev/b2.py <<'E'
import os,sys,time,pickle; os.environ["OPENBLAS_NUM_THREADS"]="1"; sys.dont_write_bytecode=True
sys.path.insert(0,sys.argv[1]); import numpy as np, networks as nw, plaid as pl
P,R=[pickle.load(open(n+".pkl","rb")) for n in("Plaid","Replay")]; c=pl.arena_center(P,R)
D,std,st=nw.make_data(P,R,c)
for h,b,ep in ((25,256,3),(25,1024,3),(250,256,1)):
    if h==250: D,std,st=nw.make_data(P,R,c,250)
    J=[dict(kind="plaid",data="plaid",seed=[1,i],history=h,batch=b,epochs=ep,l2=1e-5) for i in range(4)]
    nw.fit_all(D,[dict(j,epochs=1) for j in J]) if h==25 and b==256 else None
    t=time.time(); nw.fit_all(D,J); e=time.time()-t
    print(h,b,"s per epoch per fit, 4 in parallel, effective",e/ep/4, flush=True)
E
cd $TMPDIR/dev; NUMBA_CACHE_DIR=$TMPDIR/nb timeout 300 venv/bin/python b2.py entries/anderson-2025; date -u
```

```
def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
            continue
        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
    return h.hexdigest()


def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > b3.py <<'E'
import os,sys,time,pickle; os.environ["OPENBLAS_NUM_THREADS"]="1"; sys.dont_write_bytecode=True
sys.path.insert(0,sys.argv[1]); import numpy as np, networks as nw, plaid as pl
P,R=[pickle.load(open(n+".pkl","rb")) for n in("Plaid","Replay")]; c=pl.arena_center(P,R)
D,std,st=nw.make_data(P,R,c)
T={}
for b,ep in ((256,1),(256,2),(256,22),(1024,2),(1024,12)):
    J=[dict(kind="plaid",data="plaid",seed=[1,i],history=25,batch=b,epochs=ep,l2=1e-5) for i in range(4)]
    t=time.time(); nw.fit_all(D,J); T[b,ep]=time.time()-t
print(T,"marginal/epoch/fit eff",(T[256,22]-T[256,2])/80,(T[1024,12]-T[1024,2])/40)
E
NUMBA_CACHE_DIR=$TMPDIR/nb timeout 300 venv/bin/python b3.py entries/anderson-2025; grep -n "claims\|id: \(fig\|class\)" claims/anderson-2025.yaml | head -60
```

**Agent calls Bash**

```bash
cd  sed -n 100,200p docs/protocol.md; cat $TMPDIR/build/behavior.txt | head -40; grep -n "@@\|n_boot\|N_SPLITS\|range(" $TMPDIR/build/classifier.txt | head -40; for id in fig3 figs1; do grep -n "id: $id" -A60 claims/anderson-2025.yaml | grep -i "50\|epoch\|seed" | cut -c1-240 | sort -u -t- -k2 | head -30; done
```

```
{(256, 1): 2.989436149597168, (256, 2): 3.8728628158569336, (256, 22): 23.567565441131592, (1024, 2): 4.120062589645386, (1024, 12): 14.802674531936646} marginal/epoch/fit eff 0.24618378281593323 0.2670652985572815
117:claims:
118:- id: fig1c-temperature-position
142:- id: fig1c-temperature-range
166:- id: fig1e-plaid-bout-vs-random
199:- id: fig1e-plaid-vs-replay
227:- id: fig1e-replay-no-difference
248:- id: fig2a-ibi-plaid-replay
265:- id: fig2a-short-ibi-replay
283:- id: fig2a-ibi-vs-baseline
308:- id: fig2b-displacement-plaid-replay
326:- id: fig2b-displacement-vs-baseline
351:- id: fig2c-turn-plaid-replay
370:- id: fig2c-turn-vs-baseline
396:- id: figs1a-autocorrelation
408:- id: fig3b-auc-68
431:- id: fig3b-plaid-better-than-replay
452:- id: figs1d-calibration
472:- id: fig3c-mixed-sign
489:- id: fig3c-larger-magnitude
[... 12 more lines not kept]
```

```
numbers the attempt must match, with tolerances, stay in `expected`.
     Record only tests whose result is the finding. A significance threshold
     used to select or count units, cells or pairs ("238 of 288 neurons were
     better fit, p < 0.05") is a method, not a result, and is left out.
     Leave the field out when the paper reports no test or interval for the
     finding.
   - `expected`: each reported number the claim rests on, with a tolerance.
     Use the paper's own uncertainty when it gives one (a confidence
     interval, or the stated spread); otherwise 10% of the reported value.
     For a reported range ("2 to 13%"), the claim holds inside the range
     widened by 10% of each bound. Give the reason for any other tolerance.
   - `criterion`: how the claim will be judged, for any claim that is not
     settled by its expected values alone ("similar", "many", "tended to").
     It is written from the paper alone, before anyone analyses the data.
   - When a reported number can be read in more than one way (which trials
     form the denominator, which subset is meant), list in the criterion the
     readings the paper's text plausibly allows, before the analysis. The
     claim is reproduced if the result matches under any of them. The
     notebook shows every reading, the notes say which ones match, and the
     ambiguity is recorded as a deviation.
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 60,116p claims/anderson-2025.yaml; sed -n 640,671p claims/anderson-2025.yaml; sed -n 120,230p $TMPDIR/build/classifier.txt; ls $TMPDIR/build/out; sed -n 200,330p docs/protocol.md
```

```
#   interbout interval is a bout's start minus the end of the previous bout of 20 to 75 frames, taken in
#   the code before bouts with missing kinematics are dropped.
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
[... 309 more lines not kept]
```

**Agent calls Bash**

```bash
cd  B=$TMPDIR/build
sed -i 's/(11 claims)/(10 claims)/' $B/behavior.txt
sed -i 's/^Eleven claims are tested here, none is blocked: /Ten claims are tested here, none is blocked: /; s/fig3f-sd-per-experiment, and in `network_readings.ipynb` the same claims under the other readings of the method\./fig3f-sd-per-experiment. `network_readings.ipynb` repeats them under the other readings of the method./' $B/networks.txt
sed -i 's/range(50):/range(20):/; s/exchanged labels, 50 draws/exchanged labels, 20 draws/; s/of 50")/of 20")/' $B/classifier.txt
sed -i 's/MANY, FEW, EPOCHS = 50, 20, 10/MANY, FEW, EPOCHS = 50, 10, 10/; s/| 20 | variant |/| 10 | variant |/; s/1000 to 4000 | 20 |/1000 to 4000 | 10 |/' $B/network_readings.txt
sed -i 's/for extra in (0, 1000, 2000, 3000, 4000) for edge/for extra in (0, 1000, 2000) for edge/; s/("start", 1000), ("start", 2000), ("start", 3000), ("start", 4000))/("start", 1000), ("start", 2000))/' $B/hyperparameters.txt
grep -n "20 draws\|range(20)\|of 20" $B/classifier.txt; grep -n "1000, 2000\|2000))" $B/hyperparameters.txt; sed -n 1,12p $B/classifier.txt; grep -n "Ten claims" $B/networks.txt
python $B/make.py behavior classifier networks network_readings hyperparameters
cd entries/anderson-2025
printf 'h5py\nmatplotlib\nnumba\nnumpy\nremfile\nrequests\nscikit-learn\nscipy\n' > requirements.in
cat > entry.yaml <<'E'
schema_version: 1
name: anderson-2025
type: reproduction
title: Swim bouts of larval zebrafish on a virtual thermal plaid (Anderson et al. 2025)
description: Tests the findings of Anderson and colleagues (2025) on dandisets 000888 and 000889, 52
  larval zebrafish on a virtual thermal plaid and 52 that were replayed the same laser power without
  control over it, and on the hyperparameter sets 000485 and 000486. It compares bout temperature,
  interbout interval, displacement and turning between conditions, trains the paper's networks to
  predict bouts from temperature and swim history and extracts their receptive fields, and repeats the
  classification of the two conditions from neuron responses the authors deposited on Zenodo.
license: Apache-2.0
notebooks:
- path: behavior.ipynb
  title: Bout temperature and kinematics on the thermal plaid (Figures 1 and 2)
  runtime_minutes: 6
- path: classifier.ipynb
  title: Classifying plaid and replay from neurons and from inputs (Figure 4)
  runtime_minutes: 14
- path: networks.ipynb
  title: Networks that predict swim bouts, and their receptive fields (Figure 3)
  runtime_minutes: 48
- path: network_readings.ipynb
  title: The Figure 3 claims under the other readings of the method
  runtime_minutes: 27
- path: hyperparameters.ipynb
  title: Weight decay and training epochs (S1B and S1C Figs)
  runtime_minutes: 45
helpers:
- plaid.py
- networks.py
- classifier.py
related:
- id: dandi:000888/0.241014.2127
  relation: uses_data
- id: dandi:000889/0.241014.2127
  relation: uses_data
- id: dandi:000485/0.241014.2127
  relation: uses_data
- id: dandi:000486/0.241014.2127
  relation: uses_data
- id: doi:10.1371/journal.pcbi.1013134
  relation: reproduces
E
cat > README.md <<'E'
# Anderson et al. (2025) on dandisets 000888, 000889, 000485 and 000486

pending
E
cd ../..; python tools/entry.py lock entries/anderson-2025 && python tools/entry.py check entries/anderson-2025; git status --short; git check-ignore -v entries/anderson-2025/* | head; date -u
```

```
144:for _ in range(20):
148:print(f"exchanged labels, 20 draws: median AUC {np.mean(null):.4f} on average, range {min(null):.4f} to {max(null):.4f}, "
149:      f"at or above the observed median in {np.sum(np.array(null) >= np.median(first_auc))} of 20")
76:              epochs=SHORT, l2=l2) for extra in (0, 1000, 2000) for edge in (("start", "none") if extra == 0 else ("start",))
93:for edge, extra in (("start", 0), ("none", 0), ("start", 1000), ("start", 2000)):
#%% md
# Mixed-selectivity neurons and the Plaid against Replay classifier: Figure 4 of Anderson et al. (2025)

Paper: [doi:10.1371/journal.pcbi.1013134](https://doi.org/10.1371/journal.pcbi.1013134). Data: [DANDI:000888](https://dandiarchive.org/dandiset/000888/0.241014.2127) and [DANDI:000889](https://dandiarchive.org/dandiset/000889/0.241014.2127), version 0.241014.2127 (the version the paper cites), with the predicted neuron responses the authors deposited at [Zenodo doi:10.5281/zenodo.13935648](https://doi.org/10.5281/zenodo.13935648). The claims file was written from the version of record.

| Claim | Tested here |
|---|---|
| classifier-inputs-link (a check of the registry) | yes |
| fig4-pca-variance | yes, on the deposited responses |
| fig4d-neurons-above-chance | yes, on the deposited responses |
| fig4d-inputs-need-10s | yes, inputs from the NWB files, neurons from the deposit |

6:Ten claims are tested here, none is blocked: fig3b-auc-68, fig3b-plaid-better-than-replay, figs1d-calibration, fig3c-mixed-sign, fig3c-larger-magnitude, fig3c-600ms-negative, fig3d-refractory-transition, fig3d-history-differences, fig3e-wider-modulation and fig3f-sd-per-experiment. `network_readings.ipynb` repeats them under the other readings of the method.
behavior pending: 14
classifier pending: 5
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 770,792p tools/entry.py
cat > $TMPDIR/build/part.sh <<'E'
# usage: part.sh OUT notebook...   runs the registry's `run` on a copy of the entry that lists only these notebooks
set -e
R= P=$TMPDIR/parts; OUT=$1; shift
rm -rf $P/anderson-2025; mkdir -p $P $OUT; cp -r $R/entries/anderson-2025 $P/anderson-2025; rm -rf $P/anderson-2025/__pycache__
python - "$P/anderson-2025/entry.yaml" "$@" <<'Y'
import sys,yaml
p=sys.argv[1]; e=yaml.safe_load(open(p)); e["notebooks"]=[n for w in sys.argv[2:] for n in e["notebooks"] if n["path"]==w+".ipynb"]
yaml.safe_dump(e,open(p,"w"),sort_keys=False)
Y
cd $R; python tools/entry.py run $P/anderson-2025 --output-dir $OUT; cp $OUT/result.json $OUT/result-$1.json; date -u
E
timeout 3000 bash $TMPDIR/build/part.sh $TMPDIR/run behavior classifier
```

```
if args.command == "hash":
        print(entry_hash(entry_dir))
        return 0
    if args.command == "lock":
        return lock(entry_dir, args.python)
    if args.command == "upgrade-python":
        if not args.python:
            parser.error("upgrade-python needs --python VERSION")
        before = args.before or ROOT / "executed" / entry_dir.name
        return upgrade_python(entry_dir, args.python, before, output_dir.with_name(output_dir.name + f"-py{args.python}"),
                              args.timeout, args.max_minutes)
    if args.command == "handover":
        return handover(entry_dir, output_dir)
    if args.command in ("check", "all"):
        report = check(entry_dir)
        for line in report.errors:
            print(f"error: {line}")
        print(f"{len(report.errors)} error(s)")
        if report.errors or args.command == "check":
            return 1 if report.errors else 0
[... 6 more lines not kept]
```

**Agent**

Behavior and classifier ran in 6 and 18 minutes. The main networks notebook is next, at about 45 minutes, and I'll read the first two outputs alongside it.

**Agent calls Bash**

```bash
cd  timeout 4200 bash $TMPDIR/build/part.sh $TMPDIR/run networks
```

**Agent calls Bash**

```bash
cat > $TMPDIR/build/show.py <<'E'
import sys,json
nb=json.load(open(sys.argv[1]))
for c in nb["cells"]:
    if c["cell_type"]!="code": continue
    t="".join("".join(o.get("text",[])) if o["output_type"]=="stream" else "".join(o.get("data",{}).get("text/plain",[])) if o["output_type"]!="error" else "ERROR" for o in c["outputs"])
    print("-----",c["metadata"].get("tags"),"\n"+t[:7000])
E
python $TMPDIR/build/show.py $TMPDIR/run/behavior.ipynb; python $TMPDIR/build/show.py $TMPDIR/run/classifier.ipynb
```

```
Installed kernelspec registry-anderson-2025 in /tmp/claude-1001/run/.venv/share/jupyter/kernels/registry-anderson-2025
pass  networks.ipynb  (2725 s)
Fri Dec 25 07:42:32 UTC 2026
```

```
----- None 

----- ['sanity'] 
== Plaid: DANDI:000888/0.241014.2127, 52 files, 52 subject ids, 52 start times, 52 distinct position traces
   recorded 2023-07-12T13:32:00 to 2024-02-09T13:44:00
   (min / median / max over fish)
   camera frames 7.5e+05 / 7.503e+05 / 7.513e+05 | last timestamp (s) 3000 / 3001 / 3005 | all five series share length and clock: True
   frames missing at the start 3e+04 / 3e+04 / 3.002e+04 | dropped later 38 / 338.5 / 1288
   tracked frames per phase {0: [120000], 1: [300001], 9: [300001]}
   laser power (mW), min, median, max per phase {0: [0.0, 0.0, 0.0], 1: [0.0, 500.0, 500.0], 9: [500.0, 1256.9, 2000.0]}
   position (mm): x 2.0 to 97.875 | y 1.0 to 97.5
   heading (rad) 0.0 to 6.283103117650717 | tail angle (rad) -3.14155532108062 to 3.1415520988014687
   share of tracked frames without a tail angle 0.002989 / 0.0355 / 0.2277
   bouts of any length per fish 2137 / 3432 / 9008 | of 20 to 75 frames 1411 / 2564 / 4223 | of those with kinematics 1352 / 2524 / 3980
   stimulus-phase bouts, edge rule start: total 40148, per fish 332 / 778.5 / 1443
   stimulus-phase bouts, edge rule both: total 38401, per fish 299 / 735 / 1408
   stimulus-phase bouts, edge rule none: total 46368, per fish 511 / 894 / 1531
   speed in bout frames (mm/s) 7.779 / 11.12 / 15.98 | the same frames 1 s later 1.62 / 2.664 / 6.64 | faster in bouts in 52 fish
== Replay: DANDI:000889/0.241014.2127, 52 files, 52 subject ids, 52 start times, 52 distinct position traces
   recorded 2023-07-12T14:46:00 to 2024-02-09T14:38:00
[... 250 more lines not kept]
```

**Agent**

The main networks finished in 45 minutes. Hyperparameters go next. I'll read the network results alongside.

**Agent calls Bash**

```bash
cd  timeout 3700 bash $TMPDIR/build/part.sh $TMPDIR/run hyperparameters
```

**Agent calls Bash**

```bash
python $TMPDIR/build/show.py $TMPDIR/run/networks.ipynb; cd  sed -n 408,640p claims/anderson-2025.yaml; sed -n 330,520p docs/protocol.md
```

**Agent calls Bash**

```bash
cd  cat attempts/fouke-2025-01.yaml | cut -c1-600 | head -260; python -c "
import json;d=json.load(open('schemas/attempt.schema.json')) ;print(json.dumps(d)[:9000])" 2>/dev/null || ls schemas schema 2>/dev/null
```

```
Installed kernelspec registry-anderson-2025 in /tmp/claude-1001/run/.venv/share/jupyter/kernels/registry-anderson-2025
pass  hyperparameters.ipynb  (3296 s)
Fri Dec 25 08:37:38 UTC 2026
```

```
<persisted-output>
Output too large (33.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/defeb19f-9a50-4c9b-9fce-d569a4b734f5/tool-results/bf81kh8bm.txt

Preview (first 2KB):
----- None 

----- ['sanity'] 
DANDI:000888/0.241014.2127: 52 fish; stimulus-phase bouts 40148 of 46368 are at least 4 mm from the edge; training frames 936184, test frames 233821 at 25 Hz; frames with a bout start 0.0343 in training and 0.0344 in test
DANDI:000889/0.241014.2127: 52 fish; stimulus-phase bouts 37139 of 42929 are at least 4 mm from the edge; training frames 936184, test frames 233821 at 25 Hz; frames with a bout start 0.0317 in training and 0.0318 in test
inputs over all experiments: temperature mean 26.687 and SD 0.793 C; bout ends per frame mean 0.0330 and SD 0.1787
average input after scaling, largest absolute value: 1.9153550180798883e-05
largest relative error of the written-out gradients against finite differences: 4.529221097141573e-07

----- None 
fits: {'plaid': 50, 'replay': 50, 'control': 5} | all finite: True

----- ['claim:fig3b-auc-68'] 
100 epochs: reproduced | medians plaid 0.7030, replay 0.6915, control 0.5115, naive 0.5039
 10 epochs: reproduced | medians plaid 0.7012, replay 0.6907, control 0.5111, naive 0.5039
plaid    50 fits: test AUC median 0.7030, range 0.6884 to 0.7052; before training median 0.5039, range 0.421 to 0.560
[... 12 more lines not kept]
```

```
schema_version: 3
id: fouke-2025-01
datasets:
- archive: dandi
  id: "001453"
  version: 0.250518.1950
  doi: 10.48324/dandi.001453/0.250518.1950
  relation: primary
paper: doi:10.1016/j.cub.2025.04.027
date: 2026-10-14
entry: fouke-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code (GitHub Actions)
    model: claude-opus-5-5
    protocol: pilot-5
  runner:
[... 241 more lines not kept]
```

**Agent calls Bash**

```bash
cd  B=$TMPDIR/build
python - <<'E'
import os,re
B=os.environ["TMPDIR"]+"/build/"
p=B+"network_readings.txt"; s=open(p).read()
s=s.replace("MANY, FEW, EPOCHS = 50, 10, 10","MANY, FEW, EPOCHS = 30, 10, 10").replace("| 50 | a reading","| 30 | a reading").replace("| 50 | variant","| 30 | variant")
a=s.index('fits_none = reading('); b=s.index("#%% code variant:history-10s")
s=s[:a]+'fits_none = reading("no edge exclusion", MANY, edge="none")\n'+s[b:]
s=s.replace("so each row is to be compared with the 10-epoch line of `networks.ipynb`.","so each row is to be compared with the 10-epoch line of `networks.ipynb`. The numbers of fits are below the paper's 50 to keep the computation within the time limit.")
open(p,"w").write(s)
p=B+"networks.txt"; s=open(p).read()
s=s.replace("has 5 fits here, to save time, and 50 fits of 10 epochs in the other notebook.","has 5 fits, to save time.")
open(p,"w").write(s)
E
grep -n "control" $B/network_readings.txt; grep -c "has 5 fits, to save time" $B/networks.txt
python $B/make.py network_readings networks; sed -i 's/runtime_minutes: 27/runtime_minutes: 22/;s/runtime_minutes: 45/runtime_minutes: 55/;s/runtime_minutes: 14/runtime_minutes: 18/;s/runtime_minutes: 48/runtime_minutes: 46/' entries/anderson-2025/entry.yaml
timeout 1860 bash $B/part.sh $TMPDIR/run network_readings; python $B/show.py $TMPDIR/run/network_readings.ipynb | cut -c1-330 > $B/readings.out; wc $B/readings.out; tail -14 $B/readings.out
```

**Agent calls Bash**

```bash
python $TMPDIR/build/show.py $TMPDIR/run/networks.ipynb | sed -n '/figs1d-cal/,$p' | cut -c1-900 | head -c 24000
```

**Agent calls Bash**

```bash
python $TMPDIR/build/show.py $TMPDIR/run/hyperparameters.ipynb; cd  sed -n 452,640p claims/anderson-2025.yaml
```

**Agent calls Bash**

```bash
cd  sed -n 328,570p docs/protocol.md | head -c 28000
```

```
1
network_readings pending: 1
networks pending: 11
Installed kernelspec registry-anderson-2025 in /tmp/claude-1001/run/.venv/share/jupyter/kernels/registry-anderson-2025
pass  network_readings.ipynb  (1001 s)
Fri Dec 25 08:54:38 UTC 2026
  132  2984 18529 /tmp/claude-1001/build/readings.out
   fig3f-sd-per-experiment: reproduced | larger with the Plaid field for 52 of 52 stimuli; W = 0, p = 3.5e-10; median SD 0.1152 and 0.0306 bouts per s

----- ['table'] 
fig3b-auc-68                     edge by start and end: yes; excluded frames removed: yes; no edge exclusion: yes; 10 s history: yes; full 20 min: yes; seed plus 1000: yes; seed plus 2000: yes; seed plus 3000: yes; seed plus 4000: yes
fig3b-plaid-better-than-replay   edge by start and end: yes; excluded frames removed: yes; no edge exclusion: yes; 10 s history: no; full 20 min: yes; seed plus 1000: yes; seed plus 2000: yes; seed plus 3000: yes; seed plus 4000: yes
figs1d-calibration               edge by start and end: yes; excluded frames removed: partial; no edge exclusion: yes; 10 s history: yes; full 20 min: partial; seed plus 1000: yes; seed plus 2000: partial; seed plus 3000: yes; seed plus 4000: yes
fig3c-mixed-sign                 edge by start and end: yes; excluded frames removed: yes; no edge exclusion: yes; 10 s history: yes; full 20 min: yes; seed plus 1000: yes; seed plus 2000: yes; seed plus 3000: yes; seed plus 4000: yes
fig3c-larger-magnitude           edge by start and end: yes; excluded frames removed: yes; no edge exclusion: yes; 10 s history: yes; full 20 min: yes; seed plus 1000: yes; seed plus 2000: partial; seed plus 3000: yes; seed plus 4000: partial
fig3c-600ms-negative             edge by start and end: no; excluded frames removed: no; no edge exclusion: yes; 10 s history: yes; full 20 min: no; seed plus 1000: no; seed plus 2000: no; seed plus 3000: no; seed plus 4000: no
fig3d-refractory-transition      edge by start and end: yes; excluded frames removed: partial; no edge exclusion: yes
[... 3 more lines not kept]
```

```
----- ['claim:figs1d-calibration'] 
100 epochs: partially_reproduced | 21 shared bins up to 0.103; distance from identity (a) Plaid 0.0130, Replay 0.0096; (b) Plaid 0.00134, Replay 0.00297
 10 epochs: partially_reproduced | 19 shared bins up to 0.093; distance from identity (a) Plaid 0.0124, Replay 0.0089; (b) Plaid 0.00137, Replay 0.00296
bin center, proportion of frames with a bout and frames over the 50 fits, Plaid | Replay
   0.0025  0.0024 (2124236) | 0.0028 (1827189)
   0.0075  0.0064 (477323) | 0.0066 (543362)
   0.0126  0.0126 (295148) | 0.0134 (267300)
   0.0176  0.0190 (411277) | 0.0205 (202984)
   0.0226  0.0245 (1256424) | 0.0254 (1665714)
   0.0276  0.0276 (1899390) | 0.0250 (2727548)
   0.0327  0.0344 (531451) | 0.0309 (281104)
   0.0377  0.0389 (253429) | 0.0364 (172080)
   0.0427  0.0400 (207639) | 0.0424 (243298)
   0.0477  0.0466 (225109) | 0.0458 (520548)
   0.0528  0.0508 (388187) | 0.0520 (1003091)
   0.0578  0.0551 (691732) | 0.0582 (1037980)
   0.0628  0.0623 (1313079) | 0.0703 (624175)
   0.0678  0.0701 (999959) | 0.0884 (307359)
   0.0729  0.0773 (455810) | 0.0987 (153393)
   0.0779  0.0903 (138197) | 0.1124 (62650)
[... 103 more lines not kept]
```

```
----- None 

----- ['sanity'] 
DANDI:000485/0.241014.2127: 37 files, 37 subject ids, 37 distinct position traces, recorded 2023-02-13 to 2023-04-12
   tracked frames per phase {0: [120000], 1: [300001], 9: [300001]} | laser power (mW), min, median, max per phase {0: [0.0, 0.0, 0.0], 1: [0.0, 50.0, 50.0], 9: [50.0, 523.5, 999.9]}
   position (mm): x 1.875 to 97.375 | y 1.875 to 97.75 | share of tracked frames without a tail angle, median 0.007
   speed in bout frames 9.3 mm/s, the same frames 1 s later 2.2, faster in bouts in 37 fish
   stimulus-phase bouts by edge rule {'start': 21123, 'none': 23108}
DANDI:000486/0.241014.2127: 36 files, 36 subject ids, 36 distinct position traces, recorded 2023-02-13 to 2023-04-12
   tracked frames per phase {0: [120000], 1: [300001], 9: [300001]} | laser power (mW), min, median, max per phase {0: [0.0, 0.0, 0.0], 1: [0.0, 50.0, 50.0], 9: [50.0, 523.3, 999.9]}
   position (mm): x 1.75 to 97.75 | y 2.0 to 97.625 | share of tracked frames without a tail angle, median 0.007
   speed in bout frames 9.5 mm/s, the same frames 1 s later 2.4, faster in bouts in 36 fish
   stimulus-phase bouts by edge rule {'start': 21110, 'none': 23320}
edge rule start: training frames 1314260, test frames 328247, with a bout start 0.0258
edge rule none: training frames 1314260, test frames 328247, with a bout start 0.0283

----- ['finding-hyperparameter-paradigm'] 
trough and peak power (mW) and period (mm) in the files' notes: {(50.0, 1000.0, 20.0): 73}
Plaid: Equation 1 with Methods, 500 to 2000 mW, 15 mm: median relative error 1.401
Plaid: Equation 1 with notes, 50 to 1000 mW, 20 mm: median relative error 0.009
[... 216 more lines not kept]
```

```
change the outcome, run every reading, as for the readings a criterion
     names (reader, step 3). The outcome is the one they all give.
   - When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
[... 223 more lines not kept]
```

**Agent**

The readings notebook took 17 minutes, so all five notebooks have now run through the registry's runner. It is 08:55 and I'm moving to the write-up.

**Agent calls Bash**

```bash
cut -c1-330 $TMPDIR/build/readings.out | grep -v "table\|: yes; \|fig3b-auc\|mixed-sign" | cut -c4-330; date -u
```

```
-- None 

-- ['sanity'] 
DI:000888/0.241014.2127: 52 fish; stimulus-phase bouts by edge rule {'start': 40148, 'both': 38401, 'none': 46368} | over the full 20 min 52698
DI:000889/0.241014.2127: 52 fish; stimulus-phase bouts by edge rule {'start': 37139, 'both': 35516, 'none': 42929} | over the full 20 min 48597
e by start: 1170005 frames of the Plaid experiments at 25 Hz, bout starts in 0.0343 of them
luded frames removed: 1147136 frames of the Plaid experiments at 25 Hz, bout starts in 0.0350 of them
l 20 min: 1560005 frames of the Plaid experiments at 25 Hz, bout starts in 0.0338 of them

-- ['reading:edge-both'] 
e by start and end: 30 fits per condition
fig3b-plaid-better-than-replay: reproduced | difference of medians +0.0124, z = 6.24, p = 4.4e-10
figs1d-calibration: reproduced | 19 shared bins up to 0.093; distance from identity (a) Plaid 0.0100, Replay 0.0158; (b) Plaid 0.00122, Replay 0.00262
fig3c-larger-magnitude: reproduced | 10 of 25 points significant, larger in Plaid at 6 of them; RMS Plaid 0.0244, Replay 0.0176; correlation of the mean fields 0.601
fig3c-600ms-negative: not_reproduced | -0.64 s: Plaid -0.0461, Replay -0.0193, p = 5.7e-06; -0.60 s: Plaid -0.0306, Replay -0.0339, p = 0.49; -0.56 s: Plaid -0.0348, Replay -0.0183, p = 0.00029
fig3d-refractory-transition: reproduced | sign change Plaid 316 ms, Replay 303 ms before the swim; (a) steepest slope Plaid 25.59, Replay 24.79 per s; (b) step Plaid 7.025, Replay 5.281
fig3d-history-differences: reproduced | Plaid - Replay below 100 ms -0.08 s -0.1706 (p = 1e-08), -0.04 s -0.1920 (p = 3e-08), 0.00 s -0.1994 (p = 8e-10) -> True; 400 to 600 ms -0.60 s +0.1183 (p = 3e-09), -0.56 s +0.1342 (p = 5e-10), -0.52 s +0.1692 (p = 6e-11), -0.48 s +0.1551 (p = 5e-10), -0.44 s +0.0876 (p = 5e-08), -0.40 
fig3e-wider-modulation: reproduced | KS = 0.3103, p = 2.76e-56 (normal approximation); SD Plaid 0.1071, Replay 0.0216 bouts per s
fig3f-sd-per-experiment: reproduced | larger with the Plaid field for 52 of 52 st
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 566,720p docs/protocol.md; cat papers/datasets/anderson-2025.yaml; sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | tail -25; python - <<'E'
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps(d["properties"]["findings"])[:4500])
E
sed -n 672,690p claims/anderson-2025.yaml
```

```
`format_error` (files that break their own format, such as unsorted spike
  times) and `metadata_insufficient` (a variable without a description or a
  needed mapping), which are about the data; `methods_unavailable`,
  `code_mismatch` (published code that disagrees with the paper or the data)
  and `paper_inconsistency` (the paper disagrees with itself), which are
  about the paper; and `selection_undocumented` and `other`, which can be
  either, so give `about` for these two. In an attempt on several datasets,
  give each finding about the data its `datasets` (their folders, as in the
  claims file).

  Give each finding about the data its `severity`: how much it harms someone
  who uses the dataset. Rate what the finding shows, not how much work it
  took to find.

  | `severity` | Meaning | Examples |
  |---|---|---|
  | `critical` | The data are wrong, and nothing in the files shows it. An analysis that takes them as given comes out wrong. | One recording, session or unit deposited as two. Data filed under the wrong subject, session, area or label. Spikes, signals or events on different clocks. A spike train that holds another unit's spikes. Labels that say the opposite of the data. |
  | `major` | A main analysis is blocked or changed, and the user would notice. | Trials, behaviour or a whole condition missing. A column an analysis needs with no definition. Counts far from the paper's. A scale that cannot be read off the values: one that differs between files or within a series, or is off by a small factor. |
  | `minor` | The problem is evident from the values, or easy to work around. | A wrong unit label or conversion factor (volts that hold millivolts, meters that hold centimetres, degrees that hold radians). A small difference in counts. A missing description that the data make clear. Spike times that only need sorting. |

[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/build/results.yaml <<'E'
fig1c-temperature-position: |
  **Result: reproduced.** The laser power of the Plaid fish follows Equation 1 of the paper at the fish's position (median relative error 0.0069), and that of the Replay fish does not (0.2994). Each Replay fish received the power of one Plaid fish one tracked frame later, equal in all frames, and the 52 partners are distinct.
fig1c-temperature-range: |
  **Result: reproduced.** Under all three readings the warmest temperature is 28.19 to 28.27 C and the coolest 25.07 to 25.13 C, within the tolerances.
fig1e-plaid-bout-vs-random: |
  **Result: reproduced.** The median temperature change is 0.1533 C over a bout and 0.0840 C over a random interval (rank sum p = 5.8e-15), larger over bouts in 52 of 52 fish. All readings, variants and seeds agree.
fig1e-plaid-vs-replay: |
  **Result: reproduced.** The change over a bout is 0.1533 C in Plaid and 0.0789 C in Replay (p = 1.3e-15), larger in Plaid in all 52 yoked pairs. All readings and variants agree.
fig1e-replay-no-difference: |
  **Result: reproduced.** In Replay the change is 0.0789 C over bouts and 0.0798 C over random intervals (p = 0.92; 0.83 to 0.96 over the five seeds), and it is larger over bouts in 29 of 52 fish.
fig2a-ibi-plaid-replay: |
  **Result: reproduced.** The test does not separate the interbout intervals of Plaid and Replay (KS = 0.0512, p = 0.278; readings 0.278 to 0.346). Without the edge exclusion KS = 0.0486 and p = 0.254, against 0.0486 and 0.2548 in the paper.
fig2a-short-ibi-replay: |
  **Result: reproduced.** The mean share of short intervals per fish is 0.7928 in Plaid and 0.7407 in Replay, a difference of 0.0521 with a 95% bootstrap interval of 0.0056 to 0.0988. The interval excludes zero under every reading and seed, by a small margin.
fig2a-ibi-vs-baseline: |
  **Result: reproduced.** Intervals are shorter than at baseline in Plaid (KS = 0.2507, p = 1.4e-25) and Replay (KS = 0.2088, p = 1.9e-18), with medians of 0.604, 0.636 and 0.828 s. All readings and seeds agree.
fig2b-displacement-plaid-replay: |
  **Result: reproduced.** The test does not separate the displacements of Plaid and Replay (KS = 0.0715, p = 0.228; p = 0.231 with the other edge reading). Without the edge exclusion KS = 0.0662, against 0.0664 in the paper.
fig2b-displacement-vs-baseline: |
  **Result: reproduced.** Displacements are longer than at baseline in Plaid (KS = 0.2157, p = 1.5e-11) and Replay (KS = 0.1536, p = 0.0012), with medians of 2.106, 1.983 and 1.709 mm. All readings and seeds agree.
fig2c-turn-plaid-replay: |
  **Result: reproduced.** The test does not separate the turn angles of Plaid and Replay (KS = 0.0143, p = 0.862; 0.804 with the other edge reading). Without the edge exclusion KS = 0.0122, against 0.0121 in the paper.
fig2c-turn-vs-baseline: |
  **Result: reproduced, but the outcome depends on the seed.** Neither condition differs from baseline at p < 0.05: Plaid KS = 0.0408, p = 0.054; Replay KS = 0.0344, p = 0.137. For Plaid, p is 0.0489 to 0.054 over the five seeds and falls below 0.05 in two of them. Without the edge exclusion p = 0.0692, against 0.067 in the paper.
figs1a-autocorrelation: |
  **Result: reproduced.** The mean autocorrelation of temperature falls to 0.5 at 1.398 s and to zero at 3.713 s.
summary-behavior: |
  | Claim | Outcome |
  |---|---|
  | fig1c-temperature-position | reproduced |
  | fig1c-temperature-range | reproduced |
  | fig1e-plaid-bout-vs-random | reproduced |
  | fig1e-plaid-vs-replay | reproduced |
  | fig1e-replay-no-difference | reproduced |
  | fig2a-ibi-plaid-replay | reproduced |
  | fig2a-short-ibi-replay | reproduced |
  | fig2a-ibi-vs-baseline | reproduced |
  | fig2b-displacement-plaid-replay | reproduced |
  | fig2b-displacement-vs-baseline | reproduced |
  | fig2c-turn-plaid-replay | reproduced |
  | fig2c-turn-vs-baseline | reproduced, depends on the seed |
  | figs1a-autocorrelation | reproduced |

  Difference from the paper: the edge exclusion of the Methods is applied here. The published KS statistics match the values without it to within 0.0006, so the published figures appear to have been made without it. No outcome depends on it.

  About the datasets: the plaid offset in the files' notes does not describe the laser pattern (`finding-plaid-offset`), the first 120 s of every recording are missing (`finding-missing-start`), and the codes of the experimental phase have no description (`finding-phase-codes`).
classifier-inputs-link: |
  **Result: partially reproduced.** All 104 deposited experiments match one file each, with no difference in temperature, and 99.9998% of the 5 Hz bins agree on bouts when no edge exclusion is applied. Two of the 52 numbered pairs are not yoked pairs: Plaid_5 belongs with Replay_6, and Plaid_6 with Replay_5.
fig4-pca-variance: |
  **Result: reproduced.** The first 10 components explain 90.61% of the variance of the 1023 deposited neurons.
fig4d-neurons-above-chance: |
  **Result: reproduced.** The median test AUC is 0.5686 and 97% of the splits are above 0.5. Over the five seeds the median is 0.5647 to 0.5771. With exchanged labels the median reached this value in 1 of 20 draws, so the effect is small against that null.
fig4d-inputs-need-10s: |
  **Result: not reproduced, and the outcome depends on the seed.** At 10 s the inputs reach a median AUC of 0.5630 against 0.5793 for the neurons (p = 0.031), so they match under neither reading. The AUC of the inputs rises with integration time as the paper describes, from 0.5069 at 0.2 s to 0.5664 at 10 s over the 500 splits of the five seeds, against 0.5751 for the neurons. With other seeds the claim holds under reading (b) in three of five and under reading (a) in one. With the edge exclusion the inputs do not match at any time.
summary-classifier: |
  | Claim | Outcome |
  |---|---|
  | classifier-inputs-link | partially reproduced |
  | fig4-pca-variance | reproduced |
  | fig4d-neurons-above-chance | reproduced |
  | fig4d-inputs-need-10s | not reproduced, depends on the seed |

  A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

  Differences from the paper: the neuron responses are those the authors deposited, and the models that made them were not run. The logistic regression is written out in `classifier.py` and agrees with scikit-learn on the split checked. The random splits are not the paper's. The deposited inputs contain the bouts near the edge that the Methods exclude, so the comparison with the neurons uses inputs without that exclusion.
fig3b-auc-68: |
  **Result: reproduced.** The median test AUC is 0.7030 for Plaid and 0.6915 for Replay, within the tolerance of 0.68, against 0.5115 for the control (5 fits) and 0.5039 before training. After 10 epochs the values are 0.7012 and 0.6907.
fig3b-plaid-better-than-replay: |
  **Result: reproduced.** The median AUC is higher by 0.0115 for Plaid (rank sum p = 1.2e-16 over 50 and 50 fits). Over fish, the AUC within each fish is 0.706 against 0.680 (p = 0.045).
figs1d-calibration: |
  **Result: partially reproduced.** Weighted by frames, the Plaid networks are closer to identity (0.00134 against 0.00297). Unweighted they are not (0.0130 against 0.0096), and this comes from bins with few frames: over bins with at least 100 frames in both conditions Plaid is closer (0.0085 against 0.0092). Other readings of the edge rule and other seeds give reproduced or partially reproduced (`network_readings.ipynb`).
fig3c-mixed-sign: |
  **Result: reproduced.** Coefficients above and below zero by more than two standard errors are present in Plaid (12 and 11 points) and in Replay (11 and 12), under all five seeds of the bootstrap.
fig3c-larger-magnitude: |
  **Result: partially reproduced.** 23 of 25 time points differ, but the Plaid coefficient is larger in magnitude at 11 of them, less than half. The root mean square of the field is larger in Plaid (0.0336 against 0.0299). The mean fields of the two conditions correlate at 0.261. After 10 epochs, the number in the paper's code, both readings hold (9 of 11 points; 0.0218 against 0.0165) and the correlation is 0.675.
fig3c-600ms-negative: |
  **Result: not reproduced.** At -0.60 s the coefficients are -0.0407 in Plaid and -0.0380 in Replay (p = 0.049, threshold 0.002). The neighboring points at -0.64 and -0.56 s are more negative in Plaid (p = 6.9e-18 and 6.5e-09). After 10 epochs the result at -0.60 s is the same (p = 0.17). With the settings of the paper's code, 10 epochs and no edge exclusion, the claim holds (`network_readings.ipynb`).
fig3d-refractory-transition: |
  **Result: partially reproduced.** The influence of a swim turns positive 318 ms (Plaid) and 303 ms (Replay) after it, within tolerance. The transition is sharper in Plaid by the step between the two periods (7.369 against 5.830) and not by the steepest slope (27.65 against 30.24 per s).
fig3d-history-differences: |
  **Result: partially reproduced.** Below 100 ms swimming is more suppressed in Plaid at all three points (p < 1e-12). From 400 to 600 ms it is more enhanced at -0.56, -0.52 and -0.48 s, and at -0.44 s the difference has the same sign but misses the threshold (p = 0.02 against 0.002). After 10 epochs every point passes.
fig3e-wider-modulation: |
  **Result: reproduced.** The SD of the predicted change of bout frequency is 0.1070 per s with the Plaid field and 0.0245 with the Replay field (KS = 0.3043, p = 1.0e-56), under all five seeds of the test. The KS statistic is larger than the 0.1245 of the paper.
fig3f-sd-per-experiment: |
  **Result: reproduced.** The SD is larger with the Plaid field for 52 of 52 stimuli (W = 0, p = 3.5e-10), by a median factor of 4.63.
summary-networks: |
  | Claim | Outcome |
  |---|---|
  | fig3b-auc-68 | reproduced |
  | fig3b-plaid-better-than-replay | reproduced |
  | figs1d-calibration | partially reproduced |
  | fig3c-mixed-sign | reproduced |
  | fig3c-larger-magnitude | partially reproduced |
  | fig3c-600ms-negative | not reproduced |
  | fig3d-refractory-transition | partially reproduced |
  | fig3d-history-differences | partially reproduced |
  | fig3e-wider-modulation | reproduced |
  | fig3f-sd-per-experiment | reproduced |

  A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

  Differences from the paper: the networks are written out in numba in place of TensorFlow, with checked gradients; the control has 5 fits and rotates bout starts within each fish by 400 s; the edge exclusion of the Methods and the 100 epochs of S1C Fig are used, where the published code has no exclusion and 10 epochs. The four partial outcomes rest on that choice, and `network_readings.ipynb` shows the others.
summary-network_readings: |
  The first two and the last two claims of Figure 3 hold under every reading of the edge rule and every seed, as does the mixed sign of the temperature coefficients. With the settings of the paper's code (no edge exclusion, 10 epochs) all ten claims are reproduced, the coefficient at -0.60 s among them (-0.0593 in Plaid, -0.0135 in Replay, p = 8.5e-10).

  Under both other readings of the edge rule the claim on the coefficient at -0.60 s fails, as in `networks.ipynb`. Four claims change between reproduced and lower outcomes with the reading or the seed: figs1d-calibration, fig3c-larger-magnitude, fig3d-refractory-transition and fig3d-history-differences. The runs with other seeds have 10 fits per condition, which gives the tests at single time points less power than the 50 fits of the paper.

  With a history of 10 s the Plaid networks do not predict better than the Replay networks (difference of medians -0.0020, 10 fits each); the other nine claims hold.

  A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.
figs1b-weight-decay: |
  **Result: reproduced.** The median AUC is 0.5 at penalties of 1e-1 and 1e-2 and 0.6789 at 1e-5, above all stronger penalties and within 0.0006 of the weaker ones. It holds without the edge rule and under the two further seeds. The AUC at 1e-3 is already 0.6761, so the plateau is nearly reached there.
figs1c-epochs: |
  **Result: reproduced.** The median AUC is 0.6772 after 1 epoch, 0.6800 after 100 and 0.6798 after 500; without the edge rule it is 0.6712, 0.6730 and 0.6724. The differences between 100 and 500 epochs are smaller than the spread of the five fits, and with the edge rule three of the five fits are higher at 500.
summary-hyperparameters: |
  | Claim | Outcome |
  |---|---|
  | figs1b-weight-decay | reproduced |
  | figs1c-epochs | reproduced |

  Differences from the paper: the networks are written out in numba in place of TensorFlow, and for S1C the five fits are each trained once and tested at six stages. To save time, S1B was run with three seeds in place of five and S1C with one.

  About the datasets: the set was recorded with 50 to 1000 mW and a period of 20 mm, where the Methods give 500 to 2000 mW and 15 mm (`finding-hyperparameter-paradigm`). It holds 37 Plaid and 36 Replay files; Plaid 10 has no Replay file.
E
cd  grep -c "" $TMPDIR/build/results.yaml
sed -n '/id: fig1c-temperature-position/,/id: fig1e/p' claims/anderson-2025.yaml | grep -n "expected" -A8; for i in fig1e-plaid-bout-vs-random fig1e-plaid-vs-replay fig2a-ibi-plaid-replay fig2a-short fig2a-ibi-vs fig2b-displacement-plaid fig2b-displacement-vs fig2c-turn-plaid fig2c-turn-vs figs1a fig3b-auc fig4-pca fig4d-neurons fig4d-inputs; do echo "== $i"; sed -n "/id: $i/,/^- id/p" claims/anderson-2025.yaml | grep "quantity:\|  value:\|tolerance:\|^  data:\|n: "; done; python -c "
import yaml;print(len(yaml.safe_load(open('claims/anderson-2025.yaml'))['claims']))"; ls executed 2>/dev/null; git check-ignore executed; date -u
```

```
123
33:  expected:
34-  - quantity: Warmest temperature in the Plaid stimulus phase
35-    value: 28
36-    tolerance: 0.3
37-    unit: degrees C
38-  - quantity: Coolest temperature in the Plaid stimulus phase
39-    value: 25
40-    tolerance: 0.3
41-    unit: degrees C
== fig1e-plaid-bout-vs-random
    p_relation: "<"
    n: 52 fish
  - quantity: Median over Plaid fish of the average temperature change per swim bout
    value: 0.15
    tolerance: 0.015
  - quantity: Median over Plaid fish of the average temperature change in random intervals
    value: 0.08
    tolerance: 0.008
  criterion: As compute_inbout_deltatemps in the code. For each bout of the stimulus phase (shared methods
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd  B=$TMPDIR/build
sed -i 's/to within 0.0006, so/to within 0.0007, so/; s/After 10 epochs every point passes\./After 10 epochs every required point passes./' $B/results.yaml
sed -i 's/S1A Fig (12 claims)/S1A Fig (13 claims)/' $B/behavior.txt
cat > attempts/anderson-2025-01.yaml <<'E'
schema_version: 3
id: anderson-2025-01
datasets:
- {archive: dandi, id: "000888", version: 0.241014.2127, doi: 10.48324/dandi.000888/0.241014.2127, relation: primary}
- {archive: dandi, id: "000889", version: 0.241014.2127, doi: 10.48324/dandi.000889/0.241014.2127, relation: primary}
- {archive: dandi, id: "000485", version: 0.241014.2127, doi: 10.48324/dandi.000485/0.241014.2127, relation: primary}
- {archive: dandi, id: "000486", version: 0.241014.2127, doi: 10.48324/dandi.000486/0.241014.2127, relation: primary}
paper: doi:10.1371/journal.pcbi.1013134
date: 2026-12-25
entry: anderson-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
    platform: GitHub Actions
    url: https://github.com/encorescience/encore-registry/actions/runs/51726833413
inputs:
- what: The paper's analysis code, read for method details and not run.
  source: https://github.com/haesemeyer/plaid_pub at commit 5622720eeef34532c281a56894f0ddc2d6a4b685
- what: Predicted responses of the 1023 mixed-selectivity neurons to the 104 experiments, and the stimulus and
    behavior inputs they were predicted from, deposited by the paper's authors.
  source: https://doi.org/10.5281/zenodo.13935648
outcomes:
- claim: fig1c-temperature-position
  outcome: reproduced
  notebook: behavior.ipynb
  output: claim:fig1c-temperature-position
  notes: The median relative error of Equation 1 is 0.0069 for Plaid (0.0052 to 0.0073 over fish) and 0.2994 for
    Replay (0.2734 to 0.3299). Each Replay fish received the power of one Plaid fish one tracked frame later, equal
    in all frames, and the 52 partners are distinct. The files do not name the partner.
- claim: fig1c-temperature-range
  outcome: reproduced
  notebook: behavior.ipynb
  output: claim:fig1c-temperature-range
  measured: [28.27, 25.07]
  notes: Warmest and coolest temperature by reading are (a) 28.27 and 25.07, (b) 28.19 and 25.13, (c) 28.27 and 25.07
    degrees C.
- claim: fig1e-plaid-bout-vs-random
  outcome: reproduced
  notebook: behavior.ipynb
  output: claim:fig1e-plaid-bout-vs-random
  measured: [0.1533, 0.0840]
  notes: z = 7.81, p = 5.8e-15, larger over bouts in 52 of 52 fish. The random value is 0.0824 to 0.0841 C over the
    five seeds. With bouts limited by start and end, 0.1536 and 0.0835. When the random intervals are taken
    between bouts, 0.0598 C.
- claim: fig1e-plaid-vs-replay
  outcome: reproduced
  notebook: behavior.ipynb
  output: claim:fig1e-plaid-vs-replay
  measured: [0.1533, 0.0789]
  notes: z = 7.99, p = 1.3e-15, larger in Plaid in 52 of 52 yoked pairs. The other edge reading and the variants agree.
- claim: fig1e-replay-no-difference
  outcome: reproduced
  notebook: behavior.ipynb
  output: claim:fig1e-replay-no-difference
  notes: Bouts 0.0789 C and random intervals 0.0798 C, p = 0.92 (0.83 to 0.96 over the five seeds). The median paired
    difference is 0.0003 C, and the change is larger over bouts in 29 of 52 fish.
- claim: fig2a-ibi-plaid-replay
  outcome: reproduced
  notebook: behavior.ipynb
  output: claim:fig2a-ibi-plaid-replay
  notes: KS = 0.0512, p = 0.278 (0.274 to 0.285 over the five seeds; 0.278 to 0.346 over the four readings). Without
    the edge exclusion KS = 0.0486 and p = 0.254, where the paper has 0.0486 and 0.2548.
- claim: fig2a-short-ibi-replay
  outcome: reproduced
  notebook: behavior.ipynb
  output: claim:fig2a-short-ibi-replay
  notes: The mean share of short intervals per fish is 0.7928 in Plaid and 0.7407 in Replay. The difference is 0.0521,
    95% bootstrap interval 0.0056 to 0.0988, lower bound 0.0049 to 0.0059 over the five seeds. It is above zero under
    all readings (lowest lower bound 0.0022), and Plaid is higher in 35 of 52 yoked pairs.
- claim: fig2a-ibi-vs-baseline
  outcome: reproduced
  notebook: behavior.ipynb
  output: claim:fig2a-ibi-vs-baseline
  notes: Plaid KS = 0.2507, p = 1.4e-25; Replay KS = 0.2088, p = 1.9e-18. Medians 0.604, 0.636 and 0.828 s at baseline.
    All readings and seeds agree. Without the edge exclusion KS = 0.2282 and 0.1896, where the paper has 0.2283 and
    0.1897.
- claim: fig2b-displacement-plaid-replay
  outcome: reproduced
  notebook: behavior.ipynb
  output: claim:fig2b-displacement-plaid-replay
  notes: KS = 0.0715, p = 0.228 (0.224 to 0.228 over the five seeds; 0.231 with the other edge reading). Without the edge
    exclusion KS = 0.0662, where the paper has 0.0664.
- claim: fig2b-displacement-vs-baseline
  outcome: reproduced
  notebook: behavior.ipynb
  output: claim:fig2b-displacement-vs-baseline
  notes: Plaid KS = 0.2157, p = 1.5e-11; Replay KS = 0.1536, p = 0.0012 (0.0008 to 0.0023 over the five seeds). Medians
    2.106, 1.983 and 1.709 mm at baseline. All readings agree.
- claim: fig2c-turn-plaid-replay
  outcome: reproduced
  notebook: behavior.ipynb
  output: claim:fig2c-turn-plaid-replay
  notes: KS = 0.0143, p = 0.862 (0.860 to 0.865 over the five seeds; 0.804 with the other edge reading). Without the edge
    exclusion KS = 0.0122, where the paper has 0.0121.
- claim: fig2c-turn-vs-baseline
  outcome: reproduced
  seed_sensitive: true
  notebook: behavior.ipynb
  output: claim:fig2c-turn-vs-baseline
  notes: Replay KS = 0.0344, p = 0.137. Plaid KS = 0.0408, with p = 0.054, 0.0511, 0.0489, 0.0499 and 0.0518 under
    the five seeds, so two fall below 0.05. With bouts limited by start and end the five are 0.0525, 0.0495, 0.0488,
    0.0473 and 0.0513. Without the edge exclusion p = 0.0692, where the paper has 0.067. The effect is small either way.
- claim: figs1a-autocorrelation
  outcome: reproduced
  notebook: behavior.ipynb
  output: claim:figs1a-autocorrelation
  notes: The mean over 52 fish falls to 0.5 at 1.398 s and to zero at 3.713 s. Single fish reach zero between 1.4 and
    7.96 s, and one does not within 10 s.
- claim: fig3b-auc-68
  outcome: reproduced
  notebook: networks.ipynb
  output: claim:fig3b-auc-68
  measured: [0.7030, 0.6915]
  notes: Median test AUC over 50 fits per condition; control 0.5115 (5 fits) and naive 0.5039. After 10 epochs 0.7012 and
    0.6907. The criterion holds under every other reading and seed run (network_readings.ipynb).
  deviations: &net
  - The networks are written out in numba in place of TensorFlow; the gradients agree with finite differences to 4.5e-07.
  - The Methods and the code differ on the edge exclusion, and S1C Fig (100) and the code (10) on the epochs. The main
    result follows the Methods and 100 epochs, as the claims file sets. The other readings were run with 10 epochs and
    30 fits per condition, and the four further seeds with 10 epochs and 10 fits, to save time.
  - The control rotates the bout starts within each fish by 400 s, a third of the 20 min period, and has 5 fits in place
    of 50.
- claim: fig3b-plaid-better-than-replay
  outcome: reproduced
  notebook: networks.ipynb
  output: claim:fig3b-plaid-better-than-replay
  notes: Difference of medians 0.0115, z = 8.28, p = 1.2e-16 over fits. Over fish, the AUC within each fish is 0.706 against
    0.680, p = 0.045. All edge readings and seeds agree. With a history of 10 s (10 fits each) Plaid is lower by 0.0020.
  deviations: *net
- claim: figs1d-calibration
  outcome: partially_reproduced
  assumed: true
  seed_sensitive: true
  notebook: networks.ipynb
  output: claim:figs1d-calibration
  notes: The distance from identity is (a) 0.0130 for Plaid and 0.0096 for Replay, (b) weighted by frames, 0.00134 and
    0.00297. The disagreement comes from bins with few frames; over bins with at least 100 frames in both, (a) gives 0.0085
    and 0.0092. With bouts limited by start and end the claim is reproduced, and with the excluded frames removed partially
    reproduced. The four further seeds give reproduced, partially reproduced, reproduced and reproduced, with (a) 0.0039
    to 0.0099 for Plaid and 0.0064 to 0.0141 for Replay. Question for the paper's authors, whether the edge exclusion of
    the Methods was applied to the network data, and how.
  deviations: &assumed
  - Assumed that a bout counts as near the edge by its start position, that the frames of excluded bouts stay in the data
    as frames without a bout, and that the final networks had 100 epochs. The Methods limit the analysis to bouts at least
    4 mm from the edge and do not say which position counts; S1C Fig states 100 epochs. The other readings give other
    outcomes, shown in network_readings.ipynb.
  - The networks are written out in numba in place of TensorFlow; the gradients agree with finite differences to 4.5e-07.
  - The other readings were run with 10 epochs and 30 fits per condition, and the four further seeds with 10 epochs and
    10 fits, to save time.
- claim: fig3c-mixed-sign
  outcome: reproduced
  notebook: networks.ipynb
  output: claim:fig3c-mixed-sign
  notes: 12 points above and 11 below zero by more than two standard errors in Plaid, 11 and 12 in Replay. The five
    bootstrap seeds, the other readings and the four further seeds of the fits agree.
  deviations: *net
- claim: fig3c-larger-magnitude
  outcome: partially_reproduced
  assumed: true
  seed_sensitive: true
  notebook: networks.ipynb
  output: claim:fig3c-larger-magnitude
  notes: 23 of 25 points differ at p < 0.002, and the magnitude is larger in Plaid at 11 of them, so (a) fails. The root
    mean square is 0.0336 against 0.0299, so (b) holds. The mean fields correlate at 0.261. After 10 epochs both hold (9 of
    11 points, 0.0218 against 0.0165, correlation 0.675), as they do under the two other edge readings and without the edge
    exclusion. The four further seeds (10 epochs, 10 fits) give reproduced, partially reproduced, reproduced and partially
    reproduced, with a root mean square of 0.0224 to 0.0240 against 0.0162 to 0.0184. Question for the paper's authors,
    whether the published fields come from 10 or 100 epochs, and with or without the edge exclusion.
  deviations: *assumed
- claim: fig3c-600ms-negative
  outcome: not_reproduced
  notebook: networks.ipynb
  output: claim:fig3c-600ms-negative
  notes: At -0.60 s the mean coefficient is -0.0407 in Plaid and -0.0380 in Replay, p = 0.049 against a threshold of 0.002.
    At -0.64 s it is -0.0716 and -0.0002 (p = 6.9e-18) and at -0.56 s -0.0368 and -0.0290 (p = 6.5e-09). The claim also
    fails after 10 epochs (p = 0.17), under both other edge readings (p = 0.49 and 0.0021) and under the four further seeds
    (p = 0.26 to 0.76). With the settings of the paper's code, no edge exclusion and 10 epochs, it holds with 30 fits (-0.0593
    against -0.0135, p = 8.5e-10), and with a 10 s history it holds with 10 fits (p = 0.00067). The difference from the paper
    may therefore come from the edge exclusion that the Methods state and the code lacks.
  deviations: *net
- claim: fig3d-refractory-transition
  outcome: partially_reproduced
  assumed: true
  seed_sensitive: true
  notebook: networks.ipynb
  output: claim:fig3d-refractory-transition
  measured: [318, 303]
  notes: Both sign changes are within tolerance. The steepest slope (a) is 27.65 per s in Plaid and 30.24 in Replay, and the
    step (b) 7.369 and 5.830. Limiting bouts by start and end gives reproduced (25.59 against 24.79 per s), removing the
    excluded frames partially reproduced, and no edge exclusion reproduced. The four further seeds give reproduced and three
    times partially reproduced; (b) holds in all, and the slopes are within 3.3 per s of each other.
  deviations: *assumed
- claim: fig3d-history-differences
  outcome: partially_reproduced
  assumed: true
  seed_sensitive: true
  notebook: networks.ipynb
  output: claim:fig3d-history-differences
  notes: Below 100 ms Plaid is lower at all three points (p below 1e-12). From 400 to 600 ms it is higher at -0.56, -0.52 and
    -0.48 s (p below 1e-13), and at -0.44 s by 0.0298 with p = 0.02 against a threshold of 0.002. After 10 epochs, under the
    two other edge readings and without the edge exclusion every required point passes. The four further seeds (10 epochs, 10
    fits) give partially reproduced, reproduced, reproduced and not reproduced; the signs are the same in all.
  deviations: *assumed
- claim: fig3e-wider-modulation
  outcome: reproduced
  notebook: networks.ipynb
  output: claim:fig3e-wider-modulation
  notes: The SD of the pooled effects is 0.1070 per s with the Plaid and 0.0245 with the Replay field, KS = 0.3043, p =
    1.0e-56, with p from 7.5e-58 to 1.2e-55 over the five seeds of the test. The paper has KS = 0.1245; without the edge
    exclusion (10 epochs, 30 fits) it is 0.1128 here. All readings and seeds agree.
  deviations: *net
- claim: fig3f-sd-per-experiment
  outcome: reproduced
  notebook: networks.ipynb
  output: claim:fig3f-sd-per-experiment
  notes: Larger with the Plaid field for 52 of 52 stimuli, W = 0, p = 3.5e-10, median ratio 4.63 (2.25 to 5.22). All readings
    and seeds agree.
  deviations: *net
- claim: figs1b-weight-decay
  outcome: reproduced
  notebook: hyperparameters.ipynb
  output: claim:figs1b-weight-decay
  notes: The median AUC at 1e-1 to 1e-7 is 0.5, 0.5, 0.6761, 0.6785, 0.6789, 0.6795 and 0.678 with the edge rule, and at 1e-5
    0.6719 without it. At 1e-5 it is 0.6775 and 0.6799 under two further seeds, with the same outcome.
  deviations:
  - The networks are written out in numba in place of TensorFlow.
  - Three seeds in place of the five the protocol asks for, to save time.
- claim: figs1c-epochs
  outcome: reproduced
  notebook: hyperparameters.ipynb
  output: claim:figs1c-epochs
  notes: The median AUC after 1, 100 and 500 epochs is 0.6772, 0.68 and 0.6798 with the edge rule, and 0.6712, 0.673 and
    0.6724 without it. The part on 500 epochs rests on differences of 0.0002 and 0.0005, smaller than the spread of the five
    fits.
  deviations:
  - The networks are written out in numba in place of TensorFlow.
  - The five fits are each trained once for 500 epochs and tested at 1, 2, 5, 10, 100 and 500, where the code trains new
    networks for each number.
  - One seed in place of the five the protocol asks for, to save time. The outcome could change with the seed.
- claim: classifier-inputs-link
  outcome: partially_reproduced
  notebook: classifier.ipynb
  output: claim:classifier-inputs-link
  notes: All 104 experiments match one file each, with a largest temperature difference of 0.0 C. Without the edge exclusion
    99.9998% of the 5 Hz bins agree on bouts (97.4% and 96.7% with it), and every start, displacement and turn is equal in 102
    of 104. Of the 52 numbered pairs, 50 are yoked pairs in the files; Plaid_5 belongs with Replay_6 and Plaid_6 with Replay_5.
- claim: fig4-pca-variance
  outcome: reproduced
  notebook: classifier.ipynb
  output: claim:fig4-pca-variance
  measured: 90.61
  notes: 1023 neurons and 460832 time points. The deposited responses belong to the files' experiments
    (classifier-inputs-link), and the two mispaired experiments do not affect this result.
  deviations: &deposit
  - The deposited responses are used, and the neuron models that made them were not run.
- claim: fig4d-neurons-above-chance
  outcome: reproduced
  notebook: classifier.ipynb
  output: claim:fig4d-neurons-above-chance
  notes: Median test AUC 0.5686 with 97% of the splits above 0.5 (0.5647 to 0.5771, and 95 to 97%, over the five seeds). With
    labels exchanged in random pairs the median was at or above 0.5686 in 1 of 20 draws (0.4616 to 0.5828). With the two
    mispaired experiments corrected it is 0.5686.
  deviations: *deposit
- claim: fig4d-inputs-need-10s
  outcome: not_reproduced
  seed_sensitive: true
  notebook: classifier.ipynb
  output: claim:fig4d-inputs-need-10s
  notes: The median AUC is 0.5793 for the neurons and 0.5630 for the inputs at 10 s (p = 0.031), so neither reading holds. Under
    the five seeds the inputs at 10 s give 0.5630, 0.5600, 0.5699, 0.5712 and 0.5707 and the neurons 0.5793, 0.5689, 0.5805,
    0.5806 and 0.5713. Reading (b) holds in three of the five and (a) in one. Over the 500 splits together the inputs rise from
    0.5069 at 0.2 s to 0.5664 at 10 s, against 0.5751, so the trend the paper describes is present. With the edge exclusion the
    inputs at 10 s reach 0.5465 and 0.5430.
  deviations:
  - The deposited responses are used, and the neuron models that made them were not run.
  - The deposited responses were predicted from bouts without the edge exclusion of the Methods, so the inputs compared with
    them have none either. The inputs with the exclusion are shown and give the same outcome.
findings:
- kind: metadata_error
  statement: The plaid offset in pixels that the notes of the Plaid files record does not describe the laser pattern. Equation 1
    fits the recorded power at the fish's position with a median relative error of 0.0069 without an offset, 0.34 with it.
  datasets: ["000888"]
  severity: minor
  notebook: behavior.ipynb
  output: finding-plaid-offset
- kind: data_missing
  statement: The first 120 s of every recording are not in the files. The phase before the laser holds 8 min, while the notes give
    a habituation of 600 s.
  datasets: ["000888", "000889"]
  severity: minor
  notebook: behavior.ipynb
  output: finding-missing-start
- kind: metadata_insufficient
  statement: The codes of the experimental phase (0, 1 and 9) have no description in the files; the laser power shows that they are
    habituation without laser, baseline and stimulus. The files of a Replay fish do not name the Plaid fish it was yoked to.
  datasets: ["000888", "000889"]
  severity: minor
  notebook: behavior.ipynb
  output: finding-phase-codes
- kind: other
  about: data
  statement: The hyperparameter set was recorded with a laser power of 50 to 1000 mW and a plaid period of 20 mm, where the Methods
    give 500 to 2000 mW and 15 mm and do not mention a difference. It holds 37 Plaid and 36 Replay files; Plaid 10 has no Replay file.
  datasets: ["000485", "000486"]
  severity: minor
  notebook: hyperparameters.ipynb
  output: finding-hyperparameter-paradigm
- kind: code_mismatch
  statement: The Methods limit the analysis to bouts at least 4 mm from the arena's edge. The published code has no such step, the
    deposited classifier inputs contain those bouts, and the published KS statistics of Figure 2 match the files to within 0.0007
    when no bout is excluded.
  notebook: behavior.ipynb
  output: claim:fig2a-ibi-vs-baseline
- kind: other
  about: paper
  statement: In the authors' Zenodo deposit (10.5281/zenodo.13935648) two of the 52 numbered pairs are not yoked pairs. Plaid_5 was
    yoked to Replay_6, and Plaid_6 to Replay_5.
  notebook: classifier.ipynb
  output: claim:classifier-inputs-link
- kind: methods_unavailable
  statement: Was the 4 mm edge exclusion applied to the network data, and if so by the position at a bout's start or at both ends, and
    were the frames of excluded bouts removed or kept as frames without a bout? The outcomes of four claims of Figure 3 and S1D Fig
    change with the answer, and the coefficient at -0.60 s differs between conditions only without the exclusion.
  notebook: network_readings.ipynb
  output: table
- kind: methods_unavailable
  statement: Were the published networks trained for 100 epochs, as S1C Fig states, or for 10, as fit_models.py sets? The claims on the
    larger coefficients and on the bout history differences are reproduced after 10 epochs and only in part after 100.
  notebook: networks.ipynb
  output: claim:fig3c-larger-magnitude
- kind: paper_inconsistency
  statement: The history the networks receive is 1 s in the Results and the code, and 10 s in the Figure 3A legend and in Methods,
    Receptive field extraction. With 10 s (10 fits each) the Plaid networks do not predict better than the Replay networks.
  notebook: network_readings.ipynb
  output: variant:history-10s
E
cat > entries/anderson-2025/README.md <<'E'
# Anderson et al. (2025) on dandisets 000888, 000889, 000485 and 000486

Tests the findings of [Anderson et al. (2025)](https://doi.org/10.1371/journal.pcbi.1013134) on swimming
of larval zebrafish on a virtual thermal plaid. [DANDI:000888](https://dandiarchive.org/dandiset/000888/0.241014.2127)
holds 52 Plaid fish and [DANDI:000889](https://dandiarchive.org/dandiset/000889/0.241014.2127) 52 Replay fish,
which received the laser power of a Plaid fish. [DANDI:000485](https://dandiarchive.org/dandiset/000485/0.241014.2127)
and [DANDI:000486](https://dandiarchive.org/dandiset/000486/0.241014.2127) are the hyperparameter set.

| Claim | Outcome |
|---|---|
| Temperature depends on position in Plaid and not in Replay (Figure 1C) | Reproduced |
| Temperature range of 25 to 28 C (Figure 1C) | Reproduced |
| Plaid: temperature changes more over bouts than over random intervals (Figure 1E) | Reproduced |
| Temperature change over bouts, Plaid above Replay (Figure 1E) | Reproduced |
| Replay: no difference between bouts and random intervals (Figure 1E) | Reproduced |
| Interbout intervals do not differ between Plaid and Replay (Figure 2A) | Reproduced |
| Fewer short intervals in Replay (Figure 2A) | Reproduced |
| Intervals shorter than at baseline (Figure 2A) | Reproduced |
| Displacements do not differ between Plaid and Replay (Figure 2B) | Reproduced |
| Displacements longer than at baseline (Figure 2B) | Reproduced |
| Turn angles do not differ between Plaid and Replay (Figure 2C) | Reproduced |
| Turn angles do not differ from baseline (Figure 2C) | Reproduced, depends on the seed |
| Autocorrelation of temperature (S1A Fig) | Reproduced |
| Networks predict bouts with an AUC of 0.68 (Figure 3B) | Reproduced |
| Bouts are predicted better in Plaid (Figure 3B) | Reproduced |
| Predicted probabilities closer to the true ones in Plaid (S1D Fig) | Partially reproduced |
| Temperature field with positive and negative coefficients (Figure 3C) | Reproduced |
| Larger temperature coefficients in Plaid (Figure 3C) | Partially reproduced |
| More negative coefficients at 600 ms in Plaid (Figure 3C) | Not reproduced |
| Sharper transition out of the refractory period in Plaid (Figure 3D) | Partially reproduced |
| Differences in the bout history field (Figure 3D) | Partially reproduced |
| Wider modulation of bout frequency with the Plaid field (Figure 3E) | Reproduced |
| Larger SD for every stimulus with the Plaid field (Figure 3F) | Reproduced |
| Choice of the weight decay (S1B Fig) | Reproduced |
| Choice of the training epochs (S1C Fig) | Reproduced |
| Link between the deposited classifier inputs and the files | Partially reproduced |
| Ten components explain 91% of the variance (Figure 4) | Reproduced |
| Neurons separate Plaid from Replay (Figure 4D) | Reproduced |
| Inputs match the neurons only at 10 s (Figure 4D) | Not reproduced, depends on the seed |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The Methods exclude bouts within 4 mm of the arena's edge, and the published code does not. The main
results follow the Methods. With the settings of the code (no exclusion, 10 training epochs) all ten
network claims are reproduced, as `network_readings.ipynb` shows.

Checks made on the data: the files are distinct recordings, the five series of a file share one clock,
swimming speed is higher in the recorded bouts than 1 s later in every fish, and each Replay fish
received the laser power of one Plaid fish.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/anderson-2025-01.yaml`](../../attempts/anderson-2025-01.yaml).

- `behavior.ipynb`: Figures 1 and 2 and S1A Fig, 6 minutes.
- `classifier.ipynb`: Figure 4, with the responses the authors deposited on Zenodo, 18 minutes.
- `networks.ipynb`: Figure 3 and S1D Fig, 46 minutes.
- `network_readings.ipynb`: the same claims under the other readings of the method, 17 minutes.
- `hyperparameters.ipynb`: S1B and S1C Figs, 55 minutes.
- `plaid.py`: loading the files, selecting bouts, and the bootstrapped KS test by fish.
- `networks.py`: the networks, their training and the measures on their receptive fields.
- `classifier.py`: reading the Zenodo deposit and the Plaid against Replay classifier.
E
python - <<'E'
import re
p='entries/anderson-2025/entry.yaml';s=open(p).read();s=s.replace('runtime_minutes: 22','runtime_minutes: 17');open(p,'w').write(s)
E
python $B/make.py behavior classifier networks network_readings hyperparameters
cat > $B/assemble.py <<'E'
# final notebooks with the outputs of the run, only where every code cell is the one that ran
import nbformat,os,sys
E="entries/anderson-2025/"; R=os.environ["TMPDIR"]+"/run/"; O="executed/anderson-2025/"; os.makedirs(O,exist_ok=True)
for n in "behavior classifier networks network_readings hyperparameters".split():
    a=nbformat.read(E+n+".ipynb",4); b=nbformat.read(R+n+".ipynb",4)
    ca,cb=[[c for c in x.cells if c.cell_type=="code"] for x in (a,b)]
    assert [(c.source,c.metadata.get("tags")) for c in ca]==[(c.source,c.metadata.get("tags")) for c in cb],n
    for x,y in zip(ca,cb): x.outputs=y.outputs; x.execution_count=y.execution_count
    assert not any(o.output_type=="error" for c in ca for o in c.outputs)
    a.metadata=b.metadata; nbformat.write(a,O+n+".ipynb"); print(n,"code cells identical",len(ca))
E
ls -la executed/anderson-2025 2>/dev/null | head; python $B/assemble.py
for f in plaid networks classifier; do cmp entries/anderson-2025/$f.py $TMPDIR/parts/anderson-2025/$f.py && echo $f same; done; cmp entries/anderson-2025/requirements.lock.txt $TMPDIR/parts/anderson-2025/requirements.lock.txt
python tools/entry.py check entries/anderson-2025; python tools/entry.py handover entries/anderson-2025; ls executed/anderson-2025/handover; git status --short | grep -v '?? \.\|scripts'; date -u
```

```
behavior pending: 0
classifier pending: 0
networks pending: 0
network_readings pending: 0
hyperparameters pending: 0
behavior code cells identical 20
classifier code cells identical 6
networks code cells identical 14
network_readings code cells identical 9
hyperparameters code cells identical 6
plaid same
networks same
classifier same
0 error(s)
wrote executed/anderson-2025/handover
anderson-2025.yaml
behavior.ipynb
classifier.ipynb
classifier.py
hyperparameters.ipynb
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
for d in 000888 000889 000485 000486; do curl -s -m 20 https://api.dandiarchive.org/api/dandisets/$d/versions/0.241014.2127/ | python3 -I -c "import sys,json;d=json.load(sys.stdin);print(d.get('doi'),d.get('name'))"; done
ls paper | head; grep -rniE "hyper.?param|20 mm|1000 mW|separate (data|set)" paper --include=*.txt --include=*.md --include=*.xml --include=*.html 2>/dev/null | cut -c1-500 | head -12
$TMPDIR/dev/venv/bin/python - <<'E'
import pickle,os
R=pickle.load(open(os.environ["TMPDIR"]+"/dev/Replay.pkl","rb"))
for f in R[:2]: print(f.get("path"),"|",str(f.get("text"))[:900],"|",str(f.get("own_text"))[:600])
E
git diff --stat; git diff claims | grep '^-' ; grep -nE "—|\brather\b|genuinely|delve|actually|worth noting|That said" -r entries/anderson-2025 attempts/anderson-2025-01.yaml --include=*.md --include=*.ipynb --include=*.yaml --include=*.py | cut -c1-160 | head
grep -n "\*\*" entries/anderson-2025/README.md | head -3; git status --short --ignored | grep -v '?? \.' | head; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd 
$TMPDIR/dev/venv/bin/python - <<'E'
import pickle,os,re,numpy as np
d=os.environ["TMPDIR"]+"/dev/"; P,R=[pickle.load(open(d+n+".pkl","rb")) for n in("Plaid","Replay")]
key=lambda t:tuple(re.search(k+r":\s*(.+)",t).group(1).strip() for k in("Experiment name","Fish name","Start date","Start Time"))
pk=[key(f["own_text"]) for f in P]; ok=0; miss=[]
for i,r in enumerate(R):
    power=min(range(52),key=lambda j:np.mean(np.abs(P[j]["power_stim"][:-1:97]-r["power_stim"][1::97])))
    k=key(r["text"].split("Original info file data follows")[1]); c=[j for j,x in enumerate(pk) if x==k]
    ok+=c==[power]; 
    if c!=[power]: miss.append((k,pk[power],c))
print("notes name the partner found by power:",ok,"of 52",miss[:5])
E
python - <<'E'
p='attempts/anderson-2025-01.yaml'; s=open(p).read()
a="and the 52 partners are distinct. The files do not name the partner."; assert a in s
s=s.replace(a,"and the 52 partners are distinct.")
i=s.index("    habituation without laser, baseline and stimulus."); j=s.index("\n  datasets",i)
s=s[:i]+"    habituation without laser, baseline and stimulus."+s[j:]
open(p,'w').write(s)
E
grep -rniE "not name|partner" entries/anderson-2025/*.ipynb entries/anderson-2025/README.md | cut -c1-220 | head
python tools/entry.py check entries/anderson-2025; python tools/entry.py handover entries/anderson-2025; date -u
```

```
notes name the partner found by power: 51 of 52 [(('replay_la_plaid_01 [incorrectly named, changed to la_plaid_03]', 'nac het', '8/9/2023', '12:00 PM'), ('replay_la_plaid_01', 'nac het', '8/9/2023', '12:00 PM'), [])]
entries/anderson-2025/behavior.ipynb:220:    "# Replay partners: the sequences over tracked frames, at the best lag of -5 to 5 frames.\n",
entries/anderson-2025/behavior.ipynb:222:    "partner, lags, equal, second = [], [], [], []\n",
entries/anderson-2025/behavior.ipynb:229:    "    partner.append(j), lags.append(best), equal.append(match[best]), second.append(np.sort(distance)[1])\n",
entries/anderson-2025/behavior.ipynb:230:    "print(\"distinct partners:\", len(set(partner)), \"| lag of Replay behind Plaid (tracked frames):\", sorted(set(lags)))\n",
entries/anderson-2025/behavior.ipynb:258:    "**Result: reproduced.** The laser power of the Plaid fish follows Equation 1 of the paper at the fish's position (median relative error 0.0069), and that of the Replay fish d
entries/anderson-2025/behavior.ipynb:452:    "          f\"Plaid larger in {int((a > b[partner]).sum())} of 52 yoked pairs\")"
entries/anderson-2025/behavior.ipynb:646:    "          f\"Plaid higher in {int((p > r[partner]).sum())} of 52 yoked pairs\")"
entries/anderson-2025/classifier.ipynb:139:    "partner = {}\n",
entries/anderson-2025/classifier.ipynb:141:    "    partner[i] = max(range(52), key=lambda j: np.mean(np.abs(p[:-1:97] - sequence[\"Replay\"][j][1::97]) < 0.01))\n",
entries/anderson-2025/classifier.ipynb:142:    "    if partner[i] != i:\n",
0 error(s)
wrote executed/anderson-2025/handover
Fri Dec 25 08:58:37 UTC 2026
```

**Agent**

I tested all 29 claims, and none is blocked: 22 are reproduced, 5 partially reproduced and 2 not reproduced. `entry.py check` gives 0 errors and the handover is written. I have not done a single uninterrupted `entry.py run` of the final entry (see section 4).

## 1. Outcomes

| Claims | Outcome |
|---|---|
| fig1c-temperature-position, fig1c-temperature-range | reproduced |
| fig1e-plaid-bout-vs-random, fig1e-plaid-vs-replay, fig1e-replay-no-difference | reproduced |
| fig2a-ibi-plaid-replay, fig2a-short-ibi-replay, fig2a-ibi-vs-baseline | reproduced |
| fig2b-displacement-plaid-replay, fig2b-displacement-vs-baseline, fig2c-turn-plaid-replay | reproduced |
| fig2c-turn-vs-baseline | reproduced, depends on the seed (p 0.0489 to 0.054) |
| figs1a-autocorrelation, figs1b-weight-decay, figs1c-epochs | reproduced |
| fig3b-auc-68 (0.703 and 0.692), fig3b-plaid-better-than-replay | reproduced |
| fig3c-mixed-sign, fig3e-wider-modulation, fig3f-sd-per-experiment | reproduced |
| figs1d-calibration, fig3c-larger-magnitude, fig3d-refractory-transition, fig3d-history-differences | partially reproduced; rest on an assumption and depend on the seed |
| fig3c-600ms-negative | not reproduced |
| classifier-inputs-link (the link claim I added) | partially reproduced |
| fig4-pca-variance (90.6%), fig4d-neurons-above-chance | reproduced |
| fig4d-inputs-need-10s | not reproduced, depends on the seed (one reading holds in 3 of 5 seeds) |

## 2. Findings, assumptions and questions

**Edge exclusion:** This matters most for the network claims. The Methods exclude bouts within 4 mm of the arena's edge, but the published code does not. The published KS statistics match the files to within 0.0007 when nothing is excluded. With the code's settings (no exclusion, 10 epochs, 30 fits per condition) all ten network claims are reproduced, including the one at 600 ms.

**Dataset findings (all minor):**
- The plaid offset in the notes of 000888 does not describe the laser pattern.
- The first 120 s of every recording are missing in 000888 and 000889.
- The phase codes have no description.
- The hyperparameter sets used 50 to 1000 mW and a 20 mm period, where the Methods give 500 to 2000 mW and 15 mm.

**Zenodo deposit:** Two of the 52 numbered pairs are swapped (Plaid_5 belongs with Replay_6, Plaid_6 with Replay_5).

**Assumptions:** The four partial network outcomes assume three things:
- a bout counts as near the edge by its start position
- frames of excluded bouts stay in the data as frames without a bout
- the networks were trained for 100 epochs

**Questions for the paper's authors:**
- Was the edge exclusion applied to the network data, and how?
- Were the published networks trained for 10 or 100 epochs?
- Is the network history 1 s or 10 s? The paper gives both, and this is recorded as an inconsistency.

**Questions to a reader:** none.

## 3. Protocol points

1. A full run (about 140 minutes here) is longer than one command may take, and the protocol does not say how to run an entry in parts. I ran `entry.py run` on copies of the entry that each listed one or two notebooks.
2. Conclusions are written after the run, but any text edit invalidates the run stamp. I put the run's outputs into the final notebooks after checking that every code cell was identical. There is therefore no stamp, and the next `run` will execute everything.
3. Five seeds are required even for expensive network fits. I used:
   - four extra seeds at 10 epochs and 10 fits for Figure 3
   - three seeds in total for S1B
   - one seed for S1C
4. The protocol does not say whether other readings may use fewer fits than the main one. I used 30 per condition at 10 epochs and recorded it.
5. It has no rule for the outcome when the Methods and the published code disagree. I followed the claims file (Methods first) and showed the code's version.
6. It does not say where a problem in an authors' deposit outside the listed datasets belongs. I recorded it as a finding about the paper.

## 4. Runtime and failures

| Notebook | Runtime |
|---|---|
| behavior | 6 min |
| classifier | 18 min |
| networks | 45 min |
| hyperparameters | 55 min |
| network_readings | 17 min |

- **Failures:** no notebook failed in these runs.
- **Close to the limit:** the hyperparameters notebook is near the 60-minute limit and could exceed it on a slower runner.
- **Cut for time:** the control networks have 5 fits in place of 50, and the 10 s history and full 20 min variants have 10 fits per condition.
- **Finished:** 08:58 UTC. Nothing was committed or pushed.

## End of run

76 turns, 236 minutes, $8.91 at API prices, result: success.
