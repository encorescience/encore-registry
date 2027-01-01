# oosterwijk-2017 · claims · run 52905095456

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la . paper claims docs tools | head -80; wc paper/*.txt; cat claims/fouke-2025.yaml; grep -n '^#' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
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
 "file_path": "paper/10.1093-scan-nsx037.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; cat papers/datasets/oosterwijk-2017.yaml; ls schemas; cat tools/claims_check.py | head -120; grep -rl "oosterwijk" --include=* papers questions targets queue docs claims 2>/dev/null | head
```

```
total 632
drwxr-xr-x  2 runner runner   4096 Dec 31 05:19 .
drwxr-xr-x 20 runner runner   4096 Dec 31 05:19 ..
-rw-r--r--  1 runner runner 589487 Dec 31 05:19 10.1093-scan-nsx037.supp-nsx037_supp.docx
-rw-r--r--  1 runner runner  48993 Dec 31 05:19 10.1093-scan-nsx037.txt
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1093/scan/nsx037
title: 'Shared states: using MVPA to test neural overlap between self-focused emotion imagery and other-focused
  emotion understanding'
datasets:
- archive: openneuro
  id: ds002547
  relation: primary
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
"""Check a claims file against the full text of its paper.
[... 112 more lines not kept]
```

**Agent**

The supplement is a docx, so I'll extract its text and figures, and fetch the paper's code.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/supp $TMPDIR/scripts $TMPDIR/code; cp paper/*.docx $TMPDIR/supp/s.docx; cd $TMPDIR/supp && unzip -qo s.docx -d x && find x -name '*' -type f | xargs ls -la
cat > $TMPDIR/scripts/d.py <<'E'
import re,sys,html
x=open(sys.argv[1],encoding='utf8').read()
x=re.sub(r'<w:tab/>|</w:tc>','\t',x)
x=re.sub(r'<a:blip r:embed="(\w+)"',r'>[IMG \1]<',x)
x=re.sub(r'</w:p>|</w:tr>','\n',x)
print(html.unescape(re.sub(r'<[^>]*>','',x)))
E
python3 -I $TMPDIR/scripts/d.py x/word/document.xml > $TMPDIR/supp.txt; wc $TMPDIR/supp.txt; cat x/word/_rels/document.xml.rels | tr '>' '\n' | grep -i media
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code && git clone -q https://github.com/lukassnoek/SharedStates.git 2>&1 | tail -3; cd SharedStates && git log --format='%H %ad %s' | head -20; git ls-files | head -200; du -sh .
```

```
8be60c7cfe271ec3bbbcaa73b5a1da704feab1b7 Fri Mar 17 15:05:50 2017 +0100 Add methods and full article for pattern analysis course
04081c7b289ca7774284f6981323a54e28551fce Tue Feb 14 15:30:14 2017 +0100 Add voxel tables (so that it can be removed from the suppl materials)
c9e1c9472d06a998b19d4e03a4a8fe0566a14fbb Tue Feb 14 15:29:42 2017 +0100 Split extract_roi_info call to new notebook
66a88f6b4452d8567082a1cc46b173fff19233fe Mon Aug 29 16:47:16 2016 +0200 Fix plots in notebook, add permutation-significance testing in other-to-self, and chance scripts to deploy on TUX-server
d1f4b791539874f6918b8b610be5d6a6fec539d1 Fri Aug 19 12:37:02 2016 +0200 Restructure repo and adapt to new name (SharedStates)
09153102b51f992f6d8d79b33015cb49d70990eb Fri Aug 19 10:32:11 2016 +0200 Merge branch 'master' of github.com:lukassnoek/SharedStates
e6c4c12ad10d993d371d26dd7b89817f57c4f78b Fri Aug 19 10:31:53 2016 +0200 Remove potentially copyrighted stimulus materials and change directory names
256227bd900964659f37d0df118af7353a08082d Thu Aug 18 15:47:53 2016 +0200 Update README.md
2bc8e62de37b944b74445f7d41ac2bd34cb35a4b Thu Aug 18 15:47:29 2016 +0200 Update README.md
894b0e3f0088ca44c316ac31e0de84cdf90d0623 Thu Aug 18 15:45:05 2016 +0200 Update README.md
b2ad6f0bd4e4b68dbbd6de2b7918eefdc8de52a7 Thu Aug 18 15:44:02 2016 +0200 Remove ethics stuff
a5ea9fa64d27fd9fd4d5282b0205e47048d1593a Thu Aug 18 15:43:02 2016 +0200 Remove ethics docs
aac4e698b84ea25a68ba4b3a5205c7c486290bd2 Thu Aug 18 15:10:00 2016 +0200 Update statistics
6753a0df8f75035da2883148f39a866cee55bf92 Tue Aug 16 17:33:22 2016 +0200 Add notebook about session confound
1ee7be36193d6c171acabb28ecf2a8bf40e5f81c Tue Aug 16 17:32:57 2016 +0200 Update notebooks
e9d8403a4d67b660cbe0453ee8cb2925bd297f42 Fri Aug 12 11:53:53 2016 +0200 Remove old files
97a1f1d213690a403e9570afb481bbd06fc022e4 Fri Aug 12 11:21:00 2016 +0200 Add extra analyses in response to reviewers comments/advice and corresponding statistics
e27313956ee4322c6c40504d12
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/supp.txt | grep -v '^\s*$'
```

```
Supplementary Materials
Supplementary Table 1. Stimuli used for SF-task.
Class
	Dutch 
	English translation
Action
	Hard wegrennen
	Running away fast
	Iemand wegduwen
	Pushing someone away
	Iemand stevig vastpakken
	Holding someone tightly
	Je hoofd schudden
	Shaking your head
	Heftige armgebaren maken
	Making big arm gestures
	Ergens voor terugdeinzen
	Recoiling from something
	Je ogen dichtknijpen
	Closing your eyes tightly
[... 562 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/SharedStates/ANALYSES; cat ORIGINAL_ANALYSES/main/main.py ORIGINAL_ANALYSES/main/permute_main_analysis.py ORIGINAL_ANALYSES/main/run_permutation.sh ORIGINAL_ANALYSES/main/transform_glm2mvpa.py ../README.md
cat > $TMPDIR/scripts/nb.py <<'E'
import json,sys,base64,os
d=json.load(open(sys.argv[1])); out=sys.argv[2]; n=0
for i,c in enumerate(d['cells']):
    print('\n#### CELL',i,c['cell_type']); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or []
        print('--OUT:',''.join(t)[:5000])
        p=o.get('data',{}).get('image/png')
        if p:
            n+=1; f=f'{out}_{i}_{n}.png'; open(f,'wb').write(base64.b64decode(p)); print('IMG',f)
E
python3 -I $TMPDIR/scripts/nb.py ORIGINAL_ANALYSES/main/statistics_main_analysis.ipynb $TMPDIR/main
```

```
<persisted-output>
Output too large (39.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5f4ce1a0-fdad-405d-b89e-16604a67c986/tool-results/bh2fqvhhz.txt

Preview (first 2KB):
"""
Main analysis script for the SharedStates study.
"""

from __future__ import print_function, division, absolute_import
import glob
import os
import warnings
import os.path as op
from sklearn.preprocessing import StandardScaler
from sklearn.cross_validation import StratifiedShuffleSplit
from sklearn.svm import SVC
# from sklearn.grid_search import GridSearchCV
from sklearn.pipeline import Pipeline
from joblib import Parallel, delayed
from skbold.utils import (MvpResults, MvpAverageResults, DataHandler)
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/SharedStates; for a in ORIGINAL_ANALYSES/main/analysis_of_spatial_location EXTRA_ANALYSES/other_to_self_decoding/other_to_self_decoding_results EXTRA_ANALYSES/conditionaverage_decoding/statistics_conditionaverage_mvpa; do echo "=== $a"; python3 -I $TMPDIR/scripts/nb.py ANALYSES/$a.ipynb $TMPDIR/$(basename $a); done; which pdftotext; pdftotext -layout sharedstates_fullarticle_draft.pdf $TMPDIR/draft.txt; wc $TMPDIR/draft.txt
```

```
Exit code 1
=== ORIGINAL_ANALYSES/main/analysis_of_spatial_location

#### CELL 0 markdown
# Statistics notebook: Shared States (spatial configuration)
This notebook complements the 'statistics_main_analysis' notebook. Note: this code depends on the master-branch of the skbold package.

Lukas Snoek, February 2016 | [removed: an e-mail address] <br>
https://github.com/lukassnoek/SharedStates

#### CELL 1 code
from __future__ import division, print_function
import os
import glob
from collections import OrderedDict
import os.path as op
import numpy as np
import matplotlib.pyplot as plt
import nibabel as nib
import pandas as pd
[... 209 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/SharedStates; cat ANALYSES/EXTRA_ANALYSES/other_to_self_decoding/other_self_decoding.py ANALYSES/EXTRA_ANALYSES/conditionaverage_decoding/{README.txt,make_conditionaverage_mvpa.py,conditionwise_mvpa.py,conditionwise_mvpa_cross.py,conditionwise_mvpa_perm.py}; head -40 RESULTS/Voxel_tables/*self*; wc -l RESULTS/Voxel_tables/*; cat ANALYSES/ORIGINAL_ANALYSES/conjunction/run_conjunction.py
```

```
"""
Main analysis script for the SharedStates study (other-to-self analysis)
N.B.: uses the SharedStates branch from de skbold-package.
"""

from __future__ import print_function, division, absolute_import
import glob
import os
import warnings
import os.path as op
from sklearn.preprocessing import StandardScaler
from sklearn.cross_validation import StratifiedShuffleSplit
from sklearn.svm import SVC
# from sklearn.grid_search import GridSearchCV
from sklearn.pipeline import Pipeline
from joblib import Parallel, delayed
from skbold.utils import (MvpResults, MvpAverageResults, DataHandler)
from skbold.transformers import *

# Turn-off UserWarning to avoid clutter
[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '55,330p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5f4ce1a0-fdad-405d-b89e-16604a67c986/tool-results/bh2fqvhhz.txt
```

```
print('\nProcessing %s' % sub_name)

    # Loading
    self_data = DataHandler(identifier='merged', shape='2D').load_separate_sub(self_path, remove_zeros=False)
    other_data = DataHandler(identifier='', shape='2D').load_separate_sub(other_path, remove_zeros=False)
    print(self_data.X.shape)
    print(other_data.X.shape)

    # Set params in pipeline
    folds_self = StratifiedShuffleSplit(self_data.y, n_iter=iterations,
                                        test_size=n_test * self_data.n_class)
    folds_other = StratifiedShuffleSplit(other_data.y, n_iter=iterations,
                                         test_size=n_test * self_data.n_class)

    # Results-object initialization
    results_self = MvpResults(self_data, iterations, resultsdir, method=score_method, feature_scoring='coefovo')
    results_other = MvpResults(other_data, iterations, resultsdir, method=score_method, feature_scoring='coefovo')

    # Loop over folds
    for j, folds in enumerate(zip(folds_self, folds_other)):
[... 256 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '331,1200p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5f4ce1a0-fdad-405d-b89e-16604a67c986/tool-results/bh2fqvhhz.txt
```

```
other_dir = op.join(results_dir, 'Validation/CROSS/100000iter_results')

#### CELL 6 markdown
## 1. Statistics of self-analysis
Below, we load in the subject-specific confusion matrices and convert the 'raw' metrics to more easily interpretable 'precision' scores:

$$ precision = \frac{true\ positives}{true\ positives + false\ positives} $$

The resulting ndarray thus contains precision-matrices for each subject, of which the average is plotted below.

#### CELL 7 code
self_files = glob.glob(op.join(self_dir, '*.pickle'))
s_confmat = np.zeros((len(self_files), 3, 3))
for i, f in enumerate(self_files):
    s_confmat[i, :, :] = cPickle.load(open(f)).conf_mat

# precision = confmat / sum over rows(confmat)
s_confmat /= s_confmat.sum(axis=1)[:, np.newaxis]
s_confmat[np.isnan(s_confmat)] = 0 # set NaNs (resulting from /0) to 0

[... 605 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/SharedStates/ANALYSES; python3 -I $TMPDIR/scripts/nb.py ORIGINAL_ANALYSES/main/analysis_of_spatial_location.ipynb $TMPDIR/spat | sed -n '95,400p'
```

```
Analyzing 11 clusters for /media/lukas/data/SharedStates/RESULTS/UNIVARIATE/Grouplevel_SELF/Cope5.gfeat/thresh_zstat1.nii.gz
sit>act
Analyzing 7 clusters for /media/lukas/data/SharedStates/RESULTS/UNIVARIATE/Grouplevel_SELF/Cope5.gfeat/thresh_zstat2.nii.gz
int>sit
Analyzing 6 clusters for /media/lukas/data/SharedStates/RESULTS/UNIVARIATE/Grouplevel_SELF/Cope6.gfeat/thresh_zstat1.nii.gz
sit>int
Analyzing 11 clusters for /media/lukas/data/SharedStates/RESULTS/UNIVARIATE/Grouplevel_SELF/Cope6.gfeat/thresh_zstat2.nii.gz
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/SharedStates/ANALYSES; python3 -I $TMPDIR/scripts/nb.py EXTRA_ANALYSES/other_to_self_decoding/other_to_self_decoding_results.ipynb $TMPDIR/o2s; python3 -c "import fitz" ; python3 -c "import pypdf"; python3 -c "import pdfminer"; which mutool gs pdftoppm
```

```
Exit code 1

#### CELL 0 code
from __future__ import division, print_function
import cPickle
import os
import glob
import os.path as op
import numpy as np
import scipy.stats as stats
import matplotlib.pyplot as plt
import seaborn as sns
import nibabel as nib
import pandas as pd
import os
import os.path as op
import glob
from nilearn.plotting import plot_stat_map
from scipy.stats import f_oneway, ttest_rel, pearsonr, t
import seaborn as sns
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/SharedStates/ANALYSES; python3 -I $TMPDIR/scripts/nb.py EXTRA_ANALYSES/conditionaverage_decoding/statistics_conditionaverage_mvpa.ipynb $TMPDIR/ca | head -330
```

```
#### CELL 0 markdown
# Results condition-average MVPA

One of the reviewers suggested to apply MVPA on condition-average patterns instead of single-trial patterns,
as the reviewer reasonably argued that single-trial patterns (i.e. beta-weights or corresponding t-values) are
difficult to estimate in experimental designs with short interstimulus intervals, like ours (we implemented an ISI of 2 seconds for both the self- and other-task). A previous study indeed found that longer ISIs in MVPA-type analyses improve sensitivity (e.g. [Visser, de Haan, Beemsterboer, Haver, Kindt, & Scholte, 2016](http://onlinelibrary.wiley.com/doi/10.1111/psyp.12665/abstract)). However, while sensitivity is clearly reduced, it has also been shown that short ISIs do not introduce bias *given that the stimulus-presentation is fully randomized for each subject* (see [Mumford, Davis, & Poldrack, 2014](http://www.sciencedirect.com/science/article/pii/S105381191400768X)).

To follow up on the reviewer's advice, we performed between-subject MVPA using condition-average patterns of t-values of each subject. This amounted to a samples x features matrix of shape 120 x 269241 for the self-data (120 = 20 subjects * 3 conditions [act, int, sit] * 2 runs), and a sample x features matrix of shape 90 x 269241 for the other-data (90 = 20 subjects * 3 conditions). The 269241 features, here, refer to all gray-matter voxels in MNI152 (2mm) space. The actual analysis-scripts are archived in the Shared States Github-repository, in the 'extra analyses' directory: https://github.com/lukassnoek/SharedStates/tree/master/ANALYSES/EXTRA_ANALYSES. 

Note that the these analyses depend on a newer version of the *skbold* package than the original analyses; this code should be compatible with the current state of the master branch. (The skbold-code used for the original main analyses can be checked out on the *SharedStates* branch on Github!). 

#### CELL 1 code
from __future__ import division
import os
import os.path as
[... 246 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && git clone -q -b SharedStates https://github.com/lukassnoek/skbold.git skb; cd skb && git log -1 --format='%H %ad %s'; git ls-files | grep py$ | head -60; grep -n "class MeanEuclidean" -A75 -r skbold/transformers | head -110; grep -n "class ArrayPermuter" -A40 -r skbold/transformers | head -60
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/skb && cat skbold/utils/mvp_utils.py | head -420; cat skbold/data2mvp/*sl2mvp.py | head -330
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/x/word/media/image5.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/x/word/media/image3.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/x/word/media/image7.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/x/word/media/image8.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/x/word/media/image6.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/ca_8_1.png"
}
```

```
8f791d725ca0ed4c7519e6480bc5bb98433b2a7c Mon Feb 13 14:36:10 2017 +0100 Just a test to see whether it's still caught by travis
setup.py
skbold/__init__.py
skbold/classifiers/__init__.py
skbold/classifiers/roi_stacking_classifier.py
skbold/classifiers/roi_voting_classifier.py
skbold/core/__init__.py
skbold/core/convert_to_epi.py
skbold/core/convert_to_mni.py
skbold/core/mvp.py
skbold/data2mvp/__init__.py
skbold/data2mvp/fsl2mvp.py
skbold/data2mvp/tests/test_fsl2mvp.py
skbold/exp_model/__init__.py
skbold/exp_model/parse_presentation_logfile.py
skbold/exp_model/parse_psychopy_logfile.py
skbold/ica/__init__.py
skbold/ica/dual_regression.py
skbold/nipype_nodes/__init__.py
skbold/nipype_nodes/apply_sg_filter.py
[... 165 more lines not kept]
```

```
cat: skbold/utils/mvp_utils.py: No such file or directory
# Class to extract and store first-level (meta)data from an FSL first-level
# (feat) directory.

# Author: Lukas Snoek [lukassnoek.github.io]
# Contact: [removed: an e-mail address]
# License: 3 clause BSD

from __future__ import print_function, division, absolute_import
import cPickle
import h5py
import shutil
import numpy as np
import nibabel as nib
import pandas as pd
import os
import glob
import os.path as op
from skbold.utils import sort_numbered_list
from skbold.core import Mvp
[... 207 more lines not kept]
```

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/ca_13_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/o2s_8_3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/code/SharedStates; python3 -I - <<'E'
import csv
for f in ['self','other']:
    print('==',f); cur=None; cl=None; agg={}
    for r in csv.reader(open(f'RESULTS/Voxel_tables/voxel_table_{f}_contrasts.tsv'),delimiter='\t'):
        if r[1] and r[1]!='Contrast': cur=r[1]
        if len(r)>8 and r[8] and r[1]!='Contrast': agg.setdefault(cur,[]).append((r[8],r[9]))
        if len(r)>3 and r[3] and r[1]!='Contrast': agg.setdefault(cur,[]).append((' CLUSTER',r[3],r[4][:4],r[5:8]))
    for k,v in agg.items(): print(k, v,'\n')
E
grep -n "duration\|= 6000\|nr_pulses" MATERIALS_PROCEDURES_DESIGN/Stimulus_delivery/*.sce | head -40
```

```
== self
act>int [('R. Angular gyrus', '720'), (' CLUSTER', '1406', '3.82', ['46', '-58', '16']), ('R. Medial temporal gyrus temporo-occipital', '379'), ('R. Lateral occipital cortex superior', '244'), ('R. Supramarginal gyrus posterior', '121'), ('R. Lateral occipital cortex inferior', '28'), ('L. Angular gyrus', '302'), (' CLUSTER', '1056', '4.45', ['-50', '-54', '10']), ('L. Medial temporal gyrus temporo-occipital', '271'), ('L. Lateral occipital cortex inferior', '263'), ('L. Lateral occipital cortex superior', '239'), ('L. Supramarginal gyrus posterior', '39'), ('R. Superior frontal gyrus', '661'), (' CLUSTER', '841', '4.21', ['26', '2', '44']), ('R. Medial frontal gyrus', '94'), ('R. Precentral gyrus', '29'), ('L. Superior frontal gyrus', '426'), (' CLUSTER', '624', '3.95', ['-26', '8', '64']), ('L. Medial frontal gyrus', '81'), ('L. Precentral gyrus', '80')] 

int>act [('L. Central operculum', '522'), (' CLUSTER', '1331', '4.35', ['-56', '-10', '12']), ('L. Precentral gyrus', '268'), ('L. Postcentral gyrus', '188'), ('L. Insula', '171'), ('L. Planum temporale', '107'), ('L. Parietal operculum', '86'), ('L. Planum polare', '61'), ('L. Heschls gyrus', '28'), ('R. Central operculum', '392'), (' CLUSTER', '1009', '4.37', ['52', '-2', '14']), ('R. Precentral gyrus', '159'), ('R. Postcentral gyrus', '100'), ('R. Planum polare', '79'), ('R. Insula', '61'), ('R. Heschls gyrus', '39'), ('R. Planum temporale', '27'), ('R. Parietal operculum', '184'), (' CLUSTER', '475', '3.78', ['52', '-28', '14']), ('R. Planum temporale', '125'), ('R. Insula', '121'), ('R. Heschls gyrus', '70'), ('R. Central operculum', '27')] 

act>sit [('R. Supramarginal gyrus anterior', '996'), (' CLUSTER', '4732', '5.61', ['60', '-32', '36']), ('R. Supramarginal gyrus posterior', '836'), ('R. Postcentral gyrus', '554'), ('R. Parietal operculum', '358'), ('R. Superior parietal lobule', '296'), ('R. Posterior cingulate cortex', '235'), ('R. Precentral gyrus', '226'), ('R. Planum temporale', '173'), (
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 3500 schemas/claims.schema.json; grep -ln "MVPA\|searchlight" claims/*.yaml | head -5; cat targets/* 2>/dev/null | grep -A8 -i ds002547 | head -30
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
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/skb && sed -n 1,330p skbold/utils/mvp_results.py; sed -n 60,200p skbold/utils/mvp_average_results.py; cat skbold/transformers/array_permuter.py | tail -5; ls $TMPDIR/code/skb/skbold/data 2>/dev/null; find . -name "GrayMatter*"; grep -rn "clust\|smooth" $TMPDIR/code/SharedStates/ANALYSES/EXTRA_ANALYSES/*.py $TMPDIR/code/SharedStates/ANALYSES/ORIGINAL_ANALYSES/conjunction/*.sh | head -20; cat $TMPDIR/code/SharedStates/ANALYSES/EXTRA_ANALYSES/other_to_self_decoding/run_permutation.sh; grep -n "iterations =\|n_iter\|predict\|permut" $TMPDIR/code/SharedStates/ANALYSES/EXTRA_ANALYSES/other_to_self_decoding/permute_other_self_analysis.py
```

```
# Class to keep track of cross-validation iterations of a classification
# pipeline.

# Author: Lukas Snoek [lukassnoek.github.io]
# Contact: [removed: an e-mail address]
# License: 3 clause BSD

from __future__ import print_function, division, absolute_import
import cPickle
from sklearn.metrics import precision_score, recall_score, accuracy_score, \
     confusion_matrix
from skbold.transformers import *
import numpy as np
import os.path as op
import os
import glob
from nipype.interfaces import fsl
from itertools import chain, combinations
from scipy.misc import comb
import nibabel as nib
[... 429 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/SharedStates/ANALYSES; python3 -I $TMPDIR/scripts/nb.py EXTRA_ANALYSES/session_confound/check_session_confound.ipynb $TMPDIR/sess; cat EXTRA_ANALYSES/conditionaverage_decoding/conditionwise_mvpa_cross_perm.py | sed -n 12,60p; python3 -c "import markitdown" 2>&1 | tail -1; uv --version; pip --version; sed -n 60,175p ../MATERIALS_PROCEDURES_DESIGN/Stimulus_delivery/OtherFocusedTask.sce
```

```
#### CELL 0 code
import pandas as pd
import os.path as op
from scipy.stats import ttest_ind

#### CELL 1 code
base_dir = '/media/lukas/data/SharedStates/DATA/BEHAVIORAL'
data_path = op.join(base_dir, 'validation_behav.csv')
data = pd.read_csv(data_path)
data
--OUT:    sub_name gender  age  self_accuracy  self_precision  self_recall  \
0    sub002      F   22       0.758333        0.758648     0.758333   
1    sub003      F   20       0.491667        0.487200     0.491667   
2    sub004      F   24       0.633333        0.628535     0.633333   
3    sub005      M   23       0.525000        0.524290     0.525000   
4    sub006      M   21       0.450000        0.457401     0.450000   
5    sub007      M   21       0.741667        0.741400     0.741667   
6    sub008      F   24       0.600000        0.600000     0.600000   
7    sub009      F   22       0.425000        0.431229     0.425000   
8    sub010      M   23       0.625000        0.629195     0.625000   
[... 258 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open('schemas/claims.schema.json'))
p=s['properties']['claims']['items']['properties']
for k in ['inferred','statistics','expected','criterion','data','depends_on','where']:
    print(k,json.dumps(p.get(k),indent=0)[:2500])
print(s['properties']['claims']['items'].get('allOf'), list(p), [k for k in s['properties']])
E
grep -n "criterion" -A25 claims/kidder-2025.yaml | head -70; sed -n 1,45p claims/moerel-2022.yaml
```

```
inferred {
"description": "For a finding with no quote: why the statement is the author's reading and not a sentence of the paper, e.g. 'Numbers from Supplementary Table 1; no sentence states them.'",
"type": "string",
"minLength": 1
}
statistics {
"description": "The statistical support the paper reports for the finding: one entry per test or interval, as the paper gives it. A record of the paper, not a target with a tolerance (that is `expected`).",
"type": "array",
"minItems": 1,
"items": {
"$ref": "#/$defs/statistic"
}
}
expected {
"description": "The reported numbers the claim rests on, each with a tolerance: one, or a list.",
"oneOf": [
{
"$ref": "#/$defs/expected"
},
{
[... 150 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/main_9_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/main_17_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/x/word/media/image2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/x/word/media/image1.jpeg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/SharedStates/patternanalysis_methods_example.pdf"
}
```

```
PDF file read: /tmp/claude-1001/code/SharedStates/patternanalysis_methods_example.pdf (70.6KB)
```

**Agent calls Bash**

```bash
python3 -I - <<'E'
from statistics import mean
import math
s=[.758,.487,.629,.524,.457,.741,.600,.431,.629,.734,.683,.415,.623,.810,.538,.486,.549,.488,.590,.600]
c=[.445,.336,.316,.577,.492,.296,.542,.240,.497,.268,.386,.525,.604,.610,.578,.455,.415,.494,.289,.502]
ses=[2,2,1,2,1,2,1,2,1,2,1,2,1]+[1]*7
print(mean(s),mean(c),min(s))
def t(a,b):
    v=lambda x:sum((i-mean(x))**2 for i in x)
    sp=(v(a)+v(b))/(len(a)+len(b)-2); return (mean(a)-mean(b))/math.sqrt(sp*(1/len(a)+1/len(b)))
print(t([x for x,y in zip(c,ses) if y==1],[x for x,y in zip(c,ses) if y==2]))
print(t(c[:13],c[13:]), t(c[:12],c[12:]))
mx=mean(s);my=mean(c)
print(sum((a-mx)*(b-my) for a,b in zip(s,c))/math.sqrt(sum((a-mx)**2 for a in s)*sum((b-my)**2 for b in c)))
print(sum(x>.45 for x in c), sum(x<=.34 for x in c), sorted(c))
E
```

```
0.5886 0.44335 0.415
1.7319968927893858
-0.944980912045882 -1.6039206297814461
-0.04010394899375402
11 6 [0.24, 0.268, 0.289, 0.296, 0.316, 0.336, 0.386, 0.415, 0.445, 0.455, 0.492, 0.494, 0.497, 0.502, 0.525, 0.542, 0.577, 0.578, 0.604, 0.61]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open('schemas/claims.schema.json'))
print(json.dumps(s['$defs'],indent=0)[:3500])
E
cat > $TMPDIR/scripts/gen.py <<'E'
import yaml
HEAD = '''# Claims for Oosterwijk, Snoek, Rotteveel, Barrett & Scholte (2017), Social Cognitive and Affective
# Neuroscience, tested on OpenNeuro ds002547 (SharedStates).
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read: the article as served by PubMed Central (PMC5490677, JATS flattened to text), with Methods
# and legends, and its supplement (nsx037_supp.docx), text, tables and figure images. No PDF was supplied,
# and the images of the main figures were not. The numbers of Figure 3 are read from Supplementary Figure
# 5, whose upper row shows the same precision matrices, and from the notebook that drew Figure 3 (its cells
# are headed "Figure 3 (main text)"). Figures 1, 2, 4 and 5 were read through their legends and the text.
# Quotes marked in `source` as Supplementary come from the docx; to check them, extract its text and give
# it to tools/claims_check.py as a second text.
#
# Code read: github.com/lukassnoek/SharedStates at 8be60c7c (the analysis scripts, the notebooks with
# their printed outputs, the voxel tables, the Presentation scripts) and github.com/lukassnoek/skbold,
# branch SharedStates, at 8f791d72 (feature selection, voting, conversion of FEAT output), which the
# README names for the main analyses. The repository holds no FEAT design file, no preprocessing script
# and no code for Supplementary Figure 2 (its notebook says that was an old MATLAB pipeline). The
# dataset's data and files were not looked at. The notebooks print the authors' own results, including a
# table of per-subject scores, and these were seen.
#
# Data the paper used: 22 Dutch students (14 female, mean age 21.48, SD 1.75), 3T fMRI (Philips Achieva,
# TR 2 s, 3 mm voxels, 37 slices, 0.3 mm gap) and a T1. 13 subjects had two sessions about a week apart,
# 9 had one. In each session, one run of the other-focused task (OF-task, 523 volumes) came before two runs
# of the self-focused task (SF-task, 301 volumes each).
# - SF-task: 60 sentences per run, 20 per class (action, interoception, situation), 6 s each (instruction
#   in the supplement; SelfFocusedTask.sce), 2 s between trials, 12 null trials of 8 s. 120 trials in all.
# - OF-task: 30 images, each shown under three cues, How (action), What (interoception) and Why
#   (situation), 6 s each, 2 s between trials, blocks of six after a cue. 90 trials in all. The cue lasts
#   4 s in OtherFocusedTask.sce. (The translated instruction says five images a block.)
# - After each session subjects rated the percentage of trials they had executed successfully per class.
# Sets. The optimization set is 13 sessions, one from each subject with two. The validation set is 20
# sessions, the other session of those subjects plus the 9 further subjects, less two exclusions (one
# incomplete protocol, one movement over 3 mm within runs). The Methods do not say which subjects were
# excluded. Supplementary Table 3 gives each validation subject's session and set membership; the table
# printed in check_session_confound.ipynb gives the same rows under the labels sub002 to sub013, sub018,
# sub020 to sub025 and sub027. All Results are from the validation set.
#
# SHARED METHOD (MVPA). Criteria say "the shared method" and name what they add.
# 1. Preprocessing (Methods, Preprocessing and single-trial modeling): FSL 5.0, motion correction
#    (MCFLIRT), slice timing correction, 5 mm isotropic smoothing; no low-pass filter and no ICA denoising
#    (Supplementary Table 2).
# 2. Patterns (same section): single-trial GLM in FEAT with a double gamma response, one regressor per
#    trial; betas converted to t-values (the code divides each cope by the square root of its varcope);
#    voxels inside a gray-matter mask. The code uses skbold's GrayMatter.nii.gz, moved to functional
#    space, at values above 0, and leaves out the OF-task cue regressors. Validation data stay in native
#    functional space. The two SF runs are merged into 120 trials (transform_glm2mvpa.py).
# 3. Each iteration (Methods, MVPA pipeline and Cross-validation scheme): draw at random 4 test trials per
#    class from the SF data (train on the other 108) and 4 per class from the OF data. On the train set
#    alone, standardize each voxel, then take the class means, their three pairwise differences, z-score
#    each difference across voxels, take absolute values, average the three, and keep voxels above 2.3.
#    Fit scikit-learn's SVC (linear, C = 1, one-vs-one, probability output). Apply the same scaling,
#    voxels and classifier to the 12 SF test trials (self-analysis) and the 12 OF trials (cross-analysis).
# 4. 100 000 iterations. Class probabilities are summed over iterations and each trial gets the class with
#    the highest sum. One confusion matrix per subject and analysis. Precision is the count of correct
#    trials over all trials predicted as that class; recall is over all trials of that class. A subject
#    with no trial predicted as a class gets precision 0 (Figure 3 legend). Average over subjects.
# 5. Permutation test (Methods, Statistical evaluation): the analysis repeated 1300 times per subject with
#    shuffled class labels, matrices averaged over subjects; p for a diagonal cell is the proportion of
#    permuted values above the observed one, so the test is one-sided. Chance is 1/3.
#
# Where the code differs from the Methods. The Methods decide; the code's choice is a variant to show.
# - (V1) Order and scale of voxel selection. main.py selects voxels before standardizing, and
#   MeanEuclidean(normalize=True) divides each class mean by that class's standard deviation over trials.
# - (V2) Undefined precision in permutations. The code sets it to 0 in the observed matrices only. In the
#   permuted ones it stays undefined, the subject average is then undefined, and that permutation counts
#   as not above the observed value. Here it is 0 in both, as the Figure 3 legend says.
# Where the Methods are silent and the code decides, the code is followed. A permutation run has 1000
# iterations (permute_main_analysis.py), and labels are shuffled by shuffling the rows of the pattern
# matrix after voxel selection, anew in each iteration, for training and for test trials
# (ArrayPermuter). (V3) Because the Methods say only "randomly shuffled class labels", one shuffle of the
# labels per permutation before the whole pipeline is shown as a variant.
#
# DETAILS LEFT OPEN by the text, the supplement and the code, with the readings used.
# - (O1) High-pass filter of the time series. Never stated. Readings (a) FEAT's default, 100 s; (b) none.
# - (O2) Confound regressors, temporal derivatives and prewhitening. Never stated. Readings (a) FEAT's
#   defaults as the text gives nothing else, prewhitening on, no motion regressors, no derivative; (b)
#   the same with the six motion parameters added.
# - (O3) How many tests the Bonferroni correction covers. Readings (a) the 3 diagonal cells of one matrix,
#   threshold 0.05/3, which is the one consistent with the supplement calling p = 0.014 significant
#   (Supplementary Figure 3); (b) the 6 diagonal cells of the self- and cross-analysis, 0.05/6. The paper
#   does not say which; where a claim reports p < 0.001 both give the same answer.
# - (O4) Voxel threshold of the univariate maps. Printed as "0.005 ( z = 2.7)", but a one-sided p of 0.005
#   is z = 2.58, and the conjunction script uses 2.6. Readings (a) z = 2.7; (b) z = 2.58.
# - (O5) How the two SF runs of a subject are combined before the group level. Not stated. Standard FSL
#   practice, a fixed-effects average over runs, is used and is an assumption.
# - (O6) Registration to standard space in the group analysis. FNIRT is named for the optimization data
#   only; the code applies a linear transform (example_func2standard.mat) to the weight maps. Readings
#   (a) FNIRT, (b) linear.
# The number of iterations and of permutations sets only the Monte Carlo error. If fewer are run, that is
# a deviation, and the error is to be given.
#
# Univariate claims. Shared method (Methods, Univariate analysis): validation set, same preprocessing, one
# regressor per condition, contrasts between classes within each task, group level with FLAME1, cluster
# correction with the voxel threshold of O4 and a cluster threshold of 0.05. A region is called present
# when a mask of the Harvard-Oxford atlas at 20% holds at least 20 significant voxels, in either
# hemisphere unless the claim names one; this is the rule by which the authors' voxel tables list regions
# (Supplementary Materials, General note tables with voxel-coordinates). Names map as follows. MFG middle
# frontal gyrus (the tables print "Medial frontal gyrus"); SFG superior frontal gyrus; IFG either inferior
# frontal part; AG angular; SMG supramarginal, either part; lOC lateral occipital cortex, either part; SPL
# superior parietal lobule; SMA supplementary motor cortex; ACC and PCC anterior and posterior cingulate;
# OFC orbitofrontal; fusiform gyrus any fusiform label. mPFC has no label of that name. It is read as
# frontal medial cortex or paracingulate gyrus, the medial prefrontal labels the tables list.
# The paper gives no rule for calling a list of regions replicated. The registry's rule is reproduced when
# every named region is present, partially reproduced when at least half are, not reproduced otherwise.
# The number present among the regions not named is reported, so that a map that is significant
# everywhere can be recognized.
#
# Places where the paper disagrees with itself or its code (for the author's findings, not criteria).
# - Supplementary Figure 1 prints F(2, 17) for a one-way ANOVA of 20 subjects by 3 classes; the notebook
#   computes scipy's f_oneway, whose error df is 57, and prints p = 0.363 where the paper has 0.38.
# - Supplementary Figure 6 text has p = .86, the image p = 0.869.
# - Supplementary Figure 8 says all scores but interoception in the cross-analysis have p < 0.001. The
#   notebook prints p = 0.098 for action recall in the cross-analysis, 0.004 for action recall and 0.001
#   for interoception precision in the self-analysis, 0.002 for situation precision in the cross-analysis,
#   and 0.000 for interoception precision in the cross-analysis.
# - Supplementary Figure 2 says 5000 iterations, the Methods 1000.
# Words such as reproduced and partially reproduced, and cut-offs said to be the registry's, are not from
# the paper.
'''
def st(test,p=None,rel=None,**k):
    d={}
    if 'about' in k: d['about']=k.pop('about')
    d['test']=test
    if 'statistic' in k: d['statistic']=k.pop('statistic')
    if p is not None: d['p']=p
    if rel: d['p_relation']=rel
    d.update(k); return d
def ex(q,v,t,u=None):
    d=dict(quantity=q,value=v,tolerance=t)
    if u: d['unit']=u
    return d
PERM='permutation test, 1300 permutations'
n20='20 subjects (validation set)'
C=[]
def c(id,statement,source,quote,criterion,statistics=None,expected=None,depends=None):
    d=dict(id=id,statement=statement,source=source,quote=quote)
    if expected: d['expected']=expected
    if statistics: d['statistics']=statistics
    if depends: d['depends_on']=depends
    d['criterion']=criterion; C.append(d)
K=['action','interoception','situation']
def vals(what,vs): return [ex(f'{what}, {k}',v,round(v*.1,3)) for k,v in zip(K,vs) if v is not None]

c('fig3-self-above-chance','Imagined self-focused actions, interoceptive sensations and situations can each be decoded above chance from single-trial whole-brain voxel patterns of the self-focused task.',
 'Results, Multi-voxel pattern analysis, paragraph 1; Figure 3, left diagram',
 'The analyses of the SF-task demonstrated that voxel patterns reflecting imagined self-focused actions, interoceptive sensations and situations associated with emotion could be decoded accurately for each individual class (all P < 0.001, see Figure 3 )',
 'The shared method, self-analysis, precision, permutation test. Reproduced when all three classes have p below the Bonferroni threshold (O3); partially reproduced when one or two have; not reproduced when none has. Whether each p is below 0.001, as printed, is reported. Run under the readings of O1 and O2; V1 to V3 are variants.',
 [st(PERM,.001,'<',about='precision of each of the three classes against chance',corrected='Bonferroni',n=n20)])
c('fig3-self-precision-values','In the self-analysis the mean precision is 0.55 for action, 0.55 for interoception and 0.67 for situation, so situation is decoded best.',
 'Figure 3, left diagram; the same matrix in Supplementary Figure 5, upper left (numbers in the image only)',
 'Confusion matrices for the self- (left diagram) and cross-analysis (right diagram). Values indicate precision-scores, representing the proportion of true positives given all predictions for a certain class',
 'The shared method, self-analysis, mean precision over the 20 validation subjects. Reproduced when all three values are within tolerance under one combination of the readings of O1 and O2; partially reproduced when one or two are. Whether situation has the highest precision is reported. The tolerance is 10% of each value, as the figure gives no uncertainty.',
 expected=vals('mean precision in the self-analysis',[.55,.55,.67]))
c('fig3-cross-above-chance','A classifier trained on the self-focused task decodes above chance whether subjects focused on the actions, interoceptive sensations or situations of other people in the other-focused task.',
 'Results, Multi-voxel pattern analysis, paragraph 1; Figure 3, right diagram',
 'when we generalized the classifier based on the SF-task to the data from the OF-task (i.e. cross-analysis), we found that neural representations of emotional actions, interoceptive sensations and situations of others could also be reliably decoded above chance (all P < 0.001; see Figure 3 )',
 'The shared method, cross-analysis, precision, permutation test. Reproduced when all three classes have p below the Bonferroni threshold (O3); partially reproduced when one or two have; not reproduced when none has. Whether each p is below 0.001, as printed, is reported, with the number of subjects who have no trial predicted as a class. Run under the readings of O1 and O2; V1 to V3 are variants, and V2 matters most here because classes that are never predicted occur in this analysis.',
 [st(PERM,.001,'<',about='precision of each of the three classes against chance',corrected='Bonferroni',n=n20)])
c('fig3-cross-precision-values','In the cross-analysis the mean precision is 0.45 for action, 0.44 for interoception and 0.44 for situation.',
 'Figure 3, right diagram; the same matrix in Supplementary Figure 5, upper right (numbers in the image only)',
 'Confusion matrices for the self- (left diagram) and cross-analysis (right diagram). Values indicate precision-scores, representing the proportion of true positives given all predictions for a certain class',
 'The shared method, cross-analysis, mean precision over the 20 validation subjects, with precision 0 for a subject with no trial predicted as the class (Figure 3 legend). Reproduced when all three values are within tolerance under one combination of the readings of O1 and O2; partially reproduced when one or two are. The tolerance is 10% of each value, as the figure gives no uncertainty.',
 expected=vals('mean precision in the cross-analysis',[.45,.44,.44]))
c('figs5-self-recall','In the self-analysis all three classes are also decoded above chance when scored as recall (0.54 action, 0.55 interoception, 0.67 situation), close to their precision.',
 'Supplementary Figure 5, legend and lower left matrix',
 'In the self-analysis, all classes were decoded significantly above chance for both precision and recall (all p < 0.001)',
 'The shared method, self-analysis, recall, permutation test on recall (Supplementary Figure 5 legend). Reproduced when all three classes have p below the Bonferroni threshold (O3) and all three values are within tolerance; partially reproduced when only one of the two parts holds, or significance holds for one or two classes. The difference between precision and recall per class is reported.',
 [st(PERM,.001,'<',about='recall of each of the three classes against chance',n=n20)],vals('mean recall in the self-analysis',[.54,.55,.67]))
c('figs5-cross-recall-action-situation','Scored as recall, action (0.40) and situation (0.72) are decoded above chance in the cross-analysis.',
 'Supplementary Figure 5, legend and lower right matrix',
 'for recall both action and situation were decoded significantly above chance (p = 0.0013 and p < 0.001, respectively), while interoception was decoded below chance',
 'The shared method, cross-analysis, recall, permutation test on recall (Supplementary Figure 5 legend). Reproduced when both classes have p below the Bonferroni threshold (O3) and both values are within tolerance; partially reproduced when only one of the two parts holds, or only one class is significant.',
 [st(PERM,.0013,about='recall, action',n=n20),st(PERM,.001,'<',about='recall, situation',n=n20)],
 [ex('mean recall in the cross-analysis, action',.40,.04),ex('mean recall in the cross-analysis, situation',.72,.072)])
c('figs5-cross-interoception-rarely-predicted','In the cross-analysis trials are seldom classified as interoception. Its recall is 0.14, below chance, while its precision is 0.44, and situation is predicted too often, taking 59% of the interoception trials.',
 'Supplementary Figure 5, legend (paragraph 2) and right matrices; Discussion, paragraph 2',
 'For the interoception class, the relatively high precision score (44%) compared to its recall score (14%) suggests that trials are very infrequently classified as interoception, but when they are, it is (relatively) often correct ... situation is strongly over-classified, which is especially clear in the lower-right confusion matrix, which indicates that 59% of the interoception-trials are misclassified as situation-trials',
 'The shared method, cross-analysis. Reproduced when the two expected values are within tolerance, interoception is the class predicted least often and situation the one predicted most often over all subjects, and the recall of interoception is below 1/3; partially reproduced when the order of the predicted counts and the recall below 1/3 hold and a value is outside tolerance. The paper gives no test for "below chance"; the place of the recall in its permutation distribution is reported.',
 None,[ex('mean recall in the cross-analysis, interoception',.14,.014),ex('mean proportion of interoception trials classified as situation in the cross-analysis',.59,.059)])
c('figs6-self-cross-uncorrelated','Across subjects, precision in the self-analysis is not correlated with precision in the cross-analysis (r = -0.04).',
 'Supplementary Figure 6A',
 'There is no significant correlation between precision-scores on the self-analysis and the corresponding scores on the cross-analysis, r = -0.04, p = .86, implying that classification scores in the self-analysis is not predictive of scores in the cross-analysis',
 'A claim of absence. The shared method; per subject the mean of the three class precisions in each analysis (Supplementary Figure 6 legend); Pearson correlation over the 20 subjects, two-sided (pearsonr in statistics_main_analysis.ipynb), at 0.05. The paper names no other threshold. Reproduced when p is 0.05 or more, not reproduced when it is below. The value of r and its 95% interval are given either way, next to the printed -0.04.',
 [st('Pearson correlation',.86,statistic='r = -0.04',n=n20)])
c('figs6-cross-scores-two-groups','Mean precision in the cross-analysis varies between subjects in what looks like two groups, one around chance and one clearly above, while scores in the self-analysis look normally distributed.',
 'Supplementary Figure 6B and 6C, legend; Supplementary Table 3, note',
 'The distribution of precision-scores in the cross-analysis, on the other hand, appears to be bimodal, with one group of subjects having scores around chance level (0.333) while another group of subjects clearly scores above chance level',
 'The paper judges this by eye and names no test. The one cut it gives is in the note to Supplementary Table 3, where some subjects are relatively high (above 0.45) and others at chance level or lower. Per-subject mean precision by the shared method. In that table 11 of 20 subjects are above 0.45 and 5 are at or below 0.333. Reproduced when at least 5 subjects are above 0.45 and at least 3 at or below 0.333 in the cross-analysis, and no subject is at or below 0.333 in the self-analysis; partially reproduced when both groups exist with fewer subjects. These minimum counts are the registry\'s. The histogram with six bins (the notebook) is shown. As a variant with no basis in the paper, Hartigan\'s dip test is given for both distributions.')
c('tables3-all-subjects-above-chance-self','In the self-focused task every subject has a mean classification score well above chance (lowest 0.415).',
 'Supplementary Table 3, column Self-analysis precision, and its note',
 'In the SF-task all subjects demonstrated a mean classification score well above .33 (i.e., score associated with chance)',
 'The shared method, self-analysis, mean of the three class precisions per subject. "Well above" is not defined and no per-subject test is reported. Reproduced when every subject scores above 0.374, the lowest printed score (0.415) less 10%; partially reproduced when every subject is above 0.333. Each subject\'s own permutation p is reported.')
c('tables3-no-session-effect','Cross-analysis scores do not differ between subjects whose validation session was their first and those for whom it was their second.',
 'Supplementary Table 3, note',
 'there is no significant difference between the OF classification scores for subjects who participated in the experiment for the first or second time (“Session” column in table; t(18) = 1.73, p = 0.10)',
 'A claim of absence. Per-subject mean precision in the cross-analysis by the shared method; two-sided independent t-test with equal variances (ttest_ind in check_session_confound.ipynb, df 18), session 1 (14 subjects in Supplementary Table 3) against session 2 (6 subjects), at 0.05. Reproduced when p is 0.05 or more, not reproduced when it is below. The difference in means and its 95% interval are given either way.',
 [st('independent t-test',.10,statistic='t(18) = 1.73',n='14 subjects in session 1, 6 in session 2')])
c('tables3-no-optimization-set-effect','Cross-analysis scores do not differ between subjects who were also part of the optimization set and those who were not.',
 'Supplementary Table 3, note',
 'nor for subjects who were or were not part of the optimization-set (“Part of optimization-set?” column in table; t(18) = -.95, p = 0.35), suggesting that inclusion in the optimization-set or session ordering is not a confound in the analyses',
 'A claim of absence. Per-subject mean precision in the cross-analysis by the shared method; two-sided independent t-test with equal variances (df 18), the 13 subjects marked y in Supplementary Table 3 against the 7 marked n, at 0.05. Reproduced when p is 0.05 or more, not reproduced when it is below. The difference in means and its 95% interval are given either way. The notebook splits 12 against 8 (it takes sub018 as not in the set) and prints t = 1.60, p = 0.127; that split is a variant.',
 [st('independent t-test',.35,statistic='t(18) = -.95',n='13 subjects in the optimization set, 7 not')])
o2s='The shared method with the roles of the tasks exchanged (Supplementary Figure 7 legend, "exactly the same"). In each iteration the classifier is fitted on the OF trials left after drawing 4 test trials per class (78 of 90) and applied to 12 SF trials (other_self_decoding.py). The permutation test has 1000 permutations (legend). '
c('figs7-other-to-self-precision','A classifier trained on the other-focused task decodes all three classes above chance in the self-focused task when scored as precision (0.41 action, 0.37 interoception, 0.49 situation).',
 'Supplementary Figure 7, left matrix and legend',
 'Similar to the self-to-other analysis, the precision-scores for all classes in the other-to-self analysis were significant, p(action) < 0.001, p(interoception) = 0.008, p(situation) < 0.001',
 o2s+'Reproduced when all three classes have p below the Bonferroni threshold (O3) and all three values are within tolerance; partially reproduced when only one of the two parts holds, or one or two classes are significant. The notebook pools counts over subjects before computing the permuted precision, where the Methods average over subjects; the Methods are followed and pooling is a variant.',
 [st('permutation test, 1000 permutations',.001,'<',about='precision, action',n=n20),st('permutation test, 1000 permutations',.008,about='precision, interoception',n=n20),st('permutation test, 1000 permutations',.001,'<',about='precision, situation',n=n20)],
 vals('mean precision in the other-to-self analysis',[.41,.37,.49]))
c('figs7-other-to-self-recall','Scored as recall, the other-to-self analysis decodes action (0.39) and interoception (0.41) above chance but not situation (0.36).',
 'Supplementary Figure 7, right matrix and legend',
 'For recall, classification scores for action and interoception were significant (both p < 0.001), but not significant for situation (p = 0.062)',
 o2s+'Reproduced when action and interoception have p below the Bonferroni threshold (O3), situation does not, and all three values are within tolerance; partially reproduced when action and interoception are significant and another part fails, or when only one of them is significant. Pooling counts over subjects in the permutations, as the notebook does, is a variant.',
 [st('permutation test, 1000 permutations',.001,'<',about='recall, action and interoception, each',n=n20),st('permutation test, 1000 permutations',.062,about='recall, situation',n=n20)],
 vals('mean recall in the other-to-self analysis',[.39,.41,.36]),['figs7-other-to-self-precision'])
ca='Condition-average decoding between subjects (Supplementary Figure 8 legend). One regressor per condition, t-value patterns in standard space (MNI152, 2 mm) within the gray-matter mask (make_conditionaverage_mvpa.py), 120 SF samples (3 conditions, 2 runs, 20 subjects) and 60 OF samples; standardization, voxel selection at 2.3 and a linear SVC with C = 1 as in the shared method; stratified 10-fold cross-validation without bagging; 1000 permutations with rows shuffled after voxel selection (code). The code does not keep a subject\'s samples in one fold; folds that do are a variant. '
ca2='The figure shows the mean over folds, with an undefined precision set to 0, while the notebook\'s p-values use counts summed over folds; the legend does not say which was tested, so both are run as readings. '
nb=' (values as printed in statistics_conditionaverage_mvpa.ipynb, as the figure shows bars without numbers)'
c('figs8-condition-average-self','Decoding condition-average patterns across subjects also classifies all three self-focused classes above chance, in precision and in recall.',
 'Supplementary Figure 8, left panels and legend'+nb,
 'Apart from interoception in the cross-analysis (both precision and recall), all scores were significant (p < 0.001) in a permutation test with 1000 permutations',
 ca+ca2+'The correction for multiple tests is not mentioned; 0.05/3 per matrix (O3) is used and the uncorrected result shown. Reproduced when all six scores (three classes, precision and recall) are significant and at least four of the six expected values are within tolerance; partially reproduced when all six are significant and fewer values match, or when three to five are significant. The minimum of four is the registry\'s, as each value rests on 40 samples per class.',
 [st('permutation test, 1000 permutations',.001,'<',about='precision and recall of each class in the self-analysis',n='120 samples from 20 subjects')],
 vals('fold-average precision, self-analysis',[.695,.628,.835])+vals('fold-average recall, self-analysis',[.575,.575,.775]))
c('figs8-condition-average-cross','Condition-average decoding from the self-focused to the other-focused task classifies action and situation above chance across subjects, in precision and in recall, but not interoception.',
 'Supplementary Figure 8, right panels and legend'+nb,
 'Apart from interoception in the cross-analysis (both precision and recall), all scores were significant (p < 0.001) in a permutation test with 1000 permutations',
 ca+'In the cross-analysis the classifier of each fold, fitted on 90% of the SF samples, predicts all 60 OF samples (conditionwise_mvpa_cross.py, there set up for the opposite direction). '+ca2+'The correction for multiple tests is as in figs8-condition-average-self. Reproduced when the four scores of action and situation are significant and the two of interoception are not; partially reproduced when action and situation are both significant in at least one of the two metrics and another part fails. The expected values are reported against the result and a mismatch lowers reproduced to partially reproduced when more than two of the six miss.',
 [st('permutation test, 1000 permutations',.001,'<',about='precision and recall of action and situation in the cross-analysis',n='60 OF samples from 20 subjects')],
 vals('fold-average precision, cross-analysis',[.582,.350,.422])+vals('fold-average recall, cross-analysis',[.475,.020,.895]))
opt='The shared method on the 13 optimization sessions, with patterns in standard space (MNI152, 2 mm; Methods, Preprocessing and single-trial modeling; the code reads native space, a variant). No permutation test was run on this set. Per class, a one-sample t-test of the subjects\' precision against 0.333, df 12, two-sided (statistics_main_analysis.ipynb), Bonferroni-corrected from 0.05 (0.05/3 for the diagonal, O3). '
c('figs3-optimization-self','In the optimization set all three self-focused classes are decoded above chance (precision 0.53 action, 0.54 interoception, 0.61 situation).',
 'Supplementary Figure 3, left matrix and legend',
 'For the diagonal of the self-analysis confusion matrix, all values were significantly above chance-level, all p < 0.0001',
 opt+'Reproduced when all three classes are significantly above chance and all three values are within tolerance; partially reproduced when only one of the two parts holds, or one or two classes are significant.',
 [st('one-sample t-test against 0.333, df 12',.0001,'<',about='precision of each class',corrected='Bonferroni-corrected threshold',n='13 sessions of 13 subjects (optimization set)')],
 vals('mean precision, optimization set, self-analysis',[.53,.54,.61]))
c('figs3-optimization-cross','In the optimization set the cross-analysis decodes action (0.43) and situation (0.44) above chance, while interoception is at chance level (0.33), unlike in the validation set.',
 'Supplementary Figure 3, right matrix and legend; Discussion, paragraph 2',
 'both the action (43% correct) and situation (44% correct) classes scored significantly above chance, p = 0.014 and p = 0.0007 respectively. Interoception was classified at chance level, p = 0.99, which stands in contrast with the results in the validation-set',
 opt+'Reproduced when action and situation are significantly above chance, interoception is not, and the three values are within tolerance; partially reproduced when action and situation are significant and another part fails, or when one of them is significant and interoception is not.',
 [st('one-sample t-test against 0.333, df 12',p,about='precision, '+k,corrected='Bonferroni-corrected threshold',n='13 sessions of 13 subjects (optimization set)') for k,p in zip(K,[.014,.99,.0007])],
 vals('mean precision, optimization set, cross-analysis',[.43,.33,.44]))
c('figs2-optimal-parameters','In the optimization set, performance averaged over the self- and cross-analysis is best with 5 mm smoothing and a voxel selection threshold of 2.25, and then without a low-pass filter, with four test trials per class, and without ICA denoising.',
 'Supplementary Table 2, note; Supplementary Figure 2A to 2D',
 'On average, across the self- and cross-analysis, a 5 mm smoothing kernel yielded the best results in combination with a feature selection threshold of 2.25 ... establishing no low-pass filter as the optimal choice ... Four trials yielded the best results ... Not performing ICA yielded the best results',
 'The shared method on the 13 optimization sessions, with the options of Supplementary Table 2 varied one after the other in the order of its note. Smoothing (0, 2, 5, 10 mm) by threshold (1.5 to 3 in steps of 0.25), then a 2 s low-pass filter or none, then 1 to 5 test trials per class, then MELODIC and FIX or not. Performance is the precision averaged over classes, subjects and the two analyses. The iterations are 1000 in the Methods and 5000 in the Supplementary Figure 2 legend; either will do. The number of test trials and the values of the other options during the first step are not stated, and are taken as the final ones (4 trials, no filter, no ICA), an assumption. The training of FIX is not described. Reproduced when all four steps select the paper\'s option; partially reproduced when two or three do, or when 5 mm is the best kernel with another threshold. No test is reported, so the margin of the best option over the next is given.')
rate='Ratings of the percentage of trials executed successfully per class, validation sessions, 20 subjects. '
c('figs1-self-success-no-difference','Subjects report similar success rates for the action, interoception and situation trials of the self-focused task.',
 'Supplementary Figure 1, left panel and legend',
 'A one-way ANOVA of the success-rates of the SF-task (left-panel) indicated no significant overall differences, F(2, 17) = 1.03, p = 0.38',
 'A claim of absence. '+rate+'One-way ANOVA over the three classes, treated as independent groups (f_oneway in statistics_main_analysis.ipynb), at 0.05. Reproduced when p is 0.05 or more, not reproduced when it is below. F and the class means are given either way. The p is given for error df 57, which that function uses, and for the printed 17. A repeated-measures ANOVA is a variant.',
 [st('one-way ANOVA',.38,statistic='F(2, 17) = 1.03',n=n20)])
c('figs1-other-success-interoception-lower','In the other-focused task subjects report lower success for interoception trials (74.0%) than for action (85.5%) and situation trials (90.0%).',
 'Supplementary Figure 1, right panel and legend; Discussion, paragraph 2',
 'In the OF-task (right panel) however, a one-way ANOVA indicated that success-rates differed significantly between classes, F(2, 17) = 17.74, p < 0.001. Follow-up pairwise comparisons (Bonferroni corrected, two tailed) revealed that interoception-trials (M = 74.00, SE = 2.10) were significantly less successful (p < 0.001) than both action-trials (M = 85.50, SE = 1.85) and situation trials (M = 90.00, SE = 1.92)',
 rate+'One-way ANOVA over the three classes (f_oneway) at 0.05, then two-sided paired t-tests (ttest_rel in statistics_main_analysis.ipynb), Bonferroni-corrected for the three pairs. Reproduced when the ANOVA is significant, interoception is significantly below both other classes, and the three means are within tolerance; partially reproduced when the tests hold and a mean does not, or interoception is significantly below only one class. Tolerances are the printed standard errors.',
 [st('one-way ANOVA',.001,'<',about='differences between the three classes',statistic='F(2, 17) = 17.74',n=n20),
  st('pairwise comparison, two-tailed',.001,'<',about='interoception against action, and interoception against situation, each',corrected='Bonferroni',n=n20)],
 [ex('mean success rate in the OF-task, action',85.5,1.85,'%'),ex('mean success rate in the OF-task, interoception',74.0,2.10,'%'),ex('mean success rate in the OF-task, situation',90.0,1.92,'%')])
c('fig4-weight-regions','The classifier relies on voxels spread over the brain. High and consistent feature weights are found in frontal pole, orbitofrontal, inferior, superior and middle frontal, insular, precentral, postcentral, posterior cingulate and precuneus, superior parietal, supramarginal, angular, middle temporal, temporal pole, lateral occipital and occipital pole regions.',
 'Results, Multi-voxel pattern analysis, paragraph 2; Figure 4; Supplementary Table 4',
 'Regions displaying high and consistent feature weights across subjects were frontal pole (including parts of the dorsomedial prefrontal cortex and ventromedial prefrontal cortex), orbitofrontal cortex (OFC), inferior frontal gyrus (IFG), superior frontal gyrus (SFG), middle frontal gyrus (MFG), insular cortex, precentral gyrus, postcentral gyrus, posterior cingulate cortex/precuneus, superior parietal lobule (SPL), supramarginal gyrus (SMG), angular gyrus (AG), middle temporal gyrus (MTG), temporal pole (TP), lateral occipital cortex (lOC) and occipital pole',
 'SVM weights of the shared method. Per subject and pair of classes, each voxel\'s weights are averaged over the iterations that selected it (mvp_results.py), moved to standard space (O6), made absolute and averaged over the three pairs; the t-value is the subject mean less the mean of the same quantity from runs with permuted labels, over the standard error across subjects (Figure 4 legend; statistics_main_analysis.ipynb). The map keeps t above 1.75 (one-sided p of 0.05, 19 df, uncorrected; Supplementary Table 4, note) in clusters of 20 or more voxels (Figure 4 legend). The number of permuted runs behind the average is not stated and is to be given. A region counts when its Harvard-Oxford mask at 20% (Supplementary Table 4, note) holds at least 20 such voxels; that minimum is taken from the figure\'s cluster size and the smallest entry printed is 28. PCC/precuneus counts as one region, so there are 16. Reproduced when all 16 count, partially reproduced when at least 8 do. The Methods can also be read as taking absolute values before averaging over iterations; that is run as a second reading. The size of the map expected when one permuted run stands in for the true one is reported.',
 depends=['fig3-self-above-chance'])
uni='The shared univariate method and region rule (header), under the readings of O1, O2, O4 and O6. '
US='Results, Univariate analyses, paragraph 2; Figure 5; voxel_table_self_contrasts.tsv in the code repository'
UO='Results, Univariate analyses, paragraph 3; Figure 5; voxel_table_other_contrasts.tsv in the code repository'
def u(id,s,src,q,regs,extra=''):
    c(id,s,src,q,uni+regs+' '+extra+'Reproduced when all are present under one combination of the readings, partially reproduced when at least half are, not reproduced otherwise.')
u('fig5-self-action-vs-interoception','In the self-focused task, imagined action recruits middle and superior frontal, angular, supramarginal, lateral occipital and temporo-occipital middle temporal cortex more than interoception does.',US,
 'In the SF-task, action was associated with increased involvement of the MFG, SFG, AG, SMG, lOC and middle temporal gyrus (temporo-occipital) when compared with interoception',
 'Contrast self-action over self-interoception. Six regions, MFG, SFG, AG, SMG, lOC and the temporo-occipital middle temporal gyrus.')
u('fig5-self-action-vs-situation','In the self-focused task, imagined action recruits frontal, motor, somatosensory, insular, parietal, lateral occipital and temporo-occipital regions more than situation does.',US,
 'increased involvement of the IFG, MFG, SFG, anterior cingulate cortex (ACC), supplementary motor area (SMA), precentral gyrus, postcentral gyrus, insular cortex, SMG, SPL, lOC and middle temporal gyrus (temporo-occipital) when compared with situation',
 'Contrast self-action over self-situation. Twelve regions, IFG, MFG, SFG, ACC, SMA, precentral, postcentral, insula, SMG, SPL, lOC and the temporo-occipital middle temporal gyrus.')
u('fig5-self-interoception-vs-action','In the self-focused task, imagined interoceptive sensations recruit the insula, the precentral and postcentral gyri and the central operculum more than action does.',US,
 'Interoception was associated with increased involvement of the insular cortex, precentral gyrus, postcentral gyrus and central operculum when compared with action',
 'Contrast self-interoception over self-action. Four regions, insula, precentral, postcentral and central operculum.')
u('fig5-self-interoception-vs-situation','In the self-focused task, imagined interoceptive sensations recruit insular, opercular, frontal, cingulate, motor, somatosensory, parietal regions and the putamen more than situation does.',US,
 'increased involvement of the insular cortex, central operculum, parietal operculum, IFG, frontal pole, ACC, SMA, precentral gyrus, postcentral gyrus, SMG, SPL and putamen when compared with situation',
 'Contrast self-interoception over self-situation. Twelve regions, insula, central operculum, parietal operculum, IFG, frontal pole, ACC, SMA, precentral, postcentral, SMG, SPL and putamen (Harvard-Oxford subcortical atlas).')
u('fig5-self-situation-vs-others','In the self-focused task, imagined situations recruit temporal, medial prefrontal, orbitofrontal, posterior midline, occipital and hippocampal regions more than action and more than interoception.',US,
 'The situation vs action contrast and the situation vs interoception contrast forwarded clusters in similar regions, including the temporal pole, superior/middle temporal gyrus, IFG, SFG, frontal pole, medial prefrontal cortex (mPFC), OFC, precuneus, posterior cingulate cortex (PCC), lOC, fusiform gyrus, hippocampus and lingual gyrus',
 'Contrasts self-situation over self-action and self-situation over self-interoception. Thirteen regions, temporal pole, superior or middle temporal gyrus (counted as one), IFG, SFG, frontal pole, mPFC, OFC, precuneus, PCC, lOC, fusiform, hippocampus and lingual gyrus.',
 'A region is present here when it is so in both contrasts. The overlap of the two maps (Dice) is reported for "similar". ')
u('fig5-other-action-vs-interoception','In the other-focused task, attending to actions recruits frontal, motor, somatosensory, parietal, temporo-occipital, lateral occipital and fusiform regions more than attending to interoceptive sensations.',UO,
 'In the OF-task, action was associated with increased involvement of the IFG, MFG, SFG, precentral gyrus, postcentral gyrus, SMG, SPL, middle/inferior temporal gyrus (temporo-occipital), lOC and fusiform gyrus, when compared with interoception',
 'Contrast other-action over other-interoception. Ten regions, IFG, MFG, SFG, precentral, postcentral, SMG, SPL, temporo-occipital middle or inferior temporal gyrus (counted as one), lOC and fusiform.')
u('fig5-other-action-vs-situation','In the other-focused task, attending to actions recruits frontal, motor, somatosensory, parietal, temporo-occipital and lateral occipital regions more than attending to situations.',UO,
 'increased involvement of the IFG, MFG, SFG, frontal pole, precentral gyrus, postcentral gyrus, SMG, SPL, middle/inferior temporal gyrus (temporo-occipital) and lOC, when compared with situation',
 'Contrast other-action over other-situation. Ten regions, IFG, MFG, SFG, frontal pole, precentral, postcentral, SMG, SPL, temporo-occipital middle or inferior temporal gyrus (counted as one) and lOC.')
c('fig5-other-interoception-vs-action','In the other-focused task, attending to interoceptive sensations recruits the left frontal pole more than attending to actions.',UO,
 'Interoception was associated with increased involvement of the left frontal pole when compared with action',
 uni+'Contrast other-interoception over other-action. Reproduced when the left frontal pole is present under one combination of the readings, not reproduced otherwise. The voxel table lists a single cluster for this contrast; other clusters found are reported.')
u('fig5-other-interoception-vs-situation','In the other-focused task, attending to interoceptive sensations recruits parietal, motor, somatosensory, posterior cingulate and frontal regions more than attending to situations.',UO,
 'increased involvement of the SMG, SPL, precentral gyrus, postcentral gyrus, PCC, IFG and frontal pole, when compared with situation',
 'Contrast other-interoception over other-situation. Seven regions, SMG, SPL, precentral, postcentral, PCC, IFG and frontal pole.')
C[-1]['quote']='increased involvement of the SMG, SPL, precentral gyrus, postcentral gyrus, PCC, IFG and frontal pole, when compared with situation'
u('fig5-other-situation-vs-others','In the other-focused task, attending to situations recruits temporal, medial prefrontal, posterior midline, angular, occipital and fusiform regions more than attending to actions and more than attending to interoceptive sensations.',UO,
 'The situation vs action contrast and the situation vs interoception contrast forwarded clusters in similar regions, including the temporal pole, superior/middle temporal gyrus, frontal pole, mPFC, PCC, precuneus, AG, lOC, occipital pole, fusiform gyrus and lingual gyrus',
 'Contrasts other-situation over other-action and other-situation over other-interoception. Eleven regions, temporal pole, superior or middle temporal gyrus (counted as one), frontal pole, mPFC, PCC, precuneus, AG, lOC, occipital pole, fusiform and lingual gyrus.',
 'A region is present here when it is so in both contrasts. The overlap of the two maps (Dice) is reported for "similar". ')
c('fig5-other-interoception-no-insula','Unlike the self-focused task, the other-focused task shows no insula activation for interoception.',
 'Discussion, paragraph 4; Figure 5; voxel_table_other_contrasts.tsv in the code repository',
 'the univariate analyses of the OF-task did not demonstrate insular cortex activation for the interoception class',
 'A claim of absence, judged on the paper\'s own test, the cluster-corrected contrasts other-interoception over other-action and other-interoception over other-situation, by the shared univariate method at the printed threshold z = 2.7 (O4, reading a). Reproduced when the insula is present in neither contrast by the region rule (header), not reproduced when it is present in either. The highest z in the insula and the number of significant voxels are given either way, with z = 2.58 as a variant. Details O1, O2 and O6 are taken at their reading a.')
class D(yaml.SafeDumper): pass
import sys
body=yaml.dump({'schema_version':2,'paper':'doi:10.1093/scan/nsx037','claims':C},Dumper=D,sort_keys=False,width=104,allow_unicode=True)
open(sys.argv[1],'w').write(HEAD+body)
E
python3 $TMPDIR/scripts/gen.py claims/oosterwijk-2017.yaml
python tools/claims_check.py claims/oosterwijk-2017.yaml paper/10.1093-scan-nsx037.txt
echo ----; python tools/claims_check.py claims/oosterwijk-2017.yaml paper/10.1093-scan-nsx037.txt $TMPDIR/supp.txt
grep -nE "—|–|\brather\b" claims/oosterwijk-2017.yaml; grep -nE "^\s+[a-z_]+: ['\"]|^- about: '" claims/oosterwijk-2017.yaml; awk 'length>112' claims/oosterwijk-2017.yaml; git status --short | head
python3 -c "
import yaml;d=yaml.safe_load(open('claims/oosterwijk-2017.yaml'))['claims']
print(len(d),*[sum(k in c for c in d) for k in ('quote','statistics','criterion','expected')])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/scripts/gen.py'; s=open(p).read()
a=s.index('# - (O2)'); b=s.index('# - (O3)')
s=s[:a]+'''# - (O2) Confound regressors and temporal derivatives. Never stated. Readings (a) the design as the Methods
#   word it, one double gamma regressor per trial or condition and nothing added; (b) with the six motion
#   parameters; (c) with temporal derivatives. Prewhitening is not mentioned either; FEAT's own (FILM) is
#   used, as the Methods name FEAT and report no change to it.
'''+s[b:]
open(p,'w').write(s)
E
python3 $TMPDIR/scripts/gen.py claims/oosterwijk-2017.yaml
python tools/claims_check.py claims/oosterwijk-2017.yaml paper/10.1093-scan-nsx037.txt $TMPDIR/supp.txt
grep -nE "—|–|\brather\b" claims/oosterwijk-2017.yaml; git status --short claims paper; sed -n 100,260p claims/oosterwijk-2017.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/oosterwijk-2017.yaml`: 33 claims, and nothing the claims needed was missing.

**Quote check:** run exactly as you gave it, with only `paper/10.1093-scan-nsx037.txt`, `claims_check.py` reports 27 problems. 18 are quotes and 9 are p-values, and all of them come from the supplement. The supplement is only in `paper/` as a `.docx`, which the checker can't read. I extracted its text to a temporary file and passed it as a second text, which gives 0 problems. The next reader has to do the same; the file's header says so.

## Text and code read
- **Article:** the PubMed Central full text (PMC5490677), including Methods and legends. There was no PDF, and the main figure images were not supplied.
- **Supplement:** `nsx037_supp.docx`, all text, tables and figure images.
- **Code:** `lukassnoek/SharedStates` at `8be60c7c` and `lukassnoek/skbold` (branch SharedStates) at `8f791d72`.
- **Authors' printed results:** the notebooks show the authors' own outputs, including per-subject scores, and I saw these. I did not look at the dataset's files.

## Claims

| | Count |
|---|---|
| Claims | 33 |
| With quotes | 33 |
| With statistics | 15 |
| With expected values | 12 |
| With criteria | 33 |

They cover self and cross decoding, recall, individual differences, other-to-self decoding, condition-average decoding, the optimization set, success ratings, the weight map and the univariate contrasts.

## Details the paper leaves open
- **High-pass filter:** 100 s (the FEAT default), or none.
- **Confound regressors:** nothing added, six motion parameters, or temporal derivatives.
- **Bonferroni count:** 3 tests (best supported by the supplement), or 6.
- **Univariate voxel threshold:** the paper prints "0.005 (z = 2.7)", but p = 0.005 is z = 2.58. Both are readings.
- **Registration to standard space:** nonlinear (FNIRT), or linear.
- **Combining the two self-task runs:** fixed effects, stated as an assumption.
- **Condition-average scores:** averaged over folds, or pooled counts.
- **Weight map:** absolute value taken after averaging over iterations (as in the code), or before.
- **Parameter search:** the settings held fixed during the first step are assumed to be the final ones.

Some cut-offs are the registry's own, because the paper gives no rule. Examples are how many named regions must be present and what counts as "two groups" of subjects. Each is labelled that way.

## Where the code departs from the Methods
The criteria follow the Methods, and the code's choice is kept as a variant:
- The code selects voxels before standardizing, and scales class means by their standard deviation.
- It leaves undefined precision unset in the permutations.

## Gaps and inconsistencies
- **Not in the repository:** the FEAT design files, the preprocessing scripts and the parameter-search code. The paper also doesn't say which two subjects were excluded.
- **Numbers taken from images or notebooks:** Figure 3's values come from Supplementary Figure 5 and the authors' notebook. Supplementary Figure 8 shows bars only, so its values come from a notebook.
- **Supplementary Figure 8:** its legend says all scores except interoception in the cross-analysis have p < 0.001. The notebook disagrees, for example p = 0.098 for action recall in the cross-analysis. This and smaller mismatches are listed in the header.

## End of run

39 turns, 5 minutes, $2.63 at API prices, result: success.
