# sable-meyer-2026 · claims · run 53302579348

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Grep**

```json
{
 "pattern": "^#",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

```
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
402:### 3. Write the entry
536:### 4. Lock, check and run
556:### 5. Record the attempt
695:### 6. Hand over for verification
733:## Repeat attempts
799:## Local and remote datasets
822:## Verifier
826:### Round 1: without the author's conclusions
851:### Round 2: with the author's conclusions
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims | head -50; wc paper/*.txt; cat claims/fouke-2025.yaml
```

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

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.106464.txt",
 "limit": 330,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; cat papers/datasets/sable-meyer-2026.yaml; ls docs/agents; cat tools/claims_check.py | head -60; grep -ln "^  datasets:" claims/*.yaml | head
```

```
total 308
drwxr-xr-x  2 runner runner   4096 Jan  2 13:31 .
drwxr-xr-x 20 runner runner   4096 Jan  2 13:31 ..
-rw-r--r--  1 runner runner  37895 Jan  2 13:31 10.7554-elife.106464.supp-elife-106464-fig1.docx
-rw-r--r--  1 runner runner  37577 Jan  2 13:31 10.7554-elife.106464.supp-elife-106464-fig2.docx
-rw-r--r--  1 runner runner  37664 Jan  2 13:31 10.7554-elife.106464.supp-elife-106464-fig3.docx
-rw-r--r--  1 runner runner  27878 Jan  2 13:31 10.7554-elife.106464.supp-elife-106464-fig4.docx
-rw-r--r--  1 runner runner 154897 Jan  2 13:31 10.7554-elife.106464.txt
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.7554/elife.106464
title: A geometric shape regularity effect in the human brain
datasets:
- archive: openneuro
  id: ds006010
  relation: primary
- archive: openneuro
  id: ds006012
  relation: primary
answer.md
[... 83 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.106464.txt",
 "offset": 330,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/agents/claims.md"
}
```

```
1	You are the reader for paper `{key}` in the reproduction registry; its data are in {dataset}.{reader_several} The repository is checked out in the current directory. Read docs/protocol.md, the "Reader" section, first: it is the whole method for this run. Look at claims/fouke-2025.yaml for the file format.
2	
3	Paper: doi:{paper}, "{title}". Its full text is under `paper/`: a `.txt` file per paper (main text, Methods and supplement, with a header saying where it came from), and the PDF where there is one. Read the text; open a PDF page only to read a figure or a table that the text garbles. If the full text, the Methods, or a supplement the results rest on is missing, stop and say what is missing: write no claims. Never write claims from the abstract. You may read the code the paper links to. Do not look at the dataset's data or its files; its title and description on the archive are enough to know which experiments it is meant to hold.
4	
5	{existing}
6	
7	Write the claims file as steps 1 to 4 of the Reader section say. Every part of every criterion's method comes from the paper or its code, cited; a detail none of them fixes is named as open, with the readings the paper allows. Check every quote with `python tools/claims_check.py {claims} paper/<text>.txt` and fix the quote, never the checker. Do not commit or push: the workflow commits your changes. Only `{claims}` is kept.
8	
9	Provenance for the opening comment: written by an agent (model "{model}", Claude Code, runner "{runner}"), {date}, protocol as stated in docs/protocol.md.
10	
11	Write prose plainly: no em dashes, never the word "rather". YAML plain scalars must not contain ": " (colon space).
12	
13	Your final message is a report: the text read (version, supplement), the number of claims and how many have quotes, statistics and criteria; the details the paper leaves open and the readings named for each; anything missing from the paper that a claim needed. Be concise.
14	
15	Run every command in the fore
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; head -90 claims/bezmaternykh-2021.yaml; grep -n "github\|osf.io\|zenodo\|openneuro" -i paper/*.txt | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent**

Full text, Methods and Appendix are present. Next, the linked code.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone --depth 1 https://github.com/mathias-sm/AGeometricShapeRegularityEffectHumanBrain repo 2>&1 | tail -3; cd repo && git log -1 --format='%H %ad' && git ls-files | grep -v -i "\.png$\|\.jpg$\|\.svg$" | head -200; git ls-files | wc -l; du -sh .
```

```
Cloning into 'repo'...
133669b577b5ae341cd0842dfb0e7f0af85c0020 Sun Jan 11 16:48:32 2026 +0000
LICENSE
MEG/00_behavior/MEG_behavior.Rmd
MEG/00_behavior/MEG_behavior_data.zip
MEG/00_behavior/Makefile
MEG/00_behavior/online_human_2.csv
MEG/01_decoding/01_plot_decoding.py
MEG/01_decoding/02_decoding_lag.py
MEG/02_rsa/sensor/01_compute_rdms.py
MEG/02_rsa/sensor/02_model_rdms.py
MEG/02_rsa/sensor/02b_model_rdms_dino.py
MEG/02_rsa/sensor/02c_model_rdms_noname.py
MEG/02_rsa/sensor/03_many_models.py
MEG/02_rsa/sensor/04_RDM_at_selected_timepoints.py
MEG/02_rsa/sensor/met_brewer.py
MEG/02_rsa/source/01_compute_rdms.py
MEG/02_rsa/source/02_model_rdms.py
MEG/02_rsa/source/03_aggregate.py
MEG/02_rsa/source/04_compute_clusters_priors.py
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && cat README.md MEG/README.md fMRI/README.md online_intruder/README.md derive_theoretical_RDMs/*/README.md; for f in fMRI/contrasts.py fMRI/01_compute_glm/01_compute_glm.py fMRI/02_reports/02b_report_second_level.py fMRI/03_bootstrap/03a_bootstrap.py fMRI/03_bootstrap/03d_output_cluster_table.py; do echo "=== $f"; cat $f; done
```

```
# A geometric shape regularity effect in the human brain

This is the code repository for the article "Two brain systems for the
perception of geometric shapes". The repository contains the scripts and
functions needed to reproduce all of the analyses and figures presented in the
article.

If you have any question, please send an email to
*[removed: an e-mail address]*.

The `raw` (defaced) data is available at the following URLs:

* fMRI: [OpenNeuro ds006010](https://doi.org/10.18112/openneuro.ds006010.v1.0.1)
* MEG: [OpenNeuro ds006012](https://doi.org/10.18112/openneuro.ds006012.v1.0.1)

I also have copies of pre-processed data at various stages, which I have
considered sharing but have not shared yet in part because I want to ensure
high data reusability and my `BIDS-derivative` are a bit of a mess ---
additionally, on fMRI data I ran my analyses sithout defacing so my
preprocessed data contains face information.
[... 574 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && for f in fMRI/03_bootstrap/*.sh fMRI/04_ventral/plot*.py fMRI/05_plot_betas/*.py fMRI/05_plot_betas/beta_plot.R fMRI/05_plot_betas/beta_plot.spin.R; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (64.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/525761f8-6763-49dc-bdd0-e5f1a510e980/tool-results/belkjh3pc.txt

Preview (first 2KB):
=== fMRI/03_bootstrap/03b_loop.sh
#!/bin/bash

for contrast in "motor" "ffa" "vwfa" "shape1" "shape3" "all_shapes"; do
  python 03b_inflated_plots.py --task=category --contrast=$contrast &
  python 03b_inflated_plots.py --task=category --contrast=$contrast --kids &
done

for contrast in "geom_theory" "geom_behavior_online" "geom_behavior_scanner"; do
  python 03b_inflated_plots.py --task=geometry --contrast=$contrast &
  python 03b_inflated_plots.py --task=geometry --contrast=$contrast --kids &
  python 03b_inflated_plots.py --task=geometryHard --contrast=$contrast &
done

wait

[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && for f in fMRI/06_rsa_searchlight/0[1-6]*.py fMRI/07_extract_rsa/0* fMRI/08_rsa_localizer/*.py; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (58.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/525761f8-6763-49dc-bdd0-e5f1a510e980/tool-results/bghcyrdnj.txt

Preview (first 2KB):
=== fMRI/06_rsa_searchlight/01_estimate_RDMs.py
import numpy as np
from rsatoolbox.util.searchlight import get_volume_searchlight
from rsatoolbox.data.dataset import Dataset
from nilearn.image import load_img
from nilearn.masking import compute_brain_mask
from rsatoolbox.rdm.calc import calc_rdm
from rsatoolbox.rdm import RDMs
import pickle
from rich.progress import track
from os import path, makedirs
import fire
from nilearn.glm.contrasts import expression_to_contrast_vector, compute_contrast
from joblib import Parallel, delayed

shapes_easy = ["square", "rectangle", "isoTrapezoid", "losange", "hinge", "random"]
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && for f in MEG/01_decoding/*.py MEG/02_rsa/sensor/0*.py MEG/POGS_MEG_config.py MEG/add_metadata.py; do echo "=== $f"; cat $f; done; cat MEG/symbolic_model_simple_ref.csv
```

```
<persisted-output>
Output too large (86.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/525761f8-6763-49dc-bdd0-e5f1a510e980/tool-results/bjeney6kj.txt

Preview (first 2KB):
=== MEG/01_decoding/01_plot_decoding.py
import mne
import numpy as np
from matplotlib import cm
import matplotlib.pyplot as plt
import scipy

import matplotlib

font = {'family' : 'calibri', 'size'   : 9}
plt.rcParams['svg.fonttype'] = 'none'
matplotlib.rc('font', **font)

shapes = ['rectangle', 'square', 'isoTrapezoid', 'parallelogram', 'losange', 'kite', 'rightKite', 'rustedHinge', 'hinge', 'trapezoid', 'random']
subs = [f"sub-{(i+1):02}" for i in range(20)]
weights = 1 - np.array([0.06517094, 0.07478632, 0.15079365, 0.17826618, 0.21428571, 0.23000611, 0.25671551, 0.28469678, 0.30280830, 0.35724461, 0.42156085])
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && for f in MEG/02_rsa/source/0[1-5]*.py MEG/02_rsa/source/07*.py MEG/03_erp/*.py MEG/00_behavior/MEG_behavior.Rmd fMRI/00_behavior/fMRI_behavior.Rmd fMRI/00_behavior/Makefile; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (35.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/525761f8-6763-49dc-bdd0-e5f1a510e980/tool-results/bud6b6i46.txt

Preview (first 2KB):
=== MEG/02_rsa/source/01_compute_rdms.py
import numpy as np
from rsatoolbox.data import TemporalDataset
from rsatoolbox.rdm import calc_rdm_movie

import pickle

from joblib import Parallel, delayed

from mne import read_epochs, setup_source_space, spatial_dist_adjacency, add_source_space_distances
from mne.minimum_norm import (
    read_inverse_operator,
    apply_inverse,
    prepare_inverse_operator,
)

[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && for f in online_intruder/behavior_analysis.Rmd online_intruder/behavior_compare_models.Rmd online_intruder/shape_properties.csv derive_theoretical_RDMs/symbolic/main.py derive_theoretical_RDMs/CNN/distances.py derive_theoretical_RDMs/CNN/makefile; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (35.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/525761f8-6763-49dc-bdd0-e5f1a510e980/tool-results/b290l5a11.txt

Preview (first 2KB):
=== online_intruder/behavior_analysis.Rmd
---
title: Visual Search, all pairs, behavior analysis
author:
  - Mathias Sablé-Meyer
  - Lucas Benjamin
  - Cassandra Potier Watkins
  - Chenxi He
  - Maxence Pajot
  - Théo Morfoisse
  - Fosca Al Roumi
  - Stanislas Dehaene
lang: en
output: rmdformats::readthedown
---

[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && cat fMRI/05_plot_betas/extract_betas.py fMRI/05_plot_betas/extract_betas_rois.py
```

```
import copy
import pickle
import numpy as np
import pandas as pd

import fire
from joblib import Parallel, delayed

import sys
sys.path.insert(0,'..')
import contrasts

import nilearn
import nilearn.image
from nilearn.interfaces.bids import get_bids_files


def process_roi(roi, mask_name, mask, all_betas, nruns, tmaps, ref_tmap):
    all_mu_betas = []
    n_betas = all_betas[0][0].shape[3]
[... 232 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && cat fMRI/05_plot_betas/beta_plot.R
```

```
library(tidyverse)
library(ggplot2)
library(cowplot)
library(patchwork)
library(extrafont)
library(officer)
library(rvg)
library(ggnewscale)
library(afex)
library(broom)
library(broom.mixed)
library(flextable)
theme_set(theme_cowplot() +
          theme(text = element_text(family = "sans", size=9),
                axis.text = element_text(size=9),
                panel.grid.major.x = element_blank() ,
                panel.grid.major.y = element_line(linewidth=.1, color="black"),
                legend.title=element_blank(),
                legend.position="none"))

[... 636 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && cat fMRI/04_ventral/plot_roi_maths.py; grep -n "thresh\|load\|pkl" fMRI/04_ventral/plot_roi_ventral_objects.py; diff fMRI/05_plot_betas/beta_plot.R fMRI/05_plot_betas/beta_plot.spin.R | head -80
```

```
import nilearn
import nilearn.plotting
import scipy
import nilearn.image
import numpy as np
import pickle
import fire
import matplotlib.colors as colors
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.colors import ListedColormap, BoundaryNorm

task = "category"

base = "../bids_dataset/derivatives"
fmriprep_path = f"{base}/fmriprep/"
nilearn_path = f"{base}/nilearn/"

colors = (["#00B67E"] * 10) + (["#FFAF37"] * 3) + ["#F24000"]
cmap = ListedColormap(colors, name="one_two_three")
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo/fMRI && sed -n 35,200p 06_rsa_searchlight/01_estimate_RDMs.py; echo =====; cat 06_rsa_searchlight/02_model_RDMs.py; echo ====; cat 06_rsa_searchlight/05_bootstrap.py; echo; echo ====04; cat 06_rsa_searchlight/04_vis_second_level.py | head -90; cat 06_rsa_searchlight/csv_competing_models/*.csv | head -40
```

```
if task == "geometryHard":
        shapes = shapes_hard

    for shape in shapes:
        ctr = expression_to_contrast_vector(shape, glm.design_matrices_[0].columns)
        for run in range(len(glm.labels_)):
            cst = compute_contrast(glm.labels_[run], glm.results_[run], ctr)
            beta = glm.masker_.inverse_transform(cst.effect_size()).get_fdata()
            beta[mask == 0] = np.nan
            betas_list.append(beta)
            shape_list.append(shape)
            runs_list.append(run+1) # To start runs from 1


    # minimal data plumbing to fit the function: 4d (betas, x, y, z) -> 2d (betas, longlist)
    # Note that the first dimension should be equal to n_predictors * n_run
    data_4d = np.array(betas_list)
    data_2d = np.nan_to_num(data_4d.reshape([data_4d.shape[0], -1]))
    obs_descriptors = {"shape": shape_list, "run": runs_list}

[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo/fMRI && cat 08_rsa_localizer/searchlight_again.py 08_rsa_localizer/test_one_roi_only.py 08_rsa_localizer/plot_avg_rsa.py; echo =====; head -70 07_extract_rsa/01_extract_rsa_from_contrast.py; cat 07_extract_rsa/03*.py
```

```
import numpy as np
from rsatoolbox.util.searchlight import get_volume_searchlight
from rsatoolbox.data.dataset import Dataset
from nilearn.image import load_img
from nilearn.masking import compute_brain_mask
from rsatoolbox.rdm.calc import calc_rdm
from rsatoolbox.rdm import RDMs
import pickle
from rich.progress import track
from os import path, makedirs
import fire
from nilearn.glm.contrasts import expression_to_contrast_vector, compute_contrast
from joblib import Parallel, delayed

base = "../bids_dataset/derivatives/"

sub = "sub-204"
method = "crossnobis"

def main(sub, method="crossnobis"):
[... 398 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo/MEG && sed -n 44,400p 01_decoding/01_plot_decoding.py; echo ======LAG; cat 01_decoding/02_decoding_lag.py
```

```
r_den = np.sqrt(np.sum((X-Xm)**2,axis=0)*np.sum((y-ym)**2))
    r = r_num/r_den
    return r

conds = {"Outlier_Shared_Training": "+outlier+rocauc+perShape_decoding",
         "Outlier_Separate_Training": "+outlier+rocauc_decoding",
         "Outlier_Shared_Training_Nosmooth": "+outlier+rocauc+perShape+unsmooth_decoding",
         "Outlier_Separate_Training_Nosmooth": "+outlier+rocauc+unsmooth_decoding",
         "All_References": "_confusionPerTime+ovo"}

for name, path in conds.items():
    all_decod_perf = np.zeros((20,11,301))
    for idx, s in enumerate(subs):
        d = np.load(f"../bids_data/derivatives/msm/{s}/meg/{s}_task-POGS_proc-reference{path}.npy")
        if len(d.shape) == 2:
            all_decod_perf[idx, :, :] = d
        else:
            for ids in range(11):
                d[ids, ids, :, :] = np.nan
                for t in range(301):
[... 159 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo/MEG && cat 02_rsa/sensor/01_compute_rdms.py 02_rsa/sensor/02_model_rdms.py 02_rsa/sensor/02c_model_rdms_noname.py
```

```
import mne
from rsatoolbox.data import TemporalDataset
from rsatoolbox.rdm import calc_rdm_movie, combine
from joblib import Parallel, delayed
from scipy.signal import savgol_filter

subs = [f"sub-{(i+1):02}" for i in range(20)]
ordered = ["square", "rectangle", "isoTrapezoid", "parallelogram", "losange", "kite", "rightKite", "rustedHinge", "hinge", "trapezoid", "random"]
cm = "crossnobis"

def estimate_rdm(s, smooth):
    e = mne.read_epochs(f"../../bids_data/derivatives/msm/{s}/meg/{s}_task-POGS_proc-clean+meta_epo.fif")["reference"].as_type("mag").pick_types(meg="mag")
    edata = e.get_data(copy=False)
    data = TemporalDataset(
            edata if not smooth else savgol_filter(edata, 25, 2, axis=2),
            descriptors = {"subj": s},
            obs_descriptors = {"shape": e.metadata["base_shape"], "run": e.metadata["run"]},
            channel_descriptors = {"channels": e.ch_names},
            time_descriptors = {"time": e.times})
    return calc_rdm_movie(data, method=cm, descriptor="shape", cv_descriptor="run")
[... 247 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo/MEG && cat 02_rsa/sensor/02b_model_rdms_dino.py 02_rsa/sensor/03_many_models.py 02_rsa/sensor/04*.py | head -420; cat POGS_MEG_config.py add_metadata.py symbolic_model_simple_ref.csv
```

```
<persisted-output>
Output too large (67.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/525761f8-6763-49dc-bdd0-e5f1a510e980/tool-results/bmvaoyj73.txt

Preview (first 2KB):
import mne
import numpy as np
import rsatoolbox
import pandas as pd
import copy
import scipy.stats
import matplotlib.pyplot as plt
from joblib import Parallel, delayed
import matplotlib


font = {'family' : 'calibri', 'size'   : 9}
plt.rcParams['svg.fonttype'] = 'none'
matplotlib.rc('font', **font)


[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo/MEG && sed -n 55,140p 02_rsa/source/01_compute_rdms.py; for f in 02 03 04 07; do echo "== $f"; cat 02_rsa/source/${f}_*.py; done
```

```
for shape_idx, shape in enumerate(ordered):
            evoked = e[m["run"] == run][shape].average()
            stc = apply_inverse(evoked, inv, method="eLORETA", prepared=True)
            data_3d[k, :, :] = stc.data
            k = k + 1
            shapes.append(shape)
            runs.append(run)

    all_idxs = []
    for center in range(inv["nsource"]):
        # Manually adds the center, ommited otherwise. We can recover it below!
        all_idxs.append(np.append(adj.getcol(center).nonzero()[0], center))

    def calc_one_rdm(idxs):
        # Recover the center
        center = idxs[-1]
        data = TemporalDataset(
            data_3d[:, idxs, :],
            descriptors={"subj": s, "center": center},
            obs_descriptors={"shape": shapes, "run": runs},
[... 242 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && cat MEG/03_erp/*.py; cat MEG/00_behavior/MEG_behavior.Rmd
```

```
import mne
import pandas as pd
import numpy as np

from scipy.stats import t

import matplotlib.pyplot as plt

import pickle

from joblib import Parallel, delayed

subs = [f"sub-{(i+1):02}" for i in range(20)]

idx_ref_vs_out = 3

main_delta = []
for sub in [x for x in subs]:
    res = mne.read_evokeds(f"../bids_data/derivatives/mne-bids-pipeline/{sub}/meg/{sub}_task-POGS_ave.fif", verbose=0)[idx_ref_vs_out]
    main_delta.append(res)
[... 322 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && cat fMRI/00_behavior/fMRI_behavior.Rmd; head -3 fMRI/00_behavior/data/aggregated_adults_intruder.csv | cut -c1-400
```

````
---
title: Two brain systems for the perception of geometric shapes
subtitle: fMRI Behavior analysis
author:
  - Mathias Sablé-Meyer
  - Lucas Benjamin
  - Fosca Al Roumi
  - Cassandra Potier Watkins
  - Chenxi He
  - Stanislas Dehaene
lang: en
output: rmdformats::readthedown
---

```{r setup}
library(tidyverse)
library(broom)
library(stringr)
library(ggplot2)
library(rjson)
[... 354 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && sed -n 45,420p online_intruder/behavior_analysis.Rmd
```

````
panel.grid.major.x = element_blank() ,
                panel.grid.major.y = element_line( linewidth=.1, color="black")))
```

# Load the data and prepare it

Read the data and do minimal cleanup: no output

```{r prepareThings}
levelsInOrder <- c("square", "rectangle", "isoTrapezoid", "parallelogram", "losange", "kite", "rightKite", "rustedHinge", "hinge", "trapezoid", "random")
restricted <- c("square", "rectangle", "isoTrapezoid", "losange", "hinge", "random")
imgsInOrder <-
  lapply(levelsInOrder,
         function(x) {
           paste0("<img src='./res/",x,".png' width='10' />")
         })
```

```{r loadData}
raw <-
[... 357 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && cat online_intruder/behavior_compare_models.Rmd; cat online_intruder/shape_properties.csv; cat derive_theoretical_RDMs/symbolic/main.py derive_theoretical_RDMs/CNN/distances.py; cat MEG/symbolic_model_simple_ref.csv derive_theoretical_RDMs/symbolic/symbolic_sym_diss_mat.csv | head -20; ls derive_theoretical_RDMs/more_NNs/*; unzip -l MEG/mne-bids-pipeline.zip | grep -i "decod\|sensor\|steps" | head -40
```

````
---
title: Visual Search, all pairs, behavior analysis
author:
  - Mathias Sablé-Meyer
  - [...]
  - Stanislas Dehaene
lang: en
output: rmdformats::readthedown
---

```{r settings, echo = FALSE, message=FALSE}
knitr::opts_chunk$set(echo    = FALSE)

if (!require("pacman")) install.packages("pacman")
pacman::p_load(ggplot2, grid, cowplot,     # Plot manipulation & theme
               jsonlite,                   # Data parsing
               tidyverse, broom, magrittr, # Pipelineing, %>%, tidying, etc.
               stringi,                    # UUID generation
               patchwork,
               corrplot,
[... 492 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/code && mkdir -p zipx && cd zipx && unzip -q -o ../repo/MEG/mne-bids-pipeline.zip 'mne-bids-pipeline/scripts/msm/*.py' && cat mne-bids-pipeline/scripts/msm/_04_sliding_estimator_ref_out_decode_per_shapes.py; ls mne-bids-pipeline/scripts/msm; grep -v "^#\|^$" ../repo/MEG/POGS_MEG_config.py | head -150
```

```
"""
=====================
07. Sliding estimator
=====================

A sliding estimator fits a logistic regression model for every time point.
The end result is an averaging effect across sensors.
"""

###############################################################################
# Let us first import the libraries

import os.path as op
import logging
from typing import Optional
import itertools
from types import SimpleNamespace

import numpy as np
import pandas as pd
[... 373 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && cat MEG/add_metadata.py; sed -n 55,140p MEG/02_rsa/sensor/02b_model_rdms_dino.py; grep -v "^$" MEG/02_rsa/sensor/03_many_models.py | sed -n 35,170p; cat MEG/02_rsa/sensor/04*.py | head -80
```

```
import mne
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from mne_bids import BIDSPath

shapes = ['rectangle', 'square', 'isoTrapezoid', 'parallelogram', 'losange', 'kite', 'rightKite', 'rustedHinge', 'hinge', 'trapezoid', 'random']
theory_df = pd.read_csv("./symbolic_model_simple_ref.csv")

cplx_theory = {}
for s in shapes:
    cplx_theory[s] = {}
    for out in range(5):
        v = theory_df.loc[(theory_df["name"]==s) & (theory_df["out_type"]==out)]["distances"].values[0]
        cplx_theory[s][out] = v

for sub in [f"sub-{(i+1):02}" for i in range(20)]:
    e = mne.read_epochs(f"./bids_data/derivatives/mne-bids-pipeline/{sub}/meg/{sub}_task-POGS_proc-clean_epo.fif")

    root = f"./bids_data/{sub}/meg/{sub}_task-POGS"
[... 213 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && sed -n 420,800p online_intruder/behavior_analysis.Rmd; cat MEG/02_rsa/source/05*.py | head -80
```

````
map_signif_level = TRUE,
    tip_length = 0) +
  theme(legend.position = "none",
        axis.text.x=element_blank(),
        axis.title.x=element_blank(),
        axis.ticks.x=element_blank(),
        axis.title.y=element_blank(),
        )


plh | pls | plc | plreg
```

```{r plreg_not_named}
not_named <- c("kite", "rightKite", "rustedHinge", "hinge", "random")
named <- setdiff(levelsInOrder, not_named)
names <-
pl.restricted <-
  base_d %>%
  group_by(ID) %>%
[... 224 more lines not kept]
````

**Agent calls Bash**

```bash
cd paper && for f in *.docx; do python3 -I -c "
import zipfile,re,sys
t=zipfile.ZipFile(sys.argv[1]).read('word/document.xml').decode()
print(sys.argv[1]); print(re.sub('<[^>]+>',' ',t)[:1500])" $f; done
```

```
10.7554-elife.106464.supp-elife-106464-fig1.docx
 
     00:00    In this work, we are interested in understanding the mechanisms that underlie the representation of geometric shapes in the human brain. We designed shapes matched for visual properties such as area or side length, but that vary in number of geometric features such as right angles, parallel sides, sides of equal length, or angles of equal measure. In the first panel, we show the 11 shapes that we will use across the experiments featured here, ranked by the complexity of their mental representations as measured in previous work.    00:32    We start with a simple behavior task to estimate an empirical distance measure between our geometric shapes. In a display of nine shapes with some jitter in scale and rotation, participants had to find the intruder by clicking on it. In panel B, we display two trials featuring the square and the rhombus. In both examples, the intruder is in the bottom left position, but of course in the experiment, the position was randomized. Participants took two trials for each pair of shapes. The order of the trials was randomized.    01:01    We aggregate response times and error rates to measure an empirical distance between shapes. On the heat map left of panel D, you can see how dissimilar any two shapes are. For example, the square and the rectangle are quite dissimilar from all of the other shapes, but quite similar from one another. We can visualize these distances in a 2D space. In panel C, you can see the multidimensional scalin
10.7554-elife.106464.supp-elife-106464-fig2.docx
 
     00:01    To understand the neural basis of our findings, we turn to fMRI and we first report results from a visual localizer in adults and six-year-old children. As participants are lying in the scanner, they see blocks of images that belong to the same visual category. We used eight visual categories, shown in panel A. To maintain attention, occasionally the image displayed was a star that 
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
ls papers/author-notes questions 2>/dev/null | grep sable; for d in ds006010 ds006012; do curl -s -m 30 https://openneuro.org/crn/graphql -H 'content-type: application/json' -d "{\"query\":\"{dataset(id:\\\"$d\\\"){name latestSnapshot{tag description{Name}readme} snapshots{tag}}}\"}"; echo; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code && python3 -I - <<'E'
import ast
t=ast.parse(open('repo/MEG/POGS_MEG_config.py').read())
for n in t.body:
    if isinstance(n,(ast.AnnAssign,ast.Assign)):
        s=ast.unparse(n)
        if len(s)<700 and not s.endswith('= None'): print(s)
E
sed -n 95,175p zipx/mne-bids-pipeline/scripts/msm/_03*.py; grep -n "uniform\|get_data" zipx/mne-bids-pipeline/scripts/msm/*.py
```

```
PathLike = Union[str, pathlib.Path]
study_name: str = 'POGS'
bids_root: Optional[PathLike] = './bids_data'
msm_deriv_root: Optional[PathLike] = 'bids_data/derivatives/msm'
interactive: bool = False
sessions: Union[List, Literal['all']] = 'all'
task: str = 'POGS'
runs: Union[Iterable, Literal['all']] = 'all'
plot_psd_for_runs: Union[Literal['all'], Iterable[str]] = 'all'
subjects: Union[Iterable[str], Literal['all']] = 'all'
exclude_subjects: Iterable[str] = []
process_er: bool = True
ch_types: Iterable[Literal['meg', 'mag', 'grad', 'eeg']] = ['mag', 'grad']
eeg_reference: Union[Literal['average'], str, Iterable['str']] = 'average'
drop_channels: Iterable[str] = []
analyze_channels: Union[Literal['all'], Iterable['str']] = 'all'
find_breaks: bool = False
min_break_duration: float = 15.0
t_break_annot_start_after_previous_event: float = 5.0
t_break_annot_stop_before_next_event: float = 5.0
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper && for f in *.docx; do python3 -I -c "
import zipfile,re,sys
t=zipfile.ZipFile(sys.argv[1]).read('word/document.xml').decode()
print('##',sys.argv[1]); print(re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',t))[1000:])" $f; done
```

**Agent calls Bash**

```bash
sed -n 90,260p claims/bezmaternykh-2021.yaml; git status --short | head
```

```
## 10.7554-elife.106464.supp-elife-106464-fig1.docx
trials for each pair of shapes. The order of the trials was randomized. 01:01 We aggregate response times and error rates to measure an empirical distance between shapes. On the heat map left of panel D, you can see how dissimilar any two shapes are. For example, the square and the rectangle are quite dissimilar from all of the other shapes, but quite similar from one another. We can visualize these distances in a 2D space. In panel C, you can see the multidimensional scaling projection. 01:27 The first dimension already separates shapes by intuitive complexity, as it puts the square and the rectangles all the way to the right, the rhombi in the center, and the other shapes on the left. The arrow shows the projection on these dimensions of the number of geometric features of each shape. It is significantly different from zero in both dimensions. We can model the dissimilarity matrix with different theories of shape complexity. In panel D, we show two. 01:55 In orange, a geometric feature model, which counts the number of exact geometric features, such as right angle, that are different between shapes. In purple, a model based on a convolutional neural network encoding. The one displayed here looks at the distance in the penultimate layer of coordinate S after it was trained for object recognition. 02:17 For each participant, we display the regression coefficient of its dissimilarity matrix with both models. As you can see in panel E, both models are significant predictors of the behavior, and the geometric feature model is about three times as big as the CNN one. In the rest of the article, we will investigate the neural basis of this finding. If you want more details about the models, we reference an article from 2021 that details them. 02:43 We also have supplementary figures that display other neural networks, other layers, or how robust this result is to the exact choice of shapes. And in particular, if you foc
[... 6 more lines not kept]
```

```
#    (b) of the functional images directly.
# O3 ICA settings. ICASSO's number of runs, the data reduction steps, the version of
#    back-reconstruction and the form of intensity normalization are not given. (a) GIFT 3.0a
#    defaults; no other value has support in the text. Study 2 has one set of 17 components, so
#    both sessions of all 29 patients enter one ICA. The random start is a standard choice, but
#    the result can depend on it, so it is run under the protocol's seeds.
# O4 Tissue rule. Neither the masks nor the treatment of sign is given. (a) Signed correlations,
#    as the words "more than" read; (b) absolute correlations. Neither reproduces Table 2 fully.
#    IC6, IC12 and IC19 were rejected although their signed grey matter value is the largest.
#    IC17 was accepted although its absolute white matter value (0.19) exceeds its grey matter
#    value (0.15), and IC13 although its absolute CSF value (0.02) exceeds its grey matter value
#    (0.01). In Table 5, where all values are positive and the readings agree, IC6 was rejected
#    although its grey matter value (0.24) is the largest. By the printed values the rule accepts
#    14 components in study 1 under (a), IC14 aside, and 14 in study 2, not 11 and 13. The
#    components of M6 are used for the pair claims whatever this rule gives.
# O5 Matching. The paper gives no rule for two components that match one description, or one that
#    matches none. (a) The best template correlation, with the anatomy of M6 deciding between
#    candidates; (b) template correlation alone. IC14 and IC17 of study 2 have no template, so
#    only the anatomy can find them.
# O6 Lag and filter. The largest time shift, the step (whole TRs or finer) and any temporal filter
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && grep -n "^baseline\|^contrasts\|^autoreject\|^mf_" MEG/POGS_MEG_config.py; cat fMRI/03_bootstrap/03d_loop.sh fMRI/04_ventral/plot_roi_ventral_objects.py | head -75; grep -n "noise" -r MEG/02_rsa fMRI/06_rsa_searchlight fMRI/08_rsa_localizer | grep -v Binary | head; git -C $TMPDIR/code/repo ls-files derive_theoretical_RDMs/more_NNs | wc -l
```

```
550:mf_st_duration: Optional[float] = None
581:mf_head_origin = 'auto'
596:mf_reference_run: Optional[str] = "04"
614:mf_cal_fname: Optional[str] = None
628:mf_ctc_fname: Optional[str] = None
891:baseline: Optional[Tuple[Optional[float], Optional[float]]] = None
914:contrasts: Iterable[Tuple[str, str]] = [
#!/bin/bash

for contrast in "motor" "ffa" "vwfa" "shape1" "shape3" "all_shapes" "house" "tool"; do
  python 03d_output_cluster_table.py --task=category --contrast=$contrast &
  python 03d_output_cluster_table.py --task=category --contrast=$contrast --kids &
done

for contrast in "geom_theory" "geom_behavior_online" "geom_behavior_scanner"; do
  python 03d_output_cluster_table.py --task=geometry --contrast=$contrast &
  python 03d_output_cluster_table.py --task=geometry --contrast=$contrast --kids &
  python 03d_output_cluster_table.py --task=geometryHard --contrast=$contrast &
done

[... 65 more lines not kept]
```

**Agent**

I've read the full text, the Appendix and the linked analysis code (commit 133669b). The code fills in several details the Methods leave out. Next I'm writing the claims file.

**Agent calls Bash**

```bash
cat > claims/sable-meyer-2026.yaml <<'EOF'
# Claims for the paper doi:10.7554/elife.106464, "A geometric shape regularity effect in the human
# brain", on OpenNeuro ds006010 (fMRI) and ds006012 (MEG).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md.
#
# Text read. The full text as served by PubMed Central (PMC12795501, JATS), in
# paper/10.7554-elife.106464.txt, with the Methods, all legends, and Appendix 1 with its Tables 1
# and 2. The four supplementary files supplied are transcripts of explainer videos; they were read
# and no claim comes from them. No PDF was supplied and no figure was seen, so values printed only
# inside figures (the r2 values of Figure 3B, the t values of the figure supplements) are not here.
#
# Code read. github.com/mathias-sm/AGeometricShapeRegularityEffectHumanBrain, commit
# 133669b577b5ae341cd0842dfb0e7f0af85c0020, called "the code" below, with file paths inside it. It
# holds the GLM, cluster permutation, ROI, RSA, decoding and source scripts, the MEG pipeline
# configuration (MEG/POGS_MEG_config.py) and the authors' copy of mne-bids-pipeline (a zip file), the
# model dissimilarity matrices (derive_theoretical_RDMs), six math ROIs (fMRI/05_plot_betas/ROIs),
# and behavioral data of the online task, the scanner task and the MEG participants. The behavioral
# data were not analysed. The header and first two rows of one of those tables
# (fMRI/00_behavior/data/aggregated_adults_intruder.csv) were printed while reading the code.
# The ViT and ConvNeXT matrices that MEG/02_rsa/sensor/03_many_models.py loads are not in it.
#
# Seen of the datasets. The title and readme of each on OpenNeuro, nothing else. The paper cites
# version 1.0.1 of both (Data availability). The ds006010 readme says 20 adults (sub-204 to
# sub-223) and 22 children (sub-301 to sub-325), that sub-313 and sub-316 lack one localizer run
# each, that sub-316 has no geometry data and sub-308 no usable intruder data, that the shared
# images are defaced while the paper's were not, and gives the fMRIPrep command. The ds006012
# readme says 20 participants, in shuffled order, with defaced anatomy.
#
# Data the paper used.
# Experiment 1 (online, not in either dataset). 330 participants; visual search for one deviant
# among nine shapes; 110 trials, one for each ordered pair of 11 quadrilaterals.
# Experiment 2 (fMRI localizer, ds006010). 20 adults (9 F, mean 24.6 y) and 6-year-old first
# graders (25 recruited, 3 quit, 22 analysed). Three runs of 3 min 24 s, 113 scans each, TR 1.81 s,
# 2 mm voxels, 3 T. Blocks of six 1 s images from eight categories (faces, houses, tools, numbers,
# French words, Chinese characters, single shape, row of three shapes), and a target star.
# Experiment 3 (fMRI intruder task, ds006010). The same people. Two runs, 179 scans each. Six
# quadrilaterals (square, rectangle, isosceles trapezoid, rhombus, right hinge, irregular), blocks of
# five trials, 2 s of six shapes and 2 s of fixation, left or right button. Adults also did a harder
# version (200 ms display, eight shapes in the code). In the code the easy task is "geometry", the
# hard one "geometryHard", the localizer "category"; "losange" is the rhombus, "random" the
# irregular shape, "shape1" the single shape and "shape3" the row of three.
# Experiment 4 (MEG, ds006012). 20 adults (13 F, mean 24.9 y), 19 with anatomical MRI. 306-channel
# Elekta Neuromag, 1000 Hz. Passive viewing of 11 quadrilaterals, one per second (800 ms on), eight
# runs of 11 miniblocks of 30 shapes, four of them oddballs never among the first six. Two
# participants lack one run.
#
# Methods fixed by the paper and its code. Criteria refer to these by number.
# M1 fMRI preprocessing (Methods, Data analysis, Anatomical data, Functional data). fMRIPrep 20.0.5,
#    space MNI152NLin2009cAsym at 2 mm (the space the code loads), no distortion correction.
# M2 First level (Methods, fMRI GLM models; fMRI/01_compute_glm/01_compute_glm.py). Nilearn GLM, SPM
#    HRF, 4 mm smoothing, AR(2) noise, percent signal change, polynomial drift to order 5, six
#    motion parameters, mean CSF and white matter signals, five high-variance confounds. Localizer,
#    one regressor for each of the eight categories and the star, events of 1 s. Intruder task, one
#    regressor per reference shape, events of 2 s. Button presses not modeled.
# M3 Contrasts (fMRI/contrasts.py). shape1 = 3*shape1 - (face + tool + house). shape1b =
#    4*shape1 - (face + tool + house + Chinese). shape3b = 2*shape3 - (word + number). shape3 =
#    shape3 - word. number = number - word. Each ventral category = 3*category minus the other three
#    of face, word, tool and house.
# M4 Geometric regularity (Results, Experiment 3, paragraph 1; fMRI/contrasts.py,
#    geom_behavior_online). The error rate of each shape in the online intruder task of Sable-Meyer
#    et al., 2021, z-scored over the shapes used. Values printed in the code are square 0.0748,
#    rectangle 0.0652, isosceles trapezoid 0.1508, parallelogram 0.1783, rhombus 0.2143, kite
#    0.2300, right kite 0.2567, rusted hinge 0.2847, hinge 0.3028, trapezoid 0.3572, irregular
#    0.4216. Positive means more activity for less regular shapes. An outside measurement.
# M5 Group inference (Methods, fMRI GLM models; fMRI/03_bootstrap/03a_bootstrap.py). One-sample
#    second level after 8 mm more smoothing. Voxel threshold p < 0.001, clusters of contiguous
#    voxels, cluster mass the sum of the statistic, p the share of 10,000 random sign swaps of the
#    participants' maps whose largest absolute mass exceeds it. Two-tailed (Figure 2C legend).
#    Corrected p < 0.05.
# M6 Subject-specific ROI values (Methods, Searchlight RSA analyses, last paragraph;
#    fMRI/05_plot_betas/extract_betas.py). Within a group cluster, the 10% of voxels with the
#    strongest response in one run to the contrast that defined the cluster (lowest, for a negative
#    cluster), then the mean beta of each condition in those voxels in the other runs, averaged over
#    all choices of run. Clusters come from adults and are used for children too. ROI tests are
#    one-sample t-tests across participants on a contrast of these betas, one-tailed for a greater
#    response (fMRI/05_plot_betas/beta_plot.R).
# M7 fMRI RSA (Methods, Searchlight RSA analyses; fMRI/06_rsa_searchlight). Spheres of 3 voxels
#    radius, those with more than half outside the brain dropped; betas per shape and run; crossnobis
#    distance across runs in rsatoolbox; each model matrix compared on its own by whitened
#    correlation (rsatoolbox "corr_cov"); maps smoothed at 8 mm; group inference as M5 but
#    one-tailed. The code leaves out sub-308.
# M8 Model matrices (Methods, Comparison with model RDMs). The CNN encoding model is CORnet-S layer IT
#    (derive_theoretical_RDMs/CNN/output/diss_mat_model-cornet_s_layer-IT.csv), the crossnobis
#    distance between two random halves of 36 exemplars per shape. The geometric feature model
#    counts the features not shared, from 22 of right angles, equal angles, equal sides and parallel
#    sides, at a tolerance of 12.5% (derive_theoretical_RDMs/symbolic/symbolic_sym_diss_mat.csv).
#    Others are DINOv2 last layer (more_NNs/dino/last_layer), the skeleton distance of Ayzenberg and
#    Lourenco, 2019 (skeletons/ayzenberg_lourenco_2019.csv, "the first method") and that of Morfoisse
#    and Izard, 2021 (skeletons/morfoisse_izard_2021.csv, "the second method"). The matrices stored in
#    the code are used. They are outside data, so these claims are `with_inputs`.
# M9 MEG preprocessing (Methods, Preprocessing of MEG signals; MEG/POGS_MEG_config.py). MNE-BIDS
#    pipeline; automatic bad channels, Maxwell filter, 0.1 to 40 Hz, 250 Hz, SSP for heartbeats and
#    blinks, autoreject global, no baseline correction (code, baseline = None).
# M10 Decoding (Methods, Decoding; the code's pipeline copy, scripts/msm/_04_sliding_estimator_
#    ref_out_decode_per_shapes.py). Reference against oddball at each time point, first six trials of
#    each block dropped, magnetometers (code), each channel standardized on the training data,
#    logistic regression (liblinear, default penalty), trained on all shapes, tested on each
#    shape by ROC AUC, averaged over six train and test splits of the runs (odd and even; first and
#    second half; 1, 2, 5, 6 and 3, 4, 7, 8; both directions). Averaged over a 100 ms sliding window.
#    At each time each participant's AUCs are correlated (Pearson r) with regularity over the 11
#    shapes, and r is tested across participants by a cluster permutation test in mne (one-tailed,
#    2^13 permutations, cluster-forming p < 0.05) over the whole epoch (MEG/01_decoding).
# M11 Sensor RSA (Methods, RSA analysis, In sensor space; MEG/02_rsa/sensor). Oddballs dropped,
#    magnetometers, unsmoothed; crossnobis distance between shapes at each time, leave one run out;
#    whitened correlation with each model on its own; for each model a one-tailed cluster permutation
#    test across participants from 0 to 800 ms (2^13 permutations, mne default cluster-forming
#    threshold, p < 0.05). The peak is that of the participants' mean.
# M12 Source RSA (Methods, In source space; MEG/02_rsa/source). eLORETA on oct5 sources with
#    empty-room noise covariance (regularization 1/9 in the code), 19 participants; patches of 2 cm
#    geodesic radius; crossnobis and whitened correlation as M11; morphed to fsaverage; for each
#    model one window, 60 to 320 ms for the CNN model and 128 to 400 ms for the geometric feature
#    model; a one-tailed spatial cluster permutation test (2^10 permutations in the code), p < 0.05.
#
# Details left open, with the readings the paper allows. The first listed is the one the text best
# supports. An outcome that differs between readings rests on an assumption.
# O1 The group statistic. The Methods and tables speak of t-values. The code calls Nilearn's
#    second-level compute_contrast with its default output, which is a z-score, and thresholds and
#    sums that map. (a) t; (b) z.
# O2 Children analysed in the intruder task. The Methods say one child did the localizer only and one
#    missed one run. The code leaves out sub-316 from the GLM group analyses, and sub-308 from the ROI
#    and RSA analyses. (a) Every child with a usable run enters the whole-brain GLM analysis; (b)
#    sub-308 and sub-316 are both left out. RSA needs two runs, as its distance is cross-validated.
# O3 High-variance confounds. (a) Five components of Nilearn's high_variance_confounds at percentile 1,
#    as the code computes; (b) the first five CompCor components from fMRIPrep, as the Methods'
#    "given by fmriprep" and citation of Behzadi et al. can be read.
# O4 Noise normalization in crossnobis. The paper says cross-validated Mahalanobis distance in
#    rsatoolbox and never how the noise covariance was estimated. The code passes none, and
#    rsatoolbox then uses the identity matrix. (a) No normalization, as the code runs; (b) a
#    shrinkage covariance from the residuals (fMRI) or the single trials (MEG).
# O5 ROI values where the text does not say how voxels were reduced. (a) M6, one-tailed; (b) the mean
#    of the whole cluster, one-tailed.
# O6 What decoding was correlated with. (a) The online error rates of M4, sign reversed, as the code
#    does, the Figure 4B legend says ("same x axis as in Figure 3C") and Results, Experiment 3 says
#    of all following analyses; (b) the number of geometric features of each shape, as Methods,
#    Decoding says (MEG/symbolic_model_simple_ref.csv, reference rows).
# O7 Where the 100 ms average is applied. (a) To the signals before decoding, as a disabled line of
#    the code does (25 samples, uniform); (b) to the decoding scores. The paper says results without
#    smoothing are identical, which is shown as a variant.
# O8 MEG epoch. The Methods say -150 to 1150 ms, the configuration -100 to 1100 ms. With no baseline
#    correction this only moves the edges. (a) The Methods; (b) the code.
# O9 Source RSA order. (a) Average the source signals over the window, then compute the distances, as
#    the Methods say; (b) compute them at each time and average the model correlations over the
#    window, as the code does. (a) is the main result and (b) the variant.
# O10 Distances and peaks across anatomical space. The paper gives no rule for when a new cluster is
#    the paper's cluster. (a) Its significant voxels include the printed peak; (b) its peak lies
#    within 8 mm of the printed one, 8 mm being the group smoothing kernel (M5). Region names without
#    coordinates are read from a standard atlas (Harvard-Oxford for volumes, the HCP or Desikan atlas
#    on fsaverage), a standard choice.
# Random draws (sign swaps, permutations) follow the protocol's seeds.
#
# Tolerances are 10% of the printed value unless a claim says otherwise.
#
# Places where the paper disagrees with itself.
# - Results, Experiment 2 calls the FFA response to shapes the lowest; Appendix 1 says it did not
#   differ significantly from that to other categories.
# - Appendix 1 gives the FFA as (-45, -57, -14) and the VWFA as (40, -55, -14), "respectively". The
#   code has them the other way round, which fits the anatomy and the text's left VWFA, right FFA.
# - Figure 3, figure supplement 1 says only DINOv2 gave a cluster in children; Results, Experiment 3
#   and Appendix 1, table 2 give one for the CNN model (p = 0.019).
# - Results, Experiment 1 says sensor analyses used multiple regression with both models, and so does
#   Results, Experiment 4; the Methods and the code compare each model on its own. M7 and M11 follow
#   the Methods.
# - The Results cite Figure 4C for sensor RSA and 4D for source RSA; the legend calls them D and E.
#   Sources here use the legend's letters.
# - Appendix 1, table 1 lists two positive clusters in children at z = -48.5 and -46.5 that the text
#   does not mention, and the right aIPS and left aIPS peaks differ in place from the adults'.
# - Skeleton models are said to do better than chance but worse than the geometric feature model
#   (Experiment 1) and no better than the CNN models (Skeleton models).
schema_version: 2
paper: doi:10.7554/elife.106464
claims:
# ---------------------------------------------------------------- Experiment 1, online behavior
- id: exp1-mds-geometric-regularity
  statement: In a two-dimensional scaling of the human dissimilarities among the 11 quadrilaterals,
    the number of geometric regularities of a shape projects significantly on both principal axes.
  source: Results, Experiment 1, paragraph 1; Figure 1C
  quote: This vector (shown in gray in Figure 1C ) had a projection that was significantly different
    from 0 for both principal axes (both p < 0.01).
  statistics:
  - test: regression of the number of geometric regularities on the two scaling axes
    p: 0.01
    p_relation: "<"
    n: 11 shapes, 330 participants
  criterion: Dissimilarity is the mean success rate over the mean response time, pooled over
    participants, averaged over the two orders of a pair (Methods, Estimation of empirical
    representational dissimilarity). Ordinal scaling in two dimensions (smacof in the code). The
    z-scored count of right angles, parallel pairs, equal sides and equal angles
    (online_intruder/shape_properties.csv) is regressed on the two axes without intercept
    (online_intruder/behavior_analysis.Rmd). Reproduced when both coefficients have p < 0.01;
    partially reproduced when one has, or both have p < 0.05.
  data: elsewhere
  where: GitHub mathias-sm/AGeometricShapeRegularityEffectHumanBrain, commit
    133669b577b5ae341cd0842dfb0e7f0af85c0020, online_intruder/behavior_data.zip
- id: exp1-models-uncorrelated
  statement: The dissimilarities predicted by the CNN and the geometric feature models are not
    significantly correlated over the 11 shapes (r2 = 0.04).
  source: Results, Experiment 1, paragraph 2
  quote: Note that these two models are not significantly correlated ( r 2 = 0.04, p > 0.05).
  statistics:
  - test: correlation between the two model matrices
    statistic: r2 = 0.04
    p: 0.05
    p_relation: ">"
    n: 55 pairs of shapes
  expected:
  - quantity: r2 between the two model matrices
    value: 0.04
    tolerance: 0.005
    unit: r2
  criterion: A claim of absence, judged on the code's test, a linear regression of one z-scored
    matrix (M8) on the other without intercept over the 55 pairs (behavior_analysis.Rmd,
    RDMCorrelation). Reproduced when p > 0.05; r2 is given either way. The tolerance is the rounding
    of the printed value.
  data: elsewhere
  where: GitHub mathias-sm/AGeometricShapeRegularityEffectHumanBrain, commit
    133669b577b5ae341cd0842dfb0e7f0af85c0020, derive_theoretical_RDMs
- id: exp1-geometric-model-dominates
  statement: Both the geometric feature model and the CNN model explain human shape dissimilarity, and
    the weight of the geometric feature model is 3.6 times larger, a significant difference.
  source: Results, Experiment 1, paragraph 3; Figure 1E
  quote: both contributed to explaining perceived similarity (ps < 0.001), but that the weight of the
    geometric feature model was 3.6 times larger than that of the visual model, a significant
    difference (p < 0.001)
  statistics:
  - about: each model's weight against zero
    test: multiple regression
    p: 0.001
    p_relation: "<"
    n: 330 participants
  - about: geometric feature against CNN weight
    p: 0.001
    p_relation: "<"
    n: 330 participants
  expected:
  - quantity: mean weight of the geometric feature model over that of the CNN model
    value: 3.6
    tolerance: 0.36
    unit: ratio
  criterion: For each participant the z-scored dissimilarities are regressed without intercept on the
    two z-scored model matrices (M8), and the weights are tested across participants by t-tests
    (behavior_analysis.Rmd, mixedEffectRDMPrediction; the code's filters, age over 18 and a
    mathematics rating given, are kept). Reproduced when both mean weights are above zero and
    differ, each at p < 0.001, and the ratio of means is within tolerance. Partially reproduced when
    only the ratio fails.
  data: elsewhere
  where: GitHub mathias-sm/AGeometricShapeRegularityEffectHumanBrain, commit
    133669b577b5ae341cd0842dfb0e7f0af85c0020, online_intruder/behavior_data.zip
- id: exp1-other-cnns
  statement: Every other CNN and CORnet layer tested (DenseNet, ResNet; V1, V2, V4, IT, flatten)
    predicts human behavior much less well than the geometric feature model.
  source: Appendix 1, Additional results in the behavior task, paragraph 1; Figure 1, figure
    supplement 1B and 1C
  quote: In all cases, the CNN encoding model is a much worse predictor of the human behavior than the
    geometric feature model (all p < 0.001).
  statistics:
  - about: geometric feature model against each CNN or layer
    p: 0.001
    p_relation: "<"
    n: 330 participants
  criterion: The regression of exp1-geometric-model-dominates with the CNN matrix replaced by each of
    the seven in derive_theoretical_RDMs/CNN/output (behavior_analysis.Rmd, compareRDMsData), and a
    paired t-test between the two weights. Reproduced when the geometric weight is larger at
    p < 0.001 in all seven; partially reproduced when in at least four.
  data: elsewhere
  where: GitHub mathias-sm/AGeometricShapeRegularityEffectHumanBrain, commit
    133669b577b5ae341cd0842dfb0e7f0af85c0020, online_intruder/behavior_data.zip
- id: exp1-unnamed-shapes
  statement: With only the five shapes that have no common name, both models still predict behavior, and
    the geometric feature model still has the larger weight.
  source: Results, Experiment 1, paragraph 3; Figure 1, figure supplement 1D
  quote: we find that both models are still significant predictors (p < 0.001). The effect size of the
    geometric feature model is greatly reduced, yet remains significantly higher than that of the
    neural network model (p < 0.001).
  statistics:
  - about: each model's weight against zero
    p: 0.001
    p_relation: "<"
  - about: geometric feature against CNN weight
    p: 0.001
    p_relation: "<"
  criterion: As exp1-geometric-model-dominates, on kite, right kite, hinge, rusted hinge and the
    irregular shape (10 pairs), with all matrices z-scored again over those pairs
    (behavior_analysis.Rmd, plreg_not_named). Reproduced when both weights are above zero and the
    geometric weight is larger, each at p < 0.001; partially reproduced when one of the three fails.
  data: elsewhere
  where: GitHub mathias-sm/AGeometricShapeRegularityEffectHumanBrain, commit
    133669b577b5ae341cd0842dfb0e7f0af85c0020, online_intruder/behavior_data.zip
- id: exp1-skeleton-models
  statement: Two distance measures based on shape skeletons predict behavior better than chance but
    significantly less well than the geometric feature model.
  source: Results, Experiment 1, paragraph 3; Figure 4, figure supplement 1A
  quote: we have included two distance measures based on skeletal representations ... both of which
    performed better than chance but significantly less than the geometric feature model
  criterion: The paper names no test, and the code only prints correlations with the mean human
    matrix (behavior_compare_models.Rmd). Readings are (a) each participant's correlation with each
    skeleton matrix tested above zero and against that with the geometric feature matrix, by t-tests
    across participants; (b) the weights of a regression with the skeleton and geometric matrices, as
    for the CNNs. Reproduced when, for both skeleton matrices, the value is above zero and below the
    geometric model's at p < 0.05; partially reproduced when for one.
  data: elsewhere
  where: GitHub mathias-sm/AGeometricShapeRegularityEffectHumanBrain, commit
    133669b577b5ae341cd0842dfb0e7f0af85c0020, online_intruder/behavior_data.zip
- id: exp1-dino-behavior
  statement: The last layer of DINOv2 predicts human shape dissimilarity strongly and better than the
    CNN model, whose weight turns negative beside it; the DINOv2 matrix correlates with both models.
  source: Results, Vision transformers and larger neural networks, paragraph 2; Figure 4, figure
    supplement 1B
  quote: the distribution of coefficients for the DINO predictor was significantly greater than 0 (95%
    confidence interval [0.73, 0.75]; p < 0.001) and significantly different from the CNN predictor
    (p < 0.001). Note that in this analysis, the distribution of CNN predictors is significantly lower
    than zero (p < 0.001)
  statistics:
  - about: DINOv2 weight against zero
    test: t-test across participants
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: 0.73
      high: 0.75
  - about: DINOv2 against CNN weight
    p: 0.001
    p_relation: "<"
  - about: CNN weight below zero
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: mean DINOv2 weight
    value: 0.74
    tolerance: 0.01
    unit: standardized weight
  - quantity: correlation of the DINOv2 matrix with the geometric feature matrix
    value: 0.78
    tolerance: 0.078
    unit: r
  - quantity: correlation of the DINOv2 matrix with the CORnet IT matrix
    value: 0.56
    tolerance: 0.056
    unit: r
  criterion: The regression of exp1-geometric-model-dominates with DINOv2 last layer and CORnet IT as
    predictors, and t-tests across participants (behavior_compare_models.Rmd). Reproduced when the
    three tests hold at p < 0.001 and the expected values are within tolerance; partially reproduced
    when only the tests hold. The weight is the middle of the printed interval and its tolerance the
    half-width.
  data: elsewhere
  where: GitHub mathias-sm/AGeometricShapeRegularityEffectHumanBrain, commit
    133669b577b5ae341cd0842dfb0e7f0af85c0020, online_intruder/behavior_data.zip
# ---------------------------------------------------------------- Experiment 2, localizer
- id: loc-stimuli-matched
  statement: The localizer images of the eight categories do not differ significantly in mean luminance
    or contrast.
  source: Methods, Experiment 2, Stimuli, paragraph 2; Figure 2, figure supplement 1
  quote: the mean luminance and contrast of the 8 stimuli categories did not differ significantly
  statistics:
  - about: luminance
    test: ANOVA
    statistic: F(7,152) = 0.6
    p: 0.749
    n: 160 images, 20 per category
  - about: contrast
    test: ANOVA
    statistic: F(7,152) = 1.2
    p: 0.317
    n: 160 images, 20 per category
  criterion: A claim of absence, judged on one-way ANOVAs over images of the mean and of the standard
    deviation of pixel values within the gray circle. Reproduced when neither has p < 0.05. Needs the
    160 images.
  datasets:
  - openneuro-ds006010
- id: loc-ventral-reduction
  statement: Single geometric shapes activate bilateral ventral occipito-temporal cortex less than faces,
    houses and tools, in adults and in children.
  source: Results, Experiment 2, paragraphs 1 and 5; Figure 2C; Appendix 1, table 1
  quote: when contrasting geometric shapes to faces, houses, or tools, we observed a massive
    under-activation of bilateral ventral occipito-temporal areas ... we observed the same reduction in
    ventral visual activity
  statistics:
  - about: each of the two negative clusters in adults and the two in children
    test: cluster-mass permutation test, whole brain
    p: 0.01
    p_relation: "<"
    corrected: whole-brain cluster correction
    n: 20 adults, 22 children
  criterion: M1 to M3 (shape1) and M5 in each age group. Reproduced when each group has significant
    negative clusters (corrected p < 0.05) in ventral occipito-temporal cortex of both hemispheres;
    partially reproduced when in one hemisphere, or in one age group. Readings O1 and O3.
  datasets:
  - openneuro-ds006010
- id: loc-adults-aips-pitg
  statement: In adults, single geometric shapes activate only two regions more than faces, houses and
    tools, the right anterior intraparietal sulcus and the right posterior inferior temporal gyrus.
  source: Results, Experiment 2, paragraph 3; Figure 2C; Appendix 1, table 1
  quote: a superior activation to geometric shapes than to face, tools, and houses in only two
    significant positive clusters, in the right anterior intraparietal sulcus (aIPS) and posterior
    inferior temporal gyrus (pITG) bordering on the lateral occipital sulcus
  statistics:
  - about: each of the two clusters
    test: cluster-mass permutation test, whole brain
    p: 0.01
    p_relation: "<"
    corrected: whole-brain cluster correction
    n: 20 adults
  criterion: M1 to M3 (shape1) and M5 in adults. Reproduced when the significant positive clusters
    are exactly two, matching (35.5, -48.5, 55.5) and (51.5, -54.5, -8.5) by O10. Partially
    reproduced when one of them is found, or both with others. Readings O1, O3 and O10.
  datasets:
  - openneuro-ds006010
- id: loc-adults-left-aips-subthreshold
  statement: In adults the left aIPS is also activated by single shapes, at an uncorrected threshold.
  source: Results, Experiment 2, paragraph 3
  quote: At a lower threshold (voxel p < 0.001 uncorrected), the symmetrical aIPS in the left hemisphere
    was also activated
  criterion: The adult shape1 map of loc-adults-aips-pitg. Reproduced when a positive cluster at voxel
    p < 0.001 uncorrected lies in the left aIPS, judged by O10 against the mirror image of the adult
    right peak (-35.5, -48.5, 55.5) and against the children's left peak (-42.5, -38.5, 35.5),
    either being enough, as the paper prints no coordinates. Its corrected p is reported.
  datasets:
  - openneuro-ds006010
- id: loc-children-aips
  statement: In 6-year-olds, single geometric shapes activate the aIPS of both hemispheres more than
    faces, houses and tools, while the right pITG cluster does not reach significance.
  source: Results, Experiment 2, paragraph 5; Figure 2C; Appendix 1, table 1
  quote: We also observed greater aIPS activity, now significant in both hemispheres, though the
    identified right pITG cluster did not reach significance.
  statistics:
  - about: right and left aIPS clusters
    test: cluster-mass permutation test, whole brain
    p: 0.01
    p_relation: "<"
    corrected: whole-brain cluster correction
    n: 22 children
  criterion: M1 to M3 (shape1) and M5 in children. Reproduced when significant positive clusters match
    (55.5, -24.5, 45.5) and (-42.5, -38.5, 35.5) by O10 and none is significant at the adult right
    pITG (51.5, -54.5, -8.5). Partially reproduced when the aIPS is significant on one side, or the
    pITG too. Readings O1, O3 and O10.
  datasets:
  - openneuro-ds006010
- id: loc-cross-age-rois
  statement: The adults' right pITG voxels respond more to single shapes than to faces, houses and tools
    in children, and the children's left aIPS voxels do so in adults.
  source: Results, Experiment 2, paragraph 5; Figure 2D
  quote: the right pITG voxels extracted from adults reached significance in children for the shape versus
    face, houses, and tools. Conversely, the left aIPS voxels extracted in children reached significance
    in adults
  criterion: The shape1 contrast in children within the adult right pITG cluster, and in adults within
    the children's left aIPS cluster, by t-tests across participants. Neither text nor code says how
    voxels were reduced here; readings O5. Reproduced when both have p < 0.05 in the positive
    direction; partially reproduced when one has.
  depends_on:
  - loc-adults-aips-pitg
  - loc-children-aips
  datasets:
  - openneuro-ds006010
- id: loc-cluster-table
  statement: The significant clusters of the single shape contrast have the peaks listed in Appendix 1,
    table 1, four in adults and six in children.
  source: Appendix 1, table 1
  inferred: The coordinates, peak values and volumes are printed only in the table; no sentence states
    them.
  statistics:
  - about: the four adult clusters, and the children's aIPS and ventral clusters
    test: cluster-mass permutation test, whole brain
    p: 0.01
    p_relation: "<"
    corrected: whole-brain cluster correction
  - about: children, positive clusters at (-12.5, -76.5, -48.5) and (21.5, -80.5, -46.5)
    test: cluster-mass permutation test, whole brain
    p: 0.01
    corrected: whole-brain cluster correction
  expected:
  - quantity: adults, peak at (51.5, -54.5, -8.5)
    value: 5.12
    tolerance: 0.51
    unit: peak t
  - quantity: adults, peak at (35.5, -48.5, 55.5)
    value: 4.93
    tolerance: 0.49
    unit: peak t
  - quantity: adults, peak at (39.5, -76.5, -12.5)
    value: -6.33
    tolerance: 0.63
    unit: peak t
  - quantity: adults, peak at (-34.5, -70.5, -10.5)
    value: -5.92
    tolerance: 0.59
    unit: peak t
  - quantity: children, peak at (-12.5, -76.5, -48.5)
    value: 5.51
    tolerance: 0.55
    unit: peak t
  - quantity: children, peak at (55.5, -24.5, 45.5)
    value: 5.0
    tolerance: 0.5
    unit: peak t
  - quantity: children, peak at (21.5, -80.5, -46.5)
    value: 4.9
    tolerance: 0.49
    unit: peak t
  - quantity: children, peak at (-42.5, -38.5, 35.5)
    value: 4.9
    tolerance: 0.49
    unit: peak t
  - quantity: children, peak at (21.5, -94.5, -8.5)
    value: -6.34
    tolerance: 0.63
    unit: peak t
  - quantity: children, peak at (-24.5, -98.5, -8.5)
    value: -6.17
    tolerance: 0.62
    unit: peak t
  criterion: M1 to M3 (shape1) and M5. Clusters are matched to the table by sign and O10. Reproduced when
    at least 8 of the 10 have a significant match whose peak value is within tolerance, under one
    reading of O1, O3 and O10; partially reproduced when at least 5 have a significant match, whatever
    its value. Volumes (adults 4.4, 7.2, 51.4, 42; children 3.9, 8.3, 4.4, 6.4, 40.1, 55.3, printed
    as cm2 and meant as cm3, as the code's label has it) are reported beside the new ones.
  datasets:
  - openneuro-ds006010
- id: loc-including-chinese
  statement: Adding Chinese characters to the comparison categories gives the same list of significant
    clusters in both age groups.
  source: Appendix 1, fMRI contrasts for geometric shape in the visual localizer; Figure 2, figure
    supplement 2B
  quote: including them gave virtually identical results ... identical list of cluster-level corrected
    clusters at the p < 0.05 level in both age groups
  criterion: M1 to M3 and M5 with shape1b in place of shape1, in each age group. Reproduced when every
    significant cluster of one contrast overlaps one of the same sign in the other, in both groups;
    partially reproduced when in one group, or when one cluster in all is unmatched.
  depends_on:
  - loc-ventral-reduction
  - loc-adults-aips-pitg
  - loc-children-aips
  datasets:
  - openneuro-ds006010
- id: loc-number-rois-respond-to-shapes
  statement: Numbers activate a left IPS cluster more than words in adults, the right IPS cluster falls
    short of significance (p = 0.18), and both regions respond more to geometric shapes than to other
    visual categories.
  source: Results, Experiment 2, paragraph 4
  quote: This contrast identified a left IPS cluster (p < 0.05), while the symmetrically identified cluster
    in right IPS did not reach significance at the whole-brain level (p = 0.18). In both cases, however,
    the ROI was also significantly more activated by geometric shapes than other visual categories.
  statistics:
  - about: numbers over words, left IPS cluster
    test: cluster-mass permutation test, whole brain
    p: 0.05
    p_relation: "<"
    corrected: whole-brain cluster correction
  - about: numbers over words, right IPS cluster
    test: cluster-mass permutation test, whole brain
    p: 0.18
    corrected: whole-brain cluster correction
  criterion: M1 to M3 (number) and M5 in adults give the two IPS clusters, the right one at voxel
    p < 0.001 without correction. Shape responses in them by M6 and a one-tailed t-test. The code
    tests three contrasts in adults and in children, and the text does not say which it reports.
    Readings are (a) shape1 in adults; (b) 2*shape1 + 2*shape3 - (face + tool + house + Chinese) in
    adults. Children are reported beside them. Reproduced when the left cluster is significant, the
    right is not, and both ROIs respond more to shapes at p < 0.05; partially reproduced when a
    shape response holds in only one ROI, or the right cluster is significant too.
  datasets:
  - openneuro-ds006010
- id: loc-published-math-rois
  statement: In six ROIs of the published math-responsive network (bilateral IPS, MFG and pITG), single
    shapes activate more than faces, houses and tools in adults and children, except in the left pITG of
    children (p = 0.09).
  source: Results, Experiment 2, paragraph 6; Figure 2, figure supplement 4D
  quote: In all ROIs, in both adults and children, the average geometric shape contrast was significant at
    the p < 0.05 level, except for the left posterior ITG in children (p = 0.09).
  statistics:
  - about: the eleven other ROI and age group tests
    test: one-tailed t-test (code)
    p: 0.05
    p_relation: "<"
    n: 20 adults, 22 children
  - about: left pITG in children
    test: one-tailed t-test (code)
    p: 0.09
    n: 22 children
  criterion: The six masks in fMRI/05_plot_betas/ROIs, from Amalric and Dehaene, 2016, are outside data.
    M6 with the shape1 contrast (fMRI/05_plot_betas/extract_betas_rois.py), one-tailed t-tests.
    Reproduced when the eleven tests have p < 0.05 and the left pITG in children does not; partially
    reproduced when at least eight of the eleven do. "Average contrast" may also be read as the mean
    over the mask, reading (b) of O5.
  data: with_inputs
  datasets:
  - openneuro-ds006010
- id: loc-number-shape-pattern-similarity
  statement: In adults, activity patterns for numbers are closer to those for geometric shapes than to those
    for other categories in the left IPS, right ITG and both ventral ROIs, and not significantly in the
    right IPS; in children only the ventral ROIs show it.
  source: Results, Experiment 2, paragraph 6
  quote: in adults, in four of our five ROIs, the activations to geometric shapes were indeed more similar to
    numbers than to other categories (p < 0.05 in lIPS, rITG, and bilateral ventral ROIs, p = 0.17 in
    rIPS). In children, the pattern of similarity was too noisy to be conclusive for bilateral IPS or the
    ITG, but the finding remained significant in bilateral ventral areas (both p < 0.05).
  statistics:
  - about: adults, left IPS, right ITG and both ventral ROIs
    test: one-tailed paired t-test (code)
    p: 0.05
    p_relation: "<"
    n: 20 adults
  - about: adults, right IPS
    test: one-tailed paired t-test (code)
    p: 0.17
    n: 20 adults
  - about: children, both ventral ROIs
    test: one-tailed paired t-test (code)
    p: 0.05
    p_relation: "<"
    n: 22 children
  criterion: Crossnobis distances across runs between the eight conditions over all voxels of the five adult
    shape1 clusters, the left IPS one being the uncorrected cluster (fMRI/08_rsa_localizer). For each
    participant the distance from numbers to shapes minus the mean distance from numbers to the
    others, tested below zero. Shapes are (a) the mean of shape1 and shape3, as the code has it, or
    (b) shape1 alone; the others are words, Chinese characters, faces, houses and tools. Children are
    tested in the adult ROIs, as the code has it. Reproduced when adults have p < 0.05 in the four
    ROIs and not in the right IPS, and children have p < 0.05 in both ventral ROIs and in no other.
    Partially reproduced when adults have it in at least two of the four. Reading O4.
  depends_on:
  - loc-ventral-reduction
  - loc-adults-aips-pitg
  - loc-adults-left-aips-subthreshold
  datasets:
  - openneuro-ds006010
- id: loc-three-shapes-over-words-numbers
  statement: Rows of three shapes activate no region more than words and numbers at the whole-brain level in
    either age group, nor do they in the aIPS and pITG ROIs of the single shape contrast.
  source: Appendix 1, fMRI contrasts for geometric shape in the visual localizer
  quote: no positive cluster was significant at the whole-brain cluster-level corrected p < 0.05 level in
    either age group; additionally, none of the regions of interest (ROIs) identified in the single shape
    contrast was significant for this contrast
  statistics:
  - about: left aIPS, adults
    test: one-tailed t-test (code)
    p: 0.975
  - about: left aIPS, children
    test: one-tailed t-test (code)
    p: 0.389
  - about: right aIPS, adults and children
    test: one-tailed t-test (code)
    p: 0.09
  - about: right pITG, adults
    test: one-tailed t-test (code)
    p: 0.13
  - about: right pITG, children
    test: one-tailed t-test (code)
    p: 0.362
  criterion: A claim of absence. M1 to M3 (shape3b) and M5 in each group, and the same contrast in the
    adult left aIPS, right aIPS and right pITG clusters by M6, one-tailed (beta_plot.R). Reproduced
    when no positive cluster has corrected p < 0.05 and none of the six ROI tests has p < 0.05; not
    reproduced when any does.
  depends_on:
  - loc-adults-aips-pitg
  - loc-adults-left-aips-subthreshold
  datasets:
  - openneuro-ds006010
- id: loc-three-shapes-over-words
  statement: Against words alone, rows of three shapes give no whole-brain cluster, but activate the right aIPS
    and right pITG ROIs in adults and in children, and not the left aIPS.
  source: Appendix 1, fMRI contrasts for geometric shape in the visual localizer
  quote: while the left aIPS still did not reach significance at the p < 0.05 level (p = 0.71 in adults, p =
    0.30 in children), both the right aIPS and the right pITG reached significance (aIPS right
  statistics:
  - about: left aIPS, adults
    test: one-tailed t-test (code)
    p: 0.71
  - about: left aIPS, children
    test: one-tailed t-test (code)
    p: 0.3
  - about: right aIPS, adults
    test: one-tailed t-test (code)
    p: 0.001
    p_relation: "<"
  - about: right aIPS, children
    test: one-tailed t-test (code)
    p: 0.014
  - about: right pITG, adults
    test: one-tailed t-test (code)
    p: 0.008
  - about: right pITG, children
    test: one-tailed t-test (code)
    p: 0.046
  criterion: M1 to M3 (shape3) and M5 in each group, and the same contrast in the three adult ROIs by M6,
    one-tailed. Reproduced when no whole-brain cluster has corrected p < 0.05, the right aIPS and
    right pITG have p < 0.05 in both groups and the left aIPS in neither. Partially reproduced when
    at least two of the four right-hemisphere tests have p < 0.05.
  depends_on:
  - loc-adults-aips-pitg
  - loc-adults-left-aips-subthreshold
  datasets:
  - openneuro-ds006010
- id: loc-vwfa
  statement: VWFA voxels respond more to French words than to Chinese characters in both age groups, and no
    more to geometric shapes than to Chinese characters or faces.
  source: Appendix 1, Additional ROI analysis of the ventral pathway, paragraph 3; Figure 2, figure
    supplement 3
  quote: voxels are indeed responsive to written words in the participants' language (French), more than to
    an unknown language (Chinese), in both adults and children (paired t -tests, p < 0.001 in adults, p =
    0.003 in children) ... geometric shapes, whether presented alone or in a string of 3, did not elicit a
    strong response, indeed no stronger than non-preferred categories such as Chinese characters or faces
    (p = 0.37 in adults, p = 0.057 in children on a one-tailed paired t -test)
  statistics:
  - about: words against Chinese characters, adults
    test: paired t-test
    p: 0.001
    p_relation: "<"
    n: 20 adults
  - about: words against Chinese characters, children
    test: paired t-test
    p: 0.003
    n: 22 children
  - about: shapes against Chinese characters and faces, adults
    test: one-tailed paired t-test
    p: 0.37
    n: 20 adults
  - about: shapes against Chinese characters and faces, children
    test: one-tailed paired t-test
    p: 0.057
    n: 22 children
  criterion: The adult word cluster (M3, M5) at the VWFA, near (-45, -57, -14) as in the code, values by M6.
    One-tailed t-tests of word - Chinese and of (shape1 + shape3)/2 - (face + Chinese)/2
    (beta_plot.R). Reproduced when the first has p < 0.05 in both groups and the second in neither;
    partially reproduced when this holds in one group.
  datasets:
  - openneuro-ds006010
- id: loc-ffa-tool-no-shape-preference
  statement: In the right FFA and in the bilateral tool-responsive ROIs, geometric shapes evoke a low response
    like that of the other non-preferred categories.
  source: Appendix 1, Additional ROI analysis of the ventral pathway, paragraphs 4 and 5; Figure 2, figure
    supplement 3
  quote: the responses to geometric shapes were not significantly different from those to other visual
    categories ... these voxels elicit activations that were essentially equal across all non-preferred
    visual categories, with geometric shapes being no exception
  criterion: A claim of absence for which neither text nor code gives the test. Values by M6 in the adult
    face cluster near (40, -55, -14) and the adult left and right tool clusters crossing z = -14.
    Paired two-tailed t-tests, in each age group, of (a) shape1 or (b) the mean of shape1 and shape3
    against the mean of the other non-preferred categories. In the FFA those are houses, tools, words,
    numbers and Chinese characters. In the tool ROIs houses, and words and numbers on the right, are
    left out, as the paper says they differ. Reproduced when no test has p < 0.05 under either
    reading; the sizes of the differences are given either way.
  datasets:
  - openneuro-ds006010
- id: loc-ppa-no-shape-preference
  statement: House-responsive parahippocampal ROIs respond no more to geometric shapes than to faces, in both
    hemispheres and both age groups.
  source: Appendix 1, Additional ROI analysis of the ventral pathway, paragraph 6; Figure 2, figure
    supplement 3
  quote: geometric shapes did not activate these clusters more than other visual categories such as faces
    (both hemispheres, both age groups have p > 0.05 in one-tailed paired t -tests)
  statistics:
  - about: shapes against faces, each hemisphere and age group
    test: one-tailed paired t-test
    p: 0.05
    p_relation: ">"
    n: 20 adults, 22 children
  criterion: A claim of absence. The adult left and right house clusters crossing z = -14, values by M6, and a
    one-tailed t-test of (shape1 + shape3)/2 - face (beta_plot.R) in each group. Reproduced when none
    of the four tests has p < 0.05; not reproduced when any has.
  datasets:
  - openneuro-ds006010
# ---------------------------------------------------------------- Experiment 3, intruder task in fMRI
- id: int-above-chance
  statement: Adults and children find the intruder's side better than chance in the scanner.
  source: Appendix 1, Intruder task during fMRI
  quote: both age groups performed better than chance (all p < 0.001) at detecting the intruder
  statistics:
  - about: adults easy, adults hard, children easy
    test: t-test against 0.5 (code)
    p: 0.001
    p_relation: "<"
  criterion: For each participant the error rate per shape, trials without a response left out, averaged over
    shapes, and a two-tailed t-test against 0.5 (fMRI/00_behavior/fMRI_behavior.Rmd). Reproduced when
    the error is below 0.5 at p < 0.001 in all three conditions; partially reproduced when in one or
    two, or at p < 0.05.
  datasets:
  - openneuro-ds006010
- id: int-response-times
  statement: Mean response times in the scanner are 1.03 s in adults and 1.36 s in children in the easy
    version, and 0.79 s in adults in the hard version.
  source: Appendix 1, Intruder task during fMRI
  quote: with an average response time of 1.03 s in adults, 1.36 s in children, for the easy condition, and
    0.79 s in adults in the hard condition
  expected:
  - quantity: mean response time, adults, easy
    value: 1.03
    tolerance: 0.103
    unit: s
  - quantity: mean response time, children, easy
    value: 1.36
    tolerance: 0.136
    unit: s
  - quantity: mean response time, adults, hard
    value: 0.79
    tolerance: 0.079
    unit: s
  criterion: Response time from stimulus onset, averaged over trials per shape, then shapes, then
    participants, correct and wrong trials alike (fMRI_behavior.Rmd). Reproduced when all three are
    within tolerance; partially reproduced when one or two are.
  datasets:
  - openneuro-ds006010
- id: int-shape-effect
  statement: The reference shape changes both error rates and response times in the scanner.
  source: Appendix 1, Intruder task during fMRI
  quote: Both error rates and response times are modulated by the reference shape (all p < 0.001)
  statistics:
  - about: effect of shape on error rate and on response time, each group and condition
    test: repeated-measures ANOVA (code)
    p: 0.001
    p_relation: "<"
  criterion: A repeated-measures ANOVA with shape within participants and no sphericity correction
    (fMRI_behavior.Rmd, given there for errors and applied alike to response times), for adults easy,
    adults hard and children. Reproduced when all six have p < 0.001; partially reproduced when at
    least three have.
  datasets:
  - openneuro-ds006010
- id: int-regularity-correlation
  statement: Errors and response times in the scanner increase as shapes get less regular, following the error
    rates of an earlier online intruder task, in adults and in children.
  source: Results, Experiment 3, paragraph 1; Figure 3B; Appendix 1, Intruder task during fMRI
  quote: Behavior in the fMRI scanner was significantly correlated with an empirical measure of geometric
    regularity measured with an online intruder detection task
  statistics:
  - about: errors and response times against online error rates
    test: linear regression over shapes (code)
    p: 0.05
    p_relation: "<"
  criterion: The mean over participants for each shape is regressed on the online error rates of M4, over six
    shapes (easy) or eight (hard), for errors and response times, in adults easy, adults hard and
    children (fMRI_behavior.Rmd). Reproduced when all six slopes are positive with p < 0.05;
    partially reproduced when the error slopes for the easy task are, in adults or in children.
  data: with_inputs
  datasets:
  - openneuro-ds006010
- id: int-hard-version-two-shapes
  statement: In the hard version, adult errors follow regularity (r2 = 0.63) only because of the square and
    rectangle; without them the correlation is gone in the hard version (r2 = 0.35, p = 0.22) and stays in
    the easy one.
  source: Methods, MRI acquisition parameters
  quote: While the overall performance still shows a correlation with complexity ( r ² = 0.63, p < 0.02), it was
    entirely driven by two shapes, the square and the rectangle
  statistics:
  - about: hard version, all shapes
    test: linear regression over shapes (code)
    statistic: r2 = 0.63
    p: 0.02
    p_relation: "<"
    n: 8 shapes
  - about: hard version without square and rectangle
    test: linear regression over shapes (code)
    statistic: r2 = 0.35
    p: 0.22
    n: 6 shapes
  expected:
  - quantity: r2, hard version, all shapes
    value: 0.63
    tolerance: 0.063
    unit: r2
  - quantity: r2, hard version, without square and rectangle
    value: 0.35
    tolerance: 0.035
    unit: r2
  criterion: The error regression of int-regularity-correlation in adults, with and without the two shapes.
    Reproduced when both r2 are within tolerance, the first has p < 0.05 and the second does not, and
    the easy version without the two shapes (four left) keeps p < 0.05. Partially reproduced when
    only the significance pattern in the hard version holds.
  data: with_inputs
  datasets:
  - openneuro-ds006010
- id: int-regularity-network-adults
  statement: In adults, activity rises with decreasing regularity in a bilateral dorsal network (occipito-parietal,
    middle frontal, anterior insula, anterior cingulate) and falls in the posterior cingulate.
  source: Results, Experiment 3, paragraph 1; Figure 3C
  quote: this contrast identified a broad bilateral dorsal network including occipito-parietal, middle frontal,
    anterior insula, and anterior cingulate cortices, with accompanying deactivation in posterior cingulate
  statistics:
  - about: clusters shown in Figure 3C
    test: cluster-mass permutation test, whole brain
    p: 0.05
    p_relation: "<"
    corrected: whole-brain cluster correction
    n: 20 adults
  criterion: M1, M2, the contrast of M4 and M5 on the easy task in adults. Reproduced when significant positive
    clusters cover part of the occipito-parietal cortex, middle frontal gyrus and anterior insula on
    both sides and the anterior cingulate, and a significant negative cluster covers part of the
    posterior cingulate (regions by O10). Partially reproduced when the occipito-parietal cortex and
    at least one other region are found. The number of significant clusters is reported beside the 14
    of the paper (Results, Experiment 3, paragraph 2). Readings O1 and O3.
  data: with_inputs
  datasets:
  - openneuro-ds006010
- id: int-regularity-children-vmpfc
  statement: In children the whole-brain correlation with regularity gives a single significant cluster, in the
    ventromedial prefrontal cortex (p = 0.012).
  source: Results, Experiment 3, paragraph 2; Figure 2, figure supplement 2C
  quote: The correlation of brain activity with regularity at the whole-brain level yielded a single significant
    cluster ... with the single significant whole-brain, cluster corrected significant cluster (p = 0.012) in
    the ventromedial prefrontal cortex
  statistics:
  - test: cluster-mass permutation test, whole brain
    p: 0.012
    corrected: whole-brain cluster correction
  criterion: As int-regularity-network-adults, in children. Reproduced when exactly one cluster has corrected
    p < 0.05 and it lies in the ventromedial prefrontal cortex; partially reproduced when that one is
    found with others. Its sign, not stated in the text, is reported. Readings O1 to O3.
  data: with_inputs
  datasets:
  - openneuro-ds006010
- id: int-adult-rois-in-children
  statement: Of the 14 ROIs that follow regularity in adults, only the posterior cingulate does so in children
    after correction (p = 0.049); the left precentral gyrus (positive) and a dorsolateral prefrontal ROI
    (negative) are close (both p = 0.06).
  source: Results, Experiment 3, paragraph 2; Figure 3C, side panels
  quote: after correcting for multiple comparisons across the 14 ROIs, only the posterior cingulate was
    significant (p = 0.049), though two clusters were close to significance, both with p = 0.06
  statistics:
  - about: posterior cingulate
    test: one-tailed test on the regularity slope
    p: 0.049
    corrected: 14 ROIs
  - about: left precentral gyrus, and dorsolateral prefrontal cortex
    test: one-tailed test on the regularity slope
    p: 0.06
    corrected: 14 ROIs
  criterion: The significant adult clusters of int-regularity-network-adults, values of each shape in children by
    M6 with the contrast of M4. A mixed model of the values on the online error rate, with random
    intercept and slope by child, the two-tailed p of the slope halved and multiplied by the number
    of ROIs (beta_plot.R; sub-308 left out). Reproduced when the posterior cingulate has corrected
    p < 0.05 in the adults' direction and no other ROI has; partially reproduced when it has with
    others, or when it has the smallest p and falls short.
  data: with_inputs
  depends_on:
  - int-regularity-network-adults
  datasets:
  - openneuro-ds006010
- id: int-localizer-rois-difficulty
  statement: All ROIs of the localizer's shape contrast respond more to less regular shapes in the intruder task in
    adults, and none significantly in children.
  source: Results, Experiment 3, paragraph 2
  quote: Testing the ROIs identified in the visual localizer showed that they all exhibited a positive geometric
    difficulty effect in adults (all p < 0.05), but did not reach significance in children
  statistics:
  - about: each localizer ROI, adults
    test: mixed-effects regression on online error rate (code)
    p: 0.05
    p_relation: "<"
  criterion: The five adult shape1 clusters of the localizer (right and left aIPS, right pITG, two ventral; the
    left aIPS at the uncorrected threshold), voxels chosen by M6 with the localizer contrast, values
    from the easy intruder task, and the mixed model of int-adult-rois-in-children with its
    two-tailed p uncorrected (beta_plot.R). Reproduced when all five slopes are positive with p < 0.05
    in adults and none has p < 0.05 in children; partially reproduced when at least three are in
    adults.
  data: with_inputs
  depends_on:
  - loc-ventral-reduction
  - loc-adults-aips-pitg
  - loc-adults-left-aips-subthreshold
  datasets:
  - openneuro-ds006010
- id: rsa-fmri-cnn-adults
  statement: In adults the CNN model predicts the similarity of activity patterns in lateral occipital cortex of both
    hemispheres.
  source: Results, Experiment 3, paragraph 1; Figure 3D; Appendix 1, table 2
  quote: In adults, the CNN encoding model predicted neural similarity in bilateral lateral occipital clusters
  statistics:
  - about: left lateral occipital cluster at (-48.5, -82.5, -0.5)
    test: cluster-mass permutation test, one-tailed, whole brain
    p: 0.01
    p_relation: "<"
    corrected: whole-brain cluster correction
  - about: right lateral occipital cluster at (45.5, -80.5, -2.5)
    test: cluster-mass permutation test, one-tailed, whole brain
    p: 0.03
    corrected: whole-brain cluster correction
  criterion: M1, M2, M7 and M8 on the easy task in adults. Reproduced when significant CNN clusters match both peaks
    by O10; partially reproduced when one does. Readings O1, O3, O4 and O10.
  data: with_inputs
  datasets:
  - openneuro-ds006010
- id: rsa-fmri-geometric-adults
  statement: In adults the geometric feature model predicts pattern similarity in a large set of occipito-parietal,
    superior prefrontal and right dorsolateral prefrontal clusters, and in the calcarine cortex.
  source: Results, Experiment 3, paragraph 1; Figure 3D; Appendix 1, table 2
  quote: the geometric feature model yielded a large set of clusters in occipito-parietal, superior prefrontal, and
    right dorsolateral prefrontal cortex. The calcarine cortex was also engaged
  statistics:
  - about: the clusters with peaks at (-0.5, 13.5, 49.5), (-22.5, -54.5, 51.5) and (-14.5, -66.5, 5.5)
    test: cluster-mass permutation test, one-tailed, whole brain
    p: 0.01
    p_relation: "<"
    corrected: whole-brain cluster correction
  criterion: M1, M2, M7 and M8 on the easy task in adults. Reproduced when significant clusters cover part of each of
    four regions (occipito-parietal, superior prefrontal, right dorsolateral prefrontal, calcarine),
    by O10; partially reproduced when the occipito-parietal cortex or the superior prefrontal cortex
    is among those found. Readings O1, O3 and O4.
  data: with_inputs
  datasets:
  - openneuro-ds006010
- id: rsa-fmri-overlap
  statement: Both models have overlapping voxels in the anterior cingulate and the right premotor cortex in adults.
  source: Results, Experiment 3, paragraph 1; Figure 3D
  quote: Both CNN encoding and geometric feature models had overlapping voxels in anterior cingulate and right
    premotor cortex
  criterion: The voxels in significant clusters of both models, from rsa-fmri-cnn-adults and
    rsa-fmri-geometric-adults. Reproduced when some lie in the anterior cingulate and some in the
    right premotor cortex (O10); partially reproduced when in one of them.
  data: with_inputs
  depends_on:
  - rsa-fmri-cnn-adults
  - rsa-fmri-geometric-adults
  datasets:
  - openneuro-ds006010
- id: rsa-fmri-cluster-table
  statement: The significant RSA clusters in adults have the peaks listed in Appendix 1, table 2, ten for the geometric
    feature model and seven for the CNN model.
  source: Appendix 1, table 2
  inferred: The coordinates, peak values and volumes are printed only in the table; no sentence states them.
  expected:
  - quantity: geometric features, peak at (-0.5, 13.5, 49.5)
    value: 5.4
    tolerance: 0.54
    unit: peak t
  - quantity: geometric features, peak at (-22.5, -54.5, 51.5)
    value: 5.38
    tolerance: 0.54
    unit: peak t
  - quantity: geometric features, peak at (-14.5, -66.5, 5.5)
    value: 5.28
    tolerance: 0.53
    unit: peak t
  - quantity: geometric features, peak at (31.5, 31.5, -8.5)
    value: 4.86
    tolerance: 0.49
    unit: peak t
  - quantity: geometric features, peak at (-26.5, -2.5, 49.5)
    value: 4.79
    tolerance: 0.48
    unit: peak t
  - quantity: geometric features, peak at (-8.5, -72.5, -38.5)
    value: 4.62
    tolerance: 0.46
    unit: peak t
  - quantity: geometric features, peak at (-34.5, 23.5, 5.5)
    value: 4.15
    tolerance: 0.42
    unit: peak t
  - quantity: geometric features, peak at (-10.5, 71.5, 3.5)
    value: 4.03
    tolerance: 0.4
    unit: peak t
  - quantity: geometric features, peak at (-46.5, -0.5, 33.5)
    value: 3.88
    tolerance: 0.39
    unit: peak t
  - quantity: geometric features, peak at (21.5, -98.5, -6.5)
    value: 3.72
    tolerance: 0.37
    unit: peak t
  - quantity: CNN encoding, peak at (23.5, -14.5, 57.5)
    value: 5.4
    tolerance: 0.54
    unit: peak t
  - quantity: CNN encoding, peak at (-48.5, -82.5, -0.5)
    value: 4.96
    tolerance: 0.5
    unit: peak t
  - quantity: CNN encoding, peak at (-30.5, -80.5, 25.5)
    value: 4.55
    tolerance: 0.46
    unit: peak t
  - quantity: CNN encoding, peak at (1.5, 21.5, 45.5)
    value: 4.54
    tolerance: 0.45
    unit: peak t
  - quantity: CNN encoding, peak at (27.5, 33.5, 5.5)
    value: 4.51
    tolerance: 0.45
    unit: peak t
  - quantity: CNN encoding, peak at (45.5, -80.5, -2.5)
    value: 4.38
    tolerance: 0.44
    unit: peak t
  - quantity: CNN encoding, peak at (53.5, 13.5, 31.5)
    value: 4.05
    tolerance: 0.41
    unit: peak t
  criterion: M1, M2, M7 and M8 on the easy task in adults, clusters matched by model and O10. Reproduced when at least
    13 of the 17 have a significant match whose peak value is within tolerance, under one reading of
    O1, O3, O4 and O10; partially reproduced when at least 9 have a significant match, whatever its
    value. Volumes (geometric 64.4, 13.6, 6.1, 2.2, 5.3, 7, 3.2, 1.9, 1.6, 2.3; CNN 2.4, 4.4, 2.9,
    3.8, 3.7, 2.2, 3.9) are reported beside the new ones.
  data: with_inputs
  datasets:
  - openneuro-ds006010
- id: rsa-fmri-children
  statement: In children the CNN model predicts pattern similarity in a right lateral occipital cluster (p = 0.019), its
    left counterpart is close (p = 0.062), and the geometric feature model gives no significant cluster.
  source: Results, Experiment 3, paragraph 2; Figure 2, figure supplement 2D; Appendix 1, table 2
  quote: no cluster associated with the geometric feature model reached significance at the whole-brain level ...
    However, a right lateral occipital cluster was significantly captured by the CNN encoding model in children
    (p = 0.019) and its symmetrical counterpart was close to the significance threshold (p = 0.062)
  statistics:
  - about: CNN model, right lateral occipital
    test: cluster-mass permutation test, one-tailed, whole brain
    p: 0.019
    corrected: whole-brain cluster correction
  - about: CNN model, left lateral occipital
    test: cluster-mass permutation test, one-tailed, whole brain
    p: 0.062
    corrected: whole-brain cluster correction
  criterion: As rsa-fmri-cnn-adults, in children with two usable runs. Reproduced when a significant CNN cluster
    matches (43.5, -82.5, 11.5) by O10 and no geometric cluster has corrected p < 0.05; partially
    reproduced when one of the two holds. The left cluster at (-22.5, -84.5, 11.5) and its p are
    reported. Readings O1, O3, O4 and O10.
  data: with_inputs
  datasets:
  - openneuro-ds006010
- id: rsa-fmri-skeleton
  statement: Of two skeleton models, the optimal alignment one gives no significant fMRI cluster in either age group, and
    the structural one gives, in adults only, bilateral visual clusters and a right premotor cluster.
  source: Results, Skeleton models, paragraph 3; Figure 3, figure supplement 1
  quote: the first method based on optimal alignment and rotation did not elicit any significant cluster in either
    population. In adults, but not in children, the second method based on the structure of the skeletons
    significantly correlated with bilateral clusters in the visual cortex, as well as a significant cluster in the
    right premotor cortex
  statistics:
  - about: clusters of the second method in adults
    test: cluster-mass permutation test, one-tailed, whole brain
    p: 0.05
    p_relation: "<"
    corrected: whole-brain cluster correction
  criterion: M1, M2, M7 and M8 with the two skeleton matrices, in adults and in children. Reproduced when the first
    method gives no significant cluster in either group and the second gives clusters in visual cortex
    on both sides and in right premotor cortex in adults and none in children. Partially reproduced
    when the second method gives a visual cluster in adults and one other part fails. Readings O1, O3
    and O4.
  data: with_inputs
  datasets:
  - openneuro-ds006010
- id: rsa-fmri-dino
  statement: The DINOv2 model predicts pattern similarity over a distributed set of areas in adults that overlaps the
    union of those of the CNN and geometric feature models, and in the right visual cortex in children.
  source: Results, Vision transformers and larger neural networks, paragraph 3; Figure 3, figure supplement 1
  quote: In fMRI in adults, a distributed set of cortical areas was significantly correlated with the DINO model, and
    these areas overlapped with the union of the areas predicted by both of our original models. In children,
    DINOv2 elicited a significant cluster in the right visual cortex, in areas overlapping with the areas
    activated by the CNN model in children.
  criterion: M1, M2, M7 and M8 with the DINOv2 matrix. Reproduced when adults have at least two significant clusters,
    most of whose voxels lie in the union of the two original models' clusters or which touch both
    models' clusters, and children have a significant cluster in right visual cortex that overlaps
    their CNN cluster. The paper gives no measure of overlap; the two readings are those just named,
    and the fraction is reported. Partially reproduced when one age group holds.
  data: with_inputs
  depends_on:
  - rsa-fmri-cnn-adults
  - rsa-fmri-geometric-adults
  - rsa-fmri-children
  datasets:
  - openneuro-ds006010
# ---------------------------------------------------------------- Experiment 4, MEG
- id: meg-oddball-decoding
  statement: A decoder trained on all shapes tells oddball from reference shapes above chance from MEG signals, for each
    shape, with a peak at 428 ms.
  source: Results, Experiment 4, paragraph 1; Figure 4B, left
  quote: Overall, the decoder performed above chance level, reaching a peak at 428 ms, indicating the presence of brain
    responses specific to intruders.
  expected:
  - quantity: time of the highest mean decoding performance
    value: 428
    tolerance: 42.8
    unit: ms
  criterion: M9 and M10. The peak is that of the AUC averaged over shapes and participants. The paper names no test
    against chance; the cluster permutation test of M10 on AUC - 0.5 is used, for the mean over shapes
    and for each shape. Reproduced when the mean is above chance in a significant cluster, the peak
    is within tolerance, and each of the 11 shapes has a significant cluster. Partially reproduced
    when the mean is above chance and either other part fails. Readings O7 and O8.
  datasets:
  - openneuro-ds006012
- id: meg-decoding-regularity
  statement: Oddballs are decoded better among more regular shapes, in a cluster that starts around 160 ms and peaks at
    432 ms.
  source: Results, Experiment 4, paragraph 1; Figure 4B, middle
  quote: a regression of decoding performance on geometrical regularity yielded a significant spatiotemporal cluster of
    activity, which first became significant around ~160 ms and peaked at 432 ms
  statistics:
  - about: correlation of decoding with regularity, cluster over time
    test: cluster permutation test across participants, one-tailed
    p: 0.05
    p_relation: "<"
    corrected: cluster correction over time
    n: 20 participants
  expected:
  - quantity: time of the highest mean correlation with regularity
    value: 432
    tolerance: 43.2
    unit: ms
  - quantity: start of the significant cluster
    value: 160
    tolerance: 50
    unit: ms
  criterion: M9 and M10. Reproduced when a significant positive cluster (p < 0.05) contains the peak and both times are
    within tolerance; partially reproduced when there is such a cluster and a time is off. The start
    is given as approximate, so its tolerance is half the 100 ms averaging window. Readings O6 to O8.
  data: with_inputs
  datasets:
  - openneuro-ds006012
- id: meg-outlier-latency
  statement: The oddball response comes earlier for more regular shapes.
  source: Results, Experiment 4, paragraph 1
  quote: correlation between geometric regularity and the latency when average decoding performance first exceeded 57%
    correct; one-tailed t -test of each participant's regression slope against 0
  statistics:
  - about: slope of latency on regularity
    test: one-tailed t-test across participants
    statistic: t = -1.83
    p: 0.041
    n: 20 participants
  expected:
  - quantity: t of the slopes against zero
    value: -1.83
    tolerance: 0.183
    unit: t
  criterion: From the AUCs of M10, for each participant and shape the first time between 0 and 800 ms with AUC above
    0.57; shapes that never reach it are left out. Each participant's latencies are regressed on
    regularity (1 minus the online error rate) and the slopes tested below zero
    (MEG/01_decoding/02_decoding_lag.py). Reproduced when the mean slope is negative with one-tailed
    p < 0.05; partially reproduced when negative with p < 0.1. The t value is reported and does not
    decide. Readings O7 and O8.
  data: with_inputs
  datasets:
  - openneuro-ds006012
- id: meg-decoding-separate-training
  statement: The regularity effect on oddball decoding is also found when a separate decoder is trained for each shape.
  source: Results, Experiment 4, paragraph 1; Figure 4C
  quote: The same effect was found when training separate outlier decoders for each shape
  statistics:
  - about: correlation of decoding with regularity, cluster over time
    test: cluster permutation test across participants, one-tailed
    p: 0.05
    p_relation: "<"
    corrected: cluster correction over time
    n: 20 participants
  criterion: M9 and M10 with 11 decoders, each trained and tested on one shape with the same six splits
    (scripts/msm/_03_sliding_estimator_ref_out_per_shape.py). Reproduced when a significant positive
    cluster is found after stimulus onset; its times are reported. Readings O6 to O8. The p is the
    threshold of the cluster test in the Methods.
  data: with_inputs
  datasets:
  - openneuro-ds006012
- id: meg-rsa-cnn-early
  statement: The CNN model correlates with MEG pattern similarity in an early cluster, about 60 to 320 ms, peaking at 84 ms.
  source: Results, Experiment 4, paragraph 2; Figure 4D
  quote: An early cluster (observed cluster extent at approximately 60–320 ms, peak at 84 ms; p < 0.001) showed a
    significant correlation of the CNN encoding model on brain similarity.
  statistics:
  - test: cluster permutation test across participants, one-tailed
    p: 0.001
    p_relation: "<"
    corrected: cluster correction over time
    n: 20 participants
  expected:
  - quantity: time of the highest mean correlation with the CNN model
    value: 84
    tolerance: 8.4
    unit: ms
  criterion: M8, M9 and M11. Reproduced when a cluster with p < 0.05 contains the peak, the peak is within tolerance
    and the cluster overlaps 60 to 320 ms for more than half of that range. Partially reproduced when
    there is a significant cluster before 320 ms and another part fails. The bounds are compared and
    do not decide, as the paper calls them approximate. Readings O4 and O8.
  data: with_inputs
  datasets:
  - openneuro-ds006012
- id: meg-rsa-geometric-later
  statement: The geometric feature model correlates with MEG pattern similarity later, in two clusters at about 128 to 184 ms
    and 196 to 400 ms, peaking at 232 ms.
  source: Results, Experiment 4, paragraph 2; Figure 4D
  quote: two significant clusters associated with the geometric feature model separated by two timepoints that did not pass
    the cluster-formation threshold (~128–184 ms then ~196–400 ms, overall peak at 232 ms; p < 0.001)
  statistics:
  - test: cluster permutation test across participants, one-tailed
    p: 0.001
    p_relation: "<"
    corrected: cluster correction over time
    n: 20 participants
  expected:
  - quantity: time of the highest mean correlation with the geometric feature model
    value: 232
    tolerance: 23.2
    unit: ms
  criterion: M8, M9 and M11. Reproduced when the significant clusters (p < 0.05), one or two, cover more than half of 128 to
    400 ms, the peak is within tolerance, and both the first significant time and the peak come after
    those of the CNN model. Partially reproduced when there is a significant cluster and its peak is
    later than the CNN peak. One merged cluster counts, as the paper's two are split by two time
    points. Readings O4 and O8.
  data: with_inputs
  depends_on:
  - meg-rsa-cnn-early
  datasets:
  - openneuro-ds006012
- id: meg-rsa-unnamed-shapes
  statement: With only the five shapes that have no common name, both models still give significant clusters, the CNN model at 64
    to 172 and 192 to 296 ms and the geometric feature model later, at 312 to 364 ms.
  source: Results, Experiment 4, paragraph 2
  quote: This analysis yielded similar clusters when performed on a subset of shapes that do not have an obvious name in
    English
  statistics:
  - about: both clusters of the CNN model
    test: cluster permutation test across participants, one-tailed
    p: 0.001
    p_relation: "<"
    corrected: cluster correction over time
  - about: geometric feature model, 312 to 364 ms
    test: cluster permutation test across participants, one-tailed
    p: 0.008
    corrected: cluster correction over time
  criterion: M11 with the matrices cut to kite, right kite, rusted hinge, hinge and irregular
    (MEG/02_rsa/sensor/02c_model_rdms_noname.py). Reproduced when each model has a significant cluster
    (p < 0.05) that overlaps the paper's times for it and the geometric one starts later than the
    first CNN one; partially reproduced when one model has such a cluster.
  data: with_inputs
  datasets:
  - openneuro-ds006012
- id: meg-source-cnn
  statement: In source space the CNN model captures activity in bilateral occipital and posterior parietal clusters in the
    60 to 320 ms window.
  source: Results, Experiment 4, paragraph 3; Methods, In source space; Figure 4E
  quote: The CNN encoding model captured brain activity in a bilateral occipital and posterior parietal cluster ... This
    resulted in two significant clusters associated with the CNN encoding model during the [60, 320] ms time
    window, located in bilateral occipital areas.
  statistics:
  - test: spatial cluster permutation test across participants
    p: 0.05
    p_relation: "<"
    corrected: cluster correction over space
    n: 19 participants
  expected:
  - quantity: significant CNN clusters
    value: 2
    tolerance: 0.2
    unit: clusters
  criterion: M8, M9 and M12 on all participants with an anatomical image. Reproduced when there are two significant
    clusters (p < 0.05), one per hemisphere, each covering part of the occipital cortex. Partially
    reproduced when one is found, or more than two. Readings O4, O8 and O9. The p is the threshold the
    paper used (Video 1 legend).
  data: with_inputs
  datasets:
  - openneuro-ds006012
- id: meg-source-geometric
  statement: In source space the geometric feature model captures activity from about 200 ms in broad bilateral networks that
    include dorsal occipito-parietal, prefrontal and cingulate cortices, in the 128 to 400 ms window.
  source: Results, Experiment 4, paragraph 3; Methods, In source space; Figure 4E
  quote: the geometric model accounted for subsequent activity starting at ~200 ms and spanning over broader dorsal
    occipito-parietal and intraparietal, prefrontal, anterior, and posterior cingulate cortices ... two
    significant clusters associated with the geometric feature model during the [128, 400] ms, located in very
    broad bilateral networks encompassing dorsal and frontal areas
  statistics:
  - test: spatial cluster permutation test across participants
    p: 0.05
    p_relation: "<"
    corrected: cluster correction over space
    n: 19 participants
  expected:
  - quantity: significant geometric feature clusters
    value: 2
    tolerance: 0.2
    unit: clusters
  criterion: M8, M9 and M12. Reproduced when there are two significant clusters (p < 0.05), one per hemisphere, each
    covering part of the parietal and of the prefrontal cortex, and together more sources than the
    CNN clusters. Partially reproduced when a significant cluster covers part of the parietal or
    prefrontal cortex. The start at about 200 ms is described from Video 1 with no test of its own,
    so the time course in the clusters is reported and does not decide. Readings O4, O8 and O9.
  data: with_inputs
  depends_on:
  - meg-source-cnn
  datasets:
  - openneuro-ds006012
- id: meg-rsa-skeleton
  statement: Of two skeleton models, the optimal alignment one gives no significant cluster in MEG, and the structural one gives
    two, at about 75 to 260 ms and 285 to 370 ms, the first in bilateral occipital and early dorsal sources and the
    second in none.
  source: Results, Skeleton models, paragraph 4
  quote: the first method similarly did not elicit any significant temporal cluster at the p < 0.05 level. The second method
    yielded two significant temporal clusters, the first from ~75 to ~260 ms and the second from ~285 to ~370 ms.
    When looking at the reconstructed sources, the second temporal cluster did not yield any significant spatial
    cluster, and the first cluster elicited a bilateral cluster encompassing both early occipital area and the
    early dorsal visual stream
  statistics:
  - about: clusters of the second method
    test: cluster permutation test across participants, one-tailed
    p: 0.05
    p_relation: "<"
    corrected: cluster correction over time
  criterion: M8, M9 and M11 with the two skeleton matrices, then M12 for the second in the windows 76 to 260 and 284 to 368 ms
    (MEG/02_rsa/source/04_compute_clusters_priors.py). Reproduced when the first method gives no
    significant cluster, the second gives clusters overlapping both times, and only the first window
    gives a significant source cluster, occipital on both sides. Partially reproduced when the sensor
    results hold and the source results do not, or the second method gives one of the two clusters.
    Readings O4, O8 and O9.
  data: with_inputs
  datasets:
  - openneuro-ds006012
- id: meg-rsa-dino
  statement: The DINOv2 model gives one large cluster in MEG, from about 64 to 400 ms, overlapping those of the CNN and geometric
    feature models, with widespread sources.
  source: Results, Vision transformers and larger neural networks, paragraph 4; Figure 4, figure supplement 1C and 1D
  quote: In MEG, a large and significant cluster was predicted by the DINO model. Its timing (significant cluster from ~64 to
    ~400 ms) overlapped with the spatiotemporal clusters found with both the CNN model and the symbolic model. Source
    analysis indicated that a correlation with DINO originated from widespread sources
  statistics:
  - test: cluster permutation test across participants, one-tailed
    p: 0.05
    p_relation: "<"
    corrected: cluster correction over time
  criterion: M8, M9 and M11 with the DINOv2 matrix, and M12 in the 64 to 400 ms window. Reproduced when a significant cluster
    overlaps the significant times of both original models and covers more than half of 64 to 400 ms,
    and significant source clusters overlap those of both models. Partially reproduced when only the
    sensor part holds. Readings O4, O8 and O9. The p is the threshold of the cluster test.
  data: with_inputs
  depends_on:
  - meg-rsa-cnn-early
  - meg-rsa-geometric-later
  - meg-source-cnn
  - meg-source-geometric
  datasets:
  - openneuro-ds006012
- id: meg-rsa-vit-convnext
  statement: Two very large networks, the vision transformer ViT and the convolutional ConvNeXT, fit the MEG pattern similarity in
    a way similar to DINOv2.
  source: Results, Vision transformers and larger neural networks, paragraph 5; Figure 4, figure supplement 1E
  quote: similar results were obtained by performing the same analysis, not only with another vision transformer network, ViT,
    but crucially using a much larger convolutional neural network, ConvNeXT, which comprises ~800 million parameters
  criterion: M9 and M11 with each network's matrix. The matrices are not in the code. The paper gives the sizes (about 1 billion
    and 800 million parameters), the training set (2 billion images) and the citation Cherti et al.,
    2023, which points to public OpenCLIP weights, but no model name, layer or distance. Readings are
    the last layer (the file name in MEG/02_rsa/sensor/03_many_models.py) with (a) Euclidean distance,
    as the Figure 4, figure supplement 1B legend says for DINOv2, or (b) crossnobis over exemplars, as
    for the CNNs. Reproduced when both networks give a significant cluster that overlaps the
    significant times of the CNN and of the geometric feature model; partially reproduced when one does.
  data: with_inputs
  depends_on:
  - meg-rsa-cnn-early
  - meg-rsa-geometric-later
  datasets:
  - openneuro-ds006012
- id: meg-erp-reference-oddball
  statement: Evoked gradiometer responses to reference and oddball shapes differ in three significant clusters, at 268 to 844, 440
    to 896 and 492 to 896 ms.
  source: Appendix 1, Additional analysis, evoked response potentials, paragraph 1
  quote: we identified a set of sensors and timepoints across participants where the reference and the oddball epochs were
    significantly different. We identified three significant clusters
  statistics:
  - test: spatiotemporal cluster permutation test across participants
    p: 0.05
    p_relation: "<"
    corrected: cluster correction over sensors and time
    n: 20 participants
  expected:
  - quantity: significant clusters
    value: 3
    tolerance: 0.3
    unit: clusters
  - quantity: start of the earliest cluster
    value: 268
    tolerance: 26.8
    unit: ms
  criterion: M9, then the evoked reference minus oddball response of each participant in all gradiometers, all epochs, tested from 0
    to 1 s with mne's spatio-temporal cluster test at its defaults, two-tailed, 1,024 permutations
    (MEG/03_erp/01_compute_clusters.py). Reproduced when there are three clusters with p < 0.05 and
    the earliest start is within tolerance; partially reproduced when there is at least one that
    overlaps 268 to 896 ms. Reading O8. The p is the threshold in the code.
  datasets:
  - openneuro-ds006012
- id: meg-erp-regularity
  statement: In the two later evoked clusters, and not in the first, the reference to oddball difference follows the regularity of
    the shape, at around 600 ms.
  source: Appendix 1, Additional analysis, evoked response potentials, paragraph 2
  quote: The first cluster, from 268 to 844 ms, did not elicit any significant correlation with the geometric regularity;
    however, the two others yielded significant clusters at the p < 0.05 level, although with later timing than the
    decoding analysis, at around ~600 ms.
  statistics:
  - about: second and third clusters, correlation with regularity
    test: cluster permutation test across participants, one-tailed (code)
    p: 0.05
    p_relation: "<"
    corrected: cluster correction over time
    n: 20 participants
  criterion: For each cluster of meg-erp-reference-oddball, the reference minus oddball response of each shape averaged over the
    cluster's sensors, correlated over the 11 shapes at each time in each participant, and r tested by
    a one-tailed cluster permutation test over the epoch, 10,000 permutations
    (MEG/03_erp/02_erp_reference_vs_outlier.py). The predictor is (a) the number of geometric
    features, as the text says, or (b) 1 minus the online error rate, as the code has it. Reproduced
    when the two later clusters give a significant correlation that covers 600 ms and the first gives
    none; partially reproduced when one later cluster does. The sign of an evoked difference depends on
    the sensors, so the direction tested is the code's.
  data: with_inputs
  depends_on:
  - meg-erp-reference-oddball
  datasets:
  - openneuro-ds006012
- id: meg-participants-intruder-task
  statement: After the MEG session the participants' error rates in the intruder task follow those of earlier participants (r2 = 0.90,
    slope not different from 1), and 19 of 20 show a significant regularity effect.
  source: Appendix 1, Intruder task in MEG participants
  quote: correlation of error rate with that of previous participants, regression over 11 shapes ... A one-tailed test for a
    positive slope indicated that 19 out of 20 participants displayed a significant geometric regularity effect.
  statistics:
  - about: error rates over shapes
    test: linear regression
    statistic: r2 = 0.90
    p: 0.001
    p_relation: "<"
    n: 11 shapes
  - about: intercept against 0
    test: mixed-effects model
    p: 0.42
  - about: slope against 1
    test: mixed-effects model
    p: 0.19
  expected:
  - quantity: r2 over shapes
    value: 0.9
    tolerance: 0.09
    unit: r2
  - quantity: participants with a significant positive slope
    value: 19
    tolerance: 1.9
    unit: participants
  criterion: Mean error per shape regressed on the earlier online error rates; a mixed model with random intercept and slope by
    participant; and for each participant a regression of z-scored errors on z-scored online errors
    through zero, one-tailed p < 0.05 (MEG/00_behavior/MEG_behavior.Rmd). Reproduced when both
    expected values are within tolerance, the intercept does not differ from 0 and the slope not
    from 1 (p > 0.05). Partially reproduced when only the expected values hold.
  data: elsewhere
  where: GitHub mathias-sm/AGeometricShapeRegularityEffectHumanBrain, commit
    133669b577b5ae341cd0842dfb0e7f0af85c0020, MEG/00_behavior/MEG_behavior_data.zip
EOF
python tools/claims_check.py claims/sable-meyer-2026.yaml paper/10.7554-elife.106464.txt
grep -n "rather\|—" claims/sable-meyer-2026.yaml
python -c "
import yaml
c=yaml.safe_load(open('claims/sable-meyer-2026.yaml'))['claims']
ids={x['id'] for x in c}
print(len(c),[sum(k in x for x in c) for k in('quote','inferred','statistics','expected','criterion','datasets')])
from collections import Counter
print(Counter((x.get('data','dataset'),tuple(x.get('datasets',[]))) for x in c)); print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
print([x['id'] for x in c if not x.get('datasets') and x.get('data')!='elsewhere'])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/sable-meyer-2026.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:50]); s=s.replace(a,b)
r('''# - Results, Experiment 1 says sensor analyses used multiple regression with both models, and so does
#   Results, Experiment 4; the Methods and the code compare each model on its own. M7 and M11 follow
#   the Methods.
''','''# - Results, Experiment 4 says the MEG distances entered a multiple regression with both models; the
#   Methods and the code compare each model on its own. M11 follows the Methods.
# - The geometric feature distance is the number of features not in common in the Results (and, over
#   16, in the code), and the difference between the numbers of features in the Methods. M8 uses the
#   code's stored matrix, which follows the Results.
''')
r('''  expected:
  - quantity: t of the slopes against zero
    value: -1.83
    tolerance: 0.183
    unit: t
''','')
r("The t value is reported and does not\n    decide. Readings O7 and O8.","The t value is reported beside\n    the paper's. Readings O7 and O8.")
open(p,'w').write(s)
E
python tools/claims_check.py claims/sable-meyer-2026.yaml paper/10.7554-elife.106464.txt; awk 'length>125' claims/sable-meyer-2026.yaml | head; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/sable-meyer-2026.yaml` with 54 claims. It passes `tools/claims_check.py` with 0 problems.

## Text read
- **Paper:** the full text as served by PubMed Central (PMC12795501), including the Methods, all legends, and Appendix 1 with its two tables. The four supplementary files are explainer-video transcripts; I read them but took no claims from them.
- **Figures:** no PDF was supplied, so I saw no figures. Numbers printed only inside figures, such as the r² values in Figure 3B, are not in the claims.
- **Code:** the linked GitHub repository at commit `133669b`.
- **Datasets:** only the titles and readmes on OpenNeuro. The paper cites version 1.0.1 of both.
- **Exposure to data:** while reading the code I printed the header and first two rows of one behavioral table stored in the repository. The file's opening comment says so.

## Claims

| | Count |
|---|---|
| Claims | 54 |
| With quotes | 52 (the other 2 are table-only, marked `inferred`) |
| With statistics | 43 |
| With expected values | 15 |
| With criteria | 54 |
| Resting on ds006010 (fMRI) | 32 |
| Resting on ds006012 (MEG) | 14 |
| `elsewhere` (online and post-MEG behavior, in the GitHub repository) | 8 |

26 claims are `with_inputs`. They need the earlier online error rates, the model matrices or the published math regions.

## Details left open, with the readings named
- **Group statistic:** t as the text says, or the z map the code uses.
- **Children in the intruder task:** every child with a usable run, or without sub-308 and sub-316.
- **High-variance confounds:** Nilearn's, as in the code, or fMRIPrep's CompCor components.
- **Crossnobis noise covariance:** none, as in the code, or estimated from residuals or trials.
- **Region values:** the top 10% of voxels, or the whole cluster.
- **Decoding predictor:** online error rates, or number of geometric features.
- **100 ms averaging:** applied to the signals, or to the decoding scores.
- **MEG epoch:** −150 to 1150 ms (Methods), or −100 to 1100 ms (code).
- **Source RSA:** average the signals first (Methods), or average the correlations (code).
- **Matching clusters to the paper's:** the cluster contains the printed peak, or its peak lies within 8 mm. The paper gives no rule, so both are my choices.
- **Single claims:** a few more readings are named in their own criteria, such as which shape contrast was tested in the number regions.

## Missing from the paper
- **ViT and ConvNeXT:** their matrices are not in the repository, and the paper does not name the exact models, layer or distance.
- **Tests not named:** the skeleton models against behavior, decoding against chance, and the "no difference" claims for the face and tool regions.
- **Coordinates:** none are given for the adults' left aIPS or the Figure 3C clusters.

The opening comment also lists places where the paper disagrees with itself. Examples are swapped face and word area coordinates, and a legend that contradicts the children's CNN cluster.

## End of run

40 turns, 6 minutes, $3.54 at API prices, result: success.
