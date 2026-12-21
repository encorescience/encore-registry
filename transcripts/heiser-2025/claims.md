# heiser-2025 · claims · run 48254845145

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 200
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
[... 180 more lines not kept]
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
grep -l "written by an agent" claims/*.yaml | head -3; f=$(grep -l "written by an agent" claims/*.yaml | tail -1); head -60 $f; wc -l paper/*.txt; head -30 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^## \|^# \|^=\|^---" paper/*.txt | head -100; grep -n -i "supplement\|github\|zenodo\|code avail" paper/*.txt | head -40
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text, Methods and supplement (Tables S1, S2, Figures S1 to S8) are all in `paper/`. Reading the Results and Methods now.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-025-58688-4.txt",
 "offset": 29,
 "limit": 12
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; awk 'NR>=41 && NR<=118 && !/^## .*\.$/' 10.1038-s41467-025-58688-4.txt | awk 'BEGIN{skip=0} /^## .*\.$/{skip=1;next} /^## /{skip=0} {print}'
```

```
<persisted-output>
Output too large (56.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2deb8639-a1e5-4b04-8b3d-0b261ada8a45/tool-results/b28il63ij.txt

Preview (first 2KB):
Microstrokes induce place cell turn-over. A Left: Scheme reflecting how neurons in hippocampal networks can transition between functional classes, which can be affected by microstrokes. Right: Sankey diagram showing the number of neurons in all stroke mice maintaining or changing functional cell classes between stroke phases: Neurons can transition to and from being non-coding for spatial information (NCs, grey), place cells (PCs, green), either stably (yellow) and unstably (blue) coding for space. Height of bars represent number of neurons in each class per phase. Connection width is the number of cells that switch functional class. B The probability of place cells (green) or non-coding cells (grey) to become place cells (PCs) on the next days in healthy networks, expressed as the probability difference in the true data compared to a shuffled distribution. ΔP > 0 indicates that the transition occurs more often than chance, ΔP < 0 less often than chance. N = 20 mice. C Transition probabilities of PCs (left two columns per graph) or NCs (right two columns per graph) to become PCs between experimental groups (sham and stroke) during post-stroke phases comparing data from imaging sessions every 3 rd day. D Probabilities of non-coding cells (grey), unstable (blue) and stable (yellow) place cells to maintain or switch their functional class from the healthy to the early post-stroke phase. Data are presented as mean values +/- SD. Asterisks indicate significances of two-way repeated-measures ANOVA with Bonferroni multiple comparisons test. Hash symbols indicate significances of one-sample two-sided t-tests with Bonferroni correction to chance level (ΔP = 0). Significance levels: */# p < 0.05, **/## p < 0.01, ***/### p < 0.001.


...
</persist
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
awk 'NR>=41 && NR<=290 {print NR": "length($0)" "substr($0,1,80)}' paper/10.1038-s41467-025-58688-4.txt | grep -v ": 0 "
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
F=paper/10.1038-s41467-025-58688-4.txt; for n in 47 51 53 59 61 65 67 73 75 77 79 83 85 91 93 95; do echo "[$n]"; sed -n "${n}p" $F; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2deb8639-a1e5-4b04-8b3d-0b261ada8a45/tool-results/bf11oww19.txt"
}
```

```
1	[47]
2	We next examined the shift of the three identified functional cell classes (noncoding cells, unstable and stable place cells) when comparing the healthy and post-stroke condition (Fig. 1H, I ). Indeed, in sham animals stable place cells (sPC, yellow) and noncoding cells (NC, grey) preferably maintained their function compared to chance level (Sham group: NC-NC transitions: 6.8 ± 2.1%, p = 0.009; sPC-sPC transitions: 14.7 ± 2.2%, p < 0.001, Fig. 2D ). The transition to other functional classes was less likely (Sham group: NC-sPC transitions: -6.4 ± 2.1%, p = 0.012; sPC-NC transitions: -15.0 ± 1.8%, p < 0.001). This was in strong contrast to stroke animals, where transition probabilities between all three classes were at chance level early after stroke (Stroke group: e.g. sPC-sPC transitions: 2.6 ± 1.6%, p = 0.134; sPC-NC transitions: -2.8 ± 1.7%, p = 0.142, Fig. 2D ), and stable place cells retained their function significantly less often ( p = 0.004), while becoming non-coding more often than in sham animals ( p < 0.001). Interestingly, sham animals showed a tendency of unstable place cells (uPC, blue) to turn into stable place cells, indicative of an ongoing functional consolidation in the network (Sham group: uPC-sPC transitions: 4.2 ± 1.6%, p = 0.027; uPC-NC transitions: -6.9 ± 1.8%, p = 0.004, Fig. 2D ). On the long-term, stroke animals appeared to show a trend of recovering stability, with transition probabilities of stable place cells becoming similar to sham animals, although individual transitions were still not significantly different from chance level due to an increased variance (Figure S3 ).
3	[51]
4	Having identified the loss of stability of spatial coding in surviving neurons as a major effect after stroke, we next investigated how important the stability of spatial coding was for the cognitive outcome of the animals in the spatial navigation task. When comparing the post-stroke task performance to correctly identify reward zones in the VR cor
[... 29 more lines not kept]
```

**Agent**

Now the Methods.

**Agent calls Bash**

```bash
F=paper/10.1038-s41467-025-58688-4.txt; for n in 139 143 147 149 153 157 161 167 169 171 175 177 181 183 187 189 205 209 213 215 217 225; do echo "[$n]"; sed -n "${n}p" $F; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2deb8639-a1e5-4b04-8b3d-0b261ada8a45/tool-results/b1veeesex.txt"
}
```

```
1	[139]
2	To induce hemisphere-wide microlesions, we injected red-fluorescent 20-µm diameter PMMA microbeads (Poly-An, Cat. No. 19096-2) into the left common carotid artery (CCA) of the animals 48 , 49 . Mice were deeply anesthetized with Medetomidine (250 µg/kg, Domitor, Orion Pharma), Midazolam (5 mg/kg, Dormicum, Roche) and Fentanyl (50 µg/kg, Sintetica), and positioned on their back on a heating pad. A midline incision above the thyroid gland exposed the CCA, into which 10–20 µL of the 1% microsphere stock solution, diluted in 180 µL saline was injected with a 33 G needle. The external carotid artery was transiently ligated during the injection with surgical thread, and CCA flow was slightly restricted during the injection (30 s) to minimize bleeding. After removing the needle, pressure on the injection site was applied with fine cotton swabs until bleeding ceased (6–20 min). The CCA was sealed with tissue adhesive (Vetbond, 3 M), the incision was sutured, and the animal was placed on a heating pad until fully awake. Sham-operated mice underwent identical surgery, without the microsphere injection. After a 2-day recovery, experiments resumed on the third day.
3	[143]
4	We built a custom-made virtual reality (VR) setup, optimized to fit under a standard commercial two-photon microscope (HyperScope, Scientifica Ltd.). Animals could navigate in the virtual reality by walking on a custom treadmill consisting of a 5 cm wide black velvet ribbon belt stretched over two 10.5-cm diameter plastic wheels. The belt rested on a Teflon bar, with a smooth underside to reduce friction and a felted surface for improved grip. An optical rotary encoder (1440 pulses/rotation, Phidgets, Cat. No. 3530\_1) captured back wheel movements, controlling the VR displayed on three TFT-LCD monitors (10.1”, 1366×738, LG, Cat. No. LP101WH1) positioned around the animal in 11–17 cm distance to its eyes. The virtual environment created with Unity (v2018) consisted of a linear corridor featuring f
[... 41 more lines not kept]
```

**Agent**

Now the supplement text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-025-58688-4.txt",
 "offset": 291,
 "limit": 300
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-025-58688-4.txt",
 "offset": 590,
 "limit": 485
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Paper read. Next, the code linked under Code availability (Zenodo 10.5281/zenodo.14906653).

**Agent calls Bash**

```bash
curl -sL https://zenodo.org/api/records/14906653 | python -c "import json,sys;d=json.load(sys.stdin);print(d['metadata']['title'],d['metadata'].get('version'),d['metadata'].get('publication_date'));print(json.dumps(d['metadata'].get('related_identifiers'),indent=0));[print(f['key'],f['size'],f['links']['self']) for f in d['files']]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/Wahl-lab/Heiser_BrainwideMicrostrokes.git code && cd code && git log -1 --format='%H %ad' && git rev-parse v1^{commit} 2>/dev/null; git ls-files | grep -v -i '\.png$\|\.svg$' | head -150; git ls-files | wc -l
```

```
2bc9f982a7805f62087403634660c4a9a51cc74b Tue Jan 28 22:59:04 2025 +0100
2bc9f982a7805f62087403634660c4a9a51cc74b
2p_imaging/avg_image.tif
2p_imaging/common_img.py
2p_imaging/cor_image.tif
2p_imaging/lick_histogram.csv
2p_imaging/mc_shifts.csv
2p_imaging/mc_template.tif
2p_imaging/motion_correction.py
2p_imaging/motion_params.txt
2p_imaging/noise_lvl.csv
2p_imaging/roi_features.csv
2p_imaging/roi_map.npy
2p_imaging/segmentation_params.txt
2p_imaging/spat_bg.npy
2p_imaging/temp_bg.npy
LICENSE
README.md
bayesian_decoder/bayesian_decoder.py
bayesian_decoder/cross_session_decoder.csv
[... 59 more lines not kept]
```

**Agent**

The v1 tag is commit 2bc9f98. Reading the key analysis scripts.

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat README.md && wc -l */*.py */*/*.py */*/*/*.py 2>/dev/null; cat experimental_groups/animal_groups.csv; cat experimental_groups/hheise_grouping.py
```

```
<persisted-output>
Output too large (35.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2deb8639-a1e5-4b04-8b3d-0b261ada8a45/tool-results/b2kcno12z.txt

Preview (first 2KB):
# Brain-wide microstrokes affect the stability of memory circuits in the hippocampus - Heiser et al., 2025
## Introduction
This document shall serve as a manual for the code used to process and analyze data for the manuscript titled “Brain-wide microstrokes affect the stability of memory circuits in the hippocampus”. It outlines the functionality and order of execution of the enclosed Python scripts, as well as the figure panels which this data contributed to.

The research data management and analysis was mostly performed with DataJoint (Yatsenko et al., 2015), a MySQL-based database environment for research data management and analysis pipelines. Here, analyzed data is stored in tables, which include the code that was used to produce this data in the `make()` function of that table. Each table corresponds to one processing step within the analysis pipeline. For more information about DataJoint, please see the official documentation: https://datajoint.com/docs/core/datajoint-python/0.14/.

Thus, most scripts do not rely on files for accessing the experimental and analysis data, but are based on DataJoint’s syntax and rely on the locally hosted MySQL database to load and store the data. The provided scripts contain the tables and associated, documented code. The tables which are part of the core analysis pipeline are described in this document in more detail. To further facilitate the code review and increase comprehensibility, exemplary files containing relevant output data of intermediate analysis steps are enclosed to functions when applicable. Some exemplary files are too large for Github and are hosted on [this Google Drive](https://drive.google.com/drive/folders/1ab3ikKsryVG2jC4eWNAiDETfdJxLhd-J?usp=sharing), with an identical fol
[... 7 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2deb8639-a1e5-4b04-8b3d-0b261ada8a45/tool-results/b2kcno12z.txt"
}
```

```
1	# Brain-wide microstrokes affect the stability of memory circuits in the hippocampus - Heiser et al., 2025
2	## Introduction
3	This document shall serve as a manual for the code used to process and analyze data for the manuscript titled “Brain-wide microstrokes affect the stability of memory circuits in the hippocampus”. It outlines the functionality and order of execution of the enclosed Python scripts, as well as the figure panels which this data contributed to.
4	
5	The research data management and analysis was mostly performed with DataJoint (Yatsenko et al., 2015), a MySQL-based database environment for research data management and analysis pipelines. Here, analyzed data is stored in tables, which include the code that was used to produce this data in the `make()` function of that table. Each table corresponds to one processing step within the analysis pipeline. For more information about DataJoint, please see the official documentation: https://datajoint.com/docs/core/datajoint-python/0.14/.
6	
7	Thus, most scripts do not rely on files for accessing the experimental and analysis data, but are based on DataJoint’s syntax and rely on the locally hosted MySQL database to load and store the data. The provided scripts contain the tables and associated, documented code. The tables which are part of the core analysis pipeline are described in this document in more detail. To further facilitate the code review and increase comprehensibility, exemplary files containing relevant output data of intermediate analysis steps are enclosed to functions when applicable. Some exemplary files are too large for Github and are hosted on [this Google Drive](https://drive.google.com/drive/folders/1ab3ikKsryVG2jC4eWNAiDETfdJxLhd-J?usp=sharing), with an identical folder structure. The respective external files are labeled in the following document.
8	
9	## System requirements
10	- Main software dependencies and versions:
11	  - see [`requirements.txt`](/requirements.txt) file for ma
[... 707 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat place_cell_transitions/place_cell_transitions.py place_cell_transitions/stable_unstable_classification.py; head -5 place_cell_transitions/stable_unstable_classification.csv; cat place_cell_transitions/trans_matrix.csv | head; cat linear_corridor_analysis/place_cell_params.txt bayesian_decoder/decoder_params.txt
```

```
#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Created on 03/11/2023 09:26
@author: hheise

"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import os

from preprint import data_cleaning as dc
from preprint import placecell_heatmap_transition_functions as func


def quantify_place_cell_transitions(pc_list, align_days=False, day_diff=3, shuffle=None, avg_mat=False):
[... 317 more lines not kept]
```

**Agent**

Several helper modules (`preprint.data_cleaning`, `placecell_heatmap_transition_functions`) are imported but not in the repository. Checking the PVC, decoder and connectivity code next.

**Agent calls Bash**

```bash
cd $TMPDIR/code && grep -n "class PvcCrossSessionEval" -A 140 pvc/hheise_pvc.py | grep -v "^\s*$" | head -170
```

```
175:class PvcCrossSessionEval(dj.Computed):
176-    definition = """ # Evaluation of PVC matrices
177-    -> PvcCrossSession
178-    locations                   : varchar(6)    # Set of location bins over which the PVC matrix was averaged. Can be 'all', 'rz', or 'non_rz'
179-    ---
180-    pvc_curve                   : longblob      # PVC curve, 1D array of shape (n_shifts,) (averaged PVC matrix across all corridor positions)
181-    slope                       : longblob      # First derivative of PVC curve, 1D array of shape (n_shifts-1,), measured in delta-PVC per cm
182-    min_slope                   : float         # Minimum slope in the first quadrant
183-    max_pvc                     : float         # PVC value at the same position (0 shift)
184-    min_pvc                     : float         # Minimum PVC value in the first quadrant
185-    pvc_dif                     : float         # Difference between max_pvc and min_pvc
186-    pvc_rel_dif                 : float         # Relative difference between max_pvc and min_pvc (min_pvc is X percent lower than max_pvc)
187-    avg_prominence              : float         # Average of q1 and q2 prominence
188-    avg_rel_prominence          : float         # Average of q1 and q2 relative prominence
189-    avg_slope                   : float         # Average of q1 and q2 slopes
190-    q1_diff = NULL              : float         # Difference between PVC value at position 0 and peak PVC at quadrant 1
191-    q1_rel_diff = NULL          : float         # Relative difference between PVC value at position 0 and peak PVC at quadrant 1 (Q1 peak is X percent higher than pos-0 peak)
192-    q1_prominence = NULL        : float         # Difference between min and max PVC around first quadrant repetition peak (bin 21)
193-    q1_rel_prominence = NULL    : float         # Relative difference between min and max PVC around first quadrant repetition peak (bin 21) (valley is at X percent of total height of peak)
194-    q1
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && sed -n 1,174p pvc/hheise_pvc.py | grep -v "^\s*$"
```

