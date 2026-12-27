# ciliberti-2018 · claims · run 48172960455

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

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml | head -150; wc -l claims/fouke-2025.yaml paper/*; head -30 paper/10.7554-elife.36275.txt; cat paper/hc-19.data-description.txt | head -60; cat papers/datasets/ciliberti-2018.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.36275.txt",
 "offset": 30,
 "limit": 300
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 150,330p claims/fouke-2025.yaml
```

```
data: with_labels
  depends_on:
  - stimulus-code-link
  criterion: For each fish, the mean of its median angular velocities for the rightward
    stimuli (right, forward right, backward right) minus the mean for the leftward stimuli
    (left, forward left, backward left). Reproduced when this difference is greater than zero
    in each species by a one-sided Wilcoxon signed-rank test at p < 0.05; partially reproduced
    when it holds in one species only. The per-stimulus species medians are reported as well.
- id: fig1h-zf-higher-angular-acceleration
  statement: Across directional stimuli ZF have higher angular acceleration than DC, and the
    distributions of the two species differ for every stimulus.
  source: Results, Optic flow induces angular matching and turns in DC, paragraph 2; Figure 1H
    (Kruskal-Wallis test with Bonferroni correction)
  quote: Across directional stimuli, ZF maintained higher angular acceleration than DC
  statistics:
  - test: Kruskal-Wallis test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
  data: with_labels
[... 152 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.36275.txt",
 "offset": 330,
 "limit": 545
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Full text with Methods is present (no PDF; one cell of Table 1 is garbled). Now the code.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/elifesciences-publications/Ciliberti_Elife2018_RealTimeReplay ana 2>&1 | tail -2; cd ana && git log -1 --format='%H %cd' && find . -type f -not -path './.git/*' | head -80
```

```
d29a41115b0c08d41f2c8ebec0dbf55dddd21877 Mon Oct 22 17:21:18 2018 +0200
./falcon/io/__init__.py
./falcon/io/deserialization.py
./falcon/__init__.py
./.gitignore
./onlinereplay/encoding_decoding/config_file.py
./onlinereplay/encoding_decoding/generate_model.py
./onlinereplay/encoding_decoding/decode_with_existing_model.py
./onlinereplay/encoding_decoding/compression_on_replay_decoding_config.py
./onlinereplay/encoding_decoding/compression_on_replay_decoding.py
./onlinereplay/encoding_decoding/decoding_error_degraded.py
./onlinereplay/encoding_decoding/decode_with_existing_model_config.py
./onlinereplay/encoding_decoding/decoding_error_degraded_config_file.py
./onlinereplay/encoding_decoding/config_file_decoding.py
./onlinereplay/encoding_decoding/generate_posteriors_candidates.py
./onlinereplay/prepare_dataset/config_file.py
./onlinereplay/prepare_dataset/preprocess_behavior_localize.py
./onlinereplay/prepare_dataset/linearization.py
./onlinereplay/prepare_dataset/extract_behavior.py
./onlinereplay/prepare_dataset/preprocess_behavior_localize_config.py
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ana && wc -l onlinereplay/replay_identification/*.py onlinereplay/replay_identification/*/*.py && cat README* 2>/dev/null | head -50
```

```
0 onlinereplay/replay_identification/__init__.py
   461 onlinereplay/replay_identification/detection_performance.py
     0 onlinereplay/replay_identification/offline_replay_identification/__init__.py
   574 onlinereplay/replay_identification/offline_replay_identification/characterize_detections.py
    65 onlinereplay/replay_identification/offline_replay_identification/characterize_detections_config.py
    33 onlinereplay/replay_identification/offline_replay_identification/config_file.py
    48 onlinereplay/replay_identification/offline_replay_identification/config_file_extract_measurements.py
   145 onlinereplay/replay_identification/offline_replay_identification/detect_candidate.py
   446 onlinereplay/replay_identification/offline_replay_identification/extract_measurements_and_plot.py
   162 onlinereplay/replay_identification/offline_replay_identification/ttl_burst_cc.py
    23 onlinereplay/replay_identification/offline_replay_identification/ttl_burst_cc_config.py
   257 onlinereplay/replay_identification/offline_replay_identification/validate_detection_load_ref.py
     0 onlinereplay/replay_identification/online_replay_content_identification/__init__.py
   102 onlinereplay/replay_identification/online_replay_content_identification/binsize_history_fromoffline.py
    19 onlinereplay/replay_identification/online_replay_content_identification/binsize_history_fromoffline_config.py
    36 onlinereplay/replay_identification/online_replay_content_identification/build_simulator_config.py
    56 onlinereplay/replay_identification/online_replay_content_identification/config_file_nodecoding.py
   210 onlinereplay/replay_identification/online_replay_content_identification/consistency_undersampling.py
    31 onlinereplay/replay_identification/online_replay_content_identification/consistency_undersampling_config.py
   255 onlinereplay/replay_identification/online_replay_content_identification/demo_algorithm_single_event.py
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ana/onlinereplay/replay_identification && cat detection_performance.py offline_replay_identification/detect_candidate.py offline_replay_identification/config_file.py
```

```
# -*- coding: utf-8 -*-
"""
Created on Mon Sep 26 12:36:42 2016

@author: davide
"""

from __future__ import division
import numpy as np
from matplotlib import pyplot as plt
        

class PerformanceMeterJoint():
    
    def __init__( self, n_contents, candidate_events, arm_max_bias_matrix, bZ_matrix,\
                 lfs_matrix, rZ_matrix, min_bias_score=None, min_lf_score=None,\
                 min_duration_joint=None, min_sequence_score=None ):
        
        self.n_contents = n_contents
        self.n_events = np.shape(arm_max_bias_matrix)[0]
