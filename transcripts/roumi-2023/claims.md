# roumi-2023 · claims · run 52737541602

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -80; wc paper/*.txt; cat tools/claims_check.py | head -150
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
grep -n '^#' docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt; wc tools/claims_check.py; ls; ls schema* 2>/dev/null; grep -rl roumi . --include=* -I 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,200p docs/protocol.md; ls -la paper; cat tools/claims_check.py
```

```
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 299 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; grep -n -B3 -A12 roumi papers/keys.yaml; grep -rl "ds004483" targets queue papers 2>/dev/null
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
[... 353 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 48000 paper/10.7554-elife.84376.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +28001 paper/10.7554-elife.84376.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +56001 paper/10.7554-elife.84376.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +84001 paper/10.7554-elife.84376.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +112001 paper/10.7554-elife.84376.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -no 'github[^ ]*' paper/*.txt; tail -5 paper/10.7554-elife.84376.txt | cut -c1-600; cat papers/datasets/roumi-2023.yaml papers/match/openneuro-ds004483.yaml; grep -n 'Figure 1\b' paper/*.txt | cut -c1-160 | head
cat > $TMPDIR/d.py <<'E'
import zipfile,re,sys,html
for n in (1,2,3):
    z=zipfile.ZipFile(f'paper/10.7554-elife.84376.supp-elife-84376-supp{n}.docx')
    print('=====',n,[x for x in z.namelist() if 'media' in x])
    x=z.read('word/document.xml').decode()
    x=re.sub(r'</w:tc>',' | ',x); x=re.sub(r'</w:tr>','\n',x); x=re.sub(r'</w:p>',' ',x)
    print(html.unescape(re.sub(r'<[^>]+>','',x)))
E
python3 -I $TMPDIR/d.py; ls claims | grep -c yaml; python -c "import yaml"; which gh git
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch,WebSearch"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p s1 && cd s1 && unzip -qo paper/10.7554-elife.84376.supp-elife-84376-supp1.docx word/media/image1.png && echo $PWD && file word/media/image1.png
```

Result: not kept, because it reads the paper's text.

**Agent calls WebFetch**

```json
{
 "url": "https://elifesciences.org/articles/84376",
 "prompt": "Quote verbatim the full Data availability statement and any sentence or link mentioning code, GitHub, OSF, or scripts. Also quote any LoT complexity values given for sequences in Figure 1."
}
```

**Agent calls WebSearch**

```json
{
 "query": "github ABseq MEG analysis code Al Roumi Planton Dehaene binary sequences compression language of thought complexity"
}
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent**

The paper's text links no code, but its first author publishes a repository described as this article's MEG analysis scripts. I'll read it and say in the file that the paper itself does not link it.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/Fosca/Binary_Sequences code 2>&1 | tail -3; cd code && git log -3 --format='%H %ad %s' && cat README* | head -80; git ls-files | grep -v -E '\.(png|svg|npy|pdf)$' | head -150; git ls-files | wc -l; wc -l $(git ls-files '*.py')|tail -60
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s1/word/media/image1.png"
}
```

```
9528a5a749f707861aff91eedc3fe9f05c806ca3 Thu Aug 17 11:41:09 2023 +0200 upload scripts
84b2ff30b15b2491eceb292035b14c982910d5be Thu Aug 17 11:40:29 2023 +0200 upload scripts
71fe6174c067b25b2d51d1d8179b11f015ef83f2 Thu Aug 17 11:37:04 2023 +0200 2
# MEG analyses scripts for Compression of binary sound sequences in human memory

### Samuel Planton1*, Fosca Al Roumi1*+, Liping Wang2 & Stanislas Dehaene1,3

1Cognitive Neuroimaging Unit, Université Paris-Saclay, INSERM, CEA, CNRS, NeuroSpin center, 91191 Gif/Yvette, France

2Institute of Neuroscience, Key Laboratory of Primate Neurobiology, CAS Center for Excellence in Brain Science and Intelligence Technology, Chinese Academy of Sciences, Shanghai 200031, China

3Collège de France, Université Paris Sciences Lettres (PSL), 11 Place Marcelin Berthelot, 75005 Paris, France

- Co-first authors

+ Corresponding author

*Postal address:*

Cognitive Neuroimaging Unit, INSERM-CEA-University Paris Saclay NeuroSpin center, CEA/SAC/DRF/Joliot Bât 145, Point Courrier 156 F-91191 Gif/Yvette, France
[... 39 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat Figures/*.py config.py
```

```
<persisted-output>
Output too large (49.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d9738f43-f478-47e8-acad-32200cccc7aa/tool-results/brfunflk5.txt

Preview (first 2KB):
'''
Figure 6. Sequence complexity in the proposed language of thought (LoT) modulates MEG signals to habituation, standard and deviant trials.

1 - Global field power analysis :
Global field power computed for each sequence from the evoked potentials of the Habituation, Standard and Deviant trials.
0 ms indicates sound onset. Note that the time-window ranges until 350 ms for Habituation and Standard trials (with a new sound onset at S0A=250 ms),
and until 600 ms for Deviant trials and for the others.
Significant correlation with sequence complexity was found in Habituation and Deviant GFPs and are indicated by the shaded areas.

2 - Regressions of MEG signals as a function of sequence complexity.
Left: amplitude of the regression coefficients ẞ of the complexity regressor for each MEG sensor. Insets show the projection
of those coefficients in source space at the maximal amplitude peak, indicated by a vertical dotted line.
Right: spatiotemporal clusters where regression coefficients were significantly different from 0.
'''

import config
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat functions/regression_funcs.py | head -c 29000
```

```
import sys
sys.path.append("//neurospin/meg/meg_tmp/ABSeq_Samuel_Fosca2019/scripts/ABSeq_scripts/")
sys.path.append("/Volumes/neurospin/meg/meg_tmp/ABSeq_Samuel_Fosca2019/scripts/ABSeq_PUBLICATION/")

import config
from functions import utils, epoching_funcs, evoked_funcs, TP_funcs, stats_funcs
import os.path as op
import os
from sklearn.preprocessing import scale
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import r2_score
from sklearn import linear_model
import numpy as np
import mne
import copy
import warnings
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

# ----------------------------------------------------------------------------------------------------------------------
[... 518 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat functions/stats_funcs.py functions/evoked_funcs.py
```

```
from __future__ import division
from matplotlib import pyplot as plt
import mne
import numpy as np
from mne.stats import permutation_cluster_1samp_test
from mne.viz import plot_topomap
from mpl_toolkits.axes_grid1 import make_axes_locatable
from scipy.stats import sem
from scipy.signal import savgol_filter
import matplotlib.ticker as ticker

import config
from functions import epoching_funcs, evoked_funcs


def run_cluster_permutation_test_1samp(data, ch_type='eeg', nperm=2 ** 12, threshold=None, n_jobs=6, tail=0):
    # If threshold is None, it will choose a t-threshold equivalent to p < 0.05 for the given number of observations
    # (only valid when using an t-statistic).
    data_tmp = data.copy()

[... 494 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat functions/SVM_funcs.py
```

```
# This module contains all the functions related to the decoding analysis
import sys
sys.path.append('/neurospin/meg/meg_tmp/ABSeq_Samuel_Fosca2019/scripts/ABSeq_PUBLICATION/')
import os.path as op

import pandas as pd
import mne
import time
import config
from functions import utils, stats_funcs

from mne.decoding import GeneralizingEstimator
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
import numpy as np

from sklearn.base import TransformerMixin
from functions import epoching_funcs

[... 469 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && head -c 29000 functions/epoching_funcs.py
```

```
# This module contains functions for epoching the data and for loading the saved epochs.
import csv
import os
import numpy as np
import scipy.io as sio
import pandas as pd
import config
import os.path as op
import mne
import glob
import warnings
#from autoreject import AutoReject
import pickle
from functions import utils


def read_info_csv(filename):
    presented_seq = []
    violation_position = []

[... 618 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat Figures/Figure6-SupplementaryS4S5S6.py Figures/Figure7.py | cut -c1-260; grep -vE '^\s*#|^\s*$' config.py | head -c 13000
```

```
'''
Figure 6. Sequence complexity in the proposed language of thought (LoT) modulates MEG signals to habituation, standard and deviant trials.

1 - Global field power analysis :
Global field power computed for each sequence from the evoked potentials of the Habituation, Standard and Deviant trials.
0 ms indicates sound onset. Note that the time-window ranges until 350 ms for Habituation and Standard trials (with a new sound onset at S0A=250 ms),
and until 600 ms for Deviant trials and for the others.
Significant correlation with sequence complexity was found in Habituation and Deviant GFPs and are indicated by the shaded areas.

2 - Regressions of MEG signals as a function of sequence complexity.
Left: amplitude of the regression coefficients ẞ of the complexity regressor for each MEG sensor. Insets show the projection
of those coefficients in source space at the maximal amplitude peak, indicated by a vertical dotted line.
Right: spatiotemporal clusters where regression coefficients were significantly different from 0.
'''

import config
import numpy as np
from functions import article_plotting_funcs, epoching_funcs, regression_funcs
import os.path as op

[... 354 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat Figures/Figure8.py; cat functions/article_plotting_funcs.py
```

```
"""
========================================================================================================================
Testing the Standard vs Deviant decoder on the full 16 item sequences - Full GAT matrix for each of the 7 sequences
========================================================================================================================
"""

# ---- import the packages -------
import config
import matplotlib.pyplot as plt
from functions import stats_funcs, SVM_funcs, utils
import numpy as np
import os.path as op
import mne
import matplotlib.ticker as ticker
from jr.plot import pretty_gat

#  ----------------------------------------------- ----------------------------------------------- ---------------------
#  ---------------------------------------- PLOT THE GAT PER SEQUENCES -------------------------------------------------
#  ----------------------------------------------- ----------------------------------------------- ---------------------

[... 487 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && tail -c +29000 functions/regression_funcs.py | cut -c1-240; tail -c +29000 functions/epoching_funcs.py; grep -n 'def \|surprise\b' functions/TP_funcs.py functions/cluster_funcs.py functions/utils.py| head -70
```

```
Ch_types
    if suffix == 'mag_to_grad' or 'mtg' in suffix:
        ch_types = ['mag']
        print('The grads we obtained are actually the RMS of grads so they should be considered as mags for the plots.')
    elif suffix == 'grad_to_mag' or 'gtm' in suffix:
        ch_types = ['mag']
    else:
        if ch_types =='':
            ch_types = config.ch_types

    # Load data
    betas = dict()
    for name in regressors_names:
        exec(name + "_epo = mne.read_epochs(op.join(results_path, '" + name + suffix + "_epo.fif'))")
        # betas[name] = globals()[name + '_epo']
        betas[name] = locals()[name + '_epo']
        print('There is ' + str(len(betas[name])) + ' betas for ' + name)

    # Results figures path
    fig_path = op.join(results_path, 'figures')
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && grep -n -A75 'def from_epochs_to_surprise' functions/TP_funcs.py; grep -n -A60 'def compute_surprise\|def run_cluster\|def compute_repeat' functions/TP_funcs.py | head -150
```

```
36:def from_epochs_to_surprise(subject, list_omegas,order = 1):
37-
38-    """
39-    :param subject:
40-    :param list_omegas:
41-    :param order:
42-    :return:
43-    """
44-
45-    print("================== The surprise is computed on the non-cleaned epochs and metadata  !!!! ==========")
46-
47-    metadata = epoching_funcs.update_metadata(subject, clean=False, new_field_name=None, new_field_values=None)
48-    # extract the sequences from the metadata, add the pauses as code '2' and concatenate them
49-    runs = np.unique(metadata['RunNumber'])
50-
51-    for ome in list_omegas:
52-        print("========== DETERMINING THE SURPRISE FOR LEAKY WINDOW OF %i ITEMS ========="%ome)
53-        options = {'Decay': ome, 'prior_weight': 1}
54-        field_name = 'surprise_%i'%ome
55-        surprise = []
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && sed -n 135,227p functions/cluster_funcs.py; grep -vE '^\s*#|^\s*$|MEG[0-9]{4}' config.py | tail -60 | cut -c1-200; cd ..; for u in "https://iiif.elifesciences.org/lax:84376%2Felife-84376-fig1-v2.tif/full/1500,/0/default.jpg" "https://iiif.elifesciences.org/lax/84376%2Felife-84376-fig1-v2.tif/full/1500,/0/default.jpg" "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10619979/fullTextXML"; do curl -sL -m 60 -o "f$(echo $u|md5sum|cut -c1-4)" -w '%{http_code} %{size_download}\n' "$u"; done; file f????
```

```
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
# REGRESSIONS FUNCTIONS (PREDICTORS : COMPLEXITY, SURPRISE ETC
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
def linear_regressions(subject):
    print("--- APPENDING THE NEW PREDICTORS SURPRISE AND REPEAT/ALTERNATE INTO THE METADATA ---")
    regression_funcs.update_metadata_epochs_and_save_epochs(subject)

    config.noEEG = True
    filter_names = ['Hab','Stand','Viol']
    for filter_name in filter_names:
        print(" ----- ANALYSIS PRESENTED IN FIGURE 6B ------- ")
        regression_funcs.compute_regression(subject, ['Intercept','Complexity'], "", filter_name, remap_channels='grad_to_mag',apply_baseline=True,cleaned=True)

        print(" ----- ANALYSES PRESENTED IN FIGURE SX ------- ")
        regression_funcs.compute_regression(subject, ['Intercept', 'surprise_100', 'Surprisenp1', 'RepeatAlter', 'RepeatAlternp1'],
                                            "", filter_name, remap_channels='grad_to_mag',apply_baseline=True,cleaned=True)
        regression_funcs.compute_regression(subject, ['Complexity'], "/Intercept_surprise_100_Surprisenp1_RepeatAlter_RepeatAlternp1/" + subject + "/residuals--remapped_gtmbaselined_clean-epo.fif",
                                            filter_name,cleaned=True)

        regression_funcs.compute_regression(subject, ['Intercept', 'Complexity', 'surprise_100', 'Surprisenp1', 'RepeatAlter', 'RepeatAlternp1'],
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for n in 6 7 8 2; do v=v2; curl -sL -m 60 -o fig$n.jpg -w '%{http_code} %{size_download}\n' "https://iiif.elifesciences.org/lax/84376%2Felife-84376-fig$n-$v.tif/full/1500,/0/default.jpg"; done; curl -sL -m 60 -o fig6s3.jpg -w '%{http_code}\n' "https://iiif.elifesciences.org/lax/84376%2Felife-84376-fig6-figsupp3-v2.tif/full/1500,/0/default.jpg"; curl -sL -m 60 -o fig6s1.jpg -w '%{http_code}\n' "https://iiif.elifesciences.org/lax/84376%2Felife-84376-fig6-figsupp1-v2.tif/full/1500,/0/default.jpg"; mv f9136 fig1.jpg; echo $PWD; ls *.jpg; grep -n 'config\.\(l_freq\|h_freq\|autoreject\|decim\|resample\)' -r code | head; grep -n "l_freq\|h_freq\|noEEG *=\|decim *=" -r code | head
```

**Agent calls Bash**

```bash
ls -t claims | head -3; grep -l "where:" claims/*.yaml | head -3; grep -h "where:" claims/*.yaml | grep -i openneuro | head -5; grep -l "sensor" claims/*.yaml | head
```

Result: the fetched text is not kept.

```
zhu-2023.yaml
zhuang-2025.yaml
zhu-2022.yaml
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/allen-2026.yaml
  where: OpenNeuro ds005555 v1.1.0, doi:10.18112/openneuro.ds005555.v1.1.0
  where: OpenNeuro ds005555 v1.1.0, doi:10.18112/openneuro.ds005555.v1.1.0
  where: OpenNeuro ds005555 v1.1.0, doi:10.18112/openneuro.ds005555.v1.1.0
  where: OpenNeuro ds005555 v1.1.0, doi:10.18112/openneuro.ds005555.v1.1.0
  where: OpenNeuro ds005555 v1.1.0, doi:10.18112/openneuro.ds005555.v1.1.0
claims/abadchi-2020.yaml
claims/agarwal-2018.yaml
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
claims/alatorre-cruz-2022.yaml
claims/amjad-2025.yaml
claims/anderson-2025.yaml
claims/andreassen-2022.yaml
claims/armstrong-2026.yaml
[... 1 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig6.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig7.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig8.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig6s3.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig6s1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig2.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -rn "plot_average_betas_with_sources\|clim=\|matched\|def filter\|contrast" --include=*.py . | cut -c1-200 | head -30; git remote -v | head -1; cat .gitignore | head; sed -n 1,16p functions/TP_funcs.py; sed -n 18,35p functions/TP_funcs.py
```

```
./functions/regression_funcs.py:75:def filter_good_epochs_for_regression_analysis(subject,clean=True,fields_of_interest = ['surprise_100','RepeatAlternp1']):
./functions/regression_funcs.py:94:def filter_string_for_metadata():
./functions/regression_funcs.py:575:        all_stcs, all_betasevoked = plot_average_betas_with_sources(betas, analysis_name, fig_path, xlim=[1000*xlim[0],1000*xlim[1]])
./functions/regression_funcs.py:646:                            brain = stc_timewin.plot(views=['lat'], surface='inflated', hemi='split', size=(1200, 600), subject='fsaverage', clim='auto',
./functions/cluster_funcs.py:117:def filter_the_data(subject):
./Figures/Figure8.py:43:def plot_results_GAT_chans_seqID(results,times,save_folder,compute_significance=None,suffix='SW_train_different_blocks',chance = 0.5,clim=None):
./Figures/Figure8.py:61:            ax = pretty_gat(np.nanmean(res_chan_seq,axis=0),times=times,sig=sig_all<0.05,chance = 0.5,clim=clim)
./Figures/Figure8.py:67:plot_results_GAT_chans_seqID(results,times,'/SVM/standard_vs_deviant/GAT/',compute_significance=[0,0.6],suffix='_cleaned_SW',clim=[0.37,0.63])
./Figures/Figure8.py:192:            contrast_viol_pos = []
./Figures/Figure8.py:205:                    contrast_viol_pos.append(avg_epo - avg_epo_standard)
./Figures/Figure8.py:212:                contrast_viol_pos = np.asarray(contrast_viol_pos)
./Figures/Figure8.py:213:                p_vals = np.asarray([1]*contrast_viol_pos.shape[1])
./Figures/Figure8.py:214:                p_values = stats_funcs.stats(contrast_viol_pos[:, inds_stats[0]], tail=1)
./Figures/Figure7.py:7:# or deviant. The selected standard training trials were matched with deviants ordinal positions in the sequence. We then tested
origin	https://github.com/Fosca/Binary_Sequences (fetch)
run_cluster.py
config_files_mne_bids_pipeline
initialization_paths
TransitionProbModel
functions/__pycache__
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'PYEOF'
import yaml
F="OpenNeuro ds004482 v1.0.0, doi:10.18112/openneuro.ds004482.v1.0.0"
C=[]
def S(p,rel=None,about=None,test=None,stat=None,cor=None,n=None):
    d={}
    if about:d['about']=about
    if test:d['test']=test
    if stat:d['statistic']=stat
    d['p']=p
    if rel:d['p_relation']=rel
    if cor:d['corrected']=cor
    if n:d['n']=n
    return d
def E(q,v,t=None,u=None):
    d={'quantity':q,'value':v,'tolerance':round(abs(v)*.1,6) if t is None else t}
    if u:d['unit']=u
    return d
def add(id,statement,source,quote=None,stats=None,expected=None,criterion=None,fmri=False,data=None,dep=None,inferred=None):
    d=dict(id=id,statement=statement,source=source)
    if quote:d['quote']=quote
    if inferred:d['inferred']=inferred
    if stats:d['statistics']=stats
    if fmri:d['data']='elsewhere';d['where']=F
    if data:d['data']=data
    if dep:d['depends_on']=dep
    if expected:d['expected']=expected
    if criterion:d['criterion']=criterion
    C.append(d)

CB='cluster-based permutation test'
SCB='spatiotemporal cluster-based permutation test'
N='19 MEG participants'
PIPE='MEG data prepared as in the opening comment (M1 to M4). '
GFP=('GFP as in the opening comment (M5). Per participant and time point, the Pearson correlation '
 'across the seven sequences between GFP and LoT complexity (code, compute_corr_comp); the 19 correlation '
 'time courses are tested against 0 with a temporal cluster-based permutation test (Methods, Statistical '
 'analyses; code: MNE defaults, two-tailed, cluster-forming threshold at p < 0.05, 4096 permutations). ')
REG=('Per participant, magnetometer and time point, the linear regression of single-item epochs on complexity '
 'described in the opening comment (M6), coefficients averaged over the four folds. The 19 coefficient maps are '
 'tested against 0 with the spatiotemporal cluster-based permutation test (M7). ')
WIN=('The paper gives no rule for how closely a cluster must match in time, so overlap in time with the reported '
 'window is what is required, and the edges found are reported beside those printed. ')

# ---------------- MEG
add('fig6a-gfp-habituation','During habituation the late part of the auditory response (108 to 208 ms after sound onset), measured by global field power, correlates positively with sequence complexity.',
 'Results, Neural signatures of complexity at the univariate level, paragraph 1; Figure 6A, top',
 'On habituation trials, the late part of the auditory response (108–208 ms) correlated positively with complexity (p=0.00024, see shaded area in the top panel of Figure 6A ): the more complex the sequence, the larger the brain response.',
 [S(0.00024,test='temporal cluster-based permutation test on Pearson correlation with complexity',n=N)],
 criterion=PIPE+'Sounds of the 10 habituation trials of each mini-session. '+GFP+'Window 0 to 350 ms (Methods, Statistical analyses). '+WIN+
 'Reproduced when a cluster with p < 0.05 and positive correlation overlaps 108 to 208 ms. Not reproduced when there is none, or its sign is negative.')
add('fig6a-gfp-standard-no-effect','On standard trials the modulation of global field power by complexity has vanished.',
 'Results, Neural signatures of complexity at the univariate level, paragraph 1; Figure 6A, middle',
 'On standard trials, this modulation of the GFP by complexity had vanished (middle panel of Figure 6A ).',
 criterion='A claim of absence, judged on the paper\'s own test. '+PIPE+'Standard sounds are all the sounds of test-phase trials that hold no deviant (code, Figure 6 script). '+GFP+
 'Window 0 to 350 ms (Methods, Statistical analyses). Reproduced when no cluster has p < 0.05, not reproduced when one does. The mean correlation in 108 to 208 ms, the habituation window, is reported either way.')
add('fig6a-gfp-deviant','For deviant sounds the effect reverses. Global field power correlates negatively with complexity from 116 to 300 ms and from 312 to 560 ms, so deviants elicit larger responses in simpler sequences.',
 'Results, Neural signatures of complexity at the univariate level, paragraph 1; Figure 6A, bottom',
 'the GFP computed on the deviant exhibited the reversed effect, that is a negative correlation with complexity on the 116–300 ms time window (p=0.0005) and on the 312–560 ms time window (p=0.0005), indicating that deviants elicit larger brain responses in sequences with lower complexity',
 [S(0.0005,about='cluster from 116 to 300 ms',test='temporal cluster-based permutation test on Pearson correlation with complexity',n=N),
  S(0.0005,about='cluster from 312 to 560 ms',test='temporal cluster-based permutation test on Pearson correlation with complexity',n=N)],
 criterion=PIPE+'Deviant sounds only. '+GFP+'Window 0 to 600 ms (Methods, Statistical analyses, and the shaded areas of Figure 6A; the published script crops at 350 ms for every trial type and cannot have given the second window). '+WIN+
 'Reproduced when clusters with p < 0.05 and negative correlation overlap both reported windows, whether as two clusters or as one that spans both. Partially reproduced when only one of the two windows is covered.')
def regclaim(id,name,st,src,quote,stats,items,win,w1,w2,sign):
    add(id,st,src,quote,stats,criterion=PIPE+items+REG+win+WIN+
     f'Reproduced when at least one cluster with positive and one with negative coefficients have p < 0.05 and overlap {w1} and {w2} respectively. Partially reproduced when only one of the two does. '+sign)
Q6B='Several significant clusters were found for each of the three trial types'
SRC6='Results, Neural signatures of complexity at the univariate level, paragraph 2; Figure 6B and Figure 6, figure supplement 3, left column'
regclaim('fig6b-regression-habituation','hab','Regression of the evoked responses on complexity gives two significant spatiotemporal clusters in sensor space for habituation sounds, from 72 to 216 ms and from 96 to 212 ms.',SRC6,
 Q6B+' ( habituation: cluster 1 from 72 to 216 ms, p=0.0004, cluster 2 from 96 to 212 ms, p=0.0002',
 [S(.0004,about='cluster 1, 72 to 216 ms',test=SCB,n=N),S(.0002,about='cluster 2, 96 to 212 ms',test=SCB,n=N)],
 'Habituation sounds, positions 2 to 16 (code, filter Hab). ','Window 0 to 350 ms (Methods; code). ','72 to 216 ms','96 to 212 ms','The signs of the clusters are read from figure supplement 3 (cluster 1 positive, cluster 2 negative).')
regclaim('fig6b-regression-standard','stand','Regression on complexity also gives two significant clusters for standard sounds of the test phase, from 96 to 180 ms and from 96 to 184 ms.',SRC6,
 Q6B+' ... standard : cluster 1 from 96 to 180 ms, p=0.0038, cluster 2 from 96 to 184 ms, p=0.001',
 [S(.0038,about='cluster 1, 96 to 180 ms',test=SCB,n=N),S(.001,about='cluster 2, 96 to 184 ms',test=SCB,n=N)],
 'Sounds of test-phase trials that hold no deviant, positions 2 to 16 (code, filter Stand). ','Window 0 to 350 ms (Methods; code). ','96 to 180 ms','96 to 184 ms','The signs of the clusters are read from figure supplement 3 (cluster 1 positive, cluster 2 negative).')
regclaim('fig6b-regression-deviant','dev','Regression on complexity gives two long-lasting significant clusters for deviant sounds, from 60 to 600 ms and from 56 to 600 ms.',SRC6,
 Q6B+' ... deviant : cluster 1 from 60 to 600 ms, p=0.0002, cluster 2 from 56 to 600 ms, p=0.0002',
 [S(.0002,about='cluster 1, 60 to 600 ms',test=SCB,n=N),S(.0002,about='cluster 2, 56 to 600 ms',test=SCB,n=N)],
 'Deviant sounds only (code, filter Viol). ','Window 0 to 600 ms (Methods; code). ','56 to 600 ms','60 to 600 ms','The signs are read from figure supplement 3, where the 56 ms cluster is positive and the 60 ms cluster negative. The length of each cluster is reported, as the text later contrasts this lasting effect with the brief one of the other trial types.')
add('fig6b-opposite-sign-deviants','Complexity affects the same sensors in opposite directions for deviants and for habituation and standard sounds.',
 'Figure 6B legend; Results, Neural signatures of complexity at the univariate level, paragraph 3',
 'The clusters involved the same sensors but on different time windows (indicated by the shaded areas) and with an opposite t-value for deviant trials.',
 dep=['fig6b-regression-habituation','fig6b-regression-standard','fig6b-regression-deviant'],
 criterion='From the clusters of the three regressions named in depends_on. The legend shows one cluster per trial type and its averaged t-map. The paper compares them by eye and gives no measure of overlap, which is open. The readings are (a) the sensors shared by the habituation (and standard) cluster and the deviant cluster shown in Figure 6B have averaged t-values of opposite sign; (b) the averaged t-maps over all 102 magnetometers, each over its own cluster window, correlate negatively between deviant and habituation, and between deviant and standard. Reproduced when the sign is opposite for both habituation and standard under either reading. Partially reproduced when it is opposite for one of them only.')
add('fig6b-sources-temporal-precentral','In source space the effects of complexity lie in temporal and precentral regions of the cortex.',
 'Results, Neural signatures of complexity at the univariate level, paragraph 2; Figure 6B, insets',
 'Regression coefficients of the sequence complexity predictor were projected to source space. The results showed that complexity effects were present in temporal and precentral regions of the cortex.',
 dep=['fig6b-regression-habituation','fig6b-regression-standard','fig6b-regression-deviant'],
 criterion='Source reconstruction as in the Methods (Source reconstruction): FreeSurfer surfaces, three-layer boundary element model, dSPM with loose 0.2, depth 0.8 and SNR 3, noise covariance from the 200 ms before the first item of each sequence, applied to each participant\'s regression coefficients, morphed to fsaverage (20,484 vertices) and averaged over participants. The map is taken at the time of maximal amplitude (Figure 6B gives 124, 132 and 160 ms for habituation, standard and deviant). No statistic is given for the sources, and the display threshold and the anatomical parcellation are open. The readings of the threshold are (a) the lower limit printed on each colour bar of Figure 6B (5.4, 4.4 and 14.8), (b) the top 4% of vertices, the lower limit of MNE\'s automatic colour scale, which the code uses for its cluster source plots. The FreeSurfer Desikan-Killiany labels are a standard choice. Reproduced when, for each of the three trial types, the vertices above threshold include both temporal and precentral labels in at least one hemisphere under one reading. Partially reproduced when this holds for one or two trial types.')
add('fig6s1-gfp-deviant-minus-standard','Global field power of the contrast between deviants and position-matched standards also correlates negatively with complexity.',
 'Results, Neural signatures of complexity at the univariate level, paragraph 3; Figure 6, figure supplement 1A',
 'The same analyses were performed on the contrast of deviants-matched standards conditions. Matched-standard trials are selected such that they matched the deviants’ ordinal position, which was specific to each sequence. These results are reported in Figure 6—figure supplement 1 .',
 criterion=PIPE+'Matched standards are sounds of test-phase trials without a deviant, at the four deviant positions of the same sequence (Results, same paragraph; Figure 1A). GFP is that of the difference of the evoked responses, deviant minus matched standard, per sequence and participant (Methods, GFP and linear regressions). '+GFP+'Window 0 to 600 ms. The published code has no script for this contrast, so whether standards are equalised in number with deviants is open. The readings are (a) all matched standards; (b) as many as deviants at each position, as in the code\'s balance_epochs_violation_positions. Reproduced when a cluster with p < 0.05 and negative correlation is found under either reading. The figure shows three shaded windows, near 145 to 280, 315 to 500 and 525 to 570 ms (read by eye), and their overlap with what is found is reported.')
add('fig6s1-regression-deviant-minus-standard','Regression of the contrast between deviants and matched standards on complexity gives two significant spatiotemporal clusters.',
 'Figure 6, figure supplement 1B, legend',
 'Right: spatiotemporal clusters where regression coefficients were significantly different from 0. Two clusters were found, the sake of illustration, only one is shown here.',
 criterion=PIPE+'Matched standards as for fig6s1-gfp-deviant-minus-standard. Neither the Methods nor the code says how a contrast enters the regression. The readings are (a) per participant, the seven evoked differences (deviant minus matched standard, one per sequence) regressed on complexity; (b) each deviant epoch minus the mean of the matched standards of the same sequence and position, regressed epoch by epoch as in M6. The 19 coefficient maps are tested as in M7, window 0 to 600 ms. Reproduced when at least two clusters have p < 0.05 under either reading. Partially reproduced when only one does. The cluster drawn in the figure runs from 120 to 352 ms, and overlap with it is reported.')
S2='Results, Controlling for local transition probabilities, paragraph 2; Figure 6, figure supplement 2 and figure supplement 3, middle column'
CTRL=('The regression of M6 with six regressors (Results, same section, paragraph 1; code): intercept, complexity, transition-based surprise and repetition or alternation for the current item, and the same two for the next item. '
 'Surprise is that of an ideal observer that learns first-order transitions with an exponential decay of 100 items (Methods, GFP and linear regressions), run by run, with the pause between trials entered as a third symbol so that transitions are not counted across it, and prior weight 1 (code, TP_funcs.py). Regressors are z-scored within participant, and epochs with a missing regressor are dropped (code). The complexity coefficients are tested as in M7. ')
def ctrl(id,st,q,stats,items,win,a,b):
    add(id,st,S2,q,stats,criterion=PIPE+items+CTRL+win+WIN+f'Reproduced when one cluster with positive and one with negative coefficients have p < 0.05 and overlap {a} and {b} respectively. Partially reproduced when only one does.')
ctrl('fig6s2-complexity-controlled-habituation','With transition-based surprise and repetition or alternation in the model, complexity still gives two significant clusters for habituation sounds, from 96 to 244 ms and from 112 to 220 ms.',
 Q6B+' ( habituation: cluster 1 from 96 to 244 ms, p=0.0162, cluster 2 from 112 to 220 ms, p=0.014',
 [S(.0162,about='cluster 1, 96 to 244 ms',test=SCB,n=N),S(.014,about='cluster 2, 112 to 220 ms',test=SCB,n=N)],'Habituation sounds, positions 2 to 16. ','Window 0 to 350 ms. ','96 to 244 ms','112 to 220 ms')
ctrl('fig6s2-complexity-controlled-standard','With the transition regressors in the model, complexity still gives two significant clusters for standard sounds, from 104 to 180 ms and from 100 to 220 ms.',
 Q6B+' ... standard : cluster 1 from 104.0 to 180.0 ms, cluster value=1.50, p=0.0226, cluster 2 from 100 to 220 ms, p=0.0004',
 [S(.0226,about='cluster 1, 104 to 180 ms',test=SCB,stat='cluster value = 1.50',n=N),S(.0004,about='cluster 2, 100 to 220 ms',test=SCB,n=N)],'Sounds of test-phase trials without a deviant, positions 2 to 16. ','Window 0 to 350 ms. ','104 to 180 ms','100 to 220 ms (figure supplement 3 prints 108 to 220 ms)')
ctrl('fig6s2-complexity-controlled-deviant','With the transition regressors in the model, complexity still gives two significant clusters for deviant sounds, from 224 to 600 ms and from 116 to 600 ms.',
 Q6B+' ... deviant : cluster 1 from 224 to 600 ms, p=0.0088, cluster 2 from 116 to 600 ms, p=0.0006',
 [S(.0088,about='cluster 1, 224 to 600 ms',test=SCB,n=N),S(.0006,about='cluster 2, 116 to 600 ms',test=SCB,n=N)],'Deviant sounds only. ','Window 0 to 600 ms. ','224 to 600 ms','116 to 600 ms')
add('fig6s3-complexity-on-residuals','The complexity effects remain when the transition regressors are entered first and complexity is regressed on the residuals.',
 'Results, Controlling for local transition probabilities, paragraph 2; Figure 6, figure supplement 3, right column',
 'The results remained even when the transition-based surprise regressors were entered first, and then the regression on complexity was performed on the residuals',
 criterion=PIPE+'First the regression of M6 with intercept, surprise and repetition or alternation for the current and the next item, without complexity; then complexity alone, without an intercept, regressed on the residuals (code, linear_regressions in cluster_funcs.py). Item selections, windows and regressors as in the three fig6s2 claims; coefficients tested as in M7. Reproduced when, for each of the three trial types, at least one cluster of each sign has p < 0.05. Partially reproduced when this holds for one or two trial types, or for one sign only. The windows printed in the figure are 100 to 244 and 112 to 220 ms (habituation), 104 to 180 and 108 to 220 ms (standard), 224 to 600 and 116 to 600 ms (deviant), and overlap with them is reported.')
add('fig6s4-transition-regressor-latencies','For habituation and standard sounds, repetition or alternation affects an early peak at 80 ms and a later one at 170 ms after sound onset, while transition-based surprise has a single peak at about 110 ms.',
 'Discussion, paragraph on statistical learning (paragraph 5); Figure 6, figure supplement 4',
 'for habituation and standard trials, repetition/alternation impacted on both an early peak at 80 ms and a later one at 170 ms after stim onset, perhaps reflecting sensory bottom-up versus top-down processes. Transition-based surprise exhibited only one peak at ~110 ms after stim onset.',
 expected=[E('early peak, repetition or alternation of item n',80,u='ms'),E('late peak, repetition or alternation of item n',170,u='ms'),E('peak, transition-based surprise of item n',110,u='ms')],
 dep=['fig6s2-complexity-controlled-habituation','fig6s2-complexity-controlled-standard'],
 criterion='The coefficients of the current item\'s regressors in the six-regressor model of the fig6s2 claims, averaged over the 19 participants, for habituation and for standard sounds. How a peak is found is open. The readings are (a) local maxima over 0 to 250 ms of the root mean square over magnetometers of the averaged coefficients; (b) local maxima of the largest absolute coefficient over magnetometers. Reproduced when, under either reading, repetition or alternation has peaks within both tolerances and the largest peak of surprise is within its own, for both trial types. Partially reproduced when this holds for one trial type or one regressor.')
DEC=PIPE+'Decoder as in the opening comment (M8), trained on all sequences together and tested on the left-out runs, per sequence. '
S7='Results, Time-resolved decoding of violation responses, paragraph 3; Figure 7A'
add('fig7a-decoding-by-sequence','Deviants can be decoded from position-matched standards in all sequences except the two most complex, Shrinking and Complex.',S7,
 'Decoding of deviants reached significance for all sequences except for the most complex ones ( Shrinking and Complex ).',
 criterion=DEC+'The measure is the projection on the decision vector (distance to the hyperplane) of left-out deviants minus that of left-out matched standards, trained and tested at the same time point (Figure 7A legend). Per sequence, a temporal cluster-based permutation test over participants against 0 on the full window after onset, cluster p < 0.05, two-tailed, 4096 permutations (Figure 7 legend; Methods, Statistical analyses; code, plot_timecourses). Reproduced when Repeat, Alternate, Pairs, Quadruplets and Pairs&Alt.1 each have a significant positive cluster and Shrinking and Complex have none. Partially reproduced when six of the seven sequences agree with this. The published Figure 7 script plots classification accuracy against 0.5 instead of the projection, and that is shown as a variant.')
add('fig7a-early-peak-simple-sequences','For Repeat and Alternate the deviant decoder shows a sharp initial mismatch response peaking at about 150 ms, while for all other sequences it develops later, more slowly and with lower amplitude.',S7,
 'For the simplest Repeat and Alternate sequences, which could be learned solely based on transition probabilities, a sharp initial mismatch response was seen, peaking at ~150 ms. For all other sequences, the decoder exhibited a later, slower, lower-amplitude and sustained development of above-chance performance',
 expected=[E('latency of the decoding peak, Repeat',150,u='ms'),E('latency of the decoding peak, Alternate',150,u='ms')],
 criterion=DEC+'Time courses of the projection difference of fig7a-decoding-by-sequence, averaged over participants. The paper does not say how the peak was found nor how "later" was measured. The peak is read as the maximum before the next sound (0 to 250 ms), as the text calls it the initial response. For "later" the readings are (a) the time of the maximum in the whole window; (b) the start of the first significant cluster. Reproduced when both latencies are within tolerance, the peak amplitudes of Repeat and Alternate exceed those of the other five sequences, and, under one reading, the other sequences that decode significantly are later than both. Partially reproduced when the latencies hold and one of the other two parts fails.')
add('fig7a-decoding-correlates-with-complexity','The decoding of violations correlates with sequence complexity, falling as complexity rises, in a temporal cluster from 90 to 580 ms.',S7,
 'A temporal cluster-based permutation test on Pearson correlation with sequence complexity showed that the decoding of violations significantly correlated with complexity (temporal cluster from 90 to 580 ms).',
 [S(.05,'<',test='temporal cluster-based permutation test, two-tailed, on Pearson correlation with complexity',n=N)],
 criterion=DEC+'Per participant and time point, the Pearson correlation over the seven sequences between the projection difference and complexity, tested against 0 with a two-tailed temporal cluster-based permutation test, p < 0.05 (Figure 7 legend; code, compute_corr_comp and plot_timecourses). '+WIN+'Smoothing with 100 ms windows leaves window centres only up to about 550 ms, where Figure 7A also ends, so the printed 580 ms may not be reachable. Reproduced when a significant cluster with negative correlation (sign read from the heat map) overlaps 90 to 580 ms.')
add('fig7b-habituation-projection','On habituation trials, the decoder\'s classification of sounds as standard weakens with sequence complexity, in two windows of about 90 to 220 ms and 330 to 460 ms.',
 'Results, Time-resolved decoding of violation responses, paragraph 4; Figure 7B',
 'the decoder’s classification as standard, quantified as the projection on the decision vector, decreased significantly with sequence complexity over two time windows (temporal cluster from ~90–220 ms and ~330–460 ms)',
 [S(.05,'<',test='temporal cluster-based permutation test, two-tailed, on Pearson correlation with complexity',n=N)],
 criterion=DEC+'The decoders of both folds are applied to all sounds of the habituation trials and their projections averaged (code, GAT_SVM_trained_all_sequences), at matching training and testing times. The correlation with complexity and its test are those of fig7a-decoding-correlates-with-complexity. In the figure lower projections mean standard, so weaker classification as standard is a positive correlation. '+WIN+'Reproduced when positive clusters with p < 0.05 overlap both windows. Partially reproduced when one window is covered.')
add('fig7b-delay-with-complexity','On habituation trials the switch of the decoder from deviant to standard is increasingly delayed as sequences become more complex.',
 'Figure 7B legend; Results, Time-resolved decoding of violation responses, paragraph 4',
 'The early brain response is classified as deviant but later as standard. This projection time course is increasingly delayed as a function of sequence complexity',
 dep=['fig7b-habituation-projection'],
 criterion='From the projections of fig7b-habituation-projection. The paper shows the ordering of the curves and reports no latency test, so the measure of delay is open. The readings are (a) for each sequence, the time at which the participant-averaged projection first crosses from positive to negative after onset; (b) the time at which it reaches half of the distance from its early maximum to its following minimum. Reproduced when, under either reading, the latency has a positive Pearson correlation with complexity over the seven sequences at p < 0.05, the paper\'s measure of association and threshold. Partially reproduced when the correlation is positive and not significant.')
F8=('Item decoders of M8, with the outputs of decoders trained from 130 to 210 ms averaged (Figure 8 legend; the code uses 131 to 210 ms), applied to epochs of whole sequences baselined from -200 to 0 ms (Methods, Epoching parameters) and smoothed with the same 100 ms window. Test-phase trials are projected with the decoder of the fold in which they were left out, and habituation trials with both decoders, averaged (code, SVM_funcs.py). ')
F8T=('Per sequence and deviant position, the participant means of deviant trials minus those of trials without a deviant, at the same times in the sequence, are tested with a cluster-based permutation test from 0 to 600 ms after deviant onset at p < 0.05 (Methods, Statistical analyses). The text does not give the tail; the code tests one-tailed for deviant above standard, which is followed, and the two-tailed test is a variant. Two points are open. Whether whole-sequence epochs went through autoreject, where the code takes epochs not cleaned and the Methods apply autoreject to baselined epochs in general. And how the smoothed windows are timed, where the code labels a window of whole-sequence data by its start and a window of item data by its centre. The readings are the four combinations of cleaned or not and start or centre. ')
S8='Results, Decoder performance over the full extent of each sequence, paragraph 2; Figure 8A'
add('fig8a-individual-deviants','Each individual deviant elicits a decodable response at each of the four positions in the five simpler sequences, while for Shrinking and Complex only the deviant at the last position (15) does.',S8,
 'All individual deviants elicited a decodable response (see Materials and methods ) except for the two highest-complexity sequences: Shrinking and Complex (failure at all positions exception the last one, i.e. 15).',
 criterion=PIPE+F8+F8T+'The pattern has 28 cells, 22 significant (20 in the five simpler sequences and position 15 in Shrinking and Complex) and 6 not. Reproduced when all 28 agree under one reading. Partially reproduced when all 28 do not agree but at least 15 of the 20 cells of the simpler sequences are significant and at most 3 of the 8 cells of Shrinking and Complex are; this grade is the registry\'s, as the paper gives no summary measure. The full table is reported.')
add('fig8a-alternate-two-peaks','In the Alternate sequence a single deviant gives two consecutive peaks of the deviancy signal, as if it were two violations.',S8,
 'Interestingly, for the alternate sequence, two consecutive peaks indicate that, when a single repetition is introduced in an alternating sequence (e.g. ABABBBAB… instead of ABABABAB…), the brain interprets it as two consecutive violations',
 dep=['fig8a-individual-deviants'],
 criterion='Projections of Figure 8A as in fig8a-individual-deviants, for Alternate with deviants at positions 9, 12, 14 and 15. The paper gives no test for the second peak. It is read from the figure as a local maximum of the participant-averaged deviant minus standard projection after each of the deviant and the next sound, that is one in 0 to 250 ms and one in 250 to 500 ms after deviant onset, with both above zero. Reproduced when both are found at all four positions, partially reproduced at two or three. Repeat, where the text describes one peak, is shown beside it.')
add('fig8a-chunk-number-violations','Within chunks of repeated sounds the brain detects both shortening and lengthening of a chunk, in Pairs (one or three instead of two) and in Quadruplets (three or five instead of four).',
 'Results, Decoder performance over the full extent of each sequence, paragraph 3; Figure 8A',
 'within a chunk of consecutive items, they detect violations consisting in both chunk shortening (one repeated tone instead of two in Pairs ; three tones instead of four in Quadruplets ) and chunk lengthening (three repeated tones instead of two, as well as five instead of four)',
 dep=['fig8a-individual-deviants'],
 criterion='The tests of fig8a-individual-deviants for Pairs and Quadruplets. Figure 1A gives the effect of each deviant on its chunk. In Pairs (AABBAABBAABBAABB) positions 10 and 14 shorten a pair and lengthen the next chunk, and positions 11 and 15 lengthen the pair before and shorten their own. In Quadruplets (AAAABBBBAAAABBBB) position 12 shortens a quadruplet, positions 9 and 13 lengthen the one before, and position 15 breaks one. Reproduced when all eight positions are significant. Partially reproduced when, in each sequence, at least one position of each kind is significant.')
add('fig8a-pairsalt-nested-context','In Pairs&Alt.1 the expectation changes within the sequence. An unexpected alternation is detected in the part made of pairs and an unexpected repetition in the part made of alternations a second later.',
 'Results, Decoder performance over the full extent of each sequence, paragraph 3; Discussion, paragraph 11; Figure 8A',
 'at positions 9–12, subjects expect to hear two pairs (AABB) and are surprised to hear A B BB (unexpected alternation), but just a second later, at positions 13–16, they expect an alternation (ABAB) and are surprised to hear A A AB (unexpected repetition)',
 dep=['fig8a-individual-deviants'],
 criterion='The tests of fig8a-individual-deviants for Pairs&Alt.1 at positions 10, 11, 14 and 15 (the Discussion prints 10, 12, 14 and 15; Figures 1A and 8A and the code have 10, 11, 14 and 15). Reproduced when all four are significant, as the Discussion states for each of these locations. Partially reproduced when at least one of 10 and 11 and at least one of 14 and 15 are.')
add('fig8a-habituation-deviant-like','During habituation sounds are partly classified as deviants, more so for complex sequences. After habituation the deviancy response to standards is much reduced but still ordered by complexity.',
 'Results, Decoder performance over the full extent of each sequence, paragraph 4; Figure 8A, top two rows of each sequence',
 'during habituation (top line), sequences are partially unpredictable, as shown by red responses to successive stimuli, but that effect is strongly modulated by complexity ... As expected, after habituation, the deviancy response to standards is much reduced, but still ordered by complexity.',
 criterion=PIPE+F8+'The paper describes the figure and reports no test. The measure is open. The readings are the mean projection, per participant and sequence, over (a) the whole sequence, 0 to 4000 ms; (b) the 130 to 210 ms after each sound, the window of the decoder. Per participant the Pearson correlation of this mean with complexity over the seven sequences is taken, as the paper does for its other projections, and tested over participants against 0, and habituation is compared with standard trials (paired t-test on the means over sequences), both at p < 0.05, two-tailed, a standard choice. Reproduced when, under either reading, the correlation is positive for habituation and for standard and the projection is lower for standard. Partially reproduced when two of the three hold.')
G='Results, Decoder performance over the full extent of each sequence, paragraph 5; Figure 8B'
GC=('Per sequence, the generalization-across-time matrix of classification accuracy on left-out runs (Methods, Generalization across time; code, metric score; Figure 8B colour scale, chance 0.5), tested against 0.5 over participants with a temporal-temporal cluster-based permutation test on 0 to 600 ms for both axes, p < 0.05, one-tailed for above chance with 4096 permutations (code, Figure 8 script; the text does not give the tail). ')
add('fig8b-gat-by-sequence','In the generalization-across-time matrices deviants are decoded in Repeat, Alternate, Pairs, Quadruplets and Pairs&Alt.1 but not in Shrinking and Complex.',G,
 'Pairs, Quadruplets, and Pairs+Alt . 1 sequences still show significant decoding but not Shrinking and Complex sequences, indicating that the ability to decode deviant signals decreases with complexity.',
 criterion=DEC+GC+'Reproduced when the first five sequences each have a significant cluster and Shrinking and Complex have none. Partially reproduced when six of the seven sequences agree with this.')
add('fig8b-gat-repeat-alternate-shape','Generalization over time shows a peak near 150 ms with a partial square pattern for Repeat, a sign of sustained maintenance, and four peaks spaced by the interval between sounds for Alternate.',G,
 'The performance for the Repeat sequence exhibits a peak corresponding to the deviant item’s presentation (~150 ms) and a large and a partial square pattern, indicating a sustained maintenance of the deviance information. The performance for the Alternate sequence shows four peaks spaced by the SOA',
 expected=[E('training and testing time of the accuracy peak, Repeat',150,u='ms')],dep=['fig8b-gat-by-sequence'],
 criterion='Participant-averaged matrices of fig8b-gat-by-sequence. The paper describes shapes and gives no test. Taken from its words, for Repeat (a) the maximum accuracy lies within tolerance of 150 ms on both axes and (b) the significant cluster holds cells with training and testing times more than 250 ms apart. For Alternate the matrix is split at 250 ms on each axis, the interval between sounds, and each of the four quadrants within 0 to 500 ms holds a local maximum inside the significant cluster. Reproduced when all three hold, partially reproduced when two do.',)

# ---------------- behaviour
LMM='linear mixed model, participant as random factor'
B=('fMRI participants\' button presses. A hit is a press from 200 to 2500 ms after a deviant, no press then is a miss, and any other press is a false alarm (Methods, Behavioral data analysis). Sensitivity uses the Hautus (1995) adjustment. ')
OPENFA='The unit for the false-alarm rate is open. The readings are (a) presses per trial without a deviant, over all sequences ("overall false-alarm rate on standard no-violation trials", Results), (b) the same per sequence ("for each subject and each sequence", Methods). '
CX='Complexity from Figure 1A (opening comment). '
RB='Results, Behavior in deviant detection, '
add('behav-detection-above-chance','Participants detect deviants above chance in all sequences and at all positions (lowest d\' 0.556).',RB+'paragraph 1; Figure 2, figure supplement 1',
 'On average, participants managed to detect the deviants at above chance level in all sequences and at all positions (min d ’=0.556, min t(22) = 2.919, p<0.0080).',
 [S(.008,'<',test='one-sample t-test against 0',stat='min t(22) = 2.919',n='23 fMRI participants')],
 [E("lowest group-mean d' over sequences and positions",.556)],
 B+OPENFA+'Here d\' is computed for each of the 40 sequence and position cells. Reproduced when every cell has a mean d\' above 0 by a one-sample t-test at p < 0.05 and the lowest mean is within tolerance under one reading. Partially reproduced when only the first holds.',fmri=True)
add('fig2a-dprime-complexity','Sensitivity to deviants falls linearly with LoT complexity, both in group averages and in a mixed model.',RB+'paragraph 1; Figure 2A, top',
 'The group-averaged performance in violation detection for each sequence (regardless of deviant position) was linearly correlated with LoT complexity, both for response times to correctly detected items (RTs) (F(1, 8)=43.87, p<0.0002, R ²=0.85) and for sensitivity ( d ’) (F(1, 8)=159.4, p<0.0001, R ²=0.95)',
 [S(.0001,'<',about='group averages',test='linear regression',stat='F(1, 8) = 159.4',n='10 sequences'),S(.0001,'<',about='single participants',test=LMM,stat='F(1, 206) = 192.92',n='23 participants, 10 sequences')],
 [E("R squared, group-averaged d' on complexity",.95,.095),E('mixed-model slope of complexity',-.092,.007),E('mixed-model intercept',3.39,.17)],
 B+OPENFA+CX+'Linear regression on the ten group means, and a mixed model with a random intercept per participant and no random slope (Methods). Tolerances for slope and intercept are the uncertainties the paper prints. Reproduced when both slopes are negative at p < 0.05 and the three values are within tolerance under one reading. Partially reproduced when the slopes hold and a value does not.',fmri=True)
add('fig2a-rt-complexity','Response times to detected deviants rise linearly with LoT complexity, both in group averages and in a mixed model (17.4 ms per unit).',RB+'paragraph 1; Figure 2A, bottom',
 'as well as for responses times (F(1, 203)=110.87, p<0.0001, with estimates of 17.4 ms±1.6 for the LoT complexity predictor, and 475.4 ms±38.6 for the intercept)',
 [S(.0002,'<',about='group averages',test='linear regression',stat='F(1, 8) = 43.87',n='10 sequences'),S(.0001,'<',about='single participants',test=LMM,stat='F(1, 203) = 110.87',n='23 participants, 10 sequences')],
 [E('R squared, group-averaged response time on complexity',.85,.085),E('mixed-model slope of complexity',17.4,1.6,'ms'),E('mixed-model intercept',475.4,38.6,'ms')],
 B+CX+'Mean response time to hits per participant and sequence; models as in fig2a-dprime-complexity. Tolerances for slope and intercept are the uncertainties the paper prints. Reproduced when both slopes are positive at p < 0.05 and the three values are within tolerance. Partially reproduced when the slopes hold and a value does not.',fmri=True)
add('behav-false-alarms','False alarms are rare. They show no significant linear relation with complexity in group averages, and a small one in a mixed model.',RB+'paragraph 1',
 'As for false alarms, they were rare, and no significant linear relationship with LoT complexity was found in group averages (F(1, 8)=2.18, p=0.18), although a small effect was found in a linear mixed model with participant as the random factor (F(1, 206)=4.83, p<0.03, with estimates of 0.038±0.017 for the LoT complexity predictor, and 1.57±0.39 for the intercept).',
 [S(.18,about='group averages',test='linear regression',stat='F(1, 8) = 2.18',n='10 sequences'),S(.03,'<',about='single participants',test=LMM,stat='F(1, 206) = 4.83',n='23 participants, 10 sequences')],
 [E('mixed-model slope of complexity on false alarms',.038,.017),E('mixed-model intercept',1.57,.39)],
 B+CX+'The unit of the false-alarm measure is not stated. The readings are (a) a percentage of trials, (b) a count per sequence. Reproduced when the regression on group means has p > 0.05, the mixed-model slope is positive at p < 0.05, and slope and intercept are within the printed uncertainties under one reading. Partially reproduced when only the two tests agree.',fmri=True)
SUR=('Transition-based surprise of each deviant from an ideal observer Bayesian model, within each block and participant (Methods, Behavioral data analysis), averaged over all deviants of the block for d\' and over detected ones for response times. The observer\'s memory is stated only for the MEG analysis (exponential decay over 100 items), and that value is one reading, no decay within the block the other. ')
add('behav-surprise-and-complexity','Adding transition-based surprise improves the models of sensitivity and of response time, but the effect of LoT complexity remains highly significant.',RB+'paragraph 2',
 'The effect of transition-based surprise was indeed significant in the new model (F(1, 205)=4.35, p<0.039), but LoT complexity effect remained highly significant (F(1, 205)=106.28, p<0.0001). ... Transition-based surprise explained some of the variance in RTs (F(1, 202)=12.51, p<0.0006), but again the effect of LoT complexity remained highly significant (F(1, 202)=46.3, p<0.0001).',
 [S(.038,'<',about="d', adding surprise",test='likelihood ratio test',stat='chi2(1) = 4.35'),S(.039,'<',about="d', surprise",test=LMM,stat='F(1, 205) = 4.35'),S(.0001,'<',about="d', complexity with surprise in the model",test=LMM,stat='F(1, 205) = 106.28'),
  S(.0005,'<',about='response time, adding surprise',test='likelihood ratio test',stat='chi2(1) = 12.27'),S(.0006,'<',about='response time, surprise',test=LMM,stat='F(1, 202) = 12.51'),S(.0001,'<',about='response time, complexity with surprise in the model',test=LMM,stat='F(1, 202) = 46.3')],
 criterion=B+OPENFA+CX+SUR+'Mixed models with a random intercept per participant. Reproduced when, for both measures, the likelihood ratio test favours the model with surprise at p < 0.05 and complexity stays significant at p < 0.05 with its sign (negative for d\', positive for response time), under one combination of readings. Partially reproduced when complexity stays significant for both and surprise improves one or neither.',fmri=True)
add('behav-quadratic-term','The effect of complexity on behaviour is mainly linear. A quadratic term does not improve the models of sensitivity, and improves that of response time only when surprise is left out.',RB+'paragraph 3',
 'For sensitivity, a quadratic term did not improve goodness of fit, whether transition-based surprise was also included ( χ ²(1)=1.58, p=0.21) or not ( χ ²(1)=0.02, p=0.89). For RTs, it did not improve goodness of fit in the model including transition-based surprise ( χ ²(1)=1.43, p=0.23), but it did when transition-based surprise was not included ( χ ²(1)=6.76, p<0.010).',
 [S(.21,about="d', with surprise",test='likelihood ratio test',stat='chi2(1) = 1.58'),S(.89,about="d', without surprise",test='likelihood ratio test',stat='chi2(1) = 0.02'),S(.23,about='response time, with surprise',test='likelihood ratio test',stat='chi2(1) = 1.43'),S(.01,'<',about='response time, without surprise',test='likelihood ratio test',stat='chi2(1) = 6.76')],
 criterion=B+OPENFA+CX+SUR+'Likelihood ratio tests between the mixed models with and without a squared complexity term, at p < 0.05. Reproduced when the three absent effects are absent and the fourth is present. Partially reproduced when three of the four agree.',fmri=True,dep=['behav-surprise-and-complexity'])
add('fig2b-lot-best-model','Among six complexity metrics, each with and without surprise, LoT complexity with surprise gives the best fit of both sensitivity (AIC 582.9) and response time (AIC 3031.2).',RB+'paragraph 4; Figure 2B',
 'for sensitivity, the best models to predict performance were, in this order, ‘LoT complexity + surprise’ (AIC = 582.9, conditional R ²=0.62), ‘LoT complexity’ (AIC = 587.9, conditional R ²=0.62) and ‘change complexity + surprise’ (AIC = 610.8, conditional R ²=0.55). For RTs, the best models were ‘LoT complexity + surprise’ (AIC = 3031.2, conditional R ²=0.55)',
 expected=[E("AIC, d', LoT complexity + surprise",582.9),E("AIC, d', LoT complexity",587.9),E("AIC, d', change complexity + surprise",610.8),E('AIC, response time, LoT complexity + surprise',3031.2),E('AIC, response time, change complexity + surprise',3038.1)],
 criterion=B+OPENFA+CX+SUR+'Twelve mixed models per measure, with a random intercept per participant. The metrics are LoT, entropy of transition pairs, Lempel-Ziv, number of subsymmetries, chunk complexity and change complexity, computed for the ten sequences as in Planton et al. (2021), which this paper cites for their details and which has to be read for them. Whether the models were fitted by maximum likelihood or restricted maximum likelihood is open, and both are read. Reproduced when LoT complexity with surprise has the lowest AIC for both measures, partially reproduced when it does for one. The expected AIC values are reported for comparison and do not decide, as they depend on the fitting method. The text prints AIC 610.8 for response time with change complexity alone, which repeats the value for sensitivity and looks like a slip, so it is not used.',fmri=True)
BR='Results, Behavioral bracketing task, '
rs=[('Repeat',.96),('Pairs',.88),('Quadruplets',.96),('Pairs&Alt.1',.94),('Shrinking',.93),('Pairs&Alt.2',.85),('ThreeTwo',.95),('CenterMirror',.95),('Complex',.84)]
BQ='Responses to the post-experiment questionnaire of 42 participants (19 MEG and 23 fMRI) for seven sequences and of the 23 fMRI participants for three. The paper does not say whether these responses were deposited; the MEG participants\' part would belong to this dataset and the rest to OpenNeuro ds004482. Per sequence, the number of brackets, opening and closing, at each of the 17 intervals (before, between and after the 16 items), averaged over participants (Methods, Behavioral data analysis). '
add('fig2c-bracketing-lot','Participants\' bracketing of the sequences correlates strongly with the segmentation the LoT predicts for nine of the ten sequences, but not for Alternate.',BR+'paragraph 1; Figure 2C',
 'A strong correlation was found for sequences Repeat (Pearson r =0.96, p<0.0001), Pairs ( r =0.88, p<0.0001), Quadruplets ( r =0.96, p<0.0001), Pairs&Alt.1 ( r =0.94, p<0.0001), Shrinking ( r =0.93, p<0.0001), Pairs&Alt.2 ( r =0.85, p<0.0001), ThreeTwo ( r =0.95, p<0.0001), CenterMirror ( r =0.95, p<0.0001), and Complex ( r =0.84, p<0.0001), but not for Alternate ( r =0.08, p=0.77).',
 [S(.0001,'<',about=n,test='Pearson correlation',stat=f'r = {r}',n='17 intervals') for n,r in rs]+[S(.77,about='Alternate',test='Pearson correlation',stat='r = 0.08',n='17 intervals')],
 [E(f'Pearson r, {n}',r) for n,r in rs],
 BQ+'The LoT vector counts the brackets of the LoT expression in Supplementary file 1. Reproduced when the nine correlations are within tolerance and that of Alternate has p > 0.05. Partially reproduced when the nine are positive at p < 0.05 with some outside tolerance and Alternate is not significant.',data='with_inputs')
r2=[('Quadruplets',.99,.0001,'<'),('Pairs',.88,.0001,'<'),('Complex',.79,.0005,'<'),('Shrinking',.73,.002,'<'),('ThreeTwo',.68,.006,'<'),('CenterMirror',.64,.02,'<'),('Pairs&Alt.1',-.48,.071,None),('Pairs&Alt.2',-.58,.03,'<')]
add('behav-bracketing-surprise','Transition-based surprise correlates positively with the bracketing of six sequences, but not of Pairs&Alt.1 and Pairs&Alt.2, where rare repetitions are not used as boundaries.',BR+'paragraph 2',
 'Crucially, however, no positive correlation was found for sequences Pairs&Alt.1 ( r =–0.48, p=0.071) and Pairs&Alt.2 ( r =–0.58, p<0.03).',
 [S(p,rel,about=n,test='Pearson correlation',stat=f'r = {r}',n='15 transitions') for n,r,p,rel in r2],
 [E(f'Pearson r, {n}',r) for n,r,p,rel in r2],
 BQ+'The brackets before the first and after the last item are left out, giving 15 values. Surprise comes from the transition probabilities pooled over the sequence (same paragraph), read as minus the log of the probability of each transition. Whether the probabilities are those of repetition and alternation or of each item given the one before is open, and both are read. Repeat and Alternate have no variance and are left out. Reproduced when all eight are within tolerance under one reading. Partially reproduced when all eight have the reported sign and the six positive ones have p < 0.05.',data='with_inputs')

# ---------------- fMRI
FP=('fMRI preprocessing and first-level model as in the opening comment (F1, F2). ')
WB=FP+('Second-level within-subject ANOVA on the beta maps of the ten sequences, with a linear contrast weighted by LoT complexity (Methods, General linear model), voxel-wise p < 0.001 uncorrected and cluster-wise p < 0.05 FDR corrected. The labelling atlas is not named. The readings of a region being found are (a) a significant cluster includes a reported peak of the region, (b) a significant cluster has voxels in the region of a standard atlas (AAL). ')
FN='22 participants'
add('fig3a-habituation-positive-network','During habituation, activation increases with complexity in a bilateral network of supplementary motor area, precentral gyrus, cerebellum (lobules VI and VIII), superior and middle temporal gyri and anterior intraparietal sulcus.',
 'Results, A positive effect of complexity during sequence learning and tracking, paragraph 1; Figure 3A; Table 1',
 'fMRI activation mostly increased with sequence complexity in a broad and bilateral network involving supplementary motor area (SMA), precentral gyrus (preCG) abutting the dorsal part of Brodmann area 44, cerebellum (lobules VI and VIII), superior and middle temporal gyri (STG/MTG), and the anterior intraparietal sulcus (IPS) region',
 criterion=WB+'Habituation regressors. Reproduced when all of these regions are found, bilaterally, under one reading; partially reproduced when at least three of the five are. The text version of Table 1 has lost the minus signs of its coordinates, so the signs are to be read from the published table.',fmri=True)
add('table1-habituation-negative-network','During habituation, activation falls with complexity in a smaller network that mostly matches the default-mode network (medial frontal cortex, left middle cingulate gyrus, left angular gyrus and left pars orbitalis).',
 'Results, A positive effect of complexity during sequence learning and tracking, paragraph 1; Figure 3A; Table 1',
 'a reduction of activation with complexity was seen in a smaller network, mostly corresponding to the default-mode network, which was increasingly deactivated as working memory load increased ( Mazoyer et al., 2001 ; Raichle, 2015 ): medial frontal cortex, left middle cingulate gyrus, left angular gyrus (AG), and left pars orbitalis of the inferior frontal gyrus (IFGorb)',
 criterion=WB+'Habituation regressors, negative contrast. Reproduced when all four regions are found under one reading, partially reproduced when two or three are.',fmri=True)
add('fig3s1-standard-trials-network','On standard trials the positive effect of complexity is confined to a much smaller network (bilateral superior parietal cortex and precuneus, left dorsal premotor area, two cerebellar regions), and negative effects appear in more regions, including the putamen.',
 'Results, A positive effect of complexity during sequence learning and tracking, paragraph 2; Figure 3, figure supplement 1; Supplementary file 2',
 'The network of areas showing a positive complexity effect was much smaller than during habituation: it included bilateral superior parietal cortex extending into the precuneus, left dorsal premotor area, as well as two cerebellar regions (right lobule IV, left lobule VIII) ... Regions showing a negative LoT complexity effect in standard trials (reduced activation for increasing complexity) were more numerous',
 criterion=WB+'Regressors of the items of test-phase trials. Methods and Results differ on whether these are all items of the test phase or those of trials without a violation, and both are read. Supplementary file 2 gives the peaks with signs, and names the right cerebellar cluster lobule VI where the text prints IV; the table is followed. Reproduced when the four positive regions are found, the positive network has fewer voxels than in habituation, and medial frontal, middle cingulate, bilateral angular and bilateral putamen clusters are negative. Partially reproduced when the network is smaller and at least half of the regions of each sign are found.',fmri=True,dep=['fig3a-habituation-positive-network'])
add('fig4-deviant-negative-network','Responses to deviants fall with complexity in a large network that includes postcentral and supramarginal gyri, intraparietal sulcus, superior and middle temporal gyri, ventral precentral gyrus, insula, supplementary motor area, middle cingulate and cerebellum. A positive effect is found only in a small medial frontal cluster.',
 'Results, A negative effect of complexity on deviant responses; Figure 4, red; Supplementary file 3',
 'A positive linear effect of complexity was only found in a small cluster of the medial part of the superior frontal gyrus (SFG) ( Supplementary file 3 ). As predicted, a much larger network showed a negative effect (i.e. reduced activation with complexity or increased activation for less complex sequences)',
 criterion=WB+'Regressors of all deviants, detected or not. Supplementary file 3 gives the peaks. Reproduced when the negative network has more voxels than the positive one and includes all the regions named in the statement, and the only positive cluster is medial superior frontal. Partially reproduced when the negative network is the larger and at least half of its regions are found.',fmri=True)
add('fig4-detected-deviants','The negative effect of complexity remains when only correctly detected deviants are modelled, in superior and middle temporal gyri, supramarginal and postcentral gyri, insula, supplementary motor area and middle cingulate gyrus.',
 'Results, A negative effect of complexity on deviant responses; Figure 4, yellow; Supplementary file 3',
 'the negative effect network was a subpart of the network identified in the previous model, and concerned bilateral STG, MTG, SMG/postcentral gyrus, insula, SMA, and middle cingulate gyrus',
 criterion=WB+'As fig4-deviant-negative-network, with the alternative first-level model that keeps correctly detected deviants only (Methods, General linear model). Reproduced when these regions are found and most of the voxels of the map lie inside that of the model with all deviants. Partially reproduced when at least half of the regions are found.',fmri=True,dep=['fig4-deviant-negative-network'])
def roi(l): return l
T9='linear mixed-effect model, participant as random factor'
R9=FP+('Cross-validated individual ROIs (Methods, Cross-validated ROI plots and analyses): nine spheres of 20 mm diameter at the listed coordinates; in each participant the 20% most active voxels for the complexity contrast in habituation on half of the blocks (sequences starting with A), values extracted from the other half (starting with B), then reversed and averaged. '
 'Values per participant and sequence enter a mixed model with a random intercept and complexity as fixed effect, Bonferroni corrected for nine ROIs. ')
h=[('SMA','0.10','5.37',.0003),('L-STG','0.06','4.75',.001),('L-CER6','0.04','4.73',.002),('R-IPS','0.07','4.08',.005),('L-preCG','0.07','3.98',.007),('R-preCG','0.08','3.8',.01),('R-STG','0.03','3.35',.03),('R-CER8','0.03','3.32',.03),('L-IPS','0.03','3.25',.04)]
RS='Results, ROI analyses of the profile of the complexity effect, '
add('fig3a-roi-habituation-linear','In all nine regions of interest activation during habituation increases linearly with complexity.',RS+'paragraph 2; Figure 3A, left panels',
 'A significant effect was found in all ROIs (after Bonferroni correction for nine ROIs), although with variable effect size: SMA: β estimate = 0.10, t(21) = 5.37, p.corr <0.0003',
 [S(p,'<',about=n,test=T9,stat=f'beta = {b}, t(21) = {t}',cor='Bonferroni, 9 ROIs',n=FN) for n,b,t,p in h],
 criterion=R9+'The t-values here have 21 degrees of freedom and those of the deviant analyses 197, so whether this model had a random slope for complexity is open. The readings are (a) random intercept only, as the Methods describe; (b) random intercept and slope. Reproduced when all nine slopes are positive at corrected p < 0.05 under one reading, partially reproduced when at least five are.',fmri=True)
add('fig3a-roi-habituation-quadratic','Adding a quadratic term is significant, with a negative sign, in seven of the nine regions, so that activation saturates or falls for the most complex sequence. It is not significant in R-preCG and R-STG.',RS+'paragraph 2; Figure 3A, dashed lines',
 'The addition of a quadratic term was significant for seven ROIs (SMA, L-CER6, L-IPS, L-preCG, L-STG, R-CER8, and R-IPS), but did not reached significance in R-preCG nor in R-STG. This effect was always negative',
 criterion=R9+'A quadratic complexity term is added. The paper does not say whether these p-values are Bonferroni corrected, and both are read. Reproduced when the seven named ROIs have a significant negative term and the other two do not, under one reading. Partially reproduced when at least four of the seven do.',fmri=True,dep=['fig3a-roi-habituation-linear'])
d9=[('R-STG','-0.46','-8.01',.0001),('L-IPS','-0.44','-6.35',.0001),('R-CER8','-0.23','-5.09',.0001),('L-STG','-0.45','-4.61',.0001),('L-CER6','-0.23','-4.57',.0001),('R-preCG','-0.37','-3.92',.002),('R-IPS','-0.49','-3.85',.002),('SMA','-0.33','-3.57',.004),('L-preCG','-0.27','-2.9',.04)]
add('fig3a-roi-deviant-linear','In all nine regions the response to deviants falls linearly with complexity, the opposite of the effect during habituation.',RS+'paragraph 4; Figure 3A, right panels',
 'All ROIs indeed showed a significant negative effect of LoT complexity: R-STG: β =–0.46, t(197) = –8.01, p.corr <0.0001',
 [S(p,'<',about=n,test=T9,stat=f'beta = {b}, t(197) = {t}',cor='Bonferroni, 9 ROIs',n=FN+', 10 sequences') for n,b,t,p in d9],
 criterion=R9+'The voxels are those selected on the habituation contrast, and the values are the deviant betas. Reproduced when all nine slopes are negative at corrected p < 0.05, partially reproduced when at least five are.',fmri=True)
add('roi-deviant-quadratic','For deviants the quadratic term improves the model, after correction, in L-STG only.',RS+'paragraph 4',
 'unlike during habituation, the addition of a quadratic term did not improve the regression except in a single area, L-STG: β =0.05, t(196) = 3.9, p.corr <0.002',
 [S(.002,'<',about='L-STG',test=T9,stat='beta = 0.05, t(196) = 3.9',cor='Bonferroni, 9 ROIs',n=FN+', 10 sequences'),S(.009,'<',about='R-CER8, not significant after correction',test=T9,stat='beta = 0.02, t(196) = 2.68'),S(.02,'<',about='R-STG, not significant after correction',test=T9,stat='beta = 0.02, t(196) = 2.42'),S(.03,'<',about='L-IPS, not significant after correction',test=T9,stat='beta = 0.02, t(196) = 2.3')],
 criterion=R9+'As fig3a-roi-deviant-linear, with a quadratic term. Reproduced when the term has corrected p < 0.05 in L-STG and in no other ROI. Partially reproduced when it does in L-STG and in one or two others.',fmri=True,dep=['fig3a-roi-deviant-linear'])
c4=[('R-STG','-0.48','-7.64',.0001),('L-IPS','-0.34','-4.54',.0001),('L-STG','-0.42','-4.12',.0006),('R-CER8','-0.15','-3.17',.02)]
add('roi-detected-deviants','With correctly detected deviants only, the negative linear effect of complexity is significant in four of the nine regions (R-STG, L-IPS, L-STG and R-CER8).',RS+'paragraph 5',
 'The linear LoT complexity was now only significant in four of the nine ROIs: R-STG: β =–0.48, t(197) = –7.64, p.corr <0.0001; L-IPS: β =–0.34, t(197) = –4.54, p.corr <0.0001; L-STG: β =–0.42, t(197) = –4.12, p.corr <0.0006; R-CER8: β =–0.15, t(197) = –3.17, p.corr <0.02.',
 [S(p,'<',about=n,test=T9,stat=f'beta = {b}, t(197) = {t}',cor='Bonferroni, 9 ROIs',n=FN+', 10 sequences') for n,b,t,p in c4],
 criterion=R9+'As fig3a-roi-deviant-linear, with betas of the model that keeps detected deviants only. Reproduced when these four ROIs, and only these, have a negative slope at corrected p < 0.05. Partially reproduced when at least two of the four do.',fmri=True,dep=['fig3a-roi-deviant-linear'])
add('fig3b-time-course','After a brief initial response, within 5 to 10 s, activation drops to a very low level for the four simplest sequences, while for the others it increases with complexity, with a middle level for the most complex. The profile is then sustained during habituation and, with reduced amplitude, during test blocks.',RS+'paragraph 3; Figure 3B; Figure 3, figure supplement 2',
 '5–10 s following the first block onset, however, activation quickly dropped to a similar and very low activation, or even a deactivation below the rest level, selectively for the four lowest-complexity sequences ... For other sequences, the BOLD effect increased in proportion to complexity, yet with a midlevel amplitude for the most complex sequence reflecting the saturation and the quadratic effect noted earlier.',
 criterion=R9.split('Values per')[0]+'Time courses extracted from -6 to 32 s around the first trial of each block, recomposed over the 28-trial mini-session, interpolated with cubic splines and baselined on the 6 s before the first trial (Methods). The paper reports no test. The windows are open. The readings of the established profile are (a) from 10 s after the first block onset to the end of the first habituation block; (b) from 10 s to the end of the second habituation block. Reproduced when, in most of the nine ROIs and under one reading, the four simplest sequences have a lower mean than each of Pairs&Alt.1, Shrinking, Pairs&Alt.2, ThreeTwo and CenterMirror, Complex is below the highest of these, and the regression slope on complexity is positive in both habituation and test blocks and smaller in the latter. Partially reproduced when two of the three parts hold.',fmri=True)
add('fig3b-ips-chunk-number','Among the four simplest sequences, left and right intraparietal sulcus activation increases with the number of items in a chunk (1 in Alternate, 2 in Pairs, 4 in Quadruplets), unlike in the other regions.',RS+'paragraph 3; Figure 3B',
 'while most areas showed the same, low activation to the first four, simplest sequences, the left and right IPS showed an increasing activation as a function of the number of items in a chunk (ABABAB…=1; AABBAA…=2; AAAABBBB…=4)',
 criterion='Cross-validated ROI values and time courses of L-IPS and R-IPS, as in fig3b-time-course. The paper reports no test. The measure is read as (a) the habituation ROI values of fig3a-roi-habituation-linear, (b) the mean time course over the habituation blocks. A mixed model with a random intercept per participant and chunk size (1, 2, 4) as predictor follows the paper\'s form of ROI test. Reproduced when, under one reading, the group means are ordered Alternate, Pairs, Quadruplets with a positive slope at p < 0.05 in both IPS ROIs. Partially reproduced when this holds in one. The same slopes in the other seven ROIs are reported.',fmri=True,dep=['fig3b-time-course'])
OV='Results, Overlap with the brain networks for language and mathematics, '
add('fig5a-overlap-math','At the group level the complexity network overlaps largely with the network for mental calculation (SMA, bilateral precentral cortex, bilateral anterior intraparietal sulcus, bilateral cerebellar lobule VI), and less with the language network.',OV+'paragraph 2; Figure 5A',
 'large amount of overlap was found between the mathematics network (whole-brain mental computation > sentences processing contrast, in a second-level ANOVA of the localizer experiment) and the LoT complexity network (see Figure 5A ): SMA, bilateral precentral cortex, bilateral anterior IPS, and bilateral cerebellum (lobules VI). Some overlap was also present, to a lower extent, with the language network',
 criterion=WB+'The localizer contrasts are mental computation above sentence processing, and auditory and visual sentences above auditory and visual control stimuli, with the same thresholds. The size of the overlap is not quantified. It is read as the number of voxels of the habituation complexity map shared with each network. Reproduced when the mathematics overlap includes the regions named and has more voxels than the language overlap. Partially reproduced when it is larger but a region is missing.',fmri=True,dep=['fig3a-habituation-positive-network'])
R14=FP+('Individual ROIs: the 20% most active voxels, per participant, within each literature mask for the localizer contrast (Methods, Cross-validated ROI plots and analyses, last paragraph). Mean contrast estimates per sequence enter a mixed model with a random intercept per participant and complexity as fixed effect, Bonferroni corrected for 14 ROIs. The masks come from Pallier et al. (2011) and Amalric and Dehaene (2016), and the paper gives no place to download them. ')
add('fig5b-language-rois','Among seven language regions, complexity increases activation during habituation only in left IFGoper. Responses to deviants fall with complexity in left IFGoper and left pSTS only.',OV+'paragraph 3; Figure 5B, right',
 'In the language network, a significant positive effect of LoT complexity during the habituation phase was only found in left IFGoper: β =0.03, t(197) = 4.25, p.corr <0.0005 ( Figure 5B ). ... As concerns deviants, a significant negative effect of LoT complexity was found in left IFGoper: β =–0.23, t(197) = –3.04, p.corr <0.04; and in left posterior superior temporal sulcus (pSTS): β =–0.24, t(197) = –3.27, p.corr <0.02.',
 [S(.0005,'<',about='habituation, left IFGoper',test=T9,stat='beta = 0.03, t(197) = 4.25',cor='Bonferroni, 14 ROIs',n=FN+', 10 sequences'),S(.04,'<',about='deviants, left IFGoper',test=T9,stat='beta = -0.23, t(197) = -3.04',cor='Bonferroni, 14 ROIs',n=FN+', 10 sequences'),S(.02,'<',about='deviants, left pSTS',test=T9,stat='beta = -0.24, t(197) = -3.27',cor='Bonferroni, 14 ROIs',n=FN+', 10 sequences')],
 criterion=R14+'Localizer contrast "Listening & reading sentences > Rotated speech & false font script". Reproduced when, at corrected p < 0.05, IFGoper is the only one of the seven ROIs with a positive habituation effect, and IFGoper and pSTS are the only ones with a negative deviant effect. Partially reproduced when the habituation part holds and the deviant part does not.',fmri=True)
m=[('SMA','5.6','0.05',.0001),('left preCG/IFG','5.03','0.05',.0001),('right IPS','4.69','0.05',.0001),('right preCG/IFG','4.56','0.05',.0002),('right SFG','4','0.04',.002),('left IPS','3.78','0.04',.003),('left SFG','3.15','0.02',.03)]
MC='Localizer contrast "Mental calculation visual & auditory > Sentence listening & reading". '
add('fig5b-math-rois-habituation','All seven regions of the mathematics network show a positive effect of complexity during habituation.',OV+'paragraph 4; Figure 5B, left',
 'On the contrary, in the mathematics-related network, all areas showed a positive LoT complexity effect in habituation ( Figure 5B ): SMA: β =0.05, t(197) = 5.6, p.corr <0.0001',
 [S(p,'<',about=n,test=T9,stat=f'beta = {b}, t(197) = {t}',cor='Bonferroni, 14 ROIs',n=FN+', 10 sequences') for n,t,b,p in m],
 criterion=R14+MC+'Reproduced when all seven slopes are positive at corrected p < 0.05, partially reproduced when at least four are.',fmri=True)
add('fig5b-math-rois-quadratic','In the mathematics network the quadratic term during habituation is significant and negative in SMA and in right and left preCG/IFG.',OV+'paragraph 4',
 'The quadratic term in the second model was also significant for three of them: SMA: β =–0.01, t(196) = –4.11, p.corr <0.0009; right preCG/IFG: β =0, t(196) = –3.21, p.corr <0.03 and left preCG/IFG: β =0, t(196) = –3.1, p.corr <0.04.',
 [S(.0009,'<',about='SMA',test=T9,stat='beta = -0.01, t(196) = -4.11',cor='Bonferroni, 14 ROIs'),S(.03,'<',about='right preCG/IFG',test=T9,stat='beta = 0, t(196) = -3.21',cor='Bonferroni, 14 ROIs'),S(.04,'<',about='left preCG/IFG',test=T9,stat='beta = 0, t(196) = -3.1',cor='Bonferroni, 14 ROIs')],
 criterion=R14+MC+'A quadratic term is added. Reproduced when these three ROIs, and no other of the seven, have a negative quadratic term at corrected p < 0.05. Partially reproduced when at least one of the three does.',fmri=True,dep=['fig5b-math-rois-habituation'])
dm=[('left IPS','-0.42','-4.44',.0003),('left preCG/IFG','-0.48','-4.31',.0004),('right IPS','-0.41','-4',.002),('SMA','-0.29','-2.97',.05)]
add('fig5b-math-rois-deviants','In the mathematics network the response to deviants falls with complexity in four regions (left and right IPS, left preCG/IFG and SMA).',OV+'paragraph 4; Figure 5B, left',
 'A negative complexity effect for deviant trials reached significance in four areas: left IPS: β =–0.42, t(197) = –4.44, p.corr <0.0003; left preCG/IFG: β =–0.48, t(197) = –4.31, p.corr <0.0004; right IPS: β =–0.41, t(197) = –4, p.corr <0.002, and SMA: β =–0.29, t(197) = –2.97, p.corr <0.05.',
 [S(p,'<',about=n,test=T9,stat=f'beta = {b}, t(197) = {t}',cor='Bonferroni, 14 ROIs',n=FN+', 10 sequences') for n,b,t,p in dm],
 criterion=R14+MC+'Deviant betas. Reproduced when these four ROIs, and no other of the seven, have a negative slope at corrected p < 0.05. Partially reproduced when at least two of the four do.',fmri=True)

HEAD='''Claims for Planton, Al Roumi, Wang and Dehaene (2023), "Brain-imaging evidence for compression of
binary sound sequences in human memory", eLife, doi:10.7554/elife.84376.
Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
protocol as stated in docs/protocol.md. No data were looked at.

TEXT READ. The full text as served by PubMed Central (PMC10619979, the version of record), with its
Methods, legends and Supplementary files 1 to 3 (LoT expressions; fMRI peaks on standard and on
deviant trials). There was no PDF. The text lacks the figures, so Figures 1, 2, 6, 7 and 8 and
Figure 6, figure supplements 1 and 3, were viewed on the publisher's image server. The LoT
complexity values and deviant positions are printed only in Figure 1A.

CODE READ. The text links no code. The author Fosca Al Roumi's repository, "MEG analyses scripts for
Compression of binary sound sequences in human memory" (https://github.com/Fosca/Binary_Sequences,
commit 9528a5a749f707861aff91eedc3fe9f05c806ca3), was found by a web search and is used as the
paper's code. It holds the MEG epoching, regression, cluster, decoding and figure scripts. It does
not hold the preprocessing scripts, their settings (resampling, filters, ICA), the contrast of
deviants with matched standards (figure supplement 1), the sensor analysis of Figure 7C, or anything
for fMRI or behaviour. Below, "code" means this repository.

DATA THE PAPER USED. Two experiments on separate groups.
MEG (ds004483, "ABSeqMEG"): 19 participants, 306-channel Elekta Neuromag at 1000 Hz, 14 runs, one
  per sequence and version (starting with A or with B). A run has 46 trials of 16 tones (50 ms,
  onsets 250 ms apart, 500 ms between trials): 10 habituation trials, then 36 test trials, 2/3 of
  them with one deviant tone. Passive listening. A T1 image per participant.
  The code lists 12 runs for sub-03 (13 and 14 unreadable) and 13 for sub-07 (05 skipped).
fMRI (ds004482, "ABSeqfMRI"): 23 other participants, 22 in the imaging analyses, 10 sequences, 20
  mini-sessions of 10 habituation and 18 test trials (1/3 with a deviant), button press to deviants,
  and a localizer for language and mathematics. Claims resting on it are `data: elsewhere`.
Sequence (complexity; deviant positions), from Figure 1A:
  Repeat AAAAAAAAAAAAAAAA (4; 9 12 13 15), Alternate ABABABABABABABAB (6; 9 12 14 15),
  Pairs AABBAABBAABBAABB (6; 10 11 14 15), Quadruplets AAAABBBBAAAABBBB (6; 9 12 13 15),
  Pairs&Alt.1 AABBABABAABBABAB (12; 10 11 14 15), Shrinking AAAABBBBAABBABAB (15; 10 11 14 15),
  Complex ABAAABBBBABBAAAB (28; 9 12 14 15); in fMRI only: Pairs&Alt.2 ABAABBABABAABBAB (16;
  10 12 13 15), ThreeTwo AAABBABBAAABBABB (18; 9 11 13 15), CenterMirror AAAABBABABAABBBB (21;
  9 12 13 15). The code has the same seven MEG values and positions.

MEG METHOD SHARED BY THE CRITERIA (Methods unless "code" is said)
M1 Cleaning: Maxwell filter with bad channels interpolated and head position realigned to the
   average; the bad channels of each run are listed in the code (config.py). ICA fitted on the last
   four runs, at most one cardiac and two ocular components removed from all runs. Resampled to
   250 Hz.
   OPEN: no software filter is mentioned beyond the 0.1 Hz hardware high-pass, and the code's
   settings are missing. Read as none beyond the resampling's own low-pass.
   OPEN: ICA components were confirmed by eye. Read as the automatic choice, highest correlation with
   EOG and ECG, within those maxima.
M2 Epochs: one per sound, -50 to 600 ms (code), baseline -50 to 0 ms.
M3 Autoreject: a cross-validated peak-to-peak threshold per channel type; epochs above it dropped
   (code: the "global" autoreject only). The Methods also speak of repair, which the code has
   switched off; autoreject with repair is a variant. The paper lost 4.6% of epochs on average.
M4 All sensors projected on the 102 magnetometers with epochs.as_type('mag', mode='accurate').
M5 Global field power: root mean square over magnetometers of the evoked response of each sequence
   and trial type (habituation, standard, deviant), all 16 positions (code). The code takes the root of
   the sum, which differs by a constant and changes no correlation.
M6 Regression: per participant, ordinary least squares at each magnetometer and time point on single
   epochs, regressors z-scored within participant plus an intercept, four folds stratified by
   sequence and position, unshuffled, coefficients averaged over folds (code). The first sound of a
   sequence is left out for habituation and standard (code).
M7 Spatiotemporal test: mne permutation_cluster_1samp_test over participants with the magnetometer
   adjacency, 0 to 350 ms (habituation, standard) or 0 to 600 ms (deviant); two-tailed, cluster-
   forming threshold at p < 0.05, 5000 permutations, cluster p < 0.05 (code).
M8 Decoder: epochs of M3 smoothed with a 100 ms window (25 samples, labelled by its centre in the
   code). Deviants against standards of the test phase from trials without a deviant (Methods and
   Results; the code selects any non-deviant sound at the position, a variant), at the four deviant
   positions of each sequence, equal in number per position (code). A linear support vector machine,
   C = 1, after z-scoring each channel (code), on the magnetometers of M4, one per time point, tested
   at all others. Two folds: one run of each sequence, picked at random, to train and the other to
   test, then swapped; when a sequence has one run only, its trials are split in half (code).
   OPEN: the random pick has no seed. A fixed seed is a standard choice, and a second is shown.
The seeds of the permutation tests are also unstated. The text's p-values and some window edges
differ slightly from those printed in figure supplement 3, as repeated permutations would give.

FMRI METHOD SHARED BY THE CRITERIA (Methods)
F1 SPM12: TOPUP unwarping, slice timing, realignment, coregistration, MNI normalisation, 5 mm
   smoothing; one participant excluded for motion; 6 motion and 12 aCompCor regressors, and outlier
   regressors for framewise displacement above 0.5 mm; high-pass at 0.01 Hz.
F2 First-level model: each tone an event, canonical response; for each of the 20 mini-sessions one
   regressor for habituation items, one for test items and one for deviants. Button presses are not
   modelled. An alternative model keeps correctly detected deviants only.
   Search sphere centres: SMA -1 5 65; R-preCG 46 2 44; L-preCG -47 0 45; R-IPS 36 -46 56; L-IPS -31
   -42 44; R-STG 48 -32 3; L-STG -68 -23 5; L-CER6 -29 -56 -28; R-CER8 22 -68 -51. The Methods
   call R-CER8 "lobule VI"; its name and the Results say lobule VIII, and the coordinates decide.

LEFT OUT. Figure 7C (contribution of each sensor to decoding, near 165 ms) has no sentence stating a
finding. "Partially reproduced" grades are the registry's, as the paper sets none. Cluster edges have
no uncertainty in the paper and a cluster test does not establish them, so they are named in the
criteria and are not `expected` values. Tolerances are 10% unless the criterion says otherwise.'''
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
D.ignore_aliases=lambda *a:True
doc={'schema_version':2,'paper':'doi:10.7554/elife.84376','claims':C}
out='\n'.join(('# '+l).rstrip() for l in HEAD.split('\n'))+'\n'+yaml.dump(doc,Dumper=D,sort_keys=False,allow_unicode=True,width=98)
assert '\u2014' not in out.replace('Figure 6—figure supplement 1','')
import re; print('rather:',len(re.findall(r'\brather\b',out)))
open('claims/roumi-2023.yaml','w').write(out)
ids=[c['id'] for c in C]; assert len(set(ids))==len(ids); assert all(x in ids for c in C for x in c.get('depends_on',[]))
print(len(C),sum('quote' in c for c in C),sum('statistics' in c for c in C),sum('criterion' in c for c in C),sum('expected' in c for c in C),sum(c.get('data')=='elsewhere' for c in C),sum(c.get('data')=='with_inputs' for c in C))
PYEOF
python $TMPDIR/gen.py && python tools/claims_check.py claims/roumi-2023.yaml paper/10.7554-elife.84376.txt; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ['TMPDIR']+'/gen.py'; s=open(p).read()
s=s.replace("    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)\n","    pass\n")
s=s.replace("Claims for Planton, Al Roumi, Wang and Dehaene (2023)","Claims for Al Roumi, Planton, Wang and Dehaene (2023)").replace("Discussion, paragraph 11; Figure 8A","Discussion, paragraph 10; Figure 8A").replace("Discussion, paragraph on statistical learning (paragraph 5)","Discussion, paragraph 5")
open(p,'w').write(s)
E
python $TMPDIR/gen.py && python tools/claims_check.py claims/roumi-2023.yaml paper/10.7554-elife.84376.txt; grep -c '—' claims/roumi-2023.yaml; grep -n '—' claims/roumi-2023.yaml; sed -n 1,20p claims/roumi-2023.yaml; sed -n 108,215p claims/roumi-2023.yaml; git status --short scripts; git check-ignore -v scripts; ls -la scripts | head -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/ These results are reported in Figure 6—figure supplement 1 \.//' $TMPDIR/gen.py && python $TMPDIR/gen.py && python tools/claims_check.py claims/roumi-2023.yaml paper/10.7554-elife.84376.txt; grep -c '—' claims/roumi-2023.yaml; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/roumi-2023.yaml`. The quote checker reports 0 problems.

## What I read
- **Text:** the PubMed Central full text (PMC10619979) with Methods and legends, and supplementary files 1 to 3. There was no PDF.
- **Figures:** the text has none, so I viewed seven on eLife's image server: Figures 1, 2, 6, 7 and 8, and supplements 1 and 3 of Figure 6. Figure 1A is the only place in the paper that prints the complexity values and deviant positions.
- **Code:** the text links no code. A web search found first author Al Roumi's repository, titled as this paper's MEG scripts ([Fosca/Binary_Sequences](https://github.com/Fosca/Binary_Sequences), commit 9528a5a). I used it as the paper's code and say so in the opening comment. **The second reader should confirm that choice**, because many MEG details rest on it.

## Claims

| | Count |
|---|---|
| Claims | 53 |
| With a quote | 53 |
| With statistics | 26 |
| With expected values | 10 |
| With a criterion | 53 |

- **MEG:** 27 claims rest on ds004483.
- **fMRI and its behaviour:** 24 claims are marked `elsewhere`, in ds004482.
- **Bracketing task:** 2 claims are `with_inputs`, because they pool participants from both experiments.

"Partially reproduced" grades are mine; the paper sets none. Cluster time windows are matched by overlap and are not expected values.

## Details left open, with the readings named

**MEG**
- **Software filter:** none beyond resampling.
- **ICA components confirmed by eye:** the automatic choice.
- **Random choice of decoder runs:** a fixed seed, with a second one shown.
- **Deviant minus standard contrast:** all matched standards or equal numbers; regression on evoked differences or on single epochs.
- **Whole-sequence epochs (Figure 8A):** cleaned or not; time windows labelled by start or centre.
- **Measures the paper describes but never defines:** two readings each for sensor overlap, source threshold, peak latency, decoder delay and habituation projection. The later decoding onset in Figure 7A also has two.

**fMRI and behaviour**
- **False alarms:** the denominator and the unit.
- **Surprise model:** its memory length, and which transition probabilities the bracketing analysis uses.
- **Model comparison (AIC):** the fitting method.
- **Regions of interest:** random slope or not (degrees of freedom differ between analyses), and whether the quadratic tests are corrected.
- **Whole-brain maps:** the atlas, and which items count as standard.
- **Time courses:** the time windows.

## Missing from the paper or code
- MEG preprocessing settings, and any code for fMRI, behaviour, the deviant minus standard contrast or Figure 7C.
- Where the bracketing responses are deposited, and where to get the language and mathematics masks.
- Formulas for the rival complexity metrics, which the paper leaves to Planton et al. 2021.
- Minus signs in Table 1 of the text version.

I noted apparent slips in the paper inside the relevant claims, such as a repeated AIC of 610.8 and Pairs&Alt.1 position 12 printed for 11. Figure 7C has no claim, because no sentence states a finding for it.

## End of run

41 turns, 6 minutes, $3.27 at API prices, result: success.