```
#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Created on 19/09/2023 17:47
@author: hheise
"""
import warnings
import pandas as pd
import numpy as np
from scipy import signal
import datajoint as dj
import login
login.connect()
from schema import common_mice, common_img, common_match, hheise_placecell, hheise_behav
from util import helper
schema = dj.schema('hheise_pvc', locals(), create_tables=True)
@schema
class PvcCrossSession(dj.Computed):
    definition = """ # Compute PVC matrix across sessions from matched neurons
    -> common_img.Segmentation
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && grep -n "def \|class \|accuracy\|sensitiv\|n_cells\|stability\|spikerate\|dff\|n_bins\|80\|leave\|chance\|shuffle" bayesian_decoder/hheise_decoder.py | head -120
```

```
26:class BayesianParameter(dj.Manual):
31:    n_cells         : int                   # How many cells (sorted by 'neuron_subset') to include in the model
32:    data_type       : enum('dff', 'decon')  # Whether to use deconvolved or dF/F fluorescence traces.
41:class BayesianDecoderWithinSession(dj.Computed):
42:    definition = """ # Predict position bin from neural activity with training data from the same session. Error metrics are averages of single-trial leave-one-out cross-validation.
47:    accuracy                : float     # Fraction of frames where the bin was correctly predicted 
56:    acc_shift               : float     # Time shift of the predicted position that maximized the accuracy (in seconds). Negative shift means that prediction was delayed relative to true position.
64:    accuracy_quad           : float     # Quadrant-wise accuracy
74:    acc_shift_quad          : float     # Time shift of the predicted position that maximized the quadrant-wise accuracy (in seconds)
75:    acc_max_quad            : float     # Quadrant-wise accuracy with predicted positions shifted by 'acc_shift' seconds
83:    accuracy_rz = NULL      : float     # Probability to correctly identify a frame as inside or outside RZ
85:    sensitivity_rz = NULL   : float     # How often does the model correctly detect a RZ?
87:    mcc = NULL              : float     # Matthews correlation coefficient. Most reliable single metric for a confusion matrix, accounting for imbalances in class sizes.
92:    class Trial(dj.Part):
93:        definition = """ # Predicted position for each trial. Training set are all other trials of that session (leave-one-out).
99:        confidence                  : longblob  # Confidence distribution across all bins per frame (log-likelihood of bin) (n_frames, n_bins)
100:        unique_pred_bins            : tinyint   # Number of unique bins that were predicted. A number < 80 might hint at problems with the prediction.
102:        accuracy = NULL     
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && sed -n 148,300p bayesian_decoder/hheise_decoder.py; sed -n 393,560p bayesian_decoder/hheise_decoder.py | grep -n "rz\|border\|sensitiv" | head -30
```

```
def make(self, key):

        # print(key)

        # Fetch data
        params = (BayesianParameter & key).fetch1()
        fr = (common_img.ScanInfo & key).fetch1('fr')
        half_win_frames = int(np.round(fr * params['window_halfsize']))

        # Hard-code place_cell_id=2, most commonly used
        key['place_cell_id'] = 2

        bin_size = (hheise_placecell.PlaceCellParameter & key).fetch1('bin_length')

        if params['data_type'] == 'dff':
            act = (common_img.Segmentation & key).get_traces('dff')
            bin_act = np.stack((hheise_placecell.BinnedActivity.ROI & key).fetch('bin_activity'))
        elif params['data_type'] == 'decon':
            act = (common_img.Segmentation & key).get_traces('decon', decon_id=1)
            bin_act = np.stack((hheise_placecell.BinnedActivity.ROI & key).fetch('bin_spikerate'))
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/functional_connectivity && cat Kiessler_Gjorgjieva/README.txt; grep -v "^\s*$" Kiessler_Gjorgjieva/figure-5/figure-5cd.py | head -200
```

```
Author: Filippo Kiessler, Technische Universität München, [removed: an e-mail address]
both the folders figure4/ and figure/5 need an outputs/ subfolder, respectively

figure-4:
Generates some of the plots of figure 4, i.e. figures 4e, 4f and 4g.
figure-4e.py: generates the matrices of pearson correlation of spatially binned DF/F for 4 different mice from healthy, sham, recovery and no-recovery mice.
figure-4-extract-similarity-matrices.py: calculates the data that is plotted in 4f and 4g


figure-5:
Generates some of the plots of figure 5, namely figures 5a, 5c and 5d.
Start by executing precompute-decon-dff-calc-corrmat-distancemat-all-cells.py to precompute the data used in figure-5a.py and figure-5cd.py.
figure-5a.py: generates the graph schematic of figure 5a.
figure-5cd.py: calculates the data that is used in figures 5c and d. the output is a .csv file that is further to be analysed with a statistics software

utilities.py: utility functions for the above scripts
plotstyle.mplstyle: matplotlib stylesheet#figure 5D,C
#Author: Filippo Kiessler, Technische Universität München, [removed: an e-mail address]
import pickle
import numpy as np
[... 197 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/functional_connectivity/Kiessler_Gjorgjieva && grep -v "^\s*$" figure-5/precompute-decon-dff-calc-corrmat-distancemat-all-cells.py | sed -n 1,235p | grep -v "^\s*#" | head -150; grep -n "def divide_pre_early_late\|def avg_over_columns\|def remove_unwanted\|last3\|def get_correlation_vector" -A 12 utilities.py | head -90
```

```
import pickle
import numpy as np
import os
import scipy as sp
import itertools
import pandas as pd
import sys
sys.path.append('../') #to include 'utilities.txt'
from utilities import remove_unwanted_mice
def filter_always_present(dict):
    filtered = {k: v.dropna() for k,v in dict.items()}
    return filtered
def correlation_cluster(session, metric = 'euclidean', method = 'average'):
    correlation_matrix = np.corrcoef(np.vstack(session))
    try:
        distances = sp.spatial.distance.pdist(correlation_matrix, metric = metric) #compute the distance matrix of correlation vectors
        linkage_matrix = sp.cluster.hierarchy.linkage(distances, method=method)
        dendrogram = sp.cluster.hierarchy.dendrogram(linkage_matrix, no_plot = True)
        leaves = dendrogram['leaves'] #clustered indices of mouse id
        distance_matrix = sp.spatial.distance.squareform(distances)
[... 197 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/functional_connectivity/Kiessler_Gjorgjieva && grep -v "^\s*$" figure-4/figure-4-extract-similarity-matrices.py | grep -v "^\s*#" | head -150; grep -n "def cosine\|def find_closest_columns_to_zero\|def .*similar" -A 15 utilities.py | head -60
```

```
import pickle
import numpy as np
import os
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm
import itertools
import pandas as pd
import scipy as sp
control =  [33, 83, 91, 93, 95, 108, 111, 112, 114, 115, 116, 122]
stroke = [41, 63, 69, 85, 86, 89, 90, 110, 113]
no_recovery = [41, 63, 69, 110]
recovery = [85, 86, 89, 90, 113]
sham = [91, 111, 115, 122, 33, 83, 93, 95, 108, 112, 114, 116]
control.remove(112)
sham.remove(112)
categories_coarse= ['control', 'stroke']
categories_fine = ['no recovery', 'recovery', 'sham']
mouse_coarse_mapping = {}
mouse_fine_mapping = {}
for mouse in control + stroke:
[... 147 more lines not kept]
```

**Agent**

I have what I need from the code. Checking the dataset's archive description and the registry entry for this paper.

**Agent calls Bash**

```bash
cat papers/datasets/heiser-2025.yaml 2>/dev/null; curl -s https://api.dandiarchive.org/api/dandisets/001184/ | python -c "import json,sys;d=json.load(sys.stdin);print(d['draft_version']['name']); print(d.get('most_recent_published_version',{}).get('version'))"; curl -s https://api.dandiarchive.org/api/dandisets/001184/versions/draft/ | python -c "import json,sys;d=json.load(sys.stdin);print(d.get('description'));print(d.get('assetsSummary',{}).get('numberOfSubjects'), d.get('assetsSummary',{}).get('variableMeasured'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
f=$(grep -l "written by an agent" claims/*.yaml | tail -1); echo $f; sed -n 60,200p $f; grep -h "^  [a-z_]*:" claims/*.yaml | sed 's/:.*//' | sort | uniq -c | sort -rn | head -30
```

```
claims/wei-2023.yaml
#   by most frequent prediction.
# - Two- and three-group tests (two_sample_test, three_sample_test): Shapiro-Wilk on each group
#   at 0.05; t-test or Mann-Whitney U for two groups; one-way ANOVA with Holm-corrected t-tests,
#   or Kruskal-Wallis with Holm-corrected Mann-Whitney tests (scikit_posthocs), for three.
#
# Data the paper used (Results; Methods, In vivo neuropixels recordings; Source Data).
# - The Allen Brain Observatory Visual Coding Neuropixels dataset, via the AllenSDK and DANDI
#   000021. Awake head-fixed mice on a running disc; V1 recorded with Neuropixels probes (384
#   sites, 30 kHz, KiloSort2 spike sorting); stimuli named are flashes, drifting gratings and a
#   mean-luminance gray screen (spontaneous). 25 wild-type C57BL/6J mice (24 male, 1 female),
#   8 Pvalb-IRES-Cre x Ai32 (6 male, 2 female), 12 Sst-IRES-Cre x Ai32 (8 male, 4 female).
#   The paper does not say which of the Visual Coding stimulus sets each session belongs to;
#   the dandiset's title names the Brain Observatory 1.1 stimulus set only, so the author
#   finds which of the 25 sessions, and which opto-tagging mice, it holds.
# - Units: 1204 V1 units from the 25 wild-type mice (Source Data Fig2d gives each unit id and
#   its cluster label, TPW, REP and 1/V features). Fig 3 uses units with EAP amplitude above
#   50 uV and at least 100 spikes (745 RS for rate, CV and LV; 768 RS for the grating metrics;
#   203 FS and 745 RS for phase-locking). Depth relative to the layer 4 centre found from the
#   first CSD sink to flashes (Fig S1). LFP bands theta 3-8, alpha 8-12.5, beta 12.5-30, low
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
grep -h -B2 -A2 "spread" claims/*.yaml | grep -i "toleran\|spread" | head -15; grep -h -A3 "^- id:" claims/wei-2023.yaml | grep "kind" | sort | uniq -c; grep -h "kind:" claims/*.yaml | sort | uniq -c
```

```
#   (seed 0, with the spread over seeds 0 to 9 shown as a variant). Folds and the 65:35 split are
  statement: The point spread function, measured with 2 um beads, widens with distance from the
#     beyond the sampling spread the tolerances allow.
#   Supplementary Table 2 differ slightly in their spread from those of the Results (PCO2 control
#   234.087 against 229.5). Tolerances below are 10% of each mean: the ± values are the spread over
    tolerance: 0.068
  criterion: Tolerances for pH are the per-group spreads of Supplementary Table 2, since 10% of a pH
    Table 2). Reproduced when the means are within tolerance, Welch's ANOVA has p < 0.05, control
    reading, both variances are within tolerance, the acute-OA centroid is nearer the control
    both PCs (centroid distance larger than the control samples' spread on each).
# Not claimed: the introduction and Discussion's literature comparisons (spreading depolarization
    Data Analyses, In agar-embedded fish, defines it. The tolerance is the reported SE.
- id: fig2e-depolarization-spread
  statement: In a laterally mounted fish the depolarization spreads slowly, reaching dorsal brain
  quote: it spread relatively slowly and reached the dorsal brain regions 10 to 12 s after the
      1   kind: link
    363   kind: agent
      1   kind: finding
    106   kind: link
```

**Agent calls Bash**

```bash
grep -n "with_labels\|with_inputs\|elsewhere" docs/protocol.md | head -20
```

```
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
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 237,
 "limit": 65
}
```

```
237	4. Decide what comes from outside the dataset. Data from elsewhere may be
238	   used only when the claims file says the paper relies on it, it is public,
239	   and it is pinned: a DOI, or a repository at a commit. Record each under
240	   `inputs` in the attempt. A claim whose outside input is not public is
241	   blocked with `data_missing`, and its notes say where you looked.
242	
243	   The registry judges the dataset, so claims that use outside data are
244	   kept apart:
245	   - Each claim says what its test uses: `data: dataset` (the default),
246	     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247	     `with_inputs` and `elsewhere` claims are counted apart, each group on
248	     its own; the others count towards what is said about the dataset.
249	   - `with_labels` is for outside sources that only name or map codes the
250	     dataset already holds, such as stimulus names for its stimulus codes.
251	     They bring in no measurements. A link claim must confirm the names, and
252	     the missing names are recorded as a finding (`metadata_insufficient`).
253	   - When outside data has to be matched to the dataset's cells, sessions
254	     or subjects, a claim of its own (`kind: link`) tests the link. Link
255	     claims are the registry's checks, not findings of the paper, so the
256	     author adds them to the claims file; they are the only claims the
[... 45 more lines not kept]
```

**Agent**

I have the paper, supplement, and code read. Checking how the quote checker normalises text before I draft.

**Agent calls Bash**

```bash
sed -n 1,80p tools/claims_check.py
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

[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;d=json.load(open('schemas/claims.schema.json'))
print(json.dumps(d,indent=1)[:6000])"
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
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;d=json.load(open('schemas/claims.schema.json'))
print(json.dumps(d['\$defs'],indent=1)[:5000]); print([k for k in d['properties']])"
```

```
{
 "expected": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "quantity",
   "value"
  ],
  "properties": {
   "quantity": {
    "type": "string"
   },
   "value": {
    "type": "number"
   },
   "tolerance": {
    "type": "number",
    "minimum": 0
   },
   "unit": {
[... 83 more lines not kept]
```

