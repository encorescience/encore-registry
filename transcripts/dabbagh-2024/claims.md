# dabbagh-2024 · claims · run 53216939824

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la . paper claims | head -80; wc paper/*.txt; awk '/Reader/{f=1} f' docs/protocol.md; cat tools/claims_check.py | head -80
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

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; grep -n '^#' docs/protocol.md; head -30 paper/*.txt | cut -c1-1500; ls | head -50; ls registry datasets records 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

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
 "offset": 1,
 "limit": 372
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
[... 352 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '30,175p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; which pdftotext; grep -n 'ds004926' -r questions queue targets papers 2>/dev/null | cut -c1-600 | head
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
[... 342 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-imag_a_00273.txt",
 "offset": 30,
 "limit": 75
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-imag_a_00273.txt",
 "offset": 105,
 "limit": 95
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-imag_a_00273.supp-imag_a_00273-supp.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/dabbagh-2024.yaml papers/match/openneuro-ds004926.yaml; sed -n 53190,53225p targets/openneuro.json; grep -n -i 'github\|osf\|code' paper/*.txt | cut -c1-500
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-imag_a_00273.txt",
 "offset": 200,
 "limit": 230
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
git clone --quiet https://github.com/eippertlab/pain-reliability-spinalcord "$TMPDIR/code" && cd "$TMPDIR/code" && git log --format='%H %ad %s' | head; git ls-files | head -200; cat README.md; git ls-files | xargs wc -l | tail -60
```

```
9d49bcde22f80c3691aa7b75b794e964dfcc741a Tue Aug 6 16:28:41 2024 +0200 Update README.md
16ed09d6d35c67e92f200dc2c4527e64ad94cd93 Tue Aug 6 16:27:23 2024 +0200 Update README.md
50b92969e104c1ea6c579ffdc2597ab2306bb53e Tue Aug 6 16:14:53 2024 +0200 Update README.md
274c850ff16a22df3e22a5eda91dc8ba7413ecf5 Mon Aug 5 12:05:37 2024 +0200 Update 02_Masks.sh
1978582fca213eaeb03f007707f11d135a23aa30 Thu Jun 27 14:02:52 2024 +0200 Update skin_conductance_epochCombined.m
9999b3acf2a8b852901be04e5aacbc7b687bbce6 Thu Jun 27 14:02:37 2024 +0200 Update pupil_dilation_epochCombined.m
64eedb69ba6ce17e55737b78f81eab6b9a39ed87 Thu Jun 27 14:02:18 2024 +0200 Update skin_conductance_epoch.m
fed6032ff9fa8c732bac674dfe88fd5efa3afeef Thu Jun 27 14:01:15 2024 +0200 Update m_08_scr.m
98ea4ee9c709054bc5b99badc189538b777efdfc Thu Jun 27 14:00:59 2024 +0200 Update m_07_pupil.m
cce7538af366bebe04c63b65917290f85856df1d Thu Jun 27 14:00:26 2024 +0200 Update m_03_MotionOutliers.m
1_preprocessing/01_DenoiseMoco.sh
1_preprocessing/02_MotionOutliers.sh
1_preprocessing/04_PNM.sh
1_preprocessing/05_T2w.sh
1_preprocessing/06_Normalization.sh
1_preprocessing/m_03_MotionOutliers.m
1_preprocessing/m_07_pupil.m
1_preprocessing/m_08_scr.m
2_glm/01_Feat.sh
2_glm/02_Masks.sh
[... 181 more lines not kept]
```

**Agent**

The main text, Methods and supplement are all here, and the paper's code is public. I'm reading the analysis code now, before writing any criteria.

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; for f in 2_glm/*; do echo "=== $f"; cat "$f"; done
```

```
=== 2_glm/01_Feat.sh
#!/bin/bash
# 01_Feat.sh

#what shall be done
create_fsf=1
run_feat=1
normalize_feat=1

#Directories
original_fsf=/data/pt_02306/main/code/github/pain-reliability-spinalcord/helper_functions/design.fsf

for subject in {1..40}; do
  for session in {1..2}; do
    printf -v sub "%02d" $subject
    printf -v ses "%02d" $session
    echo "subject: " $sub "session: " $ses
    echo "run: $run"

    #Directories
[... 585 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; for f in 4_spatialspecificity/02* 4_spatialspecificity/03* 5_reliability/*; do echo "=== $f"; cat "$f"; done; cat 4_spatialspecificity/01* | head -120
```

```
=== 4_spatialspecificity/02_CordQuadrants.py
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python version: 3.10.9
pandas version: 1.5.0
seaborn version: 0.11.0
matplotlib version: 3.6.3
"""

#%% Import Modules
import pandas as pd
import seaborn as sns
import matplotlib as mpl
import matplotlib.pyplot as plt

#%% Directories
project_dir = '/data/pt_02306/main/data/pain-reliability-spinalcord/'
data_dir = f'{project_dir}derivatives/results/spatial_specificity/'
out_dir = data_dir
[... 446 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; for f in 3_heateffect/* helper_functions/*epoch.m; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (41.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d521363e-4f63-4c23-a7bc-59f9c03aef4f/tool-results/bzsfp2eb5.txt

Preview (first 2KB):
=== 3_heateffect/01_scr.py
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python version: 3.10.9
pandas version: 1.5.0
seaborn version: 0.11.0
numpy version: 1.23.3
matplotlib version: 3.6.3
pingouin version: 0.5.3
"""

#%% Import Modules
import pandas as pd
import seaborn as sns
import numpy as np
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; for f in 7_quality/*; do echo "=== $f"; cat "$f"; done
```

```
=== 7_quality/1_HBandHRVQuality.py
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python version: 3.10.9
pandas version: 1.5.0
numpy version: 1.23.3
seaborn version: 0.11.0
matplotlib version: 3.6.3
pingouin version: 0.5.3
ptitprince version: 0.2.6
scipy version: 1.11.4
"""

#%% Import Modules
import pandas as pd
import numpy as np
import glob 
import seaborn as sns
import matplotlib.pylab as plt
[... 706 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; for f in 6_posthoc/4*/* 6_posthoc/readme 6_posthoc/ICC_PostHoc.py 6_posthoc/3*/1_glm/*; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (46.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d521363e-4f63-4c23-a7bc-59f9c03aef4f/tool-results/bdg4qfcso.txt

Preview (first 2KB):
=== 6_posthoc/4_BOLDCorrelations/1_calculate_angle_tob0.py
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pandas version: 1.5.0
numpy version: 1.23.3
"""

#%% Import Modules
import pandas as pd
import numpy as np
import glob
import json
from pathlib import Path

#%% Functions
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; for f in 6_posthoc/1*/2_glm/0[1345]* 6_posthoc/1*/4*/02* 6_posthoc/1*/4*/03* 6_posthoc/1*/5*/* 6_posthoc/2*/*/*; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (44.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d521363e-4f63-4c23-a7bc-59f9c03aef4f/tool-results/bn3paplgc.txt

Preview (first 2KB):
=== 6_posthoc/1_CombinedRuns/2_glm/01_FeatCombined.sh
#!/bin/bash
# 01_Feat.sh

#what shall be done
create_fsf=1
run_feat=1
normalize_feat=1

#Directories
original_fsf=/data/pt_02306/main/code/github/pain-reliability-spinalcord/helper_functions/design.fsf

for subject in {1..40}; do
  for session in {1..2}; do
    printf -v sub "%02d" $subject
    printf -v ses "%02d" $session
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; for f in 1_preprocessing/*; do echo "=== $f"; cat "$f"; done; grep -v '^#' helper_functions/design.fsf | grep -v '^$' | head -150
```

```
<persisted-output>
Output too large (36.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d521363e-4f63-4c23-a7bc-59f9c03aef4f/tool-results/bimu0eyz0.txt

Preview (first 2KB):
=== 1_preprocessing/01_DenoiseMoco.sh
#!/bin/bash
# 01_DenoiseMoco.sh

# What shall be done
prepData=1
thermnoise=1
moco=1
moco_refined=1
csf_mask=1

# Loop across sessions for data preparation
for subject in {1..40}; do
  for session in {1..2}; do
    printf -v sub "%02d" $subject
    printf -v ses "%02d" $session
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d521363e-4f63-4c23-a7bc-59f9c03aef4f/tool-results; grep -vE 'plt\.|sns\.|ax\.|axes|^$' $D/bzsfp2eb5.txt | head -c 29000
```

```
=== 3_heateffect/01_scr.py
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python version: 3.10.9
pandas version: 1.5.0
seaborn version: 0.11.0
numpy version: 1.23.3
matplotlib version: 3.6.3
pingouin version: 0.5.3
"""
#%% Import Modules
import pandas as pd
import seaborn as sns
import numpy as np
from math import sqrt
import matplotlib.pyplot as plt
import matplotlib as mpl
import matplotlib.patches as patches
import glob
[... 626 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d521363e-4f63-4c23-a7bc-59f9c03aef4f/tool-results; grep -vE 'plt\.|sns\.|ax\.|axes|^$' $D/bdg4qfcso.txt | head -c 29000
```

```
=== 6_posthoc/4_BOLDCorrelations/1_calculate_angle_tob0.py
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pandas version: 1.5.0
numpy version: 1.23.3
"""
#%% Import Modules
import pandas as pd
import numpy as np
import glob
import json
from pathlib import Path
#%% Functions
def calculate_deviation_angle(row):
    # Extract row and column direction cosines
    x_direction  = np.array(row["orientation"][:3])
    y_direction  = np.array(row["orientation"][3:])
    
    # Calculate the normal vector to the image plane
[... 580 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/6_posthoc"; cat 1*/2_glm/03* | head -150; grep -vE 'plt\.|ax|^$' 1*/4*/03*; grep -vE 'plt\.|ax|^$' 1*/2_glm/05* | head -60; sed -n 1,110p 1*/5*/01*
```

```
#!/bin/bash
# 02_2ndLevel.sh

#what shall be done
prep_sessionwise=1
run_dhl_sessionwise=1
run_cord_sessionwise=1
run_cord_dil_sessionwise=1

prep_avg=1
run_dhl_avg=1
run_cord_avg=1
run_cord_dil_avg=1

