# heller-2024 · claims · run 52443828136

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Grep**

```json
{
 "pattern": "^#+ ",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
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
[... 1 more lines not kept]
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

**Agent calls Bash**

```bash
ls -la . paper claims tools; wc paper/*.txt; head -c 3000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 215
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
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; grep -rl "z08kprrp4\|heller" --include=* . 2>/dev/null | grep -v '^./.git/' | head; cat tools/claims_check.py | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.89936.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/dryad-z08kprrp4.yaml papers/datasets/heller-2024.yaml schemas/claims.schema.json; sed -n 60,200p tools/claims_check.py
```

```
# Whether each paper Dryad:z08kprrp4 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dryad
  id: z08kprrp4
date: '2026-12-29'
papers:
- doi: 10.7554/elife.89936
  relation: primary_article
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names Dryad:z08kprrp4 and no other dataset.
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.7554/elife.89936
[... 411 more lines not kept]
```

**Agent**

The full text, Methods and supplement legends are present. Next, the paper's code.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p code && cd code && git clone -q https://github.com/crheller/eLife2024_Task repo 2>&1 | tail -3; cd repo && git log -3 --format='%H %ad %s' && git ls-files | head -200 && cat README* && git ls-files | xargs wc -c | tail -1
```

**Agent calls Bash**

```bash
curl -sL "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.z08kprrp4" | head -c 6000; grep -n -B3 -A25 "z08kprrp4" targets/dryad.json | head -60
```

```
1e9dea8e63d63f4f5fd2d18d0455ce215aad7e9a Wed Aug 21 10:21:40 2024 +0200 Create LICENSE
7dc6c14058560a75649b358dddf6ada6fe4800c6 Thu Aug 8 10:53:18 2024 +0200 Update README.md
0c55009cdca785b110c2577edd86818d3ca5780d Thu Aug 8 10:52:53 2024 +0200 Update README.md
.gitignore
LICENSE
README.md
cacheScripts/README.md
cacheScripts/cache_FA.py
cacheScripts/cache_popChoiceDecoding.py
cacheScripts/cache_popDecoding.py
cacheScripts/cache_singleNeuronDprime.py
cacheScripts/cache_uTar_uCat.py
environment.yml
figure_scripts/fig1/fig1_and_S1.py
figure_scripts/fig2/S1.py
figure_scripts/fig2/fig2a_and_S2-4.py
figure_scripts/fig2/fig2b-e_and_S2.py
figure_scripts/fig3/S1.py
figure_scripts/fig3/fig3a,d.py
figure_scripts/fig3/fig3bc,ef_and_S2.py
[... 48 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; cat settings.py cacheScripts/README.md cacheScripts/cache_singleNeuronDprime.py cacheScripts/cache_popDecoding.py cacheScripts/cache_uTar_uCat.py; wc -l helpers/*.py
```

```
import os
rr = os.path.dirname(__file__)
RESULTS_DIR = os.path.join(rr, "data/elife2024/eLife2024_data")

if os.path.isdir(RESULTS_DIR)==False:
    os.system(f"mkdir {RESULTS_DIR}")

BAD_SITES = [
    "CRD013b", # not enough trials
    "ARM004e", # not enough cells
    "ARM005e", # not enough cells
    "CLT016a", # not enough cells
]

# ================ matplotlib settings =====================
import matplotlib as mpl
mpl.rcParams['axes.spines.right'] = False
mpl.rcParams['axes.spines.top'] = False
mpl.rcParams['font.size'] = 8
mpl.rcParams['xtick.labelsize'] = 8 
[... 533 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; cat figure_scripts/fig1/fig1_and_S1.py "figure_scripts/fig2/fig2b-e_and_S2.py" "figure_scripts/fig3/fig3bc,ef_and_S2.py"
```

```
"""
Summary of behavior performance across all training (on real task)
for each animal

RT plots for each animal (for a supplmental)
d' performance across all animals as summary
"""
# set up python path to access helper functions
import os
rdir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
import sys
sys.path.append(rdir)

from settings import RESULTS_DIR
import json
import helpers.tin_helpers as thelp
from helpers.plotting import plot_RT_histogram
import numpy as np
import matplotlib.pyplot as plt

[... 453 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; cat figure_scripts/fig3/S1.py figure_scripts/fig4/fig4a-b.py figure_scripts/fig4/S1.py
```

```
"""
Loop over datasets.
For each, load pupil.
Split pupil into trial types (HIT, CORRECT_REJECT, MISS, FALSE ALARM vs. PASSIVE)

Create supplemental figure that shows
    1. baseline pupil reflects behavior (so impulsivity, basically)
    1.2. baseline pupil shows inverted U (incorrect trials have either bigger or smaller pupil)
    2. delta pupil reflects reward (bigger delta for rewarded - correct, trials)

"""
import os
rdir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
import sys
sys.path.append(rdir)

from nems.tools import recording

from settings import RESULTS_DIR
from itertools import combinations
[... 494 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; cat figure_scripts/fig5/S1.py figure_scripts/fig5/fig5b.py figure_scripts/fig5/fig5c-d_and_S2.py
```

```
"""
3 comparisons (6 panels)
    Active vs. passive %sv, loading sim, and dimensionality
    for A1 / PEG
"""
import os
rdir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
import sys
sys.path.append(rdir)

from settings import RESULTS_DIR

import scipy.stats as ss
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

batch = 324
sqrt = True
db = pd.read_csv(os.path.join(RESULTS_DIR, "db.csv"), index_col=0)
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; cat cacheScripts/cache_FA.py cacheScripts/cache_popChoiceDecoding.py helpers/loaders.py
```

```
<persisted-output>
Output too large (53.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cb87bac3-96e0-4437-8870-bb44b0096e77/tool-results/bgms5nqut.txt

Preview (first 2KB):
"""
Cache FA model and metrics for all sites.

Inspired by Umakanthan 2021 neuron paper -- bridging neuronal correlations / dim reduction
Cache script --  
for each site, calculate:
    - % shared variance
    - loading similarity
    - dimensionality
    - also compute dimensionality / components of full space, including stimuli, using PCA (trial-averaged or raw data?)
        - think raw data is okay, but we'll do both. The point we want to make is that variability coflucates in a space with dim < total dim
"""
import os
rdir = os.path.dirname(os.path.dirname(__file__))
import sys
sys.path.append(rdir)
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; cat helpers/decoding.py helpers/fametrics.py helpers/preprocessing.py helpers/tin_helpers.py
```

```
from dDR.dDR import dDR
from dDR.PCA import PCA
from dDR.utils.decoding import compute_dprime
import numpy as np

def get_noise_axis(X, stims):
    """
    center X then compute first PC
    """
    nc = X[stims[0]].shape[0]
    Xa = (X[stims[0]] - X[stims[0]].mean(axis=1, keepdims=True)).reshape(nc, -1)
    for s in stims[1:]:
        center = X[s] - X[s].mean(axis=1, keepdims=True)
        center = center.reshape(nc, -1)
        Xa = np.concatenate((Xa, center), axis=1)

    pca = PCA(n_components=1)
    pca.fit(Xa.T)
    
    return pca.components_
[... 602 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cb87bac3-96e0-4437-8870-bb44b0096e77/tool-results/bgms5nqut.txt",
 "allow_large": true
}
```

```
1	"""
2	Cache FA model and metrics for all sites.
3	
4	Inspired by Umakanthan 2021 neuron paper -- bridging neuronal correlations / dim reduction
5	Cache script --  
6	for each site, calculate:
7	    - % shared variance
8	    - loading similarity
9	    - dimensionality
10	    - also compute dimensionality / components of full space, including stimuli, using PCA (trial-averaged or raw data?)
11	        - think raw data is okay, but we'll do both. The point we want to make is that variability coflucates in a space with dim < total dim
12	"""
13	import os
14	rdir = os.path.dirname(os.path.dirname(__file__))
15	import sys
16	sys.path.append(rdir)
17	
18	import helpers.fametrics as fhelp
19	from settings import RESULTS_DIR
20	import pandas as pd
[... 1114 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sL https://raw.githubusercontent.com/crheller/dDR/master/dDR/utils/decoding.py | head -90; curl -sL https://raw.githubusercontent.com/crheller/dDR/master/dDR/dDR.py | head -120; grep -n -i ddr code/repo/environment.yml; curl -sL "https://www.ncbi.nlm.nih.gov/pmc/oai/oai.cgi?verb=GetRecord" | head -c 200; ls ~/work/encore-registry/encore-registry/claims | head -30
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -rn "BAD_SITES\|load_choice_FA\|create_pupil_mask" code/repo --include=*.py | head; 
python3 - <<'E'
import numpy as np
class M: pass
m=M(); m.c=np.array([[3.,4.],[1.,1.]]); l=m.c[0,:]; l/=np.linalg.norm(l); print("in-place:",m.c)
print("min exact two-sided wilcoxon n=12, n=18:",2/2**12,2/2**18)
E
mkdir -p fig; cd fig
curl -sL -A "Mozilla/5.0" "https://elifesciences.org/articles/89936" -o page.html; ls -la; grep -o 'https://iiif[^"]*fig[0-9][^"]*' page.html | sort -u | head -40
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  head -60 claims/ali-2023.yaml; git log --oneline | head -3; cat .gitignore | head -30
```

```
# Claims for "Best Parameters of Heart Rate Variability for Assessing Autonomic Responses to Brief
# Rectal Distention in Patients with Irritable Bowel Syndrome" (Sensors, 2023),
# doi:10.3390/s23198128 (ali-2023), whose data are in SPARC:406.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read. The open access full text from Europe PMC (PMC10575372, JATS flattened, in
# paper/10.3390-s23198128.txt): main text, Methods, the legend of Figure 1 and Tables 1 to 9. The
# text mentions no supplement. No PDF was supplied. The only figure is a drawing of the protocol.
# The paper links no code: some parameters come from "MATLAB code developed by the authors", the
# others from "previously validated software developed in the lab" (Methods 2.3), neither given.
# Data availability is "upon request".
#
# The dataset, by its archive title and description only: the paper's title, "ECG recordings and
# HRV analysis for the IBS patients during baseline and repetitive sessions of rectal distension".
# The archive also names a protocols.io protocol (10.17504/protocols.io.j8nlko3x1v5r/v1). The paper
# does not cite it, so it was not read and no method below comes from it. No file was opened.
#
# Data the paper used, as it reports them. 19 patients with constipation-predominant IBS (Rome 4),
# five sessions each, at least 4 days apart. In each session one ECG (three chest electrodes) was
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/fig; for f in fig1 fig2 fig2-figsupp2 fig4 fig5; do curl -sL -A "Mozilla/5.0" -o $f.jpg -w "$f %{http_code} %{size_download}\n" "https://europepmc.org/articles/PMC11341091/bin/elife-89936-$f.jpg"; done; file *.jpg
curl -sL -o iiif.jpg -w "iiif %{http_code} %{size_download} %{content_type}\n" "https://iiif.elifesciences.org/lax/89936%2Felife-89936-fig2-v1.tif/full/1500,/0/default.jpg"; file iiif.jpg
```

Result: the fetched text is not kept.

**Agent**

eLife's public image server serves the figures, and the article is open access. I'll read the panels whose numbers aren't in the text.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; for f in fig1 fig3 fig4 fig5 fig2-figsupp2 fig3-figsupp1 fig4-figsupp1 fig5-figsupp1 fig5-figsupp2 fig3-figsupp2; do curl -sL -o $f.jpg -w "$f %{http_code} %{content_type}\n" "https://iiif.elifesciences.org/lax/89936%2Felife-89936-$f-v1.tif/full/1400,/0/default.jpg"; done; pwd
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/iiif.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig2-figsupp2.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig3.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig4.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig5.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig3-figsupp1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig4-figsupp1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig5-figsupp1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig5-figsupp2.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig3-figsupp2.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > claims/heller-2024.yaml <<'EOF'
# Claims for Heller, Hamersky & David (2024), "Task-specific invariant representation in auditory
# cortex" (eLife), doi:10.7554/elife.89936 (heller-2024), whose data are in DRYAD:z08kprrp4.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read. The version of record from PubMed Central (PMC11341091, JATS flattened, in
# paper/10.7554-elife.89936.txt): main text, Methods, and the legends of Figures 1 to 5 and of all
# their figure supplements, which are the paper's whole supplement. No PDF was supplied. The images
# of Figures 1 to 5, Figure 2-S2, 3-S1, 3-S2, 4-S1, 5-S1 and 5-S2 were viewed on eLife's image
# server (version 1 files) for the counts, directions and significance marks printed in the panels
# only. "Figure 3-S1" below means Figure 3, figure supplement 1, and so on.
#
# Code read. https://github.com/crheller/eLife2024_Task, commit
# 1e9dea8e63d63f4f5fd2d18d0455ce215aad7e9a (cache scripts for the analyses, one script per figure,
# helpers), and the package it uses for dimensionality reduction and d-prime,
# https://github.com/crheller/dDR (master branch, dDR/dDR.py and dDR/utils/decoding.py; the paper's
# environment file does not pin a commit). The repository holds no data and no printed outputs.
#
# The dataset, by its archive title and description only: spike-sorted data of all the
# electrophysiology experiments as spike counts at 10 Hz and 50 Hz, in the NEMS recording format,
# with the animal's behavior on each trial, and cached results of several analysis stages. The
# repository's README files add that the summary data of Figure 1 are included. No data were opened.
# The cached results are the authors' own outputs. A claim is tested by computing from the
# recordings; the cached results can be compared with that, and do not replace it.
#
# Data the paper used, as it reports them. Four adult male ferrets, head-fixed, go/no-go
# tone-in-noise detection. Distractors are narrowband noise bursts (0.3 octave, 0.3 s, 0.2 s
# interval, 60 dB SPL). The target is a tone at a frequency fixed within a session, alone (Inf dB)
# or masked by noise centered on it (-10, -5 or 0 dB SNR). The catch is that noise with no tone.
# Licks 0.2 to 1.0 s after target onset are rewarded. Active blocks alternate with passive listening.
# Trial outcomes are hit, miss, correct reject and false alarm. Single units come from 64-channel
# probes in primary (A1) and non-primary (dPEG, called PEG in the code) auditory cortex, isolation
# above 85%. Pupil size was recorded by video.
# - Single neurons: 481 in A1, 377 in dPEG.
# - Population analyses: A1 18 sessions from 3 animals, dPEG 12 sessions from 4 animals. A session is
#   one recording site.
# - Pupil: 39 sessions, 4 animals. Behavior against decoding: 60 (A1) and 44 (dPEG) target-catch pairs.
#
# SHARED METHODS, cited by the criteria below.
#
# D. Population decoding (Methods, Neural population d-prime; cacheScripts/cache_popDecoding.py,
# helpers/decoding.py, helpers/loaders.py, figure_scripts/fig3/fig3bc,ef_and_S2.py).
# D1 Response. Each neuron's mean activity over the 300 ms of sound, per trial. In the code this is
#    0.1 to 0.4 s of the stimulus epoch at 10 Hz, as the epoch opens with 0.1 s of silence.
# D2 Active trials. Hit, correct reject and miss trials (Methods, Single neuron evoked activity, and
#    the decoding code). The Results (pupil, paragraph 2) say instead "we focused only on correct
#    trials in our decoding analysis". Hit, correct reject and miss is the main result; hit and
#    correct reject only is shown as a variant.
# D3 Scaling. OPEN. The Methods say "z-scored population activity" without saying over which trials;
#    the code decodes spike counts that are not z-scored. d-prime after this reduction depends on
#    scaling. Readings (a) each neuron z-scored over all its single-trial responses in the session,
#    active and passive together, so that the states stay comparable; (b) no z-scoring, as in the code
#    that made the figures. Claims of absence are judged on (a), the Methods, with (b) as a variant.
# D4 Dimensionality reduction (dDR), for each stimulus pair. Signal axis, the difference of the two
#    mean responses. Noise axis, the first principal component of the covariance, made orthogonal to
#    the signal axis. The Methods do not say which trials enter; the code settles it. Both axes use
#    active and passive trials pooled, with equal numbers of each per stimulus (random subsample of
#    the larger). The noise axis comes from all target and catch trials, each centered on its
#    stimulus mean, and is the same for every pair. The same plane serves both states.
# D5 d-prime. In the plane, d-prime squared is dmu' inv(Sigma) dmu, with Sigma the mean of the two
#    stimulus covariances, in each state separately; d-prime is its square root. Not cross-validated.
# D6 Pairs. All pairs within target vs. target (T vs. T), distractor vs. distractor (D vs. D) and
#    target vs. catch (T vs. C). Each stimulus needs at least 5 active and 5 passive trials.
# D7 Change. (active - passive) / (active + passive) for each pair (Figure 3 legend), averaged over the
#    pairs of a category within a session. Tests are two-sided Wilcoxon signed-rank tests across
#    sessions, alpha 0.05 (Methods, Statistical tests). No correction is mentioned.
# D8 Pupil correction. For each neuron and stimulus, a linear fit of the response on pupil size over
#    all trials, whose pupil-dependent part is subtracted while the mean response is kept (Methods,
#    Pupil-indexed arousal control). In helpers/preprocessing.py the fit is made in each time bin on
#    the residuals from the stimulus mean. The code selects epochs named STIM or TAR_ only, so catch
#    responses appear to stay uncorrected; the Methods say "each stimulus", so catch is corrected in
#    the main result and the code's choice is a variant. Pupil is shifted by 750 ms relative to
#    spikes (Methods, Pupil recording), unless the deposited signal is shifted already.
#
# F. Factor analysis (Methods, Factor analysis - population metrics; cacheScripts/cache_FA.py,
# helpers/fametrics.py). One model per session, state and stimulus, on the pupil-corrected responses
# (D1, D2, D8; not z-scored in the code), centered on the stimulus mean. The number of factors
# maximizes the log-likelihood; the Methods do not say on which trials. The code fits even-numbered
# trials, scores the odd-numbered ones, for 1 up to 50 factors or the number of neurons, and refits
# on all trials. Loading similarity is 1 - var(w) x N, with w the unit-length loadings of the first
# factor and N the neurons. Percent shared variance is the mean over neurons of shared over total
# variance. First factor, the one with the most shared variance.
# F1 Unit of the tests in Figure 5B and 5-S1. The Methods say values are first averaged within a
#    session, and the legends give n in sessions. The code tests single stimuli (5-S1) or target-catch
#    pairs (5B) as samples. With 12 sessions the exact two-sided Wilcoxon test cannot give p below
#    0.00049, so the reported p = 6.9e-5 for dPEG fits the code and not the Methods. Session means are the
#    main result; the code's unit is a variant.
# F2 Stimuli in 5-S1. The Methods and legend say catch only; the code uses every target and catch.
#    Catch only is the main result; all of them is a variant.
#
# S. Simulations (Methods, Factor analysis - simulations; cache_popDecoding.py, loaders.py,
# figure_scripts/fig5/fig5c-d_and_S2.py). For each target and catch and each state, 2000 responses
# drawn from a Gaussian with the mean response (mu) and factor analysis covariance (shared + independent)
# of the models below, then decoded (D5) in the plane (D4) and on the discrimination axis of the
# real data of that state, as in the code. The active state always uses the active estimates; the
# passive state uses these.
#   null: active mu, active shared, active independent.   gain only: passive mu, the rest active.
#   independent variance: passive mu, passive independent, active shared.   shared variance: all passive.
# S1 Departures of the code from these definitions, each shown as a variant. The null model takes its
#    mean over active and passive trials together. The independent variance model keeps the active
#    correlations and not the active covariance. The first factor is scaled to unit length, in place,
#    before the shared covariance is stored, so that covariance is not the fitted one.
# S2 Comparison of models. Pearson r between simulated and actual values, for each model. 1000
#    bootstrap resamples of r; a model does not differ from the shared variance model when the 97.5th
#    percentile of its bootstrap exceeds the shared variance model's observed r (Methods, Statistical
#    tests). The code uses the 95th percentile, and 100 resamples for selectivity (a variant).
#
# Random choices (subsamples, shuffles, bootstraps, simulated draws) are repeated with several seeds,
# as the paper gives none in the text; the median result is used and the spread is shown. This is a
# standard choice.
schema_version: 2
paper: doi:10.7554/elife.89936
claims:
- id: fig1b-psychometric-dependence
  statement: Behavioral d-prime for detecting the target against the catch rises with target SNR,
    from near chance at the lowest SNR to its highest value for the pure tone, across sessions and
    the four animals.
  source: Results, Psychometric tone-in-noise detection behavior, paragraph 2; Figure 1B
  quote: performance showed a clear psychometric dependence on target SNR ... All animals could
    easily discriminate between the pure tone (Inf dB) target and catch stimulus, while performance
    for lower SNR target stimuli approached the chance level
  criterion: d-prime is Z(target response rate) minus Z(catch response rate) per session and target
    SNR (Methods, Analysis of behavioral performance), averaged over sessions for each animal, then
    over animals (Figure 1B). As in fig1_and_S1.py, an SNR enters for an animal only when it was
    used in more than 10 sessions. The paper gives no test. Reproduced when the mean over animals
    rises at each step from -10 to -5 to 0 to Inf dB, and every animal's value for Inf dB is above 0
    and is its highest. Partially reproduced when only the mean over animals behaves so. The paper
    does not say how a response rate of 0 or 1 is handled in Z. This is open, with d-prime values
    deposited by the authors used first. If they must be recomputed, the readings are (a) such
    sessions left out and (b) rates moved by half a trial, a standard choice.
- id: fig2bc-a1-discriminable-neurons
  statement: About a quarter of A1 neurons respond significantly differently to the pure tone target
    and the catch, in passive (123 of 481) and in active trials (116 of 481).
  source: Results, Diverse effects of task engagement on single neurons, paragraph 2; Figure 2B and
    2C (counts printed in the panels)
  quote: In both A1 and dPEG, responses to target and catch stimuli were significantly discriminable
    for a subset of single neurons (about 25% in both areas
  expected:
  - quantity: A1 neurons with significant target vs. catch d-prime, passive (of 481)
    value: 123
    tolerance: 12.3
    unit: neurons
  - quantity: A1 neurons with significant target vs. catch d-prime, active (of 481)
    value: 116
    tolerance: 11.6
    unit: neurons
  criterion: Per neuron, d-prime between the Inf dB target and the catch, from single-trial responses
    in the 300 ms sound window (0.1 to 0.4 s of the epoch at 10 Hz). It is the absolute difference of
    the means over the square root of the mean of the two variances (cache_singleNeuronDprime.py and
    the dDR package). Significant when above the 95th percentile of 100 values obtained with
    stimulus identity shuffled across trials (Methods, Statistical tests). Main result, the Methods,
    with active trials being hit, correct reject and miss. Variant, the code, with hit and correct
    reject only and a null that draws equal numbers per stimulus with replacement before
    shuffling. The population of neurons is open. The Methods state a minimum of 5 trials per
    stimulus and state for the population analysis only, and the single neuron code sets the same
    minimum but appears to check it on the number of neurons. Readings (a) no trial minimum beyond
    the stimulus occurring in both states, as the code behaves; (b) at least 5 trials of each
    stimulus in each state. If the total is not 481, the fractions 0.256 and 0.241 are compared, each
    within 10%.
- id: fig2s2-dpeg-discriminable-neurons
  statement: About a quarter of dPEG neurons respond significantly differently to the pure tone
    target and the catch, in passive (103 of 377) and in active trials (116 of 377).
  source: Results, Diverse effects of task engagement on single neurons, paragraph 2; Figure 2,
    figure supplement 2B and 2C (counts printed in the panels)
  quote: In both A1 and dPEG, responses to target and catch stimuli were significantly discriminable
    for a subset of single neurons (about 25% in both areas
  expected:
  - quantity: dPEG neurons with significant target vs. catch d-prime, passive (of 377)
    value: 103
    tolerance: 10.3
    unit: neurons
  - quantity: dPEG neurons with significant target vs. catch d-prime, active (of 377)
    value: 116
    tolerance: 11.6
    unit: neurons
  criterion: As for fig2bc-a1-discriminable-neurons, with its readings and its variant, on the dPEG
    neurons. If the total is not 377, the fractions 0.273 and 0.308 are compared, each within 10%.
- id: fig2d-a1-dprime-change
  statement: Task engagement significantly changes the target vs. catch d-prime of roughly 10% of A1
    neurons (40 of 481).
  source: Results, Diverse effects of task engagement on single neurons, paragraph 2; Figure 2D
  quote: Task engagement was associated with significant changes in catch vs. target d-prime for
    roughly 10% of neurons in both A1 (40/481 neurons, bootstrap test) and dPEG (33/377 neurons,
    bootstrap test)
  expected:
    quantity: A1 neurons with a significant change in d-prime (of 481)
    value: 40
    tolerance: 4
    unit: neurons
  criterion: d-prime and neurons as in fig2bc-a1-discriminable-neurons, with its readings, for the Inf
    dB target against the catch (Figure 2D legend and fig2b-e_and_S2.py). The change is active minus
    passive d-prime. Significant when outside the central 95% of 100 values obtained with active and
    passive labels shuffled across trials (Methods, Statistical tests). Variant, the code, with hit
    and correct reject trials only and equal draws with replacement before shuffling. If the total is
    not 481, the fraction 0.083 is compared, within 10%.
- id: fig2e-dpeg-dprime-change
  statement: Task engagement significantly changes the target vs. catch d-prime of roughly 10% of dPEG
    neurons (33 of 377).
  source: Results, Diverse effects of task engagement on single neurons, paragraph 2; Figure 2E
  quote: Task engagement was associated with significant changes in catch vs. target d-prime for
    roughly 10% of neurons in both A1 (40/481 neurons, bootstrap test) and dPEG (33/377 neurons,
    bootstrap test)
  expected:
    quantity: dPEG neurons with a significant change in d-prime (of 377)
    value: 33
    tolerance: 3.3
    unit: neurons
  criterion: As for fig2d-a1-dprime-change, on the dPEG neurons. If the total is not 377, the
    fraction 0.0875 is compared, within 10%.
- id: fig2de-bidirectional
  statement: The significant changes of single neuron d-prime with task engagement go both ways, with
    some neurons increasing and others decreasing their discriminability.
  source: Results, Diverse effects of task engagement on single neurons, paragraph 2; Figure 2D and 2E
  quote: This included neurons that both increased their discriminability and decreased their
    discriminability ... many neurons showed no significant change, and of those that did, the effects
    were bidirectional
  depends_on:
  - fig2d-a1-dprime-change
  - fig2e-dpeg-dprime-change
  criterion: Among the neurons with a significant change (the two claims this one uses), the numbers
    with higher and with lower d-prime in the active state. The paper gives neither count nor test.
    Reproduced when both directions occur in A1 and in dPEG, partially when in one area only. The
    counts are reported.
- id: fig3bc-a1-general-enhancement
  statement: In A1, task engagement increases population d-prime for all three stimulus categories,
    task-relevant (target vs. catch) and irrelevant (target vs. target, distractor vs. distractor).
  source: Results, Population coding of task-relevant features, paragraph 1; Figure 3B and 3C
  quote: In both A1 and dPEG, population d-prime for catch versus target stimuli consistently
    increased during task engagement. In A1, the increase in d-prime was consistent across all task
    categories
  criterion: Method D (header), with pupil correction (D8), on the A1 sessions. The paper gives no
    test of the increase itself. Readings (a) the mean change (D7) over sessions is above 0 by more
    than its standard error, as Figure 3C displays it; (b) active d-prime exceeds passive d-prime
    across sessions by the paper's test for pairwise comparisons, a Wilcoxon signed-rank test at p
    < 0.05, on session means. Reproduced when this holds for all three categories, partially when for
    target vs. catch and one other.
- id: fig3c-a1-not-selective
  statement: In A1 the task-related gain in target vs. catch discrimination does not differ from the
    gain in target vs. target discrimination, nor from that in distractor vs. distractor discrimination.
  source: Results, Population coding of task-relevant features, paragraph 1; Figure 3C (both
    comparisons marked n.s.)
  quote: there was no difference between target vs. target and target vs. catch discrimination accuracy
  criterion: A claim of absence, judged on the paper's test. Method D (header) with pupil correction
    (D8) and reading (a) of D3, on the A1 sessions; Wilcoxon signed-rank tests across sessions (D7)
    of T vs. C against T vs. T and against D vs. D. Reproduced when neither has p < 0.05, partially
    when only the first, the one the text states, is not significant. The size of both differences is
    reported.
- id: fig3c-a1-distractor-smaller-than-target
  statement: In A1 the task-related gain is smaller for distractor vs. distractor than for target vs.
    target discrimination (p = 0.048).
  source: Figure 3C and its legend (the direction is read from the panel)
  quote: Δd-prime is the difference between active and passive d-prime, normalized by their sum (D vs. D
    / T vs. T p=0.048, Wilcoxon signed-rank test)
  statistics:
  - test: Wilcoxon signed-rank test
    p: 0.048
    n: 18 A1 sessions from 3 animals
  criterion: Method D (header) with pupil correction (D8), on the A1 sessions. Reproduced when the mean
    change is smaller for D vs. D than for T vs. T with p < 0.05 by the Wilcoxon signed-rank test
    across sessions (D7), under the readings of D3.
- id: fig3e-dpeg-target-catch-enhanced
  statement: In dPEG, task engagement increases population d-prime for target vs. catch stimuli.
  source: Results, Population coding of task-relevant features, paragraph 1; Figure 3E and 3F
  quote: In both A1 and dPEG, population d-prime for catch versus target stimuli consistently increased
    during task engagement
  criterion: As for fig3bc-a1-general-enhancement, with its readings (a) and (b), on the dPEG sessions
    and the target vs. catch category alone. Results for the other two categories are reported.
- id: fig3f-dpeg-selective-enhancement
  statement: In dPEG the task-related gain is larger for target vs. catch discrimination than for
    distractor vs. distractor (p = 0.003) and target vs. target discrimination (p = 0.005), so the
    enhancement is selective for the task-relevant category.
  source: Results, Population coding of task-relevant features, paragraph 1; Figure 3F and its legend
  quote: in dPEG the improvement of task-relevant catch vs. target discrimination was significantly
    larger than in any other category
  statistics:
  - about: target vs. catch against distractor vs. distractor
    test: Wilcoxon signed-rank test
    p: 0.003
    n: 12 dPEG sessions from 4 animals
  - about: target vs. catch against target vs. target
    test: Wilcoxon signed-rank test
    p: 0.005
    n: 12 dPEG sessions from 4 animals
  criterion: Method D (header) with pupil correction (D8), on the dPEG sessions. Reproduced when the
    mean change is larger for T vs. C than for each other category, both with p < 0.05 by the
    Wilcoxon signed-rank test across sessions (D7), under the readings of D3. Partially reproduced when
    only one of the two comparisons holds.
- id: fig3s2-dpeg-selective-without-pupil-correction
  statement: The selective enhancement of target vs. catch discrimination in dPEG remains when
    pupil-indexed arousal is not removed first (p = 0.013 against distractor pairs, p = 0.017 against
    target pairs).
  source: Results, Population coding of task-relevant features, paragraph 2; Figure 3, figure
    supplement 2C and 2D
  quote: Performing the same decoding analysis without first controlling for pupil size did not affect
    the selective enhancement that we observed in dPEG
  statistics:
  - about: target vs. catch against distractor vs. distractor
    test: Wilcoxon signed-rank test
    p: 0.013
    n: 12 dPEG sessions from 4 animals
  - about: target vs. catch against target vs. target
    test: Wilcoxon signed-rank test
    p: 0.017
    n: 12 dPEG sessions from 4 animals
  criterion: As for fig3f-dpeg-selective-enhancement, without pupil correction (D8 left out).
- id: fig3s2-a1-not-selective-without-pupil-correction
  statement: Without the pupil correction, the task-related gain in A1 does not differ between any two
    of the three stimulus categories.
  source: Figure 3, figure supplement 2B and its legend
  quote: Δd-prime is the difference between active and passive d-prime, normalized by their sum (no
    significant difference, Wilcoxon signed-rank test)
  criterion: A claim of absence, judged on the paper's test. Method D (header) without pupil
    correction and with reading (a) of D3, on the A1 sessions; the three Wilcoxon signed-rank tests
    across sessions between categories (D7). Reproduced when none has p < 0.05, not reproduced when
    any does. The size of each difference is reported.
- id: fig3s2-larger-gain-without-pupil-correction
  statement: The task-related change in d-prime is larger overall, in A1 and in dPEG, when
    pupil-indexed arousal is not removed.
  source: Results, Population coding of task-relevant features, paragraph 2; Figure 3, figure
    supplement 2 compared with Figure 3
  quote: However, Δ d-prime, in both A1 and dPEG, was higher overall
  depends_on:
  - fig3bc-a1-general-enhancement
  - fig3f-dpeg-selective-enhancement
  criterion: Method D (header) with and without pupil correction. The paper gives no test and does not
    define "overall". Readings (a) the mean change (D7) over sessions is larger without correction in
    each of the three categories; (b) the mean over the three categories is larger. Judged in each
    area; reproduced when it holds in both, partially when in one.
- id: fig3s1a-pupil-larger-active
  statement: Pupil size is larger on active than on passive trials (p = 1.48e-6, 39 sessions).
  source: Figure 3, figure supplement 1A and its legend
  quote: Pupil size was significantly larger on active trials than on passive trials (p=1.48e-6,
    Wilcoxon signed rank test)
  statistics:
  - test: Wilcoxon signed-rank test
    p: 1.48e-06
    n: 39 sessions from 4 animals
  criterion: Pupil size divided by its maximum in the session, averaged over the trials of each
    session and state, then a Wilcoxon signed-rank test across sessions (legend). Reproduced when the
    active mean is larger with p < 0.05. The part of the trial averaged is not in the text. Readings (a)
    the first 0.2 s of the trial, as in fig3/S1.py; (b) the first 4 s, the span of the script's
    histogram. Active trials are all outcomes (hit, miss, correct reject, false alarm), as the legend
    says "active". The script's list lacks a comma between false alarm and hit, so it may select
    correct reject and miss trials only; that is shown as a variant.
- id: fig3s1b-baseline-pupil-outcome
  statement: Pre-trial pupil size on hit trials is larger than on miss trials (p = 8.81e-5) and smaller
    than on false alarm trials (p = 2.83e-5), and does not differ from correct reject trials (p =
    0.36), an inverted-U relation between pupil and performance.
  source: Results, Population coding of task-relevant features, paragraph 3; Figure 3, figure
    supplement 1B and its legend (directions are read from the panel)
  quote: Notably, pre-trial pupil size was significantly different between correct (hit and correct
    reject), hit, and miss trials ... recapitulating the finding of an inverted-U relationship to
    performance in rodents
  statistics:
  - about: hit against correct reject
    test: Wilcoxon signed-rank test
    p: 0.36
    n: 39 sessions from 4 animals
  - about: hit against miss
    test: Wilcoxon signed-rank test
    p: 8.81e-05
    n: 39 sessions from 4 animals
  - about: hit against false alarm
    test: Wilcoxon signed-rank test
    p: 2.83e-05
    n: 39 sessions from 4 animals
  criterion: Pupil size divided by its maximum in the session, averaged over the first 0.2 s of the
    trial (fig3/S1.py; the text says only "pre-trial") and over the trials of each outcome in each
    session, then Wilcoxon signed-rank tests across sessions that have both outcomes. Reproduced when
    miss < hit < false alarm in the mean, both with p < 0.05, and hit against correct reject has p of
    0.05 or more. Partially reproduced when one of the two significant differences holds, or both hold
    and hit also differs from correct reject.
- id: fig3s1c-evoked-pupil-outcome
  statement: The largest pupil dilation during a trial, from its pre-trial level, is greater on hit than
    on miss (p = 3.01e-5) and false alarm trials (p = 1.62e-5), and does not differ between hit and
    correct reject trials (p = 0.29).
  source: Results, Population coding of task-relevant features, paragraph 3; Figure 3, figure
    supplement 1C and its legend (directions are read from the panel)
  quote: Across animals, task stimuli evoked robust pupil dilation that varied with the trial outcome
  statistics:
  - about: hit against correct reject
    test: Wilcoxon signed-rank test
    p: 0.29
    n: 39 sessions from 4 animals
  - about: hit against miss
    test: Wilcoxon signed-rank test
    p: 3.01e-05
    n: 39 sessions from 4 animals
  - about: hit against false alarm
    test: Wilcoxon signed-rank test
    p: 1.62e-05
    n: 39 sessions from 4 animals
  criterion: As for fig3s1b-baseline-pupil-outcome, for the maximum over the first 4 s of the
    session's mean trace for each outcome, after subtracting its value in the first 0.1 s of the trial
    (fig3/S1.py, which averages trials before taking the maximum). Reproduced when hit exceeds miss
    and false alarm, both with p < 0.05, and hit against correct reject has p of 0.05 or more.
    Partially reproduced when one of the two significant differences holds, or both hold and hit also
    differs from correct reject. The legend can also be read as the maximum of each trial, then
    averaged; this is a variant.
- id: fig4-dpeg-behavior-correlation
  statement: In dPEG the task-related change in target vs. catch decoding correlates positively with
    behavioral d-prime for the same target in the same session (p = 0.002, 44 target-catch pairs).
  source: Results, Behavioral performance is correlated with neural coding changes, paragraph 1; Figure
    4A and 4B
  quote: For each tone-in-noise target stimulus, we compared the task-related change in neural d-prime
    to behavioral d-prime in the same experiment. We found a significant correlation for populations
    in dPEG, but not in A1
  statistics:
  - test: bootstrap test of Pearson correlation
    p: 0.002
    n: 44 target vs. catch combinations, 12 dPEG sessions, 4 animals
  criterion: Method D (header) for target vs. catch pairs, with the change taken as active minus passive
    d-prime, not normalized (Figure 4 legend and fig4a-b.py), averaged over catches when a session has
    more than one. Behavioral d-prime is per session and target (Methods, Analysis of behavioral
    performance). Each target of each session is one sample. Pearson r is tested against 1000 null
    values, each from resampling the neural and the behavioral values independently with replacement
    (fig4a-b.py). Reproduced when r is positive and above the 97.5th percentile of the null (Methods,
    Statistical tests). The paper does not say whether pupil correction is applied here. The code
    applies none, which is the main result; with D8 is a variant. Trials entering behavioral d-prime
    and rates of 0 or 1 are not described, and values deposited by the authors are used first; if they
    must be recomputed, the readings are those of fig1b-psychometric-dependence. The one-sided p,
    the share of null values above r, is reported, as the code computes it.
- id: fig4-a1-no-behavior-correlation
  statement: In A1 the task-related change in target vs. catch decoding does not correlate significantly
    with behavioral d-prime (p = 0.082, 60 target-catch pairs).
  source: Results, Behavioral performance is correlated with neural coding changes, paragraph 1; Figure
    4A and 4B
  quote: We found a significant correlation for populations in dPEG, but not in A1
  statistics:
  - test: bootstrap test of Pearson correlation
    p: 0.082
    n: 60 target vs. catch combinations, 18 A1 sessions, 3 animals
  criterion: A claim of absence, judged on the paper's test, as in fig4-dpeg-behavior-correlation
    without pupil correction and with reading (a) of D3, on the A1 sessions. Reproduced when r does not
    exceed the 97.5th percentile of the null, not reproduced when it does. r is reported.
- id: fig4s1-choice-above-chance
  statement: Choice (hit or miss) can be decoded from population activity well above chance on single
    trials in both A1 and dPEG, from the start of the trial onward.
  source: Results, Behavioral performance is correlated with neural coding changes, paragraph 2; Figure
    4, figure supplement 1
  quote: We found that in both brain regions choice could be decoded well above chance level ... Choice
    information was present throughout the entire trial
  criterion: For each target, hit against miss trials, decoded in the dDR plane with leave-one-out
    cross-validation; choice probability is the share of trials labeled correctly (Methods, Choice
    probability analysis). From cache_popChoiceDecoding.py, responses at 10 Hz without pupil
    correction, in five windows of 0.1 s from 0 to 0.5 s of the trial (early, first distractor) and
    of the target epoch (late); at least 5 hits and 5 misses; both dDR axes from equal numbers of
    hits and misses; the discrimination axis and the two class means refitted without the left-out
    trial, which takes the label of the nearer mean. Values are averaged over targets in each session.
    The paper names no test against the chance level of 0.5. Readings (a) the mean over sessions
    exceeds 0.5 by more than its standard error in every window; (b) the session values, averaged over
    windows, exceed 0.5 by a Wilcoxon signed-rank test at p < 0.05, the paper's test for comparisons
    across sessions. Reproduced when it holds in both areas, partially when in one. As unequal numbers of
    hits and misses can raise this measure above 0.5, the result with trial labels shuffled, an option
    of the script, is shown beside it.
- id: fig4s1-choice-early-late-same
  statement: Choice information does not increase during the target. Mean choice probability during the
    first distractor does not differ from that during the target before licking is allowed, in A1 and
    in dPEG.
  source: Results, Behavioral performance is correlated with neural coding changes, paragraph 2; Figure
    4, figure supplement 1B and 1D
  quote: There was no significant difference between early and late choice probability (p>0.05, Wilcoxon
    signed-rank test)
  statistics:
  - about: early against late, the same bound marked for A1 and for dPEG
    test: Wilcoxon signed-rank test
    p: 0.05
    p_relation: ">"
  criterion: A claim of absence, judged on the paper's test. Choice probability as in
    fig4s1-choice-above-chance, averaged in each session over targets and over the windows before the
    lick window opens, which are 0 to 0.1 s and 0.1 to 0.2 s of the epoch (fig4/S1.py), for the first
    distractor and for the target. Wilcoxon signed-rank test across sessions in each area. Reproduced
    when neither area has p < 0.05, partially when one does. The mean difference is reported. The
    script tests all target SNRs together, though it plots -5, 0 and Inf dB only.
- id: fig5s1a-loading-similarity
  statement: The similarity of neurons' loadings on the main covariability axis is lower during task
    engagement than during passive listening, in A1 (p = 6.8e-5) and in dPEG (p = 6.9e-5).
  source: Results, Changes in evoked response gain, paragraph 1; Figure 5, figure supplement 1A
  quote: 'Loading similarity was significantly larger during passive conditions for both brain regions
    (A1: p=6.8e-5, n=18 sessions/3 animals; dPEG: p=6.9e-5, n=12 sessions/4 animals; Wilcoxon
    signed-rank test)'
  statistics:
  - about: passive against active, A1
    test: Wilcoxon signed-rank test
    p: 6.8e-05
    n: 18 sessions from 3 animals
  - about: passive against active, dPEG
    test: Wilcoxon signed-rank test
    p: 6.9e-05
    n: 12 sessions from 4 animals
  criterion: Method F (header) on the catch responses. Reproduced when the mean is larger in the passive
    state with p < 0.05 by a Wilcoxon signed-rank test across session means, in both areas; partially
    when in one. The code's choice of samples and stimuli (F1, F2) is a variant.
- id: fig5s1bc-dimensionality-shared-variance-unchanged
  statement: Task engagement changes neither the dimensionality of shared variability nor the percent
    shared variance, in A1 or in dPEG.
  source: Figure 5, figure supplement 1B and 1C and their legend
  quote: No significant change in dimensionality was observed in either brain region ... No significant
    change in % shared variance was observed in either brain region
  criterion: A claim of absence, judged on the paper's test. Method F (header) on the catch responses.
    Dimensionality is the number of factors that maximizes log-likelihood (Methods and legend).
    Wilcoxon signed-rank tests of passive against active across session means, for each metric and
    area. Reproduced when none of the four has p < 0.05, not reproduced when any does. The size of each
    change is reported. Variants are the code's samples and stimuli (F1, F2) and its dimensionality,
    the number of dimensions that explains 95% of the shared variance.
- id: fig5b-a1-alignment-increases
  statement: In A1 the main covariability axis becomes more aligned with the sound discrimination axis
    during task engagement (p < 0.001).
  source: Results, Changes in evoked response gain, paragraph 1; Figure 5B
  quote: Surprisingly, in A1, task engagement caused covariability to become more aligned with the sound
    discrimination axis
  statistics:
  - test: Wilcoxon signed-rank test
    p: 0.001
    p_relation: "<"
  criterion: For each target, the absolute cosine similarity between the first factor of the catch
    responses (method F, header) and the target vs. catch discrimination axis, in each state (Methods,
    Alignment of population covariability axes), averaged over targets in each session. Reproduced when
    the active mean is larger with p < 0.05 by a Wilcoxon signed-rank test across sessions. The
    discrimination axis is open. Readings (a) the optimal linear axis of D5 taken back to neuron space,
    which the Methods call the discrimination axis; (b) the difference of the mean responses, which
    fig5b.py uses and the Methods call the sound discrimination or signal axis. In both, each state
    has its own axis. Variants from the code are the active state's axis used for both states, and
    target-catch pairs as samples (F1).
- id: fig5b-dpeg-alignment-unchanged
  statement: In dPEG the alignment of the main covariability axis with the sound discrimination axis is
    low in both states and does not change with task engagement.
  source: Results, Changes in evoked response gain, paragraph 1; Figure 5B and its legend
  quote: in dPEG alignment was low in both the passive and engaged states
  criterion: A claim of absence, judged on the paper's test. As for fig5b-a1-alignment-increases, on the
    dPEG sessions. Reproduced when the Wilcoxon signed-rank test across sessions has p of 0.05 or more,
    judged on reading (a) of the discrimination axis, with reading (b) and the code's variants shown.
    The paper sets no bound for "low". The mean alignment in each state is reported beside the A1
    values and does not decide the outcome.
- id: fig5cd-dpeg-gain-sufficient
  statement: In dPEG, a simulation in which only the mean evoked responses change between states, with
    variance and covariability fixed, is enough to produce the selective enhancement of target vs.
    catch discrimination.
  source: Results, Changes in evoked response gain, paragraph 2; Figure 5C and 5D
  quote: A simulation in which population covariability was fixed and only the evoked response gain
    changed between passive and active conditions (gain only) was sufficient to produce task-relevant
    selectivity in non-primary auditory cortex
  criterion: Simulations S (header) on the pupil-corrected data. Selectivity is the session's mean
    change (D7) for T vs. C minus that for T vs. T (Figure 5C legend). Reproduced when, over the dPEG
    sessions with both categories, (1) the gain only model's mean selectivity is above 0 by more than
    its standard error, as Figure 5C displays it, and (2) its correlation with actual selectivity does
    not differ from that of the shared variance model by S2. Partially reproduced when only (1) holds.
    Variants as in S1 and S2.
- id: fig5d-only-null-model-worse
  statement: In both A1 and dPEG, the model with no task-dependent change predicts selectivity across
    sessions significantly worse than the shared variance model, while the gain only and independent
    variance models do not.
  source: Figure 5D and its legend
  inferred: Read from the significance marks in Figure 5D (a star for null against shared variance in
    both areas, n.s. for the other two). No sentence states the result for both areas and all models.
  criterion: Selectivity as in fig5cd-dpeg-gain-sufficient, in each area, with the comparison S2
    (header). Reproduced when, in both areas, the null model differs from the shared variance model and
    the other two do not. Partially reproduced when this holds in one area.
- id: fig5s2-a1-covariability-improves-prediction
  statement: In A1, predictions of the overall change in d-prime improve at each step as gain,
    independent variance and shared covariability are added to the simulation, so changes in
    covariability help explain the general change in sound coding.
  source: Results, Changes in evoked response gain, paragraph 3; Figure 5, figure supplement 2B
  quote: we observed monotonic improvement in the model’s ability to predict overall Δd-prime in A1,
    confirming that the shared variability model captured real aspects of shared population covariability
  criterion: Simulations S (header) on the pupil-corrected data, A1 sessions. Samples are each session's
    mean change (D7) for T vs. T and for T vs. C, two values per session, as in
    fig5c-d_and_S2.py and in the points of panel C. Reproduced when Pearson r between predicted and
    actual values rises from null to gain only to independent variance to shared variance, and each of
    the first three models differs from the shared variance model by S2 (all are starred for A1 in
    panel B). Partially reproduced when r rises at each step but the independent variance model does
    not differ from the shared variance model.
- id: fig5s2-dpeg-covariability-no-improvement
  statement: In dPEG, adding gain and independent variance improves the prediction of the overall change
    in d-prime, and adding shared covariability does not improve it further.
  source: Figure 5, figure supplement 2B and its legend
  quote: In dPEG, including gain and independent variance both improve predictions but there is no
    significant improvement when including shared population covariability
  criterion: As for fig5s2-a1-covariability-improves-prediction, on the dPEG sessions. Reproduced when r
    rises from null to gain only to independent variance, the null and gain only models differ from the
    shared variance model by S2, and the independent variance model does not. Partially reproduced when
    the independent variance model does not differ from the shared variance model but one of the other
    conditions fails.
- id: fig5s2a-a1-mean-gain-without-covariability
  statement: In A1, task-related changes in covariability have no impact on the mean size of the general
    improvement in sound coding.
  source: Discussion, Implications for the role of correlated activity, paragraph 2; Figure 5, figure
    supplement 2A
  quote: the changes in covariance had no impact on emergent behavioral selectivity in dPEG or on the mean
    generalized improvement in sound coding in A1
  criterion: The paper gives no test. Simulations S (header) as in
    fig5s2-a1-covariability-improves-prediction; the mean predicted change over A1 samples with
    covariability fixed (independent variance model) and with it changing (shared variance model).
    Readings (a) the two means lie within one standard error of each other, as the shading of panel A
    displays; (b) the session means of the two models do not differ by a Wilcoxon signed-rank test at
    p < 0.05, the paper's test for pairwise comparisons. The gain only model against the shared variance
    model is shown as well.
- id: choice-gain-sufficient
  statement: In simulations for A1 and dPEG, gain modulation alone reproduces the choice information found
    in the recorded activity.
  source: Results, Changes in evoked response gain, paragraph 4 (no figure)
  quote: we found that gain modulation alone was sufficient to recapitulate the choice information present
    in the raw data for this task
  depends_on:
  - fig4s1-choice-above-chance
  criterion: The paper shows no figure, number or test for this, and its repository lacks the function
    that loads the choice simulations. By "the same simulation approach" (same paragraph), the models of
    S (header) are applied to hit and miss trials in place of active and passive, with factor analysis
    fitted to each target and outcome, and choice probability measured as in fig4s1-choice-above-chance.
    From the comments of cache_popChoiceDecoding.py, the gain only model gives each outcome its own mean
    response and fixes the covariance. It does not say to which outcome. Hit is used, the outcome whose
    mean the script's null model takes. The windows are open; those before the lick window
    (fig4s1-choice-early-late-same) are used, as the paper excludes later ones for motor confounds. What
    counts as recapitulating is open. Readings (a) choice probability of the gain only model does not
    differ from that of the recorded data across sessions by a Wilcoxon signed-rank test at p < 0.05;
    (b) as in S2, the gain only model's correlation with the recorded values across sessions does not
    differ from that of the shared variance model. Judged in each area; reproduced when it holds in
    both, partially when in one.
EOF
python tools/claims_check.py claims/heller-2024.yaml paper/10.7554-elife.89936.txt; grep -n -i "rather\|—" claims/heller-2024.yaml; git status --short | head; python - <<'E'
import yaml;c=yaml.safe_load(open('claims/heller-2024.yaml'))['claims']
for k in('quote','inferred','statistics','criterion','expected'):print(k,sum(k in x for x in c))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/heller-2024.yaml`. The quote checker passes with 0 problems, and nothing was committed.

**Text read**
- I read the eLife version of record from PubMed Central (PMC11341091): main text, Methods, and the legends of all figures and figure supplements, which are the whole supplement. No PDF was supplied.
- I viewed the images of Figures 1 to 5 and six supplements on eLife's public server, for counts, directions and significance marks only.
- I read the paper's code at commit `1e9dea8` and the authors' dDR package, which the paper doesn't pin to a version.
- I read the dataset's title and description only, and opened no data.

**Claims**

| | Number |
|---|---|
| Claims | 31 |
| With a quote | 30 |
| Marked `inferred` (read from the marks in Figure 5D) | 1 |
| With statistics | 11 (18 p-values) |
| With expected values | 4 |
| With a criterion | 31 |

**Details the paper leaves open, with the readings named**
- **Scaling before decoding:** the Methods say z-scored but not over which trials, and the code does not z-score. The readings are z-scored over both states together, or not scaled.
- **Trial minimum for single neurons:** none, or 5 trials per stimulus and state.
- **Decoding gain (A1, and dPEG target vs. catch), with no test given:** mean above its standard error, or a signed-rank test.
- **"Higher overall" without pupil correction:** larger in every category, or in their mean.
- **Pupil window, active against passive:** first 0.2 s, or first 4 s.
- **Behavioral d-prime at response rates of 0 or 1:** use deposited values first. Otherwise drop those sessions, or shift the rates by half a trial.
- **Choice against chance, with no test given:** above 0.5 by more than the standard error in every window, or a signed-rank test.
- **Discrimination axis in Figure 5B:** optimal linear axis, or difference of the means.
- **Covariability and the mean gain in A1:** means within one standard error, or a signed-rank test.
- **Gain alone reproducing choice information:** no difference in choice probability, or a model comparison as in Figure 5.

**Where the text and code disagree**

The Methods give the main result and the code's choice is a variant, except where noted.
- **Trials decoded:** the Results say correct trials only, but the code also includes misses. The main result includes misses.
- **Figure 5-S1, dPEG p-value:** p = 6.9e-5 is impossible with 12 session means (the exact minimum is 0.00049). It fits the code, which tests single stimuli.
- **Likely slips in the code, from reading it and not running it:**
  - Catch responses are left out of the pupil correction.
  - A missing comma affects the selection of active trials for pupil size.
  - The first factor is rescaled before the simulations.
  - The active state's axis is used for both states in Figure 5B.

**Missing from the paper**
- The claim that gain alone explains choice information has no figure, number or test, and the repository lacks the function that loads those simulations.
- The correlations in Figure 4 and the values in Figure 5 are only plotted, so they have no expected values.
- The reaction-time histograms (Figure 1-S1) have no claim of their own, because the text cites them only in support of Figure 1B.

## End of run

34 turns, 5 minutes, $2.42 at API prices, result: success.
