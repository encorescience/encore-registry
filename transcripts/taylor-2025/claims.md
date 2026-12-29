# taylor-2025 · claims · run 52559497769

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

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
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*.txt; grep -n '^#' docs/protocol.md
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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*[Rr]eader/{p=1} /^## /&&!/[Rr]eader/{p=0} p' docs/protocol.md | head -c 28000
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
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*; cat papers/datasets/taylor-2025.yaml; ls papers | head; git status --short | head
```

**Agent calls Bash**

```bash
f=$(ls paper/*.txt | head -1); fold -s -w 1500 "$f" | head -c 28000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=paper/10.1162-nol.a.19.txt; tail -c +27500 "$f" | fold -s -w 1500 | head -c 28500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=paper/10.1162-nol.a.19.txt; tail -c +55500 "$f" | fold -s -w 1500 | head -c 12000; which pdftotext; pdfinfo paper/*.pdf | tail -8; grep -n "github\|osf.io\|zenodo" $f | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=paper/10.1162-nol.a.19.txt; tail -c +67200 "$f" | fold -s -w 1500 | head -c 7500; python -c "import fitz" ; python -c "import pypdf"; python -c "import pdfplumber"; python -c "import pdfminer"; which mutool qpdf gs; mkdir -p $TMPDIR/gin; cd $TMPDIR/gin && GIT_LFS_SKIP_SMUDGE=1 timeout 300 git clone --depth 1 https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa 2>&1 | tail -5; git -C lettersim-ot-rsa log -1; ls lettersim-ot-rsa
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-nol.a.19.supp-nol-6-1-19-s001.pdf",
 "pages": "1-20"
}
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && timeout 60 pip install -q --target $TMPDIR/pylib pypdf pypdfium2 2>&1 | tail -3
cat > $TMPDIR/ext.py <<'E'
import sys; sys.path.insert(0, sys.argv[1])
import pypdf
r=pypdf.PdfReader(sys.argv[2])
for i,p in enumerate(r.pages): print(f"\n=== PAGE {i+1}"); print(p.extract_text())
E
python -I $TMPDIR/ext.py $TMPDIR/pylib paper/*.pdf > $TMPDIR/supp.txt; wc $TMPDIR/supp.txt; head -c 28000 $TMPDIR/supp.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR/gin/lettersim-ot-rsa; cat README.md run.sh | head -120; ls scold stim_sim fig_code rdm_data | head -80; cat 03_get_neural_rdms.py 04_rsa.R
```

**Agent calls Bash**

```bash
cd $TMPDIR/gin/lettersim-ot-rsa; cat 02_preprocessing.py 00_get_orth_model_rdms.py
```

Result: not kept, because it reads the paper's text.

````
<persisted-output>
Output too large (33.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2d8b1bcd-8733-43e5-ac1e-d77f8590ace2/tool-results/b80dd5vsv.txt

Preview (first 2KB):
# Alphabetic Decision Task Analysis

This repository contains code for rerunning the analyses reported in our preprint:

> Taylor, J.E., Sinn, R., Iaia, C., & Fiebach, C. J. (2024). Beyond Letters: Optimal Transport as a Model for Sub-Letter Orthographic Processing. https://doi.org/10.1101/2024.11.11.622929

## Running the Analysis on Docker

The easiest way to re-run these analyses without worrying about package versions is using a Docker container. For this you will need a [Docker installation](https://docs.docker.com/engine/install/).

### 1. Build the Docker Image

Set the working directory to the directory containing `Dockerfile`, then build an image, e.g., called `lettersim`:

```sh
docker image build -t lettersim .
[... 32 more lines not kept]
````

```
# -*- coding: utf-8 -*-

# %%
# import modules
import os.path as op

import glob
import pandas as pd
import numpy as np
import re

import mne
from mne_icalabel import label_components
import mne_bids

# import matplotlib as mpl

from string import ascii_lowercase

chars = [*ascii_lowercase, 'ä', 'ö', 'ü', 'ß']
[... 575 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gin/lettersim-ot-rsa; ls scold stim_sim fig_code; cat 03_get_neural_rdms.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/gin/lettersim-ot-rsa; cat 04_rsa.R
```

```
fig_code:
99_estimate_spaces.py
99_estimate_spaces_illustrate.py
99_estimate_spaces_jaccard.npy
99_estimate_spaces_wasserstein.npy
99_illustrate_control_rdms.py
99_jaccard_distance_figure.py
99_make_all_ggplots.R
99_optimal_transport_figure.py
99_plot_ica_N_change_examples.py
99_plot_ica_filter_change_examples.py
99_rdms_corr.py
ggplot2_theme.R
mpl_setup_fonts.py

scold:
arr_sim.py
bubbles.py
draw.py
phase.py
[... 566 more lines not kept]
```

```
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
  read_csv(file.path("stim_sim", "preregistered", "jacc.csv")),
[... 235 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +27900 $TMPDIR/supp.txt
```

```
ally, we considered that, rather than activating dominant phonemes, individual letters
may have activated phonemic representations of letter names. For example, upon seeing
the letter ß, participants may have activated the name for the letter, Eszett ([Es">tsEt]). To
test this, we transcribed each of the lower-case German letters’ names into IPA, based
on recordings of one of the authors (RS; native German speaker) reading the letters’
names aloud. We then used PanPhon to look up corresponding 24-feature phonological
vectors. These vectors were then averaged for each letter, and the letter name RDM was
calculated as the correlation distance between the average letter name vectors.
Results
All RDMs were rank-transformed, and the Bayesian multivariate model was fit as
specified in the main analysis, but with these additional RDMs included. For feasibility,
the time-resolved models were fit with only 4 chains rather than 8 (see Supplementary
Materials E for a full comparison to all other models).
Results (Figure 9) suggested that the main analysis of posterior channels was not
confounded by the control variables we considered. Rather, the partial correlations in the
period of interest (Figure 9a) showed that Wasserstein distance still accounted for much
unique variance. Time-resolved results (9b) showed a similar pattern.
As expected, visual size explained much of the variance in early periods, though it shared
some of this variance with Jaccard distance. This is likely because the Jaccard index is

[... 327 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gin/lettersim-ot-rsa; wc -l 0[5-9]* 10*; cat 05_ot_geom.R
```

```
223 05_ot_geom.R
  213 06_jacc_geom.R
  209 07_rsa_anns.R
  280 08_controls_rsa.R
  280 09_controls_rsa_all_chs.R
  154 10_sensitivity_analysis.R
 1359 total
library(readr)
library(dplyr)
library(purrr)
library(brms)
library(tidybayes)

library(parallel)

# N cores for parallelisation
n_cores <- parallel::detectCores(all.tests=FALSE, logical=TRUE)
# n_cores <- 14

# short function for calculating the population SD
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gin/lettersim-ot-rsa; cat 08_controls_rsa.R; head -c 9000 01_get_corpus_model_rdms.py
```

```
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
  read_csv(file.path("stim_sim", "preregistered", "jacc.csv")),
[... 490 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gin/lettersim-ot-rsa; cat Dockerfile | head -60; grep -rn -i "rsatoolbox\|^ *- *mne\|icalabel\|POT\b\|brms\|numpy" env | head -20; ls -la fig | head -60; ls fig/*  -d | wc -l
```

```
FROM continuumio/miniconda3:24.7.1-0
WORKDIR /analysis

COPY . .

# update & upgrade apt-get
RUN apt-get update && \
    apt-get upgrade -y

# install git & git-annex
RUN apt-get install -y curl

# download the dataset with git (files will be tracked with git-annex)
# https://openneuro.org/datasets/ds005594
# (alternatively, comment this line out and place the data in the docker directory before building, as a directory named 'eeg')
# RUN git clone https://github.com/OpenNeuroDatasets/ds005594 eeg
# RUN git -C eeg annex get --all
# RUN datalad install https://github.com/OpenNeuroDatasets/ds005594.git eeg
RUN ["chmod", "+x", "./eeg/download_raw_eeg.sh"]
RUN (cd eeg && ./download_raw_eeg.sh)
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gin/lettersim-ot-rsa; diff 05_ot_geom.R 06_jacc_geom.R | head -80; diff 08_controls_rsa.R 09_controls_rsa_all_chs.R; grep -n "lkj\|chains\|iter\|warmup" 07*.R 10*.R; sed -n 1,80p 07_rsa_anns.R; ls stim_sim/*; ls stim_sim/ANNs/* | head -50
```

```
11c11
< # n_cores <- 14
---
> # n_cores <- 13
17c17
< geom_paths <- file.path("stim_sim", "ot_geom") |>
---
> geom_paths <- file.path("stim_sim", "jacc_geom") |>
46,56c46,52
<     geom_lab_vars <- if (geom_lab == "ot_pgw") {
<       c( T=TRUE, S=TRUE, R=TRUE )
<     } else {
<       geom_lab |>
<         strsplit("_", fixed=TRUE) %>%
<         .[[1]] %>%
<         set_names(gsub("\\d", "", .)) %>%
<         gsub("\\D", "", .) |>
<         sapply(as.numeric) |>
<         sapply(as.logical)
<     }
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gin/lettersim-ot-rsa; cat fig_code/99_make_all_ggplots.R | head -c 40000
```

```
<persisted-output>
Output too large (39.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2d8b1bcd-8733-43e5-ac1e-d77f8590ace2/tool-results/b49esl7ri.txt

Preview (first 2KB):
library(readr)
library(dplyr)
library(tidyr)
library(purrr)
library(forcats)

library(ggplot2)
library(scales)
library(ggstance)
library(ggdist)
library(cowplot)
library(patchwork)

source(file.path("fig_code", "ggplot2_theme.R"), local=TRUE)

all_chars <- c(letters, "ä", "ö", "ü", "ß")
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gin/lettersim-ot-rsa; cat scold/draw.py | head -150; grep -n "^def" scold/*.py; sed -n '/def partial_wasserstein_trans/,/^def /p' scold/arr_sim.py | head -230
```

```
"""Functions for drawing text"""

from PIL import Image, ImageDraw, ImageFont
import numpy as np
from string import ascii_letters
from scipy.signal import convolve2d

def text_array(text, font='arial.ttf', size=50, colour=(255,255,255), bg=(0,0,0), border=(0,0,0,0), crop_x='text', crop_y='text', crop_chars=ascii_letters, fontcrop_n=None, align_x='centre', greyscale=True, method=np.round, rotate=0, fliplr=False, flipud=False, outline=False, return_img=False):
    """Return an `np.array` (default) or PIL image of the specified text, cropped to its boundaries.
    
    Paramaters
    ----------
    text : str
        The text to draw.
    font : str
        The .ttf font file to use.
    size : int
        The font size in number of pixels (passed to `PIL.ImageFont.truetype()`)
    colour : tuple
        A tuple of length 3, specifying the font colour (0 to 255) in in the form (R,G,B)
[... 326 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/rsa && cd $TMPDIR/rsa && timeout 100 pip download -q --no-deps --no-binary :none: rsatoolbox==0.1.3 2>&1 | tail -2; ls; (tar xzf *.tar.gz || python -m zipfile -e *.whl x) 2>/dev/null; D=$(dirname $(find . -name computations.py | head -1)); sed -n '/^def average_dataset_by/,/^def /p' $D/computations.py; grep -n "def get_unique\|return" -A0 $(find . -name data_utils.py | head -1); C=$(find . -name calc.py | grep rdm | head -1); sed -n '/^def calc_rdm_movie/,/^def /p' $C; sed -n '/^def calc_rdm_correlation/,/^def /p' $C; sed -n '/^def _parse_input/,/^def /p' $C; sed -n '/^def calc_rdm(/,/^def /p' $C | tail -70; grep -n "def bin_time" -A45 $(find . -name dataset.py| head -1)
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/gin/lettersim-ot-rsa/fig/main_analysis.png"
}
```

```
ERROR: Could not find a version that satisfies the requirement rsatoolbox==0.1.3 (from versions: 0.0.1, 0.0.2, 0.0.3, 0.0.4, 0.1.5.dev52, 0.1.5.dev55, 0.1.5.dev58, 0.1.5.dev60, 0.1.5.dev62, 0.1.5.dev73, 0.1.5, 0.1.6.dev3, 0.1.6.dev5, 0.1.6.dev9, 0.1.6.dev52, 0.1.6.dev216, 0.1.6.dev283, 0.2.0, 0.2.1.dev31, 0.2.1.dev33, 0.2.1.dev36, 0.2.1.dev40, 0.2.1.dev47, 0.2.1.dev49, 0.2.1.dev59, 0.2.1.dev72, 0.2.1.dev80, 0.2.1.dev86, 0.3.0, 0.3.1.dev35, 0.3.1, 0.3.2.dev3, 0.3.2.dev8, 0.3.2, 0.3.3.dev9, 0.3.3.dev34, 0.3.3.dev42, 0.3.3.dev45, 0.3.3.dev69, 0.3.3.dev72, 0.3.3.dev80, 0.3.3.dev272, 0.3.3.dev278, 1.0.0)
ERROR: No matching distribution found for rsatoolbox==0.1.3
dirname: missing operand
Try 'dirname --help' for more information.
sed: can't read /computations.py: No such file or directory
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/gin/lettersim-ot-rsa/fig/tc_joined_CrI.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/gin/lettersim-ot-rsa/fig/jacc_ot_geom_poi_p1_joined.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/gin/lettersim-ot-rsa/fig/ANN_joined.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/gin/lettersim-ot-rsa/fig/controls.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/rsa && (timeout 60 git clone -q --depth 1 --branch v0.1.3 https://github.com/rsagroup/rsatoolbox src || timeout 60 git clone -q --depth 1 --branch 0.1.3 https://github.com/rsagroup/rsatoolbox src); git -C src log -1 --format=%H%d; cd src/src/rsatoolbox; sed -n '/^def average_dataset_by/,/^def /p' data/computations.py; sed -n '/^def get_unique/,/^def /p' util/data_utils.py; sed -n '/^def calc_rdm_movie/,/^def /p' rdm/calc.py | tail -60;  sed -n '/^def calc_rdm_correlation/,/^def /p' rdm/calc.py; sed -n '/^def _parse_input/,/^def /p' rdm/calc.py; grep -rn "def bin_time" -A45 data/; grep -n "rho-a\|def boot_noise_ceiling" -A3 rdm/compare.py inference/noise_ceiling.py | head -60
```

**Agent calls Bash**

```bash
cd $TMPDIR/gin/lettersim-ot-rsa; grep -n "optimi\|bounds\|linspace" scold/text_arr_sim_wasserstein.py | sed -n 1,60p; sed -n '/^def partial_gromov/,$p' scold/arr_sim.py | grep -v '^ *#' | tail -60; ls; grep -n "ANN\|stim_sim" project_tree.md | head; cat fig_code/99_rdms_corr.py | head -40; grep -n "bf\|BF\|time_bf" fig_code/99_make_all_ggplots.R | head -40
```

**Agent calls Bash**

```bash
cat claims/_* 2>/dev/null | head -5; head -60 claims/armstrong-2026.yaml; grep -ln "OPENNEURO\|openneuro" claims/*.yaml | head; grep -n "ERP\|preregistered" -m3 claims/alagapan-2016.yaml
```

```
Note: switching to 'ed759835004b0a89eb3c75326be3f2703237912d'.

You are in 'detached HEAD' state. You can look around, make experimental
changes and commit them, and you can discard any commits you make in this
state without impacting any branches by switching back to a branch.

If you want to create a new branch to retain commits you create, you may
do so (now or later) by using -c with the switch command. Example:

  git switch -c <new-branch-name>

Or undo this operation with:

  git switch -

Turn off this advice by setting config variable advice.detachedHead to false

ed759835004b0a89eb3c75326be3f2703237912d (grafted, HEAD, tag: v0.1.3)
def average_dataset_by(dataset, by):
    """
[... 186 more lines not kept]
```

```
5:from scipy.optimize import minimize
104:def _opt_text_arr_sim_flip_manual(a='a', b=None, font_a='arial.ttf', font_b='arial.ttf', b_arr=None, measure='partial_wasserstein', translate=True, scale=True, rotate=True, fliplr=False, flipud=False, size=100, rotation_bounds=(-np.Infinity, np.Infinity), max_scale_change_factor=2, max_translation_factor=0.999, rotation_eval_n=9, scale_eval_n=9, translation_eval_n=9, solver='Nelder-Mead', search_method='grid', plot=False, partial_wasserstein_kwargs={'scale_mass':True, 'mass_normalise':True, 'distance_normalise': True, 'ins_weight':0.0, 'del_weight':0.0}, **kwargs):
121:        Should the translation operation be optimised? If `False`, will always use default positions.
123:        Should scale be optimised?
125:        Should rotation be optimised?
127:        Should `b` be flipped horizontally? Note that in this version of the function, `b` is not optimised. Instead, this function can be run with this set to True and False, and the best result taken.
129:        Should `b` be flipped vertically? Note that in this version of the function, `b` is not optimised. Instead, this function can be run with this set to True and False, and the best result taken.
132:    rotation_bounds : tuple
133:        Limits for optimising rotation in form `(lowerbound, upperbound)`. For example, `(-90, 90)` will limit rotation to 90 degrees in either direction.
135:        Maximum value for the optimised scale parameter. `max_scale_change_factor=2` will permit 100% bigger or 50% smaller, i.e., twice as large or twice as small.
137:        Maximum value for the optimised translation parameter. `max_translation_factor=0.5` will permit translation 50% of the maximum bounds in any direction, where bounds are determined by the maximum size of the arrays being compared. Must be <1, as it is optimised on a logistic scale.
139:        How many starting values should be tried for optimising rotation?
141:        How many starting values should be tried fo
[... 216 more lines not kept]
```

```
# Claims for Armstrong & Vlasov (2026), "Neural correlates of perceptual decision-making in the
# primary somatosensory cortex", PNAS 123(18) e2514107123, on dandiset 001341.
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-21,
# protocol pilot-10 as stated in docs/protocol.md.
#
# Text read. The accepted author manuscript in PubMed Central (NIHMS2207436, PMC13142948, as served
# by Europe PMC), full text with figure legends, and its SI Appendix (NIHMS2207436-supplement-1.pdf,
# extracted to text in the same file), which holds Figures S1 to S12, Table S1, the SI Materials and
# Methods and the SI Data Analysis. The main text's Materials and Methods is a short pointer to the
# SI; the methods below come from the SI. Tables S2 and S3 (fitted DDM parameters, animals 489 and
# 503) are images with no extracted text, and the PDF page could not be rendered in this run, so
# their numbers are known only where the main text repeats them. The bioRxiv preprint
# (10.1101/2025.03.29.646003, version 1) was searched for method details the published text lacks;
# it gives none beyond the published text, and no claim rests on it.
#
# Code. The paper links no analysis code of its own. It names third-party tools only: Kilosort 3,
# the Allen Institute ecephys_spike_sorting package, Phy, the Pillow lab GLM tutorial
# (github.com/pillowlab/GLMspiketraintutorial_python), PyDDM (github.com/mwshinn/PyDDM) and SLEAP.
# None of these holds the paper's settings, so no repository was read and no detail below is
# settled by code.
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/rsa/src/src/rsatoolbox; sed -n '/^def get_unique_inverse/,/^def [^g]/p' util/data_utils.py; sed -n '/^def _build_rdms/,/^def /p' rdm/calc*.py util/*.py | head -60; sed -n '/^def boot_noise/,$p' inference/noise_ceiling.py; python3 -c "
import numpy as np
c=list('abcdefghijklmnopqrstuvwxyzäöüß'); print(np.unique(c)[-6:])"; cd $TMPDIR/gin/lettersim-ot-rsa; sed -n 175,232p scold/text_arr_sim_wasserstein.py; sed -n 11,102p scold/text_arr_sim_wasserstein.py | tail -45; grep -n "bads\|BAD\|annot" 02_preprocessing.py; sed -n 60,140p project_tree.md | head -10
```

```
def get_unique_inverse(array):
    """return a unique list in original order + inverse index to get
    which entries correspond to which unique value
    """
    u, indices, inverse = np.unique(array, return_index=True, return_inverse=True)
    # sort indices to remove sorting of np.unique
    temp = indices.argsort()
    # invert sorting permutation
    s = np.empty(temp.size, temp.dtype)
    s[temp] = np.arange(temp.size)
    return u[temp], s[inverse]
def _build_rdms(
            utv: NDArray,
            ds: DatasetBase,
            method: str,
            obs_desc_name: str | None,
            obs_desc_vals: Optional[NDArray] = None,
            cv: Optional[NDArray] = None,
            noise: Optional[NDArray] = None
        ) -> RDMs:
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/rsa/src/src/rsatoolbox; sed -n '/^def calc_rdm(/,/^def /p' rdm/calc.py; grep -n "def sort_by" -A45 rdm/rdms.py; grep -n "def get_matrices" -A12 rdm/rdms.py; python3 -c "print(sorted('abzäöüß'), [hex(ord(c)) for c in 'äöüß'])"; sed -n '/^def compare_rho_a/,/^def /p' rdm/compare.py | head -40; sed -n '/^def _parse_input_rdms/,/^def /p' rdm/compare.py
```

```
def calc_rdm(dataset, method='euclidean', descriptor=None, noise=None,
             cv_descriptor=None, prior_lambda=1, prior_weight=0.1):
    """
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
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gin/lettersim-ot-rsa; sed -n '/# get RDM matrix/,$p' 01_get_corpus_model_rdms.py | head -120; head -3 stim_sim/preregistered/ot.csv; python3 - <<'E'
import csv
def rd(p,c):
    return {(r['char1'],r['char2']):float(r[c]) for r in csv.DictReader(open(p,encoding='utf8'))}
def rank(v):
    o=sorted(range(len(v)),key=lambda i:v[i]); r=[0]*len(v)
    for k,i in enumerate(o): r[i]=k+1
    return r
def rho(a,b):
    x,y=rank(a),rank(b); n=len(x); return 1-6*sum((p-q)**2 for p,q in zip(x,y))/(n*(n*n-1))
j=rd('stim_sim/preregistered/jacc.csv','jacc'); o=rd('stim_sim/preregistered/ot.csv','ot')
print(len(j), rho([j[k] for k in j],[o[k] for k in j]))
E
grep -n "Arial\|font" README.md | head
```

**Agent calls Bash**

```bash
cat papers/match/*005594* 2>/dev/null | head -40; grep -rl "005594" --include=*.yaml --include=*.json --include=*.md . 2>/dev/null | head; sed -n 60,110p claims/armstrong-2026.yaml
```

```
# get RDM matrix for phonological representations of the dominant phonemes associated with each letter

def euc_dist(a, b):
    return np.linalg.norm(a-b)

cos_dist = sp.spatial.distance.cosine

def cor_dist(a, b):
    return 1 - np.corrcoef(np.stack([a, b], axis=0))[0, 1]

# set which distance function to use to calculate distances between vectors
dist_fun = cor_dist

phon_rdm = np.zeros((len(chars), len(chars)))

for i in range(phon_rdm.shape[0]):
    for j in range(phon_rdm.shape[1]):
        phon_rdm[i, j] = dist_fun(
            letter_to_phoneme_vec[chars[i]],
            letter_to_phoneme_vec[chars[j]]
[... 104 more lines not kept]
```

```
# Whether each paper OpenNeuro:ds005594 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds005594
date: '2026-12-29'
papers:
- doi: 10.1162/nol.a.19
  relation: given
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others:
    - OSF:xwma2
  verdict: primary
  by: agent
  reason: The paper names this dataset as its EEG and behavioural data, and the task, font and authors agree. The other
    link, OSF xwma2, is the preregistration and not a second dataset; the 16 subjects are the 15 analysed plus one
    excluded after a recording error.
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "with_inputs\|with_labels" docs/protocol.md; awk '/with_inputs/{f=NR} {l[NR]=$0} END{}' docs/protocol.md; grep -n "^### 4" -A45 docs/protocol.md | sed -n 1,110p; grep -l "stimul" claims/hassall-2022.yaml claims/holtze-2022.yaml; grep -n "with_inputs" -B12 claims/*.yaml | grep -i "font\|stimulus\|image" | head
```

```
149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
249:   - `with_labels` is for outside sources that only name or map codes the
288:   - The notes of a `with_inputs` claim say which side a difference comes
165:### 4. Data from outside the paper's own recordings
166-
167-Say, for each claim, what data the paper's test uses (`data`, above). When the
168-paper relies on outside data (a model, a reference dataset, measurements of
169-the same cells made by another method), or deposited part of its data in
170-another archive, name it and where it is, as the paper gives it. The author
171-pins it and decides whether it can be used (author, step 4).
172-
173-### 5. Check
174-
175-A second reader, in a separate run, checks the claims file against the paper:
176-that each statement says what the paper says, no more and no less; that each
177-quote is word for word (the quote checker, `tools/claims_check.py`, does this
178-mechanically); that each source points at the place; that the statistics are
179-the paper's and are results, not thresholds; that every part of every
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > rend.py <<'E'
import sys; sys.path.insert(0, sys.argv[1])
import pypdfium2 as p
d=p.PdfDocument(sys.argv[2])
for n in (21,25): d[n-1].render(scale=1.6).to_pil().save(f"{sys.argv[3]}/s{n}.png")
E
python -I rend.py pylib paper/*.pdf $TMPDIR; ls *.png; sed -n 300,335p gin/lettersim-ot-rsa/fig_code/99_make_all_ggplots.R; sed -n '/^def translate_ov/,/^def px/p' gin/lettersim-ot-rsa/scold/arr_sim.py | tail -45; sed -n 231,384p gin/lettersim-ot-rsa/scold/arr_sim.py | grep -v '^ *#' | sed -n 50,120p
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 240,295p docs/protocol.md; grep -c "" claims/rose-2025.yaml; grep -n "data: with_inputs" claims/*.yaml | cut -d: -f1 | sort | uniq -c | sort -rn | head; git log --oneline | head -3; sed -n 128,154p $TMPDIR/gin/lettersim-ot-rsa/10_sensitivity_analysis.R
```

```
`inputs` in the attempt. A claim whose outside input is not public is
   blocked with `data_missing`, and its notes say where you looked.

   The registry judges the dataset, so claims that use outside data are
   kept apart:
   - Each claim says what its test uses: `data: dataset` (the default),
     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
     `with_inputs` and `elsewhere` claims are counted apart, each group on
     its own; the others count towards what is said about the dataset.
   - `with_labels` is for outside sources that only name or map codes the
     dataset already holds, such as stimulus names for its stimulus codes.
     They bring in no measurements. A link claim must confirm the names, and
     the missing names are recorded as a finding (`metadata_insufficient`).
   - When outside data has to be matched to the dataset's cells, sessions
     or subjects, a claim of its own (`kind: link`) tests the link. Link
     claims are the registry's checks, not findings of the paper, so the
     author adds them to the claims file; they are the only claims the
     author writes. A link claim says how
     records are matched (an identifier, or, where there is none, summary
     values the paper or its code published, such as per-condition medians),
[... 75 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/gin/lettersim-ot-rsa/fig/sensitivity_analysis.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd claims; for f in $(grep -l "OpenNeuro\|openneuro" *.yaml | head -8); do echo "== $f"; grep -n "with_inputs" -A3 $f | head -12; done; sed -n 1,20p hassall-2022.yaml; grep -n "^schema_version" -A5 hassall-2022.yaml rose-2025.yaml
```

```
== anjum-2024.yaml
== bai-2025.yaml
== campbell-2023.yaml
== capurro-2026.yaml
30:# (Figs. 2, 3, S2, S3, S4; Tables S1 to S5, S9 to S14) need all three datasets and are data: with_inputs;
31-# a run on dataset 3 alone may be shown as a variant and does not decide them. The results of datasets 1
32-# and 2 alone are data: elsewhere.
33-#
--
562:  data: with_inputs
563-  expected:
564-    quantity: Kolmogorov-Smirnov D, young against elderly
565-    value: 0.218
--
578:  data: with_inputs
579-  expected:
== dimakopoulos-2022.yaml
412:  data: with_inputs
413-  criterion: LCMV beamforming of the scalp EEG on a grid at the AAL parcels (Methods, Source
414-    reconstruction), sources of encoding and maintenance tested against fixation with
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "claims_check" -B4 -A14 .github/workflows/papers.yml | head -90; grep -rn "claims_check" tools/*.py | head; for f in capurro-2026 grootswagers-2024 lakhani-2024 hassall-2022 holtze-2022; do grep -n -i "checker\|claims_check" claims/$f.yaml | head -4; done
```

```
tools/claims_check.py:3:    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
tools/entry.py:255:    claims_by_target, labels_used, kinds_by_target, claims_checked = {}, {}, {}, {}
tools/entry.py:260:        claims_checked[claims_target(data)] = max((str(c.get("date") or "") for c in data.get("checks") or []),
tools/entry.py:322:        reread = str(attempt.get("date") or "") < (lookup(claims_checked, attempt) or "")
13:# tools/claims_check.py with the main text.
1813:  - Quotes and values from the supplement are not in the main text, so the checker reports them as not found unless the text of the supplement PDF is given too. With it there are no problems.
9:# their legends. The SI is in the PDF only, so claims_check.py, run on the main text alone, lists
905:  - Read against the main text, the SI Appendix (text and page images of SI Figs. 3 to 6 and 9) and the code at commit 8d7b8a4. The checker lists 78 values as not found on the main text alone, all from the SI tables, and none once the SI text is given to it as well. All statistics, expected values and half-interval tolerances agree with SI Tables 2 to 6 and 8.
```

**Agent calls Bash**

```bash
cd $TMPDIR/gin/lettersim-ot-rsa; grep -v "^ *#" fig_code/99_plot_ica_N_change_examples.py | sed -n 1,400p | grep -n "explained\|variance\|filter\|ICA(\|n_components\|random_state\|sub-\|subj\|exclude\|proba" ; echo ==; grep -n "explained\|filter(\|n_components\|random_state" fig_code/99_plot_ica_filter_change_examples.py; sed -n '/^def partial_gromov/,/imprec_diff/p' scold/arr_sim.py | grep -n "C1\|C2\|dist(\|pad" ; diff <(grep -c . 07_rsa_anns.R) /dev/null | head -1; grep -n "pool_rdm" -A40 $TMPDIR/rsa/src/src/rsatoolbox/util/inference_util.py | grep -n "rho\|spearman\|rank\|mean" ; sed -n 330,430p fig_code/99_make_all_ggplots.R | grep -n "smooth\|hdi" ; head -2 stim_sim/ANNs/cornet-z_letters/IT.csv; cat fig_code/99_rdms_corr.py | sed -n 40,60p; git log --oneline | wc -l
```

```
22:def butter_bandpass_filter(raw, l_freq, h_freq, order=1, n_passes=2, pick_type='eeg'):
24:    iir_params = mne.filter.construct_iir_filter(iir_params, (l_freq, h_freq), sfreq=raw.info['sfreq'], btype='bandpass')
55:example_sub_idx = 10  # will index sub-12 after subsetting data
72:        prop_explained_i = ica.get_explained_variance_ratio(inst, components=[i])
89:        ax_L.set_ylabel(f'{picks[i]}\n{round(prop_explained_i["eeg"]*100, 1)}%', rotation='horizontal', horizontalalignment='right', verticalalignment='center')
132:        fig.suptitle(f'{title} (Total {round(ica.get_explained_variance_ratio(inst)["eeg"]*100, 1)}% Variance)')
157:subj_id = p_row.participant_id
158:subj_nr = re.sub('^sub-', '', subj_id)  # the number as a string, including leading zeroes but without thr 'sub-' prefix, as expected by mne_bids
163:subj_eeg_path = mne_bids.BIDSPath(
165:    subject = subj_nr,
172:subj_events_tsv_path = mne_bids.BIDSPath(
174:    subject = subj_nr,
181:subj_events = pd.read_csv(subj_events_tsv_path, delimiter='\t')
183:subj_beh = subj_events.loc[(subj_events.trial_type =='target') | (subj_events.trial_type =='nontarget')]
187:print(f'\nPREPROCESSING {subj_id} up to ICA\n')
189:subj_metadata = {'subj_id': subj_id}
191:raw = mne_bids.read_raw_bids(subj_eeg_path)
217:raw = butter_bandpass_filter(raw, 0.1, 40, order=1, n_passes=2, pick_type='eeg')
220:raw_ica = butter_bandpass_filter(raw_ica, 1, 100, order=1, n_passes=2, pick_type='eeg')
229:    ica = mne.preprocessing.ICA(
[... 63 more lines not kept]
```

**Agent**

I've read everything needed, so I'm writing the claims file now.

**Agent calls Bash**

```bash
cat > claims/taylor-2025.yaml <<'E'
# Claims for Taylor, Sinn, Iaia & Fiebach (2025), "Beyond Letters: Optimal Transport as a Model for
# Sub-Letter Orthographic Processing", Neurobiology of Language, doi:10.1162/nol.a.19.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md.
#
# Text read. The published article as served by PubMed Central (PMC12534030, open access JATS): main
# text, Methods and figure legends; and the Supplementary Materials (PDF, 32 pages, sections A to G),
# read from text extracted from the PDF. "Supp. A" to "Supp. G" below are its sections. The PDF of the
# article was not supplied, so its figures were read from the figure files in the authors' repository
# (fig/, same commit as the code). The supplement is a PDF only, so tools/claims_check.py run on the
# main text alone reports the quotes from it as not found; they are found when the extracted text of
# the PDF is given as well. The main text prints the lower bound of one interval as "[-008, 0.036]", a
# misprint for -0.008 (Figure 4 shows it), so the checker reports that value too.
#
# Code read. https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa (the paper's link), commit
# cb102ba93b93bb3aa8ae1e5c411bbb7ff503814a. It holds the model RDMs (00_get_orth_model_rdms.py,
# 01_get_corpus_model_rdms.py), preprocessing (02_preprocessing.py), neural RDMs and noise ceiling
# (03_get_neural_rdms.py), the Bayesian models (04_rsa.R to 10_sensitivity_analysis.R), the figure code
# (fig_code/), the letter-image library (scold/), the font (Arial-Lgt.ttf) and the computed model RDMs
# (stim_sim/, including those of the ANN layers). No script that trains the ANNs was seen in it. The
# repository also has folders for EEG, epochs, neural RDMs, noise ceilings and posterior draws; none
# was opened. The library the code pins, rsatoolbox 0.1.3 (env/environment-mne.yml), was read at its
# GitHub tag v0.1.3. No code was run, apart from one rank correlation of the two stored model RDMs
# (0.574, which is the printed 0.57). The preregistration (https://osf.io/xwma2) was not read.
#
# Data the paper used. EEG of 15 participants (12 female, 3 male, aged 20 to 27, right-handed native
# German speakers) in an alphabetic decision task (go/no-go: press the space bar for a false-font
# character, withhold for a letter). 918 trials in 14 blocks (13 of 66 trials, the last of 60): 30
# lower-case German letters (a to z, then a, o and u with umlaut, and eszett) 25 times each, 750
# non-target trials, and 28 BACS-2 false-font characters 6 times each, 168 target trials. Stimulus 750
# ms. 64 active electrodes at 1000 Hz, two bipolar EOG pairs. A 16th participant, whose recording had
# to be restarted, is in the deposit but in no analysis (Supp. C); the code drops this participant with
# the column recording_restarted of participants.tsv.
#
# Kind of data. Claims are data: dataset when they need the EEG and only the Jaccard and Wasserstein
# RDMs, which are calculated from images of the paper's own stimulus letters and bring in no
# measurement; the font file is an input of the method (Arial-Lgt.ttf in the repository). Claims that
# need word frequencies, phonology or ANNs, or that use no EEG at all, are data: with_inputs.
#
# Definitions used by several criteria.
# P, preprocessing (Preprocessing; settings from 02_preprocessing.py where noted). Per participant, in
#   this order: interpolate the channels marked bad (spherical splines); average reference; band-pass
#   0.1 to 40 Hz, zero-phase Butterworth, first order in both directions, twice; ICA (extended infomax,
#   32 components, random_state 97 in the code) fitted to a copy band-passed 1 to 100 Hz without the
#   between-block breaks (no trigger for at least 3 s, with 1.1 s after the last trigger and 0.5 s
#   before the next kept); components that ICLabel calls anything but "brain" or "other" with
#   probability above 0.85 removed from the 0.1 to 40 Hz data. Epochs of letter trials from -200 to
#   1000 ms around stimulus onset, onset being the trigger plus 8 ms, baseline-corrected on the 200 ms
#   before onset. Epochs dropped for a response (O1), for any channel with peak-to-peak amplitude below
#   0.5 or above 150 microvolts. If a channel fails in more than 50% of epochs, rerun with it
#   interpolated.
# M, model RDMs (Model RDMs; Supp. A; 00_get_orth_model_rdms.py). Each letter drawn in white on black
#   in Arial Light at 250 pixels with Pillow, cropped to the letter, greyscale values 0 to 1, not
#   binarised. Each pair is aligned at the peak of the two-dimensional cross-correlation. Jaccard
#   distance is 1 minus the sum of the element-wise minimum over the sum of the element-wise maximum.
#   Wasserstein distance: each image divided by its sum, Euclidean pixel distance as cost, exact network
#   simplex solution of the Python Optimal Transport library, sum of mass times distance. 435 pairs.
# N, neural RDMs (Neural RDMs; Figure 3). Per participant, the average ERP of each letter over its kept
#   epochs; the 30 posterior channels listed in the Figure 3 legend; the amplitudes of all channels and
#   all samples of the window (150 to 225 ms, 75 samples per channel) concatenated into one vector;
#   distance 1 minus Pearson r between letters; the 435 distances ranked within participant. Each value
#   is matched to the model RDM by the identity of the two letters.
# B, Bayesian model (Correlation Estimation; Supp. E and its Table 1; 04_rsa.R). A multivariate
#   Gaussian model in brms, no intercept, of the mean-centred ranks of the neural RDM (435 pairs x 15
#   participants, 6525 rows, pooled with no participant term) and of the model RDMs; each sigma fixed at
#   125.5734 (population SD of 1 to 435); LKJ prior with eta 1.5 on the correlation matrix; adapt_delta
#   0.99. Planned model: neural, Wasserstein and Jaccard together, 8 chains, 6000 warm-up and 18000
#   sampling iterations. Partial correlations come from the correlation matrix of each draw (corpcor
#   cor2pcor). Reported are the posterior median and the 89% highest density interval (HDI). A Bayes
#   factor (BF) is the number of draws that agree with the directional hypothesis over the number that do
#   not. Another sampler of the same posterior is a standard choice and cannot change an outcome.
# T, time-resolved analysis (Time Course Analysis; Supp. E). N and B in non-overlapping 10 ms bins of 10
#   samples over the epoch, 5000 warm-up and 5000 sampling iterations. The code splits the 1201 samples
#   into 120 bins, the first with 11 samples, so its "100 to 110 ms" bin holds samples 101 to 110; one
#   sample of shift is a standard choice.
# G, geometric variants (Analyses of Geometric Invariance; 00_get_orth_model_rdms.py). Letters drawn at 75
#   pixels. "-" compares the cropped images at their default positions (aligned at the top left); R, S and
#   T minimise the distance over rotation, scale (log scale, 0.5 to 2) and translation, and RS, RT, ST and
#   RST over their combinations, with Nelder-Mead from five equidistant starting values per dimension
#   (Jaccard translation by the cross-correlation peak instead). G-W is the Gromov-Wasserstein distance
#   between the mass-scaled images; the code uses Euclidean pixel distances within each image, each
#   divided by its maximum. Each variant has a model B of its own, with the neural RDM only (8 chains, 5000
#   warm-up, 5000 sampling), in the 150 to 225 ms window, the 80 to 130 ms window, and T.
#
# Where the code departs from the text. The Methods decide the main result; the code's choices are shown
# as variants, V1 and V2 together being the code as it runs. The printed numbers come from the code, so a
# mismatch should be read with these in mind. V1 and V2 were found by reading the source, not by running.
# V1, averaging over time. The Methods concatenate the samples of the window. 03_get_neural_rdms.py passes
#   every sample of every epoch to rsatoolbox as an observation of its letter, and calc_rdm averages the
#   observations of a letter, so each vector is 30 channel means over the window. The 10 ms bins are
#   likewise averaged over time (TemporalDataset.bin_time). This concerns every neural RDM.
# V2, order of the letters. calc_rdm sorts the conditions by code point (numpy argsort), which puts eszett
#   before the three umlauts (z, eszett, a-, o-, u-umlaut). The code then labels rows in the order z, a-,
#   o-, u-umlaut, eszett. If so, those four letters are mislabelled in the code's neural RDMs (110 of 435
#   pairs) when they are joined to the model RDMs. The noise ceiling is not affected.
# V3, ICA copy. In 02_preprocessing.py the 1 to 100 Hz copy is made from the data already filtered to 0.1 to
#   40 Hz, so the ICA was in effect fitted to 1 to 40 Hz. Supp. B reports that this cutoff changes little.
# V4, prior. For the time-resolved models of G and of the ANNs the code uses LKJ eta 1, and for those of the
#   Jaccard variants 4 chains of 2500 + 2500 iterations; Supp. E says eta 1.5 and 8 chains. No outcome
#   depends on it.
# V5, translation bounds. The Methods bound translation between -x and 2x; the code between -0.99 and 0.99
#   times the larger image dimension, on a logistic scale.
#
# Open details, which neither the text nor the code fixes.
# O1, epochs dropped for a response. The text drops an epoch when a letter trial has a response "either
#   during stimulus presentation, or within 250 ms of either the epoch onset or the offset (including the 200
#   ms baseline period)". The code has no such step of its own; it only rejects by the annotations of the raw
#   file. Readings: (a) any key press from 250 ms before the start of the epoch to 250 ms after its end (-450
#   to 1250 ms); (b) any key press from 250 ms before stimulus onset to 250 ms after stimulus offset (-250 to
#   1000 ms). Both are run; the count of excluded epochs says which one the paper used.
# O2, size of the letter images. "A maximum height of 250 pixels" can mean (a) a font size of 250 pixels, as
#   the code does, or (b) a tallest letter of 250 pixels. (a) is used, since the code settles it.
#
# Inconsistencies in the paper, recorded so that the author can name them.
# - 1.01% of epochs excluded and a mean of 7.47 per participant do not agree if the base is the 750 letter
#   trials (7.47 / 750 is 1.00%); they do when the base is the epochs kept (7.47 / 742.53 is 1.01%).
# - Supp. E, Table 1 speaks of 5 control RDMs; Supp. D and the code have four.
# - Supp. G says 14 ResNet-50 blocks; the blocks it lists (3, 4, 6 and 3) and Figure 8 make 16.
# - The time-course text cites "Figure 4B" for the partial correlations, which are in Figure 5B.
# - Supp. B, Figure 3, gives 4.1% total variance for the 64-component ICA, for all components.
#
# Left out. The pilot experiment (5 participants) and the power simulation built on it are the paper's ground
# for its sample size, not a finding, and the paper names no deposit of the pilot data.
schema_version: 2
paper: doi:10.1162/nol.a.19
claims:
- id: preprocessing-epochs-kept
  statement: After preprocessing, 1.01% of the letter epochs were excluded, a mean of 7.47 per
    participant (range 0 to 43), and every participant kept 20 to 25 epochs for each letter.
  source: Materials and Methods, Preprocessing, last paragraph
  quote: 'At the end of this pipeline, 1.01% of all epochs were excluded, with a mean of 7.47 epochs
    (range: 0–43) excluded per participant. The number of remaining epochs per letter for each
    participant ranged from 20 to 25 in the preprocessed dataset.'
  expected:
  - {quantity: epochs excluded, value: 1.01, tolerance: 0.101, unit: '%'}
  - {quantity: mean epochs excluded per participant, value: 7.47, tolerance: 0.747, unit: epochs}
  - {quantity: smallest number of epochs excluded for a participant, value: 0, tolerance: 0, unit: epochs}
  - {quantity: largest number of epochs excluded for a participant, value: 43, tolerance: 4.3, unit: epochs}
  - {quantity: smallest number of epochs kept per letter, value: 20, tolerance: 2, unit: epochs}
  - {quantity: largest number of epochs kept per letter, value: 25, tolerance: 0, unit: epochs}
  criterion: Preprocessing P on the 15 analysed participants, counting letter epochs out of the 750 shown
    to each. The code counts exclusions as 750 minus the epochs kept (02_preprocessing.py). Open is which
    responses drop an epoch (O1, readings a and b), and the base of the percentage, (a) the 750 letter
    trials per participant or (b) the epochs kept, which is the base that agrees with the printed mean.
    Reproduced when all six values are within tolerance under one reading of each. Partially reproduced
    when the mean excluded is within tolerance and another value is not.
- id: preprocessing-channels-interpolated
  statement: A mean of 1.53 channels per participant, and at most 5, had been marked as bad during the
    recording and were interpolated.
  source: Materials and Methods, Preprocessing, paragraph 1
  quote: had their voltage values interpolated ( M = 1.53 per participant; max = 5 per participant)
  expected:
  - {quantity: mean channels interpolated per participant, value: 1.53, tolerance: 0.153, unit: channels}
  - {quantity: largest number of channels interpolated for a participant, value: 5, tolerance: 0, unit: channels}
  criterion: The EEG channels marked bad in the channel tables of the 15 analysed participants, which is
    what the code interpolates (raw.info bads, 02_preprocessing.py). The paper says that no channel had to be
    added by the rule of 50% bad epochs. The maximum is a count and must match exactly.
- id: supp-c-no-exclusions
  statement: All 15 participants met the inclusion criteria, namely no more than 50 behavioural errors, no
    more than 8 bad channels, and at least 10 epochs kept for each of the 30 letters.
  source: Materials and Methods, Preprocessing, paragraph 4; the criteria are in Supplementary Materials C
  quote: Finally, we verified that all participants satisfied the criteria for inclusion in the analysis
    concerning minimal trial numbers
  criterion: Supp. C. Errors are failures to respond to a target within 750 ms plus responses to
    non-targets, over the 918 trials, taken from the accuracy recorded with the events as in the code.
    Bad channels as in preprocessing-channels-interpolated, epochs per letter as in
    preprocessing-epochs-kept. Reproduced when each of the 15 participants has 50 errors or fewer, 8 bad
    channels or fewer, and 10 or more epochs for every letter; not reproduced when any fails.
  depends_on:
  - preprocessing-epochs-kept
  - preprocessing-channels-interpolated
- id: supp-b-ica-64-components-fail
  statement: For the example participant sub-12, an ICA with 64 components accounts for very little of the
    EEG variance (4.1%) and isolates no clear ocular artefact, while one with 32 components accounts for
    97.0% and has a component that captures the blinks.
  source: Supplementary Materials B, 1. Change to the Number of Components; Supplementary Figures 3 and 4
  quote: The ICA fit with 64 components accounts for a low proportion of variance in the EEG data overall
    and fails to identify clear ocular artefacts. In contrast, using 32 components greatly improves the ICA
    fit, including a component which captures the ocular artefacts very well and with high specificity.
  expected:
  - {quantity: 'total variance explained, 64 components', value: 4.1, tolerance: 0.41, unit: '%'}
  - {quantity: 'total variance explained, 32 components', value: 97.0, tolerance: 9.7, unit: '%'}
  criterion: P up to the ICA for sub-12, fitted once with 64 and once with 32 components (extended infomax,
    random_state 97, 1 to 100 Hz copy). Explained variance is MNE's get_explained_variance_ratio on the EEG
    data, as in fig_code/99_plot_ica_N_change_examples.py, and refers to the 0.1 to 40 Hz data (Supp.
    Figure 6 legend). The 64-component fit is numerically unstable, as the paper itself shows, so its
    exact percentage may not repeat. Reproduced when both percentages are within tolerance and ICLabel
    finds an eye component with probability above 0.85 in the 32-component fit and none in the 64-component
    fit. Partially reproduced when the 64-component fit explains far less variance than the 32-component
    fit (less than half) but a value or the eye component differs. The paper judges the eye component by
    eye; the ICLabel threshold is the paper's own rule for artefacts, used here in its place.
- id: supp-b-ica-lowpass-similar
  statement: Fitting the ICA to a 1 to 40 Hz or a 1 to 100 Hz copy of the data gives very similar
    decompositions and, after removal of the labelled components, almost identical ERPs.
  source: Supplementary Materials B, 2. Change to the Low-Pass Filter; Supplementary Figures 4, 6 and 7
  quote: This change did not greatly affect the results. First, the ICA fits produced very similar results,
    regardless of whether a 100 (Figure 4) or 40 Hz (Figure 6) low-pass cutoff was used. Removing components
    identified via ICLabel also resulted in very similar ERPs regardless of which cutoff was used (Figure 7).
  expected:
  - {quantity: 'total variance explained, 32 components, 1 to 40 Hz copy', value: 97.3, tolerance: 9.73, unit: '%'}
  - {quantity: 'total variance explained, 32 components, 1 to 100 Hz copy', value: 97.0, tolerance: 9.7, unit: '%'}
  criterion: A claim of similarity for which the paper gives no measure or test; it shows one participant's
    ERPs averaged over all letters (sub-12). Both fits as in supp-b-ica-64-components-fail with 32
    components. The two readings of "very similar" the paper's figure allows are (a) the difference between
    the two ERPs is small next to the ERP itself, judged as a root-mean-square difference over channels and
    samples from -200 to 1000 ms below 10% of the root-mean-square ERP, and (b) the difference between the two
    is smaller than the difference either makes to the ERP without ICA, which the figure shows beside
    them. Reproduced when both percentages are within tolerance and (a) or (b) holds. The result rests on an
    assumption either way.
  depends_on:
  - supp-b-ica-64-components-fail
- id: fig2d-model-rdm-correlation
  statement: The Jaccard and Wasserstein distances between the 30 letters share part of their information;
    their rank correlation over the 435 pairs is 0.57.
  source: Figure 2D legend
  quote: The rank correlation between Jaccard and Wasserstein distance is ρ = 0.57
  data: with_inputs
  expected:
    quantity: Spearman correlation of the two model RDMs
    value: 0.57
    tolerance: 0.057
  criterion: Model RDMs M calculated anew from the font, then the Spearman correlation over the 435 pairs. It
    uses no EEG.
- id: fig4-h1-wasserstein-positive
  statement: In the planned analysis (150 to 225 ms, posterior electrodes) the rank correlation between the
    Wasserstein distance RDM and the neural RDMs is positive (median 0.035), with strong evidence that it is
    above zero (BF = 430.14), in support of Hypothesis 1.
  source: Results, Planned Analysis, paragraphs 1 and 3; Figure 4
  quote: revealed a positive correlation for Wasserstein distance (median = 0.035, 89% highest density
    interval (HDI) = [0.015, 0.055]) ... In support of Hypothesis 1, we found strong evidence that the
    correlation between Wasserstein distance and neural RDMs is greater than zero (BF = 430.14)
  expected:
    quantity: posterior median correlation, Wasserstein distance
    value: 0.035
    tolerance: 0.02
  statistics:
  - test: Bayesian multivariate Gaussian model, directional Bayes factor and 89% HDI
    statistic: BF = 430.14
    ci: {level: 0.89, low: 0.015, high: 0.055}
    n: 15 participants, 435 letter pairs each
  criterion: Preprocessing P, model RDMs M, neural RDMs N and the planned model B. The tolerance is half the
    printed interval. The BF is the count of draws with a correlation above zero over the count below zero.
    Reproduced when the median is within tolerance and the BF is above 15, the value below which the paper
    would not have called a result conclusive (Participants, paragraph 1). Partially reproduced when the median
    is positive and one of the two fails. The BF of 430.14 is reported beside the result and is not a
    target, because the ratio of draws changes by a large factor for a change of the median far inside its
    interval. Open is O1, both readings run. Variants V1, V2 and V3 are shown.
- id: fig4-jaccard-correlation
  statement: In the planned analysis the rank correlation of the Jaccard distance RDM with the neural RDMs is
    smaller than that of Wasserstein distance (median 0.014) and its 89% interval includes zero.
  source: Results, Planned Analysis, paragraph 1; Figure 4
  quote: and a smaller correlation for Jaccard distance (median = 0.014, 89% HDI = [−008, 0.036])
  expected:
    quantity: posterior median correlation, Jaccard distance
    value: 0.014
    tolerance: 0.022
  statistics:
  - test: Bayesian multivariate Gaussian model, 89% HDI (lower bound printed as "-008")
    ci: {level: 0.89, low: -0.008, high: 0.036}
    n: 15 participants, 435 letter pairs each
  criterion: From the same model as fig4-h1-wasserstein-positive. The tolerance is half the interval.
    Reproduced when the median is within tolerance, is below the Wasserstein median, and the 89% HDI
    includes zero. Partially reproduced when the median is below the Wasserstein median but another part
    fails. Variants V1, V2 and V3 are shown.
- id: fig4-partial-wasserstein
  statement: With Jaccard distance partialled out, Wasserstein distance still explains variation in the neural
    RDMs (partial correlation median 0.034).
  source: Results, Planned Analysis, paragraph 1; Figure 4
  quote: Partial correlations further showed that Wasserstein distance uniquely explained more variation in
    neural RDMs (median = 0.034, 89% HDI = [0.013, 0.055]) than Jaccard Distance
  expected:
    quantity: posterior median partial correlation, Wasserstein distance
    value: 0.034
    tolerance: 0.021
  statistics:
  - test: Bayesian multivariate Gaussian model, partial correlation, 89% HDI
    ci: {level: 0.89, low: 0.013, high: 0.055}
    n: 15 participants, 435 letter pairs each
  criterion: Partial correlation per posterior draw of the planned model B. The tolerance is half the interval.
    Reproduced when the median is within tolerance, its 89% HDI lies above zero, and it is above the median
    partial correlation of Jaccard distance. Variants V1, V2 and V3 are shown.
- id: fig4-partial-jaccard
  statement: With Wasserstein distance partialled out, the correlation of Jaccard distance with the neural RDMs
    is small and likely negative (median -0.011).
  source: Results, Planned Analysis, paragraph 1; Figure 4
  quote: which showed a smaller partial correlation with neural RDMs, which was likely negative (median = −0.011,
    89% HDI = [−0.033, 0.013])
  expected:
    quantity: posterior median partial correlation, Jaccard distance
    value: -0.011
    tolerance: 0.023
  statistics:
  - test: Bayesian multivariate Gaussian model, partial correlation, 89% HDI
    ci: {level: 0.89, low: -0.033, high: 0.013}
    n: 15 participants, 435 letter pairs each
  criterion: Partial correlation per posterior draw of the planned model B. The tolerance is half the interval.
    "Likely negative" is read as more than half of the draws below zero, since the printed interval includes
    zero. Reproduced when the median is within tolerance and below zero. Variants V1, V2 and V3 are shown.
- id: fig4-h2-wasserstein-above-jaccard
  statement: The neural RDMs correlate more with Wasserstein than with Jaccard distance, both in the plain (H2a)
    and in the partial (H2b) correlations, with the same Bayes factor of 23.37 for both.
  source: Results, Planned Analysis, paragraph 3; Figure 4
  quote: For H2a and H2b, we also found strong evidence that the brain-model correlation was higher for
    Wasserstein distance than for Jaccard distance (BF = 23.37). The Bayes factors for H2a and H2b are here
    identical
  criterion: From the draws of the planned model B, the count of draws in which the Wasserstein correlation is
    above the Jaccard correlation over the count in which it is not (H2a), and the same for the partial
    correlations (H2b), as in 04_rsa.R. Reproduced when both BFs are above 15, the paper's own bound for a
    conclusive result (Participants, paragraph 1), and are equal. Partially reproduced when both are above 1
    but not above 15. Not reproduced when they are 1 or less. The printed 23.37 is reported beside the
    result; it is not a target, for the reason given in fig4-h1-wasserstein-positive. Open is O1, both readings
    run. Variants V1, V2 and V3 are shown.
- id: fig4-noise-ceiling
  statement: The noise ceiling of the neural RDMs in the 150 to 225 ms window runs from about 0.085 to about 0.30,
    above the correlations of both distance measures.
  source: Figure 4, grey region; Materials and Methods, Neural RDMs
  inferred: Bounds read by eye from the grey region of Figure 4 (the repository's figure file); no sentence of the
    paper gives them.
  expected:
  - {quantity: 'noise ceiling, lower bound', value: 0.085, tolerance: 0.0085}
  - {quantity: 'noise ceiling, upper bound', value: 0.297, tolerance: 0.0297}
  criterion: Neural RDMs N. Lower bound, the mean over participants of the rank correlation between a
    participant's RDM and the average RDM of the others; upper bound, the same with the average that includes
    the participant (Neural RDMs). As in the code (rsatoolbox boot_noise_ceiling, method rho-a) the RDMs are ranked
    before they are averaged. It uses no model RDM. Reproduced when both bounds are within tolerance and the
    lower bound is above the two posterior medians of the planned analysis. Partially reproduced when only the
    order holds. V1 is shown as a variant; V2 does not affect it.
- id: supp-f-prior-sensitivity
  statement: The pattern of the planned analysis is robust to the prior on the correlations; only extremely biased
    priors change the estimates much.
  source: Materials and Methods, Correlation Estimation, paragraph 1; Supplementary Materials F and its Figure 10b
  quote: We additionally conducted a sensitivity analysis, which suggested that the observed pattern of effects was
    robust, even to priors for correlations biased very strongly towards 0, or to 1 and −1
  criterion: The planned model B refitted with 50 values of the LKJ eta, evenly spaced on a log10 scale from 0.001 to
    1000 (Supp. F; 10_sensitivity_analysis.R). The pattern is Wasserstein above Jaccard in the medians of both the
    plain and the partial correlations, with the Wasserstein 89% HDI above zero, as Figure 10b shows across the
    whole range. Reproduced when it holds for all 50 values. Partially reproduced when it fails only for eta above
    100, the range in which the figure shows the estimates to move. The medians across eta are reported.
  depends_on:
  - fig4-h1-wasserstein-positive
  - fig4-h2-wasserstein-above-jaccard
- id: supp-d-controls-do-not-explain
  statement: Adding RDMs of letter size, letter frequency, dominant phoneme and letter name to the planned model leaves
    a similar pattern for Jaccard and Wasserstein distance; Wasserstein distance keeps unique variance.
  source: Results, Planned Analysis, last paragraph; Supplementary Materials D, Results, and its Figure 9a
  quote: This analysis revealed a similar pattern of results for Jaccard and Wasserstein distance to that detailed above
  data: with_inputs
  criterion: Model B with the four control RDMs added (8 chains, 6000 + 18000), posterior channels, 150 to 225 ms.
    Controls (Supp. D; 01_get_corpus_model_rdms.py) are the absolute difference in pixel sum, the absolute
    difference in SUBTLEX-DE letter count weighted by word frequency, and the correlation distances between the
    PanPhon features of the dominant phonemes (epitran with the authors' custom mapping) and of the letter names
    (authors' transcription), all in the repository. "Similar pattern" is given no test. It is read as the pattern
    of the planned analysis, (a) the Wasserstein median above the Jaccard median in the plain and in the partial
    correlations, (b) the Wasserstein partial median above zero and the Jaccard partial median below zero.
    Reproduced when (a) and (b) hold; partially reproduced when (a) alone holds. In the figure the 89% HDI of the
    Wasserstein partial correlation just includes zero, so it is reported and does not decide. Variants V1 and V2
    are shown.
- id: supp-d-visual-size-early
  statement: The difference in visual size between letters explains much of the neural dissimilarity in early periods, and
    shares part of this variance with Jaccard distance.
  source: Supplementary Materials D, Results, paragraph 3; Supplementary Figure 9b, left panels
  quote: As expected, visual size explained much of the variance in early periods, though it shared some of this variance
    with Jaccard distance.
  data: with_inputs
  criterion: The model of supp-d-controls-do-not-explain fitted to each 10 ms bin (T, 4 chains, 5000 + 5000). The paper
    does not bound "early periods". Readings are (a) the bins of 80 to 130 ms, the paper's own early window; (b) the
    single bin in which the correlation of visual size peaks, provided it lies before 150 ms. Reproduced when,
    under one reading, the 89% HDI of the visual size correlation is above zero in every bin concerned and its partial
    correlation is smaller than its plain correlation. That the shared part is shared with Jaccard distance is shown by
    a model without the other controls, reported beside it. Variants V1 and V2 are shown.
- id: supp-d-letter-frequency-late
  statement: Letter frequency has no clear effect on the neural dissimilarities until later than 500 ms.
  source: Supplementary Materials D, Results, paragraph 4; Supplementary Figure 9b, left panels
  quote: There was no clear effect of letter frequency until later than 500 ms.
  data: with_inputs
  criterion: The time-resolved model of supp-d-visual-size-early, correlation of the letter frequency RDM. The paper gives
    no test or threshold for "clear"; its figure draws posterior medians only. Readings are (a) the largest median of
    the epoch lies after 500 ms and is larger than any median, in absolute value, between 0 and 500 ms; (b) the first
    period in which most 89% HDIs lie above zero, taken over successive 100 ms stretches from 0 ms, starts at 500 ms or
    later. Reproduced when both give that result; when they differ, both are shown and the outcome rests on an
    assumption. Partial correlations are reported as well.
- id: supp-d-no-phonological-effect
  statement: The phonological control RDMs, dominant phoneme and letter name, show no clear effect at the posterior
    electrodes.
  source: Supplementary Materials D, Results, paragraph 4; Supplementary Figure 9a, left panel
  quote: Moreover, there was no clear effect of the phonological variables for the posterior electrodes.
  data: with_inputs
  criterion: A claim of absence. The paper names no test; what it shows for the control model is the posterior with its
    89% HDI in the 150 to 225 ms window (Figure 9a), and that is used. From the model of supp-d-controls-do-not-explain,
    reproduced when the 89% HDI includes zero for both phonological RDMs, in the plain and in the partial correlations;
    not reproduced when any excludes it. The medians, and the time-resolved medians of Figure 9b, are reported either way.
- id: supp-d-all-channels-similar
  statement: The control analysis on all 64 scalp electrodes gives results very similar to that on the posterior electrodes,
    again without a clear phonological effect.
  source: Supplementary Materials D, Results, last paragraph; Supplementary Figure 9, right panels
  quote: showed very similar results to the analysis using only posterior electrodes. Notably, there was still no clear effect
    of the phonological variables.
  data: with_inputs
  criterion: supp-d-controls-do-not-explain with neural RDMs from all 64 channels (09_controls_rsa_all_chs.R). "Very similar" has
    no measure in the paper. It is read as the same pattern, namely parts (a) and (b) of supp-d-controls-do-not-explain, and
    no clear phonological effect in either of two readings, (i) the 89% HDIs of both partial correlations include zero
    in the 150 to 225 ms window, (ii) those of both plain correlations do. Reproduced when the pattern holds and (i) or
    (ii) does; partially reproduced when one of the two parts holds.
  depends_on:
  - supp-d-controls-do-not-explain
- id: fig5a-early-peak
  statement: Over time the brain-model correlations peak at around 100 ms, at similar heights for Wasserstein (0.16 at 100 to 110 ms)
    and Jaccard distance (0.14 at 110 to 120 ms).
  source: Results, Time Course Analysis, paragraph 2; Figure 5A
  quote: showed an early peak in the correlation between brain and model RDMs at around 100 ms after letter presentation, with a
    similar peak correlation for Wasserstein (peak median ρ = 0.16 at 100–110 ms) and Jaccard distance (peak median ρ = 0.14 at
    110–120 ms)
  expected:
  - {quantity: 'peak median correlation, Wasserstein', value: 0.16, tolerance: 0.02}
  - {quantity: 'start of the peak bin, Wasserstein', value: 100, tolerance: 10, unit: ms}
  - {quantity: 'peak median correlation, Jaccard', value: 0.14, tolerance: 0.02}
  - {quantity: 'start of the peak bin, Jaccard', value: 110, tolerance: 11, unit: ms}
  criterion: The model of the planned analysis fitted to each bin (T, 8 chains). The peak is the largest posterior median over the
    epoch. The tolerance on the correlations is half the 89% HDI drawn in Figure 5A, about 0.02 on either side; that on
    the times is 10%, one bin. Reproduced when all four are within tolerance; partially reproduced when both peaks fall
    within the time tolerance and a height does not. Variants V1 and V2 are shown.
- id: fig5b-partial-peaks
  statement: Over time the partial correlation peaks higher for Wasserstein distance (0.11 at 90 to 100 ms) than for Jaccard distance
    (0.06 at 110 to 120 ms).
  source: Results, Time Course Analysis, paragraph 2; Figure 5B (cited in the text as Figure 4B)
  quote: that Wasserstein distance uniquely explained more variation in the neural RDMs, with the partial correlation peaking at ρ =
    0.11 (90–100 ms) for Wasserstein distance, but only at ρ = 0.06 (110–120 ms) for Jaccard distance
  expected:
  - {quantity: 'peak median partial correlation, Wasserstein', value: 0.11, tolerance: 0.02}
  - {quantity: 'start of the peak bin, Wasserstein', value: 90, tolerance: 10, unit: ms}
  - {quantity: 'peak median partial correlation, Jaccard', value: 0.06, tolerance: 0.02}
  - {quantity: 'start of the peak bin, Jaccard', value: 110, tolerance: 11, unit: ms}
  criterion: As fig5a-early-peak, for the partial correlations of each draw. The tolerance on the correlations is half the 89% HDI
    drawn in Figure 5B, about 0.02; that on the times is one bin of 10 ms, or 10% where larger. Reproduced when all four are
    within tolerance and the Wasserstein peak is the higher. Variants V1 and V2 are shown.
- id: fig5a-poi-difference
  statement: Within 150 to 225 ms the time-resolved correlation is larger for Wasserstein than for Jaccard distance, and the
    difference is largest just before and at the start of that window.
  source: Results, Time Course Analysis, paragraph 2; Figure 5A
  quote: the period of interest from our main analysis (150–225 ms) showed a larger correlation for Wasserstein distance than for
    Jaccard distance, though the difference was largest immediately before and at the start of the window
  criterion: From the fits of fig5a-early-peak, the difference of the posterior medians (Wasserstein minus Jaccard) per bin.
    Reproduced when its mean over the bins from 150 to 220 ms is above zero and, among the bins from 130 to 230 ms, the
    largest difference falls in one that starts at 130, 140 or 150 ms. The Discussion (paragraph 2) gives 130 to 160 ms for the
    same effect, which is what "immediately before and at the start" is taken to mean. Partially reproduced when the first part
    alone holds. Variants V1 and V2 are shown.
- id: fig5c-evidence-periods
  statement: The clearest evidence for a difference between the two distances comes earlier than most of the planned window, at around 70
    to 100 ms and 130 to 160 ms.
  source: Discussion, paragraph 2; Figure 5C
  quote: suggested that the clearest evidence for a difference between these models was in fact during earlier periods, between around
    70–100 and 130–160 ms, that only partially overlapped with the earlier portion of our time window
  criterion: Per bin, the BF for a Wasserstein correlation above the Jaccard correlation (Figure 5C), from the fits of fig5a-early-peak.
    The passage compares these periods with the planned window, so bins from 0 to 230 ms are compared; the later part of the
    epoch is reported apart. Reproduced when the bins of 70 to 100 ms and of 130 to 160 ms all have a BF above 15 (the paper's
    bound for a conclusive result) and the median BF of each period is above that of the bins from 160 to 230 ms. As the text
    says "around", either period may be moved by one bin. Partially reproduced when this holds for one of the two periods.
    Variants V1 and V2 are shown.
- id: fig5a-jaccard-negative-late
  statement: After 400 ms there is a sustained period in which the correlation of Jaccard distance with the neural RDMs is
    consistently negative.
  source: Results, Time Course Analysis, last paragraph; Figure 5A
  quote: after 400 ms, there was a sustained period during which the correlation between neural RDMs and Jaccard distance was
    consistently negative
  criterion: From the fits of fig5a-early-peak, the Jaccard correlation in the 60 bins from 400 to 1000 ms. The paper bounds neither
    the period nor "consistently". Readings are (a) the median is below zero in more than half of the 60 bins; (b) the 89%
    HDI is below zero in more than half of them. Reproduced when both hold; when only (a) holds, partially reproduced. The
    longest unbroken run of negative medians is reported. Variants V1 and V2 are shown.
- id: fig7-invariance-no-gain-poi
  statement: In the 150 to 225 ms window, making Wasserstein or Jaccard distance invariant to translation, scale or rotation by nonlinear
    optimisation does not greatly increase the brain-model correlation.
  source: Results, Analyses of Geometric Invariance, paragraph 7; Figure 7A and 7B, upper right panels
  quote: during the 150–225 ms window, the nonlinear optimisation method of implementing geometric invariance for Wasserstein distance
    ( Figure 7A ) and Jaccard distance ( Figure 7B ) did not seem to greatly increase the correlation
  criterion: A claim of absence with no test named; what the paper shows is each variant's posterior median and 89% HDI. The seven
    variants R, S, T, RS, RT, ST and RST of each measure (G) are compared with the default-position variant "-" of the same measure,
    the reference of Figure 7. Reproduced when no variant has an 89% HDI wholly above that of "-"; not reproduced when one has.
    G-W is not part of it, as it is not made by optimisation. The comparison with the planned, overlap-aligned RDMs is
    reported as a variant, and so are V1, V2 and V5.
- id: fig7a-p1-gromov-lowest
  statement: In the 80 to 130 ms window the correlation is very high for the Wasserstein variants, while Gromov-Wasserstein, the most
    invariant measure, has the lowest.
  source: Results, Analyses of Geometric Invariance, paragraph 7; Figure 7A, upper left panel
  quote: In the 80–130 ms window, the brain-model correlation was very high for Wasserstein distance, though the most invariant
    measure, Gromov-Wasserstein distance, showed the lowest correlation.
  criterion: Models G in the 80 to 130 ms window. "Very high" is not defined. Readings are (a) the posterior median of each of the eight
    Wasserstein variants is at or above the lower bound of the noise ceiling of that window (as Figure 7A shows; noise
    ceiling as in fig4-noise-ceiling); (b) it is higher than that of the same variant in the 150 to 225 ms window. Reproduced when
    (a) or (b) holds for all eight and G-W has the lowest median of the nine. Partially reproduced when only one of the two parts
    holds. Variants V1, V2 and V5 are shown.
- id: fig7b-p1-jaccard-variability
  statement: In the 80 to 130 ms window the Jaccard variants differ more among themselves than the Wasserstein variants, the scale-optimised
    one does best, and geometric invariance does not consistently raise the correlation.
  source: Results, Analyses of Geometric Invariance, paragraph 7; Figure 7B, upper left panel
  quote: For Jaccard distance, there was more variability between the geometric variants, with scale-optimised Jaccard distance performing
    the best, though geometric invariances did not consistently improve the brain-model correlation.
  criterion: Models G in the 80 to 130 ms window, posterior medians. Three parts. (1) The range of the eight Jaccard medians is larger than
    that of the eight Wasserstein medians (G-W left out). (2) The best Jaccard variant is scale-optimised, read as (a) variant S or (b) any
    variant that optimises scale (S, RS, ST, RST); the figure has RS highest and S second. (3) At least one of the seven invariant
    Jaccard variants has a lower median than "-". Reproduced when all three hold under one reading of (2); partially reproduced when two
    do. Variants V1, V2 and V5 are shown.
- id: fig7b-jaccard-translation-worst
  statement: The translation-only Jaccard variant, the method of the planned analysis, is among the worst of the Jaccard variants in the 150 to
    225 ms window.
  source: Results, Analyses of Geometric Invariance, paragraph 8; Figure 7B, upper right panel
  quote: performed among the worst of all the Jaccard distance variants compared for the period of interest
  criterion: Models G in the 150 to 225 ms window, posterior medians of the eight Jaccard variants. "Among the worst" is read as (a) one of the
    two lowest medians, as the figure shows, or (b) one of the four lowest. Reproduced under (a); when only (b) holds the
    outcome is reproduced on the weaker reading and the notes say so. Variants V1 and V2 are shown.
- id: fig7-wasserstein-outperforms-jaccard
  statement: Across the geometric variants Wasserstein distance predicts the neural dissimilarities better than Jaccard distance somewhat
    consistently.
  source: Results, Analyses of Geometric Invariance, paragraph 8; Figure 7
  quote: Nevertheless, this exploratory analysis suggests that Wasserstein distance somewhat consistently outperforms Jaccard distance in predicting
    neural dissimilarities.
  criterion: Models G, posterior medians, comparing each of the eight variants of Wasserstein distance with the same variant of Jaccard
    distance. The sentence follows one on the period of interest and names no window, so the readings are (a) the 150 to 225 ms window
    (eight pairs) and (b) both windows (sixteen pairs). "Somewhat consistently" is read as more than half of the pairs. Reproduced when
    Wasserstein has the higher median in more than half of the pairs under (a) or (b); the number of pairs is reported. Variants
    V1 and V2 are shown.
- id: fig7a-gromov-later
  statement: Gromov-Wasserstein distance predicts the early activity around 100 ms somewhat worse than the Wasserstein variants, but later activity
    much better, with a marked peak at around 160 ms and a lasting advantage through the epoch.
  source: Results, Analyses of Geometric Invariance, last paragraph; Figure 7A
  quote: Gromov-Wasserstein performed somewhat worse than the Wasserstein distance measures in predicting early activity at around 100 ms (see
    Figure 7A , upper panel), but performed much better in predicting neural dissimilarities in later periods, with a marked peak at around
    160 ms, and prolonged period of better performance throughout the epoch
  expected:
    quantity: time of the Gromov-Wasserstein peak after the early one
    value: 160
    tolerance: 16
    unit: ms
  criterion: Models G, in the 80 to 130 ms window and time-resolved (T). Three parts. (1) In the 80 to 130 ms window the G-W median is below that of
    each of the eight Wasserstein variants. (2) The G-W time course has a local maximum of its median whose bin centre is within
    tolerance of 160 ms, and there G-W is above all eight variants. (3) From 170 to 1000 ms, G-W is better in more than half of the bins,
    "better" read as (a) above the highest of the eight medians or (b) above their mean. Reproduced when all three hold under one
    reading of (3); partially reproduced when two do. Variants V1, V2, V4 and V5 are shown.
- id: fig8-anns-similar-to-wasserstein
  statement: The best layers of ResNet-50 and CORnet-Z predict the neural RDMs about as well as Wasserstein distance.
  source: Results, Comparison to ANNs, last paragraph; Figures 7 and 8
  quote: showed that model RDMs calculated from activation patterns of the best-performing layers of ResNet-50 and CORnet-Z performed similarly to
    Wasserstein distance in predicting neural RDMs
  data: with_inputs
  criterion: ANN RDMs as in Supp. G, letters at the centre of 224 x 224 images, activations of the 16 ResNet-50 blocks and the CORnet-Z layers V1,
    V2, V4 and IT, Pearson correlation distance, ranked; three training sets per architecture (letters, ImageNet, both). The repository holds
    these RDMs per layer (stim_sim/ANNs, as correlations). One model B per layer with the neural RDM (8 chains, 5000 + 5000), in
    both windows. "Similarly" has no test. It is read as overlap of the 89% HDIs, the interval the paper plots, between the best
    layer of an architecture and the best Wasserstein variant of Figure 7, as the last paragraph of the Introduction words it ("the best performing
    variants of Wasserstein distance perform similarly to the best layers of ANNs"). Reproduced when they overlap for both
    architectures in both windows; partially reproduced when they do in two or three of the four cases. Variants V1 and V2
    are shown.
- id: fig8-architectures-compared
  statement: ResNet-50 and CORnet-Z align about equally well with neural activity, but the alignment of the CORnet-Z layers depends much less on what
    the network was trained on.
  source: Results, Comparison to ANNs, last paragraph; Figure 8
  quote: The analysis also revealed that ResNet-50 and CORnet-Z activations aligned similarly well with patterns of neural activity, though the
    brain-model alignment observed for layers CORnet-Z varied much less by differences in training sets than did the alignment observed for ResNet-50.
  data: with_inputs
  criterion: Fits of fig8-anns-similar-to-wasserstein. (1) In each window the 89% HDIs of the best ResNet-50 layer and the best CORnet-Z layer
    overlap. (2) For each layer, the range of its posterior median over the three training sets; the mean of these ranges is smaller for CORnet-Z
    than for ResNet-50. The paper gives no measure for either; the windows are read as (a) both, each on its own, or (b) the 150 to
    225 ms window only. Reproduced when (1) and (2) hold under one reading; partially reproduced when one of them does.
  depends_on:
  - fig8-anns-similar-to-wasserstein
- id: fig8-deep-not-final-layers
  statement: In both networks the layers that align best with neural activity are generally deep, but not the final ones.
  source: Results, Comparison to ANNs, last paragraph; Figure 8
  quote: both ResNet-50 and CORnet-Z showed a pattern in which the layers which aligned best with neural activity were generally deep in the model,
    but not final
  data: with_inputs
  criterion: Fits of fig8-anns-similar-to-wasserstein. For each of the six networks and two windows, the layer with the highest posterior median. It
    counts as deep but not final when it is in the second half of the layers and is not the last one (blocks 3.1 to 4.1 of ResNet-50, block
    numbers from 0 as in Figure 8; V4 of CORnet-Z). "Generally" is read as more than half, of (a) the 12 cases or (b) the six cases of
    each window taken alone. Reproduced when it holds under (a) or in both windows of (b); the count per architecture is reported.
  depends_on:
  - fig8-anns-similar-to-wasserstein
- id: supp-g-ann-letter-accuracy
  statement: Of the four networks trained to recognise letters, three name all 30 letter images correctly, and the ResNet-50 trained on letters only makes
    one error, taking m for n.
  source: Supplementary Materials G, Feature Extraction and RDM Calculation, paragraph 2
  quote: Three of four models showed 100% (top-1) accuracy in letter identities predicted from the model output layers. The ResNet-50 model trained on letters
    only, which made one incorrect prediction of n for the letter image of m.
  data: with_inputs
  expected:
  - {quantity: letter-trained networks with 100% top-1 accuracy, value: 3, tolerance: 0, unit: networks}
  - {quantity: 'errors of the ResNet-50 trained on letters only', value: 1, tolerance: 0, unit: letters}
  criterion: It needs the authors' trained networks, which the paper does not say are deposited and which were not found in the repository, and uses no EEG.
    Networks trained anew as Supp. G describes would test the training recipe, not this result, since which letter is missed depends on the
    training run.
E
python tools/claims_check.py claims/taylor-2025.yaml paper/10.1162-nol.a.19.txt; echo ---; python tools/claims_check.py claims/taylor-2025.yaml paper/10.1162-nol.a.19.txt $TMPDIR/supp.txt; grep -n "rather\|—\|–" claims/taylor-2025.yaml | head -20; find $TMPDIR/gin/lettersim-ot-rsa -name "*.pth" -o -name "*train*" | head; grep -n "" /dev/null; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
p='claims/taylor-2025.yaml'; s=open(p,encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
r('''# - Supp. B, Figure 3, gives 4.1% total variance for the 64-component ICA, for all components.
''','')
r('''# O2, size of the letter images. "A maximum height of 250 pixels" can mean (a) a font size of 250 pixels, as
#   the code does, or (b) a tallest letter of 250 pixels. (a) is used, since the code settles it.
''','''# Details left open for one claim only are named, with their readings, in its criterion. One that the code
# settles is the size of the letter images; "a maximum height of 250 pixels" is a font size of 250 pixels
# (00_get_orth_model_rdms.py), and likewise 75 for G.
''')
i=s.index('  criterion: A claim of similarity for which the paper gives no measure or test; it shows'); j=s.index('  depends_on:',i)
s=s[:i]+'''  criterion: A claim of similarity for which the paper gives no measure or test; it shows one participant's ERPs
    averaged over all letters (sub-12). Both fits as in supp-b-ica-64-components-fail with 32 components. Supp.
    Figure 7 sets the two cleaned ERPs beside the ERP without ICA, and that is the comparison used. Reproduced
    when both percentages are within tolerance and the root-mean-square difference between the two cleaned
    ERPs, over channels and samples from -200 to 1000 ms, is smaller than the difference of either from the
    ERP without ICA. Partially reproduced when one of the two parts holds. The size of the difference next to
    the ERP itself is reported. As the paper names no measure, the outcome rests on an assumption.
'''+s[j:]
r(''' That the shared part is shared with Jaccard distance is shown by
    a model without the other controls, reported beside it.''',''' The paper infers the
    sharing from this drop; the correlation of the size RDM with the Jaccard RDM in the same model is reported beside it.''')
i=s.index('  criterion: The time-resolved model of supp-d-visual-size-early, correlation'); j=s.index('- id: supp-d-no-phon',i)
s=s[:i]+'''  criterion: The time-resolved model of supp-d-visual-size-early, correlation of the letter frequency RDM. The paper gives
    no test or threshold for "clear"; Figure 9b draws posterior medians only, and Figure 9a the 89% HDI for 150 to 225 ms.
    Readings are (a) the largest median of the epoch lies after 500 ms and is larger than any median, in absolute
    value, between 0 and 500 ms; (b) the 89% HDI in the 150 to 225 ms window includes zero, while some bins after 500 ms
    have an HDI above zero. Reproduced when both hold; when they differ, both are shown and the outcome rests on an
    assumption. Partial correlations are reported as well. Variants V1 and V2 are shown.
'''+s[j:]
r('Geometric Invariance, paragraph 7','Geometric Invariance, paragraph 6',3)
r('Geometric Invariance, paragraph 8','Geometric Invariance, paragraph 7',2)
r('one error, taking m for n.','one error, reading the letter m as n.')
open(p,'w',encoding='utf8').write(s)
E
python $TMPDIR/fix.py && python tools/claims_check.py claims/taylor-2025.yaml paper/10.1162-nol.a.19.txt $TMPDIR/supp.txt; python - <<'E'
import yaml
d=yaml.safe_load(open('claims/taylor-2025.yaml')); c=d['claims']; ids={x['id'] for x in c}
print(len(c),*[f"{k}:{sum(k in x for x in c)}" for k in('quote','inferred','statistics','criterion','expected')], sum(x.get('data')=='with_inputs' for x in c))
print([y for x in c for y in x.get('depends_on',[]) if y not in ids])
E
grep -n -i "rather\|—" claims/taylor-2025.yaml; git status --short | grep -v '^?? \.'; grep -c "Paragraph" /dev/null; awk '/^## Analyses of Geometric/{p=1;n=0} /^## Comparison to ANN/{p=0} p&&NF{print ++n": "substr($0,1,60)}' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -lad scripts; ls -la scripts | head -4; sed -n 95,122p claims/taylor-2025.yaml
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 29 15:48 scripts
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 29 15:48 scripts
#   pairs) when they are joined to the model RDMs. The noise ceiling is not affected.
# V3, ICA copy. In 02_preprocessing.py the 1 to 100 Hz copy is made from the data already filtered to 0.1 to
#   40 Hz, so the ICA was in effect fitted to 1 to 40 Hz. Supp. B reports that this cutoff changes little.
# V4, prior. For the time-resolved models of G and of the ANNs the code uses LKJ eta 1, and for those of the
#   Jaccard variants 4 chains of 2500 + 2500 iterations; Supp. E says eta 1.5 and 8 chains. No outcome
#   depends on it.
# V5, translation bounds. The Methods bound translation between -x and 2x; the code between -0.99 and 0.99
#   times the larger image dimension, on a logistic scale.
#
# Open details, which neither the text nor the code fixes.
# O1, epochs dropped for a response. The text drops an epoch when a letter trial has a response "either
#   during stimulus presentation, or within 250 ms of either the epoch onset or the offset (including the 200
#   ms baseline period)". The code has no such step of its own; it only rejects by the annotations of the raw
#   file. Readings: (a) any key press from 250 ms before the start of the epoch to 250 ms after its end (-450
#   to 1250 ms); (b) any key press from 250 ms before stimulus onset to 250 ms after stimulus offset (-250 to
#   1000 ms). Both are run; the count of excluded epochs says which one the paper used.
# Details left open for one claim only are named, with their readings, in its criterion. One that the code
# settles is the size of the letter images; "a maximum height of 250 pixels" is a font size of 250 pixels
[... 10 more lines not kept]
```

**Agent**

I've written `claims/taylor-2025.yaml` with 33 claims. It passes the schema, and every quote matches its source text. I haven't committed it.

**Text read**
- **Article:** the published version from PubMed Central (PMC12534030).
- **Supplement:** all sections, A to G, extracted from the PDF.
- **Figures:** the article PDF wasn't supplied, so I read the figures from the image files in the authors' repository.
- **Code:** the authors' GIN repository at commit `cb102ba`, plus the source of rsatoolbox v0.1.3, the version it pins. I didn't open the EEG, epoch, neural RDM, noise-ceiling or posterior-draw folders.

**Counts**

| Item | Claims |
|---|---|
| Quote | 32 |
| `inferred` (noise ceiling, read by eye from Figure 4) | 1 |
| Statistics | 4 |
| Expected values | 14 |
| Criterion | 33 |
| `with_inputs` (word frequencies, phonology, neural networks, or no EEG) | 10 |

**Checker**
- **Main text alone:** it reports 8 problems. Seven are quotes that appear only in the supplement PDF.
- **With the supplement text added:** one remains, the paper's misprint "−008" for −0.008, which Figure 4 confirms.

**Where the code departs from the Methods**

I found these by reading the source, not by running it. The Methods decide each criterion, and the code's choices are named as variants. The printed numbers come from the code, so exact values may not match.
- **Averaging:** the code averages over time within each window, while the Methods concatenate the samples.
- **Letter order:** the code appears to mislabel ä, ö, ü and ß in the neural RDMs, which affects 110 of 435 letter pairs.
- **Smaller ones:** the filter on the ICA copy, some prior and sampling settings, and the translation bounds.

**Details left open, with the readings named**
- **Dropped epochs:** which key presses exclude an epoch, −450 to 1250 ms or −250 to 1000 ms.
- **Exclusion percentage:** whether the base is 750 trials or the epochs kept.
- **Loose wording with no test in the paper:** "very high", "among the worst", "somewhat consistently", "consistently negative", "early periods", "no clear effect", "similarly" and "generally deep". Each criterion gives its reading or readings.
- **Bayes factors:** I judge these against the paper's own bound of 15, not the exact printed values.

**Missing from the paper**
- **Trained networks:** I found no trained weights or training script for the letter-trained networks, so `supp-g-ann-letter-accuracy` probably can't be tested.
- **Pilot data:** the paper names no deposit for it, so I left out the pilot and its power simulation.
- **Preregistration:** I didn't read it.

## End of run

47 turns, 7 minutes, $3.31 at API prices, result: success.
