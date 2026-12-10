# jones-2026 · claims · run 48154712529

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper claims tools; wc -c paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper claims tools; wc -c paper/*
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

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-026-02232-0.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-026-02232-0.txt",
 "offset": 107,
 "limit": 90
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-026-02232-0.txt",
 "offset": 196,
 "limit": 224
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -il "supplementary table.*not\|not.*supplementary table\|supplement.*missing\|missing.*supplement" claims/*.yaml | head; ls paper/; cat tools/claims_check.py | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -i -n -B2 -A3 "supplementary table" claims/allen-2026.yaml claims/doherty-2025.yaml | head -60; head -60 claims/allen-2026.yaml
```

```
claims/allen-2026.yaml-7-# Text read: the version of record (Communications Biology PDF, uploaded by Ben Dichter), its
claims/allen-2026.yaml-8-# extracted text with the main text, Methods, figure legends and the one supplement PDF
claims/allen-2026.yaml:9:# (Supplementary Figures 1 to 5 and Supplementary Tables 1 to 5). Figure pages 3, 7, 8, 9 and 10
claims/allen-2026.yaml-10-# of the PDF were opened only to read the significance letters of Figures 1B to 1F, 2D and 2H and
claims/allen-2026.yaml-11-# the axes of Figure 3C and 3D. The supplementary data files the Methods name ("Supplementary
claims/allen-2026.yaml-12-# data: DET Results" and "GSEA results") are not under paper/; only the claim
--
claims/allen-2026.yaml-32-# - Routine metabolic rate (closed respirometry, umol O2 per g fresh mass per h; n = 8 to 12 per
claims/allen-2026.yaml-33-#   group, 29 in all by the ANOVA df) and ammonia excretion rate (separate squid; 30 and 60 min
claims/allen-2026.yaml:34:#   water samples; n = 5 to 9, 21 in all), Fig. 1B and 1C, Supplementary Table 1.
claims/allen-2026.yaml-35-# - Blood pH and total CO2, from which PCO2 and [HCO3-] are derived (Eqs. 1 and 2; n = 7, 6 and 9
claims/allen-2026.yaml:36:#   in Supplementary Table 2, while the Fig. 1 legend says 7 to 9), Fig. 1D to 1F.
claims/allen-2026.yaml-37-# - 3-D tracking (X, Y, Z every 0.1 s) of a 10 min exploration of a 60 x 20 x 22 cm arena (control
claims/allen-2026.yaml-38-#   15, acute 8, chronic 11 squid by Fig. 2A, Supplementary Fig. 2 and the ANOVA df; the Fig. 2B
claims/allen-2026.yaml-39-#   legend and Supplementary Fig. 1 give 9 acute squid), with mantle length, Fig. 2C to 2F.
--
claims/allen-2026.yaml-46-#   fusion frequency (Fig. 3D, n = 3 to 6 per group).
claims/allen-2026.yaml-47-# - Optic lobe RNA-seq (control 4, acute 5, chronic 3), Fig. 4 and Supplementary Fig. 5.
claims/allen-2026.yaml:48:# - Seawater chemistry, weekly, per condition (Supplementary Table 5); body mass and mantle length.
claims/allen-2026.y
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/emilyasterjones/AeryJones_2025 && cd AeryJones_2025 && git log -1 --format='%H %cd' && find . -type f -not -path './.git/*' | head -100
```

```
dfbbde116929d420523421d7bfe5d441eb91568a Wed Jun 11 16:34:11 2025 -0400
./Yggdrasil/statistics.py
./Yggdrasil/Task/task.py
./Yggdrasil/Electrodes/electrodes.py
./Yggdrasil/Capture/Arduino/linear_track/linear_track_pinout.txt
./Yggdrasil/Capture/Arduino/linear_track/lineartrack_calibrate/lineartrack_calibrate.ino
./Yggdrasil/Capture/Arduino/linear_track/linear_track.ino
./Yggdrasil/Capture/Arduino/double_Y/doubleY_pseudocode.txt
./Yggdrasil/Capture/Arduino/double_Y/double_Y_pinout.txt
./Yggdrasil/Capture/Arduino/double_Y/doubleY_reversal/doubleY_reversal.ino
./Yggdrasil/Capture/Arduino/double_Y/doubleY_cued/doubleY_cued.ino
./Yggdrasil/Capture/Arduino/double_Y/doubleY_probe/doubleY_probe.ino
./Yggdrasil/Capture/Arduino/double_Y/doubleY_training/doubleY_training.ino
./Yggdrasil/Capture/Arduino/double_Y/doubleY_calibrate/doubleY_calibrate.ino
./Yggdrasil/Capture/protocol.md
./Yggdrasil/Capture/Camera/camera_settings
./Yggdrasil/Capture/Camera/capture_video_FLIR.py
./Yggdrasil/NWB/nwb.py
./Yggdrasil/Position/position.py
./Yggdrasil/Position/DLC/DEEPLABCUT.yaml
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/AeryJones_2025 && find . -type f -not -path './.git/*' -not -path '*/DLC_models/*' | xargs wc -l | sort -n | tail -50; cat README* 2>/dev/null | head -50
```

```
1 ./Yggdrasil/Capture/Camera/camera_settings
      5 ./Yggdrasil/Capture/Arduino/double_Y/doubleY_pseudocode.txt
     20 ./Yggdrasil/Capture/Arduino/double_Y/double_Y_pinout.txt
     20 ./Yggdrasil/Capture/Arduino/linear_track/linear_track_pinout.txt
     22 ./README.md
     27 ./Yggdrasil/Position/DLC/DEEPLABCUT.yaml
     31 ./setup.py
     43 ./Yggdrasil/Position/DLC/dlc_analyze_videos.py
     48 ./Yggdrasil/Capture/Arduino/double_Y/doubleY_calibrate/doubleY_calibrate.ino
     48 ./Yggdrasil/Capture/Arduino/linear_track/lineartrack_calibrate/lineartrack_calibrate.ino
     49 ./Yggdrasil/Position/DLC/train_dlc_recipe.py
     68 ./Yggdrasil/utilities.py
     81 ./Yggdrasil/Capture/Arduino/linear_track/linear_track.ino
     90 ./Yggdrasil/Capture/protocol.md
     95 ./Yggdrasil/statistics.py
    135 ./.gitignore
    155 ./Yggdrasil/Capture/Arduino/double_Y/doubleY_training/doubleY_training.ino
    172 ./Yggdrasil/Capture/Arduino/double_Y/doubleY_reversal/doubleY_reversal.ino
    176 ./Yggdrasil/Capture/Arduino/double_Y/doubleY_probe/doubleY_probe.ino
    187 ./Yggdrasil/Capture/Arduino/double_Y/doubleY_cued/doubleY_cued.ino
[... 45 more lines not kept]
```

**Agent**

Paper read: main text, Methods, Extended Data legends present; Supplementary Tables 1 to 3 are only captions. Now reading the linked code (AeryJones_2025 at dfbbde1).

**Agent calls Bash**

```bash
cd $TMPDIR/AeryJones_2025 && cat Yggdrasil/statistics.py && grep -n "def \|nonlocal\|non_local\|20\b\|> *20\|distance" Yggdrasil/Sequences/sequences.py | head -150
```

```
# -*- coding: utf-8 -*-
"""
Statistics functions for Yggdrasil
"""
import warnings
import numpy as np
import scipy.stats as stats
import seaborn as sns
import statsmodels.formula.api as smf
from statsmodels.tools.sm_exceptions import ConvergenceWarning
warnings.filterwarnings("ignore", category=ConvergenceWarning)

# %% Linear Mixed Effects Models


def calc_lmm(data, model_type='condition', log=True, categorical=False, plot=False):
    '''Given a dataframe with columns: Animal, Session_Unique, Condition, Indep_Var
    Calculate and print the likelihood ratio test of the model (vs null model):
    none: feature ~ condition + (1|animal)
    condition: feature ~ condition + (1|animal) + (1|animal:session)
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/AeryJones_2025 && sed -n 1,75p Yggdrasil/Sequences/sequences.py; sed -n 171,360p Yggdrasil/Sequences/sequences.py; sed -n 629,715p Yggdrasil/Sequences/sequences.py; sed -n 926,1085p Yggdrasil/Sequences/sequences.py; sed -n 1290,1430p Yggdrasil/Sequences/sequences.py
```

```
<persisted-output>
Output too large (32.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85707f91-cf2e-422d-8301-0345d6f67587/tool-results/b46cjilom.txt

Preview (first 2KB):
# -*- coding: utf-8 -*-
'''
Class to extract sequences from neural firing and calculate relevant variables
Use:
    (1) call init with Spikes, position, and method to generate Sequences object
    (2) call init with name to load object for further processing
'''

# standard libraries
from os.path import exists, getsize
from sys import getsizeof
import pickle
import numpy as np
import pandas as pd
import statistics as stats
from copy import deepcopy
[... 41 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85707f91-cf2e-422d-8301-0345d6f67587/tool-results/b46cjilom.txt"
}
```

```
1	# -*- coding: utf-8 -*-
2	'''
3	Class to extract sequences from neural firing and calculate relevant variables
4	Use:
5	    (1) call init with Spikes, position, and method to generate Sequences object
6	    (2) call init with name to load object for further processing
7	'''
8	
9	# standard libraries
10	from os.path import exists, getsize
11	from sys import getsizeof
12	import pickle
13	import numpy as np
14	import pandas as pd
15	import statistics as stats
16	from copy import deepcopy
17	from scipy.ndimage import gaussian_filter1d
18	from Neural_Decoding.decoders import NaiveBayesDecoder
19	import re
20	
[... 634 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/AeryJones_2025 && for nb in Figures_published_edition extract_sequences_published_edition preprocess_all_sessions_published_edition; do python3 -c "
import json,sys
nb=json.load(open('$nb.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    print(f'# ==== cell {i} [{c[\"cell_type\"]}]'); print(src)
" > $TMPDIR/$nb.py; wc -l $TMPDIR/$nb.py; done; grep -n "^# ==== cell.*markdown" -A3 $TMPDIR/Figures_published_edition.py | grep -v "^--" | grep -v "==== cell" | head -120
```

```
4980 /tmp/claude-1001/Figures_published_edition.py
694 /tmp/claude-1001/extract_sequences_published_edition.py
679 /tmp/claude-1001/preprocess_all_sessions_published_edition.py
2-Calculate and display all figures for paper
4-# imports
66-👉 Set the figure output path and path to the list of sessions and list of animals
68-# figure_path = r"C:\Users\emily\Dropbox\Giocomo Lab\WT Sequences\Figures"
123-# Figure 1 & S1
125-### Task performance over days
127-# set these values
183-### Simultaneous cells recorded per day
185-sessions = pd.read_csv('Z:/WT_Sequences/all_sessions_full.csv')
321-### Example heatmaps & rasters
323-bin_cm = 2
356-### Speed distribution over days and locations
358-n_days = 10
465-### No overrepresentation: example heatmap of summation of normalized firing rates, summation by location over days
467-bin_cm = 2
683-# Figure 2
685-### Example decode
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n 1,122p Figures_published_edition.py; sed -n 993,1040p Figures_published_edition.py
```

```
# ==== cell 0 [markdown]
Calculate and display all figures for paper
# ==== cell 1 [code]
# imports
from os.path import exists, join
from os import chdir
import numpy as np
import pandas as pd
from datetime import datetime
from copy import deepcopy
import matplotlib.pyplot as plt
import matplotlib as mpl
import re
from scipy import signal, stats
import time

from sklearn.metrics.pairwise import cosine_similarity
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/AeryJones_2025 && grep -n "^def " Yggdrasil/Sequences/plot.py; grep -n "def combine_metrics_over_sessions" -A80 Yggdrasil/Sequences/plot.py
```

```
19:def combine_metrics_over_sessions(sessions, animal_dict, seq_type, modifier=""):
94:def plot_seq_metrics_over_events(animals, metric, figure_path, filename, xlabel, xlim):
108:def plot_seq_metrics_over_events_stairs(animals, metric, figure_path, filename, xlabel, xlim):
122:def plot_seq_metrics_over_sessions(n_animals, metric, figure_path, filename, xlabel, xlim):
131:def plot_seq_metrics_over_sessions_steps(n_animals, metric, figure_path, filename, xlabel, xlim):
144:def plot_seq_metrics_over_sessions_stairs(n_animals, metric, figure_path, filename, xlabel, xlim):
156:def plot_seq_metrics_comparison_over_events(data, feature_column, condition_column, figure_path, filename, xlabel, xlim, animal_xlim=None):
217:def plot_seq_metrics_comparison_over_events2(data_original, feature_column, condition_column, figure_path, filename, xlabel, xlim):
251:def plot_compare_unpaired_metrics(metric1, metric2, data_df, figure_path, filename, xlabel, xlim, animal_xlim=None):
291:def plot_compare_paired_metrics(metric1_column, metric2_column, data_original, figure_path, filename, xlabel, xlim, animal_xlim=None):
364:def plot_seq_metrics_comparison_over_sessions(metric1_original, metric2_original, figure_path, filename, xlabel, xlim):
399:def plot_seq_metrics_by_location_over_days(feature_column, data, figure_path, filename, ylabel, ylim):
431:def plot_decoded_location_over_days(seq_filter, data, figure_path, filename, ylabel, ylim):
460:def plot_decoded_location_over_performance(seq_filter, data, figure_path, filename, ylabel, ylim):
489:def plot_seq_metrics_by_location(metric, data, figure_path, filename, ylabel, ylim):
529:def plot_decoded_location(seq_filter, data_original, thresholds, figure_path, filename, ylabel, ylim):
577:def plot_decoded_location_ratio(seq_filter, data_original, thresholds, figure_path, filename, ylabel, ylim):
623:def plot_decoded_location_comparison(seq_filter, condition_column, data_original, thresholds, figure_path, filename, ylabel, ylim):
690:def pl
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && grep -n "markdown" -A2 extract_sequences_published_edition.py | head -80; grep -n "fragment\|nonlocal_immobility\|local_immobility\|velocity_min\|shuffle" extract_sequences_published_edition.py | head -60
```

```
1:# ==== cell 0 [markdown]
2-## Extract sequences
3-Detects sequences using several methods. Assumes preprocessing through the Yggdrasil pipeline is already done.
--
106:# ==== cell 5 [markdown]
107-### Extract sequences
108-# ==== cell 6 [code]
248:            intervals = Sequence_Intervals(spikes=MEC_spikes, position=position, extraction_method='velocity_min', \
360:                              row['File']+'_MEC_local_immobility_sequences.txt'),
405:                              row['File']+'_MEC_local_immobility_intervals.txt')
410:                              row['File']+'_MEC_local_immobility_sequences.txt')
417:                              row['File']+'_MEC_nonlocal_immobility_intervals.txt')
422:                              row['File']+'_MEC_nonlocal_immobility_sequences.txt')
436:                                    row['File']+'_MEC_binned_data_shuffledspikes.txt'))
457:            #                   row['File']+'_MEC_nonlocal_immobility_sequences.txt'),
462:            #                       row['File']+'_MEC_nonlocal_immobility_NLspikesremoved_sequences.txt')
469:# classifier trained on shuffled spikes and tested on regular spikes
478:            binned_shuffled_data = Binned_Data(join(row['Base_Directory'], 'Preprocessed_Data/Sequences/Binned_Data', 
479:                                                 row['File']+'_MEC_binned_data_shuffledspikes.txt'))
484:                                                   row['File']+'_MEC_nonlocal_immobility_intervals.txt'))
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n 230,470p extract_sequences_published_edition.py
```

```
# immobility
            intervals = Sequence_Intervals(spikes=MEC_spikes, position=position, extraction_method='velocity_max', \
                                  velocity_thresh=velocity_thresh)
            intervals.name = join(row['Base_Directory'], 'Preprocessed_Data/Sequences/Intervals', row['File']+'_immobility_intervals.txt')
            intervals.save()
            
            sequences = Sequences(spikes=MEC_spikes, position=position, intervals=intervals, 
                                  binned_data=MEC_binned_data, classifier=MEC_classifier)
            sequences.name = join(row['Base_Directory'], 'Preprocessed_Data/Sequences', 
                                  row['File']+'_MEC_immobility_sequences.txt')
            sequences.save()
            sequences = Sequences(spikes=CA1_spikes, position=position, intervals=intervals, 
                                  binned_data=CA1_binned_data, classifier=CA1_classifier)
            sequences.name = join(row['Base_Directory'], 'Preprocessed_Data/Sequences', 
                                  row['File']+'_CA1_immobility_sequences.txt')
            sequences.save()
            
            # movement
            intervals = Sequence_Intervals(spikes=MEC_spikes, position=position, extraction_method='velocity_min', \
                                  velocity_thresh=velocity_thresh)
[... 222 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n 1528,1870p Figures_published_edition.py
```

```
### Cells that decode to non-local vs local positions during non-local vs local times
# ==== cell 92 [code]
# participation of L vs NL coding cells during L vs NL intervals (L + NL multi-field cells?, L always active?)

#### for non-local times
nl_perc_cells, nl_perc_spikes, l_perc_cells, l_perc_spikes, lnl_perc_cells, lnl_perc_spikes, \
    animal, session, dur = [[] for _ in range(9)]

for _, row in sessions.iterrows():
    if not row['Recording_Error'] and not row['Position_Error'] and \
        row['Task'] == 'X Maze' and int(row['Session'][-2:])<=10:
        seq = Sequences(join(row['Base_Directory'], 'Preprocessed_Data/Sequences', 
                             row['File']+'_MEC_nonlocal_immobility_sequences.txt'),
                       load_objects=True)
        animal_idx = animal_dict[row['Animal']]
        sess_idx = int(row['Session'][-2:])-1
        animal.extend([animal_idx] * len(seq.stats))
        session.extend([sess_idx] * len(seq.stats))
        dur.extend(seq.stats.Duration)

[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/AeryJones_2025 && sed -n 156,400p Yggdrasil/Sequences/plot.py
```

```
def plot_seq_metrics_comparison_over_events(data, feature_column, condition_column, figure_path, filename, xlabel, xlim, animal_xlim=None):
    metric1 = data[feature_column].loc[~data[condition_column]]
    metric2 = data[feature_column].loc[data[condition_column]]

    f, ax = plt.subplots(1, figsize=(4,4))
    # calc CDF and SEM
    sorted_data = np.sort(metric1)
    cdf = np.arange(1, len(sorted_data) + 1) / len(sorted_data)
    sem = stats.sem(metric1, nan_policy='omit')
    # plot both
    ax.plot(sorted_data, cdf, color='black')
    ax.fill_between(sorted_data, cdf - sem, cdf + sem, color='grey', alpha=0.5, rasterized=True)
    
    # repeat with metric2
    # calc CDF and SEM
    sorted_data = np.sort(metric2)
    cdf = np.arange(1, len(sorted_data) + 1) / len(sorted_data)
    sem = stats.sem(metric2, nan_policy='omit')
    # plot both
    ax.plot(sorted_data, cdf, color='#1C968B')
[... 226 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n 3540,3960p Figures_published_edition.py
```

```
### MEC-CA1 spatial coherence during non-local coding
# ==== cell 194 [code]
sessions = pd.read_csv(r'Z:/WT_Sequences/all_sessions_Xmaze_CA1.csv')
MEC_dist_from_animal, CA1_dist_from_animal, MEC_CA1_dist, MEC_decoded_pos, CA1_decoded_pos, \
    session, animal, n_mec_units, n_ca1_units = \
    [np.array([]) for _ in range(9)]

start_time = time.time()
for _, row in sessions.iterrows():
    if not row['Recording_Error'] and not row['Position_Error'] and int(row['Session'][-2:])<=20:
        # load seq objects (any seq, we're just using its objects)
        MEC_seq = Sequences(join(row['Base_Directory'], 'Preprocessed_Data/Sequences', 
                              row['File']+'_MEC_immobility_sequences.txt'),
                             load_objects=True)
        CA1_seq = Sequences(join(row['Base_Directory'], 'Preprocessed_Data/Sequences', 
                              row['File']+'_CA1_immobility_sequences.txt'),
                             load_objects=True)
        
        # exclude times when the decode is fragmented
        cr = MEC_seq.classifier.classifier_results
[... 402 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/AeryJones_2025 && grep -n "def cofire_all_pairs" -A60 Yggdrasil/Spikes/spikes.py
```

```
394:def cofire_all_pairs(mec_spikes, ca1_spikes, intervals):
395-    ''' calculate # spikes cofiring for all pairs of cells
396-    return those with significant peaks within 1-10ms of initiating spike
397-    lags: monosynaptic 5-7ms, disynaptic twice that, trisynaptic thrice that
398-    lag reference: Yeckel & Berger, 1995; Leung et al 1995 '''
399-    n_shuffles = 1000
400-    rng = np.random.default_rng()
401-    mec_sig, ca1_sig, peak_values = [[] for _ in range (3)]
402-    
403-    def p_worker(mec_unit, ca1_unit):
404-        """ helper function for parallelization. Computes co-spikes per shuffled unit."""
405-        random_idx = np.random.choice(intervals.index, len(ca1_unit))
406-        ca1_shuffled = np.random.uniform(intervals.start_time.iloc[random_idx],intervals.end_time.iloc[random_idx])
407-        #co_spikes_shuffled = np.sum((ca1_shuffled.reshape(-1,1)-mec_unit>0) & \
408-        #                          (ca1_shuffled.reshape(-1,1)-mec_unit<0.1))/len(mec_unit)
409-        # same as above, but faster and won't cause out-of-RAM errors
410-        single_ccg = ccg(mec_unit, ca1_shuffled, nbins=1, tbin=0.01)
411-        co_spikes_shuffled = single_ccg[1]
412-        return co_spikes_shuffled
413-    
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/AeryJones_2025 && grep -n "^def ccg" -A40 Yggdrasil/Spikes/spikes.py
```

```
282:def ccg(st1, st2, nbins=500, tbin=0.001, auto=False):
283-    
284-    """ calculate crosscorrelogram between two sets of spike times (st1, st2)
285-        in seconds, with bin width tbin, time lags = plus/minus nbins.
286-        Algorithm from Kilosort2, written by Marius Pachitariu
287-        and borrowed from ecephys, written by Jennifer Colonell
288-        
289-    st1 : spike times for set #1 in sec
290-    st2 : spike times for set #2 in sec
291-    nbins : ccg will be calculated for 2*nbins + 1, 
292-    tbin : bin width in seconds
293-    
294-    output:
295-        
296-    K = ccg histogram
297-    
298-    """
299-    st1 = np.sort(st1)
300-    st2 = np.sort(st2)
301-    
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n 4111,4200p Figures_published_edition.py; sed -n 4300,4520p Figures_published_edition.py
```

```
# Figure 5 part 1
# ==== cell 220 [markdown]
### Properties by location
# ==== cell 221 [code]
plot_seq_metrics_by_location('Duration', immob_data_by_seq.loc[(immob_data_by_seq.Session>=0) & (immob_data_by_seq.Session<10)], figure_path,
                             'duration_immobility_by_loc', 'Time Immobile per Bout (s)', [0,4])
plot_seq_metrics_by_location('Percent_non_local_content', immob_data_by_seq.loc[(immob_data_by_seq.Session>=0) & (immob_data_by_seq.Session<10)], figure_path,
                             'perc_nonlocal_by_loc', '% Non-Local Content', [0,60])
# ==== cell 222 [markdown]
### Decoded position vs animal position
# ==== cell 223 [code]
session_filter = (nonlocal_data_by_seq.Session>=0) & (nonlocal_data_by_seq.Session<10)
sample_rew = (nonlocal_data_by_seq.Animal_arm=='Sample') & (nonlocal_data_by_seq.Animal_at_reward)
thresholds = [10, 65, 30, 80, 20]
plot_decoded_location(sample_rew & session_filter, nonlocal_data_by_seq, thresholds, figure_path,
                      'nonlocal_sample_rew', '% Nonlocal Time at Sample Reward', [0,100])
sample = (nonlocal_data_by_seq.Animal_arm=='Sample') & (~nonlocal_data_by_seq.Animal_at_reward)
thresholds = [16.25, 55, 25, 80, 20]
plot_decoded_location(sample & session_filter, nonlocal_data_by_seq, thresholds, figure_path,
                      'nonlocal_sample', '% Nonlocal Time at Sample Arm', [0,100])
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n 4520,4700p Figures_published_edition.py; sed -n 489,735p AeryJones_2025/Yggdrasil/Sequences/plot.py
```

```
<persisted-output>
Output too large (29.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85707f91-cf2e-422d-8301-0345d6f67587/tool-results/bjcjabdz9.txt

Preview (first 2KB):
# control for immobility duration differences (mice pause for longer, and thus have more NLC, at rewarded vs unrewarded pokes)
correct_equivalent = []
immob_correct_data_by_seq = inbound_at_choice_immob_data_by_seq.loc[inbound_at_choice_immob_data_by_seq.Animal_correct_incorrect].copy()
immob_incorrect_data_by_seq = inbound_at_choice_immob_data_by_seq.loc[~inbound_at_choice_immob_data_by_seq.Animal_correct_incorrect].copy()
for a in immob_correct_data_by_seq.Animal.unique():
    start_idx = np.min(np.where(immob_correct_data_by_seq.Animal==a))
    for __, dur in immob_incorrect_data_by_seq.loc[immob_incorrect_data_by_seq.Animal==a].Duration.items():
        idx = np.abs(immob_correct_data_by_seq.loc[immob_correct_data_by_seq.Animal==a].Duration - dur).argmin()
        correct_equivalent.append(start_idx + idx)
inbound_at_choice_equivalent_immob_data_by_seq = pd.concat([immob_incorrect_data_by_seq, 
                                                    immob_correct_data_by_seq.iloc[correct_equivalent]],
                                                    ignore_index=True)
# ==== cell 253 [code]
# repeat with shuffle
immob_data_by_seq_shuffle['Animal_inbound_outbound_TF'] = immob_data_by_seq_shuffle['Animal_inbound_outbound'].replace({'Inbound': True, 'Outbound': False}).astype(bool)
immob_data_by_seq_shuffle.loc[:,'Animal_correct_incorrect'] = immob_data_by_seq_shuffle['Animal_correct_incorrect'].astype(bool)
[... 8 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85707f91-cf2e-422d-8301-0345d6f67587/tool-results/bjcjabdz9.txt"
}
```

```
1	
2	# control for immobility duration differences (mice pause for longer, and thus have more NLC, at rewarded vs unrewarded pokes)
3	correct_equivalent = []
4	immob_correct_data_by_seq = inbound_at_choice_immob_data_by_seq.loc[inbound_at_choice_immob_data_by_seq.Animal_correct_incorrect].copy()
5	immob_incorrect_data_by_seq = inbound_at_choice_immob_data_by_seq.loc[~inbound_at_choice_immob_data_by_seq.Animal_correct_incorrect].copy()
6	for a in immob_correct_data_by_seq.Animal.unique():
7	    start_idx = np.min(np.where(immob_correct_data_by_seq.Animal==a))
8	    for __, dur in immob_incorrect_data_by_seq.loc[immob_incorrect_data_by_seq.Animal==a].Duration.items():
9	        idx = np.abs(immob_correct_data_by_seq.loc[immob_correct_data_by_seq.Animal==a].Duration - dur).argmin()
10	        correct_equivalent.append(start_idx + idx)
11	inbound_at_choice_equivalent_immob_data_by_seq = pd.concat([immob_incorrect_data_by_seq, 
12	                                                    immob_correct_data_by_seq.iloc[correct_equivalent]],
13	                                                    ignore_index=True)
14	# ==== cell 253 [code]
15	# repeat with shuffle
16	immob_data_by_seq_shuffle['Animal_inbound_outbound_TF'] = immob_data_by_seq_shuffle['Animal_inbound_outbound'].replace({'Inbound': True, 'Outbound': False}).astype(bool)
17	immob_data_by_seq_shuffle.loc[:,'Animal_correct_incorrect'] = immob_data_by_seq_shuffle['Animal_correct_incorrect'].astype(bool)
18	inbound_immob_data_by_seq_shuffle = immob_data_by_seq_shuffle.copy()
19	inbound_immob_data_by_seq_shuffle = inbound_immob_data_by_seq_shuffle.loc[inbound_immob_data_by_seq_shuffle['Animal_inbound_outbound_TF']]
20	inbound_immob_data_by_seq_shuffle['At_choice_reward'] = (inbound_immob_data_by_seq_shuffle.Animal_arm=='Choice') & (inbound_immob_data_by_seq_shuffle.Animal_at_reward)
[... 409 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n 4508,4520p Figures_published_edition.py; sed -n 2583,2700p Figures_published_edition.py
```

```
# 208 (SR DY11): choice correct: 17 (7); choice incorrect: 3 (106, 125)
# ==== cell 251 [markdown]
### Task rule change
# ==== cell 252 [code]
immob_data_by_seq['Animal_inbound_outbound_TF'] = immob_data_by_seq['Animal_inbound_outbound'].replace({'Inbound': True, 'Outbound': False}).astype(bool)
immob_data_by_seq.loc[:,'Animal_correct_incorrect'] = immob_data_by_seq['Animal_correct_incorrect'].astype(bool)
inbound_immob_data_by_seq = immob_data_by_seq.copy()
inbound_immob_data_by_seq = inbound_immob_data_by_seq.loc[inbound_immob_data_by_seq['Animal_inbound_outbound_TF']]
inbound_immob_data_by_seq['At_choice_reward'] = (inbound_immob_data_by_seq.Animal_arm=='Choice') & (inbound_immob_data_by_seq.Animal_at_reward)

session_filter = (inbound_immob_data_by_seq.Session<10)
inbound_at_choice_immob_data_by_seq = inbound_immob_data_by_seq.loc[session_filter & inbound_immob_data_by_seq['At_choice_reward']]

### Decode with SWR trace
# ==== cell 134 [code]
sessions = pd.read_csv('Z:/WT_Sequences/all_sessions_Xmaze.csv')
row = sessions.iloc[156] #64
print(row['File'])
seq = Sequences(join(row['Base_Directory'], 'Preprocessed_Data/Sequences', 
                          row['File']+'_MEC_immobility_sequences.txt'),
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && grep -n "mua_thresh\s*=\|velocity_thresh\s*=" extract_sequences_published_edition.py | head; grep -n "^RIPPLE\|^THETA\|^GAMMA\|^FAST\|^[A-Z_]* = \[" AeryJones_2025/Yggdrasil/LFP/lfp.py; grep -n "Animal_arm\|def get_arm\|Delay\|AT_LOC" AeryJones_2025/Yggdrasil/Sequences/sequences.py | head -20
```

```
118:velocity_thresh = 2  # cm/s
119:mua_thresh = 2  # stds above mean
158:                                  velocity_thresh=velocity_thresh)
182:velocity_thresh = 2  # cm/s
183:mua_thresh = 2  # stds above mean
232:                                  velocity_thresh=velocity_thresh)
249:                                  velocity_thresh=velocity_thresh)
266:                                  velocity_thresh=velocity_thresh, z_thresh=mua_thresh)
283:                                  velocity_thresh=velocity_thresh, z_thresh=mua_thresh)
370:velocity_thresh = 2  # cm/s
220:THETA = [3, 11, 1] #5, 11
221:LOW_THETA = [3, 7, 1] #4-8
222:HIGH_THETA = [7, 11, 1] #8-12
223:NONLOCAL = [3, 7, 1] #2,6
224:SLOW_WAVE = [1, 4, 0.5]
226:SPINDLE = [12, 18, 1]
227:SHARP_WAVE = [0, 30, 5]
228:SLOW_GAMMA = [20, 50, 5]
229:FAST_GAMMA = [50, 110, 5]
230:RIPPLE = [125, 200, 5]
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/AeryJones_2025 && sed -n 364,470p Yggdrasil/Sequences/sequences.py
```

```
# decoded content
            # of which trajectory type
            # 1 is outbound, 0 is inbound
            #direction = np.diff(map_position_ind) > 0
            #if stats.mode(direction)==0:
            #    inbound_outbound.append('Inbound')
            #else:
            #    inbound_outbound.append('Outbound')
            #frac_outbound[i] = np.mean(direction)
            #frac_inbound[i] = 1-frac_outbound[i]
            
            # of which arms
            track_segments = tl.get_track_segments_from_graph(
                                self.classifier.classifier.environments[0].track_graph)
            arms = tl.find_nearest_segment(track_segments, np.asarray([x2, y2]).T)
            arm_mode = stats.mode(arms)
            if arm_mode==0 or arm_mode==1:
                which_arm.append('Sample')
            elif arm_mode==2:
                which_arm.append('Delay')
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/jones-2026.yaml 2>/dev/null; grep -n "jones-2026" -A3 papers/keys.yaml | head; python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41593-026-02232-0
title: Entorhinal cortex represents task-relevant remote locations independently of CA1
datasets:
- archive: dandi
  id: '001701'
  relation: primary
183:  10.1038/s41593-026-02232-0: jones-2026
184-  10.1038/s41593-026-02260-w: nakagawa-2026
185-  10.1038/s41593-026-02301-4: fujimoto-2026
186-  10.1038/s41593-026-02413-x: patel-2026
{
 "$schema": "https://json-schema.org/draft/2020-12/schema",
 "title": "Claims proposed for one target (a dataset and one of its papers)",
 "description": "Draft. To be revised after the pilot.",
 "type": "object",
 "additionalProperties": false,
 "required": [
  "schema_version",
[... 193 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[6000:])"
```

```
required": [
        "where"
       ]
      }
     }
    ]
   }
  },
  "checks": {
   "description": "Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.",
   "type": "array",
   "items": {
    "type": "object",
    "additionalProperties": false,
    "required": [
     "date",
     "kind",
     "ready"
    ],
    "properties": {
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,45p claims/patel-2026.yaml; grep -n "^- id" claims/patel-2026.yaml | wc -l; sed -n '/^- id/,$p' claims/patel-2026.yaml | sed -n 1,60p
```

```
# Claims for Patel, Kim et al. (2026), Nature Neuroscience, doi:10.1038/s41593-026-02413-x, on
# dandiset 001454.
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-21,
# protocol pilot-10 as stated in docs/protocol.md.
#
# Text read: the version of record, open access (PMC13633117, as served by Europe PMC): main
# text, figure legends, Extended Data Fig. 1 to 10 legends, Methods, and the one supplement file
# fetched (the Nature Portfolio reporting summary). Supplementary Tables 1 and 2 (membrane
# properties by housing and by rank) are not in the text; only their legends are. The claims
# that rest on them (input resistance, firing threshold) carry no numbers. The bioRxiv
# preprint (doi:10.1101/2023.11.09.566421, version 1) was read only to compare Methods; it is
# cited once below where it settles a detail. No figure image was available (no PDF of the
# article), so no claim is read from a figure.
#
# Code: the paper links no code ("All custom code used in this study is available upon
# request"). No repository was read. Every method below comes from the Methods, the legends
# or the reporting summary.
#
# Data the paper used, as it reports them. Adult C57BL/6J mice, males and females, group
# housed 3 to 4 per cage, then socially isolated for 11 to 16 days.
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n 2407,2480p Figures_published_edition.py; sed -n 1866,1890p Figures_published_edition.py; grep -n "calc_lmm\|friedman\|Wilcoxon\|wilcoxon" Figures_published_edition.py | sed -n 1,60p
```

```
### Reward coding
# ==== cell 126 [code]
# find cells whose firing rates are significantly increased at every reward location
sessions = pd.read_csv('//oak-smb-giocomo.stanford.edu/groups/giocomo/emijones/WT_Sequences/all_sessions_Xmaze.csv')
n_shuffles = 1000
n_sessions = 20
n_animals = len(animal_dict)
all_rewards = np.full((n_animals, n_sessions), np.NaN)
reward_increase = np.full((n_animals, n_sessions), np.NaN)
all_rewards_list = [[[] for _ in range(n_sessions)] for _ in range(n_animals)]
reward_increase_list = [[[] for _ in range(n_sessions)] for _ in range(n_animals)]

for _, row in sessions.iterrows():
    sess_idx = int(row['Session'][-2:])-1
    if not row['Recording_Error'] and not row['Position_Error'] and \
        row['Task'] == 'X Maze' and sess_idx<=10:
        # load spikes
        binned_data = Binned_Data(join(row['Base_Directory'], 
                                       'Preprocessed_Data/Sequences/Binned_Data', 
                                       row['File']+'_MEC_binned_data.txt'))
[... 90 more lines not kept]
```

**Agent**

I have the methods from the paper and code. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/jones-2026.yaml",
 "content": "# Claims for Aery Jones, Lee, Coulter and Giocomo (2026), Nature Neuroscience,\n# doi:10.1038/s41593-026-02232-0, \"Entorhinal cortex represents task-relevant remote locations\n# independently of CA1\", on dandiset 001701.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-08,\n# protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read: the version of record, open access (PMC13107481, JATS as served by Europe PMC):\n# main text, Fig. 1 to 5 legends, Methods, Extended Data Fig. 1 to 10 legends, Data and Code\n# availability. No PDF was available, so no figure image was read. The supplement is not in the\n# text: only the captions of Supplementary Tables 1 to 3 are. Missing are Supplementary Table 1\n# (sessions and cells per mouse), Supplementary Table 2 (all post hoc pairwise comparisons, which\n# the Fig. 3g to 3i, Fig. 5b to 5h, Extended Data Fig. 4e and 10f,g asterisks rest on) and\n# Supplementary Table 3 (all comparisons against the decoder trained on shuffled spikes). The\n# claims that rest on them (fig5dh-rewards-overrepresented, fig5-opposite-side-reward,\n# shuffle-model-controls, and the post hoc parts of fig3fg-ventral-recruitment and\n# fig5bc-location) carry no post hoc statistics and are judged from the omnibus tests and the\n# Results text. The source data files are not under paper/.\n#\n# Code read: github.com/emilyasterjones/AeryJones_2025, commit dfbbde1 (2025-06-11), the link in\n# Code availability. It holds the Yggdrasil package (position tracking and linearization,\n# spikes, LFP, the decoder wrapper Sequences/sequences.py, plotting and statistics helpers\n# Sequences/plot.py and statistics.py), the preprocessing and sequence-extraction notebooks and\n# Figures_published_edition.ipynb, which computes every figure. Where the Methods leave a\n# detail open and the code settles it, the criteria below follow the code and say\n# \"(code: <file>)\". Details the code fixes that apply to many claims:\n# - Decoder (sequences.py build_model): replay_trajectory_classification SortedSpikesClassifier,\n#   2-cm linearized position bins on the X-maze track graph, spiking_likelihood_kde with\n#   position_std 6 cm, three states (continuous RandomWalk movement_var 1, fragmented Uniform,\n#   stationary Identity), trained on 2-ms bins with speed > 2 cm/s, decoded over the whole\n#   session; the decoded bin is the argmax of the acausal posterior summed over states.\n# - Distance between decoded and actual position: along the track graph\n#   (trajectory_analysis_tools get_ahead_behind_distance, absolute value), so the 15-cm\n#   linearization buffer is not counted (Methods, Position tracking). Nonlocal is distance > 20\n#   cm (LOCAL_REMOTE_THRESH = 20).\n# - Immobility bouts: speed < 2 cm/s, neighbouring bouts joined when < 1 s and < 2 cm apart\n#   (Methods; code get_concat_velocity_intervals).\n# - Local and nonlocal periods (extract_sequences notebook, cell \"local vs nonlocal all\n#   cohorts\"): immobile 2-ms bins whose most probable state is not fragmented, split at 20 cm;\n#   contiguous runs, mapped to the 60-Hz position timestamps, form the local and nonlocal bouts.\n#   The fragmented exclusion (7.2% of immobility) applies after Fig. 2; the Fig. 2e to 2i\n#   numbers in the code use all bins of each immobility bout.\n# - Per-mouse statistics (plot.py): bout values averaged per mouse (the Fig. 5 location and\n#   reward analyses weight bouts by duration), then a two-sided paired t-test over mice, or a\n#   Wilcoxon signed-rank test when n >= 8 and either condition fails D'Agostino-Pearson at 0.05\n#   (with n < 8 always the t-test). Several conditions: pingouin repeated-measures ANOVA or\n#   Friedman (method \"f\"), post hoc pingouin pairwise_tests with Holm correction.\n# - Days: Fig. 2e to 2i means use days 1 to 20 (combine_metrics_over_sessions, n_sessions 20);\n#   Fig. 3, Fig. 4e to 4g and Fig. 5b to 5l use match-to-sample days 1 to 10; Fig. 4c and\n#   Extended Data Fig. 7 use days 1 to 20. Reported means are the mean over all mouse-day\n#   values, with s.e.m. over the per-mouse means.\n#\n# Data the paper used, as it reports them. Twelve C57BL/6J mice (6 female, 6 male), four cohorts\n# of 3. Six with one Neuropixels 1.0 probe in superficial MEC; six with two 4-shank Neuropixels\n# 2.0 probes, superficial MEC and dorsal CA1. One MEC-only mouse failed after 6 X-maze days; one\n# dual-probe mouse lost its CA1 probe after 7 days. Daily sessions of 100 trials on the X-maze\n# (match-to-sample days 1 to 10, nonmatch-to-sample days 11 to 20; sample arm switching every 10\n# trials; 2.5-ul sample reward, 10-ul choice reward), each match day followed by 20 to 25 min\n# in a 75-cm open field with an object (not for cohort 4). Sessions with acquisition errors are\n# excluded (2 neural, 2 LED, 4 video; 5 more open-field sessions from the cell-type analysis).\n# Measured: spikes of well-isolated units (Kilosort 3 and the stated quality thresholds), LFP,\n# LED position and head direction at 60 frames/s (10 pixels/cm), nosepokes and trial outcome.\n# The Data availability says dandiset 001701 holds the 0.1 to 300 Hz LFP, unit spike times,\n# electrode site locations, trial data, position and head direction, subject and session\n# metadata. The depth of the MEC dorsal border per mouse (Fig. 3f,g) is in the code\n# (border_dict in Figures_published_edition.ipynb), not in the text. No claim uses outside data.\nschema_version: 2\npaper: doi:10.1038/s41593-026-02232-0\nclaims:\n- id: fig1bd-task-learning\n  statement: >-\n    Mice performed both the match-to-sample X-maze (days 1 to 10, 12 mice) and the\n    nonmatch-to-sample X-maze (days 11 to 20, 11 mice) better than chance (50% correct).\n  source: Results, Recording from MEC and CA1 during a spatial match-to-sample task, paragraph 1; Figure 1b and 1d\n  quote: >-\n    Mice learned the match-to-sample X-maze (Fig. 1a,b ) on days 1–10 and the\n    nonmatch-to-sample X-maze (Fig. 1c,d ) on days 11–20, both better than chance.\n  criterion: >-\n    Percent correct per mouse and day from the trial data (a trial is correct when the choice\n    poke is on the side the rule rewards, Methods, Behavioral apparatus). The paper reports no\n    test against chance. Readings, (a) the mean over mice is above 50% on each day, (b) the\n    per-mouse mean over the 10 days is above 50% by a two-sided one-sample t-test at 0.05 (the\n    paper's two-condition test, Statistics, applied against the chance value). Reproduced for\n    each rule when (b) holds and the mean over mice is above 50% on at least 8 of the 10 days;\n    partially reproduced when it holds for one rule only. Per-day means are reported.\n- id: ed1b-quarter-immobile\n  statement: Mice spend about a quarter of each X-maze session immobile (speed < 2 cm/s).\n  source: Extended Data Fig. 1b legend\n  quote: Mice spend a quarter of each maze session immobile (<2 cm/s).\n  expected:\n    quantity: percent of session time with speed < 2 cm/s, mean over mice\n    value: 25\n    tolerance: 2.5\n    unit: percent\n  criterion: >-\n    Speed from the LED position smoothed with a 15-frame Hanning filter (Methods, Position\n    tracking). Per mouse, the percent of session time below 2 cm/s averaged over days, then\n    the mean over mice. The days are not stated; days 1 to 10 and days 1 to 20 are both\n    readings.\n- id: ed1d-pause-at-rewards\n  statement: >-\n    Mice paused at the rewarded ends of the arms and moved quickly between them, pausing less\n    often elsewhere on the maze, consistently over days.\n  source: Results, Recording from MEC and CA1 during a spatial match-to-sample task, paragraph 1; Extended Data Fig. 1b to 1d\n  quote: >-\n    Consistently over days, mice paused at rewarded locations at the ends of the arms and moved\n    quickly between these locations, pausing at other maze locations less often\n  criterion: >-\n    Per mouse and day, the percent of time immobile (< 2 cm/s) while within 10 cm of the end\n    of an arm and while beyond 10 cm (Extended Data Fig. 1d). The paper reports no test; the\n    paper's two-condition rule (Statistics, two-sided paired t-test of per-mouse means, or\n    Wilcoxon when not Gaussian) is applied. Reproduced when the within-10-cm value is higher\n    with p < 0.05 and higher in the mean over mice on every day.\n- id: fig1gh-unit-yield\n  statement: >-\n    Dozens to hundreds of well-isolated units were recorded simultaneously each day in MEC\n    (12 mice) and in CA1 (6 mice).\n  source: Results, Recording from MEC and CA1 during a spatial match-to-sample task, paragraph 1; Figure 1g,h\n  quote: >-\n    We simultaneously recorded dozens to hundreds of well-isolated units in MEC and CA1\n  criterion: >-\n    Count of units per session and region as deposited (the deposit holds the curated units;\n    the curation thresholds are in Methods, Neural data preprocessing). Supplementary Table 1,\n    which gives the averages per mouse, is not in the text. Reproduced when, in each region,\n    the per-session counts range from at least 12 in most sessions to 100 or more in some.\n- id: fig2bc-movement-local\n  statement: >-\n    During movement the MEC population decodes to the animal's current location, at times\n    slightly ahead of it, while during immobility the decoded position often jumps far away,\n    most commonly to the opposite side of the maze (rewarded positions about 100 or 130 cm\n    away).\n  source: Results, MEC represents nonlocal positions during immobility, paragraph 1; Figure 2b,c; Extended Data Fig. 3a\n  quote: >-\n    During movement, MEC neurons collectively represented the animal’s current location,\n    occasionally representing locations slightly ahead of the animal ... During immobility, the\n    decoded position often jumped much farther away, most commonly to the opposite side of the\n    maze\n  criterion: >-\n    Decoder as in the opening comment; movement bins decoded with 5-fold cross-validation\n    (Methods, Decoding). Distance between decoded and actual position per 2-ms bin, pooled\n    over mice and days. Reproduced when the fraction of bins with distance > 20 cm is smaller\n    during movement than during immobility in every mouse, the median movement distance is\n    below 20 cm, and the immobility distribution beyond 20 cm has its largest mode within 15\n    cm of 100 or 130 cm.\n- id: fig2fgh-nonlocal-prevalence\n  statement: >-\n    During immobility nonlocal coding (decode > 20 cm from the animal) lasted on average 268 ±\n    2.8 ms, occurred in 49.0 ± 2.9% of immobility bouts, and filled 23.8 ± 2.1% of immobile time\n    bins.\n  source: Results, MEC represents nonlocal positions during immobility, paragraph 2; Figure 2f to 2h\n  quote: >-\n    Nonlocal coding lasted on average 268 ± 2.8 ms and occurred in 49.0 ± 2.9% of all\n    immobility bouts; 23.8 ± 2.1% of all time bins during immobility contained nonlocal content\n  expected:\n  - quantity: mean duration of nonlocal coding bouts\n    value: 268\n    tolerance: 2.8\n    unit: ms\n  - quantity: percent of immobility bouts with any nonlocal content\n    value: 49.0\n    tolerance: 2.9\n    unit: percent\n  - quantity: percent of immobile time bins with nonlocal content\n    value: 23.8\n    tolerance: 2.1\n    unit: percent\n  criterion: >-\n    Tolerances are the paper's s.e.m. over mice. As the code computes them\n    (Figures_published_edition.ipynb, cells after \"Nonlocal decoding per immobility bout\"; plot.py\n    combine_metrics_over_sessions): a bout has nonlocal content when any of its 2-ms bins\n    decodes > 20 cm away; percent of time is the duration-weighted mean of per-bout percent;\n    per-session values averaged over all mouse-day values; duration is the mean of per-mouse\n    mean nonlocal bout durations (nonlocal bouts as in the opening comment). Open details, with\n    readings, (a) days 1 to 20 (code) or days 1 to 10; (b) fragmented bins included (code) or\n    excluded. Reproduced when all three are within tolerance under one reading; partially\n    reproduced when all are within 10% of the reported value under one reading but not within\n    the s.e.m.\n- id: fig2i-longer-bouts-nonlocal\n  statement: >-\n    Immobility bouts with any nonlocal content are longer than bouts with only local content.\n  source: Results, MEC represents nonlocal positions during immobility, paragraph 2; Figure 2i\n  quote: Nonlocal coding was more common during longer bouts of immobility (Fig. 2i ).\n  statistics:\n  - test: two-sided paired t-test\n    statistic: t(11) = 10.5\n    p: 4.5e-7\n    n: 12 mice\n  criterion: >-\n    Per mouse, mean duration of immobility bouts with and without nonlocal content (code\n    plot_seq_metrics_comparison_over_events), over days 1 to 20 as in the code; two-sided\n    paired t-test over mice. Reproduced when bouts with nonlocal content are longer with p <\n    0.05.\n- id: ed3bc-stable-over-days\n  statement: >-\n    The percent of immobile time and of immobility bouts with nonlocal content were stable\n    across days.\n  source: Results, MEC represents nonlocal positions during immobility, paragraph 2; Extended Data Fig. 3b,c\n  quote: These proportions were stable across days (Extended Data Fig. 3b,c ).\n  criterion: >-\n    The paper reports no test. Per mouse and day, the two percentages of\n    fig2fgh-nonlocal-prevalence. The paper's rule for several conditions (Statistics,\n    repeated-measures one-way ANOVA, or Friedman when not Gaussian) over days 1 to 10 is\n    applied. Reproduced when neither measure changes over days at p < 0.05; the range of\n    daily means over mice is reported. Days 1 to 20 are shown as a variant.\n  depends_on:\n  - fig2fgh-nonlocal-prevalence\n- id: ed3d-fragmented-excluded\n  statement: >-\n    Periods classified as the fragmented movement dynamic (low decoding confidence) made up\n    7.2% of immobility and were excluded from later analyses.\n  source: Results, MEC represents nonlocal positions during immobility, paragraph 3; Extended Data Fig. 3d\n  quote: >-\n    we excluded periods of low confidence in the acausal posterior probability throughout\n    subsequent analyses (7.2% of time, Extended Data Fig. 3d )\n  expected:\n    quantity: percent of immobile time classified as fragmented\n    value: 7.2\n    tolerance: 0.72\n    unit: percent\n  criterion: >-\n    A bin is fragmented when the fragmented state has the largest acausal posterior summed over\n    position (code, extract_sequences notebook). Readings for the denominator, (a) all immobile\n    bins pooled, (b) the mean of per-mouse percentages, each over days 1 to 20 or 1 to 10.\n- id: ed3e-posterior-spread-similar\n  statement: >-\n    After excluding fragmented periods, the spread of the acausal posterior is not different\n    between local and nonlocal decoded periods.\n  source: Results, MEC represents nonlocal positions during immobility, paragraph 3; Extended Data Fig. 3e\n  quote: >-\n    resulting in comparable acausal posterior probability variance between local and nonlocal\n    decoded periods (Extended Data Fig. 3e )\n  statistics:\n  - test: two-sided paired t-test\n    statistic: t(11) = 1.9\n    p: 0.084\n    n: 12 mice\n  criterion: >-\n    A claim of absence. Spread as the code computes it (sequences.py, pos_bins_in_hpd):\n    fraction of track bins inside the 95% highest posterior density, averaged over the bout's\n    time bins; per mouse mean over local and over nonlocal bouts; two-sided paired t-test.\n    Reproduced when p >= 0.05; the difference is reported.\n- id: ed3ghi-cell-activity-similar\n  statement: >-\n    During immobility, cells had equivalent firing rates, participation and spatial information\n    during local and nonlocal coding.\n  source: Results, MEC represents nonlocal positions during immobility, paragraph 3; Extended Data Fig. 3g to 3i\n  quote: >-\n    During immobility, cells had equivalent firing rates, participation rates and spatial\n    information for local and nonlocal coding bouts (Extended Data Fig. 3g–i ).\n  statistics:\n  - about: firing rate of active units\n    test: two-sided paired t-test\n    statistic: t(11) = -1.2\n    p: 0.24\n    n: 12 mice\n  - about: percent of cells active\n    test: two-sided paired t-test\n    statistic: t(11) = 0.0009\n    p: 1.0\n    n: 12 mice\n  - about: spatial information of active cells\n    test: two-sided paired t-test\n    statistic: t(11) = 2.1\n    p: 0.061\n    n: 12 mice\n  criterion: >-\n    A claim of absence, judged on the paper's three paired t-tests. Per bout (code\n    calc_interval_metrics), firing rate is spikes over active units over duration, active\n    units have at least one spike, spatial information is the spike-weighted mean of each\n    cell's bits per spike; nonlocal bouts are subsampled to match local bout durations\n    (legend; the matching method is open, nearest-duration matching as in the code's other\n    matching cells is used). Reproduced when all three have p >= 0.05; partially reproduced when\n    two do.\n- id: ed3jm-decoder-robust\n  statement: >-\n    Nonlocal coding during immobility is observed independent of decoder (higher movement\n    variance, training on all times, a naive Bayesian decoder) and in a 2D decoder in the open\n    field.\n  source: Results, MEC represents nonlocal positions during immobility, paragraph 3; Extended Data Fig. 3j to 3m\n  quote: >-\n    We consistently observed nonlocal coding independent of the decoding method, the decoding\n    parameters or the environment (Extended Data Fig. 3j–m ).\n  criterion: >-\n    Variants as in Methods, Decoding: continuous dynamic sigma 6.0 (movement_var 6), model\n    trained on all times, naive Bayesian decoder (100-ms bins summed over a 1-s sliding window,\n    ref. 48), 2D decoder in the open field. Reproduced when, for each available variant, the\n    mean over mice of the percent of immobility bouts with nonlocal content is at least 20%.\n    This threshold is fixed here (the paper gives none), as less than half the 49% of the main\n    decoder.\n- id: fig3b-local-cells-persist\n  statement: >-\n    Cells with fields at the animal's current position make up about 15% of active cells and\n    about 18% of spikes during immobility, whether the decode is local or nonlocal.\n  source: Results, Characterizing cells involved in nonlocal coding, paragraph 1; Figure 3b; Extended Data Fig. 4a\n  quote: >-\n    cells representing the animal’s current position made up ~15% of all active cells (Fig. 3b\n    ) and ~18% of all spikes (Extended Data Fig. 4a ) during immobility regardless of whether\n    the decode was local or nonlocal\n  statistics:\n  - about: proportion of active cells, local against nonlocal\n    test: two-sided paired t-test\n    statistic: t(11) = -0.86\n    p: 0.41\n    n: 12 mice\n  - about: proportion of spikes, local against nonlocal\n    test: two-sided paired t-test\n    statistic: t(11) = -1.9\n    p: 0.078\n    n: 12 mice\n  expected:\n  - quantity: proportion of active cells with fields at the animal's position\n    value: 15\n    tolerance: 1.5\n    unit: percent\n  - quantity: proportion of spikes from cells with fields at the animal's position\n    value: 18\n    tolerance: 1.8\n    unit: percent\n  criterion: >-\n    Fields per cell and session as in Methods, Single unit analysis (movement rate map in\n    2-cm bins, Gaussian sigma 1 bin, 1,000 position shuffles, at least 8 consecutive bins above\n    the 95th percentile; code find_fields). Per bout (code, cell \"Cells that decode to non-local\n    vs local positions\"): cells with a field covering any bin the animal occupied, the number\n    of them with a spike over all active units, and their spikes over all spikes. Days 1 to 10.\n    Per mouse mean over bouts, two-sided paired t-test local against nonlocal. A claim of\n    absence for the comparison: reproduced when both tests have p >= 0.05 and both proportions\n    are within tolerance (10%, the \"~\" values) under either condition; partially reproduced when\n    the tests hold and the proportions do not.\n- id: fig3c-decoded-cells-dominate\n  statement: >-\n    During nonlocal coding, cells with fields at the decoded position make up a higher\n    proportion of active cells and spikes than cells with fields at the animal's position, and\n    cells with fields at both are a small fraction.\n  source: Results, Characterizing cells involved in nonlocal coding, paragraph 1; Figure 3c; Extended Data Fig. 4b\n  quote: >-\n    during nonlocal periods, cells representing the nonlocal decoded position made up a higher\n    proportion of active cells (Fig. 3c ) and spikes (Extended Data Fig. 4b ) than cells\n    representing the animal’s current position\n  statistics:\n  - about: active cells, animal's position against decoded position\n    test: two-sided paired t-test\n    statistic: t(11) = -4.6\n    p: 0.00074\n    n: 12 mice\n  - about: active cells, decoded position against both positions\n    test: two-sided paired t-test\n    statistic: t(11) = 13.2\n    p: 4.1e-8\n    n: 12 mice\n  criterion: >-\n    As fig3b-local-cells-persist, over nonlocal bouts; cells with a field covering any bin\n    decoded in the bout, and cells with fields at both. Per mouse mean, two-sided paired t-tests.\n    Reproduced when decoded-position cells exceed animal-position cells and both-position cells\n    with p < 0.05, for active cells and for spikes. The legend of Extended Data Fig. 4b prints\n    the same t and p as Fig. 3c; the spike tests are judged on direction and p < 0.05 alone.\n  depends_on:\n  - fig3b-local-cells-persist\n- id: fig3de-removal-reduces-nonlocal\n  statement: >-\n    Removing the spikes of cells with fields at the decoded positions during each nonlocal bout\n    reduces the frequency of nonlocal coding.\n  source: Results, Characterizing cells involved in nonlocal coding, paragraph 1; Figure 3d,e\n  quote: >-\n    These spikes drove the decode nonlocal, as removing them reduced the frequency of nonlocal\n    coding (Fig. 3d,e ).\n  criterion: >-\n    In each nonlocal bout, zero the binned spikes of cells with a field at any decoded bin\n    (code, cell \"are decodes less non-local without non-local spiking\") and decode again with\n    the trained model; days 1 to 10. The code's extraction cell then loads a file named\n    \"_shuffledspikes\" for this test, which reads as a slip; the legend is followed. The paper\n    reports no test; the paper's two-condition rule (two-sided paired t-test of per-mouse means)\n    is applied. Reproduced when both the percent of bouts with nonlocal content and the percent\n    of immobile time nonlocal are lower after removal with p < 0.05.\n  depends_on:\n  - fig3c-decoded-cells-dominate\n- id: ed4c-recruited-fraction\n  statement: >-\n    21.7 ± 3.0% of MEC cells increased their firing during nonlocal periods more than expected\n    from their baseline activity (preferentially recruited).\n  source: Results, Characterizing cells involved in nonlocal coding, paragraph 2; Extended Data Fig. 4c\n  quote: We found that 21.7 ± 3.0% of cells met this criterion (Extended Data Fig. 4c ).\n  expected:\n    quantity: percent of cells preferentially recruited to nonlocal coding\n    value: 21.7\n    tolerance: 3.0\n    unit: percent\n  criterion: >-\n    Methods, Single unit analysis: mean firing rate over nonlocal bouts above the 95th\n    percentile of 1,000 shuffles. The code shuffles by permuting 2-ms time bins of the binned\n    spikes (one permutation applied to all cells) and averages the rate over bouts; days 1 to\n    10; mean over mouse-day values. Tolerance is the s.e.m.; partially reproduced within 10%\n    of 21.7.\n- id: fig3fg-ventral-recruitment\n  statement: Preferentially recruited cells lie more ventrally in MEC than non-recruited cells.\n  source: Results, Characterizing cells involved in nonlocal coding, paragraph 2; Figure 3f,g\n  quote: These preferentially recruited cells were more ventral (Fig. 3f,g ).\n  statistics:\n  - about: depth, recruited against not recruited, all cells of day 1\n    test: likelihood ratio test of a linear mixed effects model\n    statistic: χ2(1) = 22.2\n    p: 2.4e-6\n  - about: percent recruited across binned depths\n    test: Friedman test\n    statistic: F(2.7, 22.2) = 10.4\n    p: 0.00023\n    n: 11, 12, 10 and 10 animals\n  depends_on:\n  - ed4c-recruited-fraction\n  criterion: >-\n    Depth of each cell's peak channel relative to the MEC dorsal border (border depths per\n    mouse from border_dict in Figures_published_edition.ipynb; electrode depths from the\n    deposit). Mixed model data ~ condition + (condition|animal) + (condition|animal:session)\n    against the null, maximum likelihood, log transform when not Gaussian (Methods,\n    Statistics; statistics.py calc_lmm). Depth bins for Fig. 3g are not stated; four bins\n    (as the four n values imply) of equal width over the recorded range is the reading used,\n    quartiles of depth a variant. Reproduced when recruited cells are deeper (more ventral) with\n    LRT p < 0.05 and the percent recruited rises with depth bin with Friedman p < 0.05. Post hoc\n    pairs (Supplementary Table 2) are not available and not judged.\n- id: ed4de-field-size-not-larger\n  statement: Preferentially recruited cells did not have larger spatial fields than non-recruited cells.\n  source: Results, Characterizing cells involved in nonlocal coding, paragraph 2; Extended Data Fig. 4d,e\n  quote: >-\n    preferentially recruited cells did not have larger fields than nonrecruited cells (Extended\n    Data Fig. 4d,e )\n  statistics:\n  - about: field size, recruited against not, all cells of day 1\n    test: likelihood ratio test of a linear mixed effects model\n    statistic: χ2(1) = 2.63\n    p: 0.10\n  - about: percent recruited by binned field size\n    test: one-way repeated measures ANOVA\n    statistic: F(3,33) = 5.1\n    p: 0.004\n    n: 12 mice\n  depends_on:\n  - ed4c-recruited-fraction\n  criterion: >-\n    A claim of absence, judged on the paper's likelihood ratio test on day-1 cells (field\n    size from find_fields, 2 cm per bin). Reproduced when p >= 0.05; the effect is reported.\n    The field-size ANOVA is significant in the paper (p = 0.004), with its direction in\n    Supplementary Table 2, which is not available; it is reported, not judged.\n- id: fig3hi-cell-types-equal\n  statement: >-\n    No functional cell type (position, speed, head direction; grid, border, spatial aperiodic,\n    classified in the open field) was more likely than another to be preferentially recruited.\n  source: Results, Characterizing cells involved in nonlocal coding, paragraph 2; Figure 3h,i\n  quote: >-\n    No cell type was more likely to be preferentially recruited to nonlocal coding than any\n    other (Fig. 3h,i ).\n  statistics:\n  - about: spatial, speed and head direction cells\n    test: Friedman test\n    statistic: F(1.8, 14.2)\n    p: 0.38\n    n: 9 mice\n  - about: grid, border and spatial aperiodic cells\n    test: Friedman test\n    statistic: F(1.8, 14.2)\n    p: 0.38\n    n: 9 mice\n  depends_on:\n  - ed4c-recruited-fraction\n  criterion: >-\n    A claim of absence. Cell types from open-field movement times as in Methods, Single unit\n    analysis (scores above the 95th percentile of 1,000 circular spike shuffles, plus spatial\n    stability for spatial classes); the 9 mice with open-field sessions; units matched between\n    maze and open field by the concatenated sort (the deposit's unit identities). Per mouse,\n    percent of each type recruited; Friedman tests. Reproduced when both have p >= 0.05.\n- id: fig3j-reward-cells-less-recruited\n  statement: >-\n    11.92 ± 0.66% of cells were reward-coding, and preferentially recruited cells were less\n    likely to code reward consumption than non-recruited cells.\n  source: Results, Characterizing cells involved in nonlocal coding, paragraph 2; Figure 3j\n  quote: >-\n    We found that 11.92 ± 0.66% of cells met this criterion. Preferentially recruited cells were\n    less likely to represent reward consumption than nonrecruited cells (Fig. 3j ).\n  statistics:\n  - test: Wilcoxon signed rank test\n    statistic: W = 1\n    p: 0.00098\n    n: 12 mice\n  expected:\n    quantity: percent of cells coding reward consumption\n    value: 11.92\n    tolerance: 0.66\n    unit: percent\n  depends_on:\n  - ed4c-recruited-fraction\n  criterion: >-\n    Reward consumption from entering the poke to the head turning more than 90 degrees\n    (Methods, \"until the mouse turned around\"; code, cell \"Reward coding\"); firing rate at\n    choice ports on rewarded minus unrewarded trials compared with 1,000 shuffles at the 95th\n    percentile (code). Per mouse, percent reward-coding among recruited and among non-recruited\n    cells; Wilcoxon signed-rank test. Reproduced when recruited cells are lower with p < 0.05;\n    the reward-cell percentage is judged against the s.e.m., partially reproduced within 10%.\n- id: ed5b-swr-nonlocal\n  statement: >-\n    MEC represented nonlocal positions during 43.1 ± 6.6% of CA1 SWRs, more than expected by\n    chance.\n  source: Results, MEC nonlocal coding occurs largely outside of SWRs, paragraph 1; Extended Data Fig. 5b\n  quote: >-\n    We observed that MEC represented nonlocal positions during 43.1 ± 6.6% of SWRs, greater than\n    expected by chance (Extended Data Fig. 5b ).\n  expected:\n    quantity: percent of SWRs with MEC nonlocal content\n    value: 43.1\n    tolerance: 6.6\n    unit: percent\n  criterion: >-\n    SWRs from the CA1 channel with most SWRs: 125 to 200 Hz filter, Hilbert envelope smoothed\n    with sigma 4 ms, > 2 s.d. for >= 15 ms, speed < 2 cm/s (Methods, LFP analysis; code\n    Kay_ripple_detector). The channel choice is left to the author from the deposit's\n    electrode locations. An SWR has nonlocal content when any MEC decoded bin within it is >\n    20 cm away. Chance as in Methods (each SWR moved to a random time in a random immobility\n    bout, 1,000 times, 95th percentile per session). 6 mice, days 1 to 20. Reproduced when the\n    percentage is within the s.e.m. and at least 90% of sessions exceed their shuffle (the\n    legend reports 100%); partially reproduced when within 10 percentage points.\n- id: ed5c-nonlocal-mostly-outside-swr\n  statement: >-\n    Most nonlocal coding occurs outside SWRs; only 5.6 ± 1.2% of nonlocal content overlaps SWRs,\n    which make up 5.5 ± 0.9% of immobility against 23.8 ± 2.1% for nonlocal coding.\n  source: Results, MEC nonlocal coding occurs largely outside of SWRs, paragraph 1; Extended Data Fig. 5c\n  quote: >-\n    However, most nonlocal coding occurred outside of SWRs, with only 5.6 ± 1.2% of nonlocal\n    content overlapping with SWRs (Extended Data Fig. 5c ). This was likely because SWRs made up\n    only 5.5 ± 0.9% of immobility\n  expected:\n  - quantity: percent of nonlocal time overlapping SWRs\n    value: 5.6\n    tolerance: 1.2\n    unit: percent\n  - quantity: percent of immobile time within SWRs\n    value: 5.5\n    tolerance: 0.9\n    unit: percent\n  depends_on:\n  - ed5b-swr-nonlocal\n  criterion: >-\n    Overlap time of SWR intervals with nonlocal bouts over total nonlocal time, per session;\n    SWR time over immobility time (code, cell \"% of nonlocal coding overlapping with SWRs\");\n    sessions without CA1 excluded; mean over mouse-day values. Tolerances are the s.e.m.;\n    partially reproduced when both are within 10% or 1 percentage point, whichever is larger,\n    and the overlap is below 20%.\n- id: ed6ab-mua-swr\n  statement: >-\n    With SWRs detected from CA1 multi-unit activity, 71.0 ± 4.8% of SWRs contained nonlocal\n    coding but only 2.3 ± 0.6% of nonlocal content overlapped SWRs.\n  source: Extended Data Fig. 6a,b legend; Results, MEC nonlocal coding occurs largely outside of SWRs, paragraph 1\n  quote: >-\n    MEC non-local coding was common during SWRs detected using CA1 multi-unit activity, with\n    71.0 ± 4.8% of SWRs containing non-local coding, but was more common outside of SWRs, with\n    only 2.3 ± 0.6% of non-local content overlapping with SWRs.\n  expected:\n  - quantity: percent of MUA-detected SWRs with nonlocal content\n    value: 71.0\n    tolerance: 4.8\n    unit: percent\n  - quantity: percent of nonlocal content overlapping MUA-detected SWRs\n    value: 2.3\n    tolerance: 0.6\n    unit: percent\n  criterion: >-\n    Multi-unit events as in Methods, LFP analysis (population rate of all well-isolated CA1\n    units, Gaussian sigma 15 ms, > 2 s.d. for >= 15 ms; code multiunit_HSE_detector with speed\n    < 2 cm/s). Computed as ed5b and ed5c. Partially reproduced when within 10% (or 1 point)\n    and the direction (common within events, rare overall) holds.\n- id: ed5d-fewer-swr-in-nonlocal-bouts\n  statement: >-\n    Immobility bouts with any nonlocal content had fewer SWRs per unit time than bouts with only\n    local content.\n  source: Results, MEC nonlocal coding occurs largely outside of SWRs, paragraph 1; Extended Data Fig. 5d\n  quote: >-\n    Interestingly, bouts of immobility with any nonlocal content had far fewer SWRs than those\n    with only local content (Extended Data Fig. 5d ), despite being longer\n  statistics:\n  - test: two-sided paired t-test\n    statistic: t(5) = 3.2\n    p: 0.023\n    n: 6 mice\n  criterion: >-\n    SWR rate (count over bout duration) per immobility bout; per mouse mean for bouts with any\n    and with no nonlocal content; two-sided paired t-test. The legend says \"any non-local\n    content vs only non-local content\", the Results say local only; the Results are followed.\n    Reproduced when bouts with nonlocal content have a lower rate with p < 0.05.\n- id: ed5ef-mec-ca1-incoherent-in-swr\n  statement: >-\n    During SWRs, positions decoded from MEC and from CA1 were rarely coherent, 29.42 ± 2.53 cm\n    apart, and only 10.21 ± 0.01% of SWRs had distances below shuffle.\n  source: Results, MEC nonlocal coding occurs largely outside of SWRs, paragraph 1; Extended Data Fig. 5e,f\n  quote: >-\n    Decodes in MEC and CA1 were 29.42 ± 2.53cm apart from each other during SWRs, and 10.21 ±\n    0.01% of SWRs had distances below shuffle.\n  expected:\n  - quantity: distance between MEC and CA1 decoded positions during SWRs\n    value: 29.42\n    tolerance: 2.53\n    unit: cm\n  - quantity: percent of SWRs with MEC-CA1 distance below the shuffle 95th percentile\n    value: 10.21\n    tolerance: 1.02\n    unit: percent\n  depends_on:\n  - ed5b-swr-nonlocal\n  criterion: >-\n    Track-graph distance between MEC and CA1 decoded positions per bin within SWRs, averaged\n    per SWR, then per mouse. The legend's \"less than the 95th percentile of shuffle\" is read\n    as the 5th percentile of a shuffle that moves SWRs to random immobility times (Methods,\n    LFP analysis), as the only shuffle the Methods describe for SWRs; this is an open detail.\n    The ± 0.01 printed for the percentage is not a usable spread, so its tolerance is 10%.\n    Reproduced when both are within tolerance; partially reproduced when the distance is\n    within 10% only.\n- id: ed6cf-overlap-bout-properties\n  statement: >-\n    Nonlocal bouts that coincided with SWRs were longer and reached further from the animal than\n    nonlocal bouts without SWRs, with similar firing rates and proportions of active MEC units.\n  source: Results, MEC nonlocal coding occurs largely outside of SWRs, paragraph 2; Extended Data Fig. 6c to 6f\n  quote: >-\n    The few bouts of nonlocal coding that coincided with SWRs were longer and extended further\n    away from the animal than nonlocal coding bouts without SWRs (Extended Data Fig. 6c,d ).\n    These bouts had similar firing rates and proportions of active units in MEC\n  statistics:\n  - about: duration\n    test: two-sided paired t-test\n    statistic: t(5) = -2.6\n    p: 0.047\n    n: 6 mice\n  - about: distance between decoded and actual position\n    test: two-sided paired t-test\n    statistic: t(5) = -11.4\n    p: 8.9e-5\n    n: 6 mice\n  - about: firing rate\n    test: two-sided paired t-test\n    statistic: t(5) = -0.22\n    p: 0.83\n    n: 6 mice\n  - about: percent active units\n    test: two-sided paired t-test\n    statistic: t(5) = -0.80\n    p: 0.46\n    n: 6 mice\n  depends_on:\n  - ed5b-swr-nonlocal\n  criterion: >-\n    Nonlocal bouts split by any overlap with an SWR; for distance, firing rate and active units\n    the bouts with SWRs are subsampled to match the durations of bouts without (legend).\n    Per mouse means, two-sided paired t-tests. Reproduced when duration and distance are higher\n    with SWRs at p < 0.05 and firing rate and active units have p >= 0.05; partially reproduced\n    when three of the four match.\n- id: ed6gi-swr-with-nonlocal-properties\n  statement: >-\n    SWRs that coincided with nonlocal coding had higher MEC firing rates and more active units\n    than SWRs with only local content; the Results also call them longer, while the legend\n    reports no significant difference in duration.\n  source: Results, MEC nonlocal coding occurs largely outside of SWRs, paragraph 2; Extended Data Fig. 6g to 6i\n  quote: >-\n    SWRs that coincided with nonlocal coding were also longer than SWRs with only local content\n    (Extended Data Fig. 6g ). These SWRs had higher firing rates and more active units\n  statistics:\n  - about: duration\n    test: two-sided paired t-test\n    statistic: t(5) = -1.3\n    p: 0.24\n    n: 6 mice\n  - about: firing rate\n    test: two-sided paired t-test\n    statistic: t(5) = -3.0\n    p: 0.030\n    n: 6 mice\n  - about: percent active units\n    test: two-sided paired t-test\n    statistic: t(5) = -4.6\n    p: 0.006\n    n: 6 mice\n  depends_on:\n  - ed5b-swr-nonlocal\n  criterion: >-\n    SWRs split by any MEC nonlocal bin; for firing rate and active units SWRs with nonlocal\n    content subsampled to match the durations of the others (legend). Per mouse means,\n    two-sided paired t-tests. Reproduced when firing rate and active units are higher with\n    nonlocal content at p < 0.05. Duration is reported with its test; the paper's own p of 0.24\n    does not support \"longer\", so it is not required.\n- id: ed6jn-mec-lfp\n  statement: >-\n    Nonlocal coding was not related to the MEC LFP signatures dominant during immobility (type\n    II theta); type II theta power did not differ between local and nonlocal coding, while\n    theta frequency and spike-field coherence differed modestly.\n  source: Results, MEC nonlocal coding occurs largely outside of SWRs, paragraph 1; Extended Data Fig. 6j to 6n\n  quote: >-\n    Nonlocal coding was also not related to MEC local field potential (LFP) signatures that were\n    dominant during immobility (Extended Data Fig. 6j–n ).\n  statistics:\n  - about: instantaneous theta frequency, local against nonlocal\n    test: two-sided paired t-test\n    statistic: t(11) = 2.5\n    p: 0.032\n    n: 12 mice\n  - about: instantaneous theta frequency, nonlocal against movement\n    test: two-sided paired t-test\n    statistic: t(11) = -33.4\n    p: 2.06e-12\n    n: 12 mice\n  - about: z-scored type II theta power\n    test: Wilcoxon signed rank test\n    statistic: W = -15\n    p: 0.064\n    n: 12 mice\n  - about: spike-field coherence with type II theta\n    test: two-sided paired t-test\n    statistic: t(11) = -2.9\n    p: 0.014\n    n: 12 mice\n  criterion: >-\n    MEC channel with the highest theta power near active cells (Methods; the code's\n    theta_channel list gives the channel per mouse). Type II theta 3 to 7 Hz, instantaneous\n    frequency and power as in Methods, LFP analysis; per mouse means, the paper's tests. The\n    deposited LFP is 0.1 to 300 Hz, enough for these bands. Reproduced when the type II theta\n    power difference has p >= 0.05 and the other three tests match the paper in direction and\n    significance; partially reproduced when the power test holds and one of the others differs.\n- id: fig4c-mec-ca1-same-position\n  statement: >-\n    CA1 is less likely to represent the same position as MEC during MEC nonlocal coding than\n    during local coding.\n  source: Results, CA1 decouples from MEC during nonlocal coding, paragraph 1; Figure 4c\n  quote: >-\n    CA1 was significantly less likely to represent the same positions as MEC during MEC nonlocal\n    coding than during local coding (Fig. 4a–c and Extended Data Fig. 7a,b ).\n  statistics:\n  - test: two-sided paired t-test\n    statistic: t(5) = 4.6\n    p: 0.0057\n    n: 6 mice\n  criterion: >-\n    Immobile bins non-fragmented in both MEC and CA1 decodes, days 1 to 20 (code, cell \"MEC-CA1\n    spatial coherence\"); local and nonlocal by the MEC distance. \"Identical position bins\" is\n    open, with readings (a) the same 2-cm decoder bin; (b) the code's per-session 26 by 26\n    histogram of MEC against CA1 decoded bin indices, summing its diagonal. Per mouse mean of\n    per-session percentages, two-sided paired t-test. Reproduced under a reading when the\n    percentage is lower during nonlocal coding with p < 0.05.\n- id: ed7b-mec-ca1-distance\n  statement: >-\n    The distance between MEC and CA1 decoded positions is larger during MEC nonlocal periods\n    than during local periods.\n  source: Extended Data Fig. 7b legend; Results, CA1 decouples from MEC during nonlocal coding, paragraph 1\n  quote: >-\n    Violin plot of distance between MEC and CA1 decoded positions during MEC local vs non-local\n    periods (two-sided paired t-test, t(5)=3.6, p=0.016).\n  statistics:\n  - test: two-sided paired t-test\n    statistic: t(5) = 3.6\n    p: 0.016\n    n: 6 mice\n  criterion: >-\n    Bins as fig4c-mec-ca1-same-position; track-graph distance between the two decoded\n    positions (code calc_dist_between_decodes); per mouse mean over bins; two-sided paired\n    t-test. Reproduced when larger during nonlocal periods with p < 0.05.\n- id: ed7cd-ca1-nonlocal-independent\n  statement: >-\n    CA1 also represented nonlocal positions during immobility, more often when MEC did, but the\n    nonlocal positions represented by CA1 and MEC were largely independent.\n  source: Results, CA1 decouples from MEC during nonlocal coding, paragraph 1; Extended Data Fig. 7c,d\n  quote: >-\n    CA1 also represented nonlocal positions during immobility, more commonly when MEC also\n    represented a nonlocal position (Extended Data Fig. 7c,d ). However, the nonlocal positions\n    represented by CA1 and MEC were largely independent\n  statistics:\n  - about: percent of time CA1 nonlocal, MEC local against MEC nonlocal\n    test: two-sided paired t-test\n    statistic: t(5) = -6.21\n    p: 0.0016\n    n: 6 mice\n  depends_on:\n  - fig4c-mec-ca1-same-position\n  criterion: >-\n    Per session the percent of bins with CA1 decode > 20 cm from the animal, during MEC local\n    and MEC nonlocal bins (code, cell \"what % of time does CA1 spend decoding non-local\n    positions\"); per mouse mean, two-sided paired t-test. Reproduced when higher during MEC\n    nonlocal with p < 0.05 and, in fig4c-mec-ca1-same-position, MEC and CA1 share a bin in less\n    than half of MEC nonlocal bins.\n- id: fig4e-fewer-cofiring-pairs\n  statement: >-\n    Fewer MEC-CA1 cell pairs significantly co-fired (CA1 spike 1 to 10 ms after an MEC spike)\n    during MEC nonlocal coding than during local coding.\n  source: Results, CA1 decouples from MEC during nonlocal coding, paragraph 1; Figure 4e\n  quote: >-\n    Moreover, spike timing was less coordinated between CA1 and MEC during nonlocal coding:\n    fewer pairs of cells significantly co-fired, and those that did had fewer spikes within the\n    co-firing window (Fig. 4d–g ).\n  statistics:\n  - test: two-sided paired t-test\n    statistic: t(5) = 4.4\n    p: 0.0069\n    n: 6 mice\n  criterion: >-\n    Per session (days 1 to 10, code), for each MEC-CA1 pair the CA1 rate after MEC spikes,\n    computed separately within local and within nonlocal bouts. Open, with readings, (a)\n    window 1 to 10 ms and CA1 spikes shuffled to random times in random immobility bouts\n    (Methods, Single unit analysis); (b) the code's single 10-ms cross-correlogram bin\n    (spikes.py cofire_all_pairs, ccg nbins 1, tbin 0.01) with CA1 spikes shuffled within the\n    same condition's bouts. Significant above the 95th percentile of 1,000 shuffles. Percent\n    of all possible pairs per session, per mouse mean, two-sided paired t-test. Reproduced\n    under a reading when the percent is lower during nonlocal coding with p < 0.05.\n- id: fig4f-cofiring-pairs-differ\n  statement: >-\n    MEC-CA1 pairs that co-fired were largely different between local and nonlocal coding; more\n    pairs co-fired only during local coding than only during nonlocal coding, and few in both.\n  source: Results, CA1 decouples from MEC during nonlocal coding, paragraph 1; Figure 4f\n  quote: >-\n    Co-firing pairs were also largely different between local and nonlocal coding (Fig. 4f ).\n  statistics:\n  - about: local-only against nonlocal-only pairs\n    test: two-sided paired t-test\n    statistic: t(5) = 3.9\n    p: 0.012\n    n: 6 mice\n  - about: nonlocal-only against both\n    test: two-sided paired t-test\n    statistic: t(5) = 6.3\n    p: 0.0015\n    n: 6 mice\n  depends_on:\n  - fig4e-fewer-cofiring-pairs\n  criterion: >-\n    Significant pairs of fig4e-fewer-cofiring-pairs, as a percent of all possible pairs,\n    significant only in local, only in nonlocal, or in both (code, cell \"plot & stats L vs\n    NL\"). Two-sided paired t-tests over mice. Reproduced when local-only exceeds nonlocal-only\n    and nonlocal-only exceeds both, each with p < 0.05. The legend does not say which of the\n    second pair is larger; the reading above is the one that fits \"largely different\".\n- id: fig4g-fewer-cospikes\n  statement: >-\n    Among significantly co-firing pairs, CA1 fired fewer spikes 1 to 10 ms after MEC spikes\n    during nonlocal coding than during local coding.\n  source: Figure 4g\n  quote: >-\n    Number of CA1 spikes during 1–10 ms following MEC spikes in significant co-firing pairs\n    (two-sided paired t -test, t (5) = 4.1, P = 0.0091).\n  statistics:\n  - test: two-sided paired t-test\n    statistic: t(5) = 4.1\n    p: 0.0091\n    n: 6 mice\n  depends_on:\n  - fig4e-fewer-cofiring-pairs\n  criterion: >-\n    Mean co-firing value of significant pairs per session and condition, per mouse mean,\n    two-sided paired t-test, under the readings of fig4e-fewer-cofiring-pairs. Reproduced when\n    lower during nonlocal coding with p < 0.05.\n- id: ed7fg-fast-gamma-decrease\n  statement: >-\n    CA1 fast gamma power (50 to 110 Hz) and MEC-CA1 fast gamma coherence decreased during MEC\n    nonlocal coding.\n  source: Results, CA1 decouples from MEC during nonlocal coding, paragraph 1; Extended Data Fig. 7f,g\n  quote: >-\n    Fast gamma power in CA1 and fast gamma coherence between MEC and CA1 decreased during\n    nonlocal coding (Extended Data Fig. 7e–g ).\n  statistics:\n  - about: CA1 z-scored fast gamma power\n    test: two-sided paired t-test\n    statistic: t(5) = 5.4\n    p: 0.003\n    n: 6 mice\n  - about: MEC-CA1 fast gamma coherence\n    test: two-sided paired t-test\n    statistic: t(5) = 2.8\n    p: 0.038\n    n: 6 mice\n  criterion: >-\n    LFP downsampled to 625 Hz, multitaper power and coherence with 1-s sliding windows\n    (spectral_connectivity), 50 to 110 Hz, one representative channel per probe (Methods, LFP\n    analysis). How the power is z-scored is open; readings, z-scored over the session, or\n    over immobility. Per mouse means for local and nonlocal periods, two-sided paired t-tests.\n    Reproduced when both are lower during nonlocal coding with p < 0.05 under one reading;\n    partially reproduced when one is.\n- id: fig5bc-location\n  statement: >-\n    Mice paused longest at the choice reward, yet the share of nonlocal content per immobility\n    bout was higher at locations outside the rewards, particularly in the center arm.\n  source: Results, Nonlocal content represents task-relevant information, paragraph 1; Figure 5b,c\n  quote: >-\n    Mice paused for the longest periods at the choice reward (Fig. 5b ), yet were more likely to\n    have nonlocal coding at locations outside of rewards, particularly when they were in the\n    center arm (Fig. 5c ).\n  statistics:\n  - about: immobility bout length by location\n    test: Friedman test\n    statistic: F(3.8, 42.2) = 12.0\n    p: 4.5e-7\n    n: 12 mice\n  - about: percent nonlocal content per bout by location\n    test: one-way repeated measures ANOVA\n    statistic: F(4,44) = 40.6\n    p: 3.1e-14\n    n: 12 mice\n  criterion: >-\n    Five segments (Fig. 5a; sample reward within 10 cm of the sample port, sample arm, center,\n    choice arm, choice reward). A bout's segment is the modal track segment of the animal, and\n    \"at reward\" is a closest approach < 10 cm to a port (code, sequences.py). Days 1 to 10;\n    per mouse mean over bouts per segment (plot.py plot_seq_metrics_by_location). Reproduced\n    when both omnibus tests have p < 0.05, the choice reward has the longest mean bout, and\n    percent nonlocal is highest in the center arm and higher in each non-reward segment than in\n    either reward segment. Post hoc pairs (Supplementary Table 2) are not available.\n- id: ed8bc-not-vte\n  statement: >-\n    Nonlocal coding is not caused by the mice changing head direction or orienting toward the\n    decoded location; decoded locations were ahead of the animal less often during nonlocal than\n    during local coding.\n  source: Results, Nonlocal content represents task-relevant information, paragraph 1; Extended Data Fig. 8a to 8c\n  quote: >-\n    This nonlocal coding was not caused by mice changing their head direction or orienting\n    towards decoded locations, as would be expected if nonlocal coding reflected vicarious trial\n    and error 29 (Extended Data Fig. 8a–c ).\n  statistics:\n  - about: head direction variance, local against nonlocal\n    test: two-sided paired t-test\n    statistic: t(11) = -1.4\n    p: 0.20\n    n: 12 mice\n  - about: percent of time decoded location ahead of the animal\n    test: two-sided paired t-test\n    statistic: t(11) = 17.0\n    p: 2.9e-9\n    n: 12 mice\n  criterion: >-\n    Head direction variance per bout and the fraction of bins with a non-negative\n    ahead-behind distance (sequences.py HD_var, frac_ahead_of_animal). Per mouse means of local\n    and nonlocal bouts; two-sided paired t-tests. Reproduced when the variance test has p >=\n    0.05 and the ahead fraction is higher during local coding with p < 0.05.\n- id: fig5dh-rewards-overrepresented\n  statement: >-\n    Wherever the mouse was, reward locations were the most common nonlocally decoded locations,\n    other locations were largely represented less than chance, and the center arm was almost\n    never represented.\n  source: Results, Nonlocal content represents task-relevant information, paragraph 1; Figure 5d to 5h\n  quote: >-\n    Rewards were the most common nonlocally decoded location, regardless of the mouse’s location;\n    other locations were largely represented less than chance (Fig. 5d–h ).\n  statistics:\n  - about: at the sample reward\n    test: one-way repeated measures ANOVA\n    statistic: F(4,44) = 12.3\n    p: 8.9e-7\n    n: 12 mice\n  - about: at the sample arm\n    test: Friedman test\n    statistic: F(3.8, 42.2) = 11.4\n    p: 3.0e-6\n    n: 12 mice\n  - about: at the center arm\n    test: Friedman test\n    statistic: F(3.8, 42.2) = 11.6\n    p: 2.0e-6\n    n: 12 mice\n  - about: at the choice arm\n    test: Friedman test\n    statistic: F(3.8, 42.2) = 9.5\n    p: 1.9e-5\n    n: 12 mice\n  - about: at the choice reward\n    test: Friedman test\n    statistic: F(3.8, 42.2) = 18.9\n    p: 8.3e-9\n    n: 12 mice\n  depends_on:\n  - fig5bc-location\n  criterion: >-\n    Nonlocal bouts, days 1 to 10, grouped by the animal's segment. Per bout the fraction of bins\n    decoded within 10 cm of a sample or choice port (reward), elsewhere in the sample arm,\n    center, elsewhere in the choice arm (code, sequences.py and plot.py plot_decoded_location),\n    duration-weighted per mouse. Chance as in Methods, Statistics (sample reward 10/210, sample\n    arm 70/210, center 30/210, choice arm 80/210, choice reward 20/210 for a mouse at the sample\n    reward, and so on); the code's lines (other numerators over 230) are a variant. Reproduced\n    when, for each of the five animal segments, the omnibus test has p < 0.05, the summed\n    reward share (sample plus choice reward) is above its chance level and above every\n    non-reward segment, the center arm share is below 5%, and the sample and choice arm shares\n    are below chance in at least 8 of the 10 arm cases. Post hoc pairs (Supplementary Table 2)\n    are not available.\n- id: fig5-opposite-side-reward\n  statement: >-\n    At rewarded locations, nonlocal coding preferentially represented the reward on the opposite\n    side of the maze (choice rewards at the sample reward, sample rewards at the choice reward).\n  source: Results, Nonlocal content represents task-relevant information, paragraph 1; Figure 5d,h\n  quote: >-\n    At rewarded locations, nonlocal coding preferentially represented the reward on the opposite\n    side of the maze, suggesting that nonlocal coding could strengthen associations between the\n    sample and choice rewards.\n  depends_on:\n  - fig5dh-rewards-overrepresented\n  criterion: >-\n    Shares of fig5dh-rewards-overrepresented. The pairwise tests are in Supplementary Table 2,\n    which is not available; the paper's post hoc method is applied (pingouin pairwise tests,\n    paired t or Wilcoxon by normality, Holm correction over the 10 pairs). Reproduced when, at\n    the sample reward, the choice reward share exceeds the sample reward share, and at the\n    choice reward the sample reward share exceeds the choice reward share, each with corrected\n    p < 0.05; partially reproduced when both differences are in that direction and one is\n    significant.\n- id: ed8dg-quality-reward-vs-not\n  statement: >-\n    The enrichment of rewards is not due to decoding quality; posterior spread, firing rate,\n    percent of cells active and spatial information during nonlocal coding did not differ\n    between rewarded and other locations.\n  source: Results, Nonlocal content represents task-relevant information, paragraph 1; Extended Data Fig. 8d to 8g\n  quote: >-\n    This enrichment was not due to differences in decoding quality at rewarded versus\n    nonrewarded locations (Extended Data Fig. 8d–g ).\n  statistics:\n  - about: spatial spread of the posterior\n    test: two-sided paired t-test\n    statistic: t(11) = -1.3\n    p: 0.23\n    n: 12 mice\n  - about: firing rate of active units\n    test: two-sided paired t-test\n    statistic: t(11) = -0.27\n    p: 0.79\n    n: 12 mice\n  - about: percent of cells active\n    test: two-sided paired t-test\n    statistic: t(11) = -1.4\n    p: 0.20\n    n: 12 mice\n  - about: spatial information of active cells\n    test: two-sided paired t-test\n    statistic: t(11) = 1.4\n    p: 0.18\n    n: 12 mice\n  criterion: >-\n    A claim of absence. Nonlocal bouts with the animal within 10 cm of an arm end against all\n    others, durations matched (legend), measures as in ed3e and ed3ghi; per mouse means,\n    two-sided paired t-tests. Reproduced when all four have p >= 0.05; partially reproduced\n    when three do.\n- id: shuffle-model-controls\n  statement: >-\n    Against a decoder trained on temporally shuffled spikes, rewarded locations were always\n    overrepresented during nonlocal coding, the sample and choice arms underrepresented, and\n    the center arm not detectably different.\n  source: Results, Nonlocal content represents task-relevant information, paragraph 1; Supplementary Table 3\n  quote: >-\n    Rewarded locations were always overrepresented during nonlocal coding relative to the\n    shuffled model, while sample and choice arms were underrepresented and the center arm was\n    not detectably differently represented.\n  depends_on:\n  - fig5dh-rewards-overrepresented\n  criterion: >-\n    The statistics are in Supplementary Table 3, which is not available. Shuffled model as the\n    code builds it (Figures notebook \"Compare to decoding from shuffled spikes\"; extract notebook\n    \"classifier trained on shuffled spikes\"): the session's 2-ms bins permuted in time (one\n    permutation for all cells), the decoder trained on them and applied to the real spikes in\n    the real nonlocal bouts. Per segment, real against shuffled shares, two-sided paired t-test\n    or Wilcoxon by normality (code plot_decoded_location_comparison), Holm over the five\n    decoded locations. Reproduced when both reward shares are higher than shuffled in all five\n    animal segments, arm shares lower in most, and center not different in most, at corrected\n    p < 0.05.\n- id: fig5j-sample-reward-paired\n  statement: >-\n    When mice paused at the sample reward, nonlocal coding was more likely to represent the\n    paired choice reward on correct trials and the unpaired choice reward on incorrect trials.\n  source: Results, Nonlocal content represents task-relevant information, paragraph 2; Figure 5i,j\n  quote: >-\n    When mice paused at the sample reward, they were more likely to represent the paired choice\n    reward on correct trials and the unpaired reward on incorrect trials (Fig. 5i,j ).\n  statistics:\n  - about: paired reward\n    test: two-sided paired t-test\n    statistic: t(11) = 2.4\n    p: 0.035\n    n: 12 mice\n  - about: unpaired reward\n    test: two-sided paired t-test\n    statistic: t(11) = 2.5\n    p: 0.031\n    n: 12 mice\n  criterion: >-\n    Nonlocal bouts on outbound trials at the sample reward, days 1 to 10; per bout the percent\n    decoded within 10 cm of each choice port; duration-weighted per mouse (code, cell\n    \"relationship between trial correctness and reward non-locally represented\"). Paired reward\n    is the choice port on the same side under match-to-sample. Readings, (a) per reward\n    identity, paired reward on correct against incorrect trials and unpaired reward on correct\n    against incorrect; (b) the code's, the trial's destination port (paired on correct,\n    unpaired on incorrect) correct against incorrect, and the non-destination port likewise.\n    Two-sided paired t-tests (or Wilcoxon by normality). Reproduced under a reading when (a)\n    paired is higher on correct and unpaired higher on incorrect trials, or (b) the\n    destination share is higher on correct trials and the non-destination share differs in the\n    direction the Results imply, each at p < 0.05.\n- id: fig5l-choice-reward-paired\n  statement: >-\n    When mice paused at the choice reward, nonlocal coding was more likely to represent the\n    paired sample reward on correct trials, but was equally likely to represent the paired and\n    unpaired sample rewards on incorrect trials.\n  source: Results, Nonlocal content represents task-relevant information, paragraph 2; Figure 5k,l\n  quote: >-\n    Similarly, when mice paused at the choice reward, they were more likely to represent the\n    paired sample reward on correct trials, although they were equally likely to represent the\n    paired and unpaired sample rewards on incorrect trials (Fig. 5k,l ).\n  statistics:\n  - about: paired reward\n    test: Wilcoxon signed rank test\n    statistic: W = 3\n    p: 0.0024\n    n: 12 mice\n  - about: unpaired reward\n    test: two-sided paired t-test\n    statistic: t(11) = -0.3\n    p: 0.8\n    n: 12 mice\n  criterion: >-\n    Nonlocal bouts at the choice reward, days 1 to 10, as fig5j-sample-reward-paired with the\n    sample ports. The code uses all bouts at the choice reward (its inbound filter is commented\n    out); inbound bouts only is a reading. Readings for paired and unpaired as in\n    fig5j-sample-reward-paired. Reproduced under a reading when the first test is higher on\n    correct trials with p < 0.05 and the second has p >= 0.05.\n- id: ed9ab-paired-stable-days\n  statement: The likelihood of representing the paired reward did not detectably change over days.\n  source: Results, Nonlocal content represents task-relevant information, paragraph 2; Extended Data Fig. 9a,b\n  quote: >-\n    The likelihood of representing the paired reward did not detectably change over days\n    (Extended Data Fig. 9a,b ).\n  statistics:\n  - about: at the sample reward, paired choice reward\n    test: one-way repeated measures ANOVA\n    statistic: F(9,54) = 1.8\n    p: 0.094\n  - about: at the choice reward, paired sample reward\n    test: one-way repeated measures ANOVA\n    statistic: F(9,54) = 1.5\n    p: 0.16\n  depends_on:\n  - fig5j-sample-reward-paired\n  criterion: >-\n    A claim of absence. Correct trials, days 1 to 10, duration-weighted percent paired reward\n    per mouse and day; pingouin rm_anova over days (code, cell \"%nlc decoding to rewards at\n    reward locations does not change over days\"; the df 9, 54 imply 7 mice with all days).\n    Reproduced when both have p >= 0.05.\n- id: ed9cd-nonmatch-paired\n  statement: >-\n    On nonmatch-to-sample days, when the associated reward was flipped, nonlocal coding at the\n    sample and choice rewards preferentially represented the newly paired reward on correct\n    trials.\n  source: Results, Nonlocal content represents task-relevant information, paragraph 2; Extended Data Fig. 9c,d\n  quote: >-\n    Furthermore, this relationship held during the nonmatch-to-sample version of the task: when\n    the associated reward was flipped, mice preferentially represented the newly associated\n    reward (Extended Data Fig. 9c,d ).\n  statistics:\n  - about: at the sample reward, paired reward\n    test: two-sided paired t-test\n    statistic: t(10) = 2.7\n    p: 0.021\n    n: 11 mice\n  - about: at the sample reward, unpaired reward\n    test: two-sided paired t-test\n    statistic: t(10) = -1.2\n    p: 0.24\n    n: 11 mice\n  - about: at the choice reward, paired reward\n    test: two-sided paired t-test\n    statistic: t(10) = 4.0\n    p: 0.0025\n    n: 11 mice\n  - about: at the choice reward, unpaired reward\n    test: two-sided paired t-test\n    statistic: t(10) = -1.6\n    p: 0.14\n    n: 11 mice\n  depends_on:\n  - fig5j-sample-reward-paired\n  criterion: >-\n    As fig5j and fig5l on days 11 to 20, with the paired port now on the opposite side.\n    Readings as in fig5j-sample-reward-paired. Reproduced when both paired-reward tests are\n    higher on correct trials with p < 0.05 and both unpaired-reward tests have p >= 0.05;\n    partially reproduced when the two paired tests hold.\n- id: ed9e-center-pauses\n  statement: >-\n    Mice were more likely to pause in the center arm before or after a correct choice than an\n    incorrect one.\n  source: Results, Nonlocal content represents task-relevant information, paragraph 2; Extended Data Fig. 9e\n  quote: >-\n    while mice were more likely to pause in the center arm before or after making a correct\n    choice than an incorrect choice (Extended Data Fig. 9e )\n  statistics:\n  - about: outbound\n    test: two-sided paired t-test\n    statistic: t(11) = -2.6\n    p: 0.023\n    n: 12 mice\n  - about: inbound\n    test: Wilcoxon signed rank test\n    statistic: W = 1\n    p: 0.00098\n    n: 12 mice\n  criterion: >-\n    Per mouse, the fraction of outbound and of inbound center-arm passes with an immobility bout,\n    for correct and incorrect trials, days 1 to 10. The legend's \"likelihood of pausing\" is\n    read as this fraction of passes; the fraction of trials with a pause is the same count when\n    each trial has one pass. Paper's tests. Reproduced when both are higher on correct trials\n    with p < 0.05. The negative t for outbound is read as incorrect minus correct.\n- id: ed9fg-center-no-destination\n  statement: >-\n    In the center arm, nonlocal coding did not preferentially represent the past or future\n    reward on correct against incorrect trials.\n  source: Results, Nonlocal content represents task-relevant information, paragraph 2; Extended Data Fig. 9f,g\n  quote: >-\n    they did not preferentially represent their past or future reward destinations there\n    (Extended Data Fig. 9f,g )\n  statistics:\n  - about: outbound, paired choice reward\n    test: Wilcoxon signed rank test\n    statistic: W = 35\n    p: 0.79\n    n: 12 mice\n  - about: outbound, unpaired choice reward\n    test: Wilcoxon signed rank test\n    statistic: W = 38\n    p: 0.97\n    n: 12 mice\n  - about: outbound, paired sample reward\n    test: Wilcoxon signed rank test\n    statistic: W = 25\n    p: 0.30\n    n: 12 mice\n  - about: outbound, unpaired sample reward\n    test: two-sided paired t-test\n    statistic: t(11) = -0.8\n    p: 0.44\n    n: 12 mice\n  - about: inbound, paired sample reward\n    test: two-sided paired t-test\n    statistic: t(11) = 0.06\n    p: 0.96\n    n: 12 mice\n  - about: inbound, unpaired sample reward\n    test: Wilcoxon signed rank test\n    statistic: W = 32\n    p: 0.62\n    n: 12 mice\n  - about: inbound, paired choice reward\n    test: Wilcoxon signed rank test\n    statistic: W = 32\n    p: 0.62\n    n: 12 mice\n  - about: inbound, unpaired choice reward\n    test: Wilcoxon signed rank test\n    statistic: W = 38\n    p: 0.97\n    n: 12 mice\n  criterion: >-\n    A claim of absence. Nonlocal bouts in the center arm on outbound and inbound passes, days 1\n    to 10, duration-weighted percent decoded at each of the four rewards per mouse, correct\n    against incorrect, the paper's eight tests. Reproduced when all eight have p >= 0.05;\n    partially reproduced when at least six do.\n- id: fig5m-more-nonlocal-after-correct\n  statement: >-\n    At the choice reward, nonlocal content was higher after correct than after incorrect trials\n    over the match-to-sample days, and this bias was stronger on the first nonmatch-to-sample\n    day.\n  source: Results, Nonlocal content represents task-relevant information, paragraph 3; Figure 5m,n\n  quote: >-\n    When mice paused at the choice reward after making a correct choice, they were more likely to\n    have nonlocal representations than if they made an incorrect choice (Fig. 5m ).\n  statistics:\n  - about: all match-to-sample days\n    test: Wilcoxon signed rank test\n    statistic: W = 0\n    p: 0.00049\n    n: 12 mice\n  - about: first nonmatch-to-sample day\n    test: two-sided paired t-test\n    statistic: t(10) = 3.1\n    p: 0.015\n    n: 11 mice\n  criterion: >-\n    All immobility bouts on inbound trials at the choice reward (code, cell \"Task rule change\"),\n    percent nonlocal content per bout; days 1 to 10, and day 11 separately. Duration matching\n    is open, with readings (a) as the legend says, incorrect-trial bouts sampled to match the\n    durations of correct-trial bouts; (b) as the code does, for each incorrect-trial bout the\n    correct-trial bout of the same mouse nearest in duration. Per mouse means, the paper's tests.\n    Reproduced under a reading when both comparisons are higher after correct trials with p <\n    0.05; partially reproduced when the match-day comparison holds alone.\n- id: fig5m-logistic-accuracy\n  statement: >-\n    The amount of nonlocal coding at the choice reward predicted whether the trial had been\n    correct with 55.8 ± 0.04% accuracy over match-to-sample days and 78.8 ± 0.2% on the first\n    nonmatch-to-sample day.\n  source: Results, Nonlocal content represents task-relevant information, paragraph 3\n  quote: >-\n    The amount of nonlocal coding predicted whether the choice had been correct with 55.8 ±\n    0.04% accuracy ... and predicted whether the trial had been correct or incorrect with 78.8 ±\n    0.2% accuracy\n  expected:\n  - quantity: test accuracy, match-to-sample days\n    value: 55.8\n    tolerance: 5.58\n    unit: percent\n  - quantity: test accuracy, first nonmatch-to-sample day\n    value: 78.8\n    tolerance: 7.88\n    unit: percent\n  depends_on:\n  - fig5m-more-nonlocal-after-correct\n  criterion: >-\n    Methods, Statistics, last paragraph, and code (cell \"does % nlc ... predict % correct?\"):\n    the duration-matched bouts of fig5m-more-nonlocal-after-correct; logistic regression\n    (sklearn defaults) on animal identity and percent nonlocal content; 80/20 split, classes\n    balanced in train and test by keeping as many correct as incorrect; 1,000 random splits;\n    mean accuracy. The printed ± values are s.e.m. over 1,000 random splits, too narrow to\n    judge a rerun with new splits, so the tolerance is 10%. Reproduced when both are within\n    tolerance under one matching reading; partially reproduced when the first nonmatch day\n    exceeds the match days and both exceed 50%.\n- id: ed10-bayesian-replication\n  statement: >-\n    With a naive Bayesian decoder, the key findings replicate in direction (nonlocal coding\n    during immobility, local cells equally active, decoded-position cells more active, less\n    MEC-CA1 agreement during nonlocal coding, paired reward preference on correct trials),\n    with minor differences in significance.\n  source: Results, Nonlocal content represents task-relevant information, paragraph 4; Extended Data Fig. 10\n  quote: >-\n    All effect directions were replicated across the two decoding approaches and underlying\n    distributions were qualitatively similar, with minor differences in statistical\n    significance.\n  statistics:\n  - about: active cells with fields at the animal's position, local against nonlocal\n    test: two-sided paired t-test\n    statistic: t(11) = -1.11\n    p: 0.29\n    n: 12 mice\n  - about: animal's position against decoded position cells\n    test: two-sided paired t-test\n    statistic: t(11) = -4.95\n    p: 0.00058\n    n: 12 mice\n  - about: decoded position against both\n    test: two-sided paired t-test\n    statistic: t(11) = 13.4\n    p: 1.0e-7\n    n: 12 mice\n  - about: MEC and CA1 identical position bins\n    test: Wilcoxon signed rank test\n    statistic: W = 0\n    p: 0.031\n    n: 6 mice\n  - about: decoded locations at the sample reward\n    test: Friedman test\n    statistic: F(3.8, 42.2) = 11.6\n    p: 0.000004\n    n: 12 mice\n  - about: decoded locations at the choice reward\n    test: Friedman test\n    statistic: F(3.8, 42.2) = 17.8\n    p: 3.42e-8\n    n: 12 mice\n  - about: at the sample reward, paired reward\n    test: Wilcoxon signed rank test\n    statistic: W = 10\n    p: 0.04\n    n: 12 mice\n  - about: at the sample reward, unpaired reward\n    test: two-sided paired t-test\n    statistic: t(11) = -1.8\n    p: 0.09\n    n: 12 mice\n  - about: at the choice reward, paired reward\n    test: Wilcoxon signed rank test\n    statistic: W = 3\n    p: 0.0024\n    n: 12 mice\n  - about: at the choice reward, unpaired reward\n    test: Wilcoxon signed rank test\n    statistic: W = 29\n    p: 0.47\n    n: 12 mice\n  depends_on:\n  - fig3c-decoded-cells-dominate\n  - fig4c-mec-ca1-same-position\n  - fig5j-sample-reward-paired\n  - fig5l-choice-reward-paired\n  criterion: >-\n    Naive Bayesian decoder as in Methods (ref. 48; 100-ms bins summed over a 1-s sliding window,\n    trained on movement; Neural_Decoding NaiveBayesDecoder in the code), nonlocal at > 20 cm,\n    then the analyses of fig3b, fig3c, fig4c, fig5dh, fig5j and fig5l. Reproduced when every\n    effect has the direction the main decoder's claim reports and at least 7 of the 10 tests\n    match the paper's significance at 0.05; partially reproduced when the directions hold\n    and fewer tests match.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/jones-2026.yaml paper/10.1038-s41593-026-02232-0.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "—\|rather" claims/jones-2026.yaml; python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/jones-2026.yaml'))
import re
lines=open('claims/jones-2026.yaml').read().split('\n')
for i,l in enumerate(lines,1):
    m=re.match(r'^\s*-?\s*[a-z_]+: (.*)$',l)
    if m and not m.group(1).startswith(('>','"',"'")) and ': ' in m.group(1): print(i,l)
print(len(d['claims']), sum('statistics' in c for c in d['claims']), sum('criterion' in c for c in d['claims']), sum('expected' in c for c in d['claims']))
E
```

```
50 32 50 11
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jones-2026.yaml",
 "old_string": "    Two-sided paired t-tests (or Wilcoxon by normality). Reproduced under a reading when (a)\n    paired is higher on correct and unpaired higher on incorrect trials, or (b) the\n    destination share is higher on correct trials and the non-destination share differs in the\n    direction the Results imply, each at p < 0.05.",
 "new_string": "    Two-sided paired t-tests (or Wilcoxon by normality). Reproduced under a reading when (a)\n    paired is higher on correct and unpaired higher on incorrect trials, or (b) both the\n    destination and the non-destination shares are higher on correct trials (the signs of the\n    two reported t values, with the code's order of correct minus incorrect), each at p <\n    0.05."
}
```

```
The file claims/jones-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/jones-2026.yaml paper/10.1038-s41593-026-02232-0.txt; grep -n "3.0 × 10 −6\|2.0 × 10 −6" paper/10.1038-s41593-026-02232-0.txt | head -2 | cut -c1-80; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/jones-2026.yaml` with 50 claims. The quote check passes, with one exception: two p-values it could not find by itself, which I checked by reading the text.

**What I read**
- **Paper:** the version of record, open access (PMC13107481, the text as served by Europe PMC). That covers the main text, the Fig. 1–5 legends, Methods, the Extended Data Fig. 1–10 legends, and the Data and Code availability statements. There was no PDF, so I read no figure images.
- **Supplement:** only the captions are in the text, not the tables themselves.
- **Code:** github.com/emilyasterjones/AeryJones_2025 at commit dfbbde1. This includes the Yggdrasil package and the extraction and figures notebooks. The code settled the decoder setup, how distance is measured along the track, how local and nonlocal bouts and the fragmented exclusion are defined, the per-mouse tests, the shuffles, the field detection and which days each figure uses.

**Counts**
- 50 claims, all with quotes, none `inferred`.
- 32 claims carry statistics (82 values), 11 carry expected values, and all 50 have criteria.
- `claims_check` still exits non-zero on two values: P = 3.0 × 10⁻⁶ and 2.0 × 10⁻⁶ (Fig. 5e,f). Both are printed that way in the text; the checker doesn't recognise the trailing ".0".
- Tolerances use the paper's ± (s.e.m.) as the protocol asks, with a 10% band counting as a partial reproduction. The two logistic-regression accuracies and one ED5f percentage use 10% instead, because their printed ± values are too narrow to use.

**Details the paper leaves open, and the readings named**
- **Fig. 2f–h numbers:** days 1–20 (code) or 1–10, with fragmented bins included (code) or excluded.
- **Fig. 4c, "identical position bins":** the same 2-cm decoder bin, or the code's per-session 26×26 histogram diagonal.
- **Fig. 4e–g co-firing:**
  - Methods: a 1–10 ms window, with CA1 spikes shuffled into random immobility bouts.
  - Code: a single 10-ms correlogram bin, with spikes shuffled within the same condition's bouts.
- **Fig. 5j/l, paired against unpaired:**
  - By reward identity.
  - Or by the code's destination/non-destination construction.
  - Fig. 5l also allows all choice-reward bouts (code) or inbound bouts only.
- **Fig. 5m duration matching:** the legend samples incorrect bouts to match correct ones; the code takes the nearest-duration correct bout for each incorrect one.
- **Fig. 5d–h chance lines:** the Methods' /210 values, with the code's /230 values as a variant.
- **Smaller open details:**
  - Fig. 3g depth bins.
  - ED5f shuffle percentile.
  - ED7f gamma z-scoring.
  - ED1b days.
  - ED3d denominator.
  - The behavioural claims (Fig. 1b,d, ED1d, ED3b, Fig. 3d,e), where the paper reports no test. There I applied the paper's general statistics rule and said so.

**Inconsistencies in the paper and code, noted in the claims**
- ED6g: the Results say SWRs with nonlocal content are longer, but the legend gives p = 0.24.
- ED5d: the legend says "any non-local vs only non-local"; I followed the Results, which say "only local".
- ED4b prints the same statistics as Fig. 3c.
- The code's spike-removal step for Fig. 3d,e loads a file named "_shuffledspikes", which looks like a slip; I followed the legend.

**Missing from the paper**
- **Supplementary Tables 1–3** (sessions and cells per mouse, all post hoc pairwise comparisons, all shuffled-decoder comparisons). Because of this, `fig5dh-rewards-overrepresented`, `fig5-opposite-side-reward`, `shuffle-model-controls` and the post hoc parts of `fig3fg-ventral-recruitment` and `fig5bc-location` have no pairwise statistics. For `fig5-opposite-side-reward` I wrote the paper's post hoc method into the criterion instead.
- **The source data files.**
- **The depth of the MEC dorsal border per mouse** (Fig. 3f,g) appears only in the code (`border_dict`), not in the text.

No claim uses outside data. Nothing was committed.

## End of run

40 turns, 8 minutes, $4.27 at API prices, result: success.