[... 621 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ana/onlinereplay/replay_identification/offline_replay_identification && cat characterize_detections_config.py config_file_extract_measurements.py ttl_burst_cc_config.py && cat characterize_detections.py
```

```
<persisted-output>
Output too large (34.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/89c2f736-966c-414b-adb8-cfbe6402e4df/tool-results/brdsd5gnj.txt

Preview (first 2KB):
#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Mon May  8 17:32:17 2017

@author: davide
"""

from os.path import join


analysis_root = "[removed: a home directory path]/Dropbox/Davide/Replay_Analysis"

#preprocessed_root = "[removed: a home directory path]/Data/RealTimeReplayDetection/FK005/PreprocessedDatasets"
#dataset_month_year = "2016_01_"
#days = ( 24,25, 26 )
[... 44 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/89c2f736-966c-414b-adb8-cfbe6402e4df/tool-results/brdsd5gnj.txt",
 "offset": 60,
 "limit": 560
}
```

```
60	nbins = 500 # for cumulative distribution
61	
62	plot = False
63	
64	export_yaml_variables = False
65	yaml_filepath = "[removed: a home directory path]/Dropbox/Davide/Replay_Analysis/variables.yaml"
66	# -*- coding: utf-8 -*-
67	"""
68	Created on Thu Mar 12 16:47:03 2015
69	
70	@author: davide
71	"""
72	from os.path import dirname, join, split
73	
74	path_to_environment =\
75	"[removed: a home directory path]/Data/RealTimeReplayDetection/FM009/dataset_2017_08_23/2017-08-23_09-42-01/falcon/encodingmodel_precomputations/23_08_2017/environment"
76	path_to_preprocessed_dataset = \
77	"[removed: a home directory path]/Data/RealTimeReplayDetection/FM009/PreprocessedDatasets/dataset_2017_08_23_sleep/2017-08-23_09-42-01.hdf5"
78	path_to_eventdata =\
79	"[removed: a home directory path]/Data/RealTimeReplayDetection/FM009/dataset_2017_08_23/2017-08-23_09-42-01/falcon/output/sleep2/20170823_105721/sink_replay/sink_replay.0_replayidentifier.events.0.yaml"
[... 540 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ana/onlinereplay && sed -n 619,700p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/89c2f736-966c-414b-adb8-cfbe6402e4df/tool-results/brdsd5gnj.txt; grep -n "def \|percentile\|chi\|mcc\|sqrt\|fisher\|arctanh" support_replay_analysis/tools.py | head -80
```

```
"rest" : {
                       "all_bursts" : {
                           "absolute" : {"median" : to_yaml( np.nanmedian( absolute_latencies_sleep )*1e3, u='ms'),
                                         "ci90" : to_yaml( ci90( absolute_latencies_sleep*1e3 ) )},
                           "relative" : {"median" : to_yaml( np.nanmedian( relative_latencies_sleep )*100, u='%'),
                                         "ci90" : to_yaml( ci90( relative_latencies_sleep )*100 )} },
                       "long_bursts" : {
                           "absolute" : {"median" : to_yaml( np.nanmedian( absolute_latencies_sleep[long_bursts_mask_sleep] )*1e3, u='ms'),
                                         "ci90" : to_yaml( ci90( absolute_latencies_sleep[long_bursts_mask_sleep] )*1e3 )},
                           "relative" : {"median" : to_yaml( np.nanmedian( relative_latencies_sleep[long_bursts_mask_sleep]*100 ), u='%'),
                                         "ci90" : to_yaml( ci90( relative_latencies_sleep[long_bursts_mask_sleep] )*100 )} },
                       "replay_bursts" : {
                           "absolute" : {"median" : to_yaml( np.nanmedian( absolute_latencies[has_replay_sleep] )*1e3, u='ms'),
                                         "ci90" : to_yaml( ci90( absolute_latencies[has_replay_sleep] )*1e3 )},
                           "relative" : {"median" : to_yaml( np.nanmedian( relative_latencies[has_replay_sleep] )*100, u='%'),
                                         "ci90" : to_yaml( ci90( relative_latencies[has_replay_sleep] )*100 )} },
                       "long_replay_bursts" : {
                           "absolute" : {"median" : to_yaml( np.nanmedian( absolute_latencies[long_replay_bursts_mask_all*in_sleep] )*1e3, u='ms'),
                                         "ci90" : to_yaml( ci90( absolute_latencies[long_replay_bursts_mask_all*in_sleep] )*1e3 )},
                           "relative" : {"median" : to_yaml( np.nanmedian( relative_latencies[
[... 143 more lines not kept]
```

**Agent**

Code read so far: the "90% CI" for latencies is the 5th–95th percentile of latencies (spread, not a CI of the median). Checking the remaining analysis scripts.

**Agent calls Bash**

```bash
cd $TMPDIR/ana/onlinereplay && sed -n 1,162p replay_identification/offline_replay_identification/ttl_burst_cc.py; grep -rn "chi2\|chisquare\|norm.sf\|norm.cdf\|arctanh\|fisher" --include=*.py . | head -20
```

```
#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Mon Dec 18 12:26:58 2017

@author: davide
"""

from __future__ import division
import numpy as np
from os import listdir
from os.path import join, isfile, dirname
import cPickle as pickle
import natsort
import seaborn
from matplotlib import pyplot as plt
from fklab.io import neuralynx as nlx
from fklab.io.preprocessed_data import read_dataset
import support_replay_analysis.tools as tools
from neuronpy.util.spiketrain import coincident_spikes_correlogram
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ana/onlinereplay && sed -n 417,500p support_replay_analysis/tools.py; sed -n 149,300p support_replay_analysis/tools.py; sed -n 860,895p support_replay_analysis/tools.py
```

```
def compute_bias( posteriors, content_nodes, arm=None ):
    '''
    posteriors: nxm matrix,
        n = # time bins
        m = # position bins
    content_nodes: k x 2 matrix,
        k = # contents
        content_nodes[i,0] = index 1st position bin content i
        content_noeds[i,1] = index last postion bin content i
    '''
    
    n_time_bins = np.shape( posteriors )[0]
    n_contents = len(content_nodes)
    
    b = [np.sum( posteriors[:, content_nodes[i][0]:content_nodes[i][1]] )/n_time_bins for i in range(n_contents)]
    if arm == None:
        bias = np.max(b)
    else:
        bias = b[arm]
    f = 1/n_contents
[... 253 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ana/onlinereplay/replay_identification/offline_replay_identification && grep -n "latenc\|online_content\|contains\|first\|ttl" validate_detection_load_ref.py | head -50; grep -n "latenc\|online_content\|lockout\|sharp\|consist\|n_bins\|history" ../online_replay_content_identification/simulator.py | head -50
```

```
105:replay_ttl_times = all_events.time[all_events.eventstring == config.replay_string]
107:falcon_added_latencies_ms = np.array([ tools.nearest_diff(detection_times_replay_identifier, v)\
108:    for v in replay_ttl_times ]) * 1e3
109:print("\nMax added latency = {0:.2f} ms") .format(falcon_added_latencies_ms.max())
110:n_ttl = len(replay_ttl_times)
111:ret_contains = candidate.contains( replay_ttl_times )
112:replay_ttl_to_candidate = tools.seg_indices( ret_contains[0], ret_contains[1] )
113:latencies_ms_per_candidate = [ 1e3*(replay_ttl_times[el[0]] - candidate[i].start)[0]\
114:    if el[0]!=-1 else np.NaN for i, el in enumerate(ret_contains[2])]
115:ttl_content = np.array( [ detected_content_replay_identifier[\
116:    np.argmin( np.abs(detection_times_replay_identifier - ttl_time ) )] - 1\
117:    for ttl_time  in replay_ttl_times ], dtype='int' )    
119:n_detections_in_candidate = sum( candidate.contains( replay_ttl_times )[1] )
121:    .format(n_detections_in_candidate / n_ttl * 100))
138:idx_unique_ttl = 0
240:    if not np.isnan( latencies_ms_per_candidate[j] ):
241:        temp = ttl_content[np.array(replay_ttl_to_candidate) == j]
242:        online_content = temp[0] # exclude secondary detections of the same event
244:            plt.vlines( latencies_ms_per_candidate[j],\
245:                adjusted_grid[new_content_nodes[online_content, 0]],\
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ana/onlinereplay/replay_identification/online_replay_content_identification && grep -rn "lockout\|thr\|half\|range\|linspace\|arange" playback_fromoffline_config.py playback_config.py build_simulator_config.py detectability_undersampling_config.py binsize_history_fromoffline_config.py | head -40; sed -n 120,140p simulator.py
```

```
playback_fromoffline_config.py:25:half_integration_window = 6
playback_fromoffline_config.py:31:    mua_thr_experiment = 2.5
playback_fromoffline_config.py:32:    pkns_thr_experiment = 0.5
playback_fromoffline_config.py:35:    mua_thr_experiment = 3.
playback_fromoffline_config.py:36:    pkns_thr_experiment = 0.65
playback_fromoffline_config.py:38:mua_params = ( pkns_thr_experiment, np.arange( 0, 12.25, 0.25 ) )
playback_fromoffline_config.py:39:peakiness_params = ( mua_thr_experiment, np.arange( 0, 1.05, 0.05 ) )
playback_config.py:18:half_integration_window = 6
playback_config.py:24:    mua_thr_experiment = 2.5
playback_config.py:25:    pkns_thr_experiment = 0.5
playback_config.py:28:    mua_thr_experiment = 3.
playback_config.py:29:    pkns_thr_experiment = 0.65
playback_config.py:31:mua_params = ( pkns_thr_experiment, np.arange( 0, 12.25, 0.25 ) )
playback_config.py:32:peakiness_params = ( mua_thr_experiment, np.arange( 0, 1.05, 0.05 ) )
build_simulator_config.py:30:"[removed: a home directory path]/Dropbox/Davide/Replay_Analysis/playback/simulators - new_datasets/half_win_" + str(HALF_INTEGRATION_WINDOW)
build_simulator_config.py:34:PEAKINESS_thr = 0.5
build_simulator_config.py:35:PEAKINESS_HISTORY_AVG_thr = 0.5 # 0.65(start value)
detectability_undersampling_config.py:13:"[removed: a home directory path]/Dropbox/Davide/dataset_2017_08_24_prerun/model_2.0_threshold"
binsize_history_fromoffline_config.py:20:half_integration_window = 6
        print "computing MUA avg..."
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ana/onlinereplay/replay_identification/online_replay_content_identification && sed -n 155,215p simulator.py; grep -n "mua_avg\|std\|mean" simulator.py | head
```

```
def compute_performance( self, performance_meter_joint, thresholds, lockout=0.1 ):
        '''
        thresholds = [ MUA_THR, PEAKINESS_THR, PEAKINESS_HISTORY_AVG_THR ]
        
        apply_lockout to filter out close-in-time non-burst detections like in experimental conditions
        
        For detections during burst (candidate) only the first one is considered
        independently of the lockout
        '''
        mua_thr = thresholds[0]
        peakiness_thr = thresholds[1]
        peakiness_hist_avg_thr = thresholds[2]
        
        mua_thr_replay = self.mua_encoding.mean() + mua_thr * self.mua_encoding.std()
    
        high_mua = self.mua_avg > mua_thr_replay
        high_pkns = self.peakiness > peakiness_thr
        high_pkns_havg = self.peakiness_avg > peakiness_hist_avg_thr
        
        detections = high_mua * high_pkns * high_pkns_havg * self.content_consistency
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,170p paper/hc-19.data-description.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Paper and code read. Now checking the schema used by a recent CRCNS claims file, then writing.

**Agent calls Bash**

```bash
head -60 claims/grosmark-2016.yaml; grep -l "archive: crcns" claims/*.yaml | head; grep -h "^[a-z_]*:" claims/*.yaml | sort | uniq -c | sort -rn | head -20; grep -h "^  [a-z_]*:" claims/*.yaml | sort | uniq -c | sort -rn | head -30
```

```
# Claims for Grosmark & Buzsaki (2016), Science 351:1440-1443, doi:10.1126/science.aad1935,
# across its two datasets, DANDI 000044 and CRCNS hc-11 (doi:10.6080/K0862DC5).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-25,
# protocol as stated in docs/protocol.md (version pilot-19, Reader).
#
# Text read: the NIH author manuscript in PubMed Central (PMC4919122), as supplied under paper/
# (main text and the legends of Figures 1 to 4), with its supplement (Materials and Methods,
# Figures S1 to S22 with legends, references; PDF from PMC, text by PyMuPDF). This is the author
# manuscript, not the version of record. The images of the main Figures 1 to 4 are not under
# paper/, so numbers and significance marks printed only inside those panels are not recorded.
# Supplementary figure pages were rendered from the supplement PDF to read values printed only in
# panel titles (Figures S5, S6, S9, S14, S16 to S19); those values are marked as read from a
# panel, and the quote checker cannot find their p-values in the text. The paper links no
# analysis code ("Spike and LFP data are available at CRCNS.org"); none was read.
#
# Datasets. The DANDI 000044 and CRCNS hc-11 descriptions both name this paper and describe the
# same eight sessions in four rats (PRE, MAZE and POST concatenated per session), with spikes,
# LFP, EMG and accelerometer, and tracked position; the hc-11 descriptor also lists spike
# waveforms and features. Every claim below rests on the paper's own recordings and lists both
# folders; which of them holds a given variable (for instance the spike features of
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
head -30 claims/jadhav-2016.yaml; grep -n "^dataset\|^  archive\|^  id\|^paper\|code:\|^code" claims/jadhav-2016.yaml | head; sed -n 1,60p tools/claims_check.py
```

```
# Claims for Jadhav, Rothschild, Roumis & Frank (2016), Neuron 90:113-127, on CRCNS data set
# hc-28 (doi:10.6080/K02N50G9).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-08,
# protocol as stated in docs/protocol.md (version pilot-13, Reader).
#
# Text read: the version of record with its Supplemental Information, as supplied under paper/
# (PyMuPDF text of the journal PDF, 43 pages): Results, Discussion, Experimental Procedures, the
# legends of Figures 1 to 8 and S1 to S7, Tables S1 to S3 and the Supplemental Experimental
# Procedures. The extracted text prints minus signs and some symbols as a replacement character,
# so "p < 10-11" appears as "p < 10?11"; such values were read in context. The PDF could not be
# rendered in this run, so no value was read from a figure; values shown only in figures (the
# ensemble-size groups of Figure 6E, the bars of Figures 5F, 6E and 8D) are not recorded.
#
# Code read: none. The paper links no code; it says only that analyses used custom Matlab
# routines. Methods details therefore come from the Experimental Procedures and the
# Supplemental Experimental Procedures, and the details they leave open are named in each
# criterion with the readings the text allows.
#
# Data the paper used. Six male Long Evans rats, three on a W-track spatial alternation task and
# three on a Y-track auditory cue-guided task, 8 to 12 days of training, 2 to 4 run sessions of
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 95,110p claims/jadhav-2016.yaml; python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"
```

```
# - Tests. Nonparametric throughout unless noted ("rank-sum" is Wilcoxon rank-sum); values are
#   mean +- SEM; for comparisons among SWR-excited, SWR-inhibited and SWR-unmodulated cells the
#   threshold is p < 0.01 (SEP, Data Analysis).
schema_version: 2
dataset:
  archive: crcns
  id: hc-28
  doi: 10.6080/K02N50G9
paper: doi:10.1016/j.neuron.2016.02.010
claims:
- id: wtrack-learning
  statement: On the W-track all animals performed above chance by the third day of training and
    above 80% correct by the eighth and final day.
  source: Results, Excitation and Inhibition of PFC Neurons during Awake Hippocampal SWRs,
    paragraph 1
  quote: All animals performed above chance by the third day of training, and performed >80% by
{
 "$schema": "https://json-schema.org/draft/2020-12/schema",
 "title": "Claims proposed for one target (a dataset and one of its papers)",
 "description": "Draft. To be revised after the pilot.",
[... 197 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)[:5000])"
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
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ana && grep -rn "2017_08_2\|20170\|2017-08-2\|compression\|thr\b\|n_folds\|fold\|bin_size\|speed" --include=*config*.py onlinereplay/encoding_decoding unsorted_decoder onlinereplay/latency_test | grep -v "^.*#" | head -60
```

```
onlinereplay/encoding_decoding/config_file.py:2:path_to_preprocessed_dataset_folder =\
onlinereplay/encoding_decoding/config_file.py:3:"/mnt/data3/Data/RealTimeReplayDetection/FM009/PreprocessedDatasets/dataset_2017_08_25_prerun"
onlinereplay/encoding_decoding/config_file.py:16:run_speed = 8.5
onlinereplay/encoding_decoding/config_file.py:30:"/mnt/data3/Data/RealTimeReplayDetection/FM009/dataset_2017_08_25/2017-08-25_09-50-43/falcon/encodingmodel_precomputations/25_08_2017/environment/grid.npy"
onlinereplay/encoding_decoding/config_file.py:35:compression_threshold = 0.8
onlinereplay/encoding_decoding/config_file.py:50:"/mnt/data3/Data/RealTimeReplayDetection/FM009/PreprocessedDatasets/dataset_2017_08_25_prerun/model_"\
onlinereplay/encoding_decoding/config_file.py:51:+ str(compression_threshold) + "_threshold"
onlinereplay/encoding_decoding/config_file.py:56:"[removed: a home directory path]/Dropbox/Davide/Replay_Analysis/dataset_2017_08_25/prerun/decoded_behavior_" +\
onlinereplay/encoding_decoding/config_file.py:57:str(compression_threshold) + "_" + str(int(bin_size_run*1e3)) + "ms.npy"
onlinereplay/encoding_decoding/config_file.py:60:"[removed: a home directory path]/Dropbox/Davide/Replay_Analysis/dataset_2017_08_" + path_to_preprocessed_dataset_folder[-9:-7] +\
onlinereplay/encoding_decoding/config_file.py:61:"/prerun/errors_with_experimental_compression_threshold/run_decoding_errors_" + str(compression_threshold) + ".npy"
onlinereplay/encoding_decoding/compression_on_replay_decoding_config.py:12:"[removed: a home directory path]/Dropbox/LabPapers/OnlineReplay/Data/post-analysis/dataset_2017_08_23/sleep/comparisons"
onlinereplay/encoding_decoding/compression_on_replay_decoding_config.py:15:"[removed: a home directory path]/Dropbox/LabPapers/OnlineReplay/Data/environments/dataset_2017_08_23/content_nodes.npy"
onlinereplay/encoding_decoding/compression_on_replay_decoding_config.py:19:map_thr = 0.05
onlinereplay/encoding_decoding/decode_with_existing_model_config.py:10:path_to_preprocessed_dataset_folder =\
onlinereplay/encoding_decoding/decod
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ana/onlinereplay/replay_identification/online_replay_content_identification && cat playback_fromoffline_config.py; sed -n 1,85p playback_fromoffline.py | grep -v "^\s*$"; sed -n 236,252p simulator.py; cat detectability_undersampling_config.py binsize_history_fromoffline_config.py | grep -v "^#"
```

```
#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Wed Oct 18 18:15:38 2017

@author: davide
"""
import numpy as np
import os

path_to_posteriors =\
"[removed: a home directory path]/Dropbox/Davide/Replay_Analysis/dataset_2017_08_24/sleep/posteriors_entire_dataset/posteriors_20ms.npy"
path_to_posteriors_times =\
"[removed: a home directory path]/Dropbox/Davide/Replay_Analysis/dataset_2017_08_24/sleep/posteriors_entire_dataset/posterior_times_20ms.npy"
path_to_nspikes =\
"[removed: a home directory path]/Dropbox/Davide/Replay_Analysis/dataset_2017_08_24/sleep/posteriors_entire_dataset/nspikes_20ms.npy"
path_to_prerun_mua =\
"[removed: a home directory path]/Dropbox/Davide/Replay_Analysis/dataset_2017_08_24/prerun/mua.npy"
path_to_grid =\
"[removed: a home directory path]/Data/RealTimeReplayDetection/FM009/dataset_2017_08_24/2017-08-24_09-36-44/falcon/encodingmodel_precomputations/24_08_2017/environment/grid.npy"
[... 160 more lines not kept]
```

**Agent**

I have what I need. The paper's numbers are consistent with Table 3's medians taken over the six epochs (I checked by hand). Generating the per-epoch expected blocks for Tables 1 to 4.

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'EOF'
def tol(v, mind=0.0):
    t = abs(v)*0.1
    return round(max(t, mind), 4)
eps = [(1,'REST'),(1,'RUN2'),(2,'REST'),(2,'RUN2'),(3,'REST'),(3,'RUN2')]
t1 = [(297,0.40,42,15,107.2),(663,0.56,345,85,94.4),(537,0.43,68,34,101.2),(808,0.64,315,77,93.6),(487,0.38,134,46,102.5),(714,0.59,334,62,95.6)]
t2 = [(0.24,0.95,51.77,50.85),(1.83,0.99,53.77,67.54),(0.33,0.96,49.77,54.10),(1.05,1.00,57.39,63.81),(2.37,0.83,44.62,50.49),(7.46,0.87,49.95,62.53)]
t3 = [(0.95,0.74,0.01,0.65,0.69,0.34,0.49),(0.60,0.68,0.35,0.36,0.29,0.29,0.29),(0.86,0.75,0.02,0.72,0.61,0.26,0.40),(0.69,0.80,0.18,0.34,0.49,0.48,0.48),(0.95,0.44,0.03,0.68,0.40,0.30,0.34),(0.71,0.57,0.28,0.44,0.28,0.28,0.28)]
t4 = [(4.00,0.80,0.76,0.27,0.08),(0.00,0.65,0.31,0.03,28.57),(4.75,0.65,0.52,0.12,0.00),(1.75,0.65,0.53,0.05,5.68),(5.75,0.60,0.47,0.13,0.05),(1.00,0.65,0.33,0.05,30.81)]
def e(q,v,t,u=None):
    s = f"  - quantity: {q}\n    value: {v}\n    tolerance: {t}\n"
    if u: s += f"    unit: {u}\n"
    return s
out = {}
s=""
for (d,ep),r in zip(eps,t1):
    s+=e(f"dataset {d} {ep}, number of reference bursts",r[0],tol(r[0]))
    s+=e(f"dataset {d} {ep}, burst rate",r[1],tol(r[1],0.005),"Hz")
    s+=e(f"dataset {d} {ep}, mean burst duration",r[4],tol(r[4]),"ms")
out['t1a']=s; s=""
for (d,ep),r in zip(eps,t1):
    s+=e(f"dataset {d} {ep}, number of replay bursts",r[2],tol(r[2]))
    s+=e(f"dataset {d} {ep}, number of bursts with joint content",r[3],tol(r[3]))
out['t1b']=s; s=""
for (d,ep),r in zip(eps,t2):
    s+=e(f"dataset {d} {ep}, out of burst detection rate",r[0],tol(r[0],0.005),"per min")
out['t2a']=s; s=""
for (d,ep),r in zip(eps,t2):
    s+=e(f"dataset {d} {ep}, content accuracy",r[1],tol(r[1],0.005))
out['t2b']=s; s=""
for (d,ep),r in zip(eps,t2):
    s+=e(f"dataset {d} {ep}, median absolute detection latency",r[2],tol(r[2]),"ms")
    s+=e(f"dataset {d} {ep}, median relative detection latency",r[3],tol(r[3]),"%")
out['t2c']=s; s=""
names=["sensitivity","specificity","false omission rate","false discovery rate","informedness","markedness","Matthews correlation coefficient"]
for (d,ep),r in zip(eps,t3):
    for n,v in zip(names,r):
        s+=e(f"dataset {d} {ep}, {n}",v,tol(v,0.005))
out['t3']=s; s=""
for (d,ep),r in zip(eps,t4):
    s+=e(f"dataset {d} {ep}, optimal MUA threshold",r[0],0)
    s+=e(f"dataset {d} {ep}, optimal sharpness threshold",r[1],0)
    s+=e(f"dataset {d} {ep}, optimal Matthews correlation",r[2],tol(r[2],0.005))
    s+=e(f"dataset {d} {ep}, gain in correlation over the live parameters",r[3],tol(r[3],0.005))
    s+=e(f"dataset {d} {ep}, out of burst rate at the optimal parameters",r[4],tol(r[4],0.005),"per min")
out['t4']=s
import json; json.dump(out,open(__import__('os').environ['TMPDIR']+'/blocks.json','w'))
for k,v in out.items(): print("=="+k); print(v[:300])
EOF
python $TMPDIR/gen.py | head -40
```

```
==t1a
  - quantity: dataset 1 REST, number of reference bursts
    value: 297
    tolerance: 29.7
  - quantity: dataset 1 REST, burst rate
    value: 0.4
    tolerance: 0.04
    unit: Hz
  - quantity: dataset 1 REST, mean burst duration
    value: 107.2
    tolerance: 10.72
    unit: ms
  - quantity: data
==t1b
  - quantity: dataset 1 REST, number of replay bursts
    value: 42
    tolerance: 4.2
  - quantity: dataset 1 REST, number of bursts with joint content
    value: 15
    tolerance: 1.5
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/s+=e(f"dataset {d} {ep}, optimal MUA threshold",r\[0\],0)/s+=e(f"dataset {d} {ep}, optimal MUA threshold",r[0],0.25,"SD")/; s/s+=e(f"dataset {d} {ep}, optimal sharpness threshold",r\[1\],0)/s+=e(f"dataset {d} {ep}, optimal sharpness threshold",r[1],0.05)/' $TMPDIR/gen.py && python $TMPDIR/gen.py >/dev/null && echo ok
```

```
ok
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude/ciliberti-template.yaml",
 "content": "# Claims for Ciliberti, Michon & Kloosterman (2018), eLife 7:e36275, doi:10.7554/eLife.36275, on\n# CRCNS data set hc-19 (doi:10.6080/K0PN93T4).\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-08,\n# protocol as stated in docs/protocol.md (version pilot-20, Reader).\n#\n# Text read: the version of record, PMC6207426 (open access), as supplied under paper/ (JATS XML\n# from Europe PMC, flattened): Results, Discussion, Materials and methods, the legends of Figures\n# 1 to 6 and of their figure supplements (Figure 1, supplements 1 to 4; Figure 3, supplement 1;\n# Figure 5, supplements 1 to 3; Figure 6, supplements 1 and 2), and Tables 1 to 4. The paper has no\n# separate supplementary text; its figure supplements are figures whose legends are in the text.\n# No PDF was supplied, so no value was read from a figure; values shown only in figures are not\n# recorded. One cell of Table 1 is garbled in the text (\"68b) F\", dataset 2 REST, replay bursts);\n# it is read as 68, since the totals the Results give (1238 replay bursts, 244 in REST) fix it.\n# The equations of the Methods (Bayes' rule, the likelihood, the MCC and the Fisher z standard\n# error) are lost in the flattened text; their content is restated in words in the Methods and in\n# the analysis code.\n#\n# Code read: the offline analysis code the paper links, bitbucket.org/kloostermannerflab/\n# ciliberti_elife2018_realtimereplay, read from its archived copy at\n# github.com/elifesciences-publications/Ciliberti_Elife2018_RealTimeReplay, commit d29a411\n# (d29a41115b0c08d41f2c8ebec0dbf55dddd21877, 2018-10-22). It holds Python 2 scripts with config\n# files whose paths and some values are those of the last run, not of every figure: data\n# preprocessing and linearization (onlinereplay/prepare_dataset), encoding model and decoding\n# (onlinereplay/encoding_decoding, unsorted_decoder), offline burst detection\n# (offline_replay_identification/detect_candidate.py), offline replay measures\n# (extract_measurements_and_plot.py, support_replay_analysis/tools.py), the scoring of online\n# detections against the reference (replay_identification/detection_performance.py,\n# characterize_detections.py, ttl_burst_cc.py, validate_detection_load_ref.py), an offline\n# simulator of the online classifier with threshold sweeps and tetrode subsampling\n# (online_replay_content_identification/simulator.py, playback_fromoffline.py,\n# detectability_undersampling.py, mua_undersampling.py, sharpness_undersampling.py,\n# binsize_history_fromoffline.py) and the latency stress tests (onlinereplay/latency_test). The\n# Falcon server (the online software, \"other software\" in the protocol's order) was not read; the\n# simulator reimplements its classifier. No code computes the chi-squared test of the MCC or the\n# Fisher z comparison of Table 4; those come from the Methods alone.\n#\n# Data the paper used. One male Long Evans rat with a micro-drive of up to 20 tetrodes in dorsal\n# CA1 (14 tetrodes used for decoding, Figure 1b and Figure 6), recorded at 32 kHz with a Neuralynx\n# Digilynx SX system and Cheetah; head LEDs tracked by an overhead camera. Three daily sessions\n# (\"datasets\" 1 to 3; the code's sessions are 2017-08-23, 24 and 25, and dataset 2, the one used\n# for Figure 5 and Figure 6, is 2017-08-24 in the code, so the datasets are numbered by date).\n# Each session is RUN1 (15 to 20 min on a 3-arm maze, called prerun), REST (10 to 20 min in a\n# sleep box, called sleep) and RUN2 (called postrun). Maze arms 90 cm long, 8 cm wide, with a\n# 50 cm central platform and 20 x 20 cm distal reward platforms. RUN1 trains the encoding model;\n# online replay detection ran live in REST and RUN2, with no feedback stimulation. The measured\n# variables are spike times and peak amplitudes per tetrode (no spike sorting), the linearized\n# position and speed, the online detection TTL events (Events.nev) with their content labels\n# (Falcon output, sink_replay), the Falcon logs and saved posteriors, and the offline reference\n# bursts (candidate_events.p). The CRCNS description (paper/hc-19.data-description.txt) lists\n# these files for the three sessions. The stress tests used artificial spikes from test boards\n# (Figure 1, supplement 2); whether their recordings are in hc-19 is the author's to find.\n#\n# Shared method, from the Methods unless stated.\n# - Decoding. Clusterless Bayesian decoder on spike peak amplitudes (Kloosterman et al. 2014),\n#   uniform prior, compressed kernel density estimates with bandwidths 8 cm (position) and 30 uV\n#   (amplitude), on a 1D grid of the three arms with 2.15 cm spacing, from spikes and positions at\n#   speed > 8.5 cm/s. Compression threshold 1.8 to 2 for the online model; 1 to 1.3 for the\n#   offline reference decoding. Position is distance from the central platform along the arm\n#   centre line; speed is the Gaussian smoothed gradient of it (0.2 s bandwidth).\n# - Online classifier (Methods, Online replay detection; code simulator.py). In each 10 ms bin, a\n#   detection fires when (1) the mean MUA over the last N bins exceeds theta_mua, which the code\n#   expresses in standard deviations above the mean of the RUN1 MUA; (2) the sharpness (posterior\n#   mass within about 14 cm of the MAP; the code sums 6 grid bins, about 12.9 cm, on each side)\n#   exceeds theta_sharp both in the latest bin and on average over the last N bins; (3) the MAP of\n#   each of the last N bins is on the same arm. Live values were theta_mua 2.5 and theta_sharp 0.5\n#   in REST, 3 and 0.65 in RUN2, with N = 3 and a 75 ms lock-out.\n# - Reference bursts (Methods, Offline detection of reference replay events). MUA histogram of\n#   all spikes in 1 ms bins smoothed with a 15 ms Gaussian kernel, detrended by an exponentially\n#   weighted moving average forward and backward (span 750 samples) averaged, z-scored; bursts are\n#   periods above 0.5 with a peak of at least 2.5, merged when less than 20 ms apart. The code's\n#   config (detect_candidate.py) holds other values from its last run (5 ms bins, no smoothing, no\n#   detrending, events shorter than 10 ms dropped, mean and SD from stop periods); the Methods\n#   govern and the code's values are a variant. The hc-19 candidate_events.p files hold the\n#   paper's reference bursts.\n# - Replay label (Methods, same section; code detection_performance.py). Per burst and per half\n#   (bursts > 100 ms only; with an odd number of 10 ms bins the middle bin is in both halves):\n#   bias per arm is the time-averaged posterior mass on the arm; bias max is the largest, scaled\n#   as (b - 1/3)/(2/3); bias max score is its z-score against 2000 shuffles that circularly shift\n#   each time bin's posterior across the three arms; line fit score is the mean posterior within\n#   15 cm of the best constant-velocity line (modified Radon transform) on the arm of bias max.\n#   A burst has replay when bias max score > 3 and line fit score > 0.1. A long burst is split\n#   when a half has replay and the full burst's bias max is lower than the halves' (the code\n#   compares the bias max scores and also requires a sequence score above -33, which never\n#   binds). Sequence score is the z-score of |r| (Pearson, from 2000 trajectories sampled from\n#   the posterior on the bias max arm) against 2000 shuffles.\n# - Scoring (Methods, Evaluation of detection performance; code detection_performance.py). An\n#   online detection belongs to a burst when its TTL time is inside it; only the first counts.\n#   Replay bursts give TP or FN; non-replay bursts FP_burst or TN; detections outside all bursts\n#   are FP_non_burst. Split joint events follow the Methods' rules (code cases 1 to 6, the half\n#   decided by relative latency below or above 0.5). Sensitivity TP/(TP+FN), specificity\n#   TN/(TN+FP_burst), FOR FN/(FN+TN), FDR FP_burst/(FP_burst+TP), content accuracy TPacc/TP,\n#   informedness sensitivity+specificity-1, markedness 1-FOR-FDR, MCC the square root of\n#   informedness times markedness. Absolute latency is TTL time minus burst start; relative\n#   latency is that over the burst duration. The code's \"90% CI\" of latencies is the 5th to 95th\n#   percentile of the latencies (support_replay_analysis/tools.py, ci90), a spread and not an\n#   interval on the median.\n# - Offline simulations (Methods, Parameter characterization; code playback_fromoffline.py). The\n#   online algorithm, with the 75 ms lock-out, run on saved posteriors over a grid of theta_mua 0\n#   to 12 in steps of 0.25 SD and theta_sharp 0 to 1 in steps of 0.05; latency there is the end of\n#   the N-bin window that triggered, minus the burst start.\nschema_version: 2\npaper: doi:10.7554/elife.36275\nclaims:\n- id: fig1c-compression-run-decoding\n  statement: >-\n    Compression thresholds from 1 to 2.5 do not affect the accuracy of decoding the animal's\n    position in 200 ms bins during exploration of the 3-arm maze, assessed by 2-fold\n    cross-validation, while they cut decode time below 1 ms per spike.\n  source: Figure 1c legend; Results, first section, paragraph 4\n  quote: >-\n    For the test dataset, compression thresholds in the range [1, 2.5] reduce the decode time to\n    less than 1 ms per spike without affecting the accuracy of decoding the animal's location in\n    200 ms time bins during active exploration of a 3-arm maze\n  criterion: >-\n    The decode time is a property of the paper's workstation and is not judged; only the accuracy\n    part is. RUN1 run periods (speed > 8.5 cm/s) split in two halves, train on one and test on the\n    other in 200 ms bins, and the reverse (Methods, Construction of encoding model; Figure 1c\n    legend, 2-fold cross-validation); error is the distance between the MAP and the true linear\n    position. The paper does not name the test dataset; the readings are each of the three\n    sessions' RUN1, the claim judged on any. It gives no test and no margin for \"without\n    affecting\"; the margin taken is the protocol's 10%. Reproduced when, for every compression\n    threshold from 1 to 2.5 (in steps of 0.5), the median decoding error is within 10% of the\n    median error without compression (threshold 0, as the code calls the uncompressed model).\n    The whole error distributions (Figure 1c inset) are shown.\n- id: fig1d-compression-map-changes\n  statement: >-\n    Modest compression (2 or less) changes the arm of the MAP estimate for only a small fraction\n    of 10 ms posteriors in candidate replay bursts, and less so for posteriors with a MAP\n    probability above 0.05.\n  source: Figure 1d legend; Results, first section, paragraph 4\n  quote: >-\n    Modest compression levels ( ≤ 2) have only a small effect on the MAP estimate, in particular\n    for the most informative posterior distributions with MAP probability > 0.05\n  criterion: >-\n    For each compression level, the fraction of 10 ms posteriors inside reference bursts whose MAP\n    arm differs from the uncompressed reference, for all posteriors and for those with MAP\n    probability > 0.05 (Figure 1d legend; code compression_on_replay_decoding.py, map_thr 0.05,\n    whose config names dataset 1 REST). Which session and epoch the figure used is open beyond\n    that config; dataset 1 REST is the reading taken, with the other epochs shown. \"Small\" has no\n    number in the paper; it is read as below 10% of posteriors. Reproduced when at compression 2\n    the fraction is below 0.10 and the fraction for MAP probability > 0.05 is below the fraction\n    for all posteriors.\n- id: fig1e-added-latency\n  statement: >-\n    The online system determined replay content and triggered the output pulse within 2.2 ms of\n    data acquisition in over 95% of cases, with a median added latency of 1.1 ms.\n  source: Results, first section, paragraph 5; Figure 1e\n  quote: >-\n    made sure that the determination of replay content and the triggering of a corresponding\n    digital output pulse occurred within 2.2 ms of the time at which the neural data were acquired\n    in over 95% of the cases ( Figure 1e ; median added latency: 1.1 ms)\n  expected:\n  - quantity: median added latency\n    value: 1.1\n    tolerance: 0.11\n    unit: ms\n  - quantity: 95th percentile of added latency\n    value: 2.2\n    tolerance: 0.22\n    unit: ms\n  criterion: >-\n    Added latency is the Cheetah time stamp of each detection TTL minus the time stamp of the\n    first sample after the N bins that triggered it, as logged by Falcon (Methods,\n    Implementation of online replay detection, last paragraph). Pooled over all live detections in\n    REST and RUN2 of the three sessions (the code pools them, characterize_detections.py, latency\n    \"added\"; validate_detection_load_ref.py matches each TTL to the nearest Falcon detection\n    time). Reproduced when both values are within tolerance.\n- id: figs1-2-stress-test-scaling\n  statement: >-\n    In stress tests with injected spikes, the added latency stays low for high per-tetrode spike\n    rates and up to 32 tetrodes on the 32-core workstation; on a 4-core workstation it is more\n    variable at 32 tetrodes and high rates but similar to the 32-core machine up to 24 tetrodes at\n    the spike rates of the datasets.\n  source: Results, first section, paragraph 5; Figure 1, supplement 2\n  quote: >-\n    Stress tests of the system with artificially generated spikes showed that the added latency\n    remains low for high per-tetrode spike rates and for a large number of tetrodes (up to 32) on\n    a 32-core workstation\n  criterion: >-\n    Needs the stress-test recordings (square-wave spikes at 0 to 1000 per s per tetrode, 16, 24\n    and 32 tetrodes, 3000 events per condition; Methods, Stress tests of closed-loop system),\n    which the paper describes recording; whether hc-19 holds them is the author's to find. Added\n    latency is the feedback event time stamp minus the end of each 100 ms test period. \"Low\" is\n    read against the live result, a median below 2.2 ms (the bound of fig1e-added-latency).\n    Reproduced when on the 32-core machine the median is below 2.2 ms in every condition, and on\n    the 4-core machine the spread at 32 tetrodes and high rates exceeds that at 24 tetrodes. The\n    per-tetrode spike rates of the datasets (Figure 1, supplement 2b) are reported.\n- id: figs1-3-run1-decoding\n  statement: >-\n    Cross-validated decoding of position in RUN1 has a median error below 10 cm in each session,\n    and the encoding model built from RUN1 also decodes position in RUN2.\n  source: Results, Real-time detection of replay content, paragraph 1; Figure 1, supplement 3\n  quote: >-\n    Cross-validation showed good decoding performance in RUN1 with a median error below 10 cm\n    ... The encoding model built using data from RUN1 was also valid for decoding the animal's\n    position in RUN2\n  expected:\n  - quantity: cross-validated median decoding error in RUN1, each session\n    value: 10\n    unit: cm\n  criterion: >-\n    RUN1 run periods (speed > 8.5 cm/s) split equally into training and test sets, decoded in\n    200 ms bins (Methods, Construction of encoding model, last paragraph); the error is the\n    distance between the MAP and the true position, and the fraction of estimates on the correct\n    arm is reported (Figure 1, supplement 3a). \"Equally split\" is open between two halves in time\n    and alternating run segments; both are run. The 10 cm value is a bound, so the claim holds\n    when the median error is below 10 cm in all three sessions. For RUN2, the RUN1 model with all\n    RUN1 run data, decoding RUN2 run periods; \"valid\" is read as a median error below 10 cm as\n    well, the paper's own bound for a usable model. Reproduced when both parts hold in all three\n    sessions.\n- id: figs1-4-few-laps\n  statement: >-\n    Good decoding of position requires only a few traversals of the maze to build the encoding\n    model.\n  source: Results, Real-time detection of replay content, paragraph 1; Figure 1, supplement 4\n  quote: >-\n    which required only a few traversals of the maze ( Figure 1—figure supplement 4 )\n  criterion: >-\n    Encoding models built from the first t minutes of RUN1 run data for increasing t, each\n    evaluated on RUN2 run periods in 200 ms bins (Figure 1, supplement 4, which shows REST and\n    RUN2; for REST, the measure the legend names cannot be computed without position, so only\n    RUN2 is judged). The number of laps at each t is counted as traversals of an arm end to end.\n    \"A few\" has no number; it is read as at most 5 laps per arm. Reproduced when, in each session,\n    the median in-arm error falls below 10 cm with models built from at most 5 laps.\n- id: reference-burst-counts\n  statement: >-\n    The offline reference set contains 3506 population bursts, 1321 in REST and 2185 in RUN2,\n    across the three sessions.\n  source: Results, Real-time detection of replay content, paragraph 2\n  quote: >-\n    The offline reference data set contained a total of 3506 population bursts that were recorded\n    in REST (n = 1321) and RUN2 (n = 2185) across all three sessions\n  expected:\n  - quantity: reference bursts, all\n    value: 3506\n    tolerance: 350.6\n  - quantity: reference bursts, REST\n    value: 1321\n    tolerance: 132.1\n  - quantity: reference bursts, RUN2\n    value: 2185\n    tolerance: 218.5\n  criterion: >-\n    Bursts from the MUA of all spikes of each REST and RUN2 epoch as the Methods define them (see\n    the opening comment). The hc-19 candidate_events.p files are the paper's own reference set;\n    they are counted, and the bursts are also detected anew from the spikes by the Methods. The\n    claim is judged on the recomputation; the stored files are reported as the paper's values.\n- id: reference-burst-durations\n  statement: >-\n    Reference bursts last a median 83.0 ms (IQR 65.3 to 119.8 ms), 89.0 ms in REST and 79.0 ms in\n    RUN2.\n  source: Results, Real-time detection of replay content, paragraph 2\n  quote: >-\n    The median duration of reference bursts was 83.0 ms (inter-quartile range (iqr) [65.3, 119.8];\n    REST: median 89.0 ms, iqr [70.0, 126.0]; RUN2: median 79.0 ms, iqr [63.0, 116.0])\n  depends_on:\n  - reference-burst-counts\n  expected:\n  - quantity: median burst duration, all\n    value: 83.0\n    tolerance: 8.3\n    unit: ms\n  - quantity: median burst duration, REST\n    value: 89.0\n    tolerance: 8.9\n    unit: ms\n  - quantity: median burst duration, RUN2\n    value: 79.0\n    tolerance: 7.9\n    unit: ms\n  - quantity: lower quartile of burst duration, all\n    value: 65.3\n    tolerance: 6.53\n    unit: ms\n  - quantity: upper quartile of burst duration, all\n    value: 119.8\n    tolerance: 11.98\n    unit: ms\n- id: table1-bursts-per-epoch\n  statement: >-\n    Per session and epoch, the number of reference bursts, their rate and mean duration are as in\n    Table 1, with higher burst rates in RUN2 (0.56 to 0.64 Hz) than in REST (0.38 to 0.43 Hz).\n  source: Table 1\n  inferred: Numbers from Table 1 (Overview of datasets); no sentence of the text states them.\n  depends_on:\n  - reference-burst-counts\n  expected:\n{t1a}  criterion: >-\n    Burst rate is the number of bursts over the epoch duration (the epochs field of info.yaml);\n    whether the paper divided by the epoch length or by the recorded time is open, and both are\n    run. Reproduced when every value is within tolerance; partially reproduced when at least 14 of\n    the 18 are.\n- id: run2-bursts-at-reward\n  statement: In RUN2 most reference bursts occurred when the rat paused at the distal reward platforms.\n  source: Results, Real-time detection of replay content, paragraph 2\n  quote: >-\n    In RUN2, the majority of reference bursts occurred when the animal paused at the distal reward\n    platforms\n  depends_on:\n  - reference-burst-counts\n  criterion: >-\n    The rat's position at each RUN2 burst's start, interpolated from the tracked position. The\n    paper does not define the reward platform in the linear position; the readings are (a)\n    linear position beyond the 90 cm arm (on the 20 cm platform), (b) the last 20 cm of each\n    arm's linearized range in the session. Pausing is speed < 5 cm/s, the speed threshold the\n    Results use for immobility. Reproduced when, under one reading, more than half of the RUN2\n    bursts of the three sessions pooled are at a reward platform with speed < 5 cm/s.\n- id: online-hits-in-bursts\n  statement: >-\n    Online detection produced 2123 hits, 87.3% (1854) of them inside reference bursts, a slightly\n    higher fraction in REST (91.9%, 694 of 755) than in RUN2 (84.8%, 1160 of 1368).\n  source: Results, Real-time detection of replay content, paragraph 3\n  quote: >-\n    Online, closed-loop replay identification resulted in a total of 2123 positive hits, a large\n    majority of which (87.3%, 1854/2123) were associated with reference bursts ... There was a\n    slightly higher fraction of positive hits inside reference bursts in REST (91.9%, 694/755) as\n    compared to RUN2 (84.8%, 1160/1368)\n  depends_on:\n  - reference-burst-counts\n  expected:\n  - quantity: online hits, all\n    value: 2123\n    tolerance: 212.3\n  - quantity: fraction of hits inside reference bursts, all\n    value: 0.873\n    tolerance: 0.0873\n  - quantity: online hits, REST\n    value: 755\n    tolerance: 75.5\n  - quantity: fraction of hits inside reference bursts, REST\n    value: 0.919\n    tolerance: 0.0919\n  - quantity: online hits, RUN2\n    value: 1368\n    tolerance: 136.8\n  - quantity: fraction of hits inside reference bursts, RUN2\n    value: 0.848\n    tolerance: 0.0848\n  criterion: >-\n    Hits are the detection TTL events in Events.nev (event string \"detection\", ttl_burst_cc.py)\n    within each REST and RUN2 epoch; a hit is inside a burst when its time is inside the burst's\n    window (Methods, Evaluation of detection performance). Reproduced when all values are within\n    tolerance and the REST fraction is above the RUN2 fraction.\n- id: fig2a-detections-after-onset\n  statement: >-\n    Very few online detections occurred just before or within 20 ms after the onset of a\n    reference burst, or after its offset.\n  source: Results, Real-time detection of replay content, paragraph 3; Figure 2a\n  quote: >-\n    Very few online detections occurred immediately before and within 20 ms after reference burst\n    onset, or after burst offset ( Figure 2a )\n  depends_on:\n  - online-hits-in-bursts\n  criterion: >-\n    Peri-event histograms of detection TTL times relative to burst onsets and offsets, within\n    200 ms, pooled over REST and RUN2 of all sessions (ttl_burst_cc.py, timewindow_ms 200, 1 ms\n    bins). \"Very few\" has no number; reproduced when the count in 0 to 20 ms after onset per ms is\n    below a quarter of the peak count per ms in 20 to 200 ms after onset, and the counts per ms in\n    the 20 ms before onset and the 20 ms after offset are each below a quarter of that peak too.\n    The quarter is a choice made here, the paper gives none; the full histograms are shown.\n- id: table2-out-of-burst-rate\n  statement: >-\n    False-positive detections outside any reference burst were few and occurred mostly in the\n    third session; their rate was higher in RUN2 than in REST.\n  source: Results, Real-time detection of replay content, paragraph 3; Table 2\n  quote: >-\n    A small fraction of hits were non-burst false positives (FP non_burst ), predominantly in the\n    third test session ( Table 2 )\n  depends_on:\n  - online-hits-in-bursts\n  expected:\n{t2a}  criterion: >-\n    FP_non_burst rate is the number of detection TTLs outside all reference bursts per minute of\n    epoch. Reproduced when the values are within tolerance (rates are printed to two decimals, so\n    the tolerance is at least 0.005), the session 3 rate is the highest in each epoch type, and\n    each RUN2 rate exceeds the REST rate of the same session.\n- id: run2-false-positives-moving\n  statement: >-\n    In RUN2, 80.6% of non-burst false positives occurred while the rat was moving (speed > 5\n    cm/s), whereas 73.8% of online detections inside reference bursts occurred while it was\n    immobile (speed < 5 cm/s).\n  source: Results, Real-time detection of replay content, paragraph 3\n  quote: >-\n    Indeed, 80.6% of FP non_burst in RUN2 occurred when the rat was moving (speed > 5 cm/s),\n    whereas the majority of online detections inside reference bursts (73.8%) occurred when the\n    rat was immobile (speed < 5 cm/s)\n  depends_on:\n  - online-hits-in-bursts\n  expected:\n  - quantity: fraction of RUN2 non-burst false positives at speed > 5 cm/s\n    value: 0.806\n    tolerance: 0.0806\n  - quantity: fraction of in-burst detections at speed < 5 cm/s\n    value: 0.738\n    tolerance: 0.0738\n  criterion: >-\n    Speed at each detection TTL by linear interpolation of the stored speed, non-finite values\n    dropped, RUN2 of the three sessions pooled (ttl_burst_cc.py). The code takes the in-burst\n    fraction from RUN2 detections only, the text does not say; REST has no tracking of maze\n    position, so RUN2 is the reading taken. Reproduced when both values are within tolerance.\n- id: fig2bd-detected-bursts-higher-scores\n  statement: >-\n    Reference bursts flagged online as replay score higher than ignored bursts on all offline\n    replay measures: bias max, bias max score, line fit score, Pearson correlation and sequence\n    score.\n  source: Results, Real-time detection of replay content, paragraph 4; Figure 2b to 2d\n  quote: >-\n    Indeed, reference population bursts that were identified online as replay events had higher\n    posterior bias (bias max and bias max score) for one of the maze arms than did reference\n    bursts that were ignored by the closed-loop system ( Figure 2b ). Likewise, online detected\n    events scored higher on metrics for linear spatial-temporal structure (line fit score, Pearson\n    correlation and sequence score; Figure 2c,d )\n  depends_on:\n  - reference-burst-counts\n  - online-hits-in-bursts\n  criterion: >-\n    All REST and RUN2 bursts of the three sessions pooled; a burst is detected when an online\n    detection falls inside it. Per burst, the code (characterize_detections.py) takes for bias\n    max score, |r| and sequence score the largest of the full burst and its two halves, and for\n    bias max and line fit score the value of the part with the largest sequence score. The paper\n    gives no test; it compares the distributions with those of random detections at the same\n    detection rate. The legend gives a 99% band, the code computes the 5th to 95th percentile of\n    1000 random draws; both bands are computed. Reproduced when, for all five measures, the median\n    of detected bursts exceeds that of ignored bursts and the cumulative distribution of detected\n    bursts lies below the lower edge of the random band at its median, under either band. A\n    one-sided Mann-Whitney test per measure is shown as a variant.\n- id: replay-fraction\n  statement: >-\n    35.3% of reference bursts (1238 of 3506) contained replay, 18.5% in REST (244 of 1321) and\n    45.5% in RUN2 (994 of 2185); 25.8% of the replay bursts were putative joint replay spanning two\n    arms.\n  source: Results, Real-time detection of replay content, paragraph 5; Table 1\n  quote: >-\n    Across the three sessions, 35.3% of reference bursts were associated with replay (1238/3506;\n    REST — 18.5%, 244/1321; RUN2 ﻿— 45.5%, 994/2185), of which 25.8% were classified as putative\n    joint replay events that span more than one maze arm\n  depends_on:\n  - reference-burst-counts\n  expected:\n  - quantity: replay bursts, all\n    value: 1238\n    tolerance: 123.8\n  - quantity: fraction of bursts with replay, all\n    value: 0.353\n    tolerance: 0.0353\n  - quantity: fraction of bursts with replay, REST\n    value: 0.185\n    tolerance: 0.0185\n  - quantity: fraction of bursts with replay, RUN2\n    value: 0.455\n    tolerance: 0.0455\n  - quantity: fraction of replay bursts that are joint\n    value: 0.258\n    tolerance: 0.0258\n  criterion: >-\n    Replay label as in the opening comment: bias max score > 3 and line fit score > 0.1 on the\n    full burst or a half, with 2000 shuffles. A joint burst is one without single content in which\n    a half has replay (detection_performance.py, is_joint). Reproduced when all values are within\n    tolerance.\n- id: table1-replay-per-epoch\n  statement: >-\n    Per session and epoch, the numbers of replay bursts and of bursts with joint content are as\n    in Table 1.\n  source: Table 1\n  inferred: >-\n    Numbers from Table 1 (Overview of datasets); no sentence states them. The dataset 2 REST count\n    is garbled in the text (\"68b) F\") and read as 68, which the totals of the Results fix.\n  depends_on:\n  - replay-fraction\n  expected:\n{t1b}  criterion: >-\n    As replay-fraction, per epoch. Reproduced when every value is within tolerance; partially\n    reproduced when at least 9 of the 12 are.\n- id: fig4b-sensitivity-specificity\n  statement: >-\n    A high fraction of replay bursts were flagged online (median sensitivity 0.78, range 0.60 to\n    0.95) and a high fraction of non-replay bursts were correctly ignored (median specificity\n    0.71, range 0.44 to 0.80).\n  source: Results, Real-time detection of replay content, paragraph 7; Figure 4b top; Table 3\n  quote: >-\n    Overall, a high fraction of reference bursts with replay content were correctly flagged as\n    such online (median sensitivity 0.78, range: [0.60, 0.95]) and a high fraction of non-replay\n    reference bursts were correctly ignored by the online system (median specificity 0.71, range:\n    [0.44, 0.80])\n  depends_on:\n  - replay-fraction\n  - online-hits-in-bursts\n  expected:\n  - quantity: median sensitivity over the six test epochs\n    value: 0.78\n    tolerance: 0.078\n  - quantity: median specificity over the six test epochs\n    value: 0.71\n    tolerance: 0.071\n  criterion: >-\n    Confusion matrix per epoch as in the Methods and detection_performance.py (first detection per\n    burst, joint events split by its rules). The medians are over the six epochs; Table 3's values\n    give 0.785 and 0.71 that way. Reproduced when both medians are within tolerance and the\n    per-epoch values lie within the stated ranges widened by 10% of each bound (sensitivity 0.54\n    to 1.045, specificity 0.396 to 0.88).\n- id: fig4b-for-fdr\n  statement: >-\n    Online detection favoured few false negatives at the cost of more false positives (median\n    false omission rate 0.11, false discovery rate 0.54), more so in REST (FOR 0.02, FDR 0.68) than\n    in RUN2 (FOR 0.28, FDR 0.36).\n  source: Results, Real-time detection of replay content, paragraph 7; Figure 4b middle; Table 3\n  quote: >-\n    The online detection favored a low number of false negatives at the expense of a higher number\n    of false positives (median false omission rate (FOR) 0.11, false discovery rate (FDR) 0.54),\n    in particular during REST (FOR 0.02, FDR 0.68) as compared to RUN2 (FOR 0.28, FDR 0.36)\n  depends_on:\n  - fig4b-sensitivity-specificity\n  expected:\n  - quantity: median FOR over the six epochs\n    value: 0.11\n    tolerance: 0.011\n  - quantity: median FDR over the six epochs\n    value: 0.54\n    tolerance: 0.054\n  - quantity: FOR, REST\n    value: 0.02\n    tolerance: 0.005\n  - quantity: FDR, REST\n    value: 0.68\n    tolerance: 0.068\n  - quantity: FOR, RUN2\n    value: 0.28\n    tolerance: 0.028\n  - quantity: FDR, RUN2\n    value: 0.36\n    tolerance: 0.036\n  criterion: >-\n    The overall medians are over the six epochs (Table 3 gives 0.105 and 0.545 that way). The\n    REST and RUN2 values are read as (a) the medians over the three epochs of each type, which\n    Table 3 reproduces exactly, or (b) rates from the confusion matrices pooled over the three\n    sessions, as characterize_detections.py computes when run on several days. The FOR REST\n    tolerance is 0.005, as the value is printed to two decimals and 10% of it is below that.\n    Reproduced when, under one reading, all values are within tolerance and in both epoch types\n    FDR exceeds FOR.\n- id: table3-performance-per-epoch\n  statement: >-\n    Per session and epoch, sensitivity, specificity, false omission rate, false discovery rate,\n    informedness, markedness and Matthews correlation are as in Table 3.\n  source: Table 3\n  inferred: Numbers from Table 3 (Replay detection performance II); no sentence states them.\n  depends_on:\n  - fig4b-sensitivity-specificity\n  expected:\n{t3}  criterion: >-\n    As fig4b-sensitivity-specificity, per epoch. Values are printed to two decimals, so each\n    tolerance is the larger of 10% and 0.005. Reproduced when every value is within tolerance;\n    partially reproduced when at least 34 of the 42 are.\n- id: fig4b-unbiased-measures-above-chance\n  statement: >-\n    Informedness, markedness and Matthews correlation were well above zero in every epoch, and\n    the correlation between online hits and offline replay content was highly significant for all\n    datasets.\n  source: Results, Real-time detection of replay content, paragraph 8; Figure 4b bottom; Table 3\n  quote: >-\n    All three measures were well above zero, the performance score of a random classifier ...\n    For all datasets, the correlation between online hits and offline replay content was highly\n    significant ( χ 2 >50, p< 2 × 10 - 12 )\n  statistics:\n  - test: chi-squared test of the Matthews correlation coefficient, chi2 = N x MCC^2\n    statistic: χ2 > 50\n    p: 2.0e-12\n    p_relation: \"<\"\n    n: each of the six test epochs\n  depends_on:\n  - table3-performance-per-epoch\n  criterion: >-\n    chi2 = N x MCC^2 with 1 degree of freedom (Methods, Evaluation of detection performance; the\n    degrees of freedom are not stated, 1 is the standard for a 2 x 2 table). N is \"the number of\n    samples used to compute the correlation coefficient\", read as (a) the sum of the confusion\n    matrix cells, in which the code counts a split joint burst twice in some cases, or (b) the\n    number of reference bursts in the epoch. Reproduced when, under one reading, chi2 > 50 and\n    p < 2e-12 in all six epochs, with informedness, markedness and MCC all positive.\n- id: content-accuracy\n  statement: >-\n    For bursts correctly flagged as replay, the replayed arm was identified with high accuracy\n    (median content accuracy 0.95, range 0.83 to 1.00; REST 0.95, RUN2 0.95).\n  source: Results, Real-time detection of replay content, paragraph 9; Table 2\n  quote: >-\n    the actual replay content (i.e. which of the three maze arms was represented in the replay\n    event) was classified with high accuracy ( Table 2 ; median content accuracy 0.95, range\n    [0.83, 1.00]; REST 0.95, RUN2 0.95)\n  depends_on:\n  - fig4b-sensitivity-specificity\n  expected:\n  - quantity: median content accuracy over the six epochs\n    value: 0.95\n    tolerance: 0.095\n  - quantity: content accuracy, REST\n    value: 0.95\n    tolerance: 0.095\n  - quantity: content accuracy, RUN2\n    value: 0.95\n    tolerance: 0.095\n  criterion: >-\n    Content accuracy is TPacc/TP, the online arm matching the arm of bias max (for split joint\n    events, of the half the detection falls in; detection_performance.py). The REST and RUN2\n    values are read as (a) medians over the three epochs of each type (Table 2 gives 0.95 and\n    0.99 that way) or (b) pooled over sessions (cc/(cc+ic), characterize_detections.py).\n    Reproduced when, under one reading, all values are within tolerance and the per-epoch values\n    lie within 0.747 to 1.0 (the range widened by 10% of each bound, capped at 1).\n- id: table2-content-accuracy-per-epoch\n  statement: Per session and epoch, content accuracy is as in Table 2.\n  source: Table 2\n  inferred: Numbers from Table 2 (Replay detection performance I); no sentence states them.\n  depends_on:\n  - content-accuracy\n  expected:\n{t2b}  criterion: >-\n    As content-accuracy, per epoch. Reproduced when every value is within tolerance; partially\n    reproduced when 5 of the 6 are.\n- id: fig4cd-detection-latency\n  statement: >-\n    Across all reference bursts detected online, the median detection latency from burst onset\n    was 50.7 ms (90% interval 31.4 to 116.2 ms) and the median relative latency 59.5% of the burst\n    duration (21.9 to 89.0%).\n  source: Results, Real-time detection of replay content, paragraph 11; Figure 4c,d; Table 2\n  quote: >-\n    Across all reference bursts that were detected online, the median closed-loop detection\n    latency ( Figure 4a ; Table 2 ) relative to the offline-defined burst onset was 50.7 ms (90% CI\n    [31.4, 116.2]) and the median relative detection latency, as percentage of the reference burst\n    duration, was 59.5% (90% CI: [21.9, 89.0])\n  statistics:\n  - about: absolute latency, 5th to 95th percentile of latencies\n    ci:\n      level: 0.9\n      low: 31.4\n      high: 116.2\n      unit: ms\n  - about: relative latency, 5th to 95th percentile of latencies\n    ci:\n      level: 0.9\n      low: 21.9\n      high: 89.0\n      unit: \"%\"\n  depends_on:\n  - online-hits-in-bursts\n  expected:\n  - quantity: median absolute detection latency, all detected bursts\n    value: 50.7\n    tolerance: 5.07\n    unit: ms\n  - quantity: median relative detection latency, all detected bursts\n    value: 59.5\n    tolerance: 5.95\n    unit: \"%\"\n  criterion: >-\n    Latency is the time of the first detection TTL inside a burst minus the burst start; relative\n    latency divides it by the burst duration (Methods, Evaluation of detection performance). All\n    REST and RUN2 bursts with a detection, replay or not, pooled over the three sessions\n    (characterize_detections.py, \"all_bursts\"). The paper's \"90% CI\" is the 5th to 95th percentile\n    of the latencies in the code (ci90), not an interval on the median, so the tolerance is the\n    protocol's 10% of each median. Reproduced when both medians are within tolerance; the\n    percentiles are reported against the paper's.\n- id: latency-replay-bursts\n  statement: >-\n    For detected bursts with replay content the latency was similar, a median of 51.0 ms (90%\n    interval 30.3 to 119.6 ms) and a median relative latency of 53.6% (19.5 to 87.4%).\n  source: Results, Real-time detection of replay content, paragraph 11\n  quote: >-\n    The latency for online detection of reference bursts that contain replay content was similar\n    (median detection latency 51.0 ms, 90% CI [30.3, 119.6]; median relative latency 53.6%, 90% CI\n    [19.5, 87.4])\n  statistics:\n  - about: absolute latency, 5th to 95th percentile\n    ci:\n      level: 0.9\n      low: 30.3\n      high: 119.6\n      unit: ms\n  - about: relative latency, 5th to 95th percentile\n    ci:\n      level: 0.9\n      low: 19.5\n      high: 87.4\n      unit: \"%\"\n  depends_on:\n  - fig4cd-detection-latency\n  - replay-fraction\n  expected:\n  - quantity: median absolute latency, detected replay bursts\n    value: 51.0\n    tolerance: 5.1\n    unit: ms\n  - quantity: median relative latency, detected replay bursts\n    value: 53.6\n    tolerance: 5.36\n    unit: \"%\"\n  criterion: >-\n    As fig4cd-detection-latency, on the detected bursts with replay (single or joint;\n    characterize_detections.py, \"replay_bursts\"). Reproduced when both medians are within\n    tolerance.\n- id: latency-long-bursts\n  statement: >-\n    For long bursts (over 100 ms) the median detection latency was slightly higher, 58.3 ms (90%\n    interval 30.0 to 127.2 ms), but the median relative latency was lower, 41.9% (18.1 to 84.7%).\n  source: Results, Real-time detection of replay content, paragraph 11; Figure 4c,d\n  quote: >-\n    For long reference replay bursts (duration >100 ms), the median detection latency was slightly\n    higher at 58.3 ms (90% CI [30.0, 127.2]), but the median relative latency of 41.9% (90% CI\n    [18.1, 84.7]) was lower ( Figure 4c,d )\n  statistics:\n  - about: absolute latency, 5th to 95th percentile\n    ci:\n      level: 0.9\n      low: 30.0\n      high: 127.2\n      unit: ms\n  - about: relative latency, 5th to 95th percentile\n    ci:\n      level: 0.9\n      low: 18.1\n      high: 84.7\n      unit: \"%\"\n  depends_on:\n  - fig4cd-detection-latency\n  expected:\n  - quantity: median absolute latency, long bursts\n    value: 58.3\n    tolerance: 5.83\n    unit: ms\n  - quantity: median relative latency, long bursts\n    value: 41.9\n    tolerance: 4.19\n    unit: \"%\"\n  criterion: >-\n    The text says \"long reference replay bursts\" and the Figure 4c,d legend \"reference bursts\n    with duration longer than 100 ms\"; the code computes both (\"long_bursts\" and\n    \"long_replay_bursts\", characterize_detections.py). The readings are (a) all detected bursts\n    longer than 100 ms, (b) detected replay bursts longer than 100 ms. Reproduced when, under one\n    reading, both medians are within tolerance, the absolute median exceeds and the relative\n    median is below those of fig4cd-detection-latency.\n- id: table2-latency-per-epoch\n  statement: Per session and epoch, the median absolute and relative detection latencies are as in Table 2.\n  source: Table 2\n  inferred: Numbers from Table 2 (Replay detection performance I); no sentence states them.\n  depends_on:\n  - fig4cd-detection-latency\n  expected:\n{t2c}  criterion: >-\n    As fig4cd-detection-latency, per epoch. Whether Table 2 takes all detected bursts or only true\n    positives is open (validate_detection_load_ref.py has an only_tp_latencies switch); both are\n    run. Reproduced when, under one reading, every value is within tolerance; partially reproduced\n    when at least 9 of the 12 are.\n- id: figs5-thresholds-tradeoff\n  statement: >-\n    In offline playback, raising the MUA and sharpness thresholds lowers the false-positive and\n    false-discovery rates at the cost of lower sensitivity and a higher false omission rate, in\n    REST and in RUN2.\n  source: Results, Effect of parameters on replay content detection, paragraph 2; Figure 5, supplements 1 and 2\n  quote: >-\n    As expected, increasing values of θ m u a and θ s h a r p parameters reduced the\n    false-positive and false-discovery rates, at the expense of a decrease in sensitivity and an\n    increase in false-omission rate during both REST ( Figure 5—figure supplement 1 ) and RUN2 (\n    Figure 5—figure supplement 2 )\n  depends_on:\n  - fig4b-sensitivity-specificity\n  criterion: >-\n    The online algorithm replayed offline on the saved posteriors with the 75 ms lock-out, over\n    the grid of playback_fromoffline.py (theta_mua 0 to 12 by 0.25 SD of RUN1 MUA, theta_sharp 0\n    to 1 by 0.05, the same sharpness threshold for the last bin and the window mean). The\n    supplements show \"a REST epoch\" and \"a RUN2 epoch\"; Figure 5 uses dataset 2, which is the\n    reading taken, with datasets 1 and 3 shown. For each threshold, with the other held at its\n    live value (the code's sweeps mua_params and peakiness_params), the Spearman correlation of\n    the threshold with each of false-positive rate, FDR, sensitivity and FOR over grid points\n    where the rate is defined. Reproduced when all eight correlations per epoch have the stated\n    sign (negative, negative, negative, positive) in both REST and RUN2; partially reproduced when\n    at least 12 of the 16 do.\n- id: table4-rest-suboptimal\n  statement: >-\n    The live parameters were suboptimal in REST, where higher thresholds give a significantly\n    higher Matthews correlation (gains of 0.27, 0.12 and 0.13), whereas in RUN2 the best\n    correlations were only marginally and not significantly higher than live (gains of 0.03 to\n    0.05).\n  source: Results, Effect of parameters on replay content detection, paragraph 4; Figure 5a; Table 4\n  quote: >-\n    We found that we used sub-optimal parameters in REST epochs, suggesting that a better\n    detection could have been achieved by increasing θ m u a and θ s h a r p thresholds ... On\n    the other hand, in the RUN2 epochs, the maximum attainable correlations were only marginally\n    and not significantly higher than those obtained in the live tests\n  statistics:\n  - about: dataset 1 REST, optimal against live MCC\n    test: Fisher z-transform, difference compared to a normal distribution\n    p: 0.001\n    p_relation: \"<\"\n  - about: dataset 2 REST, optimal against live MCC\n    test: Fisher z-transform, difference compared to a normal distribution\n    p: 0.01\n    p_relation: \"<\"\n  - about: dataset 3 REST, optimal against live MCC\n    test: Fisher z-transform, difference compared to a normal distribution\n    p: 0.01\n    p_relation: \"<\"\n  - about: datasets 1 to 3 RUN2, optimal against live MCC\n    test: Fisher z-transform, difference compared to a normal distribution\n    p: 0.05\n    p_relation: \">\"\n  depends_on:\n  - figs5-thresholds-tradeoff\n  expected:\n{t4}  criterion: >-\n    The grid and simulation as in figs5-thresholds-tradeoff, in each of the six epochs; the\n    optimum is the grid point with the highest MCC (ties broken by the lowest out-of-burst rate,\n    a choice made here). Optimal thresholds have a tolerance of one grid step (0.25 SD, 0.05), as\n    the MCC surface can be flat near its maximum; other values the larger of 10% and 0.005, as\n    printed to two decimals. The difference test is the Methods' Fisher z comparison with\n    sigma = sqrt(1/(N1-3) + 1/(N2-3)), N the samples of each correlation (read as in\n    fig4b-unbiased-measures-above-chance); one- and two-sided p are both run, the paper does not\n    say which. The live MCC compared is read as (a) the simulated MCC at the live thresholds, (b)\n    the live MCC of Table 3. Reproduced when, under one reading, the three REST gains are\n    significant at the stars of Table 4 and the three RUN2 gains are not significant at 0.05,\n    with at least 24 of the 30 values within tolerance.\n- id: table4-run2-lower-mua\n  statement: >-\n    In RUN2 the best correlation was reached at the live sharpness threshold with a lower MUA\n    threshold, so the live parameters gave a far lower rate of non-burst detections than the\n    optimal ones.\n  source: Results, Effect of parameters on replay content detection, paragraph 4; Figure 5b; Table 4\n  quote: >-\n    Moreover, the highest correlation for RUN2 was obtained at the same θ s h a r p used in the\n    live tests, but with lower θ m u a thresholds ( Figure 5a , bottom; Table 4 ), thus allowing\n    for a dramatically lower FP non_burst rate than the parameters that maximize the Matthews\n    correlation coefficient\n  depends_on:\n  - table4-rest-suboptimal\n  criterion: >-\n    From the simulation of table4-rest-suboptimal. Reproduced when in each RUN2 epoch the optimal\n    theta_sharp equals 0.65 (within one grid step), the optimal theta_mua is below 3, and the\n    out-of-burst rate at the optimum is at least three times that at the live thresholds (Table 4\n    gives 28.57 against 1.83, 5.68 against 1.05 and 30.81 against 7.46 per min; \"dramatically\" is\n    read as the smallest of these ratios, about 4, rounded down).\n- id: figs5-accuracy-latency-unaffected\n  statement: >-\n    Content accuracy and detection latency were largely unaffected by the MUA and sharpness\n    thresholds.\n  source: Results, Effect of parameters on replay content detection, paragraph 5; Figure 5, supplements 1e,f and 2e,f\n  quote: >-\n    Both content accuracy and detection latency were largely unaffected by changes in θ m u a or\n    θ s h a r p thresholds\n  depends_on:\n  - figs5-thresholds-tradeoff\n  criterion: >-\n    From the simulation of figs5-thresholds-tradeoff (dataset 2 REST and RUN2; the other datasets\n    shown). \"Largely unaffected\" has no number; it is read as the content accuracy and the median\n    relative identification latency staying within 10% of their values at the live thresholds,\n    over the grid points where at least one true positive occurs, for (a) the two one-parameter\n    sweeps of the code, or (b) the 10th to 90th percentile of the whole grid. Reproduced when,\n    under one reading, both measures hold in both epochs.\n- id: figs5-3-window-tradeoff\n  statement: >-\n    Larger time bins or more bins in the integration window improve detection performance (higher\n    Matthews correlation) and worsen detection latency.\n  source: Figure 5, supplement 3 legend; Results, Effect of parameters on replay content detection, paragraph 5\n  quote: >-\n    Note that larger N bins and/or bin size result in both an improved detection performance (i.e.\n    higher Matthews correlation coefficient; top left) and worse detection latency (bottom left)\n  criterion: >-\n    Offline playback with bin size and N bins varied (binsize_history_fromoffline.py, dataset 2\n    REST and RUN2); the range of bin sizes and N bins is not in the paper, the readings are the\n    values the code's saved posteriors allow (10 and 20 ms bins appear in its configs) with N bins\n    from 1 to 6. The thresholds at each point are open, read as (a) the live thresholds, (b)\n    those maximizing MCC at that point. Reproduced when, under one reading, the Spearman\n    correlation of the window length (bin size times N bins) with MCC is positive and with median\n    relative latency is positive, in both epochs.\n- id: fig6a-tetrodes-improve-detection\n  statement: >-\n    Replay identification and classification improve with more tetrodes, with higher Matthews\n    correlation and content accuracy; the correlation does not saturate at 14 tetrodes and rises\n    most from 10 tetrodes up.\n  source: Results, Online detection of replay content requires sufficiently high sampling, paragraphs 3 and 4; Figure 6a\n  quote: >-\n    As expected, replay identification and classification performance improved when more tetrodes\n    were included, as evidenced by higher correlation and content accuracy measures ( Figure 6a )\n    ... Matthews correlation coefficient does not appear to saturate at the maximum number of\n    tetrodes in the test dataset (14) ... Interestingly, Matthews correlation shows little\n    variation for low number of tetrodes and improves most strongly from 10 tetrodes and up\n  depends_on:\n  - figs5-thresholds-tradeoff\n  criterion: >-\n    Dataset 2, REST and RUN2. For each subset size from 1 to 14, all combinations or 50 random\n    ones, whichever is fewer; spikes replayed through the decoder with the subset's encoding\n    model; thresholds optimized for MCC per subset over the grid of figs5-thresholds-tradeoff; the\n    reference from the full data (Methods, Testing the effect of data availability;\n    detectability_undersampling.py). Reproduced when, in both epochs, the median MCC and median\n    content accuracy per size have a positive Spearman correlation with size, the median MCC at\n    14 exceeds that at 13, and the rise in median MCC from 10 to 14 tetrodes is larger than from 1\n    to 10.\n- id: fig6a-latency-and-nonburst\n  statement: >-\n    Relative detection latency decreases marginally with the number of tetrodes, while the\n    non-burst detection rate stays low for REST and varies for RUN2.\n  source: Results, Online detection of replay content requires sufficiently high sampling, paragraph 3; Figure 6a\n  quote: >-\n    Relative detection latency decreased marginally with the number of tetrodes; whereas FP\n    non_burst rate remained low for REST and was variable for RUN2\n  depends_on:\n  - fig6a-tetrodes-improve-detection\n  criterion: >-\n    From the subsampling of fig6a-tetrodes-improve-detection. Reproduced when the Spearman\n    correlation of median relative latency with tetrode number is negative in both epochs, and the\n    REST non-burst rate stays below the highest live REST rate of Table 2 (2.37 per min) at every\n    size, while the RUN2 rate has a larger spread across subsets than REST.\n- id: figs6-1-sensitivity-drives-mcc\n  statement: >-\n    The rise in Matthews correlation with more tetrodes comes mainly from higher sensitivity and\n    lower false discovery and false omission rates.\n  source: Results, Online detection of replay content requires sufficiently high sampling, paragraph 4; Figure 6, supplement 1a,c\n  quote: >-\n    The higher Matthews correlation was mainly due to an increased sensitivity and a reduction in\n    false discovery and omission rates ( Figure 6—figure supplement 1a,c )\n  depends_on:\n  - fig6a-tetrodes-improve-detection\n  criterion: >-\n    From the subsampling of fig6a-tetrodes-improve-detection. Reproduced when, in both epochs,\n    the median sensitivity per size correlates positively with size and the median FDR and FOR\n    negatively (Spearman), and the change in sensitivity from 1 to 14 tetrodes is larger than the\n    change in false-positive rate.\n- id: figs6-2-mua-sharpness-separation\n  statement: >-\n    With more tetrodes the per-tetrode MUA rate varies less within 10 ms bins and separates\n    non-burst, non-replay burst and replay burst periods better, and posterior sharpness\n    increases.\n  source: Results, Online detection of replay content requires sufficiently high sampling, paragraph 2; Figure 6, supplement 2\n  quote: >-\n    Consistent with a higher signal-to-noise ratio, a higher tetrode number decreased the\n    variability of the MUA rate estimate within 10 ms bins and increased the separability of the\n    MUA rate distributions for non-burst periods, bursts without replay and bursts with replay ...\n    The sharpness of the posterior probability distributions increased with higher tetrode\n    numbers\n  depends_on:\n  - replay-fraction\n  criterion: >-\n    Dataset 2, REST and RUN2, tetrode subsets as in fig6a-tetrodes-improve-detection\n    (mua_undersampling.py, sharpness_undersampling.py). Per 10 ms bin, MUA rate per tetrode and\n    sharpness, grouped into bins outside bursts, in non-replay bursts and in replay bursts.\n    Separability is the Hellinger distance between group distributions (Figure 6, supplement 2);\n    the histogram bins are a plotting choice, taken as 50 equal bins over the pooled range.\n    Reproduced when, in both epochs, the SD of the MUA rate falls with size, the Hellinger\n    distances of MUA between the three groups rise with size, and the mean sharpness rises with\n    size (Spearman, on medians per size).\n- id: fig6bc-run-decoding-weak-predictor\n  statement: >-\n    Cross-validated run decoding improves with more tetrodes, rapidly up to four and gradually\n    after, so run decoding and replay detection performance are only weakly and non-linearly\n    related; low run decoding error is necessary but not sufficient for accurate online replay\n    detection.\n  source: Results, Online detection of replay content requires sufficiently high sampling, paragraph 5; Figure 6b,c\n  quote: >-\n    Run-decoding performance improved rapidly up to four tetrodes and more gradually for higher\n    tetrode counts. As a result, replay detection performance and run decoding performance show a\n    low and highly non-linear correlation ( Figure 6c ), which suggests that a low run-decoding\n    error (e.g. median error below 10 cm) is a necessary although not sufficient condition for\n    accurate online replay detection\n  depends_on:\n  - fig6a-tetrodes-improve-detection\n  criterion: >-\n    Dataset 2 RUN1, cross-validated as in figs1-3-run1-decoding, for each tetrode subset of\n    fig6a-tetrodes-improve-detection (decoding_error_degraded.py). Reproduced when the median\n    in-arm error falls more from 1 to 4 tetrodes than from 4 to 14, and across subsets the\n    Pearson correlation between median in-arm error and MCC is weaker in magnitude than the\n    Spearman correlation of MCC with tetrode number, with subsets of median error below 10 cm\n    spanning a range of MCC at least as wide as half the full range of MCC. \"Low\" correlation is\n    read as |r| < 0.5, a choice made here; the value is reported either way.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd /tmp/claude && python - <<'EOF'
import json,os
b=json.load(open(os.environ['TMPDIR']+'/blocks.json'))
s=open('ciliberti-template.yaml').read()
for k,v in b.items(): s=s.replace('{'+k+'}',v)
s=s.replace("Online detection of replay content requires sufficiently high sampling, paragraph","Online detection of replay content requires sufficiently high sampling of ensemble activity, paragraph")
old=s[s.index("    fig6a-tetrodes-improve-detection (decoding_error_degraded.py). Reproduced"):]
new="""    fig6a-tetrodes-improve-detection (decoding_error_degraded.py). Reproduced when the median
    in-arm error falls more from 1 to 4 tetrodes than from 4 to 14, and across subsets the
    Pearson correlation between median in-arm error and MCC is low, read as |r| < 0.5 (a choice
    made here; the paper gives no number), in both REST and RUN2. The value is reported either
    way.
"""
s=s.replace(old,new)
open('claims/ciliberti-2018.yaml','w').write(s)
EOF
cd  && python tools/claims_check.py claims/ciliberti-2018.yaml paper/10.7554-elife.36275.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/^    unit: %$/    unit: "%"/' claims/ciliberti-2018.yaml && python tools/claims_check.py claims/ciliberti-2018.yaml paper/10.7554-elife.36275.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Checker passes. Now removing em dashes from quotes (cutting with "...") and checking the style rules.

**Agent calls Bash**

```bash
python - <<'EOF'
p='claims/ciliberti-2018.yaml'
s=open(p).read()
rep={
"""    Across the three sessions, 35.3% of reference bursts were associated with replay (1238/3506;
    REST — 18.5%, 244/1321; RUN2 ﻿— 45.5%, 994/2185), of which 25.8% were classified as putative
    joint replay events that span more than one maze arm""":
"""    Across the three sessions, 35.3% of reference bursts were associated with replay (1238/3506;
    REST ... 18.5%, 244/1321; RUN2 ... 45.5%, 994/2185), of which 25.8% were classified as
    putative joint replay events that span more than one maze arm""",
"""    which required only a few traversals of the maze ( Figure 1—figure supplement 4 )""":
"""    Cross-validation showed good decoding performance in RUN1 with a median error below 10 cm
    ... which required only a few traversals of the maze""",
"""    increase in false-omission rate during both REST ( Figure 5—figure supplement 1 ) and RUN2 (
    Figure 5—figure supplement 2 )""":
"""    increase in false-omission rate during both REST""",
"""    false discovery and omission rates ( Figure 6—figure supplement 1a,c )""":
"""    false discovery and omission rates""",
}
for a,b in rep.items():
    assert a in s, a[:40]
    s=s.replace(a,b)
open(p,'w').write(s)
EOF
grep -n "—\|–\|rather\|﻿" claims/ciliberti-2018.yaml; python - <<'EOF'
import re
for i,l in enumerate(open('claims/ciliberti-2018.yaml'),1):
    m=re.match(r'^\s*-?\s*[a-z_]+: (.*)$',l)
    if m and not m.group(1).startswith(('>','"',"'")) and ': ' in m.group(1): print(i,l.rstrip())
EOF
python tools/claims_check.py claims/ciliberti-2018.yaml paper/10.7554-elife.36275.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ciliberti-2018.yaml",
 "old_string": "    affecting\"; the margin taken is the protocol's 10%. Reproduced when, for every compression\n    threshold from 1 to 2.5 (in steps of 0.5), the median decoding error is within 10% of the\n    median error without compression (threshold 0, as the code calls the uncompressed model).",
 "new_string": "    affecting\"; the margin taken is the protocol's 10%. The levels plotted are not listed in the\n    text; they are read as 1, 1.5, 2 and 2.5. Reproduced when, at each of them, the median\n    decoding error is within 10% of the median error without compression (threshold 0)."
}
```

```
The file claims/ciliberti-2018.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/ciliberti-2018.yaml paper/10.7554-elife.36275.txt && git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/ciliberti-2018.yaml`. The quote checker reports 37 claims, 32 quotes, 17 statistical values and 0 problems. Nothing was committed.

**Text read.** The version of record, PMC6207426, as JATS XML from Europe PMC. This covers the Results, Discussion, Methods, all figure and figure-supplement legends, and Tables 1 to 4. The paper has no separate supplement, so nothing the results rest on is missing. There was no PDF, so no value was read from a figure. One cell of Table 1 (dataset 2 REST replay bursts) is garbled in the text as "68b) F"; I recorded it as 68, which the totals in the Results fix.

**Code read.** The paper's analysis code, from its archived copy `elifesciences-publications/Ciliberti_Elife2018_RealTimeReplay` at commit d29a411. I did not read the Falcon server; the analysis code reimplements its classifier in `simulator.py`. The code settles several details:
- The sessions dated 2017-08-23, 24 and 25 are datasets 1 to 3.
- The MUA threshold is in SD above the RUN1 MUA mean.
- The parameter grid is 0 to 12 in steps of 0.25 SD (MUA) by 0 to 1 in steps of 0.05 (sharpness), with a 75 ms lock-out.
- The scoring rules for split joint events.
- The speed analysis uses RUN2 only.
- The latency "90% CI" is the 5th to 95th percentile of the latencies, not an interval on the median, so I used 10% tolerances.

**Claims.** 37 claims: 32 with quotes, 5 inferred from Tables 1 to 3. Two claims record statistics: the χ² test of the MCC (χ² > 50, p < 2×10⁻¹²) and the Fisher z comparisons of Table 4 (p < 0.001 and p < 0.01 for REST; RUN2 not significant). The three latency claims record the paper's printed "90% CI" intervals as intervals. Every claim has expected values or a criterion. For values printed to two decimals, the tolerance is at least 0.005.

**Open details and the readings named for each:**
- **Which "test dataset" Figure 1c used:** any of the three sessions. The compression levels plotted are read as 1, 1.5, 2 and 2.5.
- **REST and RUN2 summary values for FOR, FDR and content accuracy:** either the median over the three epochs of that type, or pooled confusion matrices. The medians match the text for FOR and FDR. For content accuracy, the median gives 0.99 for RUN2 where the text says 0.95, so pooling is likely there.
- **"Long reference replay bursts":** all detected bursts over 100 ms (the Figure 4 legend) or replay bursts over 100 ms (the text).
- **Table 2 latencies:** all detected bursts or true positives only.
- **N in χ² = N×MCC² and in the Fisher test:** the sum of the confusion-matrix cells or the number of bursts. For the Fisher test: one- or two-sided, and whether the live MCC is the simulated value or the Table 3 value.
- **Reward platform in linear position:** beyond the 90 cm arm, or the last 20 cm of each arm.
- **Burst rate denominator:** epoch length or recorded time.
- **Epoch for Figure 1d and the Figure 5 supplements:** taken as dataset 1 REST (from the code's config) and dataset 2, with the other epochs shown.
- **Integration-window grid and the thresholds used there (Figure 5, supplement 3):** live or optimized thresholds.
- **Burst detection:** the code's config differs from the Methods (5 ms bins, no smoothing, no detrending). The Methods govern and the code's values are a variant.

**Qualitative words with no number in the paper.** "Small", "very few", "a few laps", "largely unaffected", "dramatically", "low correlation" and "low" stress-test latency got thresholds that I chose, and each criterion says so. Every one of these choices is the reader's, not the paper's.

**Missing from the paper.**
- No code computes the χ² or Fisher tests; they come from the Methods alone.
- The Methods' equations are lost in the flattened text, but their content is restated in words and in the code.
- The stress-test recordings may not be in hc-19; that claim leaves this to the author.
- Values shown only in figures are not recorded.

## End of run

34 turns, 6 minutes, $2.89 at API prices, result: success.
