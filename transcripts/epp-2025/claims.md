# epp-2025 · claims · run 53192373589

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
grep -n '^#' docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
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
 "limit": 400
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
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; ls -la paper; wc -c paper/*; git status --short | head
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-025-02132-9.txt",
 "limit": 185
}
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-025-02132-9.txt",
 "offset": 186
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement is a PDF only, so I'll extract its text, and fetch the linked code.

**Agent calls Bash**

```bash
cd paper; which pdftotext; pdftotext -layout *.pdf $TMPDIR/supp.txt || python3 -c "import fitz" ; wc $TMPDIR/supp.txt; cat $TMPDIR/supp.txt | head -c 45000
```

```
/bin/bash: line 1: pdftotext: command not found
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
wc: /tmp/claude-1001/supp.txt: No such file or directory
cat: /tmp/claude-1001/supp.txt: No such file or directory
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone https://github.com/NeuroenergeticsLab/two_modes_of_hemodynamics gh 2>&1 | tail -2; git clone https://gitlab.lrz.de/nmrm_lab/public_projects/mq-bold mq 2>&1 | tail -2; for d in gh mq; do (cd $d && git log -3 --format='%H %ad %s' && git ls-files | head -80 && git ls-files | wc -l); done
```

**Agent calls Bash**

```bash
curl -s https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{dataset(id:\"ds004873\"){name latestSnapshot{tag readme description{Name}}}}"}' | head -c 5000
```

```
Exit code 1
Cloning into 'gh'...
Cloning into 'mq'...
fatal: unable to access 'https://gitlab.lrz.de/nmrm_lab/public_projects/mq-bold/': Failed to connect to gitlab.lrz.de port 443 after 133981 ms: Could not connect to server
1b22c2cb03bab0d5cf70da6a45c4d720194dc523 Fri Dec 12 09:18:26 2025 +0000 deleted ouputs
70dfeb84bfd9ada4fc2972d26c9c389a82e60917 Fri Dec 12 09:13:59 2025 +0000 Merge branch 'main' of https://github.com/NeuroenergeticsLab/two_modes_of_hemodynamics
4f607c855fa29cfcd1367bb98950c458b83e2c88 Fri Dec 12 09:13:46 2025 +0000 Add ZIP file to .gitignore
.gitignore
A_preprocessing.ipynb
B_Fig1.ipynb
C_Fig2A_PLS.ipynb
D_Fig2BD.ipynb
D_Fig2C_native_space_analysis.ipynb
Dockerfile
E_Fig3.ipynb
F_Fig4.ipynb
F_Fig4_5.ipynb
G_FigS2.ipynb
LICENSE.txt
README.md
[... 6 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  timeout 60 python3 -m venv $TMPDIR/v && timeout 60 $TMPDIR/v/bin/pip -q install pypdf 2>&1 | tail -2; timeout 60 $TMPDIR/v/bin/python -I -c "
import sys,pypdf
r=pypdf.PdfReader(sys.argv[1]);print(len(r.pages))
open(sys.argv[2],'w').write('\n'.join(f'=== PAGE {i+1}\n'+p.extract_text() for i,p in enumerate(r.pages)))
" paper/*.pdf $TMPDIR/supp.txt; wc $TMPDIR/supp.txt; cat $TMPDIR/supp.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/gh; cat README.md; mkdir -p ../src; python3 -I - <<'E'
import json,glob
for f in sorted(glob.glob('*.ipynb')):
    n=json.load(open(f)); o=open('../src/'+f[:-6]+'.txt','w')
    for i,c in enumerate(n['cells']):
        o.write(f"\n#### [{i}] {c['cell_type']}\n"+''.join(c['source'])+'\n')
        for u in c.get('outputs',[]):
            t=''.join(u.get('text',[]) or u.get('data',{}).get('text/plain',[]))
            if t: o.write('>>> OUT '+t[:1500]+'\n')
E
wc ../src/*; git log --oneline --stat | head -60; unzip -l *.zip | head -40
```

Result: not kept, because it reads the paper's text.

```
# two_modes_of_hemodynamics

## preprint: https://www.biorxiv.org/content/10.1101/2023.12.08.570806v1

This is the code associated with the article "Two distinct modes of hemodynamic responses across the human cortex" (in submission process), by Samira M. Epp, Gabriel Castrillon, Beijia Yuan, Jessica Andrews-Hanna, Christine Preibisch, Valentin Riedl (2023).
## data
All raw and processed data are available in this online repository of [Openneuro](https://openneuro.org/datasets/ds004873).

-----------------
CITATION:
Whe using our data and/or code for scientific publications, please cite: 

Samira Epp, Gabriel Castrillon, Beija Yuan, Jessica Andrews-Hanna, Christine Preibisch, and Valentin Riedl (2025). Two distinct modes of hemodynamic responses in the human brain. OpenNeuro. bioRxiv (2023): 2023-12. [Dataset] doi: doi:10.18112/openneuro.ds004873.v2.0.6

-----------------

## main analyses and figures
The input for all scripts in this github repository (two_modes_of_hemodynamics) are preprocessed nifti files, output of the mqBOLD processing, accessible in the mentioned repository. 
Scripts are .ipynb files, python based.
They need to be run in the order following their alphabetical numbering (A_ ... F_) 
[... 147 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/src; head -c 30000 C_Fig2A_PLS.txt
```

```
<persisted-output>
Output too large (29.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/696f96e4-e2dc-4990-ab5e-4e4eaf632db3/tool-results/toolu_01H9bjvuc24Z8qNJQrck4YBw.txt

Preview (first 2KB):
#### [0] markdown
## import packages, define variables

#### [1] code
import warnings
warnings.filterwarnings('ignore')
warnings.simplefilter('ignore')
import pandas as pd # for creation of data frames
import numpy as np #
import pyls # PLS: behavioral and mean-centered
import seaborn as sns
import nibabel as nib # for loading niftis etc. as arrays
import matplotlib.pyplot as plt # for plotting data
#the output of plotting commands is displayed inline, directly below the code cell that produced it
%matplotlib inline 
import os,glob
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/src; head -c 30000 D_Fig2BD.txt
```

```
<persisted-output>
Output too large (29.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/696f96e4-e2dc-4990-ab5e-4e4eaf632db3/tool-results/toolu_01TBHerGTH85Fb5oFFvqGwAk.txt

Preview (first 2KB):
#### [0] markdown
## import packages

#### [1] code
import netneurotools as nnt
from scipy.stats._stats_py import _chk2_asarray
import shutil

import warnings
warnings.filterwarnings('ignore')
warnings.simplefilter('ignore')
import pandas as pd # for creation of data frames
import numpy as np #
import pyls # PLS: behavioral and mean-centered
import seaborn as sns
import nibabel as nib # for loading niftis etc. as arrays
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/src; head -c 30000 D_Fig2C_native_space_analysis.txt
```

```
<persisted-output>
Output too large (29.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/696f96e4-e2dc-4990-ab5e-4e4eaf632db3/tool-results/toolu_01YNtsV5fp9XDwdguGzxz3Ky.txt

Preview (first 2KB):
#### [0] markdown
## import packages, define variables

#### [1] code
import warnings
warnings.filterwarnings('ignore')
warnings.simplefilter('ignore')
import pandas as pd # for creation of data frames
import numpy as np #
import seaborn as sns
import nibabel as nib # for loading niftis etc. as arrays
import matplotlib.pyplot as plt # for plotting data
#the output of plotting commands is displayed inline, directly below the code cell that produced it
%matplotlib inline 
import os,glob
from nilearn import plotting, input_data, image #for plotting & working with niftis
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/src; head -c 30000 E_Fig3.txt
```

```
<persisted-output>
Output too large (29.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/696f96e4-e2dc-4990-ab5e-4e4eaf632db3/tool-results/toolu_01VajeRY2sGyw9Koqurambi2.txt

Preview (first 2KB):
#### [0] markdown
## import packages

#### [1] code
import warnings
warnings.filterwarnings('ignore')
warnings.simplefilter('ignore')
import pandas as pd # for creation of data frames
import numpy as np #
import pyls # PLS: behavioral and mean-centered
import seaborn as sns
import nibabel as nib # for loading niftis etc. as arrays
import matplotlib.pyplot as plt # for plotting data
#the output of plotting commands is displayed inline, directly below the code cell that produced it
%matplotlib inline 
import os,glob
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/src; head -c 30000 F_Fig4_5.txt
```

```
<persisted-output>
Output too large (29.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/696f96e4-e2dc-4990-ab5e-4e4eaf632db3/tool-results/toolu_01Cb6xoPrymQcebexDmKQCZN.txt

Preview (first 2KB):
#### [0] markdown
## import packages

#### [1] code
import warnings
warnings.filterwarnings('ignore')
warnings.simplefilter('ignore')
import pandas as pd # for creation of data frames
import numpy as np #
import pyls # PLS: behavioral and mean-centered
import seaborn as sns
import nibabel as nib # for loading niftis etc. as arrays
import matplotlib.pyplot as plt # for plotting data
#the output of plotting commands is displayed inline, directly below the code cell that produced it
%matplotlib inline 
import os,glob
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/src; tail -c +30001 F_Fig4_5.txt | head -c 30000
```

```
<persisted-output>
Output too large (29.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/696f96e4-e2dc-4990-ab5e-4e4eaf632db3/tool-results/toolu_01C2B3cXU7VfQ7tMJiA265R3.txt

Preview (first 2KB):
r !='cmro2':
            par_map = os.path.join(dir_qmri_deriv, sub + '_task-' + baseline_cond + '_space-MNI152_'+par+'.nii.gz')
        if par =='cmro2':
            par_map = os.path.join(dir_qmri_deriv, sub + '_task-' + baseline_cond + '_space-MNI152_desc-orig_'+par+'.nii.gz')         
        
        
        mask_append_conc= []
        mask_append_disc= []

        for m, mask in enumerate(masks_concord):
            masker = input_data.NiftiMasker(mask_img = mask) 
            mask_arr = np.array(nib.load(mask).dataobj)
                                 
            # mask with voxels that are within mask
            par_arr = np.squeeze(masker.fit_transform(par_map)) 
            if par == 'cbf':
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/src; mkdir -p ../slim; for f in *.txt; do grep -vE '^\s*$|^\s*#+\s*$|plt\.|sns\.(set|despine)|ax[0-9]*\.|axs?\[|FSL|^import|^from|savefig|linewidth|fontsize|tick|legend|\.set_|cbar|annotat|plotting\.' $f | sed 's/    /\t/g' > ../slim/$f; done; wc -c ../slim/*
```

```
81645 ../slim/A_preprocessing.txt
 12566 ../slim/B_Fig1.txt
 50349 ../slim/C_Fig2A_PLS.txt
 49151 ../slim/D_Fig2BD.txt
 26652 ../slim/D_Fig2C_native_space_analysis.txt
 51175 ../slim/E_Fig3.txt
 75832 ../slim/F_Fig4.txt
 91600 ../slim/F_Fig4_5.txt
 18336 ../slim/G_FigS2.txt
150205 ../slim/Replication_data_analyses.txt
 23832 ../slim/qBOLD_fun.txt
631343 total
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/slim/C_Fig2A_PLS.txt"
}
```

```
1	#### [0] markdown
2	## import packages, define variables
3	#### [1] code
4	warnings.filterwarnings('ignore')
5	warnings.simplefilter('ignore')
6	#the output of plotting commands is displayed inline, directly below the code cell that produced it
7	%matplotlib inline 
8	###################### update path!! #####################################
9	base_path = '/root_dir/' ####
10	#import qBOLD functions
11	#import sys
12	#sys.path.append(os.path.join(base_path + 'scripts/'))
13	#import mqBOLD_functions as qB
14	os.environ["LD_LIBRARY_PATH"]='/usr/share/fsl/5.0:/usr/lib/fsl/5.0'
15	#### [2] code
16	#data_dir = base_path + 'data/'
17	derivatives_dir = data_dir + 'derivatives'
18	raw_dir = data_dir + 'rawdata'
19	results_dir = base_path + 'results'
20	coords=(-15, 0, 15, 30, 45, 60, 75, 90)
[... 779 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/slim/D_Fig2BD.txt"
}
```

```
1	#### [0] markdown
2	## import packages
3	#### [1] code
4	warnings.filterwarnings('ignore')
5	warnings.simplefilter('ignore')
6	#the output of plotting commands is displayed inline, directly below the code cell that produced it
7	%matplotlib inline 
8	###################### update path!! #####################################
9	base_path = '/root_dir/' ####
10	#import qBOLD functions
11	#import sys
12	#sys.path.append(os.path.join(base_path + 'scripts/'))
13	#import mqBOLD_functions as qB
14	os.environ["LD_LIBRARY_PATH"]='/usr/share/fsl/5.0:/usr/lib/fsl/5.0'
15	#### [2] markdown
16	## functions
17	#### [3] code
18	## copied from netneurotools: https://github.com/netneurolab/netneurotools/blob/master/netneurotools/stats.py
19	def permtest_rel(a, b, axis=0, n_perm=1000, seed=0):
20		"""
[... 908 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/slim/D_Fig2C_native_space_analysis.txt"
}
```

```
1	#### [0] markdown
2	## import packages, define variables
3	#### [1] code
4	warnings.filterwarnings('ignore')
5	warnings.simplefilter('ignore')
6	#the output of plotting commands is displayed inline, directly below the code cell that produced it
7	%matplotlib inline 
8	###################### update path!! #####################################
9	base_path = '/root_dir/' ####
10	#import qBOLD functions
11	#import sys
12	#sys.path.append(os.path.join(base_path + 'scripts/'))
13	#import mqBOLD_functions as qB
14	os.environ["LD_LIBRARY_PATH"]='/usr/share/fsl/5.0:/usr/lib/fsl/5.0'
15	#### [2] code
16	data_dir = base_path + 'data/'
17	derivatives_dir = data_dir + 'derivatives'
18	raw_dir = data_dir + 'rawdata'
19	results_dir = base_path + 'results'
20	MNI_2mm_brain = derivatives_dir + '/MNI152_T1_2mm_brain.nii.gz'
[... 466 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/slim/E_Fig3.txt"
}
```

```
1	#### [0] markdown
2	## import packages
3	#### [1] code
4	warnings.filterwarnings('ignore')
5	warnings.simplefilter('ignore')
6	#the output of plotting commands is displayed inline, directly below the code cell that produced it
7	%matplotlib inline 
8	###################### update path!! #####################################
9	base_path = '/root_dir/' ####
10	base_path = '[removed: a home directory path]/sepp/neuroenergeticslab_notebooks/erc-wp1/manuscript/' ####
11	#import qBOLD functions
12	#import sys
13	#sys.path.append(os.path.join(base_path + 'scripts/'))
14	#import mqBOLD_functions as qB
15	os.environ["LD_LIBRARY_PATH"]='/usr/share/fsl/5.0:/usr/lib/fsl/5.0'
16	#### [2] markdown
17	## define variables (please check!)
18	#### [3] code
19	data_dir = base_path + 'data/'
20	derivatives_dir = data_dir + 'derivatives'
[... 858 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/slim/F_Fig4_5.txt"
}
```

```
1	#### [0] markdown
2	## import packages
3	#### [1] code
4	warnings.filterwarnings('ignore')
5	warnings.simplefilter('ignore')
6	#the output of plotting commands is displayed inline, directly below the code cell that produced it
7	%matplotlib inline 
8	###################### update path!! #####################################
9	base_path = '/root_dir/' ####
10	#import qBOLD functions
11	#import sys
12	#sys.path.append(os.path.join(base_path + 'scripts/'))
13	#import mqBOLD_functions as qB
14	os.environ["LD_LIBRARY_PATH"]='/usr/share/fsl/5.0:/usr/lib/fsl/5.0'
15	#### [2] markdown
16	## define variables (please check!)
17	#### [3] code
18	data_dir = base_path + 'data/'
19	derivatives_dir = data_dir + 'derivatives'
20	raw_dir = data_dir + 'rawdata'
[... 1577 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/slim/A_preprocessing.txt",
 "allow_large": true
}
```

```
1	#### [0] markdown
2	## import packages, define variables
3	#### [1] code
4	warnings.filterwarnings('ignore')
5	warnings.simplefilter('ignore')
6	#the output of plotting commands is displayed inline, directly below the code cell that produced it
7	%matplotlib inline 
8	###################### update path!! #####################################
9	base_path = '/root_dir/' ####
10	#import qBOLD functions
11	#import sys
12	#sys.path.append(os.path.join(base_path + 'scripts/'))
13	#import mqBOLD_functions as qB
14	os.environ["LD_LIBRARY_PATH"]='/usr/share/fsl/5.0:/usr/lib/fsl/5.0'
15	#define ANTS directories
16	os.environ["ANTSPATH"] = '/opt/ants/bin'
17	os.environ["PATH"] = f'{os.environ["ANTSPATH"]}:{os.environ["PATH"]}'
18	if "LD_LIBRARY_PATH" in os.environ:
19		os.environ["LD_LIBRARY_PATH"] = f'/opt/ants/lib:{os.environ["LD_LIBRARY_PATH"]}'
20	else:
[... 1424 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/slim/B_Fig1.txt"
}
```

```
1	#### [0] markdown
2	## import packages, define variables
3	#### [1] code
4	warnings.filterwarnings('ignore')
5	warnings.simplefilter('ignore')
6	#the output of plotting commands is displayed inline, directly below the code cell that produced it
7	%matplotlib inline 
8	###################### update path!! #####################################
9	base_path = '/root_dir/' ####
10	#import qBOLD functions
11	#import sys
12	#sys.path.append(os.path.join(base_path + 'scripts/'))
13	#import mqBOLD_functions as qB
14	os.environ["LD_LIBRARY_PATH"]='/usr/share/fsl/5.0:/usr/lib/fsl/5.0'
15	#### [2] code
16	data_dir = base_path + 'data/'
17	derivatives_dir = data_dir + 'derivatives'
18	raw_dir = data_dir + 'rawdata'
19	results_dir = base_path + 'results'
20	## N=40
[... 313 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/slim/G_FigS2.txt"
}
```

```
1	#### [0] markdown
2	## import packages
3	#### [1] code
4	warnings.filterwarnings('ignore')
5	warnings.simplefilter('ignore')
6	#the output of plotting commands is displayed inline, directly below the code cell that produced it
7	%matplotlib inline 
8	###################### update path!! #####################################
9	base_path = '/root_dir/' ####
10	#import qBOLD functions
11	#import sys
12	#sys.path.append(os.path.join(base_path + 'scripts/'))
13	#import mqBOLD_functions as qB
14	os.environ["LD_LIBRARY_PATH"]='/usr/share/fsl/5.0:/usr/lib/fsl/5.0'
15	#### [2] markdown
16	## define variables (please check!!)
17	#### [3] code
18	data_dir = base_path + 'data/'
19	derivatives_dir = data_dir + 'derivatives'
20	raw_dir = data_dir + 'rawdata'
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/slim; grep -nE '^#### |^#+ |sids ?=|masking =|resolution =|min_region|CMRO2_quant|CMRO2_mode =|isin|replic|_mask' Replication_data_analyses.txt | cut -c1-210 | head -230
```

```
1:#### [0] code
6:###################### update path!! #####################################
18:#### [1] markdown
19:## define variables (please check!)
20:#### [2] code
26:sids=[76, 77, 78, 79, 70, 71, 72, 73, 74, 75]
30:## run qBOLD toolbox
33:#### [3] code
40:## inverted colormap: BlueRed_r
47:#### [4] markdown
48:## Sensitivity analysis: CBV normalization and CBF scaling
49:#### [5] code
51:## take median values of R2', CBV, CBF and re-calculate CMRO2, based on range of constant values
52:## median values: R2': 5.3, CBV: 4.8, OEF: 0.39, CBF: 44.5 --> CMRO2: 127.8
60:## parameters to vary ##
65:## in percent: vary in 2-percent steps, from -10 to 10 %
70:## CBF scaling factor ##
107:## put in table
110:## Hct variation ##
147:## put in table
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/slim; grep -nE '^#### |^#+ |def |davis|Davis|alpha' qBOLD_fun.txt | head -60; diff <(grep -v '^$' F_Fig4.txt) F_Fig4_5.txt | grep '^<' | cut -c1-200 | head -150; cd ../gh; for c in $(git log --format=%h -- .); do for f in D_Fig2BD E_Fig3 F_Fig4_5 F_Fig4 D_Fig2C_native_space_analysis; do git show $c:$f.ipynb 2>/dev/null | grep -cE '"text": \[' | sed "s/^/$c $f /"; done; done | awk '$3>0' | head
```

```
1:#### [0] code
2:#### [1] code
3:def create_qBOLD_masks(sub, working_dir, conds, GMthresh, T2thresh, R2thresh, CBVthresh = 20, T2Sthresh = 150, OEFthresh = 1, CBFthresh = 150):
107:#### [2] code
108:def mask_nii(nifti, mask_list, out_name):
127:#### [3] code
128:def to1D(listOf3DArray, listOfName, listOfCond):
172:#### [4] code
173:def AverageFileReadandFilter(fileName, cond, IDs = None, thres = 0, rename = True):
210:#### [5] code
211:def to3D(df, listOfColumnName, dimension):
225:#### [6] code
226:def getRange(listOf3DCoord, indexMap):
239:#### [7] code
240:def getRegion(df, listOfRegion, regionType):
251:#### [8] code
252:def getColName(func):
261:				 DavisCMRO2RelChange: ("rcDCMRO2",[0,1]),
262:				 DavisCBFRelChange: ("rcDCBF",[0,1]),
263:				 DavisBOLD: ("DBOLD",[0,1]),
[... 201 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/src; grep -v '^sub-p' F_Fig4.txt | grep -n -A25 '>>> OUT' | grep -v 'Figure size' | cut -c1-220 | head -260; sed -n 340,460p ../slim/qBOLD_fun.txt; sed -n 1,60p ../slim/qBOLD_fun.txt
```

```
142:>>> OUT <matplotlib.colorbar.Colorbar at 0x7fea80608760>
145-
146-#### [7] markdown
147-## Fig. 4A, baseline hemodynamics
148-
149-#### [8] code
150-## difference in medians
151-def statistic(x_true, x_false):
152-        return np.median(x_true, axis=0) - np.median(x_false, axis=0)
153-def statistic_GM(x_GM, x_false):
154-        return np.median(x_GM, axis=0) - np.median(x_false, axis=0)
155-
156-#### [9] code
157-parameters = [ 'oef','cmro2', 'cbf', 'cbv']
158-#parameters = [ 'rOEF', 'CMRO2']
159-
160-##choose if negative (DMN) or positive BOLD areas
161-colormap = (["plum", "darkviolet"])
162-
163-##only in baseline cond
[... 422 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/slim; sed -n 190,245p Replication_data_analyses.txt | cut -c1-230; sed -n 395,485p Replication_data_analyses.txt| cut -c1-230; sed -n 653,715p Replication_data_analyses.txt| cut -c1-230;  sed -n 1489,1760p Replication_data_analyses.txt | cut -c1-230
```

```
#### [6] markdown
# New data: Preprocessing
#### [7] markdown
## calculate OEF: downsample to CBF lowres first!
#### [8] markdown
### downsample to CBF lowres
#### [9] code
## Co-register all parameter maps to CBF control Lowres
parameters = ['R2prime', 'cbv']
for i,ID in enumerate(sids):
	sub = "sub-r{:03d}".format(ID) # subject id, eg 'p021'
	subj_id = "r{:03d}".format(ID) # subject id, eg 'p021'
	print(sub)
	dir_deriv = os.path.join(data_dir, 'derivatives',  sub)
	if not os.path.exists(dir_deriv):
		os.mkdir(dir_deriv)
	dir_deriv_anat = os.path.join(data_dir, 'derivatives',  sub, 'anat')
	if not os.path.exists(dir_deriv_anat):
		os.mkdir(dir_deriv_anat)
	dir_deriv_func = os.path.join(data_dir, 'derivatives',  sub, 'func')
[... 463 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-025-02132-9.supp-41593_2025_2132_MOESM1_ESM.pdf",
 "pages": "5-14"
}
```

Result: not kept, because it reads the paper's text.

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **reader** for paper `epp-2025` (data: OPENNEURO:ds004873) in the reproduction registry. Repo root and working directory: ` The job is to read the paper, its supplement and its linked code, then write **`claims/epp-2025.yaml`** by steps 1 to 4 of the Reader section of `docs/protocol.md`, check it, and end with a report. Nothing has been written yet.

User constraints, kept close to verbatim:
- "Read docs/protocol.md, the "Reader" section, first: it is the whole method for this run. Look at claims/fouke-2025.yaml for the file format."
- "Read the text; open a PDF page only to read a figure or a table that the text garbles. If the full text, the Methods, or a supplement the results rest on is missing, stop and say what is missing: write no claims. Never write claims from the abstract. You may read the code the paper links to. **Do not look at the dataset's data or its files; its title and description on the archive are enough**"
- "Every part of every criterion's method comes from the paper or its code, cited; a detail none of them fixes is named as open, with the readings the paper allows. Check every quote with `python tools/claims_check.py claims/epp-2025.yaml paper/<text>.txt` and fix the quote, never the checker. **Do not commit or push**: the workflow commits your changes. Only `claims/epp-2025.yaml` is kept."
- "Provenance for the opening comment: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01, protocol as stated in docs/protocol.md." (protocol version `pilot-21`)
- "Write prose plainly: no em dashes, never the word "rather". YAML plain scalars must not contain ": " (colon space)."
- "Your final message is a report: the text read (version, supplement), the number of claims and how many have quotes, statistics and criteria; the details the paper leaves open and the readings named for each; anything missing from the paper that a claim needed. Be concise."
- "Run every command in the foreground and wait for it to finish."
- System-side: use they/them for anyone whose pronouns are not stated; keep commands sandboxed by default, no going around sandbox/credential limits; temp files in `$TMPDIR`; run Python over untrusted downloads with `-I`; do not put user/project details in requests to outside services; never stage, delete or commit the sandbox placeholder files. A later system note asks that slow commands be made to finish sooner (run independent ones in parallel, about a minute for scripts), without dropping checks.

## 2. Key Technical Concepts
**Protocol rules for the claims file (Reader step 3/4)**
- One claim per finding, at panel or reported-number level; cover main findings including untestable ones.
- Fields: `id` (pattern `^[a-z0-9]+(-[a-z0-9]+)*$`), `statement`, `source` (required); `quote` XOR `inferred`; `statistics` (list: about, test, statistic, p, p_relation in "=","<",">", corrected, ci{level,low,high,unit}, n in words; each needs p or ci); `expected` (object or list: quantity, value, tolerance, unit); `criterion`; `depends_on`; `data` (`dataset` default, `with_labels`, `with_inputs`, `elsewhere` which requires `where`); `datasets` only with several datasets; `kind` (link claims are the author's, not mine).
- Top level: `schema_version: 2`, `paper: doi:10.1038/s41593-025-02132-9`, `claims:`. `dataset:` block is left out of new paper-first files per the schema description (fouke-2025 has it; optional). `checks` is for the second reader.
- Opening comment: text read (version, supplement), code repo and commit, and a description of the data (subjects, sessions, conditions, variables).
- Tolerance: the paper's own uncertainty if given, otherwise 10% of the value; give a reason for any other. Ranges: widened by 10% of each bound.
- Statistics record results only, not selection thresholds.
- Absence claims: judged on the paper's test and threshold alone; give effect size either way; multi-reading rule does not apply.
- Ambiguous numbers: list the readings; reproduced if it matches under any. Open method details: name readings; outcome is the one they all give. Standard choices that cannot change the outcome are said to be standard.
- Order when sources disagree: Methods, then the paper's code (named as a variant), then other software.
- Outside data must be named with where the paper says it is.

**Checker behaviour** (`tools/claims_check.py`): NFKC, lower-cased, dashes and curly quotes unified; text also searched with all spaces removed, so "CMRO2" matches "CMRO 2". Fragments split on "..." must be found in order. **U+2206 (∆) and U+0394 (Δ) are NOT unified**: main Results/Discussion prose uses ∆ (U+2206), while many Fig. 3, 4, 5 legend phrases and some Discussion phrases use Δ (U+0394). Copy exactly from the text. p-values and CI bounds are looked for in the text. Supplement text is not in `paper/*.txt`, so prefer quotes from the main text; several text files may be passed to the checker.

## 3. Files and Code Sections
- `docs/protocol.md` lines 43-197 (Reader) read in full; `claims/fouke-2025.yaml` (format) read; `schemas/claims.schema.json` read.
- `paper/10.1038-s41593-025-02132-9.txt` (370 lines; PMC13156032 JATS, "as served by PubMed Central", stored 2026-12-28; version of record, open access) read in full. Contains main text, legends, Methods, data and code availability.
- `paper/10.1038-s41593-025-02132-9.supp-41593_2025_2132_MOESM1_ESM.pdf` (15 pages: Supplementary Methods, Table S1, Figs S1-S8) text extracted to `$TMPDIR/supp.txt` (/tmp/claude-1001/supp.txt) and read in full. Nothing required is missing. The Reporting Summary is not under `paper/` (results do not rest on it).
- Code: `https://github.com/NeuroenergeticsLab/two_modes_of_hemodynamics` cloned to `$TMPDIR/code/gh`, commit **1b22c2cb03bab0d5cf70da6a45c4d720194dc523** (2025-12-12). Notebook text in `$TMPDIR/code/src/*.txt`, plotting stripped in `$TMPDIR/code/slim/*.txt`. Read in full: A_preprocessing, B_Fig1, C_Fig2A_PLS, D_Fig2BD, D_Fig2C, E_Fig3, F_Fig4_5, G_FigS2. Only skimmed: Replication_data_analyses (section headings), qBOLD_fun (function list), F_Fig4 (an older version; **it has stored outputs, seen only as subject lists and figure objects; numeric outputs not looked at**). Second repo `https://gitlab.lrz.de/nmrm_lab/public_projects/mq-bold` (MATLAB parameter-map scripts) was unreachable; an adapted copy is the zip `qBOLD_BIDS_Hct_April21.zip` in the GitHub repo.
- Archive description seen (OpenNeuro GraphQL: name, tag, readme start only; no data files): "Two distinct modes of hemodynamic responses in the human brain", latest snapshot 2.0.7; README cites v2.0.6 in GitHub README; holds main study (40 participants sub-p019 to sub-p068 plus 7 discarded: p022, p024, p025, p042, p053, p056, p062) and replication study (10: sub-r070 to sub-r079), raw plus derivatives; the readme recommends semi-quant maps for MEM, semi-quant-corrected for CALC. The part seen did not mention the N=18 control study (readme was cut at 5,000 characters, so this is not established).

### Data the paper used (for the opening comment)
Main: 47 enrolled, 7 excluded, 40 right-handed (22 women, 18 men; 32.1 ± 9.2 y); 30 did CALC, MEM, CTRL, REST; 10 did CALC and CTRL only with two DSC scans (ΔCBV). Control study: 18 (11 women, 7 men; 28.1 ± 4.8 y), BOLD only, CALC and MEM, 30-s and 3-min blocks. Replication: 10 (5/5; 31.8 ± 6.8 y), CALC and CTRL, matched voxel sizes (4x4x3 mm BOLD/pCASL), CBV = group median from main study. 3 T Philips. BOLD TR 1.2 s, TE 30 ms, 3 mm, 30-s blocks x4 per condition (400 or 200 volumes). mqBOLD: T2 (GraSE), T2* (12 echoes), DSC CBV, pCASL (39 pairs/dynamics, 6 min). Hct and O2 saturation per subject.
Code subject lists: N=40 = 19,20,21,23,26-40,43,44,46-52,54,55,58-61,63-68; N=30 = those below 56; N=10 CBV = 58,59,60,61,63-68.

### Method details (paper and code)
- Percent BOLD: median over 20 TRs (24 s) per block, first 6 s of each block dropped (Methods, PLS). Code: per-voxel percent change from the median baseline volume, then median over task volumes (A cells 15, 19). Code's PLS input (C cell 8) divides instead by a single scalar median over all mask voxels and baseline volumes. Code volume indices (0-based): ID<56 REST 5-24,130-149,230-249,330-349; CTRL 80-99,205-224,280-299,355-374; CALC 55-74,155-174,255-274,305-324; MEM 30-49,105-124,180-199,380-399. ID>55 CTRL 5-24,55-74,105-124,155-174; CALC 30-49,80-99,130-149,180-199.
- PLS: pyls mean-centred, 3,000 permutations, 3,000 bootstraps; masks BSR ±2 with cluster size >30 voxels (Fig. 2a legend; C cell 46); sign from design scores. Group mask: GM probability ≥0.5, no cerebellum, voxels in lowest 15th percentile of temporal SNR in >66% of participants excluded (Methods, Artifact correction; code file `task-all_space-MNI152_res-2_SNR_YEO_group_mask`).
- Native space: first-level GLM z > 2.5 (6 mm smoothing, 100 s high-pass, confounds CSF, WM, dvars, FD, 6 motion), masks GM>0.5, T2>90 ms, R2'>9, CBV>10%, T2'(text)/T2*(code)>90 ms, OEF>0.9, CBF>90 excluded; per-subject median across voxels; paired two-sided t-tests across subjects.
- CMRO2 = OEF x CBF x CaO2; CaO2 = 0.334 x Hct x 55.6 x O2sat; OEF = R2'/(c x CBV), c = γ·4/3·π·Δχ0·Hct·B0, small vessel Hct 0.85. CBF "upscaled by 25%" in Methods, but code divides by 0.75 (x1.333): affects absolute CBF/CMRO2, not percent changes.
- CALC CMRO2 corrected for CBV using ΔCBV of N=10 averaged over Glasser 360 ROIs (correction applied to other 30); MEM uses CTRL CBV.
- Two CMRO2 versions: fully quantitative (Fig. 2, native and group; code `desc-CBV` CALC, `desc-orig` baseline) and BOLD-informed "semi-quantitative" (eq. 4: ΔR2' from BOLD with TE 30 ms and baseline R2'; Figs 3, 4, 5d; code `desc-semi-quant-corrected` CALC, `desc-semi-quant` MEM).
- Percent change is computed per subject and voxel, then median across subjects per voxel, then median across voxels (D_Fig2BD cell 11; E cell 13).
- Discordant = median voxel ΔBOLD and ΔCMRO2 of opposite sign, within the PLS BOLD mask (E cells 20, 22). n-ratio in code = median over voxels of voxel ΔCBF/ΔCMRO2; the alternative is ratio of medians (Fig. 2b text 6.5/3.1 = 2.1). E_Fig3 as committed has `whole_brain_masking = 'CBV_R2smask'` switched on (the S8D variant; mask = CBV and R2' below median + 2.5 x median absolute deviation); the paper's Fig. 3 uses the BOLD group mask (S8 legend, panel A), so GM mask is the main result and the other is a variant. DMN = Yeo 7-network DMN.
- Fig. 2d: PLS BSR > ±3, regions >1,000 connected voxels with nilearn connected_regions, fragments of the same Yeo network fused "upon visual inspection" (manual: open). Code: smoothing_fwhm 6, min_region_size 1000 (negative), 1200 (positive), cluster_threshold 10; negative clusters named AU1, AU2, SM1, SM2, DMN1-5; positive 8 ROIs from 12 clusters (2+3+5, 7+8+10 fused); negative 4+5 and 7+8 fused. Bars: seaborn median of subject medians, 95% CI, 2,000 bootstraps; significant when CI excludes zero; uncorrected.
- Fig. 4: conjunction = (MEM-neg ∧ CALC-pos) ∪ (MEM-pos ∧ CALC-neg) masks (F_Fig4_5 cells 43-47); medians over N=30; classes from sign(CMRO2)·sign(BOLD) in both tasks; S2H and the histogram use MEM-pos ∧ CALC-neg only. Baseline OEF: CTRL OEF, median across subjects; permutation test of medians, 2,000. T-tests against 0, one-sample (legend says "independent t-tests, two-sided"), FDR over 6 tests (code; text only says corrected for multiple comparisons).
- Fig. 5a/b: concordant and discordant voxels from CALC-CTRL (N=40) and MEM-CTRL (N=30) masks concatenated in the code, so a voxel significant in both tasks counts twice and can be in both classes; baseline maps CTRL, median across 40 subjects; code drops CMRO2>350 or OEF>1. Percentages 22/32/46: code's pie uses lengths of these tables (concatenated). Regression: mean-centred predictors, pingouin linear_regression with relimp (relative importance). Fig. 5b: median across voxels per subject, paired t-test; percent = median over subjects of (disc−conc)/conc.
- Fig. 5d: code uses the **30** subjects for both contrasts while the legend says CALC-CTRL medians across **40** (Methods/legend first, code variant); drops baseline CMRO2>300, OEF>1, zeros; ΔCBV part N=10, CALC only; semi-quantitative CMRO2 and OEF.
- Fig. 5c outside data: VENAT venous atlas and QSM (refs 68, 69; code files `VENAT_DensityMap.nii.gz`, `sub-yv98_ses-4088+4137_QSM_L2000-vsmv3_2mm.nii.gz`), permutation test 2,000, zeros (QSM) and negatives (VENAT) dropped. `data: with_inputs`. The text gives no identifiers beyond the references (the References section of the stored text is empty).
- Fig. 1c/Table 1: code B cell 10 mean over GM voxels (>0) per subject and condition in thresholded native space, then mean ± SD over all subject-condition values; legend says "subject average per condition".
- Davis validation (S7): α and M from CTRL data, median over Glasser ROIs, CBV = 0.8·CBF^α, venous CBV 0.7 x total, M = TE x R2'; β not stated for S7 in the supplement (Fig. 3a used β = 1.3): open.

### Findings and numbers to turn into claims
1. **Table 1** GM values over 40 subjects, all conditions: R2' 5.3±0.4, CBV 4.8±0.2 %, OEF 0.39±0.04, CBF 44.5±7.2, CMRO2 127.8±18.4 (tolerance = SD).
2. **Fig 2a** PLS first latent variable significant for BOLD, CBF, CBV (N=10), T2*, CMRO2, permutation P<0.001.
3. **Fig 2b** CALC-positive: ΔBOLD 0.37%, ΔCBF 6.5%, ΔCMRO2 3.1%, n 2.1.
4. **Fig 2b** CALC-negative: near-zero ΔCBF, ΔCMRO2 despite ΔBOLD −0.26% (70% of positive); S1/S5: CMRO2 0% full quantitative, +1.7% semi-quant vs CTRL (−0.6%, 0.7% vs REST).
5. **Fig 2c/Table S1** native CALC-CTRL: pos BOLD 0.70%, CBF baseline 46.5, +7.7%, +3.1 (P<0.001), CMRO2 124.0, +4.9%, +6.4 (P<0.001), OEF 0.37, −3.2%, −0.013 (P<0.001); neg BOLD −0.34%, CBF −1.9% n.s., CMRO2 −0.3% n.s., OEF 0.01% n.s.; df 39. Also no significant negative ΔCBV or ΔT2* (absence claim).
6. **Fig 2d** 8 positive and 9 negative clusters; CMRO2 significant positive in half (4 of 8) of positive, negative in none; SMN1 and SMN2 (auditory) negative BOLD with significant positive CMRO2; P<0.05 uncorrected.
7. **Fig S2c/Table S1** CALC-REST (N=30): pos BOLD 1.01%, CBF +10.0% (4.4, P<.001), CMRO2 +6.4% (6.5); neg BOLD −0.38%, CBF −2.6% (−1.2 (3.6), not marked n.s. in the table: main text says CALC-negative changes stayed nonsignificant, a discrepancy to note), CMRO2 −0.9% n.s. Larger than vs CTRL.
8. **Fig S2g/Table S1** MEM-CTRL (N=30): pos BOLD 0.51%, CBF +5.6% (2.6), CMRO2 +5.1% (6.4) P<.001; neg BOLD −0.35%, CBF −1.7% n.s., CMRO2 −1.1% n.s.
9. **Fig S1** GLM masks confirm near-zero: GLM CALC-neg BOLD −0.15%; vs REST CBF −1.41% vs −2.16% PLS, CMRO2 −0.59% vs −1.46%, BOLD −0.16% vs −0.35%.
10. **Fig S2h** conjunction MEM-pos ∧ CALC-neg: MEM BOLD 0.32%, CBF 5.94%, CMRO2 3.54%; CALC BOLD −0.29%, CBF −0.47%, CMRO2 1.68%.
11. **Fig S3a** CBF peak ROIs CALC-REST: main text −9% to +27%; S3 legend neg −5 to −10.5%, pos 12 to 29.5% (discrepancy); higher n-ratios for positive; 9 positive, 7 negative peaks, 5 mm spheres, atlasreader (text "5mm diameter", code kernel sphere 5 = radius).
12. **Fig S3b** pattern of negative CBF matches Shulman 1997 PET (outside data, visual); negative BOLD clusters larger than CBF ones. **S3c** OEF agreement with Hyder 2016 PET.
13. **Fig S3d** control study N=18 BOLD stable over 3-min blocks: 0.6/−0.46/0.34% vs 0.70/−0.34/0.51% main. **S3e** CBF stable over 6 min.
14. **Fig 3b/c** CALC-CTRL discordant: 31% positive, 66% negative; similar in DMN.
15. **Fig S4** CALC-REST 36%/52%; MEM-CTRL 12%/54%.
16. About 40% of significant voxels discordant overall (abstract/Discussion; quote from Discussion).
17. **Fig 3c** discordant voxels equally across BOLD amplitude quartiles and across the cortex (no spatial or amplitude preference).
18. **Fig 3d** concordant n-ratio 2.0 pos, 1.6 neg; discordant smaller ΔCBF than expected, similar BOLD amplitude.
19. **Fig S6** replication N=10: 40%/40% discordant, n 1.7/1.2 concordant; PLS LV1 CBF p=.03, CMRO2 p=.05 not significant.
20. **Fig S7** α=0.38, M=11.2±1% (N=40); Davis-based discordant 41% pos, 65% neg.
21. **Fig S8** control masks: discordant 11–29% pos, 68–78% neg.
22. **Fig 4a** 48% mixed, 35% concordant only, 18% discordant only; counts 1,943, 1,410, 723.
23. **Fig 4b** concordant-only n ~2 for both signs; discordant-only none; mixed canonical for positive, no significant CBF response for negative BOLD (Discussion), CMRO2 increase in both tasks.
24. **Fig 4c** baseline OEF concordant > mixed > discordant, P<0.001, 2,000 permutations.
25. **Fig 5a(i)** 22% discordant, 32% concordant, 46% not involved (text: 53% of GM voxels pooled).
26. **Fig 5a(ii)** baseline correlations: CBF r>0.32, OEF r>0.7, CBV r<−0.1, P<0.001, all voxel groups.
27. Baseline regressions: concordant F(3,21809)=72,070, 139.9+321.1·OEF+3.3·CBF+0.4·CBV, R²=0.91; discordant F(3,14544)=48,390, 128.1+309.2·OEF+3.2·CBF+1.3·CBV, R²=0.91; OEF >68%, CBF >28%, CBV >1% of variance; P<0.001. Lower baseline metabolism in discordant voxels (intercepts).
28. **Fig 5b** discordant vs concordant CBF −3.4%, OEF −5.7%, CBV +2.1%, paired t-test P<0.001.
29. **Fig 5c** lower QSM, higher venous density in discordant, P<0.001.
30. **Fig 5d** correlations: ΔCMRO2-ΔCBF conc 0.87, disc 0.48; ΔOEF disc 0.60, conc −0.41 (P<0.001); ΔCBV conc −0.07, disc −0.46 (N=10).
31. Task regressions: concordant F(2,21971)=67,980, ΔCBF 87%, ΔOEF 16% (sum 103, rounding or misprint: note), R²=0.86, 2.6+0.83·OEF+0.86·CBF; discordant F(2,14694)=39,320, ΔOEF 58%, ΔCBF 42%, R²=0.84, 1.2+1.1·OEF+0.88·CBF.

### Open details and readings to name
- CBF scaling 1.25 vs /0.75 (absolute values); PLS BOLD input scalar vs voxelwise baseline; n-ratio median of ratios vs ratio of medians; "about 40%" denominator (pooled significant voxels of CALC-CTRL; pooled over CALC and MEM = 22/(22+32); mean of pos and neg); pooling of CALC and MEM voxels in Fig. 5 (concatenated with duplicates as in code vs unique voxels, and how a voxel concordant in one and discordant in the other is classed); N 30 vs 40 in Fig. 5d; Fig. 2d cluster fusion by eye; cerebellum/GM group mask as threshold; Table 1 mean vs median averaging and whether subject-condition values or subject means are averaged; quartile evenness has no test (need descriptive rule from the figure); spatial distribution no test; OEF baseline version (`oef` maps) and outlier cut-offs found only in code; relative importance method (pingouin relimp, code only); S3a sphere diameter vs radius and the 9 of 15 peaks choice; multiple-comparison correction FDR from code; S7 β; S8 mask details; sensitivity of S3d/e "stable" (no test reported).

## 4. Errors and fixes
- A parallel `cat` of claims file and checker failed with a bwrap placeholder error (`.git/config.worktree.lock`); used Read instead.
- `pdftotext` and `fitz` absent: made a venv at `$TMPDIR/v`, installed pypdf, extracted the supplement.
- `gitlab.lrz.de` clone failed by connection timeout after 134 s; not retried or worked around. State it in the report.
- Long outputs were truncated in Bash; used Read on slim files.

## 5. Problem Solving
Reading is complete; the completeness gate passed (full text, Methods and supplement present). No user feedback so far beyond the initial request and system notes.

**Checks run:** `git status --short` at start showed only untracked sandbox placeholder dotfiles (.bashrc, .mcp.json, .idea, .vscode etc.), no edits. `claims_check.py` has **not** been run yet, as the claims file does not exist. No repository file was changed; only files under `$TMPDIR` were created.

## 6. All user messages
- One user message: the reader task for `epp-2025` quoted in section 1 (with attached git status and attribution reminder: commits would end with "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>", but I am told not to commit).
- Then the present request for this summary.

## 7. Pending Tasks
- Write `claims/epp-2025.yaml` with the opening comment and about 25 to 31 claims.
- Run the checker, fix quotes, confirm schema, no em dashes, no word "rather", no ": " inside plain scalars.
- Optionally look quickly at `$TMPDIR/code/slim/Replication_data_analyses.txt` (lines about 1489 on, and S8/native sections) and `qBOLD_fun.txt` (lines 340-430, Davis/α/M) for the S6 and S7 criteria.
- Final report.

## 8. Current Work
Just finished reading the paper, supplement and GitHub code; was about to draft the claims file.

## 9. Optional Next Step
Write `claims/epp-2025.yaml` ("Write the claims file as steps 1 to 4 of the Reader section say"), copying quotes exactly from `paper/10.1038-s41593-025-02132-9.txt` (watch ∆ vs Δ), using `inferred` for findings stated only in the supplement (Table S1, S1, S6-S8 numbers not in the main text), `depends_on` linking Fig. 3/4/5 claims to the PLS mask and discordance claims, and `data: with_inputs` for Fig. 5c and the PET comparisons. Then run `python tools/claims_check.py claims/epp-2025.yaml paper/10.1038-s41593-025-02132-9.txt` from the repo root, and report.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/696f96e4-e2dc-4990-ab5e-4e4eaf632db3.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

Reading is done except for exact wording. I'm re-opening the paper text so I can copy quotes exactly, along with the format files, and then I'll write the claims file.

**Agent calls Bash**

```bash
cd  sed -n 1,140p paper/10.1038-s41593-025-02132-9.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 140,370p paper/10.1038-s41593-025-02132-9.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 43,197p docs/protocol.md; sed -n 1,110p claims/fouke-2025.yaml; grep -n "> *60\|>60\|percchange.*nan" $TMPDIR/code/slim/{D_Fig2BD,D_Fig2C*,E_Fig3,F_Fig4_5,G_FigS2}.txt | cut -c1-200 | head -40
```

```
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/supp.txt | head -c 29000
```

```
=== PAGE 1
nature neuroscience
https://doi.org/10.1038/s41593-025-02132-9
Article
BOLD signal changes can oppose oxygen 
metabolism across the human cortex
In the format provided by the 
authors and unedited
Supplementary information
=== PAGE 2
Supplementary Information to 
 
BOLD signal changes can oppose oxygen metabolism across the human cortex 
by Epp et al. 
 
 
 
  
=== PAGE 3
METHODS (supplementary material only) 
[... 277 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 15,80p paper/10.1038-s41593-025-02132-9.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 15,80p paper/10.1038-s41593-025-02132-9.txt | tail -c +29001; sed -n 81,139p paper/10.1038-s41593-025-02132-9.txt | head -c 26000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 81,139p paper/10.1038-s41593-025-02132-9.txt | tail -c +26001; echo; echo =====; sed -n 140,200p paper/10.1038-s41593-025-02132-9.txt | head -c 22000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 140,370p paper/10.1038-s41593-025-02132-9.txt | tail -c +22001 | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code/slim; grep -n -i "quartile\|quantile\|qcut\|percentile" *.txt | cut -c1-240 | head -40; grep -n -i "davis\|beta" E_Fig3.txt Replication*.txt F_Fig4_5.txt A_pre*.txt| cut -c1-200 | head -30; grep -n "ttest\|fdr\|multiple" *.txt | cut -c1-220 | head -40; ls
```

```
D_Fig2BD.txt:98:		percentile threshold is used instead, where the percentile is
D_Fig2BD.txt:329:		## print interquartile range
D_Fig2BD.txt:330:		# First quartile (Q1) 
D_Fig2BD.txt:331:		Q1 = np.percentile(percchange_median_pos, 25, interpolation = 'midpoint') 
D_Fig2BD.txt:332:		# Third quartile (Q3) 
D_Fig2BD.txt:333:		Q3 = np.percentile(percchange_median_pos, 75, interpolation = 'midpoint') 
D_Fig2BD.txt:338:		## print interquartile range
D_Fig2BD.txt:339:		# First quartile (Q1) 
D_Fig2BD.txt:340:		Q1 = np.percentile(percchange_median_neg, 25, interpolation = 'midpoint') 
D_Fig2BD.txt:341:		# Third quartile (Q3) 
D_Fig2BD.txt:342:		Q3 = np.percentile(percchange_median_neg, 75, interpolation = 'midpoint') 
D_Fig2BD.txt:462:	# First quartile (Q1) 
D_Fig2BD.txt:463:	Q1 = np.percentile(baseline_median_pos, 25, interpolation = 'midpoint') 
D_Fig2BD.txt:464:	# Third quartile (Q3) 
D_Fig2BD.txt:465:	Q3 = np.percentile(baseline_median_pos, 75, interpolation = 'midpoint') 
D_Fig2BD.txt:469:	# First quartile (Q1) 
D_Fig2BD.txt:470:	Q1 = np.percentile(baseline_median_neg, 25, interpolation = 'midpoint') 
D_Fig2BD.txt:471:	# Third quartile (Q3) 
D_Fig2BD.txt:472:	Q3 = np.percentile(baseline_median_neg, 75, interpolation = 'midpoint') 
D_Fig2BD.txt:477:	# First quartile (Q1) 
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/slim; grep -n "QSM\|VENAT" F_Fig4_5.txt | cut -c1-200 | head -40; grep -n -i "shulman\|hyder\|sphere\|atlasreader" *.txt | cut -c1-200 | head; grep -n "^####\|^# \|^## " E_Fig3.txt | head -80; cd  git status --short | head; ls papers papers/datasets 2>/dev/null | grep -i epp; cat papers/datasets/epp-2025.yaml 2>/dev/null; python - <<'E'
import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d['properties'].get('claims',{}).get('items',{}),indent=0)[:5000])
E
```

```
526:### VENAT atlas: venous density
528:## first, coregister VENAT atlas to MNI space
529:VENAT_partial_volume = os.path.join(derivatives_dir, 'VENAT_PartialVolume.nii.gz')
530:VENAT_partial_volume_MNI2mm = os.path.join(derivatives_dir, 'VENAT_PartialVolume_MNI2mm.nii.gz')
531:! flirt -in {VENAT_partial_volume} -ref {VENAT_partial_volume} -applyisoxfm 2 -out {VENAT_partial_volume_MNI2mm}
532:VENAT_density = os.path.join(derivatives_dir,'VENAT_DensityMap.nii.gz') 
533:VENAT_density_MNI2mm = os.path.join(derivatives_dir, 'VENAT_DensityMap_MNI2mm.nii.gz')
534:! flirt -in {VENAT_density} -ref {VENAT_density} -applyisoxfm 2 -out {VENAT_density_MNI2mm}
535:! flirt -in {VENAT_density} -ref {MNI_2mm_brain} -out {VENAT_density_MNI2mm} -dof 6
536:							  title = ('VENAT partial volume'), cut_coords = (-30, -15, 0, 15, 30, 45, 60))
537:							  title = ('VENAT density'), cut_coords = (-30, -15, 0, 15, 30, 45, 60))
556:VENAT_density_MNI2mm = os.path.join(derivatives_dir, 'VENAT_DensityMap_MNI2mm.nii.gz')
559:VENAT_values_GM = (np.squeeze(masker_GM.fit_transform(VENAT_density_MNI2mm)))
561:VENAT_values_true = []
564:	VENAT_values_true.append(np.squeeze(masker.fit_transform(VENAT_density_MNI2mm)))
565:VENAT_values_true = np.array([item for sublist in VENAT_values_true for item in sublist])
566:VENAT_values_false = []
569:	VENAT_values_false.append(np.squeeze(masker.fit_transform(VENAT_density_MNI2mm)))
570:VENAT_values_false = np.array([item for sublist in VENAT_values_false for item in sublist])
572:VENAT_values_true[VENAT_values_true<0]=np.nan
[... 274 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/slim; sed -n 676,720p E_Fig3.txt | cut -c1-200; sed -n 2027,2122p Replication_data_analyses.txt | cut -c1-180; sed -n 2195,2225p Replication_data_analyses.txt|cut -c1-150; sed -n 118,200p G_FigS2.txt | cut -c1-200; python - <<'E'
import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d['$defs'])[:3000])
E
```

```
df_percchange_neg['ROI'] = np.concatenate((len(df_percchange_concordant_neg[par])*['concordant'], len(df_percchange_discordant_neg[par])*['discordant']), axis=0)
df_percchange_neg_melted = pd.melt(df_percchange_neg, id_vars='ROI')
#### [23] markdown
## Fig. 3C: BOLD quartiles: discordant/concordant voxels
#### [24] code
## add barplot: percentile BOLD false pos./neg##
perc25 = np.percentile(BOLD_percchange_median_pos, 25)
perc50 = np.percentile(BOLD_percchange_median_pos, 50)
perc75 = np.percentile(BOLD_percchange_median_pos, 75)
false_pos = BOLD_percchange_median_pos[CMRO2_percchange_median_pos<0]
correct_pos = BOLD_percchange_median_pos[CMRO2_percchange_median_pos>0]
BOLDpos = np.zeros((2,4))
BOLDpos[0,0] = len(correct_pos[correct_pos<perc25])
BOLDpos[0,1] = len(np.where(correct_pos[correct_pos<perc50]>perc25)[0])
BOLDpos[0,2] = len(np.where(correct_pos[correct_pos<perc75]>perc50)[0])
BOLDpos[0,3] = len(correct_pos[correct_pos>perc75])
BOLDpos[1,0] = len(false_pos[false_pos<perc25])
BOLDpos[1,1] = len(np.where(false_pos[false_pos<perc50]>perc25)[0])
BOLDpos[1,2] = len(np.where(false_pos[false_pos<perc75]>perc50)[0])
BOLDpos[1,3] =len(false_pos[false_pos>perc75])
[... 237 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/epp-2025.yaml <<'EOF'
# Claims for Epp et al. (2025), BOLD signal changes can oppose oxygen metabolism across the
# human cortex, Nature Neuroscience, on OpenNeuro ds004873.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-01, protocol as stated in docs/protocol.md (pilot-21).
#
# TEXT READ. The version of record, open access, full text as served by PubMed Central
# (PMC13156032, JATS, stored 2026-12-28), with its Results, legends, Discussion and Methods, and
# the Supplementary Information PDF (15 pages: supplementary methods, Table S1, Figures S1 to
# S8). The figures themselves were not viewed; what is said of them comes from the text, the
# legends and the code. The Reporting Summary was not supplied and no claim rests on it.
# The supplement's own methods paragraphs are headed "Fig. S2" and "Fig. S8" but describe
# Figures S3 and S7.
#
# CODE READ. https://github.com/NeuroenergeticsLab/two_modes_of_hemodynamics at commit
# 1b22c2cb03bab0d5cf70da6a45c4d720194dc523 (2025-12-12): notebooks for preprocessing, Figures 1
# to 5, Figures S2 and S3, the replication data and Figures S6 to S8, and the qBOLD functions.
# The older notebook of Figure 4 and 5 (F_Fig4) has stored outputs; those of its baseline
# regressions were seen, and they equal the numbers printed in the paper. The second repository
# named by the paper, https://gitlab.lrz.de/nmrm_lab/public_projects/mq-bold (MATLAB scripts that
# make the parameter maps), could not be reached and was not read.
# The dataset's files were not looked at, only its title and description on OpenNeuro.
#
# DATA THE PAPER USED
# Main study: 47 healthy adults enrolled, 7 excluded, 40 analysed (22 women, 18 men, 32.1 +- 9.2
# years), one session each, 3 T. Conditions: CALC (arithmetic), MEM (autobiographical memory),
# CTRL (low-level control) and REST. 30 subjects did all four; 10 did CALC and CTRL only, with a
# contrast-agent scan in each, which gives their change in blood volume. In the code the 30 are
# sub-p019 to sub-p055 and the 10 are sub-p058 to sub-p068 (numbers 58 to 61 and 63 to 68).
# Variables: BOLD fMRI (TR 1.2 s, TE 30 ms, 30-s blocks, four per condition); per condition T2*
# maps and pCASL blood flow (CBF, about 6 min); T2; blood volume (CBV) by DSC MRI during CTRL;
# hematocrit and arterial oxygen saturation. Derived: R2', oxygen extraction fraction (OEF) and
# oxygen metabolism (CMRO2).
# Control study: 18 adults (11 women, 7 men, 28.1 +- 4.8 years), BOLD only, CALC and MEM in 30-s
# and 3-min blocks.
# Replication study: 10 adults (5 women, 5 men, 31.8 +- 6.8 years), CALC and CTRL, matched voxel
# sizes, with the main study's group median CBV. In the code, sub-r070 to sub-r079.
#
# METHODS SHARED BY THE CRITERIA (each criterion cites them by letter)
# A. Group mask. MNI 2 mm; grey matter probability of at least 0.5, no cerebellum, and without
#    voxels in the lowest 15th percentile of temporal SNR in more than 66% of participants
#    (Methods, Artifact correction and GM masking; in the code the file
#    task-all_space-MNI152_res-2_SNR_YEO_group_mask).
# B. BOLD change. Percent change from the baseline condition, median over 20 volumes (24 s) per
#    block with the first 6 s of each block left out (Methods, PLS analysis). The code's
#    percent-change maps use each voxel's own median over baseline volumes (preprocessing
#    notebook). Its PLS input divides by one median over all voxels and baseline volumes
#    instead; the Methods do not say, so for PLS masks both are readings: voxelwise baseline,
#    and the code's single baseline.
# C. PLS masks. Mean-centred PLS (pyls), 3,000 permutations and 3,000 bootstraps (Methods), on
#    task and baseline; positive and negative masks are voxels with a bootstrap ratio (BSR)
#    beyond +2 or -2 in clusters of more than 30 voxels (legend of Fig. 2a), signed by the
#    design scores so that positive means task above baseline (Methods).
# D. CMRO2 = OEF x CBF x CaO2, CaO2 = 0.334 x Hct x 55.6 x O2sat; OEF = R2'/(c x CBV) with
#    small-vessel hematocrit 0.85 x Hct (Methods, equations 2 and 3). CALC uses CTRL CBV changed by
#    the 10 subjects' mean change in each of 360 Glasser regions; MEM uses CTRL CBV (Methods,
#    surrogate for CBV). Two versions: "full", with R2' measured in each condition (Fig. 2 and
#    Fig. S2), and "semi", with the task's R2' derived from baseline R2' and the BOLD change at TE
#    30 ms (equation 4; Fig. 3, and the code for Figs. 4 and 5d).
# E. CBF scaling. The Methods say CBF was "upscaled by 25%"; the code divides by 0.75, which is
#    a factor of 1.33. This changes absolute CBF and CMRO2, never percent changes, signs or
#    correlations. Readings where absolute values matter: factor 1.25 (Methods) and 1/0.75 (code).
# F. Percent change maps. Per subject and voxel, (task - baseline)/baseline; then the median over
#    subjects in each voxel (Methods, Other statistical analyses); then the median over voxels of
#    the mask (Results and legend of Fig. 2b; order from the Fig. 2 notebook).
# G. Native space. Masks from each subject's first-level GLM at z > 2.5 (6 mm smoothing, 100 s
#    high-pass, confounds CSF, WM, dvars, framewise displacement and six motion parameters),
#    within grey matter and without voxels with T2 > 90 ms, R2' > 9 per s, CBV > 10%, OEF > 0.9,
#    CBF > 90 or T2' > 90 ms (Methods; the code thresholds T2* at 90 ms where the text says T2',
#    a variant). The median over voxels per subject; paired two-sided t-test over subjects.
# H. Concordant and discordant. Within a PLS BOLD mask, a voxel is discordant when its median BOLD
#    change and its median CMRO2 change (semi) have opposite signs, and concordant when they
#    have the same sign (legend of Fig. 3, Fig. 3 notebook). Signs of BOLD are those of the median
#    change.
# I. n-ratio, percent CBF change over percent CMRO2 change. The code takes the median over voxels
#    of each voxel's ratio; the text's 6.5 and 3.1 give 2.1 as the ratio of the medians. Both are
#    readings.
# Tolerances are 10% of the reported value unless another reason is given.
schema_version: 2
paper: doi:10.1038/s41593-025-02132-9
claims:
- id: table1-gm-baseline-values
  statement: Averaged over grey matter, 40 subjects and all their conditions, R2' is 5.3 per s, CBV
    4.8%, OEF 0.39, CBF 44.5 ml/100g/min and CMRO2 127.8 umol/100g/min.
  source: Table 1; Results, first section, paragraph 2; Fig. 1c
  quote: Table 1 lists parameter and CMRO2 values averaged across all subjects and conditions.
  expected:
  - quantity: R2' in grey matter
    value: 5.3
    tolerance: 0.4
    unit: 1/s
  - quantity: CBV in grey matter
    value: 4.8
    tolerance: 0.2
    unit: percent of volume
  - quantity: OEF in grey matter
    value: 0.39
    tolerance: 0.04
    unit: ratio
  - quantity: CBF in grey matter
    value: 44.5
    tolerance: 7.2
    unit: ml/100g/min
  - quantity: CMRO2 in grey matter
    value: 127.8
    tolerance: 18.4
    unit: umol/100g/min
  criterion: >-
    Tolerances are the s.d. the table prints. For each subject and condition the parameter is
    averaged over grey matter voxels of the native space with the exclusions of method G, then over
    subjects. The Fig. 1 notebook takes the mean over voxels above zero and the mean and s.d. over
    all subject-condition values; the table's title allows averaging each subject's conditions
    first. Readings, subject-condition values (code) and subject means; CBF and CMRO2 under both
    scalings of method E. Reproduced when all five means are within tolerance under one reading.
- id: fig2a-pls-first-latent-variable
  statement: The first latent variable separating CALC from CTRL is significant in separate PLS
    analyses of BOLD, CBF, CBV (10 subjects), T2* and CMRO2.
  source: Fig. 2a and legend
  quote: of the first latent variable, which was significant in each analysis ... for BOLD, CBF, CBV
    ( N = 10), T2* and CMRO2 , respectively (permutation tests, P < 0.001)
  statistics:
  - test: permutation test of the first latent variable of each of five PLS analyses, 3,000
      permutations
    p: 0.001
    p_relation: "<"
    n: 40 subjects, 10 for CBV
  criterion: >-
    One mean-centred PLS per measure within the group mask (methods A to D; CMRO2 full; for BOLD
    both baselines of method B), CALC and CTRL of the same subjects. Reproduced when the first
    latent variable has permutation P < 0.001 in all five; partially reproduced when all five have
    P < 0.05 but not all P < 0.001, or when at least BOLD, CBF and CMRO2 have P < 0.001.
- id: fig2b-calc-positive-canonical
  statement: In the CALC-positive group mask the median changes against CTRL are canonical, BOLD
    0.37%, CBF 6.5% and CMRO2 3.1%, a ratio of CBF to CMRO2 change of 2.1.
  source: Results, Negative BOLD signal response does not indicate reduced oxygen metabolism,
    paragraph 1; Fig. 2b
  quote: "In CALC-positive masks, ∆CBF and ∆CMRO2 showed canonical amplitudes: ∆BOLD = 0.37%, ∆CBF =
    6.5%, ∆CMRO2 = 3.1%, n -ratio (∆CBF(%)/∆CMRO2 (%)) = 2.1"
  depends_on:
  - fig2a-pls-first-latent-variable
  expected:
  - quantity: median BOLD change, CALC-positive mask
    value: 0.37
    tolerance: 0.037
    unit: percent
  - quantity: median CBF change, CALC-positive mask
    value: 6.5
    tolerance: 0.65
    unit: percent
  - quantity: median CMRO2 change, CALC-positive mask
    value: 3.1
    tolerance: 0.31
    unit: percent
  - quantity: n-ratio, CALC-positive mask
    value: 2.1
    tolerance: 0.21
    unit: ratio
  criterion: >-
    40 subjects, CALC against CTRL, full CMRO2, methods A to D and F, n-ratio under both readings of
    method I. Reproduced when the four values are within tolerance under one reading. Partially
    reproduced when BOLD, CBF and CMRO2 changes are all positive and the n-ratio is above 1 (the
    paper's definition of canonical) but a value is outside tolerance.
- id: fig2b-calc-negative-near-zero
  statement: In the CALC-negative group mask median CBF and CMRO2 changes are near zero although
    BOLD falls by 0.26%, 70% of the positive amplitude.
  source: Results, Negative BOLD signal response does not indicate reduced oxygen metabolism,
    paragraph 1; Fig. 2b
  quote: CALC-negative masks showed near-zero ∆CBF and ∆CMRO2 , despite negative ∆BOLD reaching 70%
    of the positive amplitude (−0.26%).
  depends_on:
  - fig2a-pls-first-latent-variable
  expected:
  - quantity: median BOLD change, CALC-negative mask
    value: -0.26
    tolerance: 0.026
    unit: percent
  - quantity: negative BOLD amplitude over positive BOLD amplitude
    value: 70
    tolerance: 7
    unit: percent
  criterion: >-
    As fig2b-calc-positive-canonical, in the negative mask. The text gives no number for
    "near-zero"; the legend of Fig. S1 describes the same result as CBF decreases below 1% and
    CMRO2 changes around zero, and that of Fig. S5 gives a CMRO2 change of 0%. Near zero is
    taken as an absolute median change below 1% for both (for CMRO2 the 1% is carried over from CBF,
    as the paper sets no bound). Reproduced when the BOLD values are within tolerance and both
    changes are near zero; partially reproduced when the changes are near zero and BOLD is negative
    but outside tolerance.
- id: fig2c-native-calc-positive
  statement: In individual native-space CALC-positive masks CBF and CMRO2 rise significantly against
    CTRL (CBF +7.7%, 3.1 ml/100g/min; CMRO2 +4.9%, 6.4 umol/100g/min; BOLD +0.70%).
  source: Results, Negative BOLD signal response does not indicate reduced oxygen metabolism,
    paragraph 1; Fig. 2c; Table S1, row CALC-pos vs CTRL
  quote: confirming robust positive ∆CBF and ∆CMRO2 in CALC-positive masks
  statistics:
  - about: CBF, CALC against CTRL
    test: paired two-sided t-test, df = 39
    p: 0.001
    p_relation: "<"
    n: 40 subjects
  - about: CMRO2, CALC against CTRL
    test: paired two-sided t-test, df = 39
    p: 0.001
    p_relation: "<"
    n: 40 subjects
  expected:
  - quantity: BOLD change
    value: 0.70
    tolerance: 0.07
    unit: percent
  - quantity: CBF change
    value: 7.7
    tolerance: 0.77
    unit: percent
  - quantity: CBF change, absolute
    value: 3.1
    tolerance: 0.31
    unit: ml/100g/min
  - quantity: CMRO2 change
    value: 4.9
    tolerance: 0.49
    unit: percent
  - quantity: CMRO2 change, absolute
    value: 6.4
    tolerance: 0.64
    unit: umol/100g/min
  criterion: >-
    Method G on 40 subjects with full CMRO2 (method D). Table S1's title says mean and its note says
    median across subjects; both are readings. Absolute changes under both scalings of method E.
    The spread in Table S1 (3.2 and 7.7) is between subjects and would accept a change of zero, so
    the tolerance is 10%. Reproduced when both t-tests have P < 0.001 with a positive change and the
    values are within tolerance under one reading; partially reproduced when the tests hold and a
    value is outside tolerance.
- id: fig2c-native-calc-negative-none
  statement: In individual native-space CALC-negative masks neither CBF, CMRO2 nor OEF changes
    significantly against CTRL, although BOLD falls by 0.34%.
  source: Results, Negative BOLD signal response does not indicate reduced oxygen metabolism,
    paragraph 1; Fig. 2c; Table S1, row CALC-neg vs CTRL
  quote: with no significant response in CALC-negative masks across subjects (Fig. 2c )
  expected:
  - quantity: BOLD change
    value: -0.34
    tolerance: 0.034
    unit: percent
  criterion: >-
    Absence claim. Method G, paired two-sided t-tests over 40 subjects (df = 39), full CMRO2. Table
    S1 marks the three "n.s." without naming the level; the level taken is 0.05, the one the paper
    names for significance (legend of Fig. 2d). Reproduced when CBF, CMRO2 and OEF all have
    P >= 0.05; not reproduced when CBF or CMRO2 has P < 0.05. Report the sizes, which Table S1 gives
    as -1.9% (CBF), -0.3% (CMRO2) and 0.01% (OEF).
- id: fig2c-no-negative-cbv-t2star
  statement: In negative BOLD masks there is also no significant decrease of CBV or T2* across
    subjects.
  source: Results, Negative BOLD signal response does not indicate reduced oxygen metabolism,
    paragraph 1; Fig. 2c
  quote: However, no significant negative ∆CBF, ∆CBV, ∆T2* or ∆CMRO2 were found in negative ∆BOLD
    masks across subjects.
  criterion: >-
    Absence claim. Method G in CALC-negative masks, CALC against CTRL, paired two-sided t-tests, T2*
    over 40 subjects and CBV over the 10 with two contrast scans, level 0.05 as in
    fig2c-native-calc-negative-none. Reproduced when neither shows a decrease with P < 0.05. Report
    both sizes; the paper prints none. CBF and CMRO2 are judged in that other claim.
- id: tables1-oef-falls-calc-positive
  statement: In native-space CALC-positive masks OEF falls significantly against CTRL, by 0.013 or
    3.2%.
  source: Table S1, row CALC-pos vs CTRL
  inferred: Numbers and significance from Supplementary Table 1; no sentence of the paper states
    them.
  statistics:
  - test: paired two-sided t-test, df = 39
    p: 0.001
    p_relation: "<"
    n: 40 subjects
  expected:
  - quantity: OEF change, absolute
    value: -0.013
    tolerance: 0.0013
    unit: ratio
  - quantity: OEF change
    value: -3.2
    tolerance: 0.32
    unit: percent
  criterion: >-
    As fig2c-native-calc-positive, for OEF with the corrected CALC blood volume. Mean and median
    across subjects are both readings. Reproduced when P < 0.001 with a fall and both values are
    within tolerance under one reading; partially reproduced when only the test holds.
- id: fig2d-cluster-counts
  statement: Regional clustering of the BOLD response to CALC against CTRL gives eight clusters with
    positive and nine with negative BOLD changes.
  source: Results, Negative BOLD signal response does not indicate reduced oxygen metabolism, last
    paragraph; Fig. 2d(i)
  quote: Eight clusters showed positive ∆BOLD, and nine clusters showed negative ∆BOLD
  depends_on:
  - fig2a-pls-first-latent-variable
  expected:
  - quantity: positive BOLD clusters
    value: 8
    tolerance: 0
    unit: clusters
  - quantity: negative BOLD clusters
    value: 9
    tolerance: 0
    unit: clusters
  criterion: >-
    Counts, so the tolerance is zero. PLS BOLD map at BSR beyond +3 or -3, regions of more than
    1,000 connected voxels from Nilearn's region package, fragments of one Yeo network fused "upon
    visual inspection" (Methods, BOLD clusters). The fusion is open, as no rule is given. The Fig. 2
    notebook uses connected_regions with 6 mm smoothing and a minimum region size of 1,000 for
    negative and 1,200 for positive clusters (in the units of that function), and fuses 12
    positive regions to 8 (2+3+5 and 7+8+10) and two pairs of negative ones (4+5 and 7+8).
    Readings of the size, 1,000 voxels (Methods) and the code's values; readings of the fusion, the
    code's list where the regions match it, and fusing touching or neighbouring regions with the
    same dominant Yeo network. Reproduced when the counts are 8 and 9.
- id: fig2d-cmro2-in-clusters
  statement: CMRO2 rises significantly in half of the positive BOLD clusters and falls significantly
    in none of the negative clusters.
  source: Results, Negative BOLD signal response does not indicate reduced oxygen metabolism, last
    paragraph; Fig. 2d(ii)
  quote: Median ∆CMRO2 was significantly positive in half of the positive ∆BOLD clusters but
    negative in none of the negative clusters
  depends_on:
  - fig2d-cluster-counts
  expected:
  - quantity: share of positive clusters with a significant CMRO2 rise
    value: 50
    tolerance: 5
    unit: percent
  - quantity: negative clusters with a significant CMRO2 fall
    value: 0
    tolerance: 0
    unit: clusters
  criterion: >-
    For each cluster the median over voxels of each subject's percent CMRO2 change (full), then the
    median over 40 subjects with a 95% CI from 2,000 bootstraps; significant when the CI excludes
    zero, uncorrected (legend of Fig. 2d; Methods; Fig. 2 notebook). Under each clustering reading
    of fig2d-cluster-counts. Reproduced when half of the positive clusters are significantly
    positive (4 of 8) and no negative cluster is significantly negative; partially reproduced when
    only one of the two holds.
- id: fig2d-auditory-clusters-opposed
  statement: Two auditory clusters (SMN 1 and SMN 2) have negative BOLD and significantly positive
    CMRO2 changes.
  source: Results, Negative BOLD signal response does not indicate reduced oxygen metabolism, last
    paragraph; Fig. 2d(ii)
  quote: Notably, two auditory network clusters (SMN 1, SMN 2) with negative ∆BOLD had significant
    positive ∆CMRO2 .
  statistics:
  - test: 95% CI of the median from 2,000 bootstraps excludes zero
    p: 0.05
    p_relation: "<"
    n: 40 subjects
  depends_on:
  - fig2d-cluster-counts
  criterion: >-
    The two clusters are the negative BOLD clusters in auditory cortex of the somatomotor network,
    one in each hemisphere or as found (the code calls them AU1 and AU2). Same test as
    fig2d-cmro2-in-clusters. Reproduced when both have a CMRO2 median above zero with a CI that
    excludes zero; partially reproduced when one does.
- id: figs1-glm-masks-confirm
  statement: Masks from a second-level GLM instead of PLS also show near-zero median CBF and CMRO2
    changes in CALC-negative areas.
  source: Results, Negative BOLD signal response does not indicate reduced oxygen metabolism,
    paragraph 1; Fig. S1a,b
  quote: A second-level GLM model (Supplementary Fig. 1a,b ), instead of the PLS approach, confirmed
    near-zero changes of median ∆CBF and ∆CMRO2 in CALC-negative masks.
  expected:
  - quantity: BOLD change, CALC against CTRL, GLM negative mask
    value: -0.15
    tolerance: 0.015
    unit: percent
  - quantity: BOLD change, CALC against REST, GLM negative mask
    value: -0.16
    tolerance: 0.016
    unit: percent
  - quantity: CBF change, CALC against REST, GLM negative mask
    value: -1.41
    tolerance: 0.141
    unit: percent
  - quantity: CMRO2 change, CALC against REST, GLM negative mask
    value: -0.59
    tolerance: 0.059
    unit: percent
  criterion: >-
    Second-level GLM of the first-level contrasts of method G in MNI space, family-wise error
    corrected (Methods, General linear modeling), within the group mask; then method F with full
    CMRO2. The level of the correction is open; the standard 0.05 is used, one-sided per sign and
    two-sided as the readings. Numbers are from the legend of Fig. S1. Reproduced when against CTRL
    the CBF change is between -1% and +1% and CMRO2 within 1% of zero (see
    fig2b-calc-negative-near-zero) and the four values are within tolerance under one reading;
    partially reproduced when the near-zero result against CTRL holds and values against REST or of
    BOLD are outside tolerance.
- id: figs2c-calc-rest-positive
  statement: Against REST (30 subjects), native CALC-positive masks show significant rises of CBF
    (10.0%) and CMRO2 (6.4%), with BOLD at 1.01%, all larger than against CTRL.
  source: Results, Control analyses, paragraph 1; Fig. S2c; Table S1, row CALC-pos vs REST
  quote: CALC-positive and CALC-negative masks showed higher overall ∆BOLD, ∆T2*, ∆CBF and ∆CMRO2
    compared to CTRL
  statistics:
  - about: CBF, CALC against REST
    test: paired two-sided t-test, df = 29
    p: 0.001
    p_relation: "<"
    n: 30 subjects
  - about: CMRO2, CALC against REST
    test: paired two-sided t-test, df = 29
    p: 0.001
    p_relation: "<"
    n: 30 subjects
  depends_on:
  - fig2c-native-calc-positive
  expected:
  - quantity: BOLD change
    value: 1.01
    tolerance: 0.101
    unit: percent
  - quantity: CBF change
    value: 10.0
    tolerance: 1.0
    unit: percent
  - quantity: CMRO2 change
    value: 6.4
    tolerance: 0.64
    unit: percent
  criterion: >-
    Method G with REST as baseline, full CMRO2, mean and median across subjects as readings (see
    fig2c-native-calc-positive). "Higher than against CTRL" compares with that claim's 40-subject
    values, as Table S1 does; the same 30 subjects against CTRL are a variant. Reproduced when both
    tests have P < 0.001, the values are within tolerance and the three percent changes exceed those
    against CTRL; partially reproduced when the tests and the comparison hold only.
- id: figs2c-calc-rest-negative-none
  statement: Against REST, changes of CBF and CMRO2 in native CALC-negative masks are not
    significant.
  source: Results, Control analyses, paragraph 1; Fig. S2c; Table S1, row CALC-neg vs REST
  quote: but changes within CALC-negative masks remained nonsignificant (Supplementary Fig. 2c )
  criterion: >-
    Absence claim. Method G, CALC against REST, paired two-sided t-tests over 30 subjects (df = 29),
    level 0.05 as in fig2c-native-calc-negative-none. Reproduced when CBF and CMRO2 both have
    P >= 0.05. Report the sizes. The paper disagrees with itself here. Table S1 writes "n.s." for
    CMRO2 (-0.9%) but prints a value for CBF (-2.6%, -1.2 with s.d. 3.6) without "n.s." and
    without asterisks. The main text is followed; if CBF has P < 0.05 and CMRO2 does not, say that
    the table and not the text is matched.
- id: figs2g-mem-positive
  statement: Against CTRL (30 subjects), native MEM-positive masks show significant rises of CBF
    (5.6%) and CMRO2 (5.1%), with BOLD at 0.51%.
  source: Results, Control analyses, paragraph 1; Fig. S2g; Table S1, row MEM-pos vs CTRL
  quote: However, ∆CBF and ∆CMRO2 were significant only in the MEM-positive mask.
  statistics:
  - about: CBF, MEM against CTRL
    test: paired two-sided t-test, df = 29
    p: 0.001
    p_relation: "<"
    n: 30 subjects
  - about: CMRO2, MEM against CTRL
    test: paired two-sided t-test, df = 29
    p: 0.001
    p_relation: "<"
    n: 30 subjects
  expected:
  - quantity: BOLD change
    value: 0.51
    tolerance: 0.051
    unit: percent
  - quantity: CBF change
    value: 5.6
    tolerance: 0.56
    unit: percent
  - quantity: CMRO2 change
    value: 5.1
    tolerance: 0.51
    unit: percent
  criterion: >-
    Method G, MEM against CTRL, full CMRO2 with CTRL blood volume in both, mean and median across
    subjects as readings. Reproduced when both tests have P < 0.001 with a rise and the values are
    within tolerance under one reading; partially reproduced when only the tests hold.
- id: figs2g-mem-negative-none
  statement: In native MEM-negative masks CBF and CMRO2 do not change significantly, although BOLD
    falls by 0.35%.
  source: Results, Control analyses, paragraph 1; Fig. S2g; Table S1, row MEM-neg vs CTRL
  quote: However, ∆CBF and ∆CMRO2 were significant only in the MEM-positive mask.
  expected:
  - quantity: BOLD change
    value: -0.35
    tolerance: 0.035
    unit: percent
  criterion: >-
    Absence claim. Method G, MEM against CTRL, paired two-sided t-tests over 30 subjects (df = 29),
    level 0.05 as in fig2c-native-calc-negative-none. Reproduced when CBF and CMRO2 both have
    P >= 0.05. Report the sizes, which Table S1 gives as -1.7% and -1.1%.
- id: figs5-semiquantitative-calc-negative
  statement: With BOLD-informed CMRO2 the CALC-negative group masks still show no CMRO2 decrease;
    the median change is +1.7% against CTRL and +0.7% against REST, where the full approach gives
    0% and -0.6%.
  source: Fig. S5 and legend; Methods, Semiquantitative, BOLD-informed, CMRO2 estimation
  inferred: The numbers are in the legend of Supplementary Fig. 5; the main text says only that
    signal ranges and voxel distributions were very similar.
  depends_on:
  - fig2b-calc-negative-near-zero
  expected:
  - quantity: CMRO2 change (semi), CALC against CTRL, 40 subjects
    value: 1.7
    tolerance: 0.17
    unit: percent
  - quantity: CMRO2 change (semi), CALC against REST, 30 subjects
    value: 0.7
    tolerance: 0.07
    unit: percent
  - quantity: CMRO2 change (full), CALC against CTRL, 40 subjects
    value: 0
    tolerance: 0.5
    unit: percent
  - quantity: CMRO2 change (full), CALC against REST, 30 subjects
    value: -0.6
    tolerance: 0.06
    unit: percent
  criterion: >-
    Methods A to D and F in the CALC-negative BOLD masks of each contrast. The value of 0% is
    printed without decimals, so its tolerance is the rounding, 0.5. The legend of Fig. S1 gives
    -1.46% for what reads as the same quantity as the -0.6% (full, PLS mask, against REST), and
    -0.59% for the GLM mask; the two readings of the -0.6% are therefore the PLS and the GLM mask.
    Reproduced when all four values are within tolerance under one reading. Partially reproduced when
    both semi changes are above zero, and so show no decrease, but a value is outside tolerance.
- id: figs2h-conjunction-voxels
  statement: In voxels positive in MEM and negative in CALC, the positive BOLD change (0.32%) goes
    with canonical rises of CBF (5.94%) and CMRO2 (3.54%), while the negative one (-0.29%) goes
    with a weak CBF change (-0.47%) and a CMRO2 rise (1.68%).
  source: Results, Control analyses, paragraph 3; Fig. S2h
  quote: For positive ∆BOLD (0.32%), we observed a canonical increase in ∆CBF (5.94%) and ∆CMRO2
    (3.54%). However, in the same voxels, a negative ∆BOLD (−0.29%) was associated with a much
    weaker ∆CBF (−0.47%), resulting in a positive ∆CMRO2 (1.68%).
  expected:
  - quantity: BOLD change, MEM against CTRL
    value: 0.32
    tolerance: 0.032
    unit: percent
  - quantity: CBF change, MEM against CTRL
    value: 5.94
    tolerance: 0.594
    unit: percent
  - quantity: CMRO2 change, MEM against CTRL
    value: 3.54
    tolerance: 0.354
    unit: percent
  - quantity: BOLD change, CALC against CTRL
    value: -0.29
    tolerance: 0.029
    unit: percent
  - quantity: CBF change, CALC against CTRL
    value: -0.47
    tolerance: 0.047
    unit: percent
  - quantity: CMRO2 change, CALC against CTRL
    value: 1.68
    tolerance: 0.168
    unit: percent
  criterion: >-
    Voxels in both the MEM-positive and the CALC-negative PLS BOLD masks (methods A to C), method F
    for each task. Open details, with their readings. CMRO2 version, semi (used by the code for the
    conjunction voxels) and full (used for the other panels of Fig. S2). Subjects, the 30 with MEM
    for both tasks (legend of Fig. S2) and 40 for the CALC mask and values. Reproduced when the six
    values are within tolerance under one reading. Partially reproduced when MEM shows CBF above
    CMRO2 above zero, and CALC a CMRO2 rise with a CBF change smaller in size than in MEM.
- id: figs2f-mem-positive-in-dmn
  statement: Most MEM-positive voxels lie in the default mode network, which shows negative BOLD
    changes during CALC.
  source: Results, Control analyses, paragraph 3; Fig. S2f
  quote: Most MEM-positive voxels overlapped with the default mode network (DMN), which showed
    negative ∆BOLD during CALC (Supplementary Fig. 2f ).
  criterion: >-
    MEM-positive PLS BOLD mask against CTRL, 30 subjects (methods A to C), counted by the seven Yeo
    networks (legend of Fig. S2f). "Most" is read as more than half of the voxels that fall in a
    network; the legend's "primarily in the DMN" also allows the DMN as the largest share. The
    median CALC BOLD change over DMN voxels of the group mask must be below zero. Reproduced when
    both the DMN share exceeds half and that change is negative; partially reproduced when the DMN
    has only the largest share.
- id: figs3a-cbf-peak-range
  statement: In regions around the peaks of the CBF response, CBF changes from -9% to +27%, and
    regions with positive changes have higher n-ratios than those with negative changes.
  source: Results, Control analyses, paragraph 4; Fig. S3a
  quote: We found ∆CBF magnitudes ranging from −9% to +27%, with regions of positive ∆CBF showing
    higher n -ratios than those with negative ∆CBF (Supplementary Fig. 3a ).
  expected:
  - quantity: lowest median CBF change in a peak region
    value: -9
    tolerance: 0.9
    unit: percent
  - quantity: highest median CBF change in a peak region
    value: 27
    tolerance: 2.7
    unit: percent
  criterion: >-
    CALC against REST, 30 subjects. Peaks of the PLS map of CBF from atlasreader, nine of 15
    positive peaks with the highest values and all seven negative ones, a sphere around each,
    the median response per subject and then across subjects (supplementary methods; legend of Fig.
    S3a). Open details. The supplement says 5 mm diameter and the code makes spheres of 5 mm radius
    (Fig. S2 notebook; also a cluster extent of 100 voxels). The supplement ranks peaks by "highest
    positive values" without saying BSR or CBF change; both are readings. The CMRO2 version is semi
    in the code. The legend gives other ranges, -5 to -10.5% and 12 to 29.5%; the readings of the
    extremes are the text's -9 and +27 and the legend's -10.5 and +29.5, each within 10%.
    The n-ratio is the region's median CBF change over its median CMRO2 change (legend), and the
    median over positive regions must exceed that over negative regions; no test is reported.
    Reproduced when both extremes match under one reading and the n-ratio order holds; partially
    reproduced when one of the two holds.
- id: figs3b-negative-cbf-pattern-pet
  statement: The spatial pattern of CBF decreases during CALC matches the one found with PET in an
    earlier study.
  source: Results, Control analyses, paragraph 4; Fig. S3b
  quote: Moreover, the spatial pattern of negative ∆CBF during CALC matched that observed with PET
    from a different study (Supplementary Fig. 3b ).
  data: with_inputs
  criterion: >-
    The outside data are the pooled PET results of Shulman et al. (1997, J Cogn Neurosci 9,
    648-663, doi:10.1162/jocn.1997.9.5.648), which the paper shows as a reprinted figure; it names
    no archive of the maps. The paper's own map is the median CBF change, CALC against REST, 30
    subjects, below -2% and uncorrected. The comparison in the paper is by eye, with no measure or
    test. Judged, if the peak coordinates published by Shulman et al. are used, by whether the
    median CBF change is below zero at most of their decrease peaks; this measure is not the
    paper's and an outcome rests on it as an assumption.
- id: figs3b-cbf-decreases-more-localized
  statement: CBF decreases are more localized than BOLD decreases.
  source: Results, Control analyses, paragraph 4; legend of Fig. S3b
  quote: Notably, CBF decreases identified by PET and MRI were more localized than BOLD decreases
    and centered on peak regions.
  criterion: >-
    CALC against REST, 30 subjects, PLS maps of BOLD and CBF (methods A to C). The legend of Fig.
    S3b says that negative BOLD clusters are much larger than negative CBF clusters in DMN regions.
    Judged on the MRI data by the number of voxels with BSR below -2 in clusters of more than 30
    voxels, in the whole group mask and within the Yeo DMN. Reproduced when the CBF count is below
    the BOLD count in both; partially reproduced when in one. The PET part is not tested.
- id: figs3c-oef-homogeneity-pet
  statement: The homogeneity of MRI-derived baseline OEF across the cortex agrees with independent
    PET data.
  source: Results, Control analyses, paragraph 4; Fig. S3c
  quote: Additionally, we also validated the homogeneity of our MRI-derived OEF with independent PET
    data (Supplementary Fig. 3c ).
  data: with_inputs
  criterion: >-
    The outside data are the PET OEF values of Hyder et al. (2016, J Cereb Blood Flow Metab 36,
    903-916, doi:10.1177/0271678X15625349), shown in the paper as a reprinted figure; no archive is
    named. The paper's own values are REST OEF of 30 subjects in grey matter, without voxels beyond
    2.5 absolute deviations around the median of R2' and CBV (legend of Fig. S3c). Neither the text
    nor the legend gives a number, a measure of homogeneity or a test, so the claim can be judged
    only by description. A comparison of the mean and spread of regional OEF with those Hyder et al.
    print is the nearest test, and would rest on an assumption.
- id: figs3d-bold-stable-3min
  statement: In the control study (18 subjects, 3-min blocks) BOLD signals stay stable through the
    block, with amplitudes of 0.6% (CALC-positive), -0.46% (CALC-negative) and 0.34%
    (MEM-positive), comparable to the main study.
  source: Results, Control analyses, last paragraph; Fig. S3d
  quote: "BOLD signals remained stable without habituation or drift (Supplementary Fig. 3d ), with
    amplitude changes comparable to the main study (CALC-positive/negative/MEM-positive:
    0.6%/−0.46%/0.34% versus 0.70%/−0.34%/0.51%)."
  expected:
  - quantity: BOLD change, CALC-positive
    value: 0.6
    tolerance: 0.06
    unit: percent
  - quantity: BOLD change, CALC-negative
    value: -0.46
    tolerance: 0.046
    unit: percent
  - quantity: BOLD change, MEM-positive
    value: 0.34
    tolerance: 0.034
    unit: percent
  criterion: >-
    Median BOLD time courses in each subject's own first-level GLM areas (z > 2.5, native space,
    method G), averaged over 18 subjects, 3-min task and 1-min baseline blocks (legend of Fig. S3d).
    The paper reports no test of stability, and its legend says the signal peaks at the start and
    then settles at an elevated level. Open details, with their readings. The amplitude over the
    whole block after the first 6 s, or over the plateau after the initial peak; masks from the
    3-min or the 30-s blocks. Stability is described by the mean of the last minute against that of
    the middle minute. Reproduced when the three amplitudes are within tolerance under one reading
    and the last minute keeps the sign and at least 90% of the middle minute's amplitude (10% as
    the general tolerance) in all three areas; partially reproduced when one of these holds. No
    shared code for this panel was found.
- id: figs3e-cbf-stable-6min
  statement: CBF stays constant through the 6-min pCASL measurement in the task conditions and in
    CTRL.
  source: Results, Control analyses, last paragraph; Fig. S3e
  quote: Time-resolved pCASL analysis from the main study also showed constant CBF data throughout
    measurement blocks (Supplementary Fig. 3e ).
  criterion: >-
    Median CBF per label-control pair in CALC-positive, CALC-negative and MEM-positive BOLD areas
    during CTRL and during the task, averaged over subjects (40, and 30 for MEM; legend of Fig.
    S3e). The paper names no test or limit. Native or group masks are both allowed by the legend and
    are readings. Judged by the means of the first and second half of the measurement; reproduced
    when they differ by less than 10% in every area and condition (10% as the general tolerance,
    not the paper's). Needs the time-resolved pCASL series. No shared code for this panel was
    found.
- id: fig3c-discordant-shares-calc
  statement: For CALC against CTRL, 31% of voxels with significant positive BOLD changes and 66% of
    those with negative changes are discordant, with a CMRO2 change of the opposite sign.
  source: Results, High prevalence of discordant voxels among positive and negative BOLD responses,
    paragraph 3; Fig. 3c, pie charts
  quote: Discordant voxels account for 31% and 66% of positive and negative ∆BOLD, respectively
    (Fig. 3c , pie charts)
  depends_on:
  - fig2a-pls-first-latent-variable
  expected:
  - quantity: discordant share of positive BOLD voxels
    value: 31
    tolerance: 3.1
    unit: percent
  - quantity: discordant share of negative BOLD voxels
    value: 66
    tolerance: 6.6
    unit: percent
  criterion: >-
    Method H with 40 subjects, semi CMRO2, in the PLS BOLD mask (methods A to D), both baselines of
    method B for the mask. The Fig. 3 notebook as committed is switched to the additional CBV and R2'
    mask of Fig. S8d; the legend of Fig. S8 says that Fig. 3 uses the BOLD group mask alone, which
    is followed. Reproduced when both shares are within tolerance under one reading; partially
    reproduced when one is. Shares with full CMRO2 are a variant.
- id: fig3c-discordant-share-dmn
  statement: Within the default mode network the share of discordant voxels among those with negative
    BOLD changes is similar to that of the whole cortex.
  source: Results, High prevalence of discordant voxels among positive and negative BOLD responses,
    paragraph 3; Fig. 3c, pie chart "DMN only"
  quote: with a similar ratio of discordant negative ∆BOLD within the DMN (pie chart ‘DMN only‘)
  depends_on:
  - fig3c-discordant-shares-calc
  criterion: >-
    As fig3c-discordant-shares-calc, for negative voxels inside the DMN of the seven Yeo networks
    (code). The text prints no number for the DMN. Similar is read as within 10% of the cortex-wide
    share computed in the same run (the general tolerance). Reproduced when it is; partially
    reproduced when it is not but more than half of the DMN's negative voxels are discordant.
- id: fig3c-no-amplitude-preference
  statement: Discordant voxels occur equally from the lowest to the highest quartile of BOLD
    amplitude.
  source: Results, High prevalence of discordant voxels among positive and negative BOLD responses,
    paragraph 3; Fig. 3c, bar plots
  quote: occur equally among voxels from the lowest to highest quartile of BOLD signal amplitudes
    (Fig. 3c , bar plots)
  depends_on:
  - fig3c-discordant-shares-calc
  criterion: >-
    Separately for positive and negative voxels, quartiles of the median BOLD change over all voxels
    of that sign, and the number of discordant voxels in each (Fig. 3 notebook). The paper reports
    no test and no limit for "equally". Equal would be 25% of the discordant voxels per quartile;
    with the general 10% tolerance, 22.5 to 27.5%. Reproduced when all eight quartiles are inside
    it. Partially reproduced when they are not but every quartile holds discordant voxels and no
    quartile has more than twice the count of another of the same sign. Not reproduced otherwise.
    The limits are not the paper's; show the eight counts.
- id: fig3c-no-spatial-preference
  statement: Discordant voxels are spread across the cortex without spatial preference.
  source: Results, High prevalence of discordant voxels among positive and negative BOLD responses,
    paragraph 3; Fig. 3c, brain slices
  quote: Moreover, discordant voxels are spatially distributed across the cortex (Fig. 3c , brain
    slices)
  depends_on:
  - fig3c-discordant-shares-calc
  criterion: >-
    The paper shows slices and reports no measure or test. Described by the discordant share among
    significant voxels in each of the seven Yeo networks, as the paper uses those networks for its
    other localisation. Reproduced when discordant voxels occur in every network that holds
    significant voxels and in both hemispheres. The network shares are to be shown, as the legend's
    stronger wording, "neither spatial nor amplitude preference", would need them to be alike, and
    the paper gives no limit for that.
- id: figs4-discordant-shares-other-contrasts
  statement: Discordant voxels make up 36% of positive and 52% of negative BOLD voxels for CALC
    against REST, and 12% and 54% for MEM against CTRL.
  source: Results, High prevalence of discordant voxels among positive and negative BOLD responses,
    paragraph 3; Fig. S4a,b
  quote: amounting to 36%/52% of significant positive/negative ∆BOLD voxels in CALC versus REST and
    12%/54% in MEM versus CTRL
  expected:
  - quantity: discordant share of positive voxels, CALC against REST
    value: 36
    tolerance: 3.6
    unit: percent
  - quantity: discordant share of negative voxels, CALC against REST
    value: 52
    tolerance: 5.2
    unit: percent
  - quantity: discordant share of positive voxels, MEM against CTRL
    value: 12
    tolerance: 1.2
    unit: percent
  - quantity: discordant share of negative voxels, MEM against CTRL
    value: 54
    tolerance: 5.4
    unit: percent
  criterion: >-
    As fig3c-discordant-shares-calc with each contrast's own PLS BOLD mask and 30 subjects (legend
    of Fig. S4). Reproduced when the four shares are within tolerance; partially reproduced when at
    least two are.
- id: abstract-forty-percent-discordant
  statement: About 40% of voxels with significant BOLD changes show an opposite change of oxygen
    metabolism.
  source: Discussion, paragraph 1; also the abstract
  quote: we found that approximately 40% of brain voxels with significant ∆BOLD exhibited opposing
    changes in oxygen metabolism
  depends_on:
  - fig3c-discordant-shares-calc
  - figs4-discordant-shares-other-contrasts
  expected:
  - quantity: discordant share of significant BOLD voxels
    value: 40
    tolerance: 4
    unit: percent
  criterion: >-
    The paper does not say what forms the 40%. Readings, each from method H. (a) all positive and
    negative voxels of CALC against CTRL pooled, 40 subjects; (b) voxels of CALC against CTRL and
    MEM against CTRL together, as in Fig. 5a, where 22% discordant and 32% concordant of grey matter
    give 41%; (c) the mean over the three contrasts of each one's pooled share. Reproduced when one
    reading is within tolerance; say which.
- id: fig3d-concordant-n-ratios
  statement: Concordant voxels show a canonical response, with n-ratios of 2.0 for positive and 1.6
    for negative BOLD changes.
  source: Results, High prevalence of discordant voxels among positive and negative BOLD responses,
    paragraph 4; Fig. 3d
  quote: n -ratio 2.0 for positive, 1.6 for negative ∆BOLD; Fig. 3d
  depends_on:
  - fig3c-discordant-shares-calc
  expected:
  - quantity: n-ratio, concordant positive voxels
    value: 2.0
    tolerance: 0.2
    unit: ratio
  - quantity: n-ratio, concordant negative voxels
    value: 1.6
    tolerance: 0.16
    unit: ratio
  criterion: >-
    Concordant voxels of fig3c-discordant-shares-calc, n-ratio under both readings of method I.
    Reproduced when both values are within tolerance under one reading; partially reproduced when
    both exceed 1 (the paper's definition of canonical) but one is outside tolerance.
- id: fig3d-discordant-small-cbf
  statement: Discordant voxels have smaller CBF changes than a canonical response would give,
    although their BOLD amplitudes are like those of concordant voxels.
  source: Results, High prevalence of discordant voxels among positive and negative BOLD responses,
    paragraph 4; Fig. 3d and legend
  quote: Discordant voxels, however, show ∆BOLD opposite to their metabolic response and lower than
    expected ∆CBF (Fig. 3d , violet bars).
  depends_on:
  - fig3c-discordant-shares-calc
  criterion: >-
    No test is reported. "Lower than expected" refers to the canonical response, which concordant
    voxels show. For each BOLD sign, the median over voxels of the CBF change, taken in the direction
    of the BOLD change, must be smaller in discordant than in concordant voxels. The legend calls
    the BOLD amplitude distributions similar; no limit is given, and the medians are compared with
    the general 10% tolerance. Reproduced when the CBF order holds for both signs and the BOLD
    medians of discordant voxels are within 10% of those of concordant voxels; partially reproduced
    when only the CBF order holds.
- id: figs6-replication-discordant
  statement: In the replication study (10 subjects, matched voxel sizes) 40% of voxels with positive
    and 40% with negative BOLD changes are discordant.
  source: Results, High prevalence of discordant voxels among positive and negative BOLD responses,
    paragraph 5; Discussion, Validation of discordant hemodynamics, paragraph 2; Fig. S6b
  quote: 40% of all voxels with either significant positive or negative ∆BOLD were classified as
    discordant
  expected:
  - quantity: discordant share of positive BOLD voxels
    value: 40
    tolerance: 4
    unit: percent
  - quantity: discordant share of negative BOLD voxels
    value: 40
    tolerance: 4
    unit: percent
  criterion: >-
    Method H on CALC against CTRL in the replication subjects, with their own PLS BOLD mask, semi
    CMRO2 and the main study's group median CBV per condition (Methods, Replication study;
    replication notebook). That notebook also drops voxels with CBF or CMRO2 changes beyond 60% in a
    subject, which the Methods do not mention, and for some subjects sets hematocrit to 38 and
    saturation to 98, which cancels in percent changes of CMRO2. Main result without the 60% limit;
    the code's limit is a variant. Reproduced when both shares are within tolerance; partially
    reproduced when one is.
- id: figs6-replication-n-ratios
  statement: In the replication study concordant voxels again have n-ratios above 1, 1.7 for
    positive and 1.2 for negative BOLD changes.
  source: Discussion, Validation of discordant hemodynamics using the Davis model and replication
    data, paragraph 2; Fig. S6b
  quote: "we again found an n- ratio > 1 for concordant voxels (BOLD pos/neg: 1.7/1.2)"
  depends_on:
  - figs6-replication-discordant
  expected:
  - quantity: n-ratio, concordant positive voxels
    value: 1.7
    tolerance: 0.17
    unit: ratio
  - quantity: n-ratio, concordant negative voxels
    value: 1.2
    tolerance: 0.12
    unit: ratio
  criterion: >-
    As fig3d-concordant-n-ratios, on the voxels of figs6-replication-discordant. Reproduced when
    both values are within tolerance under one reading of method I; partially reproduced when both
    exceed 1 but one is outside tolerance.
- id: figs6-replication-pls
  statement: In the replication study the first latent variable of the PLS of CALC against CTRL is
    significant for CBF and not for CMRO2.
  source: Fig. S6a and legend
  inferred: Stated only in the legend of Supplementary Fig. 6a, which gives p = .03 for CBF and
    p = .05, not significant, for CMRO2; the main text does not mention it.
  statistics:
  - about: CBF, first latent variable
    test: permutation test, 3,000 permutations
    p: 0.03
    n: 10 subjects
  - about: CMRO2, first latent variable
    test: permutation test, 3,000 permutations
    p: 0.05
    n: 10 subjects
  criterion: >-
    Method C on the 10 replication subjects, with full CMRO2 (the replication notebook's PLS input).
    Reproduced when CBF has P < 0.05 and CMRO2 has P >= 0.05; partially reproduced when CBF has
    P < 0.05 and CMRO2 too. The CMRO2 value sits at the level, and permutation P values vary between
    runs, so the seed and the spread over several seeds are to be given.
- id: figs7-davis-parameters
  statement: Measured in the 40 subjects, the Davis model's parameters are alpha 0.38 and M 11.2%.
  source: Results, High prevalence of discordant voxels among positive and negative BOLD responses,
    last paragraph; supplementary methods, paragraph headed Fig. S8
  quote: The average values were α = 0.38 and M = 11.2 ± 1% ( N = 40).
  expected:
  - quantity: alpha
    value: 0.38
    tolerance: 0.038
    unit: exponent
  - quantity: M
    value: 11.2
    tolerance: 1.0
    unit: percent
  criterion: >-
    The tolerance of M is the paper's 1%, read as percentage points. CTRL data in native space.
    Alpha solves CBV = 0.8 x CBF^alpha with venous CBV as 0.7 of the total, from median values of
    the Glasser regions; M = TE x R2' with R2' from venous CBV, one per subject, then the mean
    (supplementary methods). The code takes M as the median over voxels of TE x R2', in percent, and
    alpha as the median. CBF under both scalings of method E. Reproduced when both values are within
    tolerance under one reading; partially reproduced when one is.
- id: figs7-davis-discordant
  statement: With CMRO2 computed from the Davis model instead of Fick's principle the shares of
    discordant voxels are similar, 41% of positive and 65% of negative BOLD voxels.
  source: Discussion, Validation of discordant hemodynamics using the Davis model and replication
    data, paragraph 1; Fig. S7 and legend
  quote: yielding a similar percentage and regional distribution of discordant voxels, along with
    comparable CMRO2 responses (Supplementary Fig. 7 )
  depends_on:
  - figs7-davis-parameters
  - fig3c-discordant-shares-calc
  expected:
  - quantity: discordant share of positive BOLD voxels
    value: 41
    tolerance: 4.1
    unit: percent
  - quantity: discordant share of negative BOLD voxels
    value: 65
    tolerance: 6.5
    unit: percent
  criterion: >-
    Method H with the task's CMRO2 from equation 5, the group alpha and each subject's M of
    figs7-davis-parameters, BOLD and CBF changes per voxel, calculated in native space and then
    normalised (replication notebook). Beta is not given for this figure in the text; the code
    uses 1.3, the value of Fig. 3a. The numbers are in the legend of Fig. S7. Reproduced when both
    shares are within tolerance; partially reproduced when one is.
- id: figs8-control-masks
  statement: Discordant voxels remain with masks based on CBF, on CMRO2, or without highly vascular
    voxels, at 11 to 29% of positive and 68 to 78% of negative BOLD voxels.
  source: Discussion, Validation of discordant hemodynamics using the Davis model and replication
    data, paragraph 2; Fig. S8b-d
  quote: All control analyses confirmed the presence of discordant voxels, with both positive
    (11–29%) and negative (68–78%) ΔBOLD values.
  depends_on:
  - fig3c-discordant-shares-calc
  criterion: >-
    Method H, CALC against CTRL, 40 subjects, semi CMRO2, in three other masks (legend of Fig. S8).
    (b) the PLS mask of CBF and (c) that of CMRO2, BSR beyond 2 in clusters of more than 30 voxels
    (Fig. 3 notebook); (d) the BOLD mask without voxels of high R2' and CBV, in the code those above
    the group median plus 2.5 median absolute deviations. The CMRO2 mask's version is not stated, so
    full and semi are readings. The holds are 9.9 to 31.9% for positive and 61.2 to 85.8% for
    negative voxels, the ranges widened by 10% of each bound. Reproduced when all six shares are
    inside; partially reproduced when those of two of the three masks are.
- id: fig4a-voxel-classes
  statement: Of the voxels that respond with opposite BOLD signs in CALC and MEM, 48% are mixed
    (concordant in one task, discordant in the other), 35% concordant in both and 18% discordant in
    both.
  source: Results, Mixed voxels switch between concordant and discordant BOLD responses across
    tasks; Fig. 4a(iii)
  quote: The pie chart illustrates that most voxels (48%) were ‘mixed‘, and 35% and 18% were
    consistently concordant or discordant, respectively.
  expected:
  - quantity: mixed voxels
    value: 48
    tolerance: 4.8
    unit: percent
  - quantity: concordant only voxels
    value: 35
    tolerance: 3.5
    unit: percent
  - quantity: discordant only voxels
    value: 18
    tolerance: 1.8
    unit: percent
  criterion: >-
    30 subjects, semi CMRO2, method H in each task against CTRL. Conjunction voxels are those in the
    PLS BOLD masks of both tasks with opposite signs. The Fig. 4 legend ("both positive and negative
    changes") and the code take both directions, MEM-positive with CALC-negative and MEM-negative
    with CALC-positive; the Results refer to the mask of Fig. S2h, which is only the first. Both are
    readings. The CALC mask may come from 30 or 40 subjects, also readings. The legend counts 1,943
    mixed, 1,410 concordant only and 723 discordant only voxels. Reproduced when the three shares are
    within tolerance under one reading; partially reproduced when mixed voxels are the largest and
    discordant only the smallest class. Give the counts.
- id: fig4b-concordant-only-canonical
  statement: Voxels concordant in both tasks have an n-ratio of about 2 whatever the BOLD sign or
    the task.
  source: Results, Mixed voxels switch between concordant and discordant BOLD responses across
    tasks; Fig. 4b(ii)
  quote: ‘Concordant only’ voxels showed canonical hemodynamic responses ( n -ratio ~2) regardless
    of BOLD sign or task (yellow/turquoise bars)
  depends_on:
  - fig4a-voxel-classes
  expected:
  - quantity: n-ratio, positive BOLD
    value: 2
    tolerance: 0.5
    unit: ratio
  - quantity: n-ratio, negative BOLD
    value: 2
    tolerance: 0.5
    unit: ratio
  criterion: >-
    The value is printed as "~2", without decimals, so the tolerance is its rounding, 0.5. Over the
    concordant only voxels of fig4a-voxel-classes, the n-ratio of the positive and of the negative
    BOLD response (each voxel's task with that sign), under both readings of method I. Reproduced
    when both are within tolerance under one reading and CBF and CMRO2 changes have the sign of
    BOLD; partially reproduced when both exceed 1.
- id: fig4b-discordant-only-not-canonical
  statement: Voxels discordant in both tasks lack a canonical response for either BOLD sign.
  source: Results, Mixed voxels switch between concordant and discordant BOLD responses across
    tasks; Fig. 4b(iv)
  quote: ‘discordant only’ voxels lacked canonical responses for either direction (violet/lilac
    bars)
  depends_on:
  - fig4a-voxel-classes
  criterion: >-
    Canonical means a CBF change that exceeds the CMRO2 change, in the direction of BOLD (Results,
    first section). By definition these voxels have CMRO2 changes opposite to BOLD, so what is tested
    is CBF. Over the discordant only voxels, the median CBF change in the direction of the BOLD
    change, for each sign, compared with that of the concordant only voxels. Reproduced when for both
    signs it is smaller than in concordant only voxels and the n-ratio (method I) is below 1;
    partially reproduced when for one sign.
- id: fig4b-mixed-voxels-cbf
  statement: Mixed voxels show a canonical response when BOLD rises, and no significant CBF response
    when BOLD falls.
  source: Discussion, Validation of discordant hemodynamics using the Davis model and replication
    data, paragraph 2; Fig. 4b(iii)
  quote: The largest group, labeled ‘mixed’ voxels, showed a canonical hemodynamic response for
    positive ∆BOLD (Fig. 4b (iii), red) but lacked a significant CBF response for negative ∆BOLD
    (Fig. 4b (iii), orange).
  depends_on:
  - fig4a-voxel-classes
  criterion: >-
    Partly an absence claim. Over the mixed voxels, the median change per voxel over 30 subjects.
    The legend of Fig. 4b names two-sided "independent t-tests" against zero, corrected for
    multiple comparisons; the code runs one-sample t-tests over voxels for BOLD, CBF and CMRO2 of
    each sign and corrects the six P values of a class by false discovery rate, level 0.05.
    Reproduced when the positive response has an n-ratio above 1 with CBF and CMRO2 above zero, and
    the CBF change of the negative response has a corrected P >= 0.05. Partially reproduced when the
    first holds and the second does not. Give the size of the CBF change; neighbouring voxels are
    not independent, so the test over voxels finds very small changes.
- id: fig4b-mixed-voxels-cmro2-rises
  statement: In mixed voxels CMRO2 rises significantly, and to a similar extent, both when BOLD
    rises and when it falls.
  source: Discussion, Validation of discordant hemodynamics using the Davis model and replication
    data, paragraph 2; Fig. 4b(iii)
  quote: despite both tasks indicating a significant increase in ∆CMRO2 of similar magnitude in
    those voxels (Fig. 4b )(iii)
  depends_on:
  - fig4a-voxel-classes
  criterion: >-
    Test as in fig4b-mixed-voxels-cbf, for CMRO2 of the positive and the negative BOLD response.
    "Similar magnitude" has no number or test; it is read with the general 10% tolerance on the two
    medians over voxels. Reproduced when both changes are above zero with corrected P < 0.05 and the
    medians are within 10% of each other; partially reproduced when only the two rises hold. The
    text pools mixed voxels of both kinds (discordant for the negative or for the positive BOLD
    change); show them apart as well.
- id: fig4c-baseline-oef-order
  statement: Baseline OEF is highest in voxels concordant in both tasks, intermediate in mixed
    voxels and lowest in voxels discordant in both.
  source: Results, Mixed voxels switch between concordant and discordant BOLD responses across
    tasks; Fig. 4c
  quote: baseline OEF was lowest in ‘discordant only’ voxels, intermediate in ‘mixed’ and highest in
    ‘concordant only’ voxels (Fig. 4c )
  statistics:
  - about: concordant only against mixed voxels, and discordant only against mixed voxels
    test: independent-sample two-sided permutation test on the medians, 2,000 permutations
    p: 0.001
    p_relation: "<"
    n: 1,410 concordant only, 1,943 mixed and 723 discordant only voxels
  depends_on:
  - fig4a-voxel-classes
  criterion: >-
    CTRL OEF, median over the 30 subjects in each voxel, compared between the classes of
    fig4a-voxel-classes by the legend's permutation test (the difference of medians, two-sided,
    2,000 permutations). Reproduced when the medians are ordered concordant only, mixed, discordant
    only and both tests have P < 0.001 (with 2,000 permutations the smallest two-sided P is about
    0.001, so a result at that floor counts). Partially reproduced when the order holds and only one
    test does.
- id: fig5a-task-involved-shares
  statement: Over both tasks, 22% of grey matter voxels are discordant, 32% concordant and 46% not
    significantly involved.
  source: Fig. 5a(i) and legend; Results, Baseline OEF predicts different hemodynamic response types,
    paragraph 1
  quote: Across all task conditions, 22% of all GM voxels showed discordant and 32% showed
    concordant responses, and 46% were not significantly involved in any task
  expected:
  - quantity: discordant voxels
    value: 22
    tolerance: 2.2
    unit: percent of grey matter voxels
  - quantity: concordant voxels
    value: 32
    tolerance: 3.2
    unit: percent of grey matter voxels
  - quantity: voxels in no task
    value: 46
    tolerance: 4.6
    unit: percent of grey matter voxels
  criterion: >-
    Voxels of the PLS BOLD masks of CALC against CTRL (40 subjects) and MEM against CTRL (30),
    sorted by method H, as shares of the group mask. The text says that 53% of grey matter voxels
    are significant in either task. Open detail, how a voxel significant in both tasks counts. In
    the code the two tasks' voxel lists are joined, so that such a voxel counts twice and can be
    both concordant and discordant, and the three parts are divided by their sum. Readings. (a) the
    code's joined lists; (b) each voxel once, with a voxel discordant in any task called discordant;
    (c) each voxel once, with a voxel concordant in any task called concordant. Reproduced when the
    three shares are within tolerance under one reading.
- id: fig5a-baseline-correlations
  statement: At baseline CMRO2 correlates across voxels moderately with CBF, strongly with OEF and
    weakly and negatively with CBV, in concordant, discordant and uninvolved voxels alike.
  source: Fig. 5a(ii) and legend
  quote: during baseline, CMRO2 and CBF show a moderate correlation (Pearson’s r > 0.32, P < 0.001),
    CMRO2 and OEF are highly correlated ( r > 0.7, P < 0.001), and CMRO2 and CBV show a weak
    negative correlation ( r < −0.1, P < 0.001) across all groups of voxels
  statistics:
  - about: CMRO2 with CBF, each voxel group
    test: Pearson correlation
    statistic: r > 0.32
    p: 0.001
    p_relation: "<"
  - about: CMRO2 with OEF, each voxel group
    test: Pearson correlation
    statistic: r > 0.7
    p: 0.001
    p_relation: "<"
  - about: CMRO2 with CBV, each voxel group
    test: Pearson correlation
    statistic: r < -0.1
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig5a-task-involved-shares
  criterion: >-
    CTRL maps, median over 40 subjects per voxel, full CMRO2, Pearson's r over voxels in each of the
    three groups of fig5a-task-involved-shares and its readings. The code also drops voxels with
    CMRO2 above 350 or OEF above 1, which the text does not mention and which can change r; with and
    without this are readings. The bounds are widened by 10%. Reproduced when in every group r is
    above 0.288 for CBF, above 0.63 for OEF and below -0.09 for CBV, each with P < 0.001; partially
    reproduced when two of the three hold in every group.
- id: fig5-baseline-regression-concordant
  statement: In concordant voxels a linear model of baseline CMRO2 on OEF, CBF and CBV explains 91%
    of the variance.
  source: Results, Baseline OEF predicts different hemodynamic response types, paragraph 1
  quote: "concordant model: F (3,21,809) = 72,070, P < 0.001, CMRO2 = 139.9 + 321.1 × OEF + 3.3 ×
    CBF + 0.4 × CBV + e , R 2 = 0.91"
  statistics:
  - about: whole model
    test: multiple linear regression
    statistic: F(3, 21809) = 72,070
    p: 0.001
    p_relation: "<"
    n: concordant voxels
  - about: each of the three coefficients
    test: multiple linear regression
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig5a-task-involved-shares
  expected:
  - quantity: R squared
    value: 0.91
    tolerance: 0.091
    unit: ratio
  - quantity: intercept
    value: 139.9
    tolerance: 13.99
    unit: umol/100g/min
  - quantity: coefficient of OEF
    value: 321.1
    tolerance: 32.11
    unit: umol/100g/min per unit OEF
  - quantity: coefficient of CBF
    value: 3.3
    tolerance: 0.33
    unit: umol per ml
  - quantity: coefficient of CBV
    value: 0.4
    tolerance: 0.05
    unit: umol/100g/min per percent
  criterion: >-
    Ordinary least squares over concordant voxels on mean-centred predictors (Results), on the CTRL
    maps and under the voxel and outlier readings of fig5a-baseline-correlations, and both scalings
    of method E, which move the intercept and the OEF coefficient. The CBV coefficient is printed
    with one digit, so its tolerance is the rounding. Reproduced when all values are within
    tolerance under one reading; partially reproduced when R squared and the OEF and CBF
    coefficients are. The residual degrees of freedom show which reading of the voxels is the
    paper's.
- id: fig5-baseline-regression-discordant
  statement: In discordant voxels the same model of baseline CMRO2 has similar parameters and also
    explains 91% of the variance.
  source: Results, Baseline OEF predicts different hemodynamic response types, paragraph 1
  quote: "discordant model: F (3,14,544) = 48,390, P < 0.001, CMRO2 = 128.1 + 309.2 × OEF + 3.2 ×
    CBF + 1.3 × CBV + e ; R 2 = 0.91"
  statistics:
  - about: whole model
    test: multiple linear regression
    statistic: F(3, 14544) = 48,390
    p: 0.001
    p_relation: "<"
    n: discordant voxels
  - about: each of the three coefficients
    test: multiple linear regression
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig5a-task-involved-shares
  expected:
  - quantity: R squared
    value: 0.91
    tolerance: 0.091
    unit: ratio
  - quantity: intercept
    value: 128.1
    tolerance: 12.81
    unit: umol/100g/min
  - quantity: coefficient of OEF
    value: 309.2
    tolerance: 30.92
    unit: umol/100g/min per unit OEF
  - quantity: coefficient of CBF
    value: 3.2
    tolerance: 0.32
    unit: umol per ml
  - quantity: coefficient of CBV
    value: 1.3
    tolerance: 0.13
    unit: umol/100g/min per percent
  criterion: >-
    As fig5-baseline-regression-concordant, over discordant voxels, with the same readings.
    Reproduced when all values are within tolerance under one reading; partially reproduced when R
    squared and the OEF and CBF coefficients are.
- id: fig5-baseline-oef-dominates
  statement: Baseline OEF accounts for more than 68% of the explained variance of baseline CMRO2,
    CBF for more than 28% and CBV for more than 1%.
  source: Results, Baseline OEF predicts different hemodynamic response types, paragraph 1
  quote: showed that baseline OEF accounted for >68% of CMRO2 variance, followed by CBF (>28%) and
    CBV (>1%)
  depends_on:
  - fig5-baseline-regression-concordant
  - fig5-baseline-regression-discordant
  criterion: >-
    The text does not say how variance is shared between correlated predictors. The code uses the
    relative importance of pingouin's linear_regression (relimp, in percent of R squared), which is
    followed. The text gives one bound for both models, read as the lower of the two. With the bounds
    widened by 10%, in each model OEF must be above 61.2%, CBF above 25.2% and CBV above 0.9%.
    Reproduced when all hold under one reading of the voxels and outliers; partially reproduced when
    the order OEF, CBF, CBV holds in both models.
- id: fig5-discordant-lower-baseline-cmro2
  statement: Discordant voxels have a lower baseline CMRO2 than concordant voxels.
  source: Results, Baseline OEF predicts different hemodynamic response types, paragraph 1; also
    Discussion, paragraph 1
  quote: According to the CMRO2 model parameter, discordant voxels have a lower baseline metabolism
  depends_on:
  - fig5-baseline-regression-concordant
  - fig5-baseline-regression-discordant
  criterion: >-
    With mean-centred predictors the intercept of each model is the mean CMRO2 of its voxels (139.9
    and 128.1 in the paper, 8.4% lower). The paper reports no test of the difference. Reproduced
    when the discordant intercept is lower under every reading of
    fig5-baseline-regression-concordant; not reproduced when it is not lower under any.
- id: fig5b-baseline-differences
  statement: At baseline discordant voxels have lower CBF (-3.4%), lower OEF (-5.7%) and higher CBV
    (2.1%) than concordant voxels, across 40 subjects.
  source: Fig. 5b and legend; Results, Baseline OEF predicts different hemodynamic response types,
    paragraph 1
  quote: across all 40 subjects, discordant voxels, on average, show significantly lower CBF
    (−3.4%), lower OEF (−5.7%) and higher CBV (2.1%) than concordant voxels (paired samples,
    two-sided t -test, P < 0.001)
  statistics:
  - about: CBF, OEF and CBV, discordant against concordant voxels
    test: paired two-sided t-test
    p: 0.001
    p_relation: "<"
    n: 40 subjects
  depends_on:
  - fig5a-task-involved-shares
  expected:
  - quantity: CBF, discordant relative to concordant
    value: -3.4
    tolerance: 0.34
    unit: percent
  - quantity: OEF, discordant relative to concordant
    value: -5.7
    tolerance: 0.57
    unit: percent
  - quantity: CBV, discordant relative to concordant
    value: 2.1
    tolerance: 0.21
    unit: percent
  criterion: >-
    CTRL maps in MNI space, each subject's median over the concordant and over the discordant voxels
    of fig5a-task-involved-shares (and its readings), paired t-test over subjects (Methods; legend).
    The percentages are in the code the median over subjects of (discordant - concordant)/concordant;
    the legend's "on average" also allows the mean, a second reading. Reproduced when the three
    tests have P < 0.001 in the stated direction and the percentages are within tolerance under one
    reading; partially reproduced when the tests hold and a percentage is outside, or when two of
    the three hold in full.
- id: fig5c-external-qsm
  statement: In an external map of magnetic susceptibility (QSM), discordant voxels have slightly but
    significantly lower baseline susceptibility than concordant voxels.
  source: Results, Baseline OEF predicts different hemodynamic response types, paragraph 2; Fig. 5c
  quote: we observed that discordant voxels had slightly but significantly lower susceptibility
    (indicating lower deoxyhemoglobin (dHb))
  statistics:
  - test: independent-sample two-sided permutation test on the medians, 2,000 permutations
    p: 0.001
    p_relation: "<"
  data: with_inputs
  depends_on:
  - fig5a-task-involved-shares
  criterion: >-
    Outside data, one of the two external datasets the paper cites as references 68 and 69 (the
    stored text has no reference list, so they are not named here beyond that); in the code it is the
    file sub-yv98_ses-4088+4137_QSM_L2000-vsmv3_2mm.nii.gz, a QSM map in MNI 2 mm space kept among
    the derivatives. Values of the concordant and discordant voxels of fig5a-task-involved-shares,
    compared by the legend's permutation test. The code leaves out voxels with value zero. Reproduced
    when the discordant median is lower with P < 0.001 (the floor of 2,000 two-sided permutations
    counts); partially reproduced when lower with P < 0.05.
- id: fig5c-external-venous-density
  statement: In an external atlas of veins, discordant voxels have a significantly higher venous
    density than concordant voxels.
  source: Results, Baseline OEF predicts different hemodynamic response types, paragraph 2; Fig. 5c
  quote: and significantly higher venous density, supporting our findings
  statistics:
  - test: independent-sample two-sided permutation test on the medians, 2,000 permutations
    p: 0.001
    p_relation: "<"
  data: with_inputs
  depends_on:
  - fig5a-task-involved-shares
  criterion: >-
    Outside data, the other of references 68 and 69; in the code the venous density map of the VENAT
    atlas (VENAT_DensityMap.nii.gz), registered to MNI 2 mm with FSL flirt. The paper calls both
    external datasets QSM. Test as in fig5c-external-qsm; the code leaves out negative values.
    Reproduced when the discordant median is higher with P < 0.001 (the floor of 2,000 two-sided
    permutations counts); partially reproduced when higher with P < 0.05.
- id: fig5d-cmro2-cbf-correlation
  statement: Across voxels the changes of CMRO2 and CBF during tasks correlate strongly in concordant
    (r = 0.87) and moderately in discordant voxels (r = 0.48).
  source: Fig. 5d, left, and legend
  quote: ΔCMRO2 and ΔCBF showed a strong positive correlation across concordant voxels ( r = 0.87, P
    < 0.001) and a moderate correlation across discordant voxels ( r = 0.48, P < 0.001).
  statistics:
  - about: concordant voxels
    test: Pearson correlation
    statistic: r = 0.87
    p: 0.001
    p_relation: "<"
  - about: discordant voxels
    test: Pearson correlation
    statistic: r = 0.48
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig5a-task-involved-shares
  expected:
  - quantity: r, concordant voxels
    value: 0.87
    tolerance: 0.087
    unit: r
  - quantity: r, discordant voxels
    value: 0.48
    tolerance: 0.048
    unit: r
  criterion: >-
    Percent changes of CMRO2 (semi, from the code) and CBF, median over subjects per voxel, for CALC
    against CTRL over 40 and MEM against CTRL over 30 subjects (legend), the voxels of both contrasts
    joined, each with its class in its own contrast. The code uses the 30 subjects for both, a
    variant. The code also drops voxels with baseline CMRO2 above 300, OEF above 1 or a value of
    zero, which the text does not say; with and without this are readings. Pearson's r is named for
    Fig. 5a and taken here too. Reproduced when both values are within tolerance under one reading;
    partially reproduced when both are positive and the concordant one is the larger.
- id: fig5d-cmro2-oef-correlation
  statement: Across voxels the changes of CMRO2 and OEF during tasks correlate positively in
    discordant (r = 0.60) and negatively in concordant voxels (r = -0.41).
  source: Fig. 5d, centre, and legend
  quote: In contrast, ΔCMRO2 and ΔOEF showed a moderate, positive correlation across discordant
    voxels ( r = 0.60, P < 0.001) and a weak, negative correlation across concordant voxels ( r =
    −0.41, P < 0.001).
  statistics:
  - about: discordant voxels
    test: Pearson correlation
    statistic: r = 0.60
    p: 0.001
    p_relation: "<"
  - about: concordant voxels
    test: Pearson correlation
    statistic: r = -0.41
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig5a-task-involved-shares
  expected:
  - quantity: r, discordant voxels
    value: 0.60
    tolerance: 0.06
    unit: r
  - quantity: r, concordant voxels
    value: -0.41
    tolerance: 0.041
    unit: r
  criterion: >-
    As fig5d-cmro2-cbf-correlation, with the percent change of OEF (semi), and the same readings.
    Reproduced when both values are within tolerance under one reading; partially reproduced when the
    signs are as stated with P < 0.001.
- id: fig5d-cmro2-cbv-correlation
  statement: In the 10 subjects with two CBV scans, the changes of CMRO2 and CBV during CALC are
    nearly uncorrelated in concordant voxels (r = -0.07) and negatively correlated in discordant
    voxels (r = -0.46).
  source: Fig. 5d, right, and legend
  quote: ΔCMRO2 and ΔCBV showed a weak correlation around zero across concordant voxels ( r = −0.07)
    and a moderate, negative correlation across discordant voxels ( r = −0.46, P < 0.001).
  statistics:
  - about: discordant voxels
    test: Pearson correlation
    statistic: r = -0.46
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig3c-discordant-shares-calc
  expected:
  - quantity: r, concordant voxels
    value: -0.07
    tolerance: 0.05
    unit: r
  - quantity: r, discordant voxels
    value: -0.46
    tolerance: 0.046
    unit: r
  criterion: >-
    CALC against CTRL only, percent changes of semi CMRO2 and CBV, median over the 10 subjects per
    voxel, in the concordant and discordant voxels of fig3c-discordant-shares-calc (40 subjects, as
    in the code). The paper does not say whether the 10 subjects' CBV change is their own voxelwise
    one or the average over Glasser regions; both are readings. Outliers as in
    fig5d-cmro2-cbf-correlation. Ten percent of -0.07 would be finer than its printed digits warrant
    for a value the paper calls "around zero", so its tolerance is 0.05. Reproduced when both values
    are within tolerance under one reading; partially reproduced when the discordant r is negative
    with P < 0.001 and larger in size than the concordant one.
- id: fig5-task-regression-concordant
  statement: In concordant voxels the change of CMRO2 during tasks is driven mainly by CBF, which
    explains 87% of the model's variance against 16% for OEF.
  source: Results, Baseline OEF predicts different hemodynamic response types, paragraph 3
  quote: "concordant model: F (2,21,971) = 67,980, P < 0.001, with ∆CBF explaining 87% and ∆OEF 16%
    of a total explained variance of R 2 = 0.86 of the model: ∆CMRO2 (%) = 2.6 + 0.83 × ∆OEF(%) +
    0.86 × ∆CBF(%) + e"
  statistics:
  - about: whole model
    test: multiple linear regression
    statistic: F(2, 21971) = 67,980
    p: 0.001
    p_relation: "<"
    n: concordant voxels
  - about: both coefficients
    test: multiple linear regression
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig5d-cmro2-cbf-correlation
  - fig5d-cmro2-oef-correlation
  expected:
  - quantity: R squared
    value: 0.86
    tolerance: 0.086
    unit: ratio
  - quantity: share of CBF change
    value: 87
    tolerance: 8.7
    unit: percent of explained variance
  - quantity: share of OEF change
    value: 16
    tolerance: 3
    unit: percent of explained variance
  - quantity: intercept
    value: 2.6
    tolerance: 0.26
    unit: percent
  - quantity: coefficient of OEF change
    value: 0.83
    tolerance: 0.083
    unit: percent per percent
  - quantity: coefficient of CBF change
    value: 0.86
    tolerance: 0.086
    unit: percent per percent
  criterion: >-
    Least squares over the concordant voxels of fig5d-cmro2-cbf-correlation, mean-centred
    predictors, with its readings; shares from the relative importance of pingouin's
    linear_regression, as in the code (the text names no method). The printed shares add up to 103%,
    so one is a misprint or they are not exclusive; the share of OEF has a tolerance of 3, which
    takes in the 13% that would complete the 87%. Reproduced when all values are within tolerance
    under one reading; partially reproduced when CBF has more than half of the explained variance.
- id: fig5-task-regression-discordant
  statement: In discordant voxels the change of CMRO2 during tasks is driven first by OEF (58% of the
    explained variance) and second by CBF (42%).
  source: Results, Baseline OEF predicts different hemodynamic response types, paragraph 3
  quote: "discordant model: F (2,14,694) = 39,320, P < 0.001, with ∆OEF explaining 58% and ∆CBF 42%
    of a total explained variance of R 2 = 0.84 of the model: ∆CMRO2 (%) = 1.2 + 1.1 × ∆OEF(%) +
    0.88 × ∆CBF(%) + e"
  statistics:
  - about: whole model
    test: multiple linear regression
    statistic: F(2, 14694) = 39,320
    p: 0.001
    p_relation: "<"
    n: discordant voxels
  - about: both coefficients
    test: multiple linear regression
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig5d-cmro2-cbf-correlation
  - fig5d-cmro2-oef-correlation
  expected:
  - quantity: R squared
    value: 0.84
    tolerance: 0.084
    unit: ratio
  - quantity: share of OEF change
    value: 58
    tolerance: 5.8
    unit: percent of explained variance
  - quantity: share of CBF change
    value: 42
    tolerance: 4.2
    unit: percent of explained variance
  - quantity: intercept
    value: 1.2
    tolerance: 0.12
    unit: percent
  - quantity: coefficient of OEF change
    value: 1.1
    tolerance: 0.11
    unit: percent per percent
  - quantity: coefficient of CBF change
    value: 0.88
    tolerance: 0.088
    unit: percent per percent
  criterion: >-
    As fig5-task-regression-concordant, over discordant voxels, with the same readings. Reproduced
    when all values are within tolerance under one reading; partially reproduced when OEF has the
    larger share of the explained variance.
EOF
cd  python tools/claims_check.py claims/epp-2025.yaml paper/10.1038-s41593-025-02132-9.txt; echo rc=$?
grep -n "—\|rather" claims/epp-2025.yaml
grep -n "MAD\|median_abs\|2\.5" $TMPDIR/code/slim/{E_Fig3,C_Fig2A_PLS,A_preprocessing}.txt | cut -c1-200 | head
sed -n 2155,2200p $TMPDIR/code/slim/Replication_data_analyses.txt | cut -c1-160; grep -n "alpha" $TMPDIR/code/slim/Replication*.txt | cut -c1-200
grep -n "spearman\|pearson\|corrcoef\|regplot" $TMPDIR/code/slim/F_Fig4_5.txt | head -20
python - <<'E'
import yaml,json
d=yaml.safe_load(open('claims/epp-2025.yaml'));c=d['claims'];ids=[x['id'] for x in c]
print(len(c),len(set(ids)),{k:sum(k in x for x in c) for k in('quote','inferred','statistics','expected','criterion','depends_on')},[x['id'] for x in c if x.get('data')])
print([y for x in c for y in x.get('depends_on',[]) if y not in ids])
try:
  import jsonschema;jsonschema.validate(d,json.load(open('schemas/claims.schema.json')));print('schema ok')
except ImportError: print('no jsonschema')
E
ls tools
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  S=$TMPDIR/code/slim
python tools/claims_check.py claims/epp-2025.yaml paper/10.1038-s41593-025-02132-9.txt $TMPDIR/supp.txt
sed -n 1891,2026p $S/Replication_data_analyses.txt | cut -c1-190; sed -n 1285,1330p $S/A_preprocessing.txt | cut -c1-170
grep -n -i "fwe\|fpr\|bonferroni\|height_control='" $S/*.txt | cut -c1-260 | head; grep -n "regions\|min_region\|smoothing_fwhm" $S/D_Fig2BD.txt | cut -c1-200 | head -20; grep -n "percentile\|def .*p_val\|p_adj" tools/claims_check.py | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/fix.py <<'E'
p='claims/epp-2025.yaml';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''negative and 1,200 for positive clusters (in the units of that function), and fuses 12
    positive regions to 8 (2+3+5 and 7+8+10) and two pairs of negative ones (4+5 and 7+8).
    Readings of the size, 1,000 voxels (Methods) and the code's values;''',
'''negative and 1,200 for positive clusters, which Nilearn takes in cubic mm (125 and 150 voxels of
    2 mm), and fuses 12 positive regions to 8 (2+3+5 and 7+8+10) and two pairs of negative ones
    (4+5 and 7+8). Readings of the size, 1,000 voxels (Methods) and the code's values;''')
r('''CTRL data in native space.
    Alpha solves CBV = 0.8 x CBF^alpha with venous CBV as 0.7 of the total, from median values of
    the Glasser regions; M = TE x R2' with R2' from venous CBV, one per subject, then the mean
    (supplementary methods). The code takes M as the median over voxels of TE x R2', in percent, and
    alpha as the median. CBF''',
'''CTRL data in native space.
    Alpha is fitted to CBV = 0.8 x CBF^alpha with venous CBV as 0.7 of the total, on median values
    of the 360 Glasser regions; M = TE x R2' with R2' from venous CBV, one per subject, then the
    mean (supplementary methods). In the code alpha is one least-squares fit over the regions'
    medians across the 40 subjects, and each subject's M is the median over voxels, in percent. CBF''')
r('The holds are 9.9 to 31.9% for positive','The shares must lie within 9.9 to 31.9% for positive')
r('''(d) the BOLD mask without voxels of high R2' and CBV, in the code those above
    the group median plus 2.5 median absolute deviations.''',
'''(d) the BOLD mask without voxels of high R2' and CBV, in the code those above
    the median plus 2.5 median absolute deviations of the subject-median CTRL maps.''')
r('''The level of the correction is open; the standard 0.05 is used, one-sided per sign and
    two-sided as the readings.''','''The level of the correction is open and no script for this GLM's
    group maps was found; the standard 0.05 is used, with one-sided tests per sign and a two-sided
    test as readings.''')
open(p,'w').write(s)
E
python $TMPDIR/fix.py
python tools/claims_check.py claims/epp-2025.yaml paper/10.1038-s41593-025-02132-9.txt $TMPDIR/supp.txt
python tools/claims_check.py claims/epp-2025.yaml paper/10.1038-s41593-025-02132-9.txt
python -c "
import yaml,json,jsonschema,re
d=yaml.safe_load(open('claims/epp-2025.yaml'));jsonschema.validate(d,json.load(open('schemas/claims.schema.json')));print('schema ok',len(d['claims']))
t=open('claims/epp-2025.yaml').read();print('emdash',t.count(chr(8212)),'rather',len(re.findall('rather',t,re.I)),'longest',max(map(len,t.splitlines())))"
grep -rn -il "glm\|SecondLevel" $TMPDIR/code/slim/*.txt; grep -n "SecondLevelModel\|second_level" $TMPDIR/code/slim/*.txt | cut -c1-160 | head
git status --short | grep -v '^?? \.'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls -la scripts; awk 'length>104{print FILENAME": "FNR": "$0}' claims/epp-2025.yaml | cut -c1-200; grep -n -i "glm" $TMPDIR/code/slim/{A_preprocessing,C_Fig2A_PLS,D_Fig2BD,E_Fig3}.txt | cut -c1-210 | head -30
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Jan  1 20:01 scripts
claims/epp-2025.yaml: 311:     (4+5 and 7+8). Readings of the size, 1,000 voxels (Methods) and the code's values; readings of the fusion, the
claims/epp-2025.yaml: 929:     medians across the 40 subjects, and each subject's M is the median over voxels, in percent. CBF under both scalings of method E. Reproduced when both values are within
claims/epp-2025.yaml: 969:     the median plus 2.5 median absolute deviations of the subject-median CTRL maps. The CMRO2 mask's version is not stated, so
claims/epp-2025.yaml: 970:     full and semi are readings. The shares must lie within 9.9 to 31.9% for positive and 61.2 to 85.8% for
/tmp/claude-1001/code/slim/A_preprocessing.txt:1401:## mask 1st level ROIs, output from 1st level GLM
/tmp/claude-1001/code/slim/C_Fig2A_PLS.txt:400:BSR_cluster_thr = glm.threshold_stats_img(BSR_masked_BOLD_YEO, mask_img=None, alpha=0.05, threshold=BSR_thr, height_control=None, cluster_threshold=cl_threshold, t
/tmp/claude-1001/code/slim/C_Fig2A_PLS.txt:428:BSR_cluster_thr = glm.threshold_stats_img(BSR_masked_CBF_YEO, mask_img=None, alpha=0.05, threshold=BSR_thr, height_control=None, cluster_threshold=cl_threshold, tw
/tmp/claude-1001/code/slim/C_Fig2A_PLS.txt:458:BSR_cluster_thr = glm.threshold_stats_img(BSR_masked_CMRO2_YEO, mask_img=None, alpha=0.05, threshold=BSR_thr, height_control=None, cluster_threshold=cl_threshold, 
/tmp/claude-1001/code/slim/C_Fig2A_PLS.txt:487:BSR_cluster_thr = glm.threshold_stats_img(BSR_masked_T2S_YEO, mask_img=None, alpha=0.05, threshold=BSR_thr, height_control=None, cluster_threshold=cl_threshold, tw
/tmp/claude-1001/code/slim/C_Fig2A_PLS.txt:515:BSR_cluster_thr = glm.threshold_stats_img(BSR_masked_CBV_YEO, mask_img=None, alpha=0.05, threshold=BSR_thr, height_control=None, cluster_threshold=cl_threshold, tw
/tmp/claude-1001/code/slim/D_Fig2BD.txt:186:#masks = ['Yeo', 'PLS BOLD', 'PLS CBF', 'GLM BOLD']
/tmp/claude-1001/code/slim/D_Fig2BD.txt:190:#masks = ['GLM_BOLD'
[... 6 more lines not kept]
```

**Agent**

I wrote `claims/epp-2025.yaml` with 59 claims. All 56 quotes match the paper word for word and the file passes the schema. Nothing was committed.

The quote checker, run on the main text alone, gives one flag: P = .03 in `figs6-replication-pls`. That value is only in the legend of Fig. S6. With the supplement's text added, the checker reports 0 problems.

## Text read
- **Paper:** the version of record, open access, full text from PubMed Central (PMC13156032), including Methods and legends.
- **Supplement:** all 15 pages (methods, Table S1, Figs. S1 to S8). I could not view the figures, because no PDF renderer was available, so figure claims rest on the text, legends and code.
- **Code:** the GitHub repository at commit `1b22c2c`. One older notebook there has stored outputs. I saw its baseline regression results, which equal the printed ones; the file's opening comment says so.

## Claims

| | Count |
|---|---|
| Claims | 59 |
| With a quote | 56 |
| Marked `inferred` (stated only in the supplement) | 3 |
| With statistics | 19 |
| With expected values | 35 |
| With a criterion | 59 |
| Using outside data (`with_inputs`) | 4 |

## Details left open, with the readings named
- **CBF scaling:** ×1.25 in the Methods, ÷0.75 in the code. This affects absolute values only.
- **BOLD baseline for the PLS masks:** each voxel's own, or the code's single value.
- **n-ratio:** median of the voxel ratios, or ratio of the medians.
- **"About 40%" discordant:** three possible denominators.
- **Voxels significant in both tasks (Fig. 5):** counted twice as in the code, or once.
- **Outlier cut-offs (Fig. 5):** they appear only in the code, so with and without are both readings.
- **Fig. 2d clusters:** fusion was done by eye. The size limit is 1,000 voxels in the text, but 1,000 or 1,200 mm³ in the code.
- **Conjunction voxels (Fig. 4, S2h):** one or both sign directions, and 30 or 40 subjects.
- **Averages and peaks:** mean or median for Table S1, and sphere size and peak ranking for Fig. S3a.
- **No test or limit in the paper:** "equally", "similar", "stable" and "near-zero". The limits I set are marked in the criteria as not the paper's.

## Where the paper disagrees with itself
- **CBF, CALC-negative against REST:** the text says not significant, but Table S1 does not mark it so.
- **CBF peak range:** −9 to +27% in the text, −10.5 to +29.5% in the legend of Fig. S3a.
- **CMRO2 against REST:** −0.6% in Fig. S5, −1.46% in Fig. S1.
- **Explained variance, concordant task model:** the shares add up to 103%.
- **Fig. 5d subjects:** the legend says 40 for CALC, the code uses 30. The legend is followed.

## Missing
- **Parameter-map scripts:** the GitLab repository could not be reached, so its MATLAB code was not read.
- **Other scripts:** I found none for the group-level GLM (Fig. S1) or for the stability panels (Fig. S3d, e).
- **Reference list:** it is empty in the stored text, so the two outside maps in Fig. 5c are identified only by reference numbers 68 and 69 and the code's file names.
- **PET comparisons (Fig. S3b, c):** the paper gives no archive, measure or test, so any outcome there would rest on an assumption.

## End of run

51 turns, 10 minutes, $5.88 at API prices, result: success.