**Agent**

Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/heiser-2025.yaml",
 "content": "# Claims for Heiser, Kiessler, Roggenbach, Ibanez, Wieckhorst, Helmchen, Gjorgjieva & Wahl\n# (2025), \"Brain-wide microstrokes affect the stability of memory circuits in the hippocampus\",\n# Nature Communications, doi:10.1038/s41467-025-58688-4, on DANDI:001184.\n#\n# Provenance: written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub\n# Actions\"), 2026-12-09, protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).\n#\n# Text read: the version of record (paper/10.1038-s41467-025-58688-4.txt, Europe PMC\n# PMC11992252, open access JATS): main text, figure legends, Methods, Data and Code\n# availability. The Supplementary Information (41467_2025_58688_MOESM1_ESM.pdf: Table S1 with\n# the test and exact p-value of every significant comparison, Table S2 with each mouse's ID,\n# strain, sex, group and neurons imaged per session, Figures S1 to S8 with legends) is in the\n# same text file and was read there; the PDF was not opened, as the text was legible. The\n# Source Data workbook and the Peer Review file are not under paper/ and were not read.\n# Figure panels were read from their legends and the Results; no claim needs a value read off\n# a plot.\n#\n# Code read (Code availability, Zenodo doi:10.5281/zenodo.14906653): the GitHub repository\n# Wahl-lab/Heiser_BrainwideMicrostrokes, tag v1, commit\n# 2bc9f982a7805f62087403634660c4a9a51cc74b (2025-01-28). It holds the DataJoint table code of\n# the analysis (vr_behavior/hheise_behav.py, experimental_groups/hheise_grouping.py,\n# 2p_imaging, single_cell_tracking, linear_corridor_analysis/hheise_placecell.py and\n# pc_classifier.py, place_cell_transitions, pvc/hheise_pvc.py, bayesian_decoder,\n# functional_connectivity with the Kiessler_Gjorgjieva scripts for Fig 4E to G and Fig 5A, C,\n# D), example files from one session of mouse 41, and animal_groups.csv (each mouse's group and\n# relative early and late performance). It is not runnable without the lab database. The\n# helper modules preprint.data_cleaning and placecell_heatmap_transition_functions\n# (transition_matrix, quantify_stability_split, stability_sankey) are imported but not in the\n# repository, and no code for Fig 1F, G, Fig 3A, Fig 5B, E, F, G, Figs S1 to S8 or the\n# statistics (run in Prism v10) is in it.\n#\n# Data the paper used (Methods; Table S2).\n# - 25 mice aged 5 to 7 months (5 male, 20 female): C57BL/6 with AAV GCaMP6f, GP5.17\n#   (Thy1-GCaMP6f) and one Snap25-Cre x CaMKII-tTA x Ai93D mouse. Table S2 lists the 20 mice\n#   the analyses use (IDs 33, 41, 63, 69, 83, 85, 86, 89, 90, 91, 93, 95, 108, 110, 111, 113,\n#   114, 115, 116, 122) with group: Sham 11 (33, 83, 91, 93, 95, 108, 111, 114, 115, 116, 122),\n#   Recovery 5 (85, 86, 89, 90, 113), No Recovery 4 (41, 63, 69, 110); Stroke is Recovery plus\n#   No Recovery (9). animal_groups.csv in the code also lists mouse 112 (Control); the code\n#   drops it from the neural analyses (no matched cells).\n# - Head-fixed mice ran a 4 m linear VR corridor with four 40 cm reward zones centred at 30,\n#   137, 243 and 350 cm; licks at a capacitive spout; rewards for licks in a zone. Two-photon\n#   imaging of CA1 (512 x 512 px, 830 x 830 um, 30 Hz), CaImAn ROIs and dF/F, CASCADE spike\n#   probabilities; cells matched across sessions by hand-confirmed tracking. Five baseline\n#   sessions over the healthy phase, microsphere (20 um) injection into the left common\n#   carotid artery or sham surgery on day 0 after the last baseline session, then sessions\n#   every third day up to 4 weeks. Histology 6 to 8 weeks after injection: microsphere counts\n#   and lesion volumes per Allen region, extrapolated to the whole brain. Sensorimotor tests\n#   (neurological deficit score, forelimb grasping, open field) outside the VR.\n# - Measured variables: VR position, running speed, licks, rewards, dF/F and deconvolved\n#   activity per ROI per session, ROI positions, cell matches across sessions; histology\n#   counts; sensorimotor scores.\n#\n# Definitions taken from the paper and code, used by the criteria below.\n# - Phases (Methods, Experimental stages & groups): healthy (before injection), early\n#   post-stroke (up to 7 days after injection), late post-stroke (more than 7 to 28 days).\n#   The code cuts differently in places: place_cell_transitions.py and\n#   stable_unstable_classification.py put days 1 to 7 in early (with days aligned to the 3-day\n#   grid, day 1 dropped from transitions); hheise_pvc.py puts pairs starting before day 6 in\n#   early; the Kiessler_Gjorgjieva utilities put days 1 to 6 in early and 7 on in late, and use\n#   the last three healthy sessions as healthy for Fig 5. The Methods cut is the main reading\n#   and the code's cut for the panel is a variant.\n# - Per-mouse values: \"data points in figures represent individual animals, with analyses\n#   performed per session and averaged across days of each experimental phase\" (Methods, Data\n#   management and statistical analysis). Values are mean +- SD unless a legend says SEM\n#   (Fig 5D, 5G, S5B).\n# - Task performance (Methods, Training protocol): licks binned in 120 spatial bins per\n#   session, lick probability per bin as the fraction of trials with at least one lick, spatial\n#   information SI = sum p_i (l_i / l) log2(l_i / l) with p_i the occupancy fraction. Relative\n#   performance divides by the mean of the last three healthy sessions (code README, section 2,\n#   and hheise_grouping.py, pre_days=3).\n# - Groups (Methods, Experimental stages & groups; Figure S7A; hheise_grouping.py): injected\n#   mice with mean relative performance below 75% in both early and late phases are No\n#   Recovery, below 75% in early only are Recovery; injected mice above 75% in both phases with\n#   sphere counts not above sham are pooled with sham. The code's early value is the mean over\n#   sessions from day 2 to the early cut (day 1 dropped unless include_d1); its late value is\n#   the mean of the last n sessions or of sessions from a late day, with n and the day held in\n#   the database, not the repository. Methods phase means are the main reading.\n# - Place cells (Methods, Linear corridor analysis): dF/F and occupancy binned in 5 cm bins\n#   (80 bins) over frames with speed above 5 cm/s, smoothed with a Gaussian (sigma 5 cm);\n#   putative fields above 25% of the difference between the maximum and the baseline (mean of\n#   the lowest quartile); fields at least 15 cm wide, mean dF/F in the field 6 times that\n#   outside, significant transients (at least 0.5 s above 3 sigma, sigma from the FWHM of the\n#   dF/F distribution) for at least 20% of the time in the field; p_pf from 1000 shuffles of\n#   50-frame pieces, p_pf <= 0.05. The parameter file in the code\n#   (linear_corridor_analysis/place_cell_params.txt) has trans_thresh 4 and fluo_infield 7\n#   where the Methods say 3 sigma and 6 times; the Methods are the main reading, the code's\n#   values a variant.\n# - Within-session stability (Methods): Pearson r of the spatial map between first and second\n#   halves of trials and between odd and even trials, Fisher z-transformed and averaged.\n# - Stable and unstable place cells (Methods, Linear corridor analysis, paragraph 3): per\n#   tracked cell, the Fisher-z mean of Pearson r between its spatial maps on session pairs 3\n#   days apart within a phase; the network baseline is the median of the healthy scores over\n#   all its tracked neurons; a place cell is stable in a phase when its score is above\n#   baseline, unstable when below; other cells are noncoding. Percentages use the tracked cells\n#   present in the phase as denominator (stable_unstable_classification.py, ignore_lost=True).\n#   How a cell counts as a place cell over a phase of several sessions is in the missing\n#   quantify_stability_split; readings (a) a place cell in at least one session of the phase,\n#   (b) in at least half of its sessions.\n# - Transition probabilities (Results, Microstrokes induce place cell turn-over; Fig 2 legend;\n#   place_cell_transitions.py, stable_unstable_classification.py): for Fig 2B, C, per mouse\n#   and phase, the counts of tracked cells going from class A on one session to class B on the\n#   session 3 days later, summed over the session pairs of the phase (the pair belongs to the\n#   phase of its later session), row-normalised to percent, cells lost on either session left\n#   out. For Fig 2D and S3, the classes are the per-phase stable, unstable and noncoding\n#   classes, healthy to early and early to late. dP is the true percentage minus the mean\n#   over shuffles in which the first-session (or first-phase) labels are permuted: 1000\n#   shuffles in place_cell_transitions.py, 500 in stable_unstable_classification.py.\n# - Population vector correlation (Methods, Population vector correlation; hheise_pvc.py): for\n#   cells matched on two sessions 3 days apart, PVC(x, y) as the Methods' equation 3 over the\n#   80-bin spatial maps; the curve is the mean over positions at each offset. The y-intercept\n#   is the curve at offset 0. The slope is the steepest negative first difference within the\n#   first 21 bins (0 to 105 cm; the Methods say 0 to 100 cm), as an absolute value; the paper\n#   gives no unit, and its values (about 0.3 to 1.4) and the README's example (1.45) are on\n#   the scale of PVC change per metre. The Methods say spatial activity maps (dF/F); the code\n#   uses binned CASCADE spike rates (bin_spikerate). The dF/F maps are the main reading, spike\n#   rates a variant. Session-pair phases follow Fig 4 and Table S1: Healthy-Healthy,\n#   Healthy-Stroke (last healthy to first post-injection session), Early-Early, Late-Late.\n# - Bayesian decoder (Methods, Bayesian decoder; hheise_decoder.py, decoder_params.txt): top\n#   100 neurons by within-session stability, dF/F, running frames only, spatial maps smoothed\n#   with a Gaussian of one bin, per-bin SD floored at the neuron's mean SD, likelihood from a\n#   window of +-0.5 s, occupancy prior, normal trials only; within session by leaving one trial\n#   out, averaged over trials; cross session trained on the whole last healthy session. Accuracy\n#   is the fraction of frames whose bin is predicted exactly; reward-zone sensitivity is the\n#   fraction of in-zone frames predicted in a zone, with zone borders widened by one bin each\n#   side (hheise_decoder.quantify_error). Chance is 1.25% and 43.75% (Fig 3 legend).\n# - Pairwise activity (Methods, Analysis of pairwise firing activity between neurons;\n#   figure-5cd.py and its precompute script): Pearson r of dF/F traces between all pairs of\n#   imaged cells per session; a pair is highly correlated when its r is above the session's\n#   95th percentile. The percentage of place cell pairs is the number of place cell to place\n#   cell pairs above the percentile over all place cell to place cell pairs\n#   (fraction_pc_pc_above_div_totalcount; chance 5%, Fig 5D legend). The healthy value is the\n#   mean of the last three healthy sessions (avg_over_columns, last3=True).\n# - Functional network similarity (Results, Stability, precision and persistence, paragraph 5;\n#   figure-4-extract-similarity-matrices.py): per session the Pearson correlation matrix of the\n#   tracked cells' spatial dF/F maps; for each pair of sessions the cosine similarity of the\n#   lower triangles over the cells present on both.\n# - Statistics (Methods, Data management; legends; Table S1): two-way repeated-measures ANOVA\n#   with Greenhouse-Geisser correction (group between mice, phase within) and Tukey-Kramer\n#   comparisons, run in Prism. Which comparisons form the Tukey family is not stated; readings\n#   (a) all group-by-phase cell means, (b) groups within each phase and phases within each\n#   group. Prism switches to a REML mixed-effects model when values are missing (Table S1\n#   lists it for Fig 2C and 3A); a mouse missing a phase is kept in that model. One-sample\n#   t-tests against 0 are Bonferroni-corrected; the family is read as the transitions the\n#   panel shows for that group (2 in Fig 2B, C; 9 in Fig 2D and S3).\n#\n# Details the paper and code leave open, with the readings named in the criteria: the phase\n# cut (Methods against code, above); how a cell is a place cell over a phase; the Tukey family;\n# the Bonferroni family; the unit of the PVC slope; which pairs and what \"close\" means for the\n# reward-zone analysis (fig5g claims); what \"healthy-healthy\" pools in Fig 4G; the number of\n# mice in some Fig 5 panels (S5B gives Recovery 4 and No Recovery 3 without saying which mice\n# were left out).\n#\n# Table S1 and the Results differ in three places, recorded in the claims: Fig 3F late\n# post-stroke Sham against No-Recovery (text p = 0.007, table 0.006); Fig 4C Healthy-Stroke\n# Recovery against Sham (text 0.009, table 0.010); the Results cite Figure S5D for noncoding\n# pairs, which the supplement and Table S1 call S5B.\nschema_version: 2\npaper: doi:10.1038/s41467-025-58688-4\nclaims:\n- id: figs1-spheres-under-window\n  statement: Microspheres were directly visible under the hippocampal imaging window in 4 of 20\n    animals.\n  source: Results, Microstrokes impair spatial memory and place cell stability, paragraph 2;\n    Figure S1A\n  quote: Microspheres were found directly visible under the hippocampal window (Figure S1A ) in\n    4 out of 20 animals.\n  expected:\n  - quantity: animals with microspheres visible under the window\n    value: 4\n    tolerance: 0\n  criterion: Read from the imaging data (red-fluorescent spheres in the field of view) or the\n    session metadata if the dataset records them. The count is exact (tolerance 0), as a\n    count of 4 has no 10% margin; reproduced when the same 4 of the 20 mice are found.\n- id: figs1e-lesion-sphere-correlation\n  statement: Lesion volume and microsphere load are strongly correlated across mice\n    (Spearman rho 0.84, p < 0.001; linear regression R2 0.94, slope 0.001).\n  source: Results, Microstrokes impair spatial memory and place cell stability, paragraph 2;\n    Figure S1E\n  quote: >-\n    Lesion volume and microsphere load were strongly correlated (Spearman's ρ = 0.84, p < 0.001;\n    linear regression model: slope = 0.001, R² = 0.94; Figure S1E )\n  statistics:\n  - test: Spearman correlation\n    statistic: rho = 0.84\n    p: 0.001\n    p_relation: \"<\"\n    n: 13 mice\n  expected:\n  - quantity: Spearman rho, total lesion volume against microsphere count\n    value: 0.84\n    tolerance: 0.084\n  - quantity: R2 of the linear regression\n    value: 0.94\n    tolerance: 0.094\n  criterion: Per mouse, the extrapolated whole-brain microsphere count against the summed\n    lesion volume (Methods, Image analysis), over the 13 mice with lesion data (Figure S1E\n    legend). Reproduced when rho and R2 are within tolerance and the Spearman p < 0.001.\n- id: figs1f-region-distribution\n  statement: Most microspheres and lesions lie in the neocortex (spheres 39.3%, lesions 31.3%)\n    and the hippocampus (spheres 13.8%, lesions 14.2%), with others in subcortical regions\n    such as thalamus and striatum.\n  source: Results, Microstrokes impair spatial memory and place cell stability, paragraph 2;\n    Figure S1F\n  quote: >-\n    Most microspheres and lesions were located in the neocortex (spheres: 39.3 ± 2.2%, lesions:\n    31.3 ± 4.3%), and in the hippocampus (spheres: 13.8 ± 1.7%, lesions: 14.2 ± 3.5%; Figure S1F\n    ), but also subcortically, e.g. in the thalamus and striatum\n  expected:\n  - quantity: fraction of spheres in neocortex\n    value: 39.3\n    tolerance: 2.2\n    unit: percent\n  - quantity: fraction of lesion volume in neocortex\n    value: 31.3\n    tolerance: 4.3\n    unit: percent\n  - quantity: fraction of spheres in hippocampus\n    value: 13.8\n    tolerance: 1.7\n    unit: percent\n  - quantity: fraction of lesion volume in hippocampus\n    value: 14.2\n    tolerance: 3.5\n    unit: percent\n  criterion: Per mouse, the fraction of its spheres (22 mice) and of its lesion volume (16\n    mice) in each region group of Figure S1F (hippocampus, neocortex, striatum, thalamus,\n    white matter, other, as in the Methods, Image analysis), then the mean over mice.\n    Tolerances are the stated spreads. Reproduced when the four means are within tolerance.\n- id: fig1e-expert-licking\n  statement: Expert mice lick mainly in the reward zones, with more than 60% of licks inside\n    them.\n  source: Results, Microstrokes impair spatial memory and place cell stability, paragraph 3;\n    Figure 1E\n  quote: expert mice learned to lick for water primarily in reward zones ( > 60% licks within\n    reward zones, Fig. 1E )\n  expected:\n  - quantity: licks within reward zones in expert (healthy) sessions\n    value: 60\n    unit: percent, lower bound\n  criterion: Per healthy session, the percentage of licks whose position lies in a reward zone\n    (40 cm zones centred at 30, 137, 243 and 350 cm, Methods, Virtual environment and task),\n    averaged per mouse. The paper does not say whether the 60% holds for the mean mouse or\n    for each mouse; readings (a) the mean over the 20 mice exceeds 60%, (b) most mice exceed\n    60%. Reproduced when either holds. The Methods note six mice (33, 69, 91, 93, 110, 122)\n    with anticipatory licking for which lick hits understate performance; their values are\n    reported apart.\n- id: fig1f-spheres-performance\n  statement: The more microspheres a mouse has, the worse its VR task performance, most\n    clearly early after stroke (Pearson r = -0.53, p = 0.01).\n  source: Results, Microstrokes impair spatial memory and place cell stability, paragraph 4;\n    Figure 1F\n  quote: The more microspheres we found post-mortem in the brain, the worse was the performance\n    of the animals in the VR corridor, particularly early (within 7 days) after stroke (r =\n    -0.53, p = 0.01; Pearson correlation, Fig. 1F ).\n  statistics:\n  - about: early post-stroke\n    test: Pearson correlation\n    statistic: r = -0.53\n    p: 0.01\n  expected:\n  - quantity: Pearson r, sphere count against early post-stroke task performance\n    value: -0.53\n    tolerance: 0.053\n  criterion: Per mouse with histology, the extrapolated whole-brain sphere count against its\n    mean SI task performance (bits) in the early phase (Figure 1F legend). Reproduced when r is\n    within tolerance and p <= 0.05; partially when r is negative with p <= 0.05 outside the\n    tolerance. The healthy and late correlations are reported.\n- id: fig1g-performance-neural-correlations\n  statement: After microstrokes, mice with poor task performance have lower mean firing rates\n    of CA1 neurons, a lower place cell ratio and lower within-session stability; task\n    performance correlates positively with these three metrics.\n  source: Results, Microstrokes impair spatial memory and place cell stability, paragraph 4;\n    Figure 1G\n  quote: Similarly, after induction of microstrokes animals with poor task performance displayed\n    lower mean firing rates of CA1 neurons, a lower place cell ratio ... and a reduced stability\n    of place cells to remain place cells across trials in individual sessions\n  criterion: Per mouse and phase, mean SI task performance against (1) the place cell ratio\n    (percentage of imaged cells that are place cells), (2) the mean within-session stability of\n    its cells, (3) the mean firing rate from CASCADE spike probabilities (Methods, Two-photon\n    imaging); Pearson r with 95% confidence intervals (Figure 1G legend). The paper does not\n    say which cells enter (2); readings (a) all imaged cells, (b) place cells only (the\n    Results speak of \"stability of place cells\"). Reproduced when, in the early or the late\n    post-stroke phase, all three r are positive with intervals above 0 under a reading;\n    partially when two of three are.\n- id: figs1h-no-region-effect\n  statement: A generalized linear model finds no significant association between the number of\n    microspheres in any brain region and the early post-stroke task performance.\n  source: Results, Microstrokes impair spatial memory and place cell stability, paragraph 4;\n    Figure S1H\n  quote: A generalized linear model revealed no significant association between the number of\n    microspheres in a distinct brain region and the cognitive performance in the VR corridor\n    early after stroke (Figure S1H ) or metrics of neural coding (Figure S1I )\n  criterion: A claim of absence, judged on the paper's test (Methods, Image analysis, paragraph\n    3); a GLM (statsmodels, Gamma family, identity link) of the mean relative task performance\n    in early and in late phases on the sphere counts in hippocampus, neocortex, striatum,\n    thalamus, white matter and other; for the neural metrics an OLS regression on the same\n    counts. Reproduced when no region coefficient has p < 0.05; not reproduced when any has.\n    Coefficients and their 95% intervals are reported either way. The neural metrics of\n    Figure S1I are not named in the text; those of Figure 1G are used.\n- id: figs1g-visual-areas\n  statement: The relative number of microspheres in visual areas does not correlate\n    significantly with task performance after stroke.\n  source: Results, Microstrokes impair spatial memory and place cell stability, paragraph 4;\n    Figure S1G\n  quote: We found no significant correlation between the number of microspheres stuck in visual\n    areas and the task performance after stroke\n  criterion: A claim of absence, judged on the paper's test, Pearson correlation (Table S1, S1G)\n    of the fraction of a mouse's spheres in Allen VIS areas against its relative task\n    performance, early and late, at p < 0.05. Reproduced when neither is significant; r is\n    reported.\n- id: figs2-transient-motor-deficit\n  statement: Microstroke mice show only a transient neurological deficit and a forelimb grasping\n    deficit on day 2 after stroke, with no impairment of locomotion or licking in the VR.\n  source: Results, Microstrokes impair spatial memory and place cell stability, paragraph 4;\n    Figure S2A to S2E; Table S1\n  quote: Animals with microstrokes displayed only transient, very minor neurological deficits on\n    day 2 after stroke (Figure S2A, B ), whereas we observed no impairment of task-relevant motor\n    abilities\n  statistics:\n  - about: neurological deficit score, healthy against day 2\n    test: RM mixed-effects model with REML, Bonferroni\n    p: 0.018\n    corrected: Bonferroni\n    n: 13 mice\n  - about: grasping success, healthy against day 2\n    test: RM one-way ANOVA with GG, Bonferroni\n    p: 0.034\n    corrected: Bonferroni\n  criterion: Scores per test day as in Figure S2A, B, if the dataset holds them; healthy\n    against each later day with Bonferroni correction. Reproduced when day 2 differs from\n    healthy at p < 0.05 and no later day does. The VR parts are judged in\n    figs2-no-licking-speed-change.\n- id: figs2-no-licking-speed-change\n  statement: Microstrokes do not change running speed or licks per trial in the VR; sham and\n    stroke mice do not differ before or after surgery.\n  source: Results, Microstrokes impair spatial memory and place cell stability, paragraph 3;\n    Figure S2D to S2F\n  quote: Notably, microstrokes did not affect the licking rate itself, as sham and stroke mice\n    did not show significant differences before and after stroke induction (Figure S2E, F ).\n  criterion: A claim of absence. Per mouse and phase, mean running speed in the VR (Sham 11\n    against Stroke 9) and mean licks per trial (Sham, Recovery, No Recovery); two-way RM ANOVA\n    with GG and Tukey-Kramer (Figure S2 legend). Reproduced when no between-group comparison\n    within a phase has p < 0.05; not reproduced when any has. Table S1 lists within-group\n    changes in licks (Sham healthy against early, p = 0.001; Recovery healthy against early, p\n    = 0.048, early against late, p = 0.001), which the claim does not cover; they are reported.\n- id: figs2c-open-field\n  statement: In the open field in the first week after surgery, stroke mice moved more than\n    sham mice (2506 against 2472 cm, p = 0.006).\n  source: Figure S2C\n  quote: Stroke mice were more active than sham mice in the post-stroke session (Sham: 2472±92\n    cm, Stroke: 2506±96 cm, p=0.006).\n  statistics:\n  - test: RM two-way ANOVA, Fisher's LSD with Bonferroni\n    p: 0.006\n    n: 22 stroke and 15 sham mice\n  expected:\n  - quantity: sham distance moved, post-stroke\n    value: 2472\n    tolerance: 92\n    unit: cm\n  - quantity: stroke distance moved, post-stroke\n    value: 2506\n    tolerance: 96\n    unit: cm\n  criterion: Total distance in the 6 min open field session (Methods, Open Field test), if the\n    dataset holds it. Reproduced when both means are within tolerance and the post-stroke\n    group difference has p < 0.05. Table S1 gives this comparison as p = 0.024, which is\n    reported.\n- id: fig1j-fewer-stable-place-cells\n  statement: Mice with microstrokes have fewer stable place cells than sham mice both early\n    (2.9% against 14.7%) and late (10.8% against 24.4%) after stroke.\n  source: Results, Microstrokes impair spatial memory and place cell stability, paragraph 5;\n    Figure 1J\n  quote: >-\n    animals with microstrokes had significantly fewer stable place cells, both early and late\n    after stroke compared to sham animals (fraction of stable place cells early after stroke:\n    Sham: 14.7 ± 3.3% versus Stroke: 2.9 ± 1.3%, p = 0.005; fraction of stable place cells late\n    after stroke: Sham: 24.4 ± 4.5% versus Stroke: 10.8 ± 3.2%, p = 0.025; Fig. 1J )\n  statistics:\n  - about: early post-stroke, Sham against Stroke\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.005\n    n: 11 sham and 9 stroke mice\n  - about: late post-stroke, Sham against Stroke\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.025\n    n: 11 sham and 9 stroke mice\n  expected:\n  - quantity: stable place cells, sham, early\n    value: 14.7\n    tolerance: 3.3\n    unit: percent of tracked cells\n  - quantity: stable place cells, stroke, early\n    value: 2.9\n    tolerance: 1.3\n    unit: percent of tracked cells\n  - quantity: stable place cells, sham, late\n    value: 24.4\n    tolerance: 4.5\n    unit: percent of tracked cells\n  - quantity: stable place cells, stroke, late\n    value: 10.8\n    tolerance: 3.2\n    unit: percent of tracked cells\n  depends_on:\n  - fig3a-outcome-groups\n  criterion: Stable, unstable and noncoding cells per mouse and phase as defined in the\n    header; Stroke is the 9 Recovery and No Recovery mice. Two-way RM ANOVA with GG and\n    Tukey-Kramer, under the Tukey readings of the header. Reproduced when, under one reading\n    of the place cell rule and the phase cut, the four values are within tolerance and both\n    Sham against Stroke comparisons have p < 0.05 with Stroke lower; partially when the\n    comparisons hold but values fall outside tolerance, or one comparison holds.\n- id: fig1l-more-noncoding-cells\n  statement: Late after stroke, stroke mice have more noncoding cells than sham mice (79.3%\n    against 64.1%).\n  source: Results, Microstrokes impair spatial memory and place cell stability, paragraph 5;\n    Figure 1L\n  quote: >-\n    Stroke mice also had significantly more non-coding cells than sham animals (fraction of\n    non-coding cells late after stroke: Sham: 64.1 ± 5.5% versus Stroke: 79.3 ± 4.4%, p = 0.046;\n    Fig. 1L )\n  statistics:\n  - test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.046\n    n: 11 sham and 9 stroke mice\n  expected:\n  - quantity: noncoding cells, sham, late\n    value: 64.1\n    tolerance: 5.5\n    unit: percent of tracked cells\n  - quantity: noncoding cells, stroke, late\n    value: 79.3\n    tolerance: 4.4\n    unit: percent of tracked cells\n  depends_on:\n  - fig1j-fewer-stable-place-cells\n  criterion: As fig1j-fewer-stable-place-cells, for the noncoding class. Reproduced when both\n    values are within tolerance and the late Sham against Stroke comparison has p < 0.05 with\n    Stroke higher; partially when only one of the two holds.\n- id: fig1k-unstable-unchanged\n  statement: The fraction of unstable place cells does not change in either group.\n  source: Results, Microstrokes impair spatial memory and place cell stability, paragraph 5;\n    Figure 1K\n  quote: while the fraction of unstable place cells remained unchanged for both groups (Fig. 1K\n    )\n  depends_on:\n  - fig1j-fewer-stable-place-cells\n  criterion: A claim of absence, judged on the paper's test, two-way RM ANOVA with GG and\n    Tukey-Kramer on the unstable fraction (Figure 1 legend), at p < 0.05. Reproduced when no\n    comparison between groups or between phases is significant; not reproduced when any is.\n- id: fig2b-healthy-transitions\n  statement: In healthy networks, place cells remain place cells 3 days later more often than\n    chance (dP 13.5%), and noncoding cells become place cells less often than chance (dP\n    -1.3%).\n  source: Results, Microstrokes induce place cell turn-over, paragraph 1; Figure 2B\n  quote: >-\n    We found that place cells were more likely to remain place cells than chance level, and\n    noncoding cells less likely to become place cells than the chance level of 0 (place cell to\n    place cell (PC-PC) transitions: 13.5 ± 2.4%, p < 0.001; noncoding cell to place cell\n    transitions (NC-PC): -1.3 ± 0.4%, p = 0.004; Fig. 2B ).\n  statistics:\n  - about: PC-PC dP against 0\n    test: one-sample two-sided t-test\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Bonferroni\n    n: 20 mice\n  - about: NC-PC dP against 0\n    test: one-sample two-sided t-test\n    p: 0.004\n    corrected: Bonferroni\n    n: 20 mice\n  - about: PC-PC against NC-NC\n    test: Wilcoxon matched-pairs signed-rank test\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: PC-PC dP, healthy\n    value: 13.5\n    tolerance: 2.4\n    unit: percentage points\n  - quantity: NC-PC dP, healthy\n    value: -1.3\n    tolerance: 0.4\n    unit: percentage points\n  criterion: dP per mouse for healthy session pairs 3 days apart, as in the header, for the 20\n    mice; one-sample two-sided t-tests against 0, Bonferroni over the two transitions.\n    Reproduced when both means are within tolerance and both tests have p < 0.05 in the\n    stated direction; partially when the signs and tests hold outside tolerance.\n- id: fig2c-early-turnover\n  statement: Early after stroke, transitions of stroke mice are at chance level (PC-PC dP 1.4%,\n    p = 0.580; NC-PC -0.9%, p = 0.219), and PC-PC dP is lower than in sham mice, which keep\n    place cells above chance.\n  source: Results, Microstrokes induce place cell turn-over, paragraph 1; Figure 2C left\n  quote: >-\n    in stroke mice the probability of place cells keeping and non-coding cells changing their\n    functional identities were at chance level in the early phase after stroke (Stroke group\n    early post-stroke: PC-PC transitions: 1.4 ± 2.4%, p = 0.580; NC-PC transitions: -0.9 ± 0.7%,\n    p = 0.219; Fig. 2C left), and significantly lower than in sham mice (PC-PC transitions: Sham\n    group versus Stroke group: p < 0.001; Fig. 2C left)\n  statistics:\n  - about: stroke PC-PC dP against 0, early\n    test: one-sample two-sided t-test\n    p: 0.58\n    corrected: Bonferroni\n  - about: stroke NC-PC dP against 0, early\n    test: one-sample two-sided t-test\n    p: 0.219\n    corrected: Bonferroni\n  - about: PC-PC dP, Sham against Stroke, early\n    test: RM mixed-effects model with REML, Bonferroni\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Bonferroni\n  - about: sham PC-PC dP against 0, early\n    test: one-sample two-sided t-test\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Bonferroni\n  - about: sham NC-PC dP against 0, early\n    test: one-sample two-sided t-test\n    p: 0.008\n    corrected: Bonferroni\n  expected:\n  - quantity: stroke PC-PC dP, early\n    value: 1.4\n    tolerance: 2.4\n    unit: percentage points\n  - quantity: stroke NC-PC dP, early\n    value: -0.9\n    tolerance: 0.7\n    unit: percentage points\n  depends_on:\n  - fig2b-healthy-transitions\n  - fig3a-outcome-groups\n  criterion: dP per mouse for early session pairs, as in the header, Sham (11) and Stroke (9).\n    For the chance-level part, a claim of absence on the paper's test (one-sample t-tests,\n    Bonferroni over two); for the group difference, a mixed-effects model (REML) of dP on\n    group and transition type with Bonferroni comparisons. Reproduced when the stroke means\n    are within tolerance, neither stroke test is significant, sham PC-PC is above 0 (p < 0.05)\n    and Sham PC-PC exceeds Stroke PC-PC at p < 0.05; partially when the group difference holds\n    and one of the other parts fails.\n- id: fig2c-late-reconsolidation\n  statement: Late after stroke the turn-over is over; stroke mice again keep place cells above\n    chance (PC-PC dP 16.2%) and noncoding cells become place cells below chance (NC-PC -0.8%),\n    as in sham mice.\n  source: Results, Microstrokes induce place cell turn-over, paragraph 1; Figure 2C right\n  quote: >-\n    the turn-over was only transient and the network re-consolidated during the late post-stroke\n    phase, where stroke animals had place cells retaining their function above chance level and\n    non-coding cells switching function below chance level (Stroke group late post-stroke: PC-PC\n    transitions: 16.2 ± 3.8%, p = 0.004; NC-PC transitions: -0.8 ± 0.3%, p = 0.025; Fig. 2C\n    right)\n  statistics:\n  - about: stroke PC-PC dP against 0, late\n    test: one-sample two-sided t-test\n    p: 0.004\n    corrected: Bonferroni\n  - about: stroke NC-PC dP against 0, late\n    test: one-sample two-sided t-test\n    p: 0.025\n    corrected: Bonferroni\n  expected:\n  - quantity: stroke PC-PC dP, late\n    value: 16.2\n    tolerance: 3.8\n    unit: percentage points\n  - quantity: stroke NC-PC dP, late\n    value: -0.8\n    tolerance: 0.3\n    unit: percentage points\n  depends_on:\n  - fig2c-early-turnover\n  criterion: As fig2c-early-turnover, for late session pairs. Reproduced when both means are\n    within tolerance and both tests have p < 0.05 in the stated direction; partially when the\n    signs and the PC-PC test hold.\n- id: fig2d-sham-class-maintenance\n  statement: From the healthy to the early post-stroke phase, sham mice keep stable place cells\n    and noncoding cells in their class above chance (sPC-sPC dP 14.7%, NC-NC 6.8%), switch\n    between them below chance (NC-sPC -6.4%, sPC-NC -15.0%), and unstable place cells tend to\n    become stable (uPC-sPC 4.2%, uPC-NC -6.9%).\n  source: Results, Microstrokes induce place cell turn-over, paragraph 2; Figure 2D\n  quote: >-\n    in sham animals stable place cells (sPC, yellow) and noncoding cells (NC, grey) preferably\n    maintained their function compared to chance level (Sham group: NC-NC transitions: 6.8 ±\n    2.1%, p = 0.009; sPC-sPC transitions: 14.7 ± 2.2%, p < 0.001, Fig. 2D ). The transition to\n    other functional classes was less likely (Sham group: NC-sPC transitions: -6.4 ± 2.1%, p =\n    0.012; sPC-NC transitions: -15.0 ± 1.8%, p < 0.001)\n  statistics:\n  - about: sham NC-NC\n    test: one-sample two-sided t-test\n    p: 0.009\n    corrected: Bonferroni\n  - about: sham sPC-sPC\n    test: one-sample two-sided t-test\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Bonferroni\n  - about: sham NC-sPC\n    test: one-sample two-sided t-test\n    p: 0.012\n    corrected: Bonferroni\n  - about: sham sPC-NC\n    test: one-sample two-sided t-test\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Bonferroni\n  - about: sham uPC-sPC\n    test: one-sample two-sided t-test\n    p: 0.027\n    corrected: Bonferroni\n  - about: sham uPC-NC\n    test: one-sample two-sided t-test\n    p: 0.004\n    corrected: Bonferroni\n  expected:\n  - quantity: sham NC-NC dP\n    value: 6.8\n    tolerance: 2.1\n    unit: percentage points\n  - quantity: sham sPC-sPC dP\n    value: 14.7\n    tolerance: 2.2\n    unit: percentage points\n  - quantity: sham NC-sPC dP\n    value: -6.4\n    tolerance: 2.1\n    unit: percentage points\n  - quantity: sham sPC-NC dP\n    value: -15.0\n    tolerance: 1.8\n    unit: percentage points\n  - quantity: sham uPC-sPC dP\n    value: 4.2\n    tolerance: 1.6\n    unit: percentage points\n  - quantity: sham uPC-NC dP\n    value: -6.9\n    tolerance: 1.8\n    unit: percentage points\n  depends_on:\n  - fig1j-fewer-stable-place-cells\n  criterion: Per sham mouse, the healthy and early classes of cells tracked in both phases;\n    row-normalised transition percentages minus the shuffle mean (500 shuffles), as in the\n    header; one-sample t-tests against 0, Bonferroni over the nine transitions. Reproduced\n    when, under one reading of the place cell rule and phase cut, at least five of the six\n    means are within tolerance and the six tests have p < 0.05 in the stated direction;\n    partially when the four NC and sPC tests hold.\n- id: fig2d-stroke-class-loss\n  statement: In stroke mice, healthy to early transitions between all classes are at chance\n    level (e.g. sPC-sPC dP 2.6%, sPC-NC -2.8%), and stable place cells keep their class less\n    often (p = 0.004) and become noncoding more often (p < 0.001) than in sham mice.\n  source: Results, Microstrokes induce place cell turn-over, paragraph 2; Figure 2D\n  quote: >-\n    This was in strong contrast to stroke animals, where transition probabilities between all\n    three classes were at chance level early after stroke (Stroke group: e.g. sPC-sPC\n    transitions: 2.6 ± 1.6%, p = 0.134; sPC-NC transitions: -2.8 ± 1.7%, p = 0.142, Fig. 2D ),\n    and stable place cells retained their function significantly less often ( p = 0.004), while\n    becoming non-coding more often than in sham animals ( p < 0.001).\n  statistics:\n  - about: stroke sPC-sPC against 0\n    test: one-sample two-sided t-test\n    p: 0.134\n    corrected: Bonferroni\n  - about: stroke sPC-NC against 0\n    test: one-sample two-sided t-test\n    p: 0.142\n    corrected: Bonferroni\n  - about: sPC-sPC, Sham against Stroke\n    test: two-way RM ANOVA, Bonferroni\n    p: 0.004\n    corrected: Bonferroni\n  - about: sPC-NC, Sham against Stroke\n    test: two-way RM ANOVA, Bonferroni\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Bonferroni\n  expected:\n  - quantity: stroke sPC-sPC dP\n    value: 2.6\n    tolerance: 1.6\n    unit: percentage points\n  - quantity: stroke sPC-NC dP\n    value: -2.8\n    tolerance: 1.7\n    unit: percentage points\n  depends_on:\n  - fig2d-sham-class-maintenance\n  criterion: As fig2d-sham-class-maintenance for the 9 stroke mice. The chance-level part is a\n    claim of absence on the paper's tests (one-sample t-tests, Bonferroni over nine); the\n    group part a two-way RM ANOVA of dP on group and transition with Bonferroni comparisons.\n    Reproduced when no stroke transition differs from 0, the two stroke means are within\n    tolerance, and both group comparisons have p < 0.05 in the stated direction; partially\n    when the group comparisons hold and another part fails.\n- id: figs3-late-partial-recovery\n  statement: From the early to the late phase, stroke mice show a trend toward recovered\n    stability, with stable place cell transitions resembling sham, but their transitions are\n    not different from chance except NC-NC, while sham mice keep several transitions off\n    chance.\n  source: Results, Microstrokes induce place cell turn-over, paragraph 2; Figure S3; Table S1\n  quote: On the long-term, stroke animals appeared to show a trend of recovering stability, with\n    transition probabilities of stable place cells becoming similar to sham animals, although\n    individual transitions were still not significantly different from chance level due to an\n    increased variance (Figure S3 ).\n  statistics:\n  - about: stroke NC-NC against 0\n    test: one-sample t-test\n    p: 0.027\n    corrected: Bonferroni\n    n: 6 to 9 stroke mice\n  - about: sham sPC-sPC against 0\n    test: one-sample t-test\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Bonferroni\n    n: 11 sham mice\n  - about: sham sPC-NC against 0\n    test: one-sample t-test\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Bonferroni\n    n: 11 sham mice\n  depends_on:\n  - fig2d-sham-class-maintenance\n  criterion: Early to late transitions as fig2d-sham-class-maintenance. Reproduced when, for\n    stroke mice, no sPC transition differs from 0 (Bonferroni over nine) and no sPC-sPC or\n    sPC-NC Sham against Stroke comparison (two-way RM ANOVA, Bonferroni) has p < 0.05, while\n    sham sPC-sPC is above and sPC-NC below 0 at p < 0.05.\n- id: fig3a-outcome-groups\n  statement: All stroke mice have a task deficit 3 days after stroke; four do not recover\n    (No-Recovery, chronic deficit) and five recover within 10 days (Recovery), while sham mice\n    keep their performance.\n  source: Results, Functional stability of spatial coding influences cognitive outcome,\n    paragraph 1; Figure 3A; Figure S7A; Table S2\n  quote: all stroke mice displayed a significant cognitive deficit 3 days after stroke ( < 75%\n    below their healthy baseline, Fig. 3A ). However, while some animals recovered from the\n    cognitive deficits within 10 days after stroke (\"Recovery\" group, Fig. 3A ), this was not the\n    case for other animals that showed a chronic cognitive deficit\n  expected:\n  - quantity: No-Recovery mice\n    value: 4\n    tolerance: 0\n  - quantity: Recovery mice\n    value: 5\n    tolerance: 0\n  criterion: Relative task performance and groups as in the header. Group sizes are counts of\n    a rule, so the tolerance is 0. Reproduced when the rule assigns each of the 20 mice of\n    Table S2 the group the table gives (No Recovery 41, 63, 69, 110; Recovery 85, 86, 89, 90,\n    113; the other injected mice above 75%), under the Methods phase means or the code's early\n    mean (day 1 left out); partially when at most two mice differ. The mice whose group\n    changes between readings are named. The sham-operated mice are those without injection\n    (hard-coded 91, 111, 115, 122 in hheise_grouping.py); the sphere-count condition for\n    pooling is judged with figs1c-sphere-counts. Later claims use the Table S2 groups.\n- id: fig3a-performance-time-course\n  statement: Task performance relative to baseline falls after stroke depending on the outcome\n    group, with a significant group by time interaction.\n  source: Figure 3A legend; Table S1\n  quote: >-\n    A mixed-effects model with the Greenhouse-Geisser correction and Tukey-Kramer multiple\n    comparisons test revealed significantly reduced task performances depending on the stroke\n    outcome group (F Group×Time (22, 180) = 5.380, p < 0.001).\n  statistics:\n  - about: group by time interaction\n    test: mixed-effects model (REML) with GG\n    statistic: F(22, 180) = 5.380\n    p: 0.001\n    p_relation: \"<\"\n  - about: day 3, No-Recovery against Sham\n    test: Tukey-Kramer\n    p: 0.001\n    p_relation: \"<\"\n  - about: day 3, Recovery against Sham\n    test: Tukey-Kramer\n    p: 0.001\n    p_relation: \"<\"\n  - about: day 18, No-Recovery against Sham\n    test: Tukey-Kramer\n    p: 0.001\n    p_relation: \"<\"\n  - about: day 18, No-Recovery against Recovery\n    test: Tukey-Kramer\n    p: 0.02\n  depends_on:\n  - fig3a-outcome-groups\n  criterion: Per mouse and session, relative SI performance; post-injection sessions aligned to\n    the 3-day grid (place_cell_transitions.py align_days); the interaction df (22) implies 3\n    groups and 12 time points. A mixed-effects model (REML) of performance on group, time and\n    their interaction, with GG. Reproduced when the interaction has p < 0.05 and both stroke\n    groups are below sham on day 3 at p < 0.05 (Tukey-Kramer); partially when only the\n    interaction holds.\n- id: figs1d-lesion-size-outcome\n  statement: No-Recovery mice have larger individual lesions than Recovery mice.\n  source: Results, Functional stability of spatial coding influences cognitive outcome,\n    paragraph 1; Figure S1D\n  quote: Notably, No-Recovery animals had also significantly larger lesions than Recovery mice in\n    post-mortem histological analysis (Figure S1D ).\n  statistics:\n  - test: Mann-Whitney test\n    p: 0.001\n    p_relation: \"<\"\n    n: 175 Recovery and 219 No-Recovery lesions\n  depends_on:\n  - fig3a-outcome-groups\n  criterion: Volumes of individual lesions (Methods, Image analysis, paragraph 2) pooled per\n    group; two-sided Mann-Whitney test. Reproduced when No-Recovery lesions are larger at p <\n    0.001; partially at p < 0.05.\n- id: figs1c-sphere-counts\n  statement: Extrapolated whole-brain microsphere counts are higher in Recovery and No-Recovery\n    mice than in sham-operated mice.\n  source: Figure S1C; Table S1\n  inferred: The legend describes the panel and its test; the group differences are read from\n    Table S1 (Sham against Recovery p = 0.049, Sham against No Recovery p = 0.025). No sentence\n    states them.\n  statistics:\n  - about: Sham against Recovery\n    test: Kruskal-Wallis, Dunn\n    p: 0.049\n    n: 2 sham, 9 no-deficit, 5 Recovery, 4 No-Recovery mice\n  - about: Sham against No Recovery\n    test: Kruskal-Wallis, Dunn\n    p: 0.025\n  depends_on:\n  - fig3a-outcome-groups\n  criterion: Kruskal-Wallis across Sham (2), No Deficit (9), Recovery (5) and No Recovery (4),\n    Dunn's comparisons. Reproduced when both stroke groups exceed Sham at p < 0.05 and No\n    Deficit does not; partially when one stroke group does. With two sham mice the test has\n    little power, so the counts are reported.\n- id: fig3b-stable-place-cells-outcome\n  statement: No-Recovery mice lose stable place cells in the long term (late 5.5% against 24.4%\n    in sham), while Recovery mice show only a transient early reduction (4.5% against 14.7%, p\n    = 0.050) and no difference from sham late (15.1%, p = 0.084).\n  source: Results, Functional stability of spatial coding influences cognitive outcome,\n    paragraph 1; Figure 3B\n  quote: >-\n    Animals with this chronic cognitive deficit lost a significant fraction of place cells with\n    stable place fields on long-term compared to sham animals (Stable place cells in late\n    post-stroke: No-Recovery group: 5.5 ± 2.8% versus Sham group: 24.4 ± 4.5%, p = 0.009, Fig. 3B\n    ). ... (Recovery group: 4.5 ± 2.1% versus Sham group: 14.7 ± 3.3%, p = 0.050), with the\n    number of stable place cells increasing again, late post-stroke with no significant\n    difference from sham animals (Recovery group: 15.1 ± 4.8%, versus Sham group: p = 0.084)\n  statistics:\n  - about: late, No-Recovery against Sham\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.009\n    n: 11 Sham, 5 Recovery, 4 No-Recovery mice\n  - about: early, Recovery against Sham\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.05\n  - about: late, Recovery against Sham\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.084\n  - about: early, No-Recovery against Sham\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.005\n  expected:\n  - quantity: stable place cells, No-Recovery, late\n    value: 5.5\n    tolerance: 2.8\n    unit: percent\n  - quantity: stable place cells, Sham, late\n    value: 24.4\n    tolerance: 4.5\n    unit: percent\n  - quantity: stable place cells, Recovery, early\n    value: 4.5\n    tolerance: 2.1\n    unit: percent\n  - quantity: stable place cells, Sham, early\n    value: 14.7\n    tolerance: 3.3\n    unit: percent\n  - quantity: stable place cells, Recovery, late\n    value: 15.1\n    tolerance: 4.8\n    unit: percent\n  depends_on:\n  - fig1j-fewer-stable-place-cells\n  - fig3a-outcome-groups\n  criterion: As fig1j-fewer-stable-place-cells with three groups. The legend says \"out of all\n    imaged neurons\" and Figure 1J \"of all tracked cells\"; the Sham values are the same in\n    both, so the tracked-cell denominator is used and all imaged cells is a variant.\n    Reproduced when the five values are within tolerance, late No-Recovery against Sham has p\n    < 0.05 and late Recovery against Sham has p >= 0.05; partially when the two comparisons\n    hold and values fall outside tolerance.\n- id: fig3d-decoder-healthy-above-chance\n  statement: In the healthy condition, the within-session decoder predicts position and detects\n    reward zones above chance in all groups.\n  source: Results, Functional stability of spatial coding influences cognitive outcome,\n    paragraph 2; Figure 3D, 3E\n  quote: The decoder was able to predict the correct position (Fig. 3D ) and detect reward zones\n    (Fig. 3E ) significantly above chance levels in all groups in the healthy condition.\n  depends_on:\n  - fig3a-outcome-groups\n  criterion: Within-session decoder per session as in the header, averaged per mouse over\n    healthy sessions. The test is not named for this panel; the one-sample two-sided t-test\n    against chance with Bonferroni of Figure 3F is used. Reproduced when accuracy is above\n    1.25% and sensitivity above 43.75% at p < 0.05 in each of the three groups. Figure 3D\n    excludes one Recovery mouse whose healthy accuracy was not above chance; the mouse is\n    not named, so it is identified by this test and reported.\n- id: fig3de-decoder-early-loss\n  statement: Early after stroke, decoder accuracy is lower in both stroke groups than in sham\n    (Sham 23.8%, Recovery 11.8%, No-Recovery 9.3%), and reward-zone sensitivity is lower in\n    No-Recovery mice (72.1% against 85.2%).\n  source: Results, Functional stability of spatial coding influences cognitive outcome,\n    paragraph 2; Figure 3D, 3E\n  quote: >-\n    However, the accuracy of the decoder and its sensitivity to predict reward zones were\n    significantly lower for both stroke groups compared to sham early post-stroke (Decoder\n    accuracy, Fig. 3D : Sham: 23.8 ± 2.6%, Recovery: 11.8 ± 0.7%, versus Sham: p = 0.003;\n    No-Recovery: 9.3 ± 1.1%, versus Sham: p < 0.001. Reward zone sensitivity, Fig. 3E : Sham:\n    85.2 ± 2.4%, Recovery: 72.5 ± 3.9%, versus Sham: p = 0.063; No-Recovery: 72.1 ± 1.6%, versus\n    Sham: p = 0.002)\n  statistics:\n  - about: accuracy, Recovery against Sham, early\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.003\n    n: 11 Sham, 4 Recovery, 4 No-Recovery mice\n  - about: accuracy, No-Recovery against Sham, early\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.001\n    p_relation: \"<\"\n  - about: sensitivity, Recovery against Sham, early\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.063\n  - about: sensitivity, No-Recovery against Sham, early\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.002\n  expected:\n  - quantity: accuracy, Sham, early\n    value: 23.8\n    tolerance: 2.6\n    unit: percent\n  - quantity: accuracy, Recovery, early\n    value: 11.8\n    tolerance: 0.7\n    unit: percent\n  - quantity: accuracy, No-Recovery, early\n    value: 9.3\n    tolerance: 1.1\n    unit: percent\n  - quantity: sensitivity, Sham, early\n    value: 85.2\n    tolerance: 2.4\n    unit: percent\n  - quantity: sensitivity, Recovery, early\n    value: 72.5\n    tolerance: 3.9\n    unit: percent\n  - quantity: sensitivity, No-Recovery, early\n    value: 72.1\n    tolerance: 1.6\n    unit: percent\n  depends_on:\n  - fig3d-decoder-healthy-above-chance\n  criterion: Within-session decoder as in the header, per mouse and phase, with the mouse\n    excluded by fig3d-decoder-healthy-above-chance left out; two-way RM ANOVA with GG and\n    Tukey-Kramer. Reproduced when at least five of the six values are within tolerance and\n    both early accuracy comparisons and the No-Recovery sensitivity comparison have p < 0.05\n    with the stroke group lower; partially when the comparisons hold but fewer values are\n    within tolerance, or two of the three comparisons hold.\n- id: fig3de-decoder-recovery-late\n  statement: In Recovery mice, decoder accuracy and reward-zone sensitivity improve from the\n    early to the late phase (accuracy 21.2%, sensitivity 83.5% late).\n  source: Results, Functional stability of spatial coding influences cognitive outcome,\n    paragraph 2; Figure 3D, 3E\n  quote: >-\n    The decoder showed a significantly improved accuracy and sensitivity to predict the animal's\n    position for the Recovery group in the late phase after stroke (Accuracy: late post-stroke:\n    21.2 ± 2.0%, versus early post-stroke: p = 0.038; Sensitivity: late post-stroke: 83.5 ± 1.9%,\n    versus early post-stroke: p = 0.045)\n  statistics:\n  - about: accuracy, Recovery, late against early\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.038\n  - about: sensitivity, Recovery, late against early\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.045\n  expected:\n  - quantity: accuracy, Recovery, late\n    value: 21.2\n    tolerance: 2.0\n    unit: percent\n  - quantity: sensitivity, Recovery, late\n    value: 83.5\n    tolerance: 1.9\n    unit: percent\n  depends_on:\n  - fig3de-decoder-early-loss\n  criterion: As fig3de-decoder-early-loss. Reproduced when both values are within tolerance and\n    both late against early comparisons have p < 0.05 with late higher; partially when one\n    comparison holds.\n- id: fig3f-cross-session-decoder\n  statement: A decoder trained on the last healthy session predicts position above chance\n    throughout the experiment in sham mice, but its accuracy is lost in No-Recovery mice\n    (early 2.0% against 9.1% in sham; late 2.2% against 6.4%).\n  source: Results, Functional stability of spatial coding influences cognitive outcome,\n    paragraph 3; Figure 3F\n  quote: >-\n    This long-term decoder could predict the corridor positions of sham mice significantly above\n    chance level throughout the entire experiment (Fig. 3F ). However, the ability of the\n    long-term decoder to predict the position of animals based on their population activity was\n    abolished for animals with micro-strokes and particularly for those with a chronic deficit\n    (Fig. 3F , Decoder accuracy in early post-stroke: Sham: 9.1 ± 1.3% versus No-Recovery: 2.0 ±\n    0.4%, p < 0.001; late post-stroke: Sham: 6.4 ± 0.8% versus No-Recovery: 2.2 ± 0.7%, p =\n    0.007).\n  statistics:\n  - about: early, Sham against No-Recovery\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.001\n    p_relation: \"<\"\n    n: 11 Sham, 4 Recovery, 4 No-Recovery mice\n  - about: late, Sham against No-Recovery (Table S1 gives p = 0.006)\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.007\n  - about: Sham against chance, healthy, early and late\n    test: one-sample two-sided t-test against 0.0125\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Bonferroni\n  expected:\n  - quantity: cross-session accuracy, Sham, early\n    value: 9.1\n    tolerance: 1.3\n    unit: percent\n  - quantity: cross-session accuracy, No-Recovery, early\n    value: 2.0\n    tolerance: 0.4\n    unit: percent\n  - quantity: cross-session accuracy, Sham, late\n    value: 6.4\n    tolerance: 0.8\n    unit: percent\n  - quantity: cross-session accuracy, No-Recovery, late\n    value: 2.2\n    tolerance: 0.7\n    unit: percent\n  depends_on:\n  - fig3d-decoder-healthy-above-chance\n  criterion: Cross-session decoder as in the header; the top 100 neurons by within-session\n    stability among cells tracked into the test session (hheise_decoder.py,\n    BayesianDecoderLastPrestroke); accuracy averaged per mouse over the test sessions of a\n    phase, the healthy phase over the other healthy sessions. Reproduced when the four values\n    are within tolerance, both Sham against No-Recovery comparisons have p < 0.05, and sham\n    accuracy is above 1.25% in each phase (one-sample t-tests, Bonferroni); partially when the\n    comparisons hold and values fall outside tolerance.\n- id: fig4a-periodicity\n  statement: Sham mice keep periodic population vector correlation curves that follow the\n    corridor layout; No-Recovery mice lose this periodicity after stroke (flat curves), and it\n    re-emerges in Recovery mice.\n  source: Results, Stability, precision and persistence of functional network structure,\n    paragraph 1; Figure 4A; Figure S4B\n  quote: In contrast, periodicity was lost in No-Recovery mice with only flat population vector\n    curves after microstrokes (Fig. 4A ), while periodicity re-emerged in animals of the Recovery\n    group.\n  statistics:\n  - about: relative peak prominence, Healthy-Stroke, No-Recovery against Sham\n    test: RM two-way ANOVA with GG, Tukey-Kramer\n    p: 0.001\n    p_relation: \"<\"\n  - about: relative peak prominence, Late-Late, No-Recovery against Recovery\n    test: RM two-way ANOVA with GG, Tukey-Kramer\n    p: 0.011\n  depends_on:\n  - fig3a-outcome-groups\n  criterion: PVC curves as in the header; periodicity as the relative peak prominence (Methods,\n    Population vector correlation, paragraph 2), taken as avg_rel_prominence in\n    hheise_pvc.quantify_curve (mean over the peaks near bins 21 and 42 of prominence over peak\n    height, window 42 bins). Per mouse and session-pair phase; two-way RM ANOVA with GG and\n    Tukey-Kramer. Reproduced when No-Recovery is below Sham in Healthy-Stroke, Early-Early and\n    Late-Late, and below Recovery in Late-Late, at p < 0.05 (Table S1, S4B), with no group\n    difference in Healthy-Healthy (Figure S4B legend); partially when the Healthy-Stroke and\n    Late-Late differences hold.\n- id: figs4c-periodicity-not-licking\n  statement: Periodicity of the PVC curves relates only weakly to licks per trial (R2 < 0.1),\n    so its loss does not simply reflect lick rates.\n  source: Methods, Population vector correlation, paragraph 2; Figure S4C\n  quote: Figure S4C shows that although there is a measurable positive correlation between RPP\n    and mean licks per trial when considering sessions in the late post-stroke period as well as\n    the entire dataset, the relationship is weak (R 2 < 0.1)\n  expected:\n  - quantity: R2, relative peak prominence against licks per trial, all session pairs\n    value: 0.1\n    unit: upper bound\n  depends_on:\n  - fig4a-periodicity\n  criterion: Per session pair (215 pairs; Figure S4C legend), relative peak prominence against\n    the mean licks per trial; Pearson correlation and linear regression in each phase and\n    pooled. Reproduced when R2 < 0.1 in every set and the pooled and Late-Late correlations\n    are positive with p < 0.05.\n- id: fig4b-yintercept-consolidation\n  statement: Cross-session stability (PVC y-intercept) increases over time in Sham and\n    Recovery mice but not in No-Recovery mice, which stay lower late after stroke (0.41 against\n    0.59 in Sham and 0.64 in Recovery).\n  source: Results, Stability, precision and persistence of functional network structure,\n    paragraph 2; Figure 4B\n  quote: >-\n    mice in the Sham and Recovery groups displayed a significant increase in cross-session\n    stability of the neuronal network over time ... (y-intercept change over time: Sham group:\n    F(1.4,14.1) = 12.50, p = 0.002; Recovery group: F(2.1,8.5) = 6.94, p = 0.016; Fig. 4B ). In\n    contrast, animals with a chronic deficit did not show improved cross-session stability over\n    time (No-Recovery group: F(2.1,6.4) = 1.1, p = 0.405), which instead remained on a\n    significantly lower level late after stroke (y-intercept in late post-stroke: No-Recovery:\n    0.41 ± 0.03; Sham: 0.59 ± 0.03, versus No-Recovery: p = 0.003; Recovery: 0.64 ± 0.06, versus\n    No-Recovery: p = 0.030\n  statistics:\n  - about: Sham, time effect\n    test: one-way RM ANOVA with GG\n    statistic: F(1.4, 14.1) = 12.50\n    p: 0.002\n    n: 11 Sham mice\n  - about: Recovery, time effect\n    test: one-way RM ANOVA with GG\n    statistic: F(2.1, 8.5) = 6.94\n    p: 0.016\n    n: 5 Recovery mice\n  - about: No-Recovery, time effect\n    test: one-way RM ANOVA with GG\n    statistic: F(2.1, 6.4) = 1.1\n    p: 0.405\n    n: 4 No-Recovery mice\n  - about: Late-Late, Sham against No-Recovery\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.003\n  - about: Late-Late, Recovery against No-Recovery\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.03\n  expected:\n  - quantity: y-intercept, No-Recovery, Late-Late\n    value: 0.41\n    tolerance: 0.03\n  - quantity: y-intercept, Sham, Late-Late\n    value: 0.59\n    tolerance: 0.03\n  - quantity: y-intercept, Recovery, Late-Late\n    value: 0.64\n    tolerance: 0.06\n  depends_on:\n  - fig3a-outcome-groups\n  criterion: PVC y-intercept per session pair as in the header, averaged per mouse over the\n    pairs of each phase (Healthy-Healthy, Healthy-Stroke, Early-Early, Late-Late); one-way RM\n    ANOVA with GG per group over the four phases, and two-way RM ANOVA with GG and Tukey-Kramer\n    for the groups late. Reproduced when, under the dF/F maps or the code's spike-rate maps\n    and one phase cut, the time effect has p < 0.05 in Sham and Recovery and p >= 0.05 in\n    No-Recovery, both late comparisons have p < 0.05 with No-Recovery lower, and the three\n    values are within tolerance; partially when the late comparisons hold and another part\n    fails.\n- id: fig4c-precision-loss\n  statement: Spatial precision (PVC initial slope) drops in both stroke groups right after\n    stroke (Healthy-Stroke Sham 1.33, Recovery 0.49, No-Recovery 0.28) and stays low in\n    No-Recovery mice early (0.37 against 1.44), improving partly late (0.79 against 1.35, p =\n    0.087), while Recovery mice return to sham levels within the first week (early 0.93, p =\n    0.242; late 1.18, p = 0.678).\n  source: Results, Stability, precision and persistence of functional network structure,\n    paragraph 3; Figure 4C\n  quote: >-\n    (precision in the healthy versus the post-stroke network activity: Sham: 1.33 ± 0.17;\n    Recovery: 0.49 ± 0.16, versus Sham: p = 0.009; No-Recovery: 0.28 ± 0.07, versus Sham: p <\n    0.001; Fig. 4C ). However, the deficits were not permanent. Although No-Recovery mice showed\n    some improvement of spatial precision late post-stroke (early post-stroke: Sham: 1.44 ± 0.19\n    versus No-Recovery: 0.37 ± 0.11, p < 0.001; late post-stroke: Sham: 1.35 ± 0.15 versus\n    No-Recovery: 0.79 ± 0.17, p = 0.087), Recovery mice displayed a faster and more complete\n    re-establishment of spatial discrimination already within the first-week post-stroke,\n    similar to the sham group (early: Recovery: 0.93 ± 0.23, versus Sham: p = 0.242; late:\n    Recovery 1.18 ± 0.13, versus Sham: p = 0.678; Fig. 4C )\n  statistics:\n  - about: Healthy-Stroke, Recovery against Sham (Table S1 gives p = 0.010)\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.009\n    n: 11 Sham, 5 Recovery, 4 No-Recovery mice\n  - about: Healthy-Stroke, No-Recovery against Sham\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.001\n    p_relation: \"<\"\n  - about: Early-Early, No-Recovery against Sham\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.001\n    p_relation: \"<\"\n  - about: Late-Late, No-Recovery against Sham\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.087\n  - about: Early-Early, Recovery against Sham\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.242\n  - about: Late-Late, Recovery against Sham\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.678\n  expected:\n  - quantity: slope, Sham, Healthy-Stroke\n    value: 1.33\n    tolerance: 0.17\n  - quantity: slope, Recovery, Healthy-Stroke\n    value: 0.49\n    tolerance: 0.16\n  - quantity: slope, No-Recovery, Healthy-Stroke\n    value: 0.28\n    tolerance: 0.07\n  - quantity: slope, Sham, Early-Early\n    value: 1.44\n    tolerance: 0.19\n  - quantity: slope, No-Recovery, Early-Early\n    value: 0.37\n    tolerance: 0.11\n  - quantity: slope, Sham, Late-Late\n    value: 1.35\n    tolerance: 0.15\n  - quantity: slope, No-Recovery, Late-Late\n    value: 0.79\n    tolerance: 0.17\n  - quantity: slope, Recovery, Early-Early\n    value: 0.93\n    tolerance: 0.23\n  - quantity: slope, Recovery, Late-Late\n    value: 1.18\n    tolerance: 0.13\n  depends_on:\n  - fig4b-yintercept-consolidation\n  criterion: PVC slope as in the header, per metre, averaged per mouse per phase; two-way RM\n    ANOVA with GG and Tukey-Kramer. The values are judged on the per-metre scale; if the\n    values of all groups differ from the paper's by one common factor, the scale is named and\n    the comparisons alone are judged. Reproduced when at least seven of the nine values are\n    within tolerance, the three comparisons the paper finds significant have p < 0.05 with\n    the stroke group lower, and the three it finds not significant have p >= 0.05; partially\n    when the significant comparisons hold and another part fails.\n- id: fig4g-similarity-loss\n  statement: The pairwise correlation structure of spatial activity persists across sessions in\n    sham mice, but No-Recovery mice have a much lower similarity between post-stroke sessions\n    (0.05 against 0.21 in sham), with no group differences before stroke.\n  source: Results, Stability, precision and persistence of functional network structure,\n    paragraph 4; Figure 4F, 4G\n  quote: >-\n    Indeed, while there were no differences across the three groups of mice before stroke\n    induction, No-Recovery mice showed significantly lower pairwise correlation similarity after\n    stroke compared to Sham (Stroke-Stroke: No-Recovery: 0.05 ± 0.02, Sham: 0.21 ± 0.02, p <\n    0.001; Fig. 4G ).\n  statistics:\n  - about: Stroke-Stroke, No-Recovery against Sham\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.001\n    p_relation: \"<\"\n    n: 11 Sham, 5 Recovery, 4 No-Recovery mice\n  expected:\n  - quantity: similarity, No-Recovery, Stroke-Stroke\n    value: 0.05\n    tolerance: 0.02\n  - quantity: similarity, Sham, Stroke-Stroke\n    value: 0.21\n    tolerance: 0.02\n  depends_on:\n  - fig3a-outcome-groups\n  criterion: Cosine similarity per session pair as in the header; per mouse, the mean over\n    pairs with both sessions healthy (Healthy-Healthy), one healthy and one post-stroke\n    (Healthy-Stroke), both post-stroke (Stroke-Stroke) (Figure 4G legend). The legend says\n    all similarities of Figure 4F; the Results speak of consecutive days for Healthy-Healthy.\n    Readings (a) all pairs of the category, (b) pairs of consecutive sessions only. Two-way\n    RM ANOVA with GG and Tukey-Kramer. Reproduced when, under one reading, both values are\n    within tolerance, the Stroke-Stroke difference has p < 0.05, and no Healthy-Healthy group\n    comparison has p < 0.05; partially when the difference holds and another part fails.\n- id: fig4g-sham-drift\n  statement: Sham mice show a slight drift, with lower similarity between healthy and\n    post-stroke sessions (0.13) than between healthy sessions (0.21), and No-Recovery mice fall\n    well below this drift (Healthy-Stroke 0.04).\n  source: Results, Stability, precision and persistence of functional network structure,\n    paragraph 4; Figure 4G\n  quote: >-\n    (Sham: Healthy-Stroke: 0.13 ± 0.02; Healthy-Healthy: 0.21 ± 0.02, vs. Healthy-Stroke: p <\n    0.001; Fig. 4G ). The similarity between pairwise correlations of No-Recovery mice separated\n    by many days, however, was significantly lower than this \"normal\" ongoing drift\n    (Healthy-Stroke: No-Recovery: 0.04 ± 0.01, vs. Sham: p < 0.001; Fig. 4G ).\n  statistics:\n  - about: Sham, Healthy-Healthy against Healthy-Stroke\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.001\n    p_relation: \"<\"\n  - about: Healthy-Stroke, No-Recovery against Sham\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: similarity, Sham, Healthy-Stroke\n    value: 0.13\n    tolerance: 0.02\n  - quantity: similarity, Sham, Healthy-Healthy\n    value: 0.21\n    tolerance: 0.02\n  - quantity: similarity, No-Recovery, Healthy-Stroke\n    value: 0.04\n    tolerance: 0.01\n  depends_on:\n  - fig4g-similarity-loss\n  criterion: As fig4g-similarity-loss, under the same readings. Reproduced when the three\n    values are within tolerance and both comparisons have p < 0.05 in the stated direction;\n    partially when the comparisons hold outside tolerance.\n- id: fig5b-mean-correlation-unchanged\n  statement: The mean pairwise dF/F correlation over all neuron pairs does not differ between\n    groups after stroke.\n  source: Results, Synchronous activity close to salient locations, paragraph 1; Figure 5B\n  quote: The average ΔF/F correlation of the whole network calculating the mean correlation\n    between all pairs of neurons per network did not reveal a significant difference between\n    experimental groups after stroke (Fig. 5B ).\n  depends_on:\n  - fig3a-outcome-groups\n  criterion: A claim of absence, judged on the paper's test. Per session, the mean Pearson r of\n    dF/F over all pairs of imaged cells, averaged per mouse and phase; two-way RM ANOVA with GG\n    and Tukey-Kramer (Figure 5 legend; Table S1 lists 5B with no significant comparison).\n    Reproduced when no between-group comparison in the early or late phase has p < 0.05; not\n    reproduced when any has.\n- id: fig5c-synchronous-pairs-place-cells\n  statement: In the healthy condition, the most synchronously active cell pairs are mostly\n    place cells, and the cumulative distributions of pairwise correlation for place cell and\n    noncoding cell pairs differ most at the 95th percentile.\n  source: Results, Synchronous activity close to salient locations, paragraph 1; Figure 5C\n  quote: Most cell pairs with high synchronous activity (the 95 th percentile at the dashed red\n    line) were place cells\n  depends_on:\n  - fig3a-outcome-groups\n  criterion: Healthy sessions (the last three, as figure-5cd.py), pairwise dF/F r pooled per\n    pair class (place cell pairs, noncoding pairs). Reproduced when the place cell pair CDF lies\n    below the noncoding pair CDF at high r and, of pairs above the session's 95th percentile,\n    place cell pairs are overrepresented relative to their share of all pairs (more than 5% of\n    place cell pairs above the percentile, against less than 5% of noncoding pairs).\n- id: fig5d-synchronous-place-cell-pairs\n  statement: Early after stroke, No-Recovery mice have a smaller share of place cell pairs among\n    the highly correlated pairs than sham mice (8.3% against 18.4%), while Recovery mice\n    increase it from early to late (15.9% to 24.5%).\n  source: Results, Synchronous activity close to salient locations, paragraph 1; Figure 5D\n  quote: >-\n    We found in animals of the No-Recovery group, a reduced percentage of synchronous active\n    place cells early after insult (Sham: 18.4 ± 2.1% vs. No-Recovery: 8.3 ± 2.3%, p = 0.048; Fig.\n    5D ), while animals with a recovery from the cognitive deficits (Recovery group) revealed an\n    increase of the percentage of synchronous active place cells after stroke (Early post-stroke:\n    15.9 ± 3.0% vs. Late post-stroke: 24.5 ± 3.6%, p = 0.025, Fig. 5D ).\n  statistics:\n  - about: early, Sham against No-Recovery\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.048\n  - about: Recovery, early against late\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.025\n  expected:\n  - quantity: place cell pairs above the 95th percentile, Sham, early\n    value: 18.4\n    tolerance: 2.1\n    unit: percent\n  - quantity: place cell pairs above the 95th percentile, No-Recovery, early\n    value: 8.3\n    tolerance: 2.3\n    unit: percent\n  - quantity: place cell pairs above the 95th percentile, Recovery, early\n    value: 15.9\n    tolerance: 3.0\n    unit: percent\n  - quantity: place cell pairs above the 95th percentile, Recovery, late\n    value: 24.5\n    tolerance: 3.6\n    unit: percent\n  depends_on:\n  - fig5c-synchronous-pairs-place-cells\n  criterion: The percentage of place cell pairs above the 95th percentile, per session, as in\n    the header (Pairwise activity), averaged per mouse and phase with the code's phase cut\n    (early days 1 to 6) and the Methods cut as readings; tolerances are the stated SEMs. A\n    second reading of the measure, the share of place cell pairs among all pairs above the\n    percentile, is run as the Results' wording allows it. Mice 112 and 121 are left out\n    (figure-5cd.py). Two-way RM ANOVA with GG and Tukey-Kramer. Reproduced when, under one\n    reading, the four values are within tolerance and both comparisons have p < 0.05 in the\n    stated direction; partially when the comparisons hold outside tolerance or one comparison\n    holds with its values.\n- id: figs5b-noncoding-synchronous-pairs\n  statement: Among highly correlated pairs, the share of noncoding pairs is higher in\n    No-Recovery mice than in sham mice both early (4.9% against 4.4%) and late (4.8% against\n    4.3%) after stroke.\n  source: Results, Synchronous activity close to salient locations, paragraph 1 (cited as\n    Figure S5D); Figure S5B; Table S1\n  quote: >-\n    Accordingly, the percentage of non-coding pairs of neurons with highly correlated activity was\n    higher in animals with a chronic cognitive deficit compared to sham animals after stroke\n    (Early post-stroke: Sham: 4.4 ± 0.1% vs. No-Recovery: 4.9 ± 0.1%, p = 0.015; Late\n    post-stroke: Sham: 4.3 ± 0.2% vs. No-Recovery: 4.8 ± 0.1%, p = 0.033; Figure S5D ).\n  statistics:\n  - about: early, Sham against No-Recovery\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.015\n    n: 11 Sham, 4 Recovery, 3 No-Recovery mice\n  - about: late, Sham against No-Recovery\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.033\n  - about: early, Sham against Recovery\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.035\n  expected:\n  - quantity: noncoding pairs above the 95th percentile, Sham, early\n    value: 4.4\n    tolerance: 0.1\n    unit: percent\n  - quantity: noncoding pairs above the 95th percentile, No-Recovery, early\n    value: 4.9\n    tolerance: 0.1\n    unit: percent\n  - quantity: noncoding pairs above the 95th percentile, Sham, late\n    value: 4.3\n    tolerance: 0.2\n    unit: percent\n  - quantity: noncoding pairs above the 95th percentile, No-Recovery, late\n    value: 4.8\n    tolerance: 0.1\n    unit: percent\n  depends_on:\n  - fig5d-synchronous-place-cell-pairs\n  criterion: As fig5d-synchronous-place-cell-pairs for noncoding to noncoding pairs (chance 5%,\n    Figure S5B legend). Figure S5B has 4 Recovery and 3 No-Recovery mice; the paper does not\n    say which were left out, so the analysis runs on all and, where a mouse has too few\n    tracked cells (the figure-5cd.py comment names 63), without it. Reproduced when, under\n    one reading, the four values are within tolerance and both comparisons have p < 0.05 with\n    No-Recovery higher; partially when the comparisons hold outside tolerance.\n- id: fig5e-spatial-synchrony-decline\n  statement: The spatial correlation among highly correlated neurons declines in No-Recovery\n    mice early after stroke.\n  source: Results, Synchronous activity close to salient locations, paragraph 2; Figure 5E;\n    Table S1\n  quote: Correspondingly to the results in Fig. 5D we also found a decline of spatial correlation\n    in animals of the No-Recovery group early after stroke (Fig. 5E ).\n  statistics:\n  - about: No-Recovery, healthy against early\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.026\n  - about: early, No-Recovery against Sham\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.001\n  - about: Recovery, healthy against early\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.001\n  - about: Recovery, early against late\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.021\n  depends_on:\n  - fig3a-outcome-groups\n  criterion: Per session, the 95th percentile of the Pearson r between the spatial dF/F maps of\n    all pairs of imaged cells (Figure 5E legend), averaged per mouse and phase; two-way RM\n    ANOVA with GG and Tukey-Kramer. Reproduced when No-Recovery early is below its healthy\n    value and below Sham early at p < 0.05; partially when one of the two holds.\n- id: fig5g-sham-reward-zones\n  statement: In healthy sham mice, highly correlated place cells have more place fields in the\n    reward zones than far from them (44.5% against 24.6%).\n  source: Results, Synchronous activity close to salient locations, paragraph 2; Figure 5F, 5G\n  quote: >-\n    sham animals had significantly more place fields in the reward zones than at less salient\n    locations (far: 24.6 ± 3.1%, in: 44.5 ± 6.1%, p = 0.029; Fig. 5G )\n  statistics:\n  - about: healthy Sham, far against in\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.029\n  expected:\n  - quantity: place fields far from reward zones, Sham, healthy\n    value: 24.6\n    tolerance: 3.1\n    unit: percent\n  - quantity: place fields in reward zones, Sham, healthy\n    value: 44.5\n    tolerance: 6.1\n    unit: percent\n  depends_on:\n  - fig5d-synchronous-place-cell-pairs\n  criterion: Place fields of the place cells in place cell pairs above the 95th percentile of\n    dF/F correlation (Figure 5F legend), per session, binned as in, close to, or far from a\n    reward zone, as percent of those fields; averaged per mouse and phase. Neither the paper\n    nor the code defines \"close\" or the field position. Readings (a) field centre of mass,\n    close within 20 cm of a zone border, (b) the same with 40 cm (one zone width), (c) the\n    non-zone bins split into nearer and farther halves by distance to the nearest zone; the\n    pairs may also be read as those of high spatial correlation (Fig 5E), run as a variant.\n    Two-way RM ANOVA with GG and Tukey-Kramer of percent on location and group per phase.\n    Reproduced when, under one reading, both values are within tolerance and in exceeds far at\n    p < 0.05; partially when the comparison holds outside tolerance.\n- id: fig5g-recovery-close-fields\n  statement: Late after stroke, highly correlated place cells of Recovery mice concentrate their\n    place fields close to reward zones (58.8% against 25.2% in and 16.1% far), unlike sham and\n    No-Recovery mice.\n  source: Results, Synchronous activity close to salient locations, paragraph 2; Figure 5G\n  quote: >-\n    Late after stroke, animals of the Recovery group revealed a significant increase of place\n    cell pairs with place fields close to reward zones (close: 58.8 ± 8.8%; in: 25.2 ± 6.9%, vs.\n    close: p = 0.003; far: 16.1 ± 2.9%, vs. close: p < 0.001; Fig. 5G ), indicative for a\n    re-organization of place fields close to salient locations in animals with a good outcome,\n    which was not detectable in mice with a chronic spatial memory deficit or Sham mice\n  statistics:\n  - about: late Recovery, close against in\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.003\n  - about: late Recovery, close against far\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.001\n    p_relation: \"<\"\n  - about: late, close, Recovery against Sham\n    test: two-way RM ANOVA with GG, Tukey-Kramer\n    p: 0.002\n  expected:\n  - quantity: fields close to reward zones, Recovery, late\n    value: 58.8\n    tolerance: 8.8\n    unit: percent\n  - quantity: fields in reward zones, Recovery, late\n    value: 25.2\n    tolerance: 6.9\n    unit: percent\n  - quantity: fields far from reward zones, Recovery, late\n    value: 16.1\n    tolerance: 2.9\n    unit: percent\n  depends_on:\n  - fig5g-sham-reward-zones\n  criterion: As fig5g-sham-reward-zones, under the same readings. Reproduced when the three\n    values are within tolerance, close exceeds in and far at p < 0.05, Recovery exceeds Sham\n    for close fields at p < 0.05, and close is not the largest bin in late Sham or No-Recovery\n    at p < 0.05; partially when the Recovery comparisons hold outside tolerance.\n- id: figs6-reward-distance-stability\n  statement: Place cell stability is not driven by distance to reward zones; the difference in\n    distance between unstable and stable place cells does not differ from 0 in any group or\n    phase, and only sham mice show a weak negative correlation between cross-session stability\n    and distance to the next zone after stroke.\n  source: Results, Synchronous activity close to salient locations, paragraph 3; Figure S6A, S6B\n  quote: suggested no connection between place cell stability and distance to reward, as all\n    datasets were not significantly different from 0 (Figure S6A ). ... While we found no\n    significant correlation for animals with a stroke, sham mice displayed weak but significant\n    negative correlation between cross-session stability and place field distance during early\n    and late post-stroke sessions.\n  depends_on:\n  - fig1j-fewer-stable-place-cells\n  criterion: The first part is a claim of absence, judged on the paper's test, per-mouse mean\n    distance of place fields to the next zone for unstable minus stable place cells, Wilcoxon\n    signed-rank against 0 with Bonferroni over groups and phases (Figure S6A legend);\n    reproduced when none is significant. The second part pools place cells per group and\n    phase, Pearson r of field distance against cross-session stability (Figure S6B); it holds\n    when Sham early and late have r < 0 at p < 0.05 and no stroke group does. Reproduced when\n    both parts hold; partially when one does.\n- id: figs5a-distance-synchrony\n  statement: Highly synchronous neurons are not located physically closer to each other; the\n    correlation between pairwise distance and dF/F correlation is near zero (r = -0.04).\n  source: Results, Synchronous activity close to salient locations, paragraph 4; Figure S5A\n  quote: >-\n    No strong relation (Pearson correlation coefficient r = -0.04) between physical distance and\n    ∆F/F correlation is visible.\n  expected:\n  - quantity: Pearson r, cell distance against pairwise dF/F correlation, all mice\n    value: -0.04\n    tolerance: 0.1\n  criterion: All cell pairs of all sessions of the 20 mice, Euclidean distance between ROI\n    centres against the pair's dF/F r. A tolerance of 10% of -0.04 would be 0.004, too fine\n    for a value the paper calls \"no strong relation\"; 0.1 is used, so that |r| < 0.14 holds.\n    Reproduced when r is within tolerance.\n- id: figs8-no-sex-difference\n  statement: Male and female mice do not differ in sphere counts, VR performance after stroke,\n    stable place cells, spatial precision or network similarity.\n  source: Methods, Animals; Figure S8\n  quote: Male and female mice did not display differences in behavioural, neural or histological\n    markers (Figure S8 ).\n  statistics:\n  - about: VR performance, sex effect\n    test: mixed-effects model with GG\n    statistic: F(1, 18) = 0.062\n    p: 0.81\n    n: 5 male and 15 female mice\n  - about: VR performance, sex by time\n    test: mixed-effects model with GG\n    statistic: F(11, 191) = 0.749\n    p: 0.69\n  criterion: A claim of absence, judged on the paper's tests (Figure S8 legend), sex from Table\n    S2. Sphere counts by Mann-Whitney; relative VR performance by a mixed-effects model of sex\n    and time; stable place cell percentage, PVC slope and mean cosine similarity by two-way RM\n    ANOVA with Bonferroni. Reproduced when no sex effect or sex comparison has p < 0.05; not\n    reproduced when any has.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/heiser-2025.yaml paper/10.1038-s41467-025-58688-4.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'EOF'
