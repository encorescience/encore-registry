# meshulam-2021 · claims · run 52937752990

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper; wc paper/*.txt; wc claims/fouke-2025.yaml tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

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
 "file_path": "tools/claims_check.py"
}
```

```
1	"""Check a claims file against the full text of its paper.
2	
3	    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
4	
5	Validates the file against schemas/claims.schema.json, checks every quote word for word
6	(fragments split on "...", found in order) and looks for every recorded p-value and
7	confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
8	files (a paper and its supplement) are searched together. A value printed in a form the
9	checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
10	confirmed by reading. Exits non-zero on any problem.
11	"""
12	
13	from __future__ import annotations
14	
15	import html
16	import re
17	import sys
18	import unicodedata
19	from pathlib import Path
20	
[... 93 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 160
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json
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
[... 333 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-021-22202-3.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftotext pdftoppm; python3 -c "import fitz" ; python3 -c "import pypdf"; python3 -c "import openpyxl"; for i in 1 2 3; do echo "=== $i"; pdftotext -layout paper/*MOESM${i}_ESM.pdf $TMPDIR/s$i.txt && wc $TMPDIR/s$i.txt; done; cat $TMPDIR/s1.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/me-sh/think_like_an_expert_paper code; cd code && git log | head -20; ls -laR . | grep -v '^./.git' | head -80; ls papers 2>/dev/null; cat ~/work/encore-registry/encore-registry/papers/datasets/meshulam-2021.yaml
```

```
commit 318c793e5ba2a682e6177f15521f1afd58f4f818
Author: Meir Meshulam <me-sh@users.noreply.github.com>
Date:   Tue Nov 30 13:34:16 2021 -0500

    Update readme.md

commit 65aa62afd664230611ca7acec2c84caab34b7122
Author: Meir Meshulam <me-sh@users.noreply.github.com>
Date:   Mon Nov 29 17:40:12 2021 -0500

    Update readme.md

commit 0560674f54d96d2ab709d3a7369bbda8c095c127
Author: Meir Meshulam <me-sh@users.noreply.github.com>
Date:   Wed May 5 10:23:17 2021 -0400

    Publication in Nature Communications

commit b354ace8595c6d3c02617f5275ce0407720f122f
Author: meshulam <meshulam>
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat readme.md; git ls-files | xargs wc -c; echo ---; cat py/*.py py/*/*.py 2>/dev/null | head -900
```

````
<persisted-output>
Output too large (45.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/467b0438-59ac-4443-9ece-f5c9c228c2c9/tool-results/bvwh8eys7.txt

Preview (first 2KB):
# Think like an expert paper (Neural alignment predicts learning outcomes, Nature Comms., 2021)

This repository contains code associated with the paper [_"Neural alignment predicts learning outcomes in students taking an introduction to computer science course_"](https://doi.org/10.1038/s41467-021-22202-3) by Meir Meshulam, Liat Hasenfratz, Hanna Hillman, Yun-Fei Liu, Mai Nguyen, Kenneth A. Norman and Uri Hasson. 

Imaging and behavioral data associated with this project is available on [_openNeuro.org_](https://openneuro.org/datasets/ds003233). 

The repository is organized as follows:

```
root
└── notebooks : jupyter notebooks
└── py : python code
└── masks : anatomical ROI and brain masks
```

### Instructions
[... 29 more lines not kept]
````

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-021-22202-3.supp-41467_2021_22202_MOESM1_ESM.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text, Methods and supplement are all present, and the linked code clones fine. Next I'm reading that code, because it may settle details the Methods leave open.

**Agent calls Bash**

```bash
cd $TMPDIR/code && git ls-files; wc -l py/*.py py/*/* ; ls -la notebooks notebooks/*; cat > $TMPDIR/nb.py <<'E'
import json,sys
for c in json.load(open(sys.argv[1]))['cells']:
    print('#####',c['cell_type']); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        if t: print('--> ',t[:2500])
E
```

```
LICENSE
masks/Amygdala_3mm_thr20_bin.nii.gz
masks/Angular_G_3mm_thr20_bin.nii.gz
masks/Cingulate-ant_3mm_thr20_bin.nii.gz
masks/Heschls_G_3mm_thr20_bin.nii.gz
masks/Hippocampus_3mm_thr20_bin.nii.gz
masks/Intracalcarine_C_3mm_thr20_bin.nii.gz
masks/MNI152_T1_3mm_brain.nii.gz
masks/MNI152_T1_3mm_brain_mask.nii
masks/MNI152_T1_3mm_cortex_mask.nii.gz
masks/Precuneous_C_3mm_thr20_bin.nii.gz
masks/STG-post_3mm_thr20_bin.nii.gz
notebooks/.ipynb_checkpoints/ROI_alignment_during_exam-checkpoint.ipynb
notebooks/.ipynb_checkpoints/Untitled-checkpoint.ipynb
notebooks/ROI_alignment_during_exam.ipynb
notebooks/ROI_alignment_during_videos.ipynb
notebooks/behavior.ipynb
notebooks/plot_ROI_alignment_during_exam.ipynb
notebooks/preprocessing.ipynb
py/__pycache__/multi_comp.cpython-37.pyc
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/notebooks && python3 $TMPDIR/nb.py ROI_alignment_during_videos.ipynb | cut -c1-400 | head -c 29000
```

```
##### markdown
Run temporal and spatial ISC within ROIs, fsl 3mm analysis

(1) analyze recap videos

(2) analyze lecture videos

Code for Fig.2, Fig.3, Table 2, Table 3


##### code
from os import listdir, makedirs, walk, remove, getlogin, rename
from os.path import isfile, join, exists, isfile, getmtime, isdir
import numpy as np
import socket
import re
from brainiak import image, io, isc
import nibabel as nib
from brainiak.funcalign.srm import SRM
import matplotlib.pyplot as plt
[... 639 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/notebooks && python3 $TMPDIR/nb.py ROI_alignment_during_videos.ipynb | cut -c1-400 | tail -c +29001 | head -c 29000
```

```
_student_vs_other_students_temporal # USE TO STORE CORR DATA WITH group (other students)
                students_list=[re.search(task_name_template,this_file)[1] for this_file in epi_tasks_in_roi['students'][this_task]['filenames']] # student names
                epi_recap_temp_corr_no_bin[this_task][this_roi_name][this_hemisphere]['student_names']=students_list

                # spatial correlations
                number_of_bins_10s=np.int(np.floor(this_data_transformed.shape[1]/(bin_size_seconds_10/tr_length)))
                number_of_bins_30s=np.int(np.floor(this_data_transformed.shape[1]/(bin_size_seconds_30/tr_length)))
                # for student vs experts mean corr (experts wk6 videos)
                corr_student_vs_experts_spatial_per_tr=np.zeros([this_data_transformed.shape[2],this_data_transformed.shape[1]]) #subjects x r per tr # for corr result
                corr_student_vs_experts_spatial_10s=np.zeros([this_data_transformed.shape[2],number_of_bins_10s]) # subjects x r per bin # for corr result
                corr_student_vs_experts_spatial_30s=np.zeros([this_data_transformed.shape[2],number_of_bins_30s]) # subjects x r per bin # for corr result
                # for student vs other students mean mean corr (same video)
                corr_student_vs_other_students_spatial_per_tr=np.zeros([this_data_transformed.shape[2],this_data_transformed.shape[1]]) 
                corr_student_vs_other_students_spatial_10s=np.zeros([this_data_transformed.shape[2],number_of_bins_10s]) 
                corr_student_vs_other_students_spatial_30s=np.zeros([this_data_transformed.shape[2],number_of_bins_30s]) 
                # iterate over students
                for i_this_student in range(len(corr_student_vs_experts_spatial_30s)):
                    # for every student, corr with expert average
                    # per tr
                    this_student_all_trs=this_data_transformed[:,:,i_this_student]
[... 553 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/notebooks && python3 $TMPDIR/nb.py ROI_alignment_during_exam.ipynb | cut -c1-400 | head -c 29000
```

```
##### markdown
Alignment analysis in ROIs  
output: df_rois_similarity.csv  

##### code
from os import listdir, makedirs, walk, remove, getlogin, rename
from os.path import join, exists, isfile, getmtime, isdir
import numpy as np
import re
from brainiak import image, io, isc
from brainiak.fcma.util import compute_correlation
import brainiak.searchlight.searchlight as searchlight
from brainiak.funcalign.srm import SRM
import nibabel as nib
import time
import sys
from scipy import stats
import socket
import pandas as pd
from mpi4py import MPI
[... 543 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/notebooks && python3 $TMPDIR/nb.py ROI_alignment_during_exam.ipynb | cut -c1-400 | tail -c +29001 | head -c 29000
```

```
direct_rvals=np.zeros((n_bins))
        for this_bin in range(n_bins):
            direct_rvals[this_bin],direct_dists[this_bin,:]=\
                func_corr_and_null_dist(x[this_bin,:],y[this_bin,:],num_perms=num_perms) 
        rval=np.tanh(np.nanmean(np.arctanh(direct_rvals))) # take mean across bins
        direct_mean_dist=np.tanh(np.nanmean(np.arctanh(direct_dists),axis=0))
        if np.isnan(rval) or np.sum(np.isnan(direct_mean_dist)):
            pval=np.nan
        else:
            pval=isc.p_from_null(rval,direct_mean_dist,side='right',exact=False)
        #if save_direct_placement_perms:
        #    out_val = [rval,direct_mean_dist] # for recaps direct comprison, save perms of placement, sl output is npz
        #else:
        out_val = np.array([rval,pval]) # for placement direct comparison  - sl output is nii map
    
    
    elif 'skip' in correlation_with_score.lower():  # do not correlate with placement score, output sim score as is
        out_val = np.array([np.tanh(np.nanmean(np.arctanh(cx))),px]) # similarity: [r-value, p-value]

    return out_val
[... 427 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/notebooks && python3 $TMPDIR/nb.py behavior.ipynb | cut -c1-400 | head -c 20000; python3 $TMPDIR/nb.py preprocessing.ipynb; cat ../py/multi_comp.py ../py/*.sh
```

```
##### code
# Make pre-post behavioral plot of placement exam
##### code
from os import listdir, makedirs, walk, remove, getlogin, rename
from os.path import isfile, join, exists, isfile, getmtime
import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display
%config InlineBackend.figure_format = 'retina' # for 4k screen
from IPython.core.interactiveshell import InteractiveShell # for var view
InteractiveShell.ast_node_interactivity = "all" # for var view
import shutil
import pandas as pd
import socket
import re
import nibabel as nib
from scipy import stats
import glob
import seaborn as sns
##### code
[... 427 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/notebooks && python3 $TMPDIR/nb.py ROI_alignment_during_exam.ipynb | cut -c1-600 | tail -c +60000 | grep -v matplotlib | head -c 29500
```

```
],side='right',exact=False,axis=0)
            #coeff
            if get_reg_coeff:
                regline=np.polyfit(x, y, 1)
                corr_trendline_coeff_a[this_subject]=regline[0]
                corr_trendline_coeff_b[this_subject]=regline[1]
            
        # for all rval
        if not get_reg_coeff:
            out_val = corr_score_vec,corr_pval_vec # tuple len 2, each item is a (n_subj,) vector 
        else: # get regression coefficients for reg line (a,b, for ax+b)
            out_val = corr_score_vec,corr_pval_vec, corr_trendline_coeff_a,corr_trendline_coeff_b # tuple len 4, each item is a (n_subj,) vector, a, b 


    return out_val

##### markdown
Main
##### code
#def main(argv=None):
[... 534 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/notebooks && python3 $TMPDIR/nb.py ROI_alignment_during_videos.ipynb | cut -c1-500 | grep -v matplotlib | awk '/Part \(3\): Analyze lecture/{f=1} f' | head -c 29500
```

```
Part (3): Analyze lecture videos
##### code
# LECTURES 


pickle_dicts=['epi_lecture_temp_corr_no_bin','epi_lecture_spatial_corr_per_tr','epi_lecture_spatial_corr_bin_10s','epi_lecture_spatial_corr_bin_30s']
load_from_pickle=False
if load_from_pickle:
    for this_dict in pickle_dicts:
        pickle_filename=join(pickles_path,'lectures_roi_data_isc_meanbin_dict_nothr_{}.p'.format(this_dict)) # temporal and spatial (spatial averaged over time bins)
        exec('{}=pickle.load(open(pickle_filename, \'rb\'))'.format(this_dict))
else: # redo, no load from pickle

    # temporal correlations, no binning
    epi_lecture_temp_corr_no_bin={} # repeat for spatial/temp. binning 10s, 30s, not just raw
    # spatial correlation, per tr and w bin 30s,10s
    epi_lecture_spatial_corr_per_tr={}
    tr_length=2
    bin_size_seconds_10=10
    epi_lecture_spatial_corr_bin_10s={}
[... 593 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/ && grep -n "trs_to_add\|threshold\|good_students\|good_experts\|sl_rad\|num_perms *=\|num_perms=\|crop\|trim\|cortex_mask\|np.random.seed\|similarity_type *=\|response_len\|q_RT\|shape\[3\]\|vox.*min\|min_active" py/similarity_searchlight.py; grep -n "set fmri\|set feat" py/rough_match.fsf | head -120
```

```
29:-to calculate alignment-to-class in a single video lecture (creates the non-thresholded map in figure 2)
89:mni_cortex_file_name = join(masks_path, 'MNI152_T1_3mm_cortex_mask.nii.gz')  # MNI cortex
147:    brain_mask (assumes it was already read with io.load_boolean_mask and thresholded)
205:            test_on_files_prep = intersect_filenames(test_on_files_prep, good_students)
207:            test_on_files_prep = intersect_filenames(test_on_files_prep, good_experts)
212:                                                          good_students)  # get only good students/experts
215:                                                          good_experts)  # get only good students/experts
219:            train_on_input, train_load_time = load_epi(train_on_files, cortex_mask_3mm)
224:        test_on_input, test_load_time = load_epi(test_on_files, cortex_mask_3mm)
297:def corr_and_null_dist(x, y, num_perms=0):
405:            subj_list = sorted(good_students())  # subj id
409:            subj_list = sorted(good_experts())  # subj id
419:def print_sl_info(epi_list, sl_rad, loc_split):
423:    :param sl_rad:
427:    print('Searchlight cube edge size is {} -> {} voxels'.format(1 + 2 * sl_rad, (1 + 2 * sl_rad) ** 3))
430:    print('Number of TRs in first list item: {}'.format(epi_list[0].shape[3]))
441:    file_name += str((1 + 2 * sl_rad) ** 3) + 'vox_'
539:        # save as nii - unthresholded
540:        output_filename = join(out_path, get_file_name(suffix='no-threshold'))
544:        print('rval nii saved, no threshold')
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/notebooks && python3 $TMPDIR/nb.py plot_ROI_alignment_during_exam.ipynb | cut -c1-300 | grep -v matplotlib | head -c 26000
```

```
##### markdown
Plot ROI results in figure 4, figure 5  
input: df_rois_similarity.csv  

##### code
from os import listdir, makedirs, walk, remove, getlogin, rename
from os.path import join, exists, isfile, getmtime, isdir
import numpy as np
import re
from brainiak import image, io, isc
from brainiak.fcma.util import compute_correlation
import brainiak.searchlight.searchlight as searchlight
from brainiak.funcalign.srm import SRM
import nibabel as nib
import time
import sys
from scipy import stats
import socket
import pandas as pd
from mpi4py import MPI
[... 540 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/ && sed -n '1,75p;140,185p;295,415p;560,625p;700,765p' py/similarity_searchlight.py
```

```
# coding: utf-8
"""
similarity_searchlight.py
Written by Meir Meshulam, Princeton Neuroscience Institute, 2020
For the paper "Think Like an Expert: Neural Alignment Predicts
Understanding in Students Taking an Introduction to Computer Science Course"
Raw data is available on OpenNeuro (https://openneuro.org/datasets/ds003233)

This code runs a cortical searchlight for whole-brain analyses
Use to analyze:
- lectures: calculate spatial alignment-to-class in each voxel (figure 2)
- recaps: correlate alignment-to-class and alignment-to-experts (figure 3)
- exam:
    - 'same-question' correlation between alignment and exam score (figure 4)
    - 'knowledge-structure' correlation between alignment and exam score (figure 5)

:param
    argv[1] = 'wk1'..'wk6' (scanning week)
    argv[2] = 'placement' or 'vid1'..'vid5' or 'wk1recap'..'wk5recap' (task)
    argv[3] = 'same' or 'knowledge' (analysis type)
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/ && sed -n '820,975p;1040,1129p' py/similarity_searchlight.py; sed -n '95,110p' py/rough_match.fsf
```

```
# mean over experts
                    experts_clean_collapsed = np.nanmean(np.array(
                        [epi_temporal_mean_per_q[:, v, :] for v in np.arange(epi_temporal_mean_per_q.shape[1])]),
                        axis=2).transpose()
                # update dict (unused, here for clarity)
                corr_result[student_or_expert]['template'] = experts_clean_collapsed

            # for both students and experts
            # calc ISFC with experts as template
            # collapse over experts to create template, don't collapse over students to keep individual
            do_isfc_mean_over_subj = True if 'expert' in student_or_expert else False
            corr_result[student_or_expert]['isfc_mat'] = \
                isfc_local(corr_result[student_or_expert]['roi_epi_per_q'],
                           collapse_subj=do_isfc_mean_over_subj, external_signal=experts_clean_collapsed)

        # for students only: calc standard ISFC, leave one out
        if 'student' in student_or_expert:
            corr_result[student_or_expert]['isfc_mat'] = \
                isfc_local(corr_result[student_or_expert]['roi_epi_per_q'],
                           collapse_subj=False)
[... 242 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p x && cat > xl.py <<'E'
import zipfile,re,sys
import xml.etree.ElementTree as E
z=zipfile.ZipFile(sys.argv[1]);n='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
ss=[''.join(t.text or '' for t in s.iter(n+'t')) for s in E.fromstring(z.read('xl/sharedStrings.xml'))] if 'xl/sharedStrings.xml' in z.namelist() else []
print([s.get('name') for s in E.fromstring(z.read('xl/workbook.xml')).iter(n+'sheet')])
for f in sorted(x for x in z.namelist() if x.startswith('xl/worksheets/sheet')):
    print('##',f)
    for i,r in enumerate(E.fromstring(z.read(f)).iter(n+'row')):
        if i>24: print('...');break
        print('|'.join((ss[int(c.find(n+'v').text)] if c.get('t')=='s' else c.find(n+'v').text)[:40] if c.find(n+'v') is not None else '' for c in r)[:400])
E
python3 -I xl.py ~/work/encore-registry/encore-registry/paper/*MOESM4*.xlsx
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-021-22202-3.supp-41467_2021_22202_MOESM3_ESM.pdf",
 "pages": "1-6"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-021-22202-3.supp-41467_2021_22202_MOESM3_ESM.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-021-22202-3.supp-41467_2021_22202_MOESM2_ESM.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code/ && sed -n '770,822p' py/similarity_searchlight.py; sed -n '185,235p' py/similarity_searchlight.py; ls ~/work/encore-registry/encore-registry/claims | tail -5; cd ~/work/encore-registry/encore-registry; grep -ln "OPENNEURO\|openneuro" claims/*.yaml | head
```

```
:param data_in_sl: data in searchlight (input)
    :return:
    out_val
    """

    number_of_questions = len(df_q_timestamps['q_number'].unique())  # 16 q in placement exam
    corr_result = {}

    # first, get ISFC matrices for experts (collapsed) and students (not collapsed)
    for student_or_expert in sorted(
            subject_groups):  # order is important - do expert before to allow comparison with student
        epi_data = data_in_sl[student_or_expert + 's'][
            'test_data']  # epi data is just the non-transformed test data
        corr_result[student_or_expert] = {}
        corr_result[student_or_expert]['roi_epi_per_q'] = None  # timecourse data in roi, do isc on this
        corr_result[student_or_expert]['q-q-similarity'] = None  # per participant, question-to-question similarity
        epi_temporal_mean_per_q = np.zeros(
            [number_of_questions, epi_data[0].shape[0], len(epi_data)])  # questions (instead of TR) X voxels X subjects
        for this_question in range(number_of_questions):
            # print(this_question)
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'E'
import yaml,sys,re
HEAD='''# Claims for Meshulam et al. (2021), "Neural alignment predicts learning outcomes in students taking
# an introduction to computer science course", Nature Communications. Data in OpenNeuro ds003233
# (the paper cites version 1.2.0).
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC7997890, JATS flattened), main text
# and Methods; the Supplementary Information PDF (Supplementary Results, Figures 1 to 3, Tables 1 and 2,
# exam questions); the Reporting Summary; the Peer Review File (for method details only); the first rows
# of each sheet of the Source Data workbook. Quotes are from the main text. The supplement is a PDF
# outside the text file the quote checker reads, so a finding stated only there is marked `inferred`.
#
# Code read: github.com/me-sh/think_like_an_expert_paper at commit 318c793 (notebooks for the behaviour,
# the ROI analyses and their figures; py/similarity_searchlight.py; py/rough_match.fsf and the shell
# scripts for preprocessing; masks/). It does not hold the searchlight correlation of lecture alignment with
# exam score, the stable prediction index, the response-length regression, the intersection maps, or
# the step that trims fillers from the videos.
#
# What the reader had seen: no file of the dataset. The code's notebooks print their outputs, and the
# reader saw those: exam scores per participant, and the r, p and FDR p of every ROI in Tables 2
# and 3. The criteria follow the paper's text; printed values are cited where they settle a reading.
#
# Data the paper used. Students: 24 recruited, 4 dropped the course, 20 analysed (18 complete; one
# skipped scan 3, one has no exam scan). Experts: 5 (one did not complete the exam). 3-T fMRI, TR 2 s,
# 3 mm voxels, and a T1 image. Students: five lecture scans (21 video segments, 197 min, each its own run)
# and a sixth scan with five 3-min recap videos and a 16-question exam answered aloud. Experts: sixth
# scan only. Behaviour: a score of 0 to 3 per question (mean of two raters) and the timing of each
# question. Hence n: lectures 20 students; recaps 20 students and 5 experts; exam 19 students and 4
# experts (Source Data Fig. 3A lists 20 participants and Fig. 3B lists 19).
#
# Methods shared by the criteria, cited there by label.
#
# M1 Preprocessing (Methods, fMRI preprocessing; Reporting Summary): FSL 6.0.1 FEAT with slice time
#    correction, motion correction, linear detrending, 100 s high-pass filter, 6 mm FWHM smoothing;
#    affine transform to MNI 152 at 3 mm; six motion parameters regressed out; no censoring.
#    From the code, where the Methods are silent: interleaved slice order, brain extraction with
#    bet -f 0.3. The code disagrees on one point: rough_match.fsf and slurm_warp.sh use a nonlinear warp.
#    The affine transform is the main result and the nonlinear warp a variant.
# M2 ROIs (Methods, fMRI preprocessing): eight bilateral Harvard-Oxford masks at >20% probability, all
#    voxels. Angular gyrus, precuneus, anterior cingulate (ACC), hippocampus, posterior superior temporal
#    gyrus (STG), amygdala, Heschl's gyrus (early auditory), intracalcarine cortex (early visual). The
#    masks used are in the code repository (masks/*_3mm_thr20_bin.nii.gz).
# M3 Time points (Methods, Participants and stimuli; Experimental procedures): videos lose the filler
#    clips and the first 12 s of the video. No shift for haemodynamic delay is mentioned in the
#    Methods or made in the code, so none is made.
#    Each voxel's time course is z-scored over the loaded run (code, ddof 1; not in the Methods).
#    Open: whether the z-score comes after the fillers are removed. Readings: (a) z-score the trimmed
#    video; (b) z-score the whole run, then trim.
# M4 Video patterns (Methods, Alignment during lectures): mean over non-overlapping 30 s bins (15 TRs); a
#    last partial bin is dropped (code). Alignment-to-class is the Pearson correlation across voxels of
#    a student's pattern with the mean pattern of all other students.
# M5 Exam patterns (Methods, Experimental procedures and Neural alignment to experts): mean over each
#    question's time points without its first 8 s, to the end of the answer (code: onset + 4 TRs up
#    to, not including, the offset TR). Alignment-to-class as in M4, one value per question and student.
#    Alignment-to-experts uses the mean expert pattern, without expert answers scored below 2.
# M6 Averages of correlations use Fisher's z, then back-transform (Methods, Alignment during lectures,
#    "throughout the manuscript"). The code averages bins within a video without it; that is a variant.
# M7 Test (Results, Prediction of learning outcomes, paragraph 1; Methods): one-sided permutation test
#    for a positive correlation, 1000 shuffles; FDR at q = 0.05, over the eight ROIs of one table
#    column (table legends; code), or over the voxels of a map. From the code: p = (count of null values
#    at or above the observed + 1)/(1000 + 1), Benjamini-Hochberg. The random seed is not given; any
#    fixed seed is a standard choice, and an ROI whose corrected p is close to 0.05 is reported as such.
# M8 Searchlight (Results, same paragraph): cubes of 5 x 5 x 5 voxels. From the code: centred on the
#    voxels of masks/MNI152_T1_3mm_cortex_mask.nii.gz, at least 20% of the cube in the mask.
# M9 Regions of a map. The paper names the regions of its maps in words and gives no voxel count, cluster
#    size or coordinates. This is open. Regions are taken from the paper's own atlas and threshold (M2),
#    with two readings: (a) the paper's ROI masks alone (ACC for anterior medial, precuneus for
#    posterior medial, posterior STG for superior temporal); (b) the same with the neighbouring
#    Harvard-Oxford regions the words cover (frontal medial and paracingulate; posterior cingulate;
#    anterior STG). A region counts as shown when at least one voxel in it survives the paper's
#    threshold. This rule is lenient, so the number and share of surviving voxels per region are reported.
#
# Tolerances are 10% of the reported value, as the paper gives no interval for its correlations.
'''
ROI=['angular gyrus','ACC','hippocampus','posterior STG','precuneus','amygdala','early auditory','early visual']
def ex(items,pre,unit=None):
    out=[]
    for k,v in items:
        d=dict(quantity=pre+k,value=v,tolerance=round(abs(v)*.1,4))
        if unit:d['unit']=unit
        out.append(d)
    return out
PT='one-sided permutation test'
def st(about,p,n,rel='<',corr='FDR across ROIs',test=PT):
    d={}
    if about:d['about']=about
    d['test']=test;d['p']=p;d['p_relation']=rel
    if corr:d['corrected']=corr
    d['n']=n
    return d
L='20 students';R='20 students and 5 experts';X='19 students';XE='19 students and 4 experts'
VX='FDR across voxels'
RULE=' Reproduced when every ROI listed is positive with corrected p < 0.05 and every r is within its tolerance; partially reproduced when the significance holds for every ROI listed but one or more r values are outside tolerance, or when it holds for more than half of them.'
C=[]
def c(id,statement,source,quote=None,inferred=None,statistics=None,expected=None,criterion=None,depends_on=None):
    d=dict(id=id,statement=statement,source=source)
    for k,v in (('quote',quote),('inferred',inferred),('statistics',statistics),('expected',expected),('criterion',criterion),('depends_on',depends_on)):
        if v:d[k]=v
    C.append(d)

c('fig1b-exam-gains','All students scored zero on the exam before the course and gained knowledge by its end, with final scores from 22 to 76 out of 100 (median 53.1, s.d. 17.1).',
 'Results, paragraph 2 (after Table 1); Figure 1b',
 'All students received a score of zero on the baseline exam ... By the end of the course, all students demonstrated knowledge gains (pre-post comparison, two-sided t -test, t (19) = −12.6, p < 0.001), with substantial variance across students (range 22–76 out of 100, median 53.1, s.d. 17.1)',
 statistics=[dict(about='exam score before against after the course',test='two-sided t-test',statistic='t(19) = -12.6',p=0.001,p_relation='<',n=L)],
 expected=[dict(quantity='t statistic, before minus after',value=-12.6,tolerance=1.26)]+ex([('median final score',53.1),('s.d. of final scores',17.1),('lowest final score',22),('highest final score',76)],'','points of 100'),
 criterion="Each student's final score is the sum over the 16 questions, scaled to 0 to 100 (Methods, Experimental procedures). The test is a paired two-sided t-test of the scores before and after, and the s.d. has n - 1 in the denominator (behavior.ipynb). The code enters the score before the course as 0 for every student, as the text reports; if the dataset has no pretest scores, the zeros are the paper's and the notes say so. Reproduced when p < 0.001, every student gains, and all five values are within tolerance.")
c('exam-response-length','Spoken answers to the exam questions lasted 31.9 s on average (s.d. 24.7).','Results, paragraph 2 (after Table 1)',
 'participants were asked to give verbal responses to visually presented questions (mean response length 31.9 s, s.d. 24.7)',
 expected=ex([('mean response length',31.9),('s.d. of response length',24.7)],'','s'),
 criterion='Mean and s.d. over single answers. The paper does not say whose answers are pooled or where an answer starts. Readings for the pool are (a) students and experts, as "participants" is used for both; (b) students only. Readings for the length are (i) from the start of the question to the end of the answer; (ii) from 10 s after the start of the question, when an answer could begin (Methods, Experimental procedures), to its end; (iii) from 8 s after the start, the time points the analysis keeps; (iv) a response length recorded in the timing file, which the code reads as q_RT. Reproduced when one combination puts both values within tolerance.')
c('expert-exam-scores','The experts who took the exam had a median score of 85.4 out of 100 (range 69 to 100, s.d. 14.2), and 6 of their 64 answers were rated below 2.','Methods, Experimental procedures, paragraph 2',
 'The median score for experts was 85.4 out of 100 (range 69–100, s.d. 14.2). Expert responses rated below 2 were omitted from analyses (6 out of 64 responses in total)',
 expected=ex([('median expert score',85.4),('s.d. of expert scores',14.2),('lowest expert score',69),('highest expert score',100)],'','points of 100')+[dict(quantity='expert answers rated below 2',value=6,tolerance=0.6,unit='answers')],
 criterion='Scores as in fig1b-exam-gains, over the four experts who completed the exam. The s.d. is taken with n - 1, as behavior.ipynb does for the students. Reproduced when all five values are within tolerance.')
c('fig2b-alignment-map','During lectures, alignment-to-class varied across the cortex and was strongest in visual occipital regions, auditory and language regions, and parts of the default mode and attention networks.','Results, Prediction of learning outcomes, paragraph 1; Figure 2b',
 'Alignment values varied across the cortex, with the strongest values recorded in visual occipital regions, auditory and language regions, and parts of the default mode and attention networks',
 criterion='Alignment-to-class per searchlight (M1, M3, M4, M8), averaged over bins, segments and students (M6), not thresholded (Figure 2b legend). The paper gives no number and no test, so how "strongest" is judged is open. Readings, by the atlas of M2, are (a) the mean of the map in the early visual, early auditory, posterior STG, angular gyrus and precuneus masks is above the mean of the whole cortical map in each; (b) each of these masks holds voxels in the top 10% of the map, a standard choice for "strongest". The attention networks are not defined in the paper and are not judged. Reproduced when (a) or (b) holds for all five masks; partially reproduced when one holds for the early visual, early auditory and posterior STG masks only.')

lec=dict(zip(ROI,[.62,.53,.75,.40,.61,.29,.46,.41]))
c('table2-lectures-roi','Alignment-to-class during lectures correlates positively across students with the final exam score in the angular gyrus, ACC, hippocampus, posterior STG, precuneus, early auditory and early visual ROIs.','Table 2, column Lectures; Figure 2c; Results, Prediction of learning outcomes, paragraph 2',
 'Alignment-to-class in ROIs during lecture videos showed a significant positive correlation with final exam scores in the angular gyrus, precuneus, anterior cingulate cortex (ACC) (all overlap with the DMN), and the hippocampus, as well as early visual and auditory areas',
 statistics=[st('angular gyrus, ACC, hippocampus, precuneus',.01,L),st('posterior STG, early auditory, early visual',.05,L)],
 expected=ex([(k,v) for k,v in lec.items() if k!='amygdala'],'r of lecture alignment-to-class and exam score, '),
 criterion="M1 to M4, M6, M7. Alignment is averaged over the bins of a segment, then over the 21 segments (Methods, Alignment during lectures); the student who skipped scan 3 is averaged over the segments present (ROI_alignment_during_videos.ipynb). Pearson correlation of the 20 values with total exam score. Both readings of M3 are run."+RULE)
c('table2-lectures-amygdala','Alignment-to-class during lectures does not correlate significantly with exam score in the amygdala, a control region (r = 0.29).','Table 2, column Lectures, row Amygdala',
 inferred='Read from Table 2, where the amygdala is marked n.s.; no sentence of the main text states it.',
 statistics=[st(None,.05,L,rel='>')],
 criterion='A claim of absence, judged on the test of table2-lectures-roi in the amygdala mask. Reproduced when the corrected p is 0.05 or more, not reproduced when it is below; r is reported either way (paper 0.29).')
c('table2-lectures-hippocampus-highest','Of the eight ROIs, the hippocampus shows the highest correlation between lecture alignment-to-class and exam score.','Results, Prediction of learning outcomes, paragraph 2; Table 2',
 'Across ROIs, the highest correlation values were observed in the hippocampus, allowing the most reliable prediction of learning outcomes',
 criterion='The eight r values of table2-lectures-roi and table2-lectures-amygdala. Reproduced when the hippocampus has the largest. The paper reports no test of the difference between ROIs, so none is required.',depends_on=['table2-lectures-roi'])
c('fig2d-lectures-searchlight','Across the cortex, lecture alignment-to-class predicts exam score in anterior and posterior medial areas and the bilateral angular gyrus, and also in temporal and insular cortex.','Results, Prediction of learning outcomes, paragraph 2; Figure 2d',
 'these regions included anterior and posterior medial (PM) areas as well as the bilateral angular gyrus, key nodes of the DMN. In addition, we observed significant correlations in temporal and insular cortex',
 statistics=[st('voxels shown in the map',.05,L,corr=VX)],
 criterion='The analysis of table2-lectures-roi in each searchlight (M8), FDR over voxels (M7). Regions as in M9: anterior medial, posterior medial, left angular gyrus, right angular gyrus, temporal cortex and insular cortex (for the last two, the Harvard-Oxford temporal regions and insular cortex). Reproduced when all six hold surviving voxels under reading (a) or (b) of M9; partially reproduced when the two medial areas and at least one angular gyrus do.')
c('supptable1-shorter-bins','Lecture alignment-to-class from shorter time bins (10 s, or every TR) gives similar but somewhat weaker correlations with exam score.','Results, Prediction of learning outcomes, paragraph 2; Supplementary Table 1, left and middle columns',
 'Alternative measures of alignment-to-class, in which we varied the length of the time bin used for calculating spatial alignment, yielded similar though somewhat weaker results',
 statistics=[st('10 s bins, in angular gyrus, ACC, hippocampus, precuneus, early auditory',.05,L),st('every TR, in angular gyrus, precuneus, early auditory',.05,L)],
 expected=ex([('angular gyrus',.51),('ACC',.50),('hippocampus',.59),('precuneus',.59),('early auditory',.54)],'r with exam score, 10 s bins, ')+ex([('angular gyrus',.46),('precuneus',.59),('early auditory',.51)],'r with exam score, every TR, '),
 criterion='As table2-lectures-roi with bins of 5 TRs and of 1 TR (Methods, Alignment during lectures, paragraph 2). "Similar" is judged on the ROIs Supplementary Table 1 marks significant; "somewhat weaker" on the mean of r over the eight ROIs being lower than with 30 s bins, for both bin lengths (true of the reported values). Reproduced when both hold and all r values are within tolerance; partially reproduced when all r values listed are positive and the means are lower, but some r values or corrected p values do not match. The ROIs marked n.s. are reported (10 s: posterior STG 0.30, amygdala 0.35, early visual 0.41; every TR: ACC 0.42, hippocampus 0.26, posterior STG 0.30, amygdala 0.30, early visual 0.42).',depends_on=['table2-lectures-roi'])
c('supptable1-temporal-isc','A temporal measure of alignment-to-class (inter-subject correlation of the ROI mean time course) also correlates with exam score, in seven of the eight ROIs.','Results, Prediction of learning outcomes, paragraph 2; Supplementary Table 1, right column',
 'likewise, we obtained similar results using a measure of shared responses in the time domain (temporal Inter-Subject Correlation, ISC; see Supplementary Table 1 for results using these measures)',
 statistics=[st('all ROIs but the ACC',.05,L)],
 expected=ex([('angular gyrus',.59),('hippocampus',.61),('posterior STG',.51),('precuneus',.55),('amygdala',.49),('early auditory',.39),('early visual',.55)],'r of temporal ISC and exam score, '),
 criterion="M1 to M3, M6, M7. The mean time course over an ROI's voxels in each student is correlated with that of the mean of all other students (Methods, Alignment during lectures, paragraph 2). The Methods do not say how segments are combined; the code computes it per segment and averages over segments with Fisher's z, and this is followed. Both readings of M3 are run."+RULE+' The ACC (0.36, n.s.) is reported.')
c('suppfig1b-hippocampus-accumulation','In the hippocampus, prediction of exam score improves as lecture segments are added, and is significant from the fifth segment on, that is after a single scan.','Results, Prediction of learning outcomes, paragraph 2; Supplementary Results, paragraph 1; Supplementary Figure 1b',
 'A power analysis revealed that prediction improved as more data were aggregated across lectures',
 statistics=[st('stars in the panel from segment 5 on',.05,L,corr='none')],
 expected=[dict(quantity='stable prediction index of the hippocampus',value=5,tolerance=0.5,unit='segments')],
 criterion="Methods, Power analysis across lectures. Exam score is correlated with alignment-to-class averaged over segments 1 to k, for k = 1 to 21 in order of showing; the index is the first k from which every later k is significant (one-sided permutation test, uncorrected). The threshold is open: the Methods give p < 0.01 for the index, but the panel states an index of 5 while marking some later points with one star (p < 0.05). Readings are (a) p < 0.05, (b) p < 0.01. Reproduced when the index is 5 under one reading and r over all 21 segments is above r at the index; partially reproduced when the index falls within scan 1 (its segments are 1 to 5) or scan 2 (6 to 8) and r grows in the same way.",depends_on=['table2-lectures-roi'])
c('suppfig1a-prediction-index-map','The amount of lecture data needed for prediction varies across the cortex: some regions of the default mode network predict exam score from few segments, others only from the whole set, including within the angular gyrus.','Supplementary Results, paragraph 1; Supplementary Figure 1a; Discussion, Limitations',
 'while some cortical regions in the DMN showed a robust correlation between alignment-to-class and exam scores given relatively small amounts of data, other cortical regions only showed a robust correlation given the entire dataset',
 criterion='The stable prediction index of suppfig1b-hippocampus-accumulation in every searchlight (M8), at p < 0.01 uncorrected (Methods, Power analysis across lectures). The paper sets no cut for "early"; the reading taken is an index of 5 or less, since the supplement calls the hippocampus (index 5) predictive after a single scan. "Late" is an index of 21, the entire dataset. Reproduced when the angular gyrus mask (M2) holds both early and late voxels, as the Supplementary Results say; partially reproduced when the cortex does but the angular gyrus does not. The spread of the index in each default mode ROI is reported.')

rec=dict(zip(ROI,[.47,.13,.08,.25,.43,.09,.12,.63])); exm=dict(zip(ROI,[.49,.81,.47,.49,.67,.37,.74,.49]))
Q3='In both tasks, alignment-to-class and alignment-to-experts were positively correlated across all ROIs'
c('table3-recaps-roi','During the recap videos, students more aligned to the class are more aligned to the experts, in all eight ROIs.','Table 3, column Recap videos; Figure 3a; Results, Neural alignment between students and experts',Q3,
 statistics=[st('angular gyrus, ACC, posterior STG, precuneus, early auditory, early visual',.01,R),st('hippocampus, amygdala',.05,R)],
 expected=ex(rec.items(),'r of alignment-to-class and alignment-to-experts, recaps, '),
 criterion='M1 to M4, M6, M7. In each 30 s bin, alignment-to-class and alignment-to-experts (correlation with the mean pattern over experts) are correlated across the 20 students; r is averaged over the bins of a recap, then over the five recaps; the null shuffles student labels in each bin and is averaged in the same way (Methods, Correlation between alignment-to-class and alignment-to-experts). The number of experts is open: (a) all five, as the paper scanned five experts in the recaps and the ROI notebook loads every expert file; (b) the four who completed the exam, whom the searchlight code keeps. Both readings of M3 are run.'+RULE)
c('table3-exam-roi','During the exam, students more aligned to the class are more aligned to the experts, in all eight ROIs.','Table 3, column Exam; Figure 3b; Results, Neural alignment between students and experts',Q3,
 statistics=[st('all eight ROIs',.01,XE)],
 expected=ex(exm.items(),'r of alignment-to-class and alignment-to-experts, exam, '),
 criterion='M1, M2, M5 to M7. As table3-recaps-roi with the 16 questions in place of time bins (Methods, Correlation between alignment-to-class and alignment-to-experts), across the 19 students with an exam scan.'+RULE)
c('fig3cd-class-expert-searchlight','The correlation between alignment-to-class and alignment-to-experts extends over large parts of the cortex, including the default mode and attention networks, in both the recaps and the exam.','Results, Neural alignment between students and experts; Figure 3c and 3d',
 'A searchlight analysis revealed that these effects extended to large parts of cortex, including the default mode and attention networks',
 statistics=[st('recap map',.05,R,corr=VX),st('exam map',.05,XE,corr=VX)],
 criterion='The analyses of table3-recaps-roi and table3-exam-roi in each searchlight (M8), FDR over voxels (M7). The paper gives no share of cortex for "large parts" and does not define the attention networks, so neither is judged; the share of surviving voxels is reported for each map. Reproduced when, in both maps, voxels survive in the ACC, precuneus and angular gyrus masks (the default mode ROIs of M2) and in the lateral and medial cortex outside them; partially reproduced when this holds in one map.')
c('supptable2-exam-length-control','The exam correlation between alignment-to-class and alignment-to-experts holds in all eight ROIs when response length is controlled for, with somewhat higher values.','Supplementary Results, paragraph 2; Supplementary Table 2',
 inferred='Stated in the Supplementary Results ("across ROIs, correlation values were somewhat higher in the control analysis"), a PDF outside the text file; the main text does not state it. Values from Supplementary Table 2.',
 statistics=[st('all eight ROIs',.01,XE)],
 expected=ex(zip(ROI,[.71,.88,.49,.51,.71,.42,.76,.56]),'r of residual alignment-to-class and residual alignment-to-experts, exam, '),
 criterion="In each student, each alignment measure is regressed on answer length over the 16 questions, and the residuals replace the measure in table3-exam-roi (Supplementary Results, paragraph 2). The sign of the residual does not matter here, as both measures have the same one. The paper does not define answer length; the readings are those of exam-response-length. The code for this control is not in the repository. Reproduced when all eight ROIs are positive with corrected p < 0.05, the mean r over ROIs is above that of table3-exam-roi, and every r is within tolerance; partially reproduced when the first two hold.",depends_on=['table3-exam-roi'])

WI="M1, M2, M5 to M7. In each student, Pearson correlation over the 16 questions of alignment with question score; the mean over the 19 students is compared with the mean of the students' null distributions, made by shuffling score labels (Methods, Neural alignment to experts during the exam). The z-score of M3 is taken over the whole exam run, as in the code."
QS='In the ACC and superior temporal ROIs, alignment-to-class and alignment-to-experts were both positively correlated with exam scores'
c('table2-same-question-class','Within students, exam questions with better alignment-to-class were answered better, in the angular gyrus, ACC, hippocampus and posterior STG.','Table 2, column "Same question", alignment-to-class; Figure 4b and 4c; Results, Think like an expert, paragraph 2',
 QS+' ... Exam scores were also significantly correlated with alignment-to-experts in the precuneus and alignment-to-class in the hippocampus, angular gyrus',
 statistics=[st('ACC, posterior STG',.01,X),st('angular gyrus, hippocampus',.05,X)],
 expected=ex([('angular gyrus',.14),('ACC',.28),('hippocampus',.16),('posterior STG',.25)],'mean within-student r, same-question alignment-to-class and score, '),
 criterion=WI+RULE)
c('same-question-class-visual','The Results text also lists the visual ROI among those where same-question alignment-to-class correlates with exam score; Table 2 gives r = 0.11 there and marks it n.s.','Results, Think like an expert, paragraph 2; Table 2, row Early visual',
 'Exam scores were also significantly correlated with alignment-to-experts in the precuneus and alignment-to-class in the hippocampus, angular gyrus, and visual ROIs',
 expected=ex([('early visual',.11)],'mean within-student r, same-question alignment-to-class and score, '),
 criterion='The text and Table 2 disagree. The test is that of table2-same-question-class in the early visual mask. Readings are (a) the text, a significant correlation after correction; (b) a positive correlation significant only before correction, the one reading that fits both the sentence and the table (plot_ROI_alignment_during_exam.ipynb prints p = 0.042 and FDR p = 0.067). Reproduced when r is within tolerance and the uncorrected p is below 0.05, which both readings need; partially reproduced when only the p holds. Whether the corrected p is below 0.05 is reported.',depends_on=['table2-same-question-class'])
c('table2-same-question-experts','Within students, exam questions with better alignment-to-experts were answered better, in the ACC, posterior STG and precuneus.','Table 2, column "Same question", alignment-to-experts; Figure 4b and 4c; Results, Think like an expert, paragraph 2',
 QS+' ... Exam scores were also significantly correlated with alignment-to-experts in the precuneus',
 statistics=[st('ACC',.01,XE),st('posterior STG, precuneus',.05,XE)],
 expected=ex([('ACC',.23),('posterior STG',.17),('precuneus',.18)],'mean within-student r, same-question alignment-to-experts and score, '),
 criterion=WI+' The expert pattern of a question is the mean over the experts whose answer was rated 2 or higher.'+RULE)
c('table2-exam-nonsignificant-rois','In the exam analyses, Table 2 marks no significant correlation with score in the amygdala and early auditory control ROIs for any measure, nor for same-question alignment-to-experts in the angular gyrus, hippocampus and early visual ROIs, nor for alignment-to-class in the precuneus (both measures) and early visual (knowledge structure).','Table 2, exam columns',
 inferred='Read from the cells of Table 2 marked n.s.; no sentence of the paper states them together.',
 statistics=[st('same question, alignment-to-class, in precuneus, amygdala, early auditory',.05,X,rel='>'),st('same question, alignment-to-experts, in angular gyrus, hippocampus, amygdala, early auditory, early visual',.05,XE,rel='>'),st('knowledge structure, alignment-to-class, in precuneus, amygdala, early auditory, early visual',.05,X,rel='>')],
 criterion='A claim of absence, judged on the tests of table2-same-question-class, table2-same-question-experts and table2-knowledge-class, corrected over the eight ROIs of each column. Reproduced when none of the twelve cells has corrected p < 0.05, partially reproduced when one or two do, not reproduced otherwise. All r values are reported. The knowledge structure alignment-to-experts column is judged in table2-knowledge-experts-null, and the early visual cell of same-question alignment-to-class in same-question-class-visual.',depends_on=['table2-same-question-class','table2-same-question-experts','table2-knowledge-class'])
c('fig4d-same-question-searchlight','Across the cortex, same-question alignment-to-class and alignment-to-experts both correlate with question score in anterior and posterior medial regions.','Results, Think like an expert, paragraph 2; Figure 4d',
 'Our searchlight analysis results supported these findings, highlighting regions across anterior and PM cortex bilaterally (Fig. 4d ). Importantly, both alignment-to-experts and alignment-to-class searchlight results highlighted these medial cortical regions',
 statistics=[st('alignment-to-class map',.05,X,corr=VX),st('alignment-to-experts map',.05,XE,corr=VX)],
 criterion='The analyses of table2-same-question-class and table2-same-question-experts in each searchlight (M8), FDR over voxels (M7). Regions as in M9, anterior medial and posterior medial, each in both hemispheres. Reproduced when both maps have surviving voxels in all four under reading (a) or (b) of M9; partially reproduced when one map does, or when both do in one hemisphere only.')
LEN="In each student, question score is regressed on answer length over the 16 questions and the residual replaces the score (Results, Think like an expert, paragraph 3). The paper defines the residual as predicted minus true score, which reverses the sign of the correlation. Readings are (a) true minus predicted, which keeps the sign of the original analysis and fits the positive r of Supplementary Figure 2; (b) predicted minus true, as written, with the one-sided test unchanged. Answer length has the readings of exam-response-length. The code for this control is not in the repository. "
c('suppfig2ab-same-question-length-control','The same-question correlations between alignment and score are robust to response length, with maps highly similar to the original ones.','Results, Think like an expert, paragraph 3; Supplementary Figure 2a and 2b',
 'This procedure yielded cortical maps that were highly similar to those shown here (Supplementary Fig. 2 a, b ). Thus, across all brain areas showing a link between alignment and exam performance, effects were robust to response length',
 statistics=[st('alignment-to-class map, controlled for length',.05,X,corr=VX),st('alignment-to-experts map, controlled for length',.05,XE,corr=VX)],
 criterion=LEN+'"Highly similar" has no measure in the paper. It is judged as the paper shows it, by the regions with surviving voxels (M7 to M9). Reproduced when, under one reading, both controlled maps have surviving voxels in the anterior medial and posterior medial regions; partially reproduced when one map does. The overlap of surviving voxels and the spatial correlation of the r maps with those of fig4d-same-question-searchlight are reported.',depends_on=['fig4d-same-question-searchlight'])

KS="M1, M2, M5 to M7. Each student's knowledge structure is the 16 x 16 matrix of correlations of the student's question patterns with the template patterns; each row, without the diagonal, is correlated with the same row of the template's own matrix, giving one alignment value per question, which is correlated with question score within students as in table2-same-question-class (Methods, Knowledge structure alignment). "
c('table2-knowledge-class','Within students, questions whose knowledge structure is better aligned to the class were answered better, in the angular gyrus, ACC, hippocampus and posterior STG.','Table 2, column "Knowledge structure", alignment-to-class; Figure 5b; Results, Knowledge structure, paragraph 2',
 'We found that knowledge structure alignment was positively correlated with exam scores across the hippocampus, ACC, angular gyrus and temporal ROIs when derived for the student cohort (alignment-to-class, Table 2 )',
 statistics=[st('ACC, posterior STG',.01,X),st('angular gyrus, hippocampus',.05,X)],
 expected=ex([('angular gyrus',.17),('ACC',.21),('hippocampus',.13),('posterior STG',.23)],'mean within-student r, knowledge structure alignment-to-class and score, '),
 criterion=KS+"The class matrix can be read in two ways: (a) the correlations of the class average patterns with each other, as in the Methods, the average leaving out the student compared; (b) the mean of the other students' knowledge structures, as the Figure 5a legend's \"mean class knowledge structures\" allows and as the code does. Reproduced under either."+RULE)
c('table2-knowledge-experts-null','Knowledge structure alignment-to-experts does not correlate significantly with exam score in any ROI.','Table 2, column "Knowledge structure", alignment-to-experts; Results, Knowledge structure, paragraph 2',
 'ROI and searchlight analysis results for alignment-to-experts were not significant across all regions ( p > 0.05, corrected)',
 statistics=[st('all eight ROIs',.05,XE,rel='>')],
 criterion=KS+"The template is the mean expert pattern per question, without answers rated below 2. A claim of absence, judged on this test as the Methods write it. Reproduced when no ROI has corrected p < 0.05, not reproduced when any does; r is reported for each (paper -0.09 to 0.08). The code differs and is shown as a variant: it compares the student's matrix against the class template with the mean of the experts' matrices against the expert template.")
c('suppfig3-knowledge-experts-searchlight-null','No voxel shows a significant correlation between knowledge structure alignment-to-experts and exam score after correction, although the uncorrected map resembles the alignment-to-class map.','Results, Knowledge structure, paragraph 2; Supplementary Figure 3',
 'While alignment-to-experts searchlight results were qualitatively similar to alignment-to-class results (Supplementary Fig. 3 , p < 0.01, uncorrected), no voxels survived multiple comparisons correction',
 criterion='The analysis of table2-knowledge-experts-null in each searchlight (M8). A claim of absence, judged on FDR over voxels at q = 0.05 (M7). Reproduced when no voxel survives, not reproduced when any does; the number is reported. The resemblance has no measure in the paper and does not decide the outcome; voxels at p < 0.01 uncorrected in the anterior and posterior medial regions (M9) are reported. The variant is that of table2-knowledge-experts-null.')
c('fig5c-knowledge-class-searchlight','Across the cortex, knowledge structure alignment-to-class correlates with question score in medial regions, which are similar to those of the same-question analysis.','Results, Knowledge structure, paragraph 2; Figure 5c',
 'our searchlight analysis showed robust results for alignment-to-class, highlighting medial cortical regions (Fig. 5c ). Furthermore, the searchlight analysis showed a remarkable correspondence between knowledge structure and same-question results, with both maps highlighting similar medial regions',
 statistics=[st('voxels shown in the map',.05,X,corr=VX)],
 criterion='The analysis of table2-knowledge-class in each searchlight (M8), under both its readings, FDR over voxels (M7). The correspondence has no measure in the paper and is judged by region. Reproduced when voxels survive in the anterior medial and posterior medial regions (M9) both here and in the alignment-to-class map of fig4d-same-question-searchlight; partially reproduced when they survive here in both regions but the two maps do not agree, or in one region in both maps. The overlap of the two maps is reported.',depends_on=['fig4d-same-question-searchlight'])
c('suppfig2c-knowledge-length-control','The correlation between knowledge structure alignment-to-class and score is robust to response length.','Results, Knowledge structure, paragraph 2; Supplementary Figure 2c',
 'As a control, we repeated this analysis while controlling for response length, again obtaining highly similar results (Supplementary Fig. 2c )',
 statistics=[st('alignment-to-class map, controlled for length',.05,X,corr=VX)],
 criterion=LEN+'"Highly similar" is judged as in suppfig2ab-same-question-length-control. Reproduced when, under one reading, voxels of the controlled map survive in the anterior medial and posterior medial regions (M9); partially reproduced when they do in one. Overlap and spatial correlation with fig5c-knowledge-class-searchlight are reported.',depends_on=['fig5c-knowledge-class-searchlight'])
c('fig6a-class-intersection','Clusters in anterior medial, posterior medial and superior temporal cortex show significant effects in all alignment-to-class analyses, across lectures, recaps and exam.','Results, Effects in DMN regions across tasks; Figure 6a',
 'This analysis highlighted voxel clusters in anterior medial cortex, as well as in PM cortex and superior temporal cortex, that showed significant effects across all alignment-to-class analyses',
 criterion='Voxels significant at p < 0.05 corrected in all four maps (Methods, Intersection analysis): Figure 2d, Figure 3c, Figure 4d left and Figure 5c. Regions as in M9. Reproduced when the intersection holds voxels in all three regions under reading (a) or (b) of M9; partially reproduced when it does in one or two. A minimum cluster size is not given, so none is applied; cluster sizes are reported.',depends_on=['fig2d-lectures-searchlight','fig3cd-class-expert-searchlight','fig4d-same-question-searchlight','fig5c-knowledge-class-searchlight'])
c('fig6b-same-question-intersection','The voxels where same-question alignment-to-class and alignment-to-experts both correlate with exam score form a map similar to that of the alignment-to-class analyses.','Results, Effects in DMN regions across tasks; Figure 6b',
 'the intersection of the correlation map of same-question alignment-to-experts with exam scores and the correlation map of same-question alignment-to-class with exam scores yielded a similar map',
 criterion='Voxels significant at p < 0.05 corrected in both maps of Figure 4d (Methods, Intersection analysis). "Similar" has no measure in the paper and is judged by the regions the text names for Figure 6a (M9). Reproduced when the intersection holds voxels in anterior medial, posterior medial and superior temporal cortex under reading (a) or (b) of M9; partially reproduced when it does in one or two. The overlap with the map of fig6a-class-intersection is reported.',depends_on=['fig4d-same-question-searchlight','fig6a-class-intersection'])
doc=dict(schema_version=2,paper='doi:10.1038/s41467-021-22202-3',claims=C)
class D(yaml.SafeDumper):
    def ignore_aliases(s,d):return True
body=yaml.dump(doc,Dumper=D,sort_keys=False,allow_unicode=True,width=98)
open('claims/meshulam-2021.yaml','w').write(HEAD+body)
E
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/meshulam-2021.yaml paper/10.1038-s41467-021-22202-3.txt
grep -niE '\brather\b|—|–' claims/meshulam-2021.yaml; awk 'length>104' claims/meshulam-2021.yaml | head
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/meshulam-2021.yaml'))['claims'];ids={x['id'] for x in c}
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','inferred','statistics','expected','criterion')])
print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
git status --short | head; sed -n 80,150p claims/meshulam-2021.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/gen.py';s=open(p).read()
s=s.replace("""# Tolerances are 10% of the reported value, as the paper gives no interval for its correlations.
""","""# Tolerances are 10% of the reported value, as the paper gives no interval for its correlations.
# The paper has no rule for a partial match: the cuts for "partially reproduced" are the reader's,
# fixed here before any analysis of the data.
""").replace("197 min, each its own run)","197 min, one run per segment)")
open(p,'w').write(s)
E
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/meshulam-2021.yaml paper/10.1038-s41467-021-22202-3.txt; git status --short claims papers docs tools; sed -n 1,72p claims/meshulam-2021.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/meshulam-2021.yaml`. It passes `tools/claims_check.py` with 0 problems; nothing is committed.

**Text read**
- The version of record from PubMed Central (PMC7997890), main text and Methods.
- The Supplementary Information PDF, the Reporting Summary and the Peer Review File, all in full, and the first rows of each Source Data sheet.
- The linked code, `me-sh/think_like_an_expert_paper` at commit 318c793.
- I opened no dataset file. The code's notebooks print their outputs, so I did see per-participant exam scores and the r and p values behind Tables 2 and 3. The file's opening comment says so.

**Claims**

| | Count |
|---|---|
| Claims | 29 |
| With a quote | 26 |
| Marked `inferred` | 3 |
| With statistics | 20 |
| With expected values | 14 |
| With a criterion | 29 |

**Details the paper leaves open, and the readings named**
- **Z-scoring:** it appears only in the code. Readings: before or after the filler clips are trimmed.
- **Experts in the recaps:** all five, or the four who finished the exam.
- **Response length:** students only, or students and experts; four definitions of when an answer starts.
- **Length-control residual:** the paper writes "predicted minus true", which flips the sign of the correlation. Readings: as written, or true minus predicted.
- **Knowledge structure class template:** correlations of the averaged patterns (Methods), or the mean of the other students' matrices (Fig. 5a legend and code).
- **Hippocampus prediction index:** the Methods give p < 0.01, but the figure's index of 5 seems to fit only p < 0.05. Both are named.
- **"Strongest" alignment (Fig. 2b):** region mean above the cortical mean, or voxels in the top 10% of the map.
- **Map regions:** the paper gives no voxel counts or cluster sizes. Readings: its own ROI masks, or those plus neighbouring atlas regions. One surviving voxel is enough to count, which is lenient, so counts are also reported.

**For the second reader**
- The Results text calls the visual ROI significant for same-question alignment-to-class, but Table 2 marks it n.s. It has its own claim.
- The Methods and the code disagree on three points: affine or nonlinear warp, Fisher averaging within a video, and the expert knowledge structure comparison. The Methods are the main result and the code is a variant.
- The cut-offs for "partially reproduced", and the index of 5 or less for "early" prediction, are mine, not the paper's.

**Missing from the paper and its code**
- **Code:** none for the lecture searchlight against exam score, the prediction index, the length control, the intersection maps or the filler trimming.
- **Definitions:** no definition of the attention networks, so they are not judged.
- **Measures:** none for "highly similar" maps, so those are judged by region.

## End of run

32 turns, 4 minutes, $3.39 at API prices, result: success.
