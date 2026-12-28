# millman-2020 · claims · run 48148924133

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/; cat claims/fouke-2025.yaml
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
cat claims/fouke-2025.yaml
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
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,400p tools/claims_check.py | head -250; wc -l paper/*.txt; head -30 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Let me read the whole paper.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.55130.txt",
 "offset": 30,
 "limit": 360
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.55130.txt",
 "offset": 30,
 "limit": 130
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.55130.txt",
 "offset": 160,
 "limit": 230
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Full text with Methods is present; no PDF. Now the code.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/AllenInstitute/Contrast_Analysis && cd Contrast_Analysis && git log --oneline | head -5 && git cat-file -t c7ddda11647093e8a0173dbd2a1986ac6239c821; find . -type f -not -path './.git/*' | head -50; wc -l $(find . -name '*.py')
```

```
2994d41 updated to python 3.7
c7ddda1 added license
f0ed474 initial commit
8b2cf91 Initial commit
commit
./SSN_flexible_size.py
./contrast_utils.py
./contrast_single_cell_trace_figures.py
./contrast_model_selection.py
./duplicate_rois.csv
./targeted_manifest.csv
./contrast_metrics.py
./contrast_GLM.py
./contrast_decoder.py
./chisq_categorical.py
./contrast_analysis.py
./README.md
./contrast_running.py
  1181 ./SSN_flexible_size.py
   367 ./contrast_utils.py
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && git checkout -q c7ddda1 && cat README.md && head -5 targeted_manifest.csv && wc -l targeted_manifest.csv duplicate_rois.csv && cat contrast_utils.py
```

```
Exit code 1
# Contrast_Analysis
#
# Allen Institute Software License - This software license is the 2-clause BSD
# license plus a third clause that prohibits redistribution for commercial
# purposes without further permission.
#
# Copyright 2017. Allen Institute. All rights reserved.
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions are met:
#
# 1. Redistributions of source code must retain the above copyright notice,
# this list of conditions and the following disclaimer.
#
# 2. Redistributions in binary form must reproduce the above copyright notice,
# this list of conditions and the following disclaimer in the documentation
# and/or other materials provided with the distribution.
#
# 3. Redistributions for commercial purposes are not permitted without the
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && cat contrast_metrics.py chisq_categorical.py
```

```
#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Mon Dec  9 16:54:03 2019

@author: dan
"""

import os
import numpy as np

from contrast_utils import grating_params, load_sweep_table, load_mean_sweep_events, get_peak_conditions
import chisq_categorical as chi

def compute_error_curve(pooled_responses,use_CI=False):
    
    (num_cells,num_conditions) = np.shape(pooled_responses)
    
    means = np.nanmean(pooled_responses,axis=0)
 
[... 570 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && ls; cat contrast_utils.py
```

```
README.md
SSN_flexible_size.py
chisq_categorical.py
contrast_analysis.py
contrast_metrics.py
contrast_running.py
contrast_utils.py
#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Mon Dec  9 16:44:52 2019

@author: dan
"""

import os, sys
import numpy as np
import pandas as pd

import simplejson
[... 289 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && grep -n "def \|chisq\|p<\|< *0\.\|0\.01\|0\.05\|scale=\|pool_sessions\|NLL\|test_SbC\|SbC\|percentile\|resultant\|CI\|bootstrap\|num_shuffles" contrast_analysis.py | head -150
```

```
31:# LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR
52:from contrast_metrics import compute_mean_condition_responses, compute_SEM_condition_responses, chi_square_all_conditions, pool_sessions, percentile_to_NLL, calc_DSI, calc_OSI, test_SbC, calc_resultant, condition_response_running
54:SIG_THRESH = 0.01
56:def the_whole_trick():
66:    plot_all_waterfalls(df,savepath,scale='blank_subtracted_NLL')
74:    plot_SbC_stats(df,savepath)
83:def plot_single_cell_example(df,savepath,cre,example_cell,example_session_idx=0):
147:def plot_all_waterfalls(df,savepath,scale='blank_subtracted_NLL'):
160:                resp, blank, p_all = pool_sessions(session_IDs,
163:                                                          scale=scale)
173:def get_cell_order_direction_sorted(df,area,cre,savepath):
177:    resp, blank, p_all = pool_sessions(session_IDs,
180:                                      scale='event')
191:def concatenate_contrasts(condition_responses):
200:def move_all_negative_to_bottom(cells_by_condition):
205:    all_neg = np.sum(cells_by_condition < 0.0,axis=1) == num_conditions
215:def plot_full_waterfall(cells_by_condition,
252:        percentile_ticks = [0.0001,0.001,0.01,0.1,0.5,0.9,0.99,0.999,0.9999]
253:        NLL_ticks = percentile_to_NLL(percentile_ticks,num_shuffles=200000)
255:        cbar = plt.colorbar(im,ax=ax,ticks=NLL_ticks,orientation='horizontal')
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && sed -n 50,82p contrast_analysis.py; sed -n 147,200p contrast_analysis.py; sed -n 290,352p contrast_analysis.py; sed -n 477,512p contrast_analysis.py; sed -n 554,780p contrast_analysis.py
```

```
from contrast_running import populate_curve_dict, plot_from_curve_dict
from contrast_utils import grating_params, get_sessions, get_analysis_QCd, load_mean_sweep_events, load_mean_sweep_running, load_sweep_table, shorthand, dataset_params, get_cre_colors, get_peak_conditions, select_peak_contrast, sort_by_weighted_peak_direction, center_of_mass_for_list, center_direction_zero
from contrast_metrics import compute_mean_condition_responses, compute_SEM_condition_responses, chi_square_all_conditions, pool_sessions, percentile_to_NLL, calc_DSI, calc_OSI, test_SbC, calc_resultant, condition_response_running

SIG_THRESH = 0.01

def the_whole_trick():
    
    savepath = '[removed: a home directory path]/Desktop/contrast/'
    df = get_analysis_QCd(savepath)  

   ## FIGURE 1
    #1a
    plot_single_cell_example(df,savepath,cre='Rorb-IRES2-Cre',example_cell=15)
    plot_single_cell_example(df,savepath,cre='Vip-IRES-Cre',example_cell=0)
    #1b
    plot_all_waterfalls(df,savepath,scale='blank_subtracted_NLL')
    make_direction_legend(savepath)
    #1c
    plot_direction_vector_sum_by_contrast(df,savepath)
[... 387 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && sed -n 40,200p contrast_running.py | grep -v "^\s*$" | head -170
```

```
inset_x_dir = [-45,45,135,225,315]
    inset_direction_labels = ['blank','-90','0','90','180']
    inset_x_pref = [-45,45,135,225,315]
    inset_pref_labels = ['blank','-90','0','90','180']
    make_errorbars_plot_running(run_contrast_pooled,
                                stat_contrast_pooled,
                                x_con,
                                contrast_labels,
                                'Contrast',
                                area,
                                cre,
                                num_sessions,
                                shorthand(area)+'_'+shorthand(cre)+'_'+pass_type,
                                'contrast',
                                savepath
                                )
    make_errorbars_plot_running(run_direction_pooled_low,
                                stat_direction_pooled_low,
                                x_dir,
                                direction_labels,
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && sed -n 1,40p contrast_running.py | grep -v "^#"; sed -n 200,501p contrast_running.py | grep -n "def \|low\|high\|blank\|mean\|nan" | head -60
```

```
"""
Created on Mon Dec  9 16:39:54 2019

@author: dan
"""

import numpy as np
import matplotlib
import matplotlib.pyplot as plt

from contrast_utils import shorthand, grating_params, get_cre_colors, select_peak_direction, align_to_prefDir
from contrast_metrics import compute_error_curve

def plot_from_curve_dict(curve_dict,pass_type,area,cre,num_sessions,savepath):
    
    plot_pooled_mat(np.nanmean(get_from_curve_dict(curve_dict,'conXdir',pass_type+'_run',''),axis=0),area,cre,pass_type+'_run',savepath)
    plot_pooled_mat(np.nanmean(get_from_curve_dict(curve_dict,'conXdir',pass_type+'_stat',''),axis=0),area,cre,pass_type+'_stat',savepath)
   
    run_contrast_pooled = get_from_curve_dict(curve_dict,'contrast',pass_type+'_run','')
    stat_contrast_pooled = get_from_curve_dict(curve_dict,'contrast',pass_type+'_stat','')
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && git show --stat 2994d41 | head -30; git log -1 --format=%ci 2994d41; git checkout -q 2994d41; grep -n "def \|AIC\|num_shuffles\|shuffle\|SIG\|0\.01\|0\.05\|bootstrap\|p_val\|pval" contrast_model_selection.py | head -60
```

```
commit 2994d41e793a06b293a0e8fcecd6722ad2fd3585
Author: Daniel Millman <[removed: an e-mail address]>
Date:   Wed Nov 25 00:38:41 2020 -0800

    updated to python 3.7

 SSN_flexible_size.py                  | 1034 +++++++++++++++++++++++++--------
 contrast_GLM.py                       |  679 ++++++++++++++++++++++
 contrast_analysis.py                  |  778 +++++++++++++++++++++----
 contrast_decoder.py                   |  143 +++++
 contrast_metrics.py                   |    6 +-
 contrast_model_selection.py           |  303 ++++++++++
 contrast_running.py                   |  222 ++++++-
 contrast_single_cell_trace_figures.py |  514 ++++++++++++++++
 contrast_utils.py                     |  213 ++++---
 duplicate_rois.csv                    |   42 ++
 targeted_manifest.csv                 |  104 ++++
 11 files changed, 3598 insertions(+), 440 deletions(-)
2020-11-25 00:38:41 -0800
17:SIG_THRESH = 0.01
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && git checkout -q 2994d41 && sed -n 48,165p contrast_model_selection.py; sed -n 209,303p contrast_model_selection.py
```

```
def LP_HP_model_selection(session_ID,savepath,do_plot=False):
    
    if os.path.isfile(savepath+str(session_ID)+'_model_AIC.npy'):
        model_AIC = np.load(savepath+str(session_ID)+'_model_AIC.npy')
        low_pass_params = np.load(savepath+str(session_ID)+'_LP_params.npy')
        high_pass_params = np.load(savepath+str(session_ID)+'_HP_params.npy')
        band_pass_params = np.load(savepath+str(session_ID)+'_BP_params.npy')
    else:
    
        directions, __ = grating_params()
        
        sweep_table = load_sweep_table(savepath,session_ID)
        mean_sweep_events = load_mean_sweep_events(savepath,session_ID)
       
        (num_sweeps,num_cells) = np.shape(mean_sweep_events)
        
        condition_responses, __ = compute_mean_condition_responses(sweep_table,mean_sweep_events)
        
        p_all = chi_square_all_conditions(sweep_table,mean_sweep_events,session_ID,savepath)
        sig_cells = p_all < SIG_THRESH
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && grep -n "def \|SIG_THRESH =\|num_shuffles\|p_val\|pval\|proportion\|fraction\|percent" contrast_analysis.py | head -120; grep -n "num_shuffles" chisq_categorical.py contrast_metrics.py
```

```
52:from contrast_metrics import compute_error_curve, compute_mean_condition_responses, compute_SEM_condition_responses, chi_square_all_conditions, pool_sessions, percentile_to_NLL, calc_DSI, calc_OSI, test_SbC, calc_resultant, condition_response_running
58:SIG_THRESH = 0.01
60:def the_whole_trick(savepath):
72:def plot_Figure_1(df,savepath):
76:def plot_Figure_2(df,savepath):
79:    plot_fraction_responsive(df,savepath)    
98:def plot_Figure_2_supplement_1(df,savepath):
103:def plot_Figure_2_supplement_2(df,savepath):
107:def plot_Figure_3(df,savepath):
111:def plot_Figure_3_supplement_1(df,savepath):
115:def plot_Figure_4(df,savepath):
119:def plot_Figure_5(savepath):
131:def plot_fraction_responsive(df,savepath,verbose=True):
168:def plot_single_cell_examples(df,
198:def fluorescence_suppression(df,savepath):
265:def get_mean_condition_dff(stim_table,
287:def plot_all_waterfalls(df,savepath,scale='blank_subtracted_NLL'):
318:def get_cell_order_direction_sorted(df,area,cre,savepath):
336:def concatenate_contrasts(condition_responses):
345:def move_all_negative_to_bottom(cells_by_condition):
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && sed -n 60,167p contrast_analysis.py; sed -n 454,492p contrast_analysis.py; sed -n 927,984p contrast_analysis.py; sed -n 1051,1150p contrast_analysis.py; sed -n 1217,1280p contrast_analysis.py
```

```
def the_whole_trick(savepath):
    
    df = get_analysis_QCd(savepath)  

    plot_Figure_1(df,savepath)
    plot_Figure_2(df,savepath)
    plot_Figure_2_supplement_1(df,savepath)
    plot_Figure_2_supplement_2(df,savepath)
    plot_Figure_3(df,savepath)
    plot_Figure_4(df,savepath)
    plot_Figure_5(savepath)
                    
def plot_Figure_1(df,savepath):
    
    plot_single_cell_examples(df,savepath)
    
def plot_Figure_2(df,savepath):
    
   #  #2a
    plot_fraction_responsive(df,savepath)    
[... 349 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && git diff c7ddda1 2994d41 -- contrast_metrics.py chisq_categorical.py | head -60; grep -n "def \|cv\|fold\|LinearSVC\|SVC\|running_threshold\|score" contrast_decoder.py | head -40
```

```
diff --git a/contrast_metrics.py b/contrast_metrics.py
index ac580b5..96ed47b 100644
--- a/contrast_metrics.py
+++ b/contrast_metrics.py
@@ -301,7 +301,7 @@ def pool_sessions(session_IDs,pool_name,savepath,scale='blank_subtracted_NLL'):
     
     else:
         
-        print 'Pooling sessions for ' + pool_name
+        print('Pooling sessions for ' + pool_name)
         
         directions, contrasts = grating_params()
         
@@ -312,7 +312,7 @@ def pool_sessions(session_IDs,pool_name,savepath,scale='blank_subtracted_NLL'):
         curr_cell = 0
         for session_ID in session_IDs:
             
-            print str(session_ID)
+            print(str(session_ID))
             
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && sed -n 17,142p contrast_decoder.py | grep -v "^\s*$" | grep -v "plt\.\|ax\."
```

```
def decode_direction_from_running(df,savepath,save_format='svg'):
    directions,contrasts = grating_params()
    running_dict = {}
    areas, cres = dataset_params()
    for area in ['VISp']:
        for cre in cres:
            celltype = shorthand(area)+ ' ' + shorthand(cre)
            session_IDs = get_sessions(df,area,cre)
            num_sessions = len(session_IDs)
            if num_sessions > 0:
                savename = shorthand(area)+'_'+shorthand(cre)+'_running_direction_decoder.npy'
                if os.path.isfile(savepath+savename):
                    #decoder_performance = np.load(savepath+savename)
                    running_performance = np.load(savepath+shorthand(area)+'_'+shorthand(cre)+'_running_direction_decoder.npy')
                else:
                    #decoder_performance = []
                    running_performance = []
                    for i_session,session_ID in enumerate(session_IDs):
                        #mean_sweep_events = load_mean_sweep_events(savepath,session_ID)
                        mean_sweep_running = load_mean_sweep_running(session_ID,savepath)
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && grep -n "def \|alpha\|L1\|l1\|Poisson\|GLM\|fit_regularized\|lambda\|leave\|SIG_THRESH\|run_thresh\|running_threshold\|>= *1\|CI\|bootstrap\|mean(axis" contrast_GLM.py | head -80
```

```
17:def model_GLM(df,savepath):
28:                print(shorthand(cre)+ ' lambda used: ' + str(lamb))
32:                glm = sm.GLM(y,X,family=sm.families.Poisson())
34:                res = glm.fit_regularized(method='elastic_net',
35:                                          alpha=lamb,
37:                                          L1_wt=1.0, # 1.0:all L1, 0.0: all L2
46:                plot_param_CI(res,area,cre,savepath)
50:def plot_y(X,y,area,cre,savename,savepath):
61:    plot_pooled_mat(run_resp-run_blank_resp,area,cre,'GLM_run_'+savename,savepath)
62:    plot_pooled_mat(stat_resp-stat_blank_resp,area,cre,'GLM_stat_'+savename,savepath)
64:def extract_tuning_curves(y):
75:def get_condition_rows():
95:def plot_param_CI(res,area,cre,savepath,PARAM_TOL=1E-2,save_format='svg'):
100:    CI = np.array(res.conf_int(alpha=0.05))
101:    CI_lb = unpack_params(CI[:,0])
102:    CI_ub = unpack_params(CI[:,1])
139:        param_CI_lb = CI_lb[param_name]
140:        param_CI_ub = CI_ub[param_name]
145:            param_CI_lb = center_dir_on_zero(param_CI_lb)
146:            param_CI_ub = center_dir_on_zero(param_CI_ub)
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && sed -n 17,48p contrast_GLM.py; sed -n 490,678p contrast_GLM.py | grep -v "^\s*$"
```

```
def model_GLM(df,savepath):
    
    for area in ['VISp']:
        for cre in ['Vip-IRES-Cre','Sst-IRES-Cre','Cux2-CreERT2']:
            
            session_IDs = get_sessions(df,area,cre)
            savename = shorthand(area)+'_'+shorthand(cre)
            if len(session_IDs) > 0:
                
                lamb = K_session_cross_validation(session_IDs,savename,savepath)
                
                print(shorthand(cre)+ ' lambda used: ' + str(lamb))
                
                X, y = construct_pooled_Xy(session_IDs,savepath)

                glm = sm.GLM(y,X,family=sm.families.Poisson())
                
                res = glm.fit_regularized(method='elastic_net',
                                          alpha=lamb,
                                          maxiter=200,
[... 160 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && grep -n "Start\|End\|window\|30\b\|frames\|mean_sweep\|sweep_events" contrast_single_cell_trace_figures.py contrast_analysis.py | head -40; sed -n 198,286p contrast_analysis.py | grep -v "^\s*$" | grep -v "plt\.\|ax\."
```

```
contrast_single_cell_trace_figures.py:19:    mse = 3000.0*cu.load_mean_sweep_events(savepath,session_ID)
contrast_single_cell_trace_figures.py:99:                                   window_t=60.0,#seconds
contrast_single_cell_trace_figures.py:100:                                   frames_per_sec=30.0,
contrast_single_cell_trace_figures.py:102:                                   prestim_frames=30):
contrast_single_cell_trace_figures.py:105:    sweep_events = cu.load_sweep_events(savepath,session_ID)
contrast_single_cell_trace_figures.py:108:    num_sweeps_to_plot = int(window_t / sweep_t)
contrast_single_cell_trace_figures.py:109:    window_frames = int(window_t*frames_per_sec)
contrast_single_cell_trace_figures.py:111:    sweep_frames = int(sweep_t*frames_per_sec)
contrast_single_cell_trace_figures.py:121:        first_window_frame = int(sweep_table['Start'][first_sweep]) - prestim_frames
contrast_single_cell_trace_figures.py:123:        trace_t = np.arange(0,window_frames) / frames_per_sec
contrast_single_cell_trace_figures.py:124:        trace_dFF = traces[cell_idx,first_window_frame:(first_window_frame+window_frames)]
contrast_single_cell_trace_figures.py:126:        trace_events = np.zeros((window_frames,))
contrast_single_cell_trace_figures.py:128:            this_sweep_events = sweep_events[i_sweep+first_sweep,cell_idx]
contrast_single_cell_trace_figures.py:129:            trace_events[int(i_sweep*sweep_frames):int((i_sweep+1)*sweep_frames)] = this_sweep_events
contrast_single_cell_trace_figures.py:178:                         sweep_events,
contrast_single_cell_trace_figures.py:193:    cell_max = get_max_event_magnitude(sweep_events,cell_idx)
contrast_single_cell_trace_figures.py:199:    plot_blank_raster(ax,sweep_table,sweep_events,cell_idx,cell_max)
contrast_single_cell_trace_figures.py:206:        plot_single_raster(ax,sweep_table,sweep_events,cell_idx,contrast,directions[peak_dir[cell_idx]],cell_max)
contrast_single_cell_trace_figures.py:221:        plot_sin
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && head -3 targeted_manifest.csv; python3 -c "
import pandas as pd
m=pd.read_csv('targeted_manifest.csv').drop_duplicates(subset='ophys_session_id')
v=m[m.targeted_structure=='VISp']
print(v.groupby('genotype_name').agg(sessions=('ophys_session_id','nunique'),mice=('specimen_id','nunique')))
print(m.targeted_structure.value_counts())
"; head -3 duplicate_rois.csv; grep -rn "duplicate_rois" *.py | head
```

```
,date_of_acquisition,donor_name,genotype_name,imaging_depth,ophys_experiment_id,ophys_experiment_state,ophys_session_id,project_code,specimen_id,stimulus_name,storage_directory,targeted_structure
0,2018-04-12 15:26:00,Rbp4-Cre_KL100;Camk2a-tTA;Ai93(NC)-373112,Rbp4-Cre_KL100,375,683250025,passed,682746585,VisCodingTargetedContrast,661968859,VisCodingTargetedContrast,/allen/programs/braintv/production/neuralcoding/prod48/specimen_661968859/ophys_session_682746585/,VISp
1,2018-04-26 19:37:07,Rorb-IRES2-Cre;Camk2a-tTA;Ai93-378346,Rorb-IRES2-Cre,275,691199357,passed,690751383,VisCodingTargetedContrast,671540231,VisCodingTargetedContrast,/allen/programs/braintv/production/neuralcoding/prod50/specimen_671540231/ophys_session_690751383/,VISl
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import pandas as pd
ModuleNotFoundError: No module named 'pandas'
,session_ID,cell_idx,is_duplicate
0,695640480.0,0.0,False
1,695640480.0,1.0,False
contrast_utils.py:304:    duplicate_cells = pd.read_csv(savepath+'duplicate_rois.csv')
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && python3 -c "
import csv,collections
rows=list(csv.DictReader(open('targeted_manifest.csv')))
seen={};
for r in rows: seen.setdefault(r['ophys_session_id'],r)
d=collections.defaultdict(lambda:[set(),set()])
for s,r in seen.items():
  d[(r['targeted_structure'],r['genotype_name'],r['imaging_depth'])][0].add(s); d[(r['targeted_structure'],r['genotype_name'],r['imaging_depth'])][1].add(r['specimen_id'])
for k,v in sorted(d.items()): print(k,len(v[0]),'sessions',len(v[1]),'mice')
"; sed -n 290,330p contrast_utils.py; python3 -c "
import csv; r=list(csv.DictReader(open('$TMPDIR/Contrast_Analysis/duplicate_rois.csv'))); print(len(r), sum(x['is_duplicate']=='True' for x in r))"
```

```
('VISal', 'Camk2a-CreERT2', '175') 1 sessions 1 mice
('VISal', 'Cux2-CreERT2', '175') 5 sessions 5 mice
('VISal', 'Rorb-IRES2-Cre', '275') 4 sessions 3 mice
('VISal', 'Sst-IRES-Cre', '275') 9 sessions 6 mice
('VISam', 'Cux2-CreERT2', '175') 6 sessions 4 mice
('VISl', 'Cux2-CreERT2', '175') 6 sessions 4 mice
('VISl', 'Rorb-IRES2-Cre', '275') 4 sessions 3 mice
('VISl', 'Sst-IRES-Cre', '265') 1 sessions 1 mice
('VISl', 'Sst-IRES-Cre', '275') 6 sessions 5 mice
('VISl', 'Sst-IRES-Cre', '285') 1 sessions 1 mice
('VISp', 'Camk2a-CreERT2', '175') 1 sessions 1 mice
('VISp', 'Cux2-CreERT2', '175') 7 sessions 4 mice
('VISp', 'Ntsr1-Cre_GN220', '550') 6 sessions 4 mice
('VISp', 'Rbp4-Cre_KL100', '375') 4 sessions 3 mice
('VISp', 'Rorb-IRES2-Cre', '275') 4 sessions 3 mice
('VISp', 'Sst-IRES-Cre', '250') 1 sessions 1 mice
('VISp', 'Sst-IRES-Cre', '275') 7 sessions 5 mice
('VISp', 'Vip-IRES-Cre', '175') 6 sessions 3 mice
('VISpm', 'Cux2-CreERT2', '175') 6 sessions 3 mice
('VISpm', 'Rorb-IRES2-Cre', '275') 4 sessions 3 mice
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && grep -n "roi_duplications\|is_duplicate" *.py | head; grep -n "def load_mean_sweep_events" -A12 contrast_utils.py
```

```
contrast_analysis.py:51:from contrast_utils import roi_duplications, load_dff_traces, grating_params, get_sessions, get_analysis_QCd, load_sweep_events, load_mean_sweep_events, load_mean_sweep_running, load_sweep_table, shorthand, dataset_params, get_cre_colors, get_peak_conditions, select_peak_contrast, sort_by_weighted_peak_direction, center_of_mass_for_list, center_direction_zero
contrast_utils.py:201:    duplicate_cells = roi_duplications(session_ID,dandiset_path)
contrast_utils.py:232:    duplicate_cells = roi_duplications(session_ID,dandiset_path)
contrast_utils.py:270:    duplicate_cells = roi_duplications(session_ID,dandiset_path)
contrast_utils.py:302:def roi_duplications(session_ID,savepath):
contrast_utils.py:308:        return duplicate_cells['is_duplicate'].values[session_idx]
contrast_utils.py:312:#def roi_duplications(session_ID,savepath):
178:def load_mean_sweep_events(dandiset_path,session_ID):
179-    
180-    if os.path.isfile(dandiset_path+str(session_ID)+'_mean_sweep_events.npy'):
181-        mse = np.load(dandiset_path+str(session_ID)+'_mean_sweep_events.npy')
182-    else:
183-    
184-        nwb_path = get_nwb_path(dandiset_path,session_ID)
185-        nwb = h5py.File(nwb_path,mode='r')
186-        
187-        events = np.array(nwb['processing/brain_observatory_pipeline/l0_events/true_false_events/data'])
188-        sweep_table = load_sweep_table(dandiset_path,session_ID)
189-        
190-        num_neurons = np.shape(events)[0]
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && sed -n 140,300p contrast_utils.py
```

```
peak_contrast = np.zeros((num_cells,),dtype=np.uint8)
    for nc in range(num_cells):
        cell_max = np.nanmax(condition_responses[nc])
        is_max = condition_responses[nc] == cell_max
        
        if is_max.sum()==1:
            (direction,contrast) = np.argwhere(is_max)[0,:]
        else:
            print(str(is_max.sum())+' peaks')
            r = np.random.choice(is_max.sum())
            (direction,contrast) = np.argwhere(is_max)
            print(np.shape(direction))
            direction = direction[r]
            contrast = contrast[r]
        peak_direction[nc] = direction
        peak_contrast[nc] = contrast
        
    return peak_direction, peak_contrast

def load_sweep_table(dandiset_path,session_ID):
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/millman-2020.yaml 2>/dev/null; ls papers/ | head; grep -rl "000039" --include=*.yaml . 2>/dev/null | grep -v transcripts | head
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.7554/elife.55130
title: VIP interneurons in mouse primary visual cortex selectively enhance responses to weak but specific
  stimuli
datasets:
- archive: dandi
  id: 000039
  relation: primary
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml
./targets/description_papers.yaml
./papers/match/000039.yaml
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/match/000039.yaml | head -40; ls schemas/; python3 -c "import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"
```

```
# Whether each paper DANDI:000039 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dandi
  id: 000039
date: '2026-12-08'
papers:
- doi: 10.7554/elife.55130
  relation: IsDescribedBy
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others:
    - Zenodo:3509134
  verdict: primary
  by: agent
  reason: The paper's Data availability names DANDI 000039 as the data generated and analyzed, and its two-photon imaging of six Cre lines under drifting gratings of 8 directions and 6 contrasts matches the dataset description. The Zenodo DOI the checks found is the pandas software citation, not a dataset.
  evidence:
  - source: Data availability
[... 213 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[6000:])"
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
ls -t claims/*.yaml | head -3; f=$(ls -t claims/*.yaml | head -1); head -60 $f
```

```
claims/zhuang-2025.yaml
claims/zhu-2022.yaml
claims/zhong-2026.yaml
# Claims for Zhuang, Lemak, Sridhar & Nelson (2025), Brain 149:238-251, on dandiset 001177.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-10-28,
# protocol pilot-12 as stated in docs/protocol.md. The writer did not look at the dandiset's data or
# files; only its title and description on the archive were read. Claim fig1fg-delay-discounting
# was added by the check of 2026-10-28.
#
# Text read: the version of record (open access, CC BY), full text as served by Europe PMC
# (PMC12597312), with its one supplement, awaf312_supplementary_data.pdf (Figures S1 to S8 and
# legends, Supplementary Materials and methods, and Table 1, "Experimental analysis and
# statistics"). Figure panels of the main paper were not available as images; values in the main
# figure legends were read from the text. The pie-chart percentages of Figures S5D and S8A-B were
# read from the supplement PDF (pages 7 and 10), as the text holds only the legends.
#
# Code read. The paper links (1) UCSF-Nelson-Lab/ICD-Cognitive-Analysis, tag ICD, commit 5528e22
# (Zenodo doi:10.5281/zenodo.10703139, record 10703140): Python scripts that count task events per
# block of the delay discounting task (delay_discounting_task.py, phase2.py, phase3.py) and
# Summary_Cognitive.m, which averages each mouse's sessions within a condition, fits
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && python3 -c "
import csv,collections
rows=list(csv.DictReader(open('targeted_manifest.csv')))
seen={}
for r in rows: seen.setdefault(r['ophys_session_id'],r)
d=collections.defaultdict(lambda:[set(),set()])
for s,r in seen.items():
  if r['targeted_structure']=='VISp': d[r['genotype_name']][0].add(s); d[r['genotype_name']][1].add(r['specimen_id'])
for k,v in d.items(): print(k,len(v[0]),len(v[1]))
print(len(rows),len(seen))
"; python3 -c "
import csv,collections
r=list(csv.DictReader(open('duplicate_rois.csv')));print(collections.Counter((x['session_ID'],x['is_duplicate']) for x in r))"
```

```
Rbp4-Cre_KL100 4 3
Vip-IRES-Cre 6 3
Ntsr1-Cre_GN220 6 4
Rorb-IRES2-Cre 4 3
Sst-IRES-Cre 8 5
Cux2-CreERT2 7 4
Camk2a-CreERT2 1 1
103 100
Counter({('695640480.0', 'True'): 9, ('698783832.0', 'True'): 8, ('698783832.0', 'False'): 7, ('792319003.0', 'False'): 5, ('695640480.0', 'False'): 4, ('774835587.0', 'False'): 4, ('774835587.0', 'True'): 2, ('792319003.0', 'True'): 2})
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && grep -n "^def \|np.linspace\|np.arange" SSN_flexible_size.py | head -60; git checkout -q c7ddda1; grep -n "^def " SSN_flexible_size.py | head -40
```

```
12:def white_board():
24:def run_main_condition(savepath,save_format='svg'):
34:    input_strengths = np.linspace(0., Max_input,N_input_steps+1)
71:def VIP_SST_scale(W,net,savepath,steps_per_input=10):
75:    input_strengths = np.linspace(0., Max_input, N_input_steps+1)
77:    VIP_SST_scale = np.round(np.linspace(0.0,1.5,num=16),decimals=3)
117:                                   np.round(np.linspace(0.0,1.0,6),1),
123:                                   y_tick_vals = np.arange(0,100,20),
129:                                   np.round(np.linspace(0.0,1.0,6),1),
135:                                   y_tick_vals = np.arange(0,100,20),
141:                                   np.round(np.linspace(0.0,1.0,6),1),
147:                                   y_tick_vals = np.arange(0,100,20),
153:                                   np.round(np.linspace(0.0,1.0,6),1),
159:                                   y_tick_vals = np.arange(0,100,20),
169:                                np.round(np.linspace(0.0,1.0,6),1),
175:                                y_tick_vals = np.arange(0,100,20),
178:def PV_SST_ratio(W,net,savepath,steps_per_input=100):
182:    input_strengths = np.linspace(0., Max_input, N_input_steps+1)
184:    PV_SST_ratio = np.round(np.linspace(0.0,1.0,num=21),decimals=3)
248:                                   np.round(np.linspace(0.0,1.0,6),1),
[... 60 more lines not kept]
```

**Agent**

The full text with Methods is present, and I have read the linked code at the archived commit c7ddda1 and the later commit 2994d41. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/millman-2020.yaml",
 "content": "# Claims for Millman, Ocker, Caldejon, Kato, Larkin, Lee, Luviano, Nayan, Nguyen, North, Seid,\n# White, Lecoq, Reid, Buice & de Vries (2020), eLife 9:e55130, on dandiset 000039.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-08,\n# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dandiset's data or\n# files; only its title and description on the archive (as recorded in papers/match/000039.yaml)\n# were read.\n#\n# Text read: the version of record (open access), full text as served by Europe PMC (PMC7591255,\n# JATS flattened): main text, Materials and methods, all figure and figure supplement legends. The\n# paper has no separate supplement beyond its figure supplements, whose legends are in the text.\n# No PDF was available, so values shown only inside figures (the fractions of Figure 2a, 2d and 2e,\n# the p-values printed on Figure 2e, and the table Figure 1, source data 1) could not be read; no\n# claim takes an expected value from them.\n#\n# Code read. The paper links github.com/AllenInstitute/Contrast_Analysis, archived at Software\n# Heritage as swh:1:rev:c7ddda11647093e8a0173dbd2a1986ac6239c821 (commit c7ddda1, \"added\n# license\"). That commit holds contrast_analysis.py (Figures 1 to 3 as first numbered),\n# contrast_metrics.py, contrast_running.py, chisq_categorical.py, contrast_utils.py and\n# SSN_flexible_size.py. The one later commit, 2994d41 (2020-11-25, \"updated to python 3.7\"), adds\n# contrast_model_selection.py (Figure 2e fits), contrast_GLM.py (Figure 4), contrast_decoder.py\n# (Figure 2, figure supplement 1B), contrast_single_cell_trace_figures.py, targeted_manifest.csv\n# (the sessions analysed) and duplicate_rois.csv, renumbers the figure functions to the published\n# figures, and reads the dandiset's NWB files directly. Where only 2994d41 settles a detail, it is\n# cited as such; it postdates the paper by a month.\n#\n# Data the paper used. Two-photon calcium imaging (GCaMP6f, 30 Hz, 400 um field) in primary visual\n# cortex (VISp) of head-fixed mice on a running disc, Allen Brain Observatory pipeline. Cre lines and\n# depths: Vip-IRES-Cre;Ai148 (layer 2/3, 175 um), Sst-IRES-Cre;Ai148 (layer 4, 275 um),\n# Cux2-CreERT2;Camk2a-tTA;Ai93 (layer 2/3, 175 um), Rorb-IRES2-Cre;Camk2a-tTA;Ai93 (layer 4, 275\n# um), Rbp4-Cre_KL100;Camk2a-tTA;Ai93 (layer 5, 375 um), Ntsr1-Cre_GN220;Ai148 (layer 6, 550 um).\n# Stimulus: full-field drifting sinusoidal gratings, 0.04 cpd, 1 Hz, 8 directions in 45 degree\n# steps (0 degrees is horizontal front-to-back, nasal-to-temporal motion), 6 contrasts (5, 10, 20,\n# 40, 60, 80%), each 2 s followed by 1 s of grey, 15 to 24 repeats per condition, 30 interleaved\n# blank trials. Measured variables: dF/F, L0-penalized detected events, running speed. The text\n# gives n = 6 sessions from 3 mice for Vip. The code's targeted_manifest.csv lists for VISp (by\n# genotype, all depths) Vip 6 sessions / 3 mice, Sst 8 / 5 (seven at 275 um and one at 250 um),\n# Cux2 7 / 4, Rorb 4 / 3, Rbp4 4 / 3, Ntsr1 6 / 4, and one Camk2a-CreERT2 session that the code's\n# Cre list does not use; it also lists sessions in higher visual areas (VISal, VISam, VISl, VISpm,\n# VISrl), which the paper does not analyse.\n#\n# Method shared by the claims, from the Methods and the code:\n# - Sessions: VISp sessions of the six Cre lines, selected as the code does (get_sessions, by\n#   targeted structure and genotype). Cells imaged in more than one session are analysed only in\n#   their first session (Methods, Two-photon imaging); the code drops the ROIs flagged in\n#   duplicate_rois.csv (2994d41).\n# - Trial response: the mean of the cell's L0 event magnitudes over the frames of the trial, the\n#   2 s grating presentation (Results paragraph 2, \"mean event magnitude per second\"; code\n#   2994d41 load_mean_sweep_events, mean of l0_events from the epoch's start to stop). Condition\n#   response: the mean over trials of that condition. Peak condition: the direction and contrast\n#   with the largest condition response (code get_peak_conditions; ties broken at random).\n# - Responsive cells: the chi-square test of the Methods (Statistical test for responsiveness),\n#   49 conditions including blank, p < 0.01 against a shuffle null drawn with replacement across\n#   all trials; p is the fraction of shuffle statistics exceeding the observed one (code\n#   chisq_categorical.py).\n# - Running trials: mean running speed over the trial window >= 1 cm/s; stationary below\n#   (Methods, Stimulus tuning conditioned on locomotion behavior).\n# - Direction convention: the code takes 0 degrees from the NWB direction column as front-to-back.\n#\n# Details these sources leave open, with the readings allowed, used by several claims:\n# - O1, responsiveness statistic. The Methods define O_i as the mean response per condition and\n#   use 200,000 shuffles; the code (both commits) sums the responses per condition, with E scaled\n#   to the trial count, and uses 1000 shuffles. The Methods' version is the main reading, the\n#   code's a variant; a claim holds if it holds under either.\n# - O2, the Sst session at 250 um. The Methods say Sst mice were imaged at 275 um; the code's\n#   selection includes the 250 um session. Readings: with and without it.\n# - O3, the global orientation selectivity index. The flattened Methods formula reads\n#   sum(R e^{i theta})/sum(R) over directions at the preferred contrast; the code (calc_OSI) uses\n#   2 theta, |sum(R e^{2 i theta})|/sum(R). The PDF was not available to see whether a factor 2\n#   was lost in extraction. Both readings are run.\n# - O4, the null band for direction bias (Figure 2c). The legend gives a 95% interval for a\n#   population with uniform direction preferences, corrected for the six contrasts; code 2994d41\n#   draws vector sums of n cells with directions uniform over the eight and takes the one-tailed\n#   upper bound at family-wise alpha 0.05 (per-contrast alpha 1 - 0.95^(1/6)); code c7ddda1 used\n#   the 95th percentile, uncorrected. The 2994d41 bound is the main reading (it matches the\n#   legend); the c7ddda1 bound is a variant.\n# - O5, which cells enter Figure 3. The legend says \"all neurons\"; the code (both commits) uses\n#   responsive cells from experiments with at least three responsive cells, which the Methods also\n#   require (\"At least three responsive neurons needed to be present to include an experiment\").\n#   Readings: responsive cells (main), all cells of included experiments (variant).\nschema_version: 2\npaper: doi:10.7554/elife.55130\nclaims:\n- id: manifest-sessions\n  kind: link\n  statement: The dandiset holds the VISp sessions the paper's code analyses, by Cre line Vip 6\n    sessions from 3 mice, Sst 8 from 5, Cux2 7 from 4, Rorb 4 from 3, Rbp4 4 from 3 and Ntsr1 6\n    from 4, as listed in the code's targeted_manifest.csv.\n  source: Data availability; targeted_manifest.csv at commit 2994d41 of AllenInstitute/Contrast_Analysis\n  data: with_labels\n  criterion: Sessions are matched by the ophys session (or experiment) identifier of the manifest,\n    as the code's get_nwb_path matches file names. Reproduced when every VISp session of the six\n    Cre lines in the manifest is found in the dandiset with the manifest's genotype and imaging\n    depth; partially reproduced when at least 90% are; not reproduced otherwise. The number of\n    mice per line is reported. Figure 1, source data 1, which gives the paper's own counts of\n    cells, sessions and mice, was not available as text, so the counts are those of the manifest.\n- id: fig2a-majority-responsive\n  statement: The majority of imaged neurons are responsive to the grating set, by the bootstrapped\n    chi-square test at p < 0.01.\n  source: Results and discussion, paragraph 3; Figure 2a\n  quote: The majority of neurons were responsive to the stimulus set ( Figure 2a ), measured as a\n    statistically significant bias in responses depending on grating contrast and direction\n    (bootstrapped χ 2 test, p<0.01\n  criterion: Responsive cells as in the shared method (O1, O2). The sentence can be read as (a) the\n    fraction over all cells of the six lines pooled, or (b) the fraction within each Cre line\n    (Figure 2a plots one bar per line). Reproduced when the fraction exceeds 0.5 under reading\n    (a); the per-line fractions are reported, and the claim is marked partially reproduced if the\n    pooled fraction exceeds 0.5 but fewer than four of the six lines do.\n- id: fig2b-vip-low-contrast-front-to-back\n  statement: Virtually all responsive VIP neurons respond only at low contrast (below 20%) to\n    front-to-back motion (0 degrees) or an adjacent direction.\n  source: Results and discussion, paragraph 3; Figure 2b\n  quote: Virtually all VIP neurons responded only at low (<20%) contrast to front-to-back motion (0\n    degrees; nasal-to-temporal) or an adjacent direction ( Figure 2b )\n  criterion: Responsive Vip cells (O1). For each, the peak condition from the condition responses.\n    A cell counts when its peak contrast is 5% or 10% and its peak direction is 0, 45 or 315\n    degrees. The paper gives no number for \"virtually all\"; the threshold here is fixed by the\n    reader. Reproduced when at least 90% of responsive Vip cells count; partially reproduced at\n    75% to 90%; not reproduced below. As a variant, the Figure 2b significance (the\n    blank-subtracted percentile of each condition, Methods, Response significance by stimulus\n    condition) is used to report the fraction of cells with no condition at 20% or more above the\n    99th percentile.\n- id: fig2c-vip-greatest-bias\n  statement: VIP neurons have the greatest population direction bias of the six Cre lines, measured\n    by the vector sum of the preferred directions of responsive cells, pointing front-to-back.\n  source: Results and discussion, paragraph 3; Figure 2c\n  quote: yielding the greatest direction bias among Cre lines as quantified by the vector sum of\n    direction preferences ( Figure 2c )\n  criterion: As in the Methods (Bias in population direction preference) and code\n    (plot_direction_vector_sum_by_contrast, calc_pref_direction_dist_by_contrast) for each\n    line and contrast, each responsive cell's preferred direction at that contrast is the\n    direction with the largest condition response at that contrast (a tie is split equally\n    across the tied directions); r_bias is the length of the mean unit vector. The paper does not\n    say at which contrast the comparison is made. Readings are (a) 5% contrast, (b) 10%, (c) each\n    line's largest r_bias over the six contrasts. Reproduced when, under one reading, the Vip\n    r_bias is the largest of the six lines and its direction lies within 22.5 degrees of 0.\n- id: fig2s1a-vip-bias-consistent\n  statement: The front-to-back direction of the VIP bias is consistent across all Vip mice, in each\n    of the 6 sessions from 3 mice.\n  source: Results and discussion, paragraph 3; Figure 2, figure supplement 1A\n  quote: The direction of bias was consistent across all Vip mice (n = 6 sessions, 3 mice\n  expected:\n  - quantity: Vip sessions\n    value: 6\n    tolerance: 0\n    unit: sessions\n  - quantity: Vip mice\n    value: 3\n    tolerance: 0\n    unit: mice\n  criterion: Per Vip session, the vector sum of the peak directions (over all 48 conditions) of its\n    responsive cells, as code 2994d41 direction_bias_across_sessions computes it. The counts are\n    exact, as the paper states them and the manifest agrees. Reproduced when the direction of\n    every session's vector sum lies within 45 degrees of 0 (the nearest grating direction is 0,\n    45 or 315); partially reproduced when all but one do. The 45 degree bound is fixed by the\n    reader; the paper gives none. The angles and magnitudes are reported.\n- id: fig2s1b-running-not-direction-selective\n  statement: The VIP direction bias does not come from direction-selective running, as the grating\n    direction cannot be decoded from the mouse's running speed.\n  source: Results and discussion, paragraph 3; Figure 2, figure supplement 1B\n  quote: and did not result from stimulus direction-selective running behavior\n  criterion: As the legend gives it, a linear support vector classifier decodes the direction\n    (1 of 8) from the trial's mean running speed, scored by three-fold cross-validation, one value\n    per session. The legend does not say which trials enter; code 2994d41 (contrast_decoder.py)\n    uses gratings below 20% contrast, balances the eight classes by subsampling (20 subsamples)\n    and uses scikit-learn's default SVC (RBF kernel) with its default folds. Readings are (a) all\n    grating trials and (b) trials below 20% contrast, both with the linear classifier and\n    balanced classes; the code's RBF classifier is a variant. The paper reports no test and no\n    value; the rule here is fixed by the reader. Reproduced when the mean performance over the six\n    Vip sessions lies within 0.05 of chance (0.125) under both readings; not reproduced when, under\n    either reading, it exceeds 0.175. The per-line means are reported.\n- id: fig2d-vip-suppressed-by-contrast\n  statement: High contrast gratings significantly suppress the activity of a substantial fraction of\n    VIP neurons, while such suppression by contrast is rare in the other Cre lines.\n  source: Results and discussion, paragraph 3; Figure 2d\n  quote: High contrast gratings of all directions significantly suppressed activity in a\n    substantial fraction of VIP neurons whereas such suppression was rare in other Cre lines\n  criterion: Over all cells of each line (the legend says \"Fraction of all cells\"). The Methods and\n    the code (test_SbC, compute_blank_subtracted_NLL, 200,000 bootstrap draws of the condition\n    mean minus the blank mean from all of the cell's trials) call a cell suppressed when the\n    percentile of the blank-subtracted response at 80% contrast, in the direction with the largest\n    80% response, is below 0.05. The legend instead tests the mean over all directions at 80%\n    against the blank mean, at family-wise error 0.05. Both readings are run. The paper gives no\n    numbers for \"substantial\" and \"rare\"; the rule here is fixed by the reader. Reproduced when,\n    under one reading, the Vip fraction is the largest of the six lines, at least twice that of\n    each other line, and no other line exceeds 10%.\n- id: fig2s2-vip-fluorescence-suppression\n  statement: Averaged over all 63 VIP neurons, dF/F rises during low contrast gratings and falls\n    below baseline during high contrast gratings.\n  source: Figure 2, figure supplement 2\n  quote: VIP neurons have evoked responses to low contrast gratings but response suppression to high\n    contrast gratings. Average fluorescence responses of all VIP neurons to low (left) and high\n    (right) contrast gratings are shown at the neuron’s preferred direction (n=63 neurons\n  expected:\n  - quantity: Vip neurons in VISp\n    value: 63\n    tolerance: 6.3\n    unit: neurons\n  criterion: All Vip cells, from 1 s before to 3 s after grating onset (code 2994d41\n    fluorescence_suppression, 30 frames before and 90 after onset). The legend says each neuron's\n    preferred direction; the code uses 0 degrees for every cell, at 5% (low) and 80% (high)\n    contrast. Readings are (a) each cell's peak direction over all conditions, at 5% and at 80%\n    contrast, and (b) the code's 0 degrees at 5% and 80%. The response is the mean dF/F over the\n    2 s presentation minus the mean over the 1 s before onset, averaged over cells. Reproduced when,\n    under one reading, the low contrast response is above zero and the high contrast response\n    below zero, each by more than its standard error over cells.\n- id: fig2e-vip-low-sst-high\n  statement: By model selection among rising, falling and band-pass sigmoid contrast response\n    functions, nearly all responsive VIP neurons are low contrast preferring and nearly all\n    responsive SST neurons are high contrast preferring.\n  source: Results and discussion, paragraph 4; Figure 2e\n  quote: This analysis confirmed that nearly all VIP neurons were low contrast-preferring and nearly\n    all SST neurons were high contrast-preferring\n  criterion: Responsive cells only (code LP_HP_model_selection). Each cell's trial responses at its\n    peak direction are fitted with the three functions of the Methods (slope fixed at 10), on log\n    contrast in percent with bounds and starting values as in contrast_model_selection.py\n    (2994d41); the log-likelihood is the bootstrapped one of the Methods, computed per contrast\n    as the code does (1000 shuffles, log of the fraction of shuffled sums of squares above the\n    observed, summed over contrasts); AIC with k = 3, 3 and 4; the lowest AIC wins. The Methods fit\n    all six contrasts; the code leaves out 60%. Readings are (a) all six contrasts and (b) the\n    code's five. The paper gives no number for \"nearly all\"; the threshold here is fixed by the\n    reader. Reproduced when, under one reading, at least 90% of responsive Vip cells are best fit\n    by the falling sigmoid and at least 90% of responsive Sst cells by the rising one; partially\n    reproduced when both are at least 75%.\n- id: fig2e-pyramidal-layer-progression\n  statement: Contrast preference of pyramidal neurons varies with layer, from a mixture of low and\n    high contrast preferring neurons in layer 2/3 to almost exclusively high contrast preferring\n    neurons in layers 5 and 6.\n  source: Results and discussion, paragraph 4; Figure 2e and 2f\n  quote: Contrast preference among pyramidal neurons systematically varied across cortical layers,\n    exhibiting a progression from a mixture of low and high contrast-preferring neurons in layer\n    2/3 to almost exclusively high contrast-preferring neurons in layers 5 and 6\n  depends_on:\n  - fig2e-vip-low-sst-high\n  criterion: Model classes as in fig2e-vip-low-sst-high, under both readings. The fraction of high\n    contrast preferring cells among responsive cells per line, and its hierarchical bootstrap as in\n    code 2994d41 model_by_cre_CI_plot (10,000 resamples of mice, then sessions, then cells; the\n    pairwise p is the smaller tail of the resampled difference), the \"bootstrap test of difference\n    of sample proportions\" of the legend. The p-values printed on Figure 2e could not be read.\n    Reproduced when, under one reading, the Cux2 fraction is the lowest of the four pyramidal\n    lines and lies between 20% and 80%, the Rbp4 and Ntsr1 fractions are each at least 90%, and\n    the Cux2 fraction is below both of them at bootstrap p < 0.05. The thresholds for \"mixture\"\n    and \"almost exclusively\" are fixed by the reader. The median contrast center of mass per line\n    (Figure 2f; Methods, Contrast preference metric, at each cell's peak direction) is reported\n    as well.\n- id: fig2e-layer4-both-preferences\n  statement: Layer 4 (Rorb) holds substantial populations of both high and low contrast preferring\n    pyramidal neurons.\n  source: Results and discussion, paragraph 5; Figure 2e\n  quote: Our finding of substantial populations of both high contrast-preferring and low\n    contrast-preferring neurons in layer 4\n  depends_on:\n  - fig2e-vip-low-sst-high\n  criterion: Model classes as in fig2e-vip-low-sst-high, under both readings, among responsive Rorb\n    cells. The paper gives no number for \"substantial\"; the threshold here is fixed by the reader.\n    Reproduced when, under one reading, both the low and the high contrast preferring fractions are\n    at least 20%.\n- id: fig2c-l23-bias-low-contrast\n  statement: Like VIP neurons, layer 2/3 pyramidal neurons show a direction bias toward\n    front-to-back motion at 5% and 10% contrast but not at higher contrasts, while pyramidal\n    neurons of deeper layers show no direction bias.\n  source: Results and discussion, paragraph 4; Figure 2c\n  quote: Like VIP neurons, pyramidal neurons in layer 2/3 showed direction bias toward\n    front-to-back motion at 5% and 10% contrast but not at higher contrasts ( Figure 2c );\n    pyramidal neurons in deeper layers did not have direction bias\n  criterion: Vector sums per line and contrast as in fig2c-vip-greatest-bias; a bias is a vector sum\n    longer than the null bound (O4). Reproduced when the Cux2 vector sum exceeds the bound at 5% and\n    at 10% with its direction within 22.5 degrees of 0, does not exceed it at 20, 40, 60 or 80%,\n    and the Rorb, Rbp4 and Ntsr1 vector sums do not exceed it at any contrast. Partially reproduced\n    when the Cux2 part holds and one deeper-layer line exceeds the bound at one contrast, or when\n    the Cux2 bias holds at one of 5% and 10% only.\n- id: fig2-sst-weak-selectivity\n  statement: SST neurons have high contrast selectivity, weak direction and orientation\n    selectivity, and varied direction preferences.\n  source: Results and discussion, paragraph 3; Figure 2b, 2e, 2g and 2h\n  quote: SST neurons had high contrast selectivity, weak direction and orientation selectivity, and\n    varied direction preference ( Figure 2b,e,g,h )\n  depends_on:\n  - fig2e-vip-low-sst-high\n  criterion: Responsive cells (O1, O2). gOSI (O3) and DSI as in the Methods, at each cell's peak\n    contrast and, for DSI, its peak direction against the opposite one (code calc_OSI, calc_DSI).\n    The paper reports no test; \"weak\" is read against the pyramidal lines, which the next\n    sentence of the paper contrasts. Reproduced when the Sst median gOSI and median DSI are each\n    below the medians of all four pyramidal lines (under either gOSI reading), the Sst vector sum\n    of preferred directions does not exceed the null bound (O4) at 60% or 80% contrast, and\n    fig2e-vip-low-sst-high holds for Sst. The cumulative distributions are reported.\n- id: fig2-pyramidal-selective-tile-directions\n  statement: Unlike the interneurons, pyramidal neurons have substantial direction and orientation\n    selectivity, and their preferred directions cover all eight directions.\n  source: Results and discussion, paragraph 3; Figure 2b, 2g and 2h\n  quote: Unlike inhibitory interneurons, pyramidal neurons exhibited substantial direction and\n    orientation selectivity and tiled all eight possible direction preferences\n  criterion: gOSI (O3) and DSI as in fig2-sst-weak-selectivity, responsive cells. Reproduced when the\n    median gOSI and median DSI of each of the four pyramidal lines exceed those of Vip and of Sst\n    (under either gOSI reading), and in each pyramidal line every one of the eight directions is\n    the peak direction of at least 2% of responsive cells. The 2% floor is fixed by the reader for\n    \"tiled\".\n- id: fig2-transition-near-20-percent\n  statement: Response magnitudes change in concert near 20% contrast across all Cre lines and layers,\n    which the authors read as a transition between a low contrast regime with inactive SST neurons\n    and a high contrast regime with highly active SST neurons.\n  source: Results and discussion, paragraph 4; Figure 2b and 2e\n  quote: concerted changes in response magnitude near 20% contrast across all Cre lines and layers\n    indicate the presence of a phase transition in cortical dynamics\n  criterion: The paper shows this only in the waterfall plots and gives no measure; the measure\n    here is fixed by the reader. Per line, the mean over responsive cells of the blank-subtracted\n    condition response at each cell's peak direction, at each of the six contrasts (as Figure 3c,\n    over all trials). The largest absolute change between adjacent contrasts is found. Reproduced\n    when it falls between 10% and 20% or between 20% and 40% in at least five of the six lines;\n    partially reproduced in three or four. The interpretation as a phase transition is not tested.\n- id: fig3-running-increases-activity\n  statement: VIP, SST, layer 2/3 and layer 4 pyramidal neurons have higher activity during grating\n    presentations when the mouse is running than when it is stationary.\n  source: Results and discussion, paragraph 7; Figure 3 and Figure 3, figure supplement 1\n  quote: Pyramidal neurons in layers 2/3 and 4, as well as VIP and SST interneurons, had increased\n    activity during stimulus presentations when the mouse was running compared with stimulus\n    presentations when the mouse was stationary\n  criterion: As the Methods and code (plot_tuning_split_by_run_state, condition_response_running)\n    give it, for Vip, Sst, Cux2 and Rorb, a condition (and the blank) enters for a cell's session\n    only when the session has at least four running and four stationary trials of it; sessions with\n    fewer than three responsive cells are left out, and a line needs at least three sessions;\n    cells as in O5. Responses are blank-subtracted within run state. The paper reports no test.\n    Readings of the comparison are (a) the population mean over all included conditions, and (b)\n    the Figure 3c contrast curve at each cell's peak direction, averaged over contrasts. Reproduced\n    when, under one reading, the running mean exceeds the stationary mean in all four lines;\n    partially reproduced in three. A Wilcoxon signed-rank test over cells of the per-cell running\n    minus stationary difference is reported as a variant.\n- id: fig3-vip-running-front-to-back\n  statement: During running the VIP population response is tuned to low contrast front-to-back\n    motion like single VIP neurons, while in stationary mice the VIP population responds only\n    weakly to low contrast front-to-back motion and not to other gratings.\n  source: Results and discussion, paragraph 7; Figure 3, first column\n  quote: During locomotion, the low contrast and front-to-back direction selectivity that was common\n    to nearly all VIP neurons resulted in an average VIP population response that had tuning\n    closely resembling the tuning of any individual VIP neuron ... By comparison, the VIP\n    population only weakly responded to front-to-back motion at low contrast when the mice were\n    stationary and did not respond to gratings of any other direction or contrast\n  criterion: Population maps as in fig3-running-increases-activity (Figure 3a and 3b, the mean over\n    cells of the blank-subtracted response per direction and contrast, by run state). Reproduced\n    when the running map's largest value is at 0 degrees and 5% or 10% contrast; the stationary\n    value at that condition is above zero but below the running value; and no other stationary\n    condition exceeds zero by more than twice its standard error over cells. Partially reproduced\n    when the running part holds and at most three other stationary conditions exceed that bound.\n    The two-standard-error bound is fixed by the reader.\n- id: fig3-sst-running-high-contrast\n  statement: Running increases the SST population response to high contrast gratings; that response\n    is largest to front-to-back motion but strong to the other directions as well.\n  source: Results and discussion, paragraph 7; Figure 3, second column\n  quote: Running also increased the SST population response to high contrast gratings, which also\n    had the highest average response to front-to-back motion but responded strongly as a population\n    to other directions as well\n  criterion: Sst population maps as in fig3-vip-running-front-to-back, with the 60 to 80% contrast\n    direction tuning of the Figure 3d inset (the mean over 60% and 80%). Reproduced when the running\n    response averaged over directions at 60 to 80% exceeds the stationary one, the running 60 to 80%\n    tuning peaks at 0 degrees, and every other direction's running response is at least half the\n    peak. The half-peak bound for \"strongly\" is fixed by the reader. Under O2 both Sst readings are\n    run.\n- id: fig3-cux2-low-over-high\n  statement: The layer 2/3 pyramidal (Cux2) population responds broadly across directions, and more\n    strongly at low than at high contrast.\n  source: Results and discussion, paragraph 7; Figure 3, third column\n  quote: The pyramidal population in layer 2/3 (CUX2) responded broadly across directions but more\n    strongly at low than high contrast\n  criterion: Cux2 population responses as in fig3-running-increases-activity. Low contrast is 5 to\n    10% and high is 60 to 80% (Figure 3d legend). Readings are (a) the Figure 3d population\n    direction tuning averaged over directions, (b) the Figure 3c curve at each cell's peak\n    direction. Reproduced when, under one reading, the low contrast response exceeds the high\n    contrast response in both running and stationary trials, and every direction's low contrast\n    running response is above zero.\n- id: fig3-rorb-comparable-across-contrast\n  statement: The layer 4 pyramidal (Rorb) population has comparable response magnitude and running\n    enhancement across contrasts.\n  source: Results and discussion, paragraph 7; Figure 3, fourth column\n  quote: whereas the pyramidal population in layer 4 (RORB) had comparable response magnitude and\n    running enhancement across contrasts\n  criterion: Rorb population responses as in fig3-cux2-low-over-high, under the same two readings.\n    The paper gives no bound for \"comparable\"; the one here is fixed by the reader. Reproduced\n    when, under one reading, the ratio of the low to the high contrast response lies between 0.67\n    and 1.5 both running and stationary, and the ratio of the running enhancement (running minus\n    stationary) at low to that at high contrast lies in the same range. Conditions without\n    enough running and stationary trials (the grey boxes of Figure 3a) are left out.\n- id: fig3-low-contrast-enhancement-specific\n  statement: Locomotion enhances responses to low contrast gratings substantially, and this\n    enhancement is specific to layer 2/3 pyramidal neurons and VIP neurons.\n  source: Results and discussion, paragraph 7; Figure 3\n  quote: This analysis demonstrates a substantial enhancement of responses to low contrast visual\n    stimuli during locomotion that is specific to layer 2/3 pyramidal neurons and VIP neurons.\n  depends_on:\n  - fig3-running-increases-activity\n  criterion: Per line (Vip, Sst, Cux2, Rorb), the running enhancement at low contrast (5 to 10%),\n    measured as (a) running minus stationary or (b) running divided by stationary, on the Figure 3c\n    curve at each cell's peak direction. Reproduced when, under one reading, the Cux2 and the Vip\n    enhancement each exceed those of Sst and of Rorb. The paper reports no test.\n- id: fig4-glm-sparse-weights\n  statement: Poisson GLMs with an L1 penalty of the VIP, SST and layer 2/3 pyramidal population\n    responses keep relatively few non-zero terms (12 to 15 of 126), confirming effects of running,\n    direction and contrast with limited interactions.\n  source: Results and discussion, paragraph 8; Figure 4a\n  quote: we included an L1-regularization penalty in the cost function which resulted in relatively\n    few non-zero terms (12–15 non-zero out of 126 total terms) ... Overall, this analysis confirms\n    the influence of running, stimulus direction, and stimulus contrast but suggests that\n    interactions among these variables is limited\n  expected:\n  - quantity: non-zero GLM terms per population, range 12 to 15\n    value: 13.5\n    tolerance: 3.0\n    unit: terms\n  criterion: As in the Methods (Generalized linear model) and code 2994d41 (contrast_GLM.py). The\n    terms are those of Figure 4a, with running as at least 1 cm/s. The response is the population\n    mean over responsive cells; the Methods say per trial, while the code fits the mean over cells\n    of each cell's condition mean per run state (at least four trials, scaled by 3000), pooled\n    over sessions. Readings are (a) the per-trial population response and (b) the code's\n    condition means. The penalty is chosen by leave-one-session-out cross-validation (Methods),\n    over the code's grid (10^-6 to 10^6, then refined). The code fits with statsmodels elastic net\n    (L1 weight 1) and adds a blank-by-running term and a constant (128 columns); the paper's 126\n    terms plus constant are the main design, the code's the variant. A term counts as non-zero\n    when (a) its fitted weight is not zero, or (b) its 95% interval excludes plus or minus 0.01\n    (code plot_param_CI). The tolerance covers the reported range 12 to 15 widened by 10% of each\n    bound (10.8 to 16.5). Reproduced when, under one combination of readings, all three\n    populations have a non-zero count in that range and fewer than half of each population's\n    non-zero terms are interaction terms.\n- id: fig4b-vip-glm-terms\n  statement: In the VIP population GLM the largest weights are for the blank, low contrasts (5 to\n    20%), running, directions 0 and 180 degrees, running by direction at 0 and 45 degrees, and\n    direction by contrast at plus or minus 45 degrees and low contrasts.\n  source: Results and discussion, paragraph 8; Figure 4b\n  quote: VIP neurons had the highest weights for blank sweep, low contrasts (5–20%), running,\n    directions of 0° and 180°, running by direction interactions at 0° and 45°, and direction by\n    contrast interactions at ±45° and low contrasts\n  depends_on:\n  - fig4-glm-sparse-weights\n  criterion: The Vip GLM of fig4-glm-sparse-weights. The named groups are blank; contrast 5, 10 or\n    20%; running; direction 0; direction 180; running by direction 0; running by direction 45;\n    direction by contrast at 45 or 315 degrees with 5 to 20% contrast. Reproduced when, under one\n    combination of readings, every named group has a non-zero term and these terms hold the\n    largest absolute weights of the model; partially reproduced when at least six of the eight\n    groups have a non-zero term.\n- id: fig4c-sst-glm-terms\n  statement: In the SST population GLM the largest weights are for high contrasts (40 to 80%),\n    direction 0 degrees, and running by direction at all directions.\n  source: Results and discussion, paragraph 8; Figure 4c\n  quote: SST neurons had the highest weights for high contrasts (40–80%), direction of 0°, and\n    running by direction interactions at all directions\n  depends_on:\n  - fig4-glm-sparse-weights\n  criterion: The Sst GLM of fig4-glm-sparse-weights (both O2 readings). Reproduced when, under one\n    combination of readings, at least one of the 40, 60 and 80% contrast terms, the direction 0\n    term, and at least six of the eight running by direction terms are non-zero, and these hold\n    the largest absolute weights; partially reproduced when two of the three groups hold.\n- id: fig4d-cux2-glm-terms\n  statement: In the layer 2/3 pyramidal population GLM the only significant weights are for running,\n    low contrasts (5 to 20%) and all directions.\n  source: Results and discussion, paragraph 8; Figure 4d\n  quote: Layer 2/3 pyramidal neurons have significant weights only for running, low contrasts\n    (5–20%), and all directions\n  depends_on:\n  - fig4-glm-sparse-weights\n  criterion: The Cux2 GLM of fig4-glm-sparse-weights. Reproduced when, under one combination of\n    readings, the running term, at least one of the 5, 10 and 20% contrast terms and at least six\n    of the eight direction terms are non-zero and no interaction term or 40 to 80% contrast term\n    is; partially reproduced when the named terms are non-zero and at most two other terms are.\n- id: fig5c-model-reproduces-tuning\n  statement: The stabilized supralinear network with VIP, SST and PV populations qualitatively\n    reproduces the population tuning of VIP, SST and layer 2/3 pyramidal neurons; model VIP\n    neurons are suppressed at high external input for all directions and most active at low input\n    for 0 degrees.\n  source: Results and discussion, paragraph 11; Figure 5c\n  quote: This model is able to qualitatively reproduce the population direction and contrast tuning\n    we observed for VIP, SST, and layer 2/3 pyramidal (CUX2) neurons ... Model VIP neurons are\n    suppressed at high levels of external input regardless of stimulus direction\n  data: elsewhere\n  where: AllenInstitute/Contrast_Analysis, SSN_flexible_size.py, commit 2994d41 (Software Heritage\n    swh:1:rev:c7ddda11647093e8a0173dbd2a1986ac6239c821 for the archived version)\n  criterion: A simulation, no recorded data. Run SSN_flexible_size.py at 2994d41 (run_main_condition,\n    with get_W and init_net defaults, which follow the Methods, Stabilized supralinear network\n    model). Reproduced when the model VIP rate at the largest input is below its rate at zero\n    input for every stimulus direction, and the VIP rate is largest at 0 degrees and at an input\n    below the input of the SST peak.\n- id: fig5d-vip-sst-ablation-gain\n  statement: In the model, VIP neurons are most active at an external input near 10 a.u., where\n    pyramidal and PV gain is highest, and removing the VIP to SST connection greatly reduces the\n    gain and activity of VIP, pyramidal and PV populations at low input.\n  source: Results and discussion, paragraph 11; Figure 5d\n  quote: The external input strength for which VIP neurons are most active (~10 a.u.) corresponds to\n    the highest gain (‘supralinear’) regime for L2/3 pyramidal and PV activity ... Ablating the\n    VIP-to-SST inhibitory connection, the only output of VIP neurons contained in the model,\n    results in a large reduction in the gain and activity of VIP, L2/3 pyramidal, and PV\n    populations at low input\n  data: elsewhere\n  where: AllenInstitute/Contrast_Analysis, SSN_flexible_size.py, commit 2994d41\n  expected:\n  - quantity: external input at which model VIP neurons are most active\n    value: 10\n    tolerance: 1\n    unit: a.u.\n  criterion: As in fig5c-model-reproduces-tuning, for model cells tuned to 0 degrees with input at\n    0 degrees, with and without the VIP to SST weight. Reproduced when the VIP peak lies within\n    tolerance, the pyramidal and PV gain (slope of rate against input) is largest within one input\n    step of the VIP peak, and with the connection removed the pyramidal, PV and VIP rates at that\n    input are lower than with it. \"Large\" is not given a number.\n- id: fig5e-pv-weak-sst-strong-inhibition\n  statement: In the model, PV inhibition onto pyramidal neurons dominates at weak external input\n    and SST inhibition at strong input, and most added external excitation above 15 a.u. is offset\n    by recruited inhibition.\n  source: Figure 5e and 5f\n  quote: Currents to the pyramidal neurons in panel d show that most additional external excitatory\n    input above 15 is offset by the recruitment of inhibition. Inhibition from PV neurons dominates\n    at weak external input strengths while inhibition from SST neurons dominates at strong external\n    input strengths.\n  data: elsewhere\n  where: AllenInstitute/Contrast_Analysis, SSN_flexible_size.py, commit 2994d41\n  criterion: The currents of run_main_condition. Reproduced when the PV current onto the 0 degree\n    pyramidal cell exceeds the SST current in magnitude at the lowest non-zero inputs and the\n    reverse holds at the largest input, and above an input of 15 the increase in net inhibitory\n    current is more than half the increase in external input.\n- id: fig5g-isn-transition-and-critical-weight\n  statement: The model moves from a non-inhibition-stabilized to an inhibition-stabilized regime\n    near an external input of 50 a.u. while the VIP to SST weight is below a critical value (about\n    -0.6); above it the network is highly unstable even at low input.\n  source: Results and discussion, paragraph 12; Figure 5g\n  quote: We find that the network transitions from non-ISN to ISN as external input strength\n    increases with a transition between stability regimes around an external input strength of 50\n    a.u. ... Above the critical VIP-to-SST connection strength, the network becomes highly unstable\n    even for low external input strengths\n  data: elsewhere\n  where: AllenInstitute/Contrast_Analysis, SSN_flexible_size.py, commit 2994d41\n  expected:\n  - quantity: external input at the non-ISN to ISN transition, text 50 and legend about 55\n    value: 52.5\n    tolerance: 7.5\n    unit: a.u.\n  - quantity: critical VIP to SST weight\n    value: -0.6\n    tolerance: 0.06\n  criterion: VIP_SST_scale of SSN_flexible_size.py, E-E stability as in the Methods. The text gives\n    about 50 and the Figure 5g legend about 55; the tolerance covers 50 to 55 widened by 10% of each\n    bound. Reproduced when, for scales below critical, E-E stability changes sign from negative to\n    positive within tolerance, the critical weight is within tolerance, and above it E-E stability\n    is positive (or rates diverge) for all inputs above about 20.\n- id: fig5i-gain-enhancement-low-input\n  statement: The VIP to SST connection raises pyramidal gain only at weak external input, and the\n    gain increase grows with the VIP to SST weight up to the critical value.\n  source: Results and discussion, paragraph 12; Figure 5i\n  quote: This difference is greatest at the same low external input strengths for which VIP neuron\n    activity is high and monotonically increases as a function of the VIP-to-SST connection\n    strength until the transition to instability at the critical value\n  data: elsewhere\n  where: AllenInstitute/Contrast_Analysis, SSN_flexible_size.py, commit 2994d41\n  criterion: The pyramidal gain minus the gain with the VIP to SST weight at zero, from VIP_SST_scale.\n    Reproduced when, for every scale below critical, the gain difference peaks within 10 a.u. of\n    the input of the VIP rate peak, and the peak gain difference increases with each step of the\n    scale up to the critical value.\n- id: fig5jl-pv-sst-ratio-robust\n  statement: Stability, rates and gain effects of the model stay similar over a wide range of the\n    relative PV weight onto pyramidal neurons, until a bifurcation near W_PV/(W_PV+W_SST) = 0.8 and\n    instability near 0.95.\n  source: Results and discussion, paragraph 13; Figure 5j to 5l\n  quote: Only when input from PV neurons greatly outweighs input from SST neurons, a bifurcation\n    occurs (near W PV /(W PV +W SST )=0.8) and the network ultimately becomes unstable (near W PV\n    /(W PV +W SST )=0.95).\n  data: elsewhere\n  where: AllenInstitute/Contrast_Analysis, SSN_flexible_size.py, commit 2994d41\n  expected:\n  - quantity: PV weight fraction at the bifurcation\n    value: 0.8\n    tolerance: 0.08\n  - quantity: PV weight fraction at instability\n    value: 0.95\n    tolerance: 0.095\n  criterion: PV_SST_ratio of SSN_flexible_size.py (21 ratios from 0 to 1). The bifurcation is the\n    first ratio at which the input of the non-ISN to ISN transition or the rate profile changes\n    discontinuously; instability is the first ratio at which rates diverge. Reproduced when both\n    lie within tolerance and, below the bifurcation, the transition input decreases with the ratio.\n"
}
```

```
File created successfully at: claims/millman-2020.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/millman-2020.yaml paper/10.7554-elife.55130.txt; grep -n " — \|—\|rather" claims/millman-2020.yaml | grep -v "^\s*#" | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -nE "^[^#]*\S: \S" claims/millman-2020.yaml | grep -vE "^\s*[0-9]+:\s*-?\s*[a-z_]+: " | head
```

```
(Bash completed with no output)
```

**Agent**

I wrote `claims/millman-2020.yaml`. The quote checker reports 31 claims, 30 quotes, 0 statistical values and 0 problems. Nothing was committed.

**What I read**
- **Paper:** the version of record (eLife, PMC7591255 as served by Europe PMC): main text, Methods, and all figure and figure-supplement legends. The paper has no separate supplement. There was no PDF.
- **Code:** github.com/AllenInstitute/Contrast_Analysis at c7ddda1, the commit archived at Software Heritage. I also read the one later commit, 2994d41 (Nov 2020, a month after the paper). Only that later commit contains the contrast-model fitting, the GLM, the running-speed decoder, the session list (`targeted_manifest.csv`) and the duplicate-cell list. Where only 2994d41 settles a detail, the file says so.

**Claims**
- **31 claims**, of which 30 have quotes. The one without is a link claim: it checks that the dandiset holds the VISp sessions in the code's session list (Vip 6 sessions / 3 mice, Sst 8 / 5, Cux2 7 / 4, Rorb 4 / 3, Rbp4 4 / 3, Ntsr1 6 / 4).
- **Coverage:** 16 claims on the Figure 2 tuning results and their supplements, 6 on Figure 3 (running), 4 on the Figure 4 GLM, and 6 on the Figure 5 network model.
- **Model claims:** they use no recorded data, so they are marked as data elsewhere, pointing to `SSN_flexible_size.py`.
- **Statistics: none.** The text reports no test as a finding. The χ² p<0.01 is a cell-selection threshold, which the protocol leaves out. The bootstrap p-values on Figure 2e are printed only in the figure.
- **Expected values (6 claims):** the 6 sessions and 3 mice for Vip, n=63 VIP neurons, 12 to 15 non-zero GLM terms, and the model values (VIP peak near 10 a.u., stability transition at 50 to 55, critical weight -0.6, bifurcation at 0.8, instability at 0.95).
- **Criteria:** every claim has one. Many of the paper's words have no number: "virtually all", "nearly all", "substantial", "rare", "comparable", "strongly", "weakly", and the near-20% transition, for which the paper gives no measure. For each, the file states that the threshold was set by me as reader.

**Details the paper leaves open, with the readings named**
- **Responsiveness test:** the Methods use the mean per condition and 200,000 shuffles; the code uses the sum per condition and 1000 shuffles.
- **The Sst session at 250 µm:** the Methods say Sst was imaged at 275 µm, but the code includes this session. Run with and without it.
- **gOSI:** the extracted text reads e^{iθ}, the code uses e^{2iθ}. A factor of 2 may have been lost in extraction, and there was no PDF to check.
- **Figure 2c null band:** the legend says 95%, corrected for six contrasts. The 2994d41 code matches that (one-tailed, family-wise 0.05). The archived code uses the 95th percentile without correction; that is the variant.
- **Which cells enter Figure 3:** the legend says all neurons; the code and Methods use responsive cells from sessions with at least three of them.
- **Direction bias in Figure 2c:** which contrast is compared (5%, 10%, or each line's maximum).
- **Suppression by contrast:** the Methods and code test the best direction at 80%; the legend tests the mean over all directions against blank.
- **Contrast-model fits:** all six contrasts (Methods) or without 60% (code).
- **Running decoder:** the legend says a linear classifier with three folds; the code uses an RBF kernel and default folds, and only trials below 20% contrast. Readings: all trials or low-contrast trials.
- **Figure 2 supplement 2:** each neuron's preferred direction (legend) or 0° for every cell (code).
- **Figure 3 comparisons:** the population average over all conditions, or the curve at each cell's peak direction; running effect as a difference or a ratio.
- **GLM:** fitted per trial (Methods) or on condition means (code); 126 terms (paper) or 128 (code); "non-zero" as a weight that is not zero, or a 95% interval that excludes ±0.01.

**Missing from the paper**
Without a PDF, I could not read values shown only inside figures: the table of cells, sessions and mice (Figure 1, source data 1), the fractions in Figure 2a, 2d and 2e, and the p-values on Figure 2e. No expected values were taken from them. The session and mouse counts come from the code's manifest. The paper's own cell counts are not available.

## End of run

39 turns, 7 minutes, $2.95 at API prices, result: success.