import re
lines=open('claims/heiser-2025.yaml').read().split('\n')
inblock=False;bind=0
for i,l in enumerate(lines,1):
    if l.startswith('#'): continue
    s=l.lstrip(); ind=len(l)-len(s)
    if inblock:
        if s and ind<=bind: inblock=False
        else: continue
    m=re.match(r'(- )?([a-z_]+): (.*)',s)
    if m:
        if m.group(3).startswith('>-'): inblock=True; bind=ind+(2 if m.group(1) else 0); continue
        rest=m.group(3)
    else: rest=s
    if ': ' in rest or rest.endswith(':'): print(i,l)
EOF
```

```
159 claims:
167   expected:
182   statistics:
188   expected:
208   expected:
236   expected:
255   statistics:
260   expected:
319   statistics:
350   quote: Stroke mice were more active than sham mice in the post-stroke session (Sham: 2472±92
351     cm, Stroke: 2506±96 cm, p=0.006).
352   statistics:
356   expected:
379   statistics:
388   expected:
405   depends_on:
422   statistics:
426   expected:
435   depends_on:
446   depends_on:
[... 71 more lines not kept]
```

**Agent**

Only one offender (line 350). Fixing it.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/heiser-2025.yaml",
 "old_string": "  quote: Stroke mice were more active than sham mice in the post-stroke session (Sham: 2472±92\n    cm, Stroke: 2506±96 cm, p=0.006).",
 "new_string": "  quote: >-\n    Stroke mice were more active than sham mice in the post-stroke session (Sham: 2472±92 cm,\n    Stroke: 2506±96 cm, p=0.006)."
}
```

