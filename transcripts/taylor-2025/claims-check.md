# taylor-2025 · claims-check · run 52565460703

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims | head -50; wc paper/*.txt; for f in paper/*.txt; do python tools/claims_check.py claims/taylor-2025.yaml $f; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/taylor-2025.yaml"
}
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Taylor, Sinn, Iaia & Fiebach (2025), "Beyond Letters: Optimal Transport as a Model for
2	# Sub-Letter Orthographic Processing", Neurobiology of Language, doi:10.1162/nol.a.19.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read. The published article as served by PubMed Central (PMC12534030, open access JATS): main
7	# text, Methods and figure legends; and the Supplementary Materials (PDF, 32 pages, sections A to G),
8	# read from text extracted from the PDF. "Supp. A" to "Supp. G" below are its sections. The PDF of the
9	# article was not supplied, so its figures were read from the figure files in the authors' repository
10	# (fig/, same commit as the code). The supplement is a PDF only, so tools/claims_check.py run on the
11	# main text alone reports the quotes from it as not found; they are found when the extracted text of
12	# the PDF is given as well. The main text prints the lower bound of one interval as "[-008, 0.036]", a
13	# misprint for -0.008 (Figure 4 shows it), so the checker reports that value too.
14	#
15	# Code read. https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa (the paper's link), commit
16	# cb102ba93b93bb3aa8ae1e5c411bbb7ff503814a. It holds the model RDMs (00_get_orth_model_rdms.py,
17	# 01_get_corpus_model_rdms.py), preprocessing (02_preprocessing.py), neural RDMs and noise ceiling
18	# (03_get_neural_rdms.py), the Bayesian models (04_rsa.R to 10_sensitivity_analysis.R), the figure code
19	# (fig_code/), the letter-image library (scold/), the font (Arial-Lgt.ttf) and the computed model RDMs
20	# (stim_sim/, including those of the ANN layers). No script that trains the ANNs was seen in it. The
[... 569 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5109153f-9d5e-475a-a5ed-4af28b4b3df4/tool-results/b57dgr6lg.txt

Preview (first 2KB):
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
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; cut -c1-100000 paper/10.1162-nol.a.19.txt | head -c 48000
```

**Agent calls Bash**

```bash
tail -c +48001 paper/10.1162-nol.a.19.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i "^#" docs/protocol.md; awk '/^## Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md; grep -ln "^checks" claims/*.yaml | head -5; git status --short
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
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 174 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-nol.a.19.txt",
 "limit": 130
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftotext pdftoppm; python -c "import fitz" ; python -c "import pypdf"; python -c "import pdfplumber"; grep -A40 "^checks" claims/abadchi-2020.yaml; sed -n 1,60p tools/claims_check.py
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pdfplumber
ModuleNotFoundError: No module named 'pdfplumber'
checks:
- date: 2026-12-27
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text and the figure images on the publisher's site (version 3). The six
    p-values the checker does not find were in the file before and are in the text as powers of ten.
[... 93 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-nol.a.19.txt",
 "offset": 129,
 "limit": 50
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which gs mutool qpdf pdftocairo node uv pip; python --version; python -m pip download pypdf -d $TMPDIR/w --no-deps 2>&1 | tail -3
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-nol.a.19.supp-nol-6-1-19-s001.pdf",
 "pages": "1-16"
}
```

```
/opt/hostedtoolcache/node/22.24.0/x64/bin/node
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
Python 3.13.18
Downloading pypdf-7.4.2-py3-none-any.whl (441 kB)
Saved /tmp/claude-1001/w/pypdf-7.4.2-py3-none-any.whl
Successfully downloaded pypdf
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w && python -m pip install -q --target $TMPDIR/lib pypdf pypdfium2 pillow 2>&1 | tail -2
cd - >/dev/null
cat > $TMPDIR/x.py <<E
import sys; sys.path.insert(0,sys.argv[1])
import pypdf
r=pypdf.PdfReader(sys.argv[2])
open(sys.argv[3],'w').write("\n".join(f"[[p{i+1}]]\n"+p.extract_text() for i,p in enumerate(r.pages)))
E
python -I $TMPDIR/x.py $TMPDIR/lib paper/*.pdf $TMPDIR/supp.txt; wc $TMPDIR/supp.txt; python tools/claims_check.py claims/taylor-2025.yaml paper/*.txt $TMPDIR/supp.txt; echo $TMPDIR
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-nol.a.19.txt",
 "offset": 178,
 "limit": 40
}
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent**

Main text is read and all quotes resolve once the supplement's text is included; the only remaining checker line is the paper's "−008" misprint. Now reading the supplement and its figures.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp.txt"
}
```

```
1	[[p1]]
2	SUPPLEMENTARY MATERIALS 1
3	Supplementary Materials for Beyond Letters: Optimal Transport as a
4	Model for Sub-Letter Orthographic Processing
5	Contents
6	A Calculation of Distance Metrics (Model RDMs) 2
7	B Changes to the Independent Components Analysis in Preprocessing 8
8	C Participant Exclusions 15
9	D RSA Analyses with Control RDMs 16
10	E Bayesian Modelling Overview 22
11	F Sensitivity Analysis 25
12	G Details on ANN Model Training and Feature Extraction 27
13	[[p2]]
14	SUPPLEMENTARY MATERIALS 2
15	A Calculation of Distance Metrics (Model RDMs)
16	Jaccard Distance
17	The Jaccard index (Gilbert, 1884; Jaccard, 1901) provides a useful description of the
18	degree of overlap between two sets. It can also be applied to describe overlap between
19	geometric figures, where these shapes are conceived of as sets, and their composite
20	features as set members. For instance, the measure is commonly applied in optimising
[... 1085 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/r.py <<E
import sys; sys.path.insert(0,sys.argv[1])
import pypdfium2 as p, re
d=p.PdfDocument(sys.argv[2]); 
for i in range(len(d)):
    t=d[i].get_textpage().get_text_range()
    print(i+1, re.findall(r'(?:Supplementary )?Figure \d+[^\n]{0,60}',t)[:4])
    d[i].render(scale=2).to_pil().save(f"{sys.argv[3]}/p{i+1}.png")
E
python -I $TMPDIR/r.py $TMPDIR/lib paper/*.pdf $TMPDIR/w
curl -sIL https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa | head -5
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q --filter=blob:none --no-checkout https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa repo 2>&1 | tail -3; cd repo && git log --oneline | head -3; git ls-tree --name-only HEAD; git ls-tree --name-only HEAD fig/ fig_code/ | head -80
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/p21.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/p25.png"
}
```

```
warning: filtering not recognized by server, ignoring
warning: filtering not recognized by server, ignoring
cb102ba regenerate all figures
a8d6669 regenerate all estimates
a37c61e add participants.tsv to project tree
00_get_orth_model_rdms.py
01_get_corpus_model_rdms.py
02_preprocessing.py
03_get_neural_rdms.py
04_rsa.R
05_ot_geom.R
06_jacc_geom.R
07_rsa_anns.R
08_controls_rsa.R
09_controls_rsa_all_chs.R
10_sensitivity_analysis.R
AC-64.bvef
Arial-Lgt.ttf
Dockerfile
Helvetica.ttf
[... 80 more lines not kept]
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/repo; mkdir -p ../o; for f in fig/main_analysis.png fig/tc_joined_CrI.png fig/jacc_ot_geom_poi_p1_joined.png fig/ANN_joined.png fig/controls.png fig/posterior_poi_partial.png; do git show HEAD:$f > ../o/$(basename $f); done; git show HEAD:fig/tc_joined_CrI_bf.pdf > ../o/bf.pdf; ls -la ../o; for f in 0[0-4]*.py 04_rsa.R; do :; done; git show HEAD:02_preprocessing.py; echo =======; git show HEAD:03_get_neural_rdms.py; echo ======; git show HEAD:04_rsa.R
```

```
<persisted-output>
Output too large (40.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5109153f-9d5e-475a-a5ed-4af28b4b3df4/tool-results/bcg2bp4mx.txt

Preview (first 2KB):
total 1484
drwxr-xr-x  2 runner runner   4096 Dec 29 17:00 .
drwx------ 10 runner runner   4096 Dec 29 17:00 ..
-rw-r--r--  1 runner runner 339565 Dec 29 17:00 ANN_joined.png
-rw-r--r--  1 runner runner 121104 Dec 29 17:00 bf.pdf
-rw-r--r--  1 runner runner 453104 Dec 29 17:00 controls.png
-rw-r--r--  1 runner runner 183399 Dec 29 17:00 jacc_ot_geom_poi_p1_joined.png
-rw-r--r--  1 runner runner 120326 Dec 29 17:00 main_analysis.png
-rw-r--r--  1 runner runner  40323 Dec 29 17:00 posterior_poi_partial.png
-rw-r--r--  1 runner runner 244034 Dec 29 17:00 tc_joined_CrI.png
# -*- coding: utf-8 -*-

# %%
# import modules
import os.path as op

[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo; git show HEAD:00_get_orth_model_rdms.py; for f in 05_ot_geom.R 06_jacc_geom.R 07_rsa_anns.R; do echo "=== $f"; git show HEAD:$f | grep -nE "lkj|iter|warmup|chains|eta|filter\(" ; done
```

```
# -*- coding: utf-8 -*-

# %% import modules ======================
import os
n_threads = str(1)
os.environ["OMP_NUM_THREADS"] = n_threads
os.environ["OPENBLAS_NUM_THREADS"] = n_threads
os.environ["MKL_NUM_THREADS"] = n_threads
os.environ["VECLIB_MAXIMUM_THREADS"] = n_threads
os.environ["NUMEXPR_NUM_THREADS"] = n_threads

import scold
from scold import draw, text_arr_sim, arr_sim, text_arr_sim_wasserstein

import os.path as op
import pandas as pd
import numpy as np
from tqdm import tqdm
from string import ascii_lowercase

[... 298 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo; for f in 08_controls_rsa.R 10_sensitivity_analysis.R fig_code/99_plot_ica_N_change_examples.py; do echo "=== $f"; git show HEAD:$f; done | cut -c1-200 | head -420; git ls-tree -r --name-only HEAD stim_sim | head -40; git show HEAD:README.md | head -60
```

```
=== 08_controls_rsa.R
library(readr)
library(dplyr)
library(purrr)
library(tidyr)
library(brms)
library(ggplot2)
library(ggdist)
# library(fda)
library(patchwork)

library(parallel)

n_cores <- parallel::detectCores(all.tests=FALSE, logical=TRUE)
# n_cores <- 14
# options(loo.cores = n_cores)

set.seed(1)

stim_sim <- left_join(
[... 500 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo; git show HEAD:02_preprocessing.py | sed -n 45,420p
```

```
info['lowpass'] = float(h_freq)

    raw_out = mne.io.RawArray(
        data=np.vstack([ch_data, non_ch_data]),
        info=info,
        first_samp=raw.first_samp
    )

    return raw_out

# %%
# settings

# maximum number of mistakes (false positives + false negatives)
max_mistakes = 50

# max number of channels to interpolate
max_chs_interp = 8

# min number of trials in the cleaned dataset
[... 250 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo; git show HEAD:03_get_neural_rdms.py; git show HEAD:04_rsa.R | grep -nE "lkj|iter|bf_|> 0|hdi" ; cd ../; curl -s https://raw.githubusercontent.com/rsagroup/rsatoolbox/v0.1.3/src/rsatoolbox/rdm/calc.py | sed -n 1,140p | grep -n "average\|unique\|sort" ; curl -s https://raw.githubusercontent.com/rsagroup/rsatoolbox/v0.1.3/src/rsatoolbox/util/data_utils.py | head -60; curl -s https://raw.githubusercontent.com/rsagroup/rsatoolbox/v0.1.3/src/rsatoolbox/data/computations.py | head -60
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/o/main_analysis.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/o/tc_joined_CrI.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/o/jacc_ot_geom_poi_p1_joined.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/o/ANN_joined.png"
}
```

Result: the fetched text is not kept.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://raw.githubusercontent.com/rsagroup/rsatoolbox/v0.1.3/src/rsatoolbox
curl -s $B/rdm/calc.py | sed -n 25,260p; curl -s $B/inference/noise_ceiling.py | sed -n 85,170p; curl -s $B/util/inference_util.py | grep -n -A45 "def pool_rdm"; curl -s $B/rdm/rdms.py | grep -n -A45 "def sort_by"
```

```
calculates an RDM from an input dataset

    This should usually be called with the method and the descriptor argument
    to specify the dissimilarity measure and which observations in the dataset
    belong to which condition.

    Args:
        dataset (rsatoolbox.data.dataset.DatasetBase):
            The dataset the RDM is computed from
        method (String):
            a description of the dissimilarity measure (e.g. 'Euclidean')
        descriptor (String):
            obs_descriptor used to define the rows/columns of the RDM
        noise (numpy.ndarray):
            dataset.n_channel x dataset.n_channel
            precision matrix used to calculate the RDM
            used only for Mahalanobis and Crossnobis estimators
            defaults to an identity matrix, i.e. euclidean distance

    Returns:
[... 309 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo; git ls-tree -r --name-only HEAD scold; git show HEAD:07_rsa_anns.R | sed -n 1,75p; git show HEAD:fig_code/99_plot_ica_N_change_examples.py | grep -nE "filter|n_components|explained|sub|random|proba"; git show HEAD:fig_code/99_plot_ica_filter_change_examples.py | grep -nE "filter|n_components|explained|random|proba"; git show HEAD:scold/arr_sim.py | grep -n -A75 "def partial_gromov_wasserstein"
```

```
scold/arr_sim.py
scold/bubbles.py
scold/draw.py
scold/phase.py
scold/rumelhart.py
scold/string_sim.py
scold/text_arr_sim.py
scold/text_arr_sim_wasserstein.py
scold/utils.py
library(readr)
library(dplyr)
library(purrr)
library(brms)
library(tidybayes)

library(parallel)

# short function for calculating the population SD
pop_sd <- function(x) sqrt((length(x)-1)/length(x)) * sd(x)

[... 199 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo; git show HEAD:scold/text_arr_sim_wasserstein.py | grep -v "^ *#" | sed -n 1,420p
```

```
"""Functions for calculating array similarity metrics for text"""

import numpy as np
from matplotlib import pyplot as plt
from scipy.optimize import minimize

from scold import draw
from scold import arr_sim
from scold import utils

def text_arr_sim(a, b=None, font_a='arial.ttf', font_b='arial.ttf', b_arr=None, measure='partial_wasserstein', translate=None, fliplr=False, flipud=False, size=100, scale_val=1.0, rotate_val=0.0, translate_prop_val_x=0.0, translate_prop_val_y=0.0, plot=False, partial_wasserstein_kwargs={'scale_mass':True, 'mass_normalise':True, 'distance_normalise':True, 'ins_weight': 0.0, 'del_weight': 0.0}, **kwargs):
    """Calculate similarity metrics for two strings of text, translated to achieve optimal overlap.
    
    Parameters
    ----------
    a : str
    b : str, optional
        Must be defined if `b_arr` is not. Ignored if `b_arr` is defined.
    font_a : str, optional
        `.ttf` font to use to build text array from `a`
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > r2.py <<E
import sys; sys.path.insert(0,sys.argv[1])
import pypdfium2 as p
from PIL import Image
p.PdfDocument("o/bf.pdf")[0].render(scale=3).to_pil().save("o/bf.png")
im=p.PdfDocument(sys.argv[2])[20].render(scale=8).to_pil(); print(im.size)
w,h=im.size; im.crop((int(.27*w),int(.19*h),int(.83*w),int(.43*h))).resize((1800,1090)).save("o/f9a.png")
E
python -I r2.py $TMPDIR/lib paper/*.pdf
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/repo; git show HEAD:fig_code/99_plot_ica_N_change_examples.py | sed -n 205,365p; echo ======FILTER; git show HEAD:fig_code/99_plot_ica_filter_change_examples.py | sed -n '205,212p;222,375p'
```

```
new_chs_to_interp = []

print(f'\nPREPROCESSING {subj_id} up to ICA\n')

# will contain metadata for this participant
subj_metadata = {'subj_id': subj_id}

# import EEG
raw = mne_bids.read_raw_bids(subj_eeg_path)
raw.load_data()

# check sampling frequency
assert raw.info['sfreq'] == 1000

# set electrode locations =============

mon = mne.channels.read_custom_montage('AC-64.bvef', head_size=head_radius_m)
raw.set_montage(mon)

# get event triggers ==================
[... 304 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo; git show HEAD:scold/arr_sim.py | sed -n 616,700p; git show HEAD:scold/arr_sim.py | grep -n "trans_manual" ; git show HEAD:scold/text_arr_sim.py | grep -nE "translate|pad" | head -40; git show HEAD:scold/utils.py | grep -n -A25 "def pad"; git show HEAD:scold/draw.py | grep -nE "crop|def |any" | head -30
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/o/f9a.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/o/bf.png"
}
```

```
"""

    # coordinates of mass
    xs = np.transpose(np.array(np.where(a_arr!=0)))
    xt = np.transpose(np.array(np.where(b_arr!=0)))

    # distance kernels
    C1 = sp.spatial.distance.cdist(xs, xs)
    C2 = sp.spatial.distance.cdist(xt, xt)

    # normalise the distance kernels
    C1 /= C1.max()
    C2 /= C2.max()

    # get mass values that correspond to the indices of values (hist)
    p = a_arr.flatten()[a_arr.flatten()!=0]
    q = b_arr.flatten()[b_arr.flatten()!=0]

    if scale_mass:
        # scale such that there is equal total mass between in both arrays
[... 199 more lines not kept]
```

Result: no output.

Result: no output.

**Agent**

The code turned up two things the claims file gets wrong or misses: how untranslated Jaccard images are positioned, and which filter copies the Supp. B figures used. Confirming both before editing.

**Agent calls Bash**

```bash
cd $TMPDIR/repo; git show HEAD:scold/utils.py | sed -n 141,185p; git show HEAD:02_preprocessing.py | grep -niE "break|annot|3 s|crop|1\.1"; git show HEAD:scold/text_arr_sim.py | sed -n 62,116p; git show HEAD:scold/arr_sim.py | sed -n 318,345p; git show HEAD:scold/arr_sim.py | grep -n -A60 "def translate_ov" | grep -vE '^\S+ +(>>>|array)' | tail -30
```

**Agent calls Bash**

```bash
python - <<E
import json
s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['properties'].get('checks'),indent=1)[:1800])
E
awk '/^## Verifier/{exit} 1' docs/protocol.md | grep -n -i "partially" | head
```

```
assert len(mat1.shape)==2
    assert len(mat2.shape)==2
    # get the max dimensions of both
    max_dims = [np.max([mat1.shape[i], mat2.shape[i]]) for i in range(2)]
    # get the amount of padding needed
    mat1_diff = np.abs([mat1.shape[i] - max_dims[i] for i in range(len(max_dims))])
    mat2_diff = np.abs([mat2.shape[i] - max_dims[i] for i in range(len(max_dims))])
    # if any odd numbers, add 1 to the diff for each array    
    mat1_modulo = mat1_diff % 2
    mat2_modulo = mat2_diff % 2
    mat1_diff += mat1_modulo
    mat2_diff += mat2_modulo
    # account for possible difference in size
    mat1 = np.pad(mat1, [(0, mat2_modulo[0]), (0, mat2_modulo[1])], constant_values=constant_values)
    mat2 = np.pad(mat2, [(0, mat1_modulo[0]), (0, mat1_modulo[1])], constant_values=constant_values)
    # pad to be the same size
    mat1_pad_size = [(int(mat1_diff[i]/2), int(mat1_diff[i]/2)) for i in range(len(mat1_diff))]
    mat2_pad_size = [(int(mat2_diff[i]/2), int(mat2_diff[i]/2)) for i in range(len(mat2_diff))]
    mat1 = np.pad(mat1, mat1_pad_size, constant_values=constant_values)
    mat2 = np.pad(mat2, mat2_pad_size, constant_values=constant_values)
[... 141 more lines not kept]
```

```
{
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
   "date": {
    "type": "string",
    "format": "date"
   },
   "kind": {
    "enum": [
     "agent",
     "person"
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
p='claims/taylor-2025.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
r('''pixels. "-" compares the cropped images at their default positions (aligned at the top left); R, S and
#   T minimise''','''pixels. "-" compares the cropped images at their default positions, which the paper does not define for
#   the two measures apart. In the code (scold/) the Wasserstein images share their top left corner, and the
#   Jaccard images are padded to equal size and centred on each other (pad_for_translation, pad=False). This
#   holds for every variant without T (-, R, S, RS) and is followed here; Jaccard images aligned at the top
#   left, the origin the Methods name for translation, are shown as a variant. R, S and T minimise''')
r('''40 Hz, so the ICA was in effect fitted to 1 to 40 Hz. Supp. B reports that this cutoff changes little.
''','''40 Hz, so the ICA was in effect fitted to 1 to 40 Hz. The scripts behind the figures of Supp. B differ
#   from each other in this. 99_plot_ica_N_change_examples.py (Supp. Figures 3 to 5) makes the 1 to 100 Hz
#   copy from the unfiltered data, as the Methods say; 99_plot_ica_filter_change_examples.py (Supp. Figures
#   6 and 7) makes both of its copies from the 0.1 to 40 Hz data.
''')
r('''#   times the larger image dimension, on a logistic scale.
''','''#   times the larger image dimension, on a logistic scale.
# V6, breaks. The Methods fit the ICA without the between-block breaks. 02_preprocessing.py and the two
#   scripts of Supp. B have no step that finds or cuts them; ica.fit gets the whole recording, less any
#   segment the raw file itself marks as bad. V6 is shown together with V3, wherever V3 is.
''')
r('''  source: Materials and Methods, Preprocessing, paragraph 4; the criteria are in Supplementary Materials C
  quote: Finally, we verified that all participants satisfied the criteria for inclusion in the analysis
    concerning minimal trial numbers
''','''  source: Supplementary Materials C, paragraph 1; Materials and Methods, Preprocessing, paragraph 4 (trial
    numbers only)
  quote: No participants were excluded according to these criteria.
''')
r('''    random_state 97, 1 to 100 Hz copy). Explained''','''    random_state 97, 1 to 100 Hz copy made from the unfiltered data, as in the script of these figures, so
    V3 does not apply; V6 is shown as a variant). Explained''')
r('''averaged over all letters (sub-12). Both fits as in supp-b-ica-64-components-fail with 32 components. Supp.
''','''averaged over all letters (sub-12). Both fits as in supp-b-ica-64-components-fail with 32 components, each copy
    made from the unfiltered data, as the text describes. The code's way, both copies made from the 0.1 to 40 Hz
    data (99_plot_ica_filter_change_examples.py, see V3), is shown as a variant; it makes the two copies nearly the
    same by construction, and Supp. Figure 7 was drawn from it. The ERPs average all letter epochs without the
    amplitude rejection, as in that script. V6 is shown as a variant. Supp.
''')
r('''a similar pattern for Jaccard and Wasserstein distance; Wasserstein distance keeps unique variance.''','''a similar pattern for Jaccard and Wasserstein distance; Wasserstein distance still accounts for much unique variance.''')
r('''Wasserstein partial correlation just includes zero, so it is reported and does not decide. Variants''','''Wasserstein partial correlation just includes zero, so it is reported and does not decide. "Much" unique variance has
    no measure in the paper; the size of the partial correlation is reported. Variants''')
r('''correlation is smaller than its plain correlation. The paper infers the
    sharing from this drop; the correlation of the size RDM with the Jaccard RDM in the same model is reported beside it. Variants V1 and V2 are shown.''','''correlation is smaller than its plain correlation. The paper does not say what shows the sharing. The drop from the
    plain to the partial correlation, both drawn in Figure 9b, is used as an assumption; it can also come from the other
    RDMs of the model, so the correlation of the size RDM with the Jaccard RDM in the same model is reported beside it.
    Variants V1 and V2 are shown.''')
r('''    the reference of Figure 7. Reproduced when''','''    the first model in each panel of Figure 7. Reproduced when''')
r('''reported as a variant, and so are V1, V2 and V5.''','''reported as a variant, and so are V1, V2, V5 and the Jaccard images aligned at the top left (G).''')
r('''    do. Variants V1, V2 and V5 are shown.
- id: fig7b-j''','''    do. Variants V1, V2, V5 and the Jaccard images aligned at the top left (G) are shown.
- id: fig7b-j''')
r('''outcome is reproduced on the weaker reading and the notes say so. Variants V1 and V2 are shown.''','''outcome is reproduced on the weaker reading and the notes say so. Variants V1, V2 and the Jaccard images aligned at the
    top left (G) are shown.''')
r('''the number of pairs is reported. Variants
    V1 and V2 are shown.''','''the number of pairs is reported. Variants
    V1, V2, V5 and the Jaccard images aligned at the top left (G) are shown.''')
r('''with the highest posterior median. It
    counts as deep''','''with the highest posterior median. The
    paper does not define "deep"; as an assumption, a layer counts as deep''')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-29
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the main text, the supplement (text extracted from the PDF, and its Figures 9 and 10 as
    images), the paper's code at commit cb102ba, the figure files in its fig/ folder and rsatoolbox 0.1.3. The
    repository's EEG, epochs, neural RDMs, noise ceilings, estimates and preprocessing table were not opened.
  - All 32 quotes are found when the supplement's text is given to the checker with the main text. The one
    value it does not find, -0.008 in fig4-jaccard-correlation, is printed "-008" and agrees with Figure 4.
  - Opening comment, G, the file said that all images at default positions are aligned at the top left. In
    the code that is true of Wasserstein distance only; Jaccard images without T are centred on each other.
    Corrected, with the top left alignment as a variant.
  - fig7-invariance-no-gain-poi, fig7b-p1-jaccard-variability, fig7b-jaccard-translation-worst and
    fig7-wasserstein-outperforms-jaccard, that variant added, since each uses Jaccard variants without T. V5
    added to the last, which also uses the Wasserstein variants with T.
  - fig7-invariance-no-gain-poi, "the reference of Figure 7" replaced; the paper calls no variant a reference.
  - Opening comment, V3, removed the remark that Supp. B shows the cutoff to matter little. The script of Supp.
    Figures 6 and 7 filters both copies from data already low-passed at 40 Hz, so it cannot show this for the ERPs.
  - Opening comment, V6 added. The Methods leave the breaks out of the ICA fit and the code has no such step.
  - supp-b-ica-64-components-fail, says from which data the 1 to 100 Hz copy is made; the script of these figures
    uses the unfiltered data, unlike 02_preprocessing.py.
  - supp-b-ica-lowpass-similar, the text's method (copies from the unfiltered data) is the main test and the
    script's is a variant; the epochs averaged, which the script settles, are now given.
  - supp-c-no-exclusions, the quote covered trial numbers only and the statement covers three criteria; replaced by
    the sentence of Supp. C that states the finding, and the source put in that order.
  - supp-d-controls-do-not-explain, the statement left out "much" (Supp. D, "still accounted for much unique
    variance"); added, and named as without a measure.
  - supp-d-visual-size-early, the criterion said that the paper infers the shared variance from the drop between
    plain and partial correlation. The paper does not say so; it is now marked as an assumption.
  - fig8-deep-not-final-layers, the second half of the layers as the meaning of "deep" is not in the paper; now
    marked as an assumption.
  - Not settled, fig7-invariance-no-gain-poi, the paper names no test for "did not seem to greatly increase".
    The rule of non-overlap with the median of "-" is not used; the criterion compares the 89% HDIs, which the
    figure plots, and the outcome rests on that choice.
  - Not settled, supp-b-ica-lowpass-similar, supp-d-letter-frequency-late, fig8-anns-similar-to-wasserstein and
    fig8-architectures-compared, the paper gives no measure for "similar" or "clear", so the outcomes rest on
    the readings named in the criteria.
  - Not settled, O1, the window for responses that drop an epoch is ambiguous in the text and absent from the code.
  - Not settled, V1 and V2 were confirmed by reading the source only. If they hold, the printed numbers come from
    RDMs that differ from those the Methods describe.
'''
open(p,'w').write(s)
E
python $TMPDIR/ed.py && grep -n "reference of\|wholly above" claims/taylor-2025.yaml
```

```
493:    the first model in each panel of Figure 7. Reproduced when no variant has an 89% HDI wholly above that of "-"; not reproduced when one has.
624:  - fig7-invariance-no-gain-poi, "the reference of Figure 7" replaced; the paper calls no variant a reference.
```

**Agent calls Bash**

```bash
python - <<'E'
p='claims/taylor-2025.yaml'; s=open(p).read()
a='''    The rule of non-overlap with the median of "-" is not used; the criterion compares the 89% HDIs, which the
    figure plots, and the outcome rests on that choice.
'''
assert s.count(a)==1
s=s.replace(a,'''    The criterion compares the 89% HDIs, which the figure plots, and the outcome rests on that choice.
''')
open(p,'w').write(s)
E
python tools/claims_check.py claims/taylor-2025.yaml paper/*.txt; echo ---; python tools/claims_check.py claims/taylor-2025.yaml paper/*.txt $TMPDIR/supp.txt
grep -niE "\brather\b|—" claims/taylor-2025.yaml
python - <<'E'
import yaml,subprocess
o=yaml.safe_load(subprocess.check_output(['git','show','HEAD:claims/taylor-2025.yaml'])); n=yaml.safe_load(open('claims/taylor-2025.yaml'))
print([c['id'] for c in o['claims']]==[c['id'] for c in n['claims']], [c['id'] for c,d in zip(o['claims'],n['claims']) if c!=d], len(n['checks'][0]['changes']), all(isinstance(x,str) for x in n['checks'][0]['changes']))
E
git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file for `taylor-2025` is **ready for an attempt** (`ready: true`). I corrected 10 of the 33 claims and three of the opening-comment definitions; no expected value, tolerance or claim id changed.

## Checker result
`claims/taylor-2025.yaml: 33 claims, 32 quotes, 8 statistical values, 1 problems`

- **The one problem is a misprint in the paper.** It prints -0.008 as "-008" in the Jaccard interval, and Figure 4 agrees with -0.008.
- **This result needs the supplement's text**, which I extracted from the PDF. With only the stored `.txt`, the checker reports 9 problems: that value and 8 quotes that exist only in the supplement. One of the 8 is new, from my change to `supp-c-no-exclusions`.

I also checked the file against the paper's code and figures. I did not open the repository's EEG data or derived results.

## Changes
**Opening comment**
- **Image alignment (G):** the file said all untransformed images are aligned at the top left. In the code that is true only for Wasserstein; Jaccard images are centred on each other. Top-left alignment is now a variant.
- **ICA filter (V3):** I removed the remark that Supp. B shows the filter cutoff matters little. The script for that comparison filters both copies from data already cut at 40 Hz.
- **ICA breaks (V6, new):** the Methods leave the breaks between blocks out of the ICA fit, but the code has no such step.

**Claims**
- **`fig7-invariance-no-gain-poi`, `fig7b-p1-jaccard-variability`, `fig7b-jaccard-translation-worst`, `fig7-wasserstein-outperforms-jaccard`:** added the top-left Jaccard variant. The last also gains V5 (translation bounds), and the first no longer calls "-" the paper's reference.
- **`supp-b-ica-64-components-fail`, `supp-b-ica-lowpass-similar`:** now say which data each ICA copy is made from. The second follows the text, with the script's method as a variant.
- **`supp-c-no-exclusions`:** the quote covered only trial numbers, so I replaced it with the Supp. C sentence covering all three criteria.
- **`supp-d-controls-do-not-explain`:** restored "much" unique variance.
- **`supp-d-visual-size-early`:** the criterion credited the paper with an inference it does not make; it is now marked as an assumption.
- **`fig8-deep-not-final-layers`:** the paper does not define "deep", so the cut-off is now marked as an assumption.

I found no main finding without a claim, and no claim from outside this paper.

## Still open
- The paper gives no measure or test for "similar", "clear" or "did not greatly increase". Those outcomes rest on the readings named in the criteria.
- The time window in which a response drops an epoch is ambiguous in the text and missing from the code. Both readings are to be run.
- From reading the source, the code averages over time where the Methods concatenate samples (V1). It also appears to mislabel ß, ä, ö and ü in the neural distance matrices (V2). If so, the printed numbers do not come from the method the paper describes.

## End of run

40 turns, 3 minutes, $2.25 at API prices, result: success.