#Directories
template_dir=/data/u_dabbagh_software/sct_5.5/data/PAM50/template
project_dir=/data/pt_02306/main/data/pain-reliability-spinalcord
mask_dir=$project_dir/derivatives/masks
groupdir=$project_dir/derivatives/results/CombinedRuns/glm
mkdir -p $groupdir
[... 371 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/6_posthoc"; cat 2*/1*/* 2*/2*/0[123]* | head -230; grep -vE 'plt\.|ax|^$' 1*/3*/0[1234]* | grep -iE 'exclu|agg|groupby|min\(|max\(|mean|ttest' | cut -c1-260
```

```
#!/bin/bash
# 1_ExtractDHR.sh
# create mask that

# What shall be done
prep_mask=1
extract_timeseries=1

#common directories
atlas_dir=/data/u_dabbagh_software/sct_5.5/data/PAM50/atlas #insert here your path to the SCT PAM50 atlas
project_dir=/data/pt_02306/main/data/pain-reliability-spinalcord
mask_dir=$project_dir/derivatives/masks
dh_template=PAM50_atlas_35

fslmaths $atlas_dir/${dh_template}.nii.gz -bin $mask_dir/${dh_template}_bin_00.nii.gz -odt int

# Loop across sessions for data preparation
for subject in {1..40}; do
  for session in {1..2}; do
    printf -v sub "%02d" $subject
[... 248 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; cat 1_preprocessing/01* 1_preprocessing/02* 1_preprocessing/06* | head -c 20000;
```

```
#!/bin/bash
# 01_DenoiseMoco.sh

# What shall be done
prepData=1
thermnoise=1
moco=1
moco_refined=1
csf_mask=1

# Loop across sessions for data preparation
for subject in {1..40}; do
  for session in {1..2}; do
    printf -v sub "%02d" $subject
    printf -v ses "%02d" $session
    echo "subject: " $sub "session: " $ses

    #Directories
    github_folder=/data/pt_02306/main/code/github/pain-reliability-spinalcord
    project_dir=/data/pt_02306/main/data/pain-reliability-spinalcord
[... 253 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; cat 1_preprocessing/m_0[378]* 1_preprocessing/04*; grep -E '^set fmri\((tr|npts|ndelete|temphp|smooth|paradigm_hp|prewhiten|derivs|convolve|shape|tempfilt|evs|con_real1|deriv_yn|motionevs|confound|regstand|mc|bet|norm|z_thresh|thresh|noise|noisear)' helper_functions/design.fsf; cat 6_posthoc/1*/1*/01* | head -150
```

```
clc 
clear all

%%  enable FSL
setenv('FSLDIR', '/afs/cbs.mpg.de/software/fsl/5.0.11/ubuntu-xenial-amd64/'); %insert your FSL dir here
fsldir = getenv('FSLDIR');
fsldirmpath = sprintf('%s/etc/matlab',fsldir);
path(path, fsldirmpath);
setenv('FSLOUTPUTTYPE', 'NIFTI_GZ'); % this to tell what the output type would be

%% Identification %% 
for subject=1::40
    for session=1:2
        clearvars -except subject session
        sub=['sub-',num2str(subject,'%02.f')]
        ses=['ses-',num2str(session,'%02.f')]

        %% Directories and files%%
        %change to your own
        project_dir = ['/data/pt_02306/main/data/pain-reliability-spinalcord/derivatives/']
[... 506 more lines not kept]
```

**Agent**

The code settles several details the Methods leave open, and contradicts the Methods in a few places. I'm checking those remaining spots before writing.

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; grep -n 'data_sample' 3_heateffect/*.py 6_posthoc/1*/3*/*.py; grep -vE 'sns\.|plt\.' 6_posthoc/3*/1*/03*; sed -n 1,117p 6_posthoc/3*/1*/01*
```

```
3_heateffect/01_scr.py:85:data_sample = data[(data["epoch"]>=100)&(data["epoch"]<900)] #the interval is 11 second long, goes from -1 to 1000, so this is taking 0 to 8 seconds
3_heateffect/01_scr.py:86:data_sample_max = data_sample.groupby(["sub","ses","trial"])["val_scaled"].max().reset_index()
3_heateffect/01_scr.py:87:data_sample_max_avg = data_sample_max.groupby(["sub","ses"])["val_scaled"].mean().reset_index()
3_heateffect/01_scr.py:89:reliability= pg.intraclass_corr(data=data_sample_max_avg, targets="sub", raters="ses", ratings="val_scaled")
3_heateffect/01_scr.py:90:data_sample_max_avg.to_csv(f'{out_dir}peak_scr_ReliabilityRun.csv')
3_heateffect/01_scr.py:92:data_ttest = data_sample_max_avg.pivot_table(values="val_scaled", columns="ses", index="sub")
3_heateffect/02_pupil.py:82:data_sample = data[(data["epoch"]>=100)&(data["epoch"]<900)] #the interval is 11 second long, goes from -1 to 1000, so this is taking 0 to 8 seconds
3_heateffect/02_pupil.py:83:data_sample_max = data_sample.groupby(["sub","ses","trial"])["val_scaled"].max().reset_index()
3_heateffect/02_pupil.py:84:data_sample_max_avg = data_sample_max.groupby(["sub","ses"])["val_scaled"].mean().reset_index()
3_heateffect/02_pupil.py:86:reliability= pg.intraclass_corr(data=data_sample_max_avg, targets="sub", raters="ses", ratings="val_scaled")
3_heateffect/02_pupil.py:87:data_sample_max_avg.to_csv(f'{out_dir}peak_pupil_ReliabilityRun.csv')
3_heateffect/02_pupil.py:89:data_ttest = data_sample_max_avg.pivot_table(values="val_scaled", columns="ses", index="sub")
3_heateffect/03_heart.py:124:data_sample = data[(data["epoch"]>=100)&(data["epoch"]<900)] #the interval is 11 second long, goes from -1 to 1000, so this is taking 0 to 8 seconds
3_heateffect/03_heart.py:125:data_sample_max = data_sample.groupby(["sub","ses","trial"])["val_scaled"].min().reset_index()
3_heateffect/03_heart.py:126:data_sample_max_avg = data_sample_max.groupby(["sub","ses"])["val_scaled"].mean().reset_index()
3_heateffect/03_heart.py:
[... 285 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; cat helper_functions/skin_conductance_epoch.m | sed -n 15,86p; sed -n 35,140p helper_functions/pupil_dilation_epoch.m; grep -n 'rating' 6_posthoc/1*/3*/04* | head -30; diff helper_functions/fsl_motion_outliers_edited <(echo) | grep -iE 'refrms|ref' | head -20; sed -n 20,83p 6_posthoc/1*/2*/04*; cat helper_functions/thermalNoiseRemoval.m | grep -v '^%' | head -60; cat 6_posthoc/1*/1*/readme 6_posthoc/1*/2*/readme 6_posthoc/3*/readme; grep -v '^#' 1_preprocessing/05* | head -80
```

```
scr_epo_all = [];
new_name = [cfg.sub,'_',cfg.ses];
for ifile=1:numel(cfg.runs)
    name_stem = fullfile([cfg.runs{ifile}]);
    
    scr_file = fullfile(raw_file_path, [name_stem '.tsv']);
    pattern = 'run-\d+';
    run = regexp(scr_file, pattern, 'match');
    run = run{1}
    data = readtable(scr_file, "FileType","text",'Delimiter', '\t');
    data_t = table2array(data)';
    sr = 100;
    % get event info
    eventfile_list = dir(fullfile(cfg.eventdir, [cfg.sub,'*',run,'*_events.tsv']));
    eventfile = fullfile(cfg.eventdir, [eventfile_list.name]);
    events = readtable(eventfile, "FileType","text",'Delimiter', '\t');
    onsets = events.onset_scr;
    
    scr_epo = epoch(data_t, onsets, [interval(1)*sr interval(2)*sr]);
    scr_epo = squeeze(scr_epo); % removes useless channel dimension
[... 403 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 53198,53260p targets/openneuro.json; grep -n 'ds004926' -A40 papers/manifest.yaml | head -60; ls claims | wc -l; python3 -c "
print(2*94/(94+285))"; which pdftotext; python3 -c "import fitz" ; python3 -c "import pypdf"
```

```
Exit code 1
   "id": "ds004926",
   "name": "Reliability of taskbased fMRI in the dorsal horn of the human spinal cord",
   "url": "https://openneuro.org/datasets/ds004926/versions/1.3.1",
   "doi": "10.18112/openneuro.ds004926.v1.3.1",
   "published_version": "1.3.1",
   "git_commit": "bffa92b11d6c5c1edb50fc251911f3f12e61ff68",
   "versions": 6,
   "latest": true,
   "published": "2026-06-03",
   "license": "CC0",
   "bids_version": "1.9.0",
   "modalities": [
    "mri"
   ],
   "subjects": 40,
   "sessions": [
    "02",
    "01"
   ],
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn 'claims_check\|claims/' .github/workflows/papers.yml | head -20; grep -lE 'supp' claims/*.yaml | head -5; grep -nE 'conjunction|[Ss]upplement.*(transcri|PDF)' claims/*.yaml | head -5; awk '/te40|combined/ ' "$TMPDIR/code/6_posthoc/1_CombinedRuns/1_preprocessing/06_NormalizationCombined.sh" | head; cat "$TMPDIR/code/6_posthoc/1_CombinedRuns/1_preprocessing/06_NormalizationCombined.sh" | tail -35; grep -n 'threshZ' "$TMPDIR/code/6_posthoc/1_CombinedRuns/1_preprocessing/m_03_MotionOutliersCombined.m" | tail -5; grep -n 'con_real\|deriv_yn\|contrast' "$TMPDIR/code/helper_functions/design_withinRun.fsf"
```

```
claims/abadchi-2020.yaml
claims/abramson-2023.yaml
claims/adams-2017.yaml
claims/aerts-2018.yaml
claims/agarwal-2018.yaml
claims/abadchi-2020.yaml:8:# and the legends of every figure supplement, video and source data file. No PDF was supplied, so
claims/adams-2017.yaml:8:# has no supplement. No PDF was available. The two display equations (Eq 1, the n-tuple
claims/agarwal-2018.yaml:10:# check of 2026-12-26 read the figures, in the supplement's PDF and in the publisher's open access PDF
claims/agarwal-2018.yaml:696:    match. The plotted points are read from the vector drawing in the supplement's PDF and compared
claims/agarwal-2018.yaml:710:  - Header, text read. It said no figure image could be read. The supplement's PDF does render, and the publisher's open access PDF of the paper was fetched and its figures read. The header now lists the pairs that carry an asterisk and approximate bar values, which decide no claim.
    #Directories
    project_dir=/data/pt_02306/main/data/pain-reliability-spinalcord
    anat_dir=$project_dir/derivatives/sub-${sub}/ses-${ses}/anat/preprocessing/normalization
    data_dir_epi=$project_dir/derivatives/sub-${sub}/ses-${ses}/func/preprocessing/CombinedRuns
    out_dir_epi=$data_dir_epi/normalization
    mkdir -p $out_dir_epi
    template_dir=/data/u_dabbagh_software/sct_5.5/data/PAM50/template #insert here your path to the SCT PAM50 template

    # Normalize  ReliabilityRun moco refined epi and create warp fields
    if [ $normalize_epi = 1 ]; then
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
grep -lE 'openneuro' -r claims/*.yaml | wc -l; grep -nE -i 'PAM50|MNI template|Schaefer|Glasser|atlas' claims/*.yaml | cut -c1-230 | head -40; grep -n 'with_inputs' docs/*.md | cut -c1-250 | head; grep -rlE 'dataset:' claims/*.yaml | wc -l; ls -t claims | head -3; head -45 "claims/$(grep -lE 'fMRI' claims/*.yaml | head -40 | tail -1 | xargs basename)"
```

```
35
claims/aerts-2018.yaml:70:# mask. MEN, T1 and mask taken to MNI space (FLIRT, 12 DOF), any region of the fsaverage atlas in
claims/aminoff-2015.yaml:161:    either hemisphere counts. The atlas used to name regions is not given; a standard
claims/aminoff-2015.yaml:162:    anatomical atlas in MNI space is used and named.
claims/aminoff-2015.yaml:186:    others. The atlas is not given; a standard one is used and named.
claims/arbabi-2023.yaml:51:#   temperature, no blockers; features from the original authors (github.com/berenslab/mini-atlas).
claims/arbabi-2023.yaml:328:  where: Scala et al. 2021 data, github.com/berenslab/mini-atlas, with the paper's scores in
claims/arbabi-2023.yaml:350:    mini-atlas), with the paper's scores in github.com/keon-arbabi/patch-seq-microglia at bb5c0e2
claims/arbabi-2023.yaml:377:  where: Scala et al. 2021 data, github.com/berenslab/mini-atlas, with the paper's scores in
claims/arbabi-2023.yaml:478:  where: Scala et al. 2021 data, github.com/berenslab/mini-atlas, with the paper's scores in
claims/arbabi-2023.yaml:908:  where: Scala et al. 2021 electrophysiology features, github.com/berenslab/mini-atlas, with the
claims/arsenault-2019.yaml:311:    hemisphere, and they overlap V3d and PITv as defined by the retinotopic atlas (Janssens et
claims/arsenault-2019.yaml:334:    (V1, V2, V3, V4, V4A, PITv, each the localizer map at p < 0.001 intersected with the atlas,
claims/arsenault-2019.yaml:361:    atlas areas V1 to PITv, leave-one-run-out cross-validation; voxel p from 10000 label
claims/arsenault-2019.yaml:579:    medial to the atlas PITv; partially reproduced when the cluster survives elsewhere in visual
claims/arsenault-2019.yaml:593:    boundaries for these regions and names no atlas for them; this is open, and the atlas used
claims/atanas-2023.yaml:637:  source: Results, An atlas of how the defined neuron classes in the C. elegans connectome encode
claims/atanas-2023.yaml:652:  source: Results, An atlas of how the defined neuron c
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; sed -n 38,112p 6_posthoc/1*/3*/03*; sed -n 125,150p 2_glm/03_GroupLevel.sh >/dev/null; grep -n 'te\|1800\|tr' 6_posthoc/1*/3*/02* | grep -iE 'shortest|exclu|tr1|glob' | head; grep -rn -iE 'short|TR ?=|1560|1320' --include=* . | grep -v '.git/' | head; sed -n 380,427p helper_functions/fsl_motion_outliers_edited; git describe --tags 2>/dev/null
```

```
for subject in range(1, 41):
        sub = 'sub-' + str(subject).zfill(2)
        print('subject: ',sub)
        print('session: ',ses)
        data_dir = f'{project_dir}derivatives/{sub}/{ses}/physio/'
        result_dir = f'{data_dir}heart/'
        if not os.path.exists(result_dir):
            os.mkdir(result_dir)
        physio_files = glob.glob(f'{data_dir}*physio.tsv')
        physio_files = np.array(sorted(physio_files))
        for physio_file in physio_files:
            run = next((r for r in ["run-01", "run-02", "run-03", "run-04", "run-05"] if r in physio_file), None)
            print(run)

            baseline = (-5, 0)  # interval for baseline correction
            interval = (-1, 10)  # interval for epoch
            sr = 1000

            #get data
            data = pd.read_csv(physio_file, sep="\t")
[... 112 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/dabbagh-2024.yaml",
 "content": "# Claims for Dabbagh et al. (2024), Imaging Neuroscience, \"Reliability of task-based fMRI in the\n# dorsal horn of the human spinal cord\", doi:10.1162/imag_a_00273, on OpenNeuro ds004926.\n# Written by an agent (model \"claude-opus-5-6\", Claude Code, runner \"GitHub Actions\"), 2027-01-01,\n# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).\n#\n# Text read. The article as served by PubMed Central (PMC12290578, JATS flattened to text), in full,\n# with Table 1 and the figure legends, and the supplement (PDF, 8 pages: Supplementary Figures 1 to\n# 3, Supplementary Tables 1 to 4, Deviations from preregistration). No PDF of the article was\n# supplied, so its figures were not seen. The supplement is not in the text file. Its p-values and\n# intervals were read from the PDF, so the claims checker reports those it cannot find in the text\n# file.\n#\n# Code read. github.com/eippertlab/pain-reliability-spinalcord at commit\n# 9d49bcde22f80c3691aa7b75b794e964dfcc741a (2 commits after v1.1). It holds preprocessing, GLM,\n# masks, group tests, statistics, ICC, post hoc analyses and quality checks. It holds no printed\n# results. The dataset's data and files were not opened; only its title and one-line description.\n#\n# Data the paper used. 40 healthy volunteers (20 female, mean age 27.3, range 18 to 35), 2 sessions on\n# consecutive days, 5 runs per session. A run is 160 volumes (4 min 48 s) with 20 heat stimuli (1 s,\n# 48 C, left inner forearm, 11 to 13 s apart). The Reliability Run (TE 40 ms, TR 1800 ms) was measured\n# on both days on the same skin patch, and is used unless a claim says otherwise. The Combined Runs are\n# the four runs per day with TR 1800 ms (TE 25 to 55 ms, with the Reliability Run). The two runs with\n# shorter TR were not used. EPI of 16 axial slices (1 x 1 x 5 mm), C5 to C8; T2w at 0.8 mm. Also ECG,\n# respiration, skin conductance, pupil diameter, and one rating per run (0 to 100, 50 is pain\n# threshold). The code cuts every run to its first 160 volumes.\n# Participants left out, numbers from the code: ratings 3 and 31 (n = 38); SCR 16 and 39 (n = 38);\n# PDR 11, 13, 16, 22, 28 and 30 (n = 34); none for HPR or BOLD (n = 40).\n#\n# METHOD P, peripheral responses (Methods, Peripheral physiological data analysis). Epochs of -1 to\n# 10 s around each stimulus onset; one value per trial; mean of the 20 trials per participant and day.\n#   SCR: 100 Hz, low-pass 1 Hz, baseline at onset, maximum from 0 to 8 s.\n#   PDR: blinks removed with 100 ms either side, linear interpolation, 100 Hz, low-pass 4 Hz, baseline\n#     at onset, maximum from 0 to 4 s.\n#   HPR: each interbeat interval given to its following R-peak, linear interpolation at 10 Hz,\n#     second-order Butterworth band-pass 0.01 to 0.5 Hz, baseline the mean of the 5 s before onset,\n#     minimum from 0 to 8 s.\n#   Where the code differs from the Methods it is a variant: PDR window 0 to 8 s (02_pupil.py); HPR at\n#   100 Hz and set to zero again at onset after the baseline step (03_heart.py). The code settles what\n#   the Methods leave out: intervals outside 0.5 to 1.6 s are dropped; the filter runs forward and\n#   backward. The code divides by the overall maximum, which changes no t, r or ICC.\n#   Open: the filter type and order for SCR and PDR. A standard zero-phase Butterworth is used.\n#\n# METHOD B, BOLD (Methods, fMRI data analysis). MP-PCA denoising; slice-wise motion correction in two\n# passes; segmentation; T2w to PAM50, then PAM50 to the mean EPI; FEAT with 2 mm FWHM SUSAN smoothing,\n# 100 s high-pass, heat onsets (1 s) convolved with a double-gamma HRF and its temporal derivative,\n# 33 slice-wise PNM regressors (32 cardiac, respiratory and interaction, 1 CSF), 2 slice-wise motion\n# regressors, and one regressor per outlier volume. The beta (cope1) and z maps are warped to PAM50\n# space (0.5 mm) with spline interpolation. Software: FSL 6.0.3, SCT 5.5 with its PAM50 template and\n# atlas.\n#   The code settles: no prewhitening (design.fsf); PNM orders 4, 4, 2 and 2; the moco parameters.\n#   Variant from the code: outlier volumes are those at 2 SD above the mean of dVARS or refRMS\n#   (m_03_MotionOutliers.m), where the Methods say 3 SD. The Methods' 3 SD is the main result.\n#   Manual steps (vertebral labels, some pontomedullary junction positions, one corrected mask)\n#   are in the code only in part; what is done in their place is to be stated.\n# MASKS (Methods, Masks; 02_Masks.sh). Segments in PAM50 z slices: C5 850 to 882, C6 819 to 849, C7 788\n# to 818, C8 756 to 787. Horns are every non-zero voxel of PAM50 atlas 34 (left dorsal), 35 (right\n# dorsal), 30 (left ventral) and 31 (right ventral). Quadrants split the PAM50 cord mask at x = 70 and\n# y = 70. Dilated masks grow the cord mask by 6 voxels. Printed sizes serve as a check: left dorsal\n# horn C6 502, right ventral horn C6 719, dilated dorsal quadrants C6 5888, dilated ventral 6671.\n# GROUP TEST (Methods, Average and day-wise BOLD responses; 03_GroupLevel.sh). FSL randomise, one-sample\n# t-test on 40 beta maps, positive contrast, voxel-wise p, maps cut to z 763 to 876. The number of\n# permutations is not given; the code sets none, which is randomise's default of 5000. A printed\n# t(39) with a voxel count is read as the largest t in the mask.\n# ICC (Methods, Intraclass correlation coefficient). ICC(3,1) from Pingouin 0.5.3, with the bands of\n# Cicchetti (1994): below 0.4 poor, 0.4 to 0.59 fair, 0.6 to 0.74 good, 0.75 and above excellent. BOLD\n# measures per participant and day within a mask: peak (the largest value), top 10% (mean of voxels at\n# or above the 90th percentile, 05_StatsinPy.py), and average.\n#\n# Tolerances. For an ICC, the distance from the value to the nearer end of its printed 95% interval.\n# For other numbers, 10% of the value, except where a criterion gives a reason.\n#\n# Printed values that do not fit together (each is dealt with in its claim):\n#   - Combined Runs Dice 0.80 at corrected p < 0.05, against 94, 285 and 94 overlapping voxels, which\n#     give 2 x 94 / (94 + 285) = 0.50.\n#   - tSNR F(1,38), where 40 participants would give 39 error degrees of freedom.\n#   - Table 1 intervals for the dilated right ventral quadrant, 0.53 (0.02 to 0.58) and 0.45 (0.14 to\n#     0.46), for HPR, 0.77 (0.55 to 0.85), and Supplementary Table 2 for PDR, 0.19 (-0.16 to 0.81),\n#     are lopsided in a way the other intervals are not.\n#   - The Methods give the group Dice thresholds as 0.01 and 0.5; the Results and the code use 0.05.\nschema_version: 2\npaper: doi:10.1162/imag_a_00273\nclaims:\n- id: ratings-painful\n  statement: Participants rated the heat stimuli as clearly painful, with a mean intensity of 71.7\n    (SD 12.1, n = 38) across both days, above the pain threshold of 50.\n  source: Results, Behavioral and physiological responses, paragraph 1; Figure 2, left\n  quote: Across both days, the participants reported an average stimulus intensity of 71.7 ( Fig. 2 ,\n    left, n = 38, SD = 12.1), indicating that the employed heat stimuli were perceived as clearly\n    painful\n  expected:\n  - quantity: mean rating across both days\n    value: 71.7\n    tolerance: 2.0\n    unit: NRS points\n  - quantity: SD of ratings across participants\n    value: 12.1\n    tolerance: 1.21\n    unit: NRS points\n  criterion: Each participant's two Reliability Run ratings are averaged (04_rating.py), then the mean\n    and SD are taken over the 38 participants. Reproduced when both are within tolerance and the\n    mean is above 50. The tolerance of the mean is its standard error, 12.1 over the square root of 38.\n- id: fig2-physiological-responses\n  statement: The heat stimuli evoked robust autonomic responses, seen in skin conductance, pupil\n    dilation and heart period.\n  source: Results, Behavioral and physiological responses, paragraph 1; Figure 2, right\n  quote: This subjective percept was accompanied by robust physiological changes ( Fig. 2 ), as\n    evidenced in skin conductance responses (SCR), pupil dilation responses (PDR), and heart period\n    responses (HPR)\n  criterion: Method P epochs, averaged over trials, days and then participants, with the standard error\n    over participants, as Figure 2 shows them. The paper reports no test for this finding, so how\n    \"robust\" is judged is open, and the figure's own display is used. Reproduced when, for each\n    measure, the mean trace at its extreme inside the Methods' window (SCR maximum 0 to 8 s, PDR\n    maximum 0 to 4 s, HPR minimum 0 to 8 s) differs from zero in that direction by more than the\n    standard error. Partially reproduced when this holds for one or two of the three. The size in\n    standard errors is reported.\n- id: fig2-responses-similar-across-days\n  statement: Ratings, skin conductance, pupil dilation and heart period responses did not differ\n    between the two days.\n  source: Results, Behavioral and physiological responses, paragraph 1; Figure 2\n  quote: similar responses when compared across days (t rating (37) = 0.15, p rating = 0.88; t SCR\n    (37) = 0.86, p SCR = 0.39; t PDR (33) = 0.67, p PDR = 0.51; t HPR (39) = 0.48, p HPR = 0.63\n  statistics:\n  - about: ratings, Day 1 against Day 2\n    test: paired two-sided t-test\n    statistic: t(37) = 0.15\n    p: 0.88\n    n: 38 participants\n  - about: SCR, Day 1 against Day 2\n    test: paired two-sided t-test\n    statistic: t(37) = 0.86\n    p: 0.39\n    n: 38 participants\n  - about: PDR, Day 1 against Day 2\n    test: paired two-sided t-test\n    statistic: t(33) = 0.67\n    p: 0.51\n    n: 34 participants\n  - about: HPR, Day 1 against Day 2\n    test: paired two-sided t-test\n    statistic: t(39) = 0.48\n    p: 0.63\n    n: 40 participants\n  criterion: A claim of absence, judged on the paper's test, a paired two-sided t-test between days of\n    the Method P value per participant and day (Methods, HPR, SCR and PDR), and of the rating\n    (01_ICC.py). Threshold 0.05, the alpha of the code. Reproduced when none of the four has\n    p < 0.05; partially reproduced when one does; not reproduced when two or more do. The mean\n    difference is given for each.\n- id: fig3-average-response\n  statement: Averaged across days, heat evoked a significant BOLD response in the ipsilateral (left)\n    dorsal horn of spinal segment C6 (t(39) = 4.51, corrected p = 0.002, 61 voxels).\n  source: Results, BOLD responses, Amplitudes, paragraph 1; Figure 3\n  quote: Averaged across days, we observed a significant response in the ipsilateral dorsal horn in\n    spinal segment C6 (t(39) = 4.51, p corr = 0.002, 61 suprathreshold voxels\n  statistics:\n  - test: one-sample t-test, voxel-wise permutation (FSL randomise)\n    statistic: t(39) = 4.51\n    p: 0.002\n    corrected: family-wise error over the left dorsal horn mask of C6\n    n: 40 participants\n  expected:\n  - quantity: largest t in the left dorsal horn of C6, average of both days\n    value: 4.51\n    tolerance: 0.45\n  - quantity: voxels with corrected p < 0.05, average of both days\n    value: 61\n    tolerance: 6.1\n    unit: voxels\n  criterion: Method B; each participant's two beta maps are averaged, then the group test is run in the\n    left dorsal horn mask of C6. Reproduced when at least one voxel has corrected p < 0.05 and both\n    values are within tolerance; partially reproduced when a voxel is significant and a value is\n    outside; not reproduced when no voxel is significant.\n- id: fig3-daywise-responses\n  statement: The response in the left dorsal horn of C6 was significant on each day separately, with 2\n    voxels on Day 1 (t(39) = 3.58, corrected p = 0.035) and 48 on Day 2 (t(39) = 4.50, corrected p =\n    0.0018).\n  source: Results, BOLD responses, Amplitudes, paragraph 1; Figure 3\n  quote: we also observed significant responses for each day separately (t day1 (39) = 3.58, p corr =\n    0.035, 2 suprathreshold voxels; t day2 (39) = 4.50, p corr = 0.0018, 48 suprathreshold voxels)\n  statistics:\n  - about: Day 1\n    test: one-sample t-test, voxel-wise permutation (FSL randomise)\n    statistic: t(39) = 3.58\n    p: 0.035\n    corrected: family-wise error over the left dorsal horn mask of C6\n    n: 40 participants\n  - about: Day 2\n    test: one-sample t-test, voxel-wise permutation (FSL randomise)\n    statistic: t(39) = 4.50\n    p: 0.0018\n    corrected: family-wise error over the left dorsal horn mask of C6\n    n: 40 participants\n  expected:\n  - quantity: largest t in the left dorsal horn of C6, Day 1\n    value: 3.58\n    tolerance: 0.36\n  - quantity: voxels with corrected p < 0.05, Day 1\n    value: 2\n    tolerance: 0.2\n    unit: voxels\n  - quantity: largest t in the left dorsal horn of C6, Day 2\n    value: 4.5\n    tolerance: 0.45\n  - quantity: voxels with corrected p < 0.05, Day 2\n    value: 48\n    tolerance: 4.8\n    unit: voxels\n  criterion: As fig3-average-response, with the 40 beta maps of each day. Reproduced when both days have\n    a voxel with corrected p < 0.05 and all four values are within tolerance; partially reproduced\n    when both days are significant and a value is outside, or when one day only is significant; not\n    reproduced when neither is.\n- id: fig3-no-overlap-across-days\n  statement: No voxel of the left dorsal horn of C6 was significant on both days, so the Dice\n    coefficient of the corrected group maps was 0.\n  source: Results, BOLD responses, Amplitudes, paragraph 1; Figure 3; Results, fMRI spatial consistency\n  quote: When comparing the spatial pattern of active voxels (at a threshold of p < 0.05 corrected) for\n    Day 1 and Day 2, there was no overlap\n  depends_on:\n  - fig3-daywise-responses\n  expected:\n  - quantity: voxels with corrected p < 0.05 on both days\n    value: 0\n    tolerance: 0\n    unit: voxels\n  criterion: The binary maps of corrected p < 0.05 of the two days are multiplied (Methods, Average and\n    day-wise BOLD responses). Reproduced when the product is empty while each day has a significant\n    voxel; not reproduced when any voxel overlaps. If a day has no significant voxel the overlap is\n    empty by construction and the claim cannot be decided.\n- id: fig3-day1-more-caudal\n  statement: The active voxels of Day 1 lay consistently more caudal within segment C6 than those of Day\n    2, although the same skin patch was stimulated.\n  source: Results, BOLD responses, Amplitudes, paragraph 1; Figure 3, sagittal view\n  quote: with the active voxels of Day 1 being located consistently more caudal in segment C6 compared\n    with the active voxels of Day 2\n  depends_on:\n  - fig3-daywise-responses\n  criterion: Voxels with corrected p < 0.05 in the left dorsal horn of C6 on each day, compared by PAM50 z\n    coordinate (a lower z is more caudal). \"Consistently\" is read as every Day 1 voxel lying below\n    every Day 2 voxel. Reproduced when that holds; partially reproduced when only the median z of Day\n    1 is lower; not reproduced otherwise. The paper reports no test.\n- id: fig4-segment-order\n  statement: Of the voxels active at uncorrected p < 0.001 in the across-day average, most lay in\n    segment C5 (1140), then C6 (674), C7 (604) and fewest in C8 (62).\n  source: Results, Entire spinal cord, paragraph 1; Figure 4; Supplementary Table 1, Average\n  quote: The highest number of voxels that survived thresholding was located in spinal cord segment C5,\n    followed by C6 and C7, with C8 holding the lowest number of suprathreshold voxels\n  expected:\n  - quantity: active voxels in C5\n    value: 1140\n    tolerance: 114\n    unit: voxels\n  - quantity: active voxels in C6\n    value: 674\n    tolerance: 67.4\n    unit: voxels\n  - quantity: active voxels in C7\n    value: 604\n    tolerance: 60.4\n    unit: voxels\n  - quantity: active voxels in C8\n    value: 62\n    tolerance: 6.2\n    unit: voxels\n  criterion: Method B; group test on the across-day average within the PAM50 cord mask, uncorrected voxel\n    p < 0.001 (Methods, Spatial specificity), voxels counted per segment as the sum of its four\n    quadrants. 02_CordQuadrants.py sets 0.001 and then overwrites it with 0.1; the paper's 0.001 is\n    used. Reproduced when the order C5, C6, C7, C8 holds and the counts are within tolerance;\n    partially reproduced when the order holds and a count is outside.\n- id: fig4-c6-c5-left-dorsal\n  statement: Spatial specificity was highest in C6 and next in C5. In both, the majority of active\n    voxels lay in the left dorsal quadrant (61.3% and 50.1%), fewer in the right dorsal (38.4% and\n    34.5%) and few in the ventral quadrants.\n  source: Results, Entire spinal cord, paragraph 1; Figure 4; Supplementary Table 1, Average\n  quote: In both segments, the majority of active voxels were concentrated in the left dorsal quadrant,\n    and a smaller number of active voxels were found in the right dorsal quadrant, with a relatively\n    small percentage of active voxels observed in the ventral region\n  expected:\n  - quantity: active C6 voxels in the left dorsal quadrant\n    value: 61.3\n    tolerance: 6.13\n    unit: \"%\"\n  - quantity: active C6 voxels in the right dorsal quadrant\n    value: 38.4\n    tolerance: 3.84\n    unit: \"%\"\n  - quantity: active C5 voxels in the left dorsal quadrant\n    value: 50.1\n    tolerance: 5.01\n    unit: \"%\"\n  - quantity: active C5 voxels in the right dorsal quadrant\n    value: 34.5\n    tolerance: 3.45\n    unit: \"%\"\n  criterion: Voxels as in fig4-segment-order, as percentages of the segment's active voxels. Reproduced\n    when, in both segments, the left dorsal share is the largest, the right dorsal share is second and\n    the two ventral shares together are the smallest, when the left dorsal share of C6 exceeds that of\n    C5 and of the other segments, and when the values are within tolerance. Partially reproduced when\n    the left dorsal share is the largest in both segments but another part fails.\n- id: fig4-c7-c8-elsewhere\n  statement: In C7 the active voxels lay mostly in the right ventral quadrant (45.4%) and in C8 in the\n    right dorsal quadrant (56.5%).\n  source: Results, Entire spinal cord, paragraph 1; Figure 4; Supplementary Table 1, Average\n  quote: Conversely, the above-threshold voxels in C7 were mostly located in the right ventral quadrant,\n    and in spinal segment C8 in the right dorsal part\n  expected:\n  - quantity: active C7 voxels in the right ventral quadrant\n    value: 45.4\n    tolerance: 4.54\n    unit: \"%\"\n  - quantity: active C8 voxels in the right dorsal quadrant\n    value: 56.5\n    tolerance: 5.65\n    unit: \"%\"\n  criterion: Voxels as in fig4-segment-order. \"Mostly\" is read as the largest of the four shares, as the\n    printed 45.4% is below half. Reproduced when the named quadrant has the largest share in each\n    segment and both values are within tolerance; partially reproduced when the named quadrant is the\n    largest in at least one segment.\n- id: supp-table1-daywise-c6\n  statement: On each day taken alone, the largest share of active C6 voxels (uncorrected p < 0.001) was\n    also in the left dorsal quadrant, 83.1% of 65 voxels on Day 1 and 66.3% of 332 on Day 2.\n  source: Supplementary Table 1, Day 1 and Day 2\n  inferred: The numbers are in Supplementary Table 1 only. The Results refer to the table for day-wise\n    results and no sentence states them.\n  expected:\n  - quantity: active C6 voxels, Day 1\n    value: 65\n    tolerance: 6.5\n    unit: voxels\n  - quantity: left dorsal share in C6, Day 1\n    value: 83.1\n    tolerance: 8.31\n    unit: \"%\"\n  - quantity: active C6 voxels, Day 2\n    value: 332\n    tolerance: 33.2\n    unit: voxels\n  - quantity: left dorsal share in C6, Day 2\n    value: 66.3\n    tolerance: 6.63\n    unit: \"%\"\n  criterion: As fig4-segment-order, with the group test run on each day's 40 beta maps in the cord mask.\n    Reproduced when the left dorsal quadrant has the largest share on both days and the values are\n    within tolerance; partially reproduced when it has the largest share on both days and a value is\n    outside, or on one day only.\n- id: fig5a-gray-matter-horns\n  statement: Within the gray matter horns, the left dorsal horn held the most active voxels across all\n    segments. In C6 the clear majority were in the left dorsal horn, fewer in the right dorsal horn\n    and none in the ventral horns.\n  source: Results, Gray matter, paragraph 1; Figure 5A\n  quote: Across all segments, the highest number of active voxels was located in the left dorsal horn, but\n    a substantial number of active voxels was also present in the other horns. Conversely, for our\n    target segment C6, the clear majority of voxels is located in the ipsilateral dorsal horn, with a\n    fewer voxels in the contralateral dorsal horn and no active voxels in the ventral horns\n  criterion: The cord-mask map of fig4-segment-order, uncorrected p < 0.001, counted in the four horn\n    masks (Methods, Spatial specificity; 01_GMhorns.py). Reproduced when the left dorsal horn has the\n    highest count summed over C5 to C8, and in C6 it holds more than half of the horn voxels, the\n    right dorsal horn holds fewer but some, and both ventral horns hold none. Partially reproduced\n    when the left dorsal horn leads over all segments and in C6 but another part fails.\n- id: fig5b-draining-veins\n  statement: In a C6 mask that includes the venous plexus, the strongest responses lay at the dorsal\n    surface of the cord, where the dorsal draining veins run, on both sides, with no responses in the\n    venous plexus on the anterior surface.\n  source: Results, Surrounding tissue, paragraph 1; Figure 5B\n  quote: there is almost no ventral horn activation and thus also no BOLD responses in the venous plexus on\n    the anterior surface of the cord ... the strongest BOLD responses are actually observed at the\n    dorsal surface of the cord in the region of the veins draining the dorsal cord\n  criterion: Method B; group test on the across-day average in the dilated cord mask, uncorrected\n    p < 0.001, within C6. The paper shows this in six slices and fixes no measure. \"Strongest\" is read\n    as the voxel with the largest group t in the dilated C6 mask. \"At the dorsal surface\" has two\n    readings, (a) in a dorsal quadrant and outside the undilated PAM50 cord mask; (b) in a dorsal\n    quadrant and outside the cord mask or in its outermost layer of voxels. Reproduced when, under one\n    reading, the strongest voxel is at the dorsal surface, active voxels occur there on the left and\n    on the right, and no active voxel lies outside the cord mask in a ventral quadrant. Partially\n    reproduced when only the position of the strongest voxel holds.\n- id: fig6a-heart-rate-increase\n  statement: Heart rate rose slightly from Day 1 to Day 2 (t(39) = -2.15, p = 0.04).\n  source: Results, Physiological state and data quality across days, paragraph 1; Figure 6A\n  quote: While heart rate showed a slight increase from Day 1 to Day 2 (t(39) = -2.15, p = 0.04)\n  statistics:\n  - about: heart rate, Day 1 against Day 2\n    test: paired t-test\n    statistic: t(39) = -2.15\n    p: 0.04\n    n: 40 participants\n  expected:\n  - quantity: t of Day 1 minus Day 2 heart rate\n    value: -2.15\n    tolerance: 0.215\n  criterion: Heart rate in beats per minute over the Reliability Run (Methods, Contextual differences),\n    computed as the mean of 60000 over each RR interval in ms, with a paired two-sided t-test of Day 1\n    against Day 2 (1_HBandHRVQuality.py). Reproduced when Day 2 is higher with p < 0.05 and t is\n    within tolerance; partially reproduced when p < 0.05 with Day 2 higher and t is outside.\n- id: fig6bc-hrv-scf-no-difference\n  statement: Heart rate variability (t(39) = 1.23, p = 0.22) and spontaneous fluctuations in\n    electrodermal activity (t(37) = 0.04, p = 0.97) did not differ between days.\n  source: Results, Physiological state and data quality across days, paragraph 1; Figure 6B and 6C\n  quote: neither heart rate variability (t(39) = 1.23, p = 0.22) nor spontaneous fluctuations in\n    electrodermal activity (t(37) = 0.04, p = 0.97) showed significant differences across days\n  statistics:\n  - about: heart rate variability (RMSSD), Day 1 against Day 2\n    test: paired t-test\n    statistic: t(39) = 1.23\n    p: 0.22\n    n: 40 participants\n  - about: spontaneous electrodermal fluctuations, Day 1 against Day 2\n    test: paired t-test\n    statistic: t(37) = 0.04\n    p: 0.97\n    n: 38 participants\n  criterion: A claim of absence, judged on the paper's paired two-sided t-tests at 0.05. Heart rate\n    variability is the RMSSD of the Reliability Run in ms (Methods, Contextual differences), over all\n    successive intervals, as the code drops none. Spontaneous fluctuations are the area under the\n    curve of the residual skin conductance after a PsPM GLM with the stimulus onsets, over the whole\n    run, with PsPM's filters off (Methods; m2_SFPrepareQuality.m, PsPM 6.1). Reproduced when neither\n    test has p < 0.05; partially reproduced when one does.\n- id: fig6d-motion-no-difference\n  statement: Motion in the fMRI data did not differ between days (t(39) = 1.1, p = 0.28).\n  source: Results, Physiological state and data quality across days, paragraph 1; Figure 6D\n  quote: Neither motion effects (t(39) = 1.1, p = 0.28) nor tSNR (F(1,38) = 0.3, p = 0.59) showed\n    significant differences across days\n  statistics:\n  - about: motion, Day 1 against Day 2\n    test: paired t-test\n    statistic: t(39) = 1.1\n    p: 0.28\n    n: 40 participants\n  criterion: A claim of absence. Motion is the root mean square intensity difference of each volume to a\n    reference volume (refRMS) of the motion-corrected Reliability Run, within the motion correction\n    mask, averaged over volumes per participant and day (Methods, Contextual differences;\n    02_MotionOutliers.sh with the code's edited fsl_motion_outliers; 4_MotionQuality.py). Reproduced\n    when a paired two-sided t-test between days has p of 0.05 or more.\n- id: fig6e-tsnr-no-difference\n  statement: Temporal signal-to-noise ratio in the cord did not differ between days (F(1,38) = 0.3, p =\n    0.59), and this held across all slices.\n  source: Results, Physiological state and data quality across days, paragraph 1; Figure 6E\n  quote: nor tSNR (F(1,38) = 0.3, p = 0.59) showed significant differences across days; for tSNR this\n    pattern held across all slices\n  statistics:\n  - about: tSNR, Day 1 against Day 2\n    test: F test, not named further\n    statistic: F(1,38) = 0.3\n    p: 0.59\n  criterion: A claim of absence. tSNR is the temporal mean over SD of the denoised, motion-corrected\n    Reliability Run, averaged within the EPI cord segmentation per slice, participant and day\n    (Methods, Contextual differences; Figure 6E legend; 6_TSNRQuality.py). The test is open. The paper\n    prints an F with 1 and 38 degrees of freedom and does not name it, and the code holds another test.\n    The printed F is read as the main effect of day in a repeated measures ANOVA with factors day and\n    slice over participants, and the claim is judged on it. Reproduced when that effect has p of 0.05\n    or more. With 40 participants the error degrees of freedom are 39, so the printed 38 is reported\n    as a difference. Shown as a variant is the code's paired t-test between days over the 16 slice means.\n    Day differences per slice are reported.\n- id: mppca-raises-tsnr\n  statement: Denoising with MP-PCA raised spinal cord tSNR by 63.6% (from 11.69 to 19.12) with only a\n    marginal rise in spatial smoothness of 5.7% (from 1.23 to 1.30).\n  source: Methods, Correction for thermal noise, paragraph 1\n  quote: The application of MP-PCA resulted in a substantial spinal cord tSNR increase (63.6%; from 11.69\n    before MP-PCA to 19.12 after MP-PCA), but only a marginal increase in spatial smoothness in the\n    spinal cord (5.7%; from 1.23 before MP-PCA to 1.30 after MP-PCA\n  expected:\n  - quantity: cord tSNR before MP-PCA\n    value: 11.69\n    tolerance: 1.17\n  - quantity: cord tSNR after MP-PCA\n    value: 19.12\n    tolerance: 1.91\n  - quantity: spatial smoothness in the cord before MP-PCA (3dFWHMx)\n    value: 1.23\n    tolerance: 0.123\n  - quantity: spatial smoothness in the cord after MP-PCA (3dFWHMx)\n    value: 1.3\n    tolerance: 0.13\n  criterion: MP-PCA as in thermalNoiseRemoval.m (non-local patches, exponent 3) on the unprocessed\n    Reliability Runs; tSNR is the temporal mean over SD, and smoothness is from AFNI's 3dFWHMx, both in\n    the spinal cord, averaged over participants and days. Open, with the readings the text allows.\n    The tSNR series are (a) the unprocessed and the denoised data, as thermalNoiseRemoval.m computes\n    them, or (b) both after motion correction. The 3dFWHMx value is (a) its classic FWHM or (b) its ACF\n    estimate. Reproduced when, under one combination, all four values are within tolerance. Partially\n    reproduced when the tSNR gain is larger than the smoothness gain in percent, but a value is\n    outside.\n- id: table1-icc-ratings-scr-hpr\n  statement: Ratings (ICC 0.72), skin conductance responses (0.77) and heart period responses (0.77) had\n    good-to-excellent test-retest reliability across days.\n  source: Results, Behavioral and peripheral physiological test-retest reliability, paragraph 1; Figure\n    7; Table 1\n  quote: Subjective ratings (ICC = 0.72), skin conductance (ICC SCR = 0.77), and heart period (ICC HPR =\n    0.77) exhibited good-to-excellent test–retest reliability\n  statistics:\n  - about: ratings\n    test: ICC(3,1)\n    statistic: ICC = 0.72\n    ci:\n      level: 0.95\n      low: 0.53\n      high: 0.85\n    n: 38 participants\n  - about: SCR\n    test: ICC(3,1)\n    statistic: ICC = 0.77\n    ci:\n      level: 0.95\n      low: 0.61\n      high: 0.88\n    n: 38 participants\n  - about: HPR\n    test: ICC(3,1)\n    statistic: ICC = 0.77\n    ci:\n      level: 0.95\n      low: 0.55\n      high: 0.85\n    n: 40 participants\n  expected:\n  - quantity: ICC(3,1) of ratings\n    value: 0.72\n    tolerance: 0.13\n  - quantity: ICC(3,1) of SCR\n    value: 0.77\n    tolerance: 0.11\n  - quantity: ICC(3,1) of HPR\n    value: 0.77\n    tolerance: 0.08\n  criterion: ICC(3,1) across days of the single rating and of the Method P values. Reproduced when all\n    three are 0.6 or more (good or excellent) and within tolerance; partially reproduced when at least\n    two are 0.6 or more.\n- id: table1-icc-pdr-poor\n  statement: Pupil dilation responses had poor test-retest reliability across days (ICC 0.34).\n  source: Results, Behavioral and peripheral physiological test-retest reliability, paragraph 1; Figure\n    7; Table 1\n  quote: whereas pupil dilation (ICC PDR = 0.34) showed poor test–retest reliability\n  statistics:\n  - test: ICC(3,1)\n    statistic: ICC = 0.34\n    ci:\n      level: 0.95\n      low: 0\n      high: 0.6\n    n: 34 participants\n  expected:\n  - quantity: ICC(3,1) of PDR\n    value: 0.34\n    tolerance: 0.26\n  criterion: ICC(3,1) across days of the Method P value for PDR (maximum from 0 to 4 s). Reproduced when it\n    is below 0.4 and within tolerance; partially reproduced when it is within tolerance but 0.4 or\n    more. The code's window of 0 to 8 s is shown as a variant.\n- id: table1-icc-dorsal-horn-poor\n  statement: In the target region, the left dorsal horn of C6, BOLD response amplitudes had poor\n    reliability across days for the peak, the top 10% and the average, both as beta estimates (0.20,\n    0.20, 0.03) and as z-scores (0.24, 0.17, 0.10).\n  source: Results, fMRI test-retest reliability, paragraph 1; Figure 7; Table 1\n  quote: all investigated metrics (β-estimates of (i) peak voxel, (ii) top 10% of voxels, and (iii)\n    average across all voxels) showed poor reliability (all ICC < 0.4) in our target region, that is,\n    the left dorsal horn. This pattern did not change when we also took into account noise at the\n    individual level, by repeating these analyses on z-values instead of β-estimates\n  statistics:\n  - about: beta, peak\n    test: ICC(3,1)\n    statistic: ICC = 0.20\n    ci:\n      level: 0.95\n      low: -0.12\n      high: 0.48\n    n: 40 participants\n  - about: beta, top 10%\n    test: ICC(3,1)\n    statistic: ICC = 0.20\n    ci:\n      level: 0.95\n      low: -0.11\n      high: 0.48\n    n: 40 participants\n  - about: beta, average\n    test: ICC(3,1)\n    statistic: ICC = 0.03\n    ci:\n      level: 0.95\n      low: -0.28\n      high: 0.33\n    n: 40 participants\n  - about: z-score, peak\n    test: ICC(3,1)\n    statistic: ICC = 0.24\n    ci:\n      level: 0.95\n      low: -0.08\n      high: 0.51\n    n: 40 participants\n  - about: z-score, top 10%\n    test: ICC(3,1)\n    statistic: ICC = 0.17\n    ci:\n      level: 0.95\n      low: -0.14\n      high: 0.46\n    n: 40 participants\n  - about: z-score, average\n    test: ICC(3,1)\n    statistic: ICC = 0.10\n    ci:\n      level: 0.95\n      low: -0.22\n      high: 0.39\n    n: 40 participants\n  expected:\n  - quantity: ICC(3,1), beta, peak\n    value: 0.2\n    tolerance: 0.28\n  - quantity: ICC(3,1), beta, top 10%\n    value: 0.2\n    tolerance: 0.28\n  - quantity: ICC(3,1), beta, average\n    value: 0.03\n    tolerance: 0.3\n  - quantity: ICC(3,1), z-score, peak\n    value: 0.24\n    tolerance: 0.27\n  - quantity: ICC(3,1), z-score, top 10%\n    value: 0.17\n    tolerance: 0.29\n  - quantity: ICC(3,1), z-score, average\n    value: 0.1\n    tolerance: 0.29\n  criterion: Method B maps in PAM50 space, left dorsal horn mask of C6, ICC(3,1) across days of the three\n    measures. Reproduced when all six are below 0.4 and within tolerance; partially reproduced when the\n    top 10% of both maps, the measure the paper plots, is below 0.4 but another part fails.\n- id: table1-icc-dilated-dorsal-fair\n  statement: With the draining vein territory included (dilated left dorsal quadrant of C6), reliability\n    of the beta estimates was poor to fair (peak 0.53, top 10% 0.59, average 0.23), higher than in the\n    left dorsal horn.\n  source: Results, fMRI test-retest reliability, paragraph 1; Figure 7; Table 1\n  quote: when assessing a larger region (including draining vein territory), reliability was in the poor\n    to fair range (ICC between 0.23 and 0.59)\n  statistics:\n  - about: peak\n    test: ICC(3,1)\n    statistic: ICC = 0.53\n    ci:\n      level: 0.95\n      low: 0.26\n      high: 0.72\n    n: 40 participants\n  - about: top 10%\n    test: ICC(3,1)\n    statistic: ICC = 0.59\n    ci:\n      level: 0.95\n      low: 0.35\n      high: 0.76\n    n: 40 participants\n  - about: average\n    test: ICC(3,1)\n    statistic: ICC = 0.23\n    ci:\n      level: 0.95\n      low: -0.08\n      high: 0.51\n    n: 40 participants\n  expected:\n  - quantity: ICC(3,1), beta, peak\n    value: 0.53\n    tolerance: 0.19\n  - quantity: ICC(3,1), beta, top 10%\n    value: 0.59\n    tolerance: 0.17\n  - quantity: ICC(3,1), beta, average\n    value: 0.23\n    tolerance: 0.28\n  criterion: As table1-icc-dorsal-horn-poor, in the dilated left dorsal quadrant of C6. Reproduced when the\n    top 10% ICC is 0.4 or more, each of the three exceeds its value in the left dorsal horn, and all are\n    within tolerance; partially reproduced when the top 10% ICC exceeds that of the left dorsal horn\n    but another part fails. The paper compares the regions by their ICCs, without a test.\n- id: table1-icc-ventral-horn-poor\n  statement: In the gray matter control region, the right ventral horn of C6, reliability of the beta\n    estimates was poor for all measures (0.18, 0.17, 0.17).\n  source: Results, fMRI test-retest reliability, paragraph 1; Figure 7; Table 1\n  quote: For the control areas, reliability in the gray matter region was consistently in the poor range\n    (all ICC < 0.4)\n  statistics:\n  - about: peak\n    test: ICC(3,1)\n    statistic: ICC = 0.18\n    ci:\n      level: 0.95\n      low: -0.13\n      high: 0.46\n    n: 40 participants\n  - about: top 10%\n    test: ICC(3,1)\n    statistic: ICC = 0.17\n    ci:\n      level: 0.95\n      low: -0.14\n      high: 0.46\n    n: 40 participants\n  - about: average\n    test: ICC(3,1)\n    statistic: ICC = 0.17\n    ci:\n      level: 0.95\n      low: -0.15\n      high: 0.45\n    n: 40 participants\n  expected:\n  - quantity: ICC(3,1), beta, peak\n    value: 0.18\n    tolerance: 0.28\n  - quantity: ICC(3,1), beta, top 10%\n    value: 0.17\n    tolerance: 0.29\n  - quantity: ICC(3,1), beta, average\n    value: 0.17\n    tolerance: 0.28\n  criterion: As table1-icc-dorsal-horn-poor, in the right ventral horn of C6, beta estimates. Reproduced\n    when all three are below 0.4 and within tolerance; partially reproduced when the top 10% is below\n    0.4 but another part fails.\n- id: table1-icc-dilated-ventral\n  statement: In the dilated control region (dilated right ventral quadrant of C6), ICCs of the beta\n    estimates were between 0.41 and 0.53, higher than in the right ventral horn.\n  source: Results, fMRI test-retest reliability, paragraph 1; Figure 7; Table 1\n  quote: in the poor to fair range (ICC between 0.41 and 0.53) in the dilated control region (as shown in\n    Fig. 7 )\n  statistics:\n  - about: peak\n    test: ICC(3,1)\n    statistic: ICC = 0.53\n    ci:\n      level: 0.95\n      low: 0.02\n      high: 0.58\n    n: 40 participants\n  - about: top 10%\n    test: ICC(3,1)\n    statistic: ICC = 0.45\n    ci:\n      level: 0.95\n      low: 0.14\n      high: 0.46\n    n: 40 participants\n  - about: average\n    test: ICC(3,1)\n    statistic: ICC = 0.41\n    ci:\n      level: 0.95\n      low: 0.12\n      high: 0.64\n    n: 40 participants\n  expected:\n  - quantity: ICC(3,1), beta, peak\n    value: 0.53\n    tolerance: 0.28\n  - quantity: ICC(3,1), beta, top 10%\n    value: 0.45\n    tolerance: 0.16\n  - quantity: ICC(3,1), beta, average\n    value: 0.41\n    tolerance: 0.23\n  criterion: As table1-icc-dorsal-horn-poor, in the dilated right ventral quadrant of C6, beta estimates.\n    The sentence says \"poor to fair\", while all three printed values are in the fair band, so the band\n    is not used. Reproduced when all three exceed their values in the right ventral horn and are within\n    tolerance; partially reproduced when the top 10% exceeds its value in the right ventral horn but\n    another part fails. The printed intervals of the peak and the top 10% are lopsided and may be\n    misprints, so their tolerance is half the width of the interval.\n- id: dice-group-level\n  statement: The group maps of the two days overlapped little in the left dorsal horn of C6 even at\n    liberal thresholds, with a Dice coefficient of 0.009 at uncorrected p < 0.01 and 0.26 at\n    uncorrected p < 0.05.\n  source: Results, fMRI spatial consistency, paragraph 1\n  quote: Using a more liberal thresholding increased the DC slightly (uncorrected p < 0.01 ... DC = 0.009,\n    uncorrected p < 0.05 ... DC = 0.26)\n  expected:\n  - quantity: Dice coefficient at uncorrected p < 0.01\n    value: 0.009\n    tolerance: 0.0009\n  - quantity: Dice coefficient at uncorrected p < 0.05\n    value: 0.26\n    tolerance: 0.026\n  criterion: Dice as twice the overlap over the sum of active voxels (Methods, BOLD responses), on the\n    uncorrected voxel p-maps of each day's group test in the left dorsal horn of C6 (03_DiceCoeff.py).\n    The Methods print the second threshold as 0.5; the Results and the code have 0.05, which is used.\n    Reproduced when both values are within tolerance. Partially reproduced when a value is outside but\n    the coefficient at 0.01 is below that at 0.05 and both are below 0.5.\n- id: dice-individual-level\n  statement: In single participants (z maps at uncorrected p < 0.05), 35 had active voxels in the left\n    dorsal horn of C6 but these overlapped across days in only 5. The mean Dice coefficient was 0.05\n    over the 35 and 0.33 over the 5 (range 0.02 to 0.65).\n  source: Results, fMRI spatial consistency, paragraph 1\n  quote: z-maps of 35 participants held suprathreshold voxels in the left dorsal horn (C6), but in only 5\n    participants these overlapped across days (mean DC across all 35 participants with suprathreshold\n    voxels in ROI on both days ... 0.05, mean DC of 5 participants with overlap ... 0.33, range\n    0.02–0.65)\n  expected:\n  - quantity: participants with active voxels\n    value: 35\n    tolerance: 3.5\n    unit: participants\n  - quantity: participants with overlap across days\n    value: 5\n    tolerance: 0.5\n    unit: participants\n  - quantity: mean Dice over participants with active voxels\n    value: 0.05\n    tolerance: 0.005\n  - quantity: mean Dice over participants with overlap\n    value: 0.33\n    tolerance: 0.033\n  criterion: Normalized z maps in the left dorsal horn of C6, active when z is above 1.96 or below -1.96\n    (Methods, BOLD responses; 03_DiceCoeff.py), Dice per participant. Who belongs to the 35 can be read\n    as (a) participants with an active voxel on both days, as the Results say in brackets, or (b) on at\n    least one day, as the code counts them, with a Dice of 0 when one day is empty. Reproduced when,\n    under one reading, all four values are within tolerance. Partially reproduced when fewer than half\n    of the participants with active voxels overlap but a value is outside. The range is reported.\n- id: combined-runs-stronger-response\n  statement: With four runs per day, the group response in the left dorsal horn of C6 was stronger than\n    with one, for the average across days (t(39) = 6.64, 331 voxels), for Day 1 (t(39) = 4.77, 94\n    voxels) and for Day 2 (t(39) = 5.55, 285 voxels).\n  source: Results, Increased number of runs, paragraph 1; Supplementary Figure 2\n  quote: this led to a clear enhancement in the strength of the group-level BOLD response, not only in the\n    average across days (t(39) = 6.64, p corr < 0.001, 331 suprathreshold voxels), but also for Day 1\n    (t(39) = 4.77, p corr = 0.002, 94 suprathreshold voxels) and for Day 2 separately (t(39) = 5.55, p\n    corr < 0.001, 285 suprathreshold voxels\n  statistics:\n  - about: average across days\n    test: one-sample t-test, voxel-wise permutation (FSL randomise)\n    statistic: t(39) = 6.64\n    p: 0.001\n    p_relation: \"<\"\n    corrected: family-wise error over the left dorsal horn mask of C6\n    n: 40 participants\n  - about: Day 1\n    test: one-sample t-test, voxel-wise permutation (FSL randomise)\n    statistic: t(39) = 4.77\n    p: 0.002\n    corrected: family-wise error over the left dorsal horn mask of C6\n    n: 40 participants\n  - about: Day 2\n    test: one-sample t-test, voxel-wise permutation (FSL randomise)\n    statistic: t(39) = 5.55\n    p: 0.001\n    p_relation: \"<\"\n    corrected: family-wise error over the left dorsal horn mask of C6\n    n: 40 participants\n  depends_on:\n  - fig3-average-response\n  - fig3-daywise-responses\n  expected:\n  - quantity: largest t, average of both days\n    value: 6.64\n    tolerance: 0.66\n  - quantity: voxels with corrected p < 0.05, average of both days\n    value: 331\n    tolerance: 33.1\n    unit: voxels\n  - quantity: largest t, Day 1\n    value: 4.77\n    tolerance: 0.48\n  - quantity: voxels with corrected p < 0.05, Day 1\n    value: 94\n    tolerance: 9.4\n    unit: voxels\n  - quantity: largest t, Day 2\n    value: 5.55\n    tolerance: 0.56\n  - quantity: voxels with corrected p < 0.05, Day 2\n    value: 285\n    tolerance: 28.5\n    unit: voxels\n  criterion: Combined Runs (Methods, Increasing the number of runs). The four TR 1800 ms runs of a day are\n    denoised singly, concatenated and motion corrected together; one GLM per run; registration from the\n    mean of all; beta maps averaged over the runs of a day, then as fig3-average-response. Reproduced\n    when all three maps have a voxel with corrected p < 0.05, each has a larger peak t and more such\n    voxels than the same map of the Reliability Run, and the six values are within tolerance. Partially\n    reproduced when the average across days is stronger in both respects but another part fails.\n- id: combined-runs-overlap\n  statement: With four runs per day, the corrected group maps of the two days overlapped in the left\n    dorsal horn of C6 (94 voxels), and the Dice coefficient rose to 0.80.\n  source: Results, Increased number of runs, paragraph 1; Supplementary Figure 2\n  quote: we now observed an overlap of activation across both days (94 suprathreshold voxels at p < 0.05\n    corrected), leading to an improved Dice coefficient (DC = 0.80 for group-level p-maps at p corr <\n    0.05), meaning that spatial consistency improved substantially\n  depends_on:\n  - combined-runs-stronger-response\n  expected:\n  - quantity: voxels with corrected p < 0.05 on both days\n    value: 94\n    tolerance: 9.4\n    unit: voxels\n  - quantity: Dice coefficient of the two days\n    value: 0.8\n    tolerance: 0.08\n  criterion: Day maps of combined-runs-stronger-response, left dorsal horn of C6. The printed voxel counts\n    (94 on Day 1, 285 on Day 2, 94 shared) give a Dice of 0.50 at corrected p < 0.05, not 0.80, and the\n    combined 03_DiceCoeffCombined.py computes Dice on uncorrected p-maps only. So the map behind the\n    0.80 is open. The readings are (a) corrected p < 0.05, as printed; (b) uncorrected p < 0.05; (c)\n    uncorrected p < 0.01; the last two are the liberal thresholds of the Results. Reproduced when the\n    overlap is within tolerance and the Dice is within tolerance under one reading. Partially\n    reproduced when the days overlap at corrected p < 0.05, where the Reliability Run shows none, but a\n    value is outside. The Dice under every reading is shown for both analyses.\n- id: combined-runs-no-icc-gain\n  statement: Using four runs per day did not improve the reliability of ratings or peripheral responses,\n    or of the BOLD amplitude in the left dorsal horn of C6, which stayed poor.\n  source: Results, Increased number of runs, paragraph 1; Supplementary Figure 3; Supplementary Table 2,\n    Combined runs average\n  quote: Contrary to our expectations, increasing the number of trials did not lead to improvements in the\n    reliability of the non-BOLD data or the BOLD response amplitude in the target region\n  statistics:\n  - about: ratings\n    test: ICC(3,1)\n    statistic: ICC = 0.71\n    ci:\n      level: 0.95\n      low: 0.51\n      high: 0.83\n  - about: SCR\n    test: ICC(3,1)\n    statistic: ICC = 0.61\n    ci:\n      level: 0.95\n      low: 0.36\n      high: 0.78\n  - about: PDR\n    test: ICC(3,1)\n    statistic: ICC = 0.19\n    ci:\n      level: 0.95\n      low: -0.16\n      high: 0.81\n  - about: HPR\n    test: ICC(3,1)\n    statistic: ICC = 0.73\n    ci:\n      level: 0.95\n      low: 0.54\n      high: 0.85\n  - about: left dorsal horn, beta, peak\n    test: ICC(3,1)\n    statistic: ICC = 0.20\n    ci:\n      level: 0.95\n      low: -0.12\n      high: 0.48\n  - about: left dorsal horn, beta, top 10%\n    test: ICC(3,1)\n    statistic: ICC = 0.09\n    ci:\n      level: 0.95\n      low: -0.22\n      high: 0.39\n  - about: left dorsal horn, beta, average\n    test: ICC(3,1)\n    statistic: ICC = -0.08\n    ci:\n      level: 0.95\n      low: -0.38\n      high: 0.23\n  - about: left dorsal horn, z-score, peak\n    test: ICC(3,1)\n    statistic: ICC = 0.07\n    ci:\n      level: 0.95\n      low: -0.24\n      high: 0.37\n  - about: left dorsal horn, z-score, top 10%\n    test: ICC(3,1)\n    statistic: ICC = -0.01\n    ci:\n      level: 0.95\n      low: -0.31\n      high: 0.3\n  - about: left dorsal horn, z-score, average\n    test: ICC(3,1)\n    statistic: ICC = 0.03\n    ci:\n      level: 0.95\n      low: -0.28\n      high: 0.34\n  depends_on:\n  - table1-icc-ratings-scr-hpr\n  - table1-icc-pdr-poor\n  - table1-icc-dorsal-horn-poor\n  expected:\n  - quantity: ICC(3,1) of ratings\n    value: 0.71\n    tolerance: 0.12\n  - quantity: ICC(3,1) of SCR\n    value: 0.61\n    tolerance: 0.17\n  - quantity: ICC(3,1) of PDR\n    value: 0.19\n    tolerance: 0.35\n  - quantity: ICC(3,1) of HPR\n    value: 0.73\n    tolerance: 0.12\n  - quantity: ICC(3,1), beta, peak\n    value: 0.2\n    tolerance: 0.28\n  - quantity: ICC(3,1), beta, top 10%\n    value: 0.09\n    tolerance: 0.3\n  - quantity: ICC(3,1), beta, average\n    value: -0.08\n    tolerance: 0.3\n  - quantity: ICC(3,1), z-score, peak\n    value: 0.07\n    tolerance: 0.3\n  - quantity: ICC(3,1), z-score, top 10%\n    value: -0.01\n    tolerance: 0.3\n  - quantity: ICC(3,1), z-score, average\n    value: 0.03\n    tolerance: 0.31\n  criterion: Ratings and trial responses of the four runs of a day are averaged (Methods, Increasing the\n    number of runs), BOLD maps are as in combined-runs-stronger-response, with z maps averaged over runs\n    (03_GroupLevelCombined.sh), and ICC(3,1) is taken across days. The paper compares ICCs without a\n    test, so improvement is judged on the Cicchetti bands it uses. Reproduced when no measure is in a\n    higher band than in the Reliability Run, the six BOLD values are below 0.4, and all values are\n    within tolerance. Partially reproduced when the top 10% of the beta estimates stays below 0.4 but\n    another part fails. Variant from the code for HPR, which takes the maximum where the Methods have\n    the minimum, over all four trials of a day that share a trial number. Differences in ICC from the\n    Reliability Run are reported.\n- id: contralateral-regressor-no-icc-gain\n  statement: Adding the right dorsal horn time course to the GLM, to remove spontaneous fluctuations, did\n    not increase the reliability of the BOLD amplitude in the left dorsal horn of C6.\n  source: Results, Accounting for spontaneous activity, paragraph 1; Supplementary Figure 3;\n    Supplementary Table 2, DHR regressor\n  quote: When accounting for spontaneous fluctuations of BOLD activity in the left dorsal horn by adding\n    the time course of the right dorsal horn as a slice-wise regressor to the GLM, we did not observe an\n    increase in test–retest reliability\n  statistics:\n  - about: beta, peak\n    test: ICC(3,1)\n    statistic: ICC = 0.11\n    ci:\n      level: 0.95\n      low: -0.21\n      high: 0.4\n  - about: beta, top 10%\n    test: ICC(3,1)\n    statistic: ICC = 0.08\n    ci:\n      level: 0.95\n      low: -0.25\n      high: 0.37\n  - about: beta, average\n    test: ICC(3,1)\n    statistic: ICC = -0.07\n    ci:\n      level: 0.95\n      low: -0.37\n      high: 0.24\n  - about: z-score, peak\n    test: ICC(3,1)\n    statistic: ICC = 0.11\n    ci:\n      level: 0.95\n      low: -0.2\n      high: 0.41\n  - about: z-score, top 10%\n    test: ICC(3,1)\n    statistic: ICC = 0.06\n    ci:\n      level: 0.95\n      low: -0.25\n      high: 0.36\n  - about: z-score, average\n    test: ICC(3,1)\n    statistic: ICC = 0.025\n    ci:\n      level: 0.95\n      low: -0.29\n      high: 0.33\n  depends_on:\n  - table1-icc-dorsal-horn-poor\n  expected:\n  - quantity: ICC(3,1), beta, peak\n    value: 0.11\n    tolerance: 0.29\n  - quantity: ICC(3,1), beta, top 10%\n    value: 0.08\n    tolerance: 0.29\n  - quantity: ICC(3,1), beta, average\n    value: -0.07\n    tolerance: 0.3\n  - quantity: ICC(3,1), z-score, peak\n    value: 0.11\n    tolerance: 0.3\n  - quantity: ICC(3,1), z-score, top 10%\n    value: 0.06\n    tolerance: 0.3\n  - quantity: ICC(3,1), z-score, average\n    value: 0.025\n    tolerance: 0.305\n  criterion: Method B with one more slice-wise regressor, the mean over the right dorsal horn voxels of each\n    slice of the motion-corrected series (Methods, Accounting for spontaneous activations), from the\n    PAM50 right dorsal horn mask of all levels warped to native space with nearest neighbour\n    interpolation (1_ExtractDHR.sh, 2_RegressorDHR.py). The paper compares ICCs without a test.\n    Reproduced when no measure is in a higher Cicchetti band than without the regressor and all values\n    are within tolerance; partially reproduced when the top 10% of the beta estimates stays in the same\n    or a lower band but another part fails. Differences in ICC are reported.\n- id: within-run-odd-even-good\n  statement: Within a run, reliability between odd and even trials in the left dorsal horn of C6 was good\n    for the top 10% of beta estimates (ICC 0.69) and fair for the average (0.52).\n  source: Results, Within-run reliability, paragraph 1; Supplementary Figure 3; Supplementary Table 2,\n    Odd-even\n  quote: Between odd and even trials, reliability in the target region (left dorsal horn, C6) reached the\n    level “good” (ICC = 0.69; Supplementary Fig. 3 ; Supplementary Table 2 ) for the top 10%\n    β-estimates, and still “fair” for the ROI average (ICC = 0.52)\n  statistics:\n  - about: peak\n    test: ICC(3,1), averaged over days\n    statistic: ICC = 0.63\n    ci:\n      level: 0.95\n      low: 0.41\n      high: 0.79\n  - about: top 10%\n    test: ICC(3,1), averaged over days\n    statistic: ICC = 0.69\n    ci:\n      level: 0.95\n      low: 0.49\n      high: 0.83\n  - about: average\n    test: ICC(3,1), averaged over days\n    statistic: ICC = 0.52\n    ci:\n      level: 0.95\n      low: 0.27\n      high: 0.71\n  expected:\n  - quantity: odd-even ICC, beta, peak\n    value: 0.63\n    tolerance: 0.16\n  - quantity: odd-even ICC, beta, top 10%\n    value: 0.69\n    tolerance: 0.14\n  - quantity: odd-even ICC, beta, average\n    value: 0.52\n    tolerance: 0.19\n  criterion: Method B on the Reliability Run with two heat regressors, odd and even trials, each with its\n    temporal derivative, in one GLM (Methods, Within-run reliability; 01_FeatWithinRun.sh,\n    design_withinRun.fsf). ICC(3,1) between the two beta maps' measures for each day, then the mean of\n    the two days. Reproduced when the top 10% is 0.6 or more, the average is 0.4 or more, and all three\n    are within tolerance; partially reproduced when the top 10% is 0.4 or more but another part fails.\n- id: within-run-early-late-poor\n  statement: Within a run, reliability between the first and second half of the trials in the left dorsal\n    horn of C6 was poor (ICC 0.36 for the top 10% of beta estimates).\n  source: Results, Within-run reliability, paragraph 1; Supplementary Figure 3; Supplementary Table 2,\n    Early-late\n  quote: whereas comparing the first half of trials with the second resulted in poor reliability (ICC =\n    0.36, top 10% β)\n  statistics:\n  - about: peak\n    test: ICC(3,1), averaged over days\n    statistic: ICC = 0.31\n    ci:\n      level: 0.95\n      low: 0.02\n      high: 0.56\n  - about: top 10%\n    test: ICC(3,1), averaged over days\n    statistic: ICC = 0.36\n    ci:\n      level: 0.95\n      low: 0.07\n      high: 0.59\n  - about: average\n    test: ICC(3,1), averaged over days\n    statistic: ICC = -0.003\n    ci:\n      level: 0.95\n      low: -0.31\n      high: 0.31\n  expected:\n  - quantity: early-late ICC, beta, peak\n    value: 0.31\n    tolerance: 0.25\n  - quantity: early-late ICC, beta, top 10%\n    value: 0.36\n    tolerance: 0.23\n  - quantity: early-late ICC, beta, average\n    value: -0.003\n    tolerance: 0.307\n  criterion: As within-run-odd-even-good, with trials 1 to 10 and 11 to 20 as the two regressors. Reproduced\n    when all three are below 0.4 and within tolerance; partially reproduced when the top 10% is below\n    0.4 but another part fails. Whether the top 10% is lower than between odd and even trials is\n    reported.\n- id: within-run-physiology\n  statement: Within a run, reliability of the peripheral responses was excellent between odd and even\n    trials (SCR 0.81, PDR 0.82, HPR 0.86) and lower, but fair to excellent, between the first and second\n    half (0.56, 0.61, 0.79).\n  source: Results, Within-run reliability, paragraph 1; Supplementary Table 2, Within-run reliability\n  quote: Odd-even reliability was excellent for all three peripheral measures ( Supplementary Fig. 3 ;\n    Supplementary Table 2 ), and slightly lower, but still fair to excellent, for the first versus second\n    half of trials\n  statistics:\n  - about: odd-even, SCR\n    test: ICC(3,1), averaged over days\n    statistic: ICC = 0.81\n    ci:\n      level: 0.95\n      low: 0.67\n      high: 0.9\n    n: 38 participants\n  - about: odd-even, PDR\n    test: ICC(3,1), averaged over days\n    statistic: ICC = 0.82\n    ci:\n      level: 0.95\n      low: 0.66\n      high: 0.9\n    n: 34 participants\n  - about: odd-even, HPR\n    test: ICC(3,1), averaged over days\n    statistic: ICC = 0.86\n    ci:\n      level: 0.95\n      low: 0.76\n      high: 0.93\n    n: 40 participants\n  - about: early-late, SCR\n    test: ICC(3,1), averaged over days\n    statistic: ICC = 0.56\n    ci:\n      level: 0.95\n      low: 0.31\n      high: 0.74\n    n: 38 participants\n  - about: early-late, PDR\n    test: ICC(3,1), averaged over days\n    statistic: ICC = 0.61\n    ci:\n      level: 0.95\n      low: 0.35\n      high: 0.78\n    n: 34 participants\n  - about: early-late, HPR\n    test: ICC(3,1), averaged over days\n    statistic: ICC = 0.79\n    ci:\n      level: 0.95\n      low: 0.64\n      high: 0.89\n    n: 40 participants\n  expected:\n  - quantity: odd-even ICC of SCR\n    value: 0.81\n    tolerance: 0.09\n  - quantity: odd-even ICC of PDR\n    value: 0.82\n    tolerance: 0.08\n  - quantity: odd-even ICC of HPR\n    value: 0.86\n    tolerance: 0.07\n  - quantity: early-late ICC of SCR\n    value: 0.56\n    tolerance: 0.18\n  - quantity: early-late ICC of PDR\n    value: 0.61\n    tolerance: 0.17\n  - quantity: early-late ICC of HPR\n    value: 0.79\n    tolerance: 0.1\n  criterion: Method P trial values of the Reliability Run averaged over odd and even trials, or trials 1 to\n    10 and 11 to 20; ICC(3,1) between the two sets for each day, then the mean of the two days (Methods,\n    Within-run reliability; 03_StatsinPyWithinRun.py). Reproduced when the three odd-even values are\n    0.75 or more, the three early-late values are 0.4 or more and lower than the odd-even value of the\n    same measure, and all are within tolerance. Partially reproduced when at least two measures meet the\n    bands for both splits.\n- id: supp-table3-bold-scr-hpr\n  statement: Across participants, stronger BOLD responses in the left dorsal horn of C6 went with larger\n    skin conductance responses (r = 0.34 for beta, 0.36 for z) and with more negative heart period\n    responses (r = -0.28 for both).\n  source: Supplementary Table 3, SCR and HPR; Methods, Correlations between BOLD and non-BOLD response\n    measures\n  inferred: The numbers are in Supplementary Table 3 only. The Methods describe the analysis and point to\n    the table, and no sentence states the result.\n  statistics:\n  - about: SCR with beta\n    test: Pearson correlation, one-tailed\n    statistic: r = 0.34\n    p: 0.017\n  - about: SCR with z-score\n    test: Pearson correlation, one-tailed\n    statistic: r = 0.36\n    p: 0.014\n  - about: HPR with beta\n    test: Pearson correlation, one-tailed\n    statistic: r = -0.28\n    p: 0.038\n  - about: HPR with z-score\n    test: Pearson correlation, one-tailed\n    statistic: r = -0.28\n    p: 0.039\n  expected:\n  - quantity: r of SCR and beta\n    value: 0.34\n    tolerance: 0.034\n  - quantity: r of SCR and z-score\n    value: 0.36\n    tolerance: 0.036\n  - quantity: r of HPR and beta\n    value: -0.28\n    tolerance: 0.028\n  - quantity: r of HPR and z-score\n    value: -0.28\n    tolerance: 0.028\n  criterion: Per participant, the top 10% of beta or z values in the left dorsal horn of C6 and the Method P\n    value, each averaged over the two days of the Reliability Run; Pearson's r over participants with\n    both, one-tailed in the expected direction, positive for SCR and negative for HPR (Methods,\n    Correlations between BOLD and non-BOLD response measures; 4_correlationTables.py). Reproduced when\n    all four have one-tailed p < 0.05 and r within tolerance; partially reproduced when at least two\n    have one-tailed p < 0.05.\n- id: supp-table3-bold-ratings-pdr-none\n  statement: Across participants, BOLD responses in the left dorsal horn of C6 were not positively\n    correlated with pain ratings (r = -0.18 and -0.30) or with pupil dilation responses (r = -0.11 and\n    -0.05).\n  source: Supplementary Table 3, Ratings and PDR; Methods, Correlations between BOLD and non-BOLD response\n    measures\n  inferred: The numbers are in Supplementary Table 3 only, where these four carry no mark of\n    significance. No sentence states the result.\n  statistics:\n  - about: ratings with beta\n    test: Pearson correlation, one-tailed\n    statistic: r = -0.18\n    p: 0.855\n  - about: ratings with z-score\n    test: Pearson correlation, one-tailed\n    statistic: r = -0.30\n    p: 0.965\n  - about: PDR with beta\n    test: Pearson correlation, one-tailed\n    statistic: r = -0.11\n    p: 0.722\n  - about: PDR with z-score\n    test: Pearson correlation, one-tailed\n    statistic: r = -0.05\n    p: 0.611\n  criterion: A claim of absence, judged on the paper's test, as supp-table3-bold-scr-hpr with the positive\n    direction for both measures. Reproduced when none of the four has one-tailed p < 0.05; not\n    reproduced when any does. The four r values are reported.\n- id: supp-table4-angulation\n  statement: Participants whose slice angulation relative to B0 differed more between days also had larger\n    differences in BOLD estimates between days (r = 0.41 for beta, 0.40 for z).\n  source: Supplementary Table 4, Angulation relative to B0; Discussion, Test-retest reliability across\n    consecutive days, paragraph 5\n  quote: which is supported by the moderate correlation between differences in BOLD parameter estimates and\n    the angulation of the slice stack relative to the static magnetic field (as a proxy for neck\n    positioning)\n  statistics:\n  - about: angulation with beta\n    test: Pearson correlation, one-tailed\n    statistic: r = 0.41\n    p: 0.004\n  - about: angulation with z-score\n    test: Pearson correlation, one-tailed\n    statistic: r = 0.40\n    p: 0.005\n  expected:\n  - quantity: r of absolute day differences, angulation and beta\n    value: 0.41\n    tolerance: 0.041\n  - quantity: r of absolute day differences, angulation and z-score\n    value: 0.4\n    tolerance: 0.04\n  criterion: Angle between the normal of the Reliability Run's slice stack, from the DICOM image orientation,\n    and the scanner's z axis, folded to 90 degrees or less (Methods, Correlations between BOLD parameter\n    estimates and indicators of data quality; 1_calculate_angle_tob0.py). The absolute difference\n    between days is correlated over participants with the absolute difference of the top 10% of beta or\n    z values in the left dorsal horn of C6, Pearson, one-tailed for a positive r. Reproduced when both\n    have p < 0.05 and r within tolerance; partially reproduced when at least one has p < 0.05.\n- id: supp-table4-normalization-none\n  statement: Differences between days in the quality of normalization were not positively correlated with\n    differences in BOLD estimates (r = -0.25 and -0.14).\n  source: Supplementary Table 4, Normalization quality; Discussion, Test-retest reliability across\n    consecutive days, paragraph 5\n  quote: One such factor is the quality of the spatial normalization, since differences thereof between days\n    could have adverse effects on reliability (especially for a small structure such as the DH), yet this\n    did not receive support by our analyses based on EPI-template Dice coefficients\n  statistics:\n  - about: normalization quality with beta\n    test: Pearson correlation, one-tailed\n    statistic: r = -0.25\n    p: 0.939\n  - about: normalization quality with z-score\n    test: Pearson correlation, one-tailed\n    statistic: r = -0.14\n    p: 0.8\n  criterion: A claim of absence, judged on the paper's test, as supp-table4-angulation with the Dice\n    coefficient between the segmentation of the normalized mean EPI and the PAM50 cord mask, both cut to\n    z 763 to 876 (2_segmentation_overlap.sh, 3_get_DCsegmentations_Moco.py). Reproduced when neither\n    correlation has one-tailed p < 0.05 for a positive r; not reproduced when one does. Both r values\n    are reported.\n- id: supp-table4-motion-none\n  statement: Differences between days in motion were not significantly correlated with differences in BOLD\n    estimates (r = 0.16 and 0.19).\n  source: Supplementary Table 4, Motion\n  inferred: The numbers are in Supplementary Table 4 only, where they carry no mark of significance. No\n    sentence states the result.\n  statistics:\n  - about: motion with beta\n    test: Pearson correlation, one-tailed\n    statistic: r = 0.16\n    p: 0.159\n  - about: motion with z-score\n    test: Pearson correlation, one-tailed\n    statistic: r = 0.19\n    p: 0.118\n  criterion: A claim of absence, judged on the paper's test, as supp-table4-angulation with the mean refRMS\n    of fig6d-motion-no-difference per participant and day. Reproduced when neither correlation has\n    one-tailed p < 0.05 for a positive r; not reproduced when one does. Both r values are reported.\n"
}
```

```
File created successfully at: claims/dabbagh-2024.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cat > "$TMPDIR/supp.txt" <<'E'
0.71 (0.51-0.83) 0.61 (0.36-0.78) 0.19 (-0.16-0.81) 0.73 (0.54-0.85) 0.20 (-0.12-0.48) 0.09 (-0.22-0.39) -0.08 (-0.38-0.23) 0.07 (-0.24-0.37) -0.01 (-0.31-0.30) 0.03 (-0.28-0.34)
0.11 (-0.21-0.40) 0.08 (-0.25-0.37) -0.07 (-0.37-0.24) 0.11 (-0.2-0.41) 0.06 (-0.25-0.36) 0.025 (-0.29-0.33)
0.81 (0.67-0.90) 0.82 (0.66-0.90) 0.86 (0.76-0.93) 0.63 (0.41-0.79) 0.69 (0.49-0.83) 0.52 (0.27-0.71) 0.56 (0.31-0.74) 0.61 (0.35-0.78) 0.79 (0.64-0.89) 0.31 (0.02-0.56) 0.36 (0.07-0.59) -0.003 (-0.31-0.31)
0.855 0.965 0.017 0.014 0.038 0.039 0.722 0.611 0.159 0.118 0.939 0.8 0.004 0.005
E
python tools/claims_check.py claims/dabbagh-2024.yaml paper/10.1162-imag_a_00273.txt; echo ---with supplement transcript; python tools/claims_check.py claims/dabbagh-2024.yaml paper/10.1162-imag_a_00273.txt "$TMPDIR/supp.txt"; grep -nE '—|[Rr]ather' claims/dabbagh-2024.yaml; python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/dabbagh-2024.yaml'))['claims']
ids={c['id'] for c in d}
for k in ('quote','inferred','statistics','criterion','expected'): print(k,sum(k in c for c in d))
for c in d:
  for x in c.get('depends_on',[]): assert x in ids
E
git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/dabbagh-2024.yaml'
s=open(p).read()
a="""# results. The dataset's data and files were not opened; only its title and one-line description.
"""
b="""# results. The dataset's data and files were not opened. Seen were its title, a one-line description
# and the registry's catalogue entry for it (targets/openneuro.json, counts and sizes by file type).
"""
assert s.count(a)==1
open(p,'w').write(s.replace(a,b))
E
python tools/claims_check.py claims/dabbagh-2024.yaml paper/10.1162-imag_a_00273.txt "$TMPDIR/supp.txt"
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/dabbagh-2024.yaml` with 38 claims. All 34 quotes match the paper word for word, and the file passes the schema check. Nothing was committed.

**Text read**
- **Article:** the PubMed Central full text (PMC12290578), including Methods and Table 1. No article PDF was supplied, so I didn't see the main figures.
- **Supplement:** the 8-page PDF.
- **Code:** `eippertlab/pain-reliability-spinalcord` at commit `9d49bcd`. It contains no printed results.

**Counts**

| Field | Claims |
|---|---|
| Quote | 34 |
| Marked `inferred` (results only in supplementary tables) | 4 |
| Statistics | 24 |
| Expected values | 27 |
| Criterion | 38 |

**Checker:** run against the article text alone, it reports 41 values not found, so it exits with an error. All 41 are p-values or interval bounds printed only in the supplement PDF. It reports 0 problems once I add my own transcription of those tables, which I did not keep.

**Details the paper leaves open**
- **Combined-runs Dice of 0.80:** the printed voxel counts (94, 285, 94 shared) give 0.50. The readings are corrected p < 0.05, uncorrected p < 0.05 and uncorrected p < 0.01.
- **tSNR test, F(1,38):** the paper doesn't name it, and 40 participants would give 39 degrees of freedom. I read it as the day effect in a day by slice repeated-measures ANOVA. The code's t-test over slices is a variant.
- **Which 35 participants had active voxels:** on both days, or on at least one day.
- **"At the dorsal surface":** outside the cord mask, or also counting its outermost layer.
- **MP-PCA gain in tSNR:** before or after motion correction, and classic or ACF smoothness.
- **"Robust" physiological responses:** no test is reported, so I used the mean and standard error shown in Figure 2.
- **Standard choices:** 5000 permutations (the software default) and a Butterworth filter for skin conductance and pupil data.

**Where the Methods and code disagree**

The Methods are the main result and the code is a variant:
- **Motion outliers:** 3 SD in the Methods, 2 SD in the code.
- **Pupil window:** 0 to 4 s in the Methods, 0 to 8 s in the code.
- **Heart period:** the code uses a different sampling rate and re-zeroes at onset. For the combined runs it takes the maximum, not the minimum.

For the group Dice threshold, the Methods print 0.5. I used the 0.05 given in the Results and the code.

**Missing from the paper**
- **Manual steps:** manual vertebral labels and some hand corrections are only partly recorded in the code.
- **Possible misprints:** four printed ICC intervals look lopsided. For two of them (dilated right ventral quadrant, peak and top 10%), I set the tolerance to half the interval width.

## End of run

36 turns, 6 minutes, $3.37 at API prices, result: success.