```
The file claims/heiser-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/heiser-2025.yaml paper/10.1038-s41467-025-58688-4.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Checker passes. Final style check for em dashes, "rather", and the stray Recovery-n detail.

**Agent calls Bash**

```bash
grep -n "—\|rather" claims/heiser-2025.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/heiser-2025.yaml'))
c=d['claims'];print(len(c),sum('quote' in x for x in c),sum('inferred' in x for x in c),sum('statistics' in x for x in c),sum('criterion' in x for x in c),sum('expected' in x for x in c))"; git status --short
```

```
45 44 1 30 45 28
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? claims/heiser-2025.yaml
?? scripts
```

**Agent**

I wrote `claims/heiser-2025.yaml`. The quote checker reports 45 claims, 44 quotes, 83 statistical values and 0 problems. Nothing is committed.

**Text read**
- **Paper:** the version of record, from Europe PMC (PMC11992252, open-access JATS). It includes the main text, figure legends, Methods and Data/Code availability.
- **Supplement:** the supplementary PDF (MOESM1), read from the same text file: Table S1 (tests and exact p-values), Table S2 (each mouse's ID, sex, strain, group and neurons per session) and Figures S1 to S8. The text was legible, so I did not open the PDF.
- **Not read:** the Source Data workbook and Peer Review file, which are not under `paper/`. No claim needed them.
- **Code:** Wahl-lab/Heiser_BrainwideMicrostrokes, tag v1, commit 2bc9f982a7805f62087403634660c4a9a51cc74b (via Zenodo 10.5281/zenodo.14906653). Where the Methods are silent, I took these details from it: PVC slope computation, decoder settings, reward-zone widening, the Fig 5D pair fraction and its denominator, using the last three healthy sessions, transition shuffles, and the group rule.

**Counts**
- 45 claims: 44 with quotes, 1 `inferred` (`figs1c-sphere-counts`, read from Table S1).
- 30 claims carry `statistics`, 28 carry `expected`, and all 45 have a criterion.
- I wrote no link claims, since the protocol leaves those to the author. The criteria use the Table S2 groups, and `fig3a-outcome-groups` tests that grouping against the behaviour data.

**Details left open, with the readings named**
- **Phase cut-off:** the Methods put day 7 in early. The code cuts early differently for different panels: days 1 to 7 for transitions, PVC pairs starting before day 6, and days 1 to 6 for Fig 5. The Methods cut is the main reading and each panel's code cut is a variant.
- **Place cell over a phase:** the helper that decides this (`quantify_stability_split`) is missing from the repo. Readings: a place cell in at least one session of the phase, or in at least half of them.
- **Place cell parameters:** the Methods say 3σ transients and a 6x in/out ratio; the code's parameter file has 4 and 7. Methods are the main reading, the code a variant.
- **PVC maps:** the Methods use dF/F maps; the code uses CASCADE spike-rate maps (variant).
- **PVC slope unit:** neither paper nor code states it. I took the per-metre scale, which matches the paper's values and the README example.
- **Tukey-Kramer family:** either all group-by-phase means, or simple effects within each phase and group.
- **Bonferroni family:** read as the transitions each panel shows (2 or 9).
- **Fig 4G "Healthy-Healthy":** all healthy session pairs, or consecutive sessions only.
- **Fig 5D measure:** place-cell pairs above the 95th percentile over all place-cell pairs (code), or the place-cell share among the pairs above the percentile.
- **Fig 5G "close to" a reward zone:** within 20 cm, within 40 cm, or the nearer half of the non-zone track. The field position is undefined (centre of mass assumed), and which pairs count is also open (dF/F-correlated pairs main, spatially correlated pairs a variant).
- **Fig 1E 60% licks in zones:** for the mean mouse, or for most mice.
- **Fig 1G stability:** computed over all cells or over place cells only.
- **Missing mice:** S5B leaves out mice without naming them, and Fig 3D excludes one Recovery mouse without naming it.

**Gaps and inconsistencies recorded in the file**
- **Text vs Table S1:** they disagree in two places. Fig 3F late p is 0.007 in the text and 0.006 in the table; Fig 4C Healthy-Stroke Recovery p is 0.009 in the text and 0.010 in the table.
- **Figure S5D:** the Results cite a Figure S5D that does not exist; the matching panel is S5B.
- **Fig S2C open field:** p = 0.006 in the legend, 0.024 in Table S1.
- **Missing code:** several helper modules are imported but absent. There is no code for Fig 1F–G, 3A, 5B, 5E–G or the supplementary figures, and the statistics were run in Prism.
- **Missing parameters:** the group rule's late-phase settings live in the lab database, not the repository.

Nothing missing from the paper stopped a claim from being written.

## End of run

42 turns, 8 minutes, $3.74 at API prices, result: success.
