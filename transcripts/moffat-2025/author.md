# moffat-2025 · author · run 50704280468

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper | head -50
```

```
<persisted-output>
Output too large (50.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e1839758-dec0-4f60-8c01-fdf28f1758e7/tool-results/b3pl43lkc.txt

Preview (first 2KB):
Mon Dec 21 01:04:23 UTC 2026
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
[... 19 more lines not kept]
```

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

**Agent calls Bash**

```bash
cat README.md | head -150; echo ----; cat docs/archives/osf.md; ls docs docs/archives
```

```
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

Agents, and people, try to reproduce the key findings of papers from the open
data in public archives, starting with the [DANDI Archive](https://dandiarchive.org), and register the result
here: the notebooks when it works, and the reason when it does not.

- **For the archive:** evidence of whether each dandiset is complete and
  accurate enough to support the findings of its paper.
- **For analysts:** working notebooks to build new analyses on.

Status: pilot. All eight pilot targets have been attempted and checked by an
independent agent.

**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.

## Reading the outcomes

An outcome says what one attempt could recover from the data in a dandiset,
[... 243 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/design.md | head -200
```

```
# Reproduction registry: design

Status: draft for discussion. "Reproduction registry" is a working name.

## Goal

Agents work through the dandisets on the DANDI Archive that have an associated
paper. For each one, an agent tries to reproduce the paper's key findings and
figures from the open data, writes the analysis as a notebook, and registers it
here. People can deposit too, but most deposits are expected to come from
agents.

This serves two purposes:

1. **Check the data.** A finding that can be reproduced shows the dandiset is
   complete and accurate enough to support it. A finding that cannot be
   reproduced, with the reason, tells the data owner and the archive what is
   missing.
2. **Give analysts a starting point.** Someone who wants to test a new
   hypothesis on a dandiset starts from notebooks that already load the data
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/moffat-2025.yaml; ls paper/; cat papers/datasets/moffat-2025.yaml; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/moffat-2025.yaml"
}
```

```
1	# Claims for Moffat & Cross (2025), "Individual abilities to estimate levels of movement synchrony
2	# predict action observation network activation", Imaging Neuroscience, doi:10.1162/imag.a.962,
3	# tested on OSF:wh2m3.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
5	# protocol pilot-20 (docs/protocol.md, Reader).
6	#
7	# Text read: the version of record as served by Europe PMC (PMC12556691, open access JATS,
8	# flattened), main text with Methods, figure legends and Table 1, and the supplement
9	# (IMAG.a.962_supp.pdf from PMC's open-data files: Supplementary Table 1, Supplementary Figures
10	# 1 to 6). The Table 1 bold and italic marks are lost in the text; "substantial" and "trend" are
11	# read from the HPD bounds and the table note. Figure 3A gives the per-condition slopes as bars
12	# only; no number for them is in the text.
13	#
14	# Code. The paper's Data and Code Availability names only OSF projects: the preregistration
15	# (osf.io/2jn73), the full original dataset of Moffat & Cross 2024a (osf.io/e7w4v) and the data
16	# analysed here (osf.io/wh2m3, the target). The stimulus pipeline adapts code from osf.io/6s73d
17	# (de Jonge-Hoekstra). No separate analysis repository is linked. The target's archive metadata
18	# lists a "Data and Code" folder (for example ROI_results_16s_TDDR.csv), so the analysis code
19	# appears to be part of the dataset; as a dataset file it was not read here. Where it settles a
20	# detail named below as open, the author reports which reading it uses, and runs every reading.
[... 507 more lines not kept]
```

**Agent**

Read the protocol and the claims file (16 claims, mostly brms Bayesian models). Next: the target list, example entry, and paper.

**Agent calls Bash**

```bash
ls paper/ targets/; python -c "
import json;d=json.load(open('targets/osf.json'));
t=[x for x in (d if isinstance(d,list) else d.get('targets',d)) if 'wh2m3' in json.dumps(x)];print(json.dumps(t,indent=1)[:20000])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
wc -c paper/*.txt; cat paper/10.1162-imag.a.962.txt | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; awk '/^## Methods|^## Materials|^## 2/,/^## Discussion|^## 4/' 10.1162-imag.a.962.txt | head -c 45000
```

```
## Methods

The data presented here were collected for a previous preregistered study ( Moffat & Cross, 2024a ). In the preregistration published prior to data collection ( https://osf.io/2jn73 ), we explicitly reserved the option to explore the difference between measured and perceived synchrony (i.e., estimation error) in conjunction with the cortical activation evoked by watching synchronous movements. That is the aim of the present study.

## Participants

The dataset includes 45 participants (aged 18–40 years) recruited from the Macquarie University student pool, all of whom provided written informed consent for being included in the study. The inclusion criteria were no history of head injury, no neurological or psychiatric diagnoses, and no current use of psycho-pharmaceutical medication (e.g., Ritalin or SSRIs). Additionally, participants who reported no alcohol consumption within the 12 h prior or tetrahydrocannabinol (THC) use/exposure within the 24 h prior to the experiment were included, in accordance with König et al.’s (2021) protocol. The final sample included 43 participants (mean age = 23.40 ± 5.53 years, 21 female, 21 male, 1 preferred not to say), as two participants’ experimental sessions were unexpectedly interrupted, and the participants were excluded.

Ethical approval for this protocol was obtained from the Macquarie University Human Research Ethics Committee (Ref: 520231287146898). All procedures were completed in accordance with this ethical approval. Participants received course credit or a cash honorarium (AUD $30).

## Stimuli

We generated 40 videos of 2 stick figures moving in synchrony from videos of people playing the mirror game for 2.5 min at a time (part of a previous experiment: Moffat et al., 2022 ). We chose stick figures on a black background instead of original videos to mitigate possible influences of gender, skin tone, and facial expressions on participants’ responses ( Macpherson et al., 2020 ). To generate the videos, we 
[... 220 more lines not kept]
```

**Agent**

Now reading the dataset's analysis code (Analysis.Rmd) and listing the CSVs.

**Agent calls Bash**

```bash
cd  python -c "import fsspec,pandas,numpy;print(fsspec.__version__,pandas.__version__)"; python - <<'EOF'
import fsspec,hashlib,io
fs=fsspec.filesystem("http")
url="https://osf.io/download/b2px9/?version=1"
with fs.open(url,block_size=2**20,size=34138) as f: b=f.read()
print(hashlib.sha256(b).hexdigest())
open('/tmp/claude/analysis.Rmd','wb').write(b) if False else None
print(b.decode())
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fsspec,pandas,numpy;print(fsspec.__version__,pandas.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'fsspec'
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'fsspec'
```

**Agent calls Bash**

```bash
cd  uv venv $TMPDIR/v -q && source $TMPDIR/v/bin/activate && uv pip install -q fsspec aiohttp requests pandas numpy scipy statsmodels 2>&1 | tail -2; python - <<'EOF'
import fsspec,hashlib
fs=fsspec.filesystem("http")
url="https://osf.io/download/b2px9/?version=1"
with fs.open(url,block_size=2**20,size=34138) as f: b=f.read()
print(hashlib.sha256(b).hexdigest())
print(b.decode())
EOF
```

```
<persisted-output>
Output too large (33.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e1839758-dec0-4f60-8c01-fdf28f1758e7/tool-results/bi3uip7io.txt

Preview (first 2KB):
81d655dc5cbf919c8530463bf493c67356ba90b78836827951f1ef3ef8907a64
---
title: "Estimation of Movement Synchrony and Action Observation Network Activation "
author: "Ryssa Moffat"
date: "Last update: `r format(Sys.time(), '%d %B, %Y')`"
output:
  html_document:
    toc: yes
    toc_depth: 5
    toc_float:
      collapsed: yes
      smooth_scroll: yes
    theme: spacelab
fontsize: 16pt
---

[... 52 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e1839758-dec0-4f60-8c01-fdf28f1758e7/tool-results/bi3uip7io.txt"
}
```

````
1	81d655dc5cbf919c8530463bf493c67356ba90b78836827951f1ef3ef8907a64
2	---
3	title: "Estimation of Movement Synchrony and Action Observation Network Activation "
4	author: "Ryssa Moffat"
5	date: "Last update: `r format(Sys.time(), '%d %B, %Y')`"
6	output:
7	  html_document:
8	    toc: yes
9	    toc_depth: 5
10	    toc_float:
11	      collapsed: yes
12	      smooth_scroll: yes
13	    theme: spacelab
14	fontsize: 16pt
15	---
16	
17	```{r setup, include=FALSE}
18	knitr::opts_chunk$set(echo = TRUE)
19	options(scipen = 999)
20	```
[... 1059 more lines not kept]
````

**Agent calls Bash**

```bash
cd  date -u; source $TMPDIR/v/bin/activate; python - <<'EOF'
import fsspec,hashlib,io,json,pandas as pd
t=[x for x in json.load(open('targets/osf.json')) if x['id']=='wh2m3'][0]
fs=fsspec.filesystem("http")
for f in t['files']:
    if not f['path'].endswith('.csv'): continue
    with fs.open(f['download']+'?version=1',block_size=2**20,size=f['size']) as h: b=h.read()
    print('====',f['path'],hashlib.sha256(b).hexdigest()==f['sha256'])
    d=pd.read_csv(io.BytesIO(b))
    print(d.shape); print(d.head(4).to_string()); print(d.dtypes.to_dict())
EOF
```

```
Exit code 1
Mon Dec 21 01:05:13 UTC 2026
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
TypeError: string indices must be integers, not 'str'
```

**Agent calls Bash**

```bash
cd  source $TMPDIR/v/bin/activate; python -c "import json;d=json.load(open('targets/osf.json'));print(type(d), list(d)[:5] if isinstance(d,dict) else '')"
```

```
<class 'dict'> ['schema_version', 'archive', 'generated', 'source', 'note']
```

**Agent calls Bash**

```bash
cd  source $TMPDIR/v/bin/activate; python - <<'EOF'
import fsspec,hashlib,io,json,pandas as pd
d=json.load(open('targets/osf.json')); print(list(d))
t=[x for x in d['targets'] if x['id']=='wh2m3'][0]
fs=fsspec.filesystem("http")
for f in t['files']:
    if not f['path'].endswith('.csv'): continue
    with fs.open(f['download']+'?version=1',block_size=2**20,size=f['size']) as h: b=h.read()
    print('====',f['path'],hashlib.sha256(b).hexdigest()==f['sha256'])
    d=pd.read_csv(io.BytesIO(b))
    print(d.shape); print(d.head(4).to_string()); print(d.dtypes.to_dict())
    if d.shape[0]<60: print(d.to_string())
EOF
```

```
['schema_version', 'archive', 'generated', 'source', 'note', 'counts', 'targets']
==== Data and Code/accuracy_rates.csv True
(43, 5)
   Unnamed: 0       ID  overall_rate  performed_rate  unknown_rate
0           1  sub-101         0.375            0.75          0.00
1           2  sub-102         0.425            0.85          0.00
2           3  sub-103         0.475            0.90          0.05
3           4  sub-104         0.375            0.75          0.00
{'Unnamed: 0': dtype('int64'), 'ID': <StringDtype(storage='python', na_value=nan)>, 'overall_rate': dtype('float64'), 'performed_rate': dtype('float64'), 'unknown_rate': dtype('float64')}
    Unnamed: 0       ID  overall_rate  performed_rate  unknown_rate
0            1  sub-101         0.375            0.75          0.00
1            2  sub-102         0.425            0.85          0.00
2            3  sub-103         0.475            0.90          0.05
3            4  sub-104         0.375            0.75          0.00
4            5  sub-105         0.425            0.75          0.10
5            6  sub-106         0.500            1.00          0.00
6            7  sub-107         0.375            0.75          0.00
7            8  sub-108         0.425            0.85          0.00
8            9  sub-109         0.525            1.00          0.05
9           10  sub-110         0.500            0.95          0.05
[... 225 more lines not kept]
```

**Agent**

All CSVs match their sha256. Next I check trial counts, the trial-level Accuracy column against accuracy_rates.csv, and set up a Bayesian engine (numpyro, to mirror brms).

**Agent calls Bash**

```bash
cd  source $TMPDIR/v/bin/activate; mkdir -p $TMPDIR/d; python - <<'EOF'
import fsspec,io,json,pandas as pd,numpy as np, os
d=json.load(open('targets/osf.json'));t=[x for x in d['targets'] if x['id']=='wh2m3'][0]
fs=fsspec.filesystem("http")
D={}
for f in t['files']:
    if f['path'].endswith('.csv'):
        with fs.open(f['download']+'?version=1',block_size=2**20,size=f['size']) as h: D[f['path'].split('/')[-1]]=pd.read_csv(io.BytesIO(h.read()))
import pickle; pickle.dump(D,open(os.environ['TMPDIR']+'/d/D.pkl','wb'))
b=D['behavioural_data_long.csv']
print(b.groupby('ID').size().value_counts())
print(b.groupby(['ID','Performed']).size().unstack().describe())
print(b.Performed.value_counts(), b.Accuracy.value_counts())
print(b.describe().to_string())
print('videos',b.video.nunique(), set(b.video)-set(D['objective_measures.csv'].video_code))
a=b.groupby(['ID','Performed']).Accuracy.mean().unstack()
ar=D['accuracy_rates.csv'].set_index('ID')
print(pd.concat([a,ar],axis=1).head(10))
print('n trials per video', b.groupby('video').size().describe())
print(b.groupby('video').Performed.nunique().value_counts())
r=D['ROI_results_16s_TDDR.csv']; print(r.groupby(['Condition','Chroma']).size(), r.ID.nunique(), r.ROI.unique())
print(r.groupby(['ID','ROI','Condition','Chroma']).size().value_counts())
EOF
```

```
40    32
38     7
30     2
36     2
Name: count, dtype: int64
Performed  Performed    Unknown
count      43.000000  43.000000
mean       19.511628  19.511628
std         1.141680   1.141680
min        15.000000  15.000000
25%        19.500000  19.500000
50%        20.000000  20.000000
75%        20.000000  20.000000
max        20.000000  20.000000
Performed
Performed    839
Unknown      839
Name: count, dtype: int64 Accuracy
1    1516
0     162
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd  source $TMPDIR/v/bin/activate; uv pip install -q numpyro jax 2>&1|tail -2; python -c "import numpyro,jax;print(numpyro.__version__,jax.__version__)"; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; ls entries/fouke-2025; nproc; free -g
```

```
0.22.0 0.12.1
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_fouke_2025.ipynb
  title: Reproducing Fouke et al. (2025) from dandiset 001453
  runtime_minutes: 6
helpers:
- omr.py
related:
- id: dandi:001453/0.250518.1950
  relation: uses_data
[... 20 more lines not kept]
```

**Agent**

Now writing the helper module (data loading mirrors Analysis.Rmd; models mirror brms with numpyro).

**Agent calls Bash**

```bash
cd  date -u; source $TMPDIR/v/bin/activate; uv pip install -q patsy 2>&1|tail -1; sed -n 1,80p entries/fouke-2025/omr.py; python - <<'EOF'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:6]: print(c['cell_type'], c.get('metadata'), ''.join(c['source'])[:1500]); print('-----')
EOF
```

```
Mon Dec 21 01:07:11 UTC 2026
"""Loading and measures for the freely swimming optomotor data of dandiset 001453.

Fouke, He, Loring & Naumann (2025), Current Biology, doi:10.1016/j.cub.2025.04.027.

Each NWB file holds one fish: x and y position (pixels), heading (`f0_theta`, radians), its
change per frame (`f0_vtheta`; the file says radians/s, the data show radians per frame),
velocity estimates, and per frame the stimulus code and trial number (`stim_index`). Files are
streamed from the archive at the pinned version; nothing is written to disk.

Where the parameters come from:

- Trial processing follows the paper's analysis notebook, Fig1-S1.ipynb, in
  https://gitlab.oit.duke.edu/ean26/danionella_omr_neuralcircuits2025 at commit
  33a5c297ff4ab6ff49f6bdd96139e9fdd867025c (the Methods give none of these): Savitzky-Golay
  smoothing of positions (21 frames, order 2); rejection of trials whose absolute cumulative
  heading change exceeds 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or
  whose mean speed exceeds 100 mm/s; measures from 3 s to 35 s after the first tracked frame;
  10 pixels per mm (the code divides pixels per second by 10 to give mm/s); per fish the median
  over trials. The 3 s stationary phase and the 32 s of motion are in the Methods.
[... 162 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/moffat-2025/synchrony.py",
 "content": "\"\"\"Loading and models for OSF:wh2m3, the data of Moffat & Cross (2025), Imaging Neuroscience,\ndoi:10.1162/imag.a.962, \"Individual abilities to estimate levels of movement synchrony predict\naction observation network activation\".\n\nThe project's folder \"Data and Code\" holds five tables (trials, per-video kinematic measures,\nquestionnaire scores, recognition rates, and per-ROI fNIRS GLM estimates) and the authors'\nanalysis script Analysis.Rmd. Each file is streamed from OSF at the version the target list\ngives and checked against its SHA-256; nothing is written to disk.\n\nWhere the parameters come from:\n\n- Data preparation follows Analysis.Rmd (OSF:wh2m3, \"Data and Code/Analysis.Rmd\", version 1,\n  sha256 81d655dc...), which the paper's Data and Code Availability names as part of the data:\n  measured synchrony x 100 minus estimated synchrony is `sim_dif` (Methods, \"Estimation error\");\n  traits z-scored over the trial rows (`scale()` on behav3); the fNIRS table without the\n  mirroring condition, HbO-HbR per participant, ROI and condition, kept only where HbO and HbR\n  have opposite signs or one is 0 (`data.neg`), with the participant's mean estimation error\n  (`sim_dif_M`) and mean enjoyment per condition and the recognition rate per condition from\n  accuracy_rates.csv (`Accuracy_M`).\n- Model formulas and priors are those of Analysis.Rmd (models rec_m1, enj_m1, pred_m1, beh_m1,\n  dif_m1, dif_bcq). The paper says only \"weakly informed priors\" (Methods, \"Data analysis\"); the\n  script sets normal(50, 10) on the intercept, normal(0, 10) on the slopes and normal(0, 1) on\n  the random-intercept SD for the behavioural models, and normal(0, 7), normal(0, 2), normal(0,\n  1) and normal(0, 0.5) on intercept, slopes, SD and residual SD for the fNIRS models. The\n  claims file's prior readings (O1: brms default priors; normal(0, SD of the outcome) on the\n  slopes) are run as well (`PRIORS`).\n- The models are fit as brms fits them: Gaussian likelihood, random intercept per participant\n  (non-centred), population-level predictors centred with the intercept prior on the centred\n  intercept, treatment coding with the first level as reference (Performed; LIFG). brms's\n  defaults where a model sets no prior: flat slopes, student_t(3, 0, max(2.5, mad(y))) on SDs\n  and sigma, student_t(3, median(y), max(2.5, mad(y))) on the intercept (brms 2.20 `get_prior`).\n  The sampler is numpyro's NUTS in place of Stan's (a substitution, recorded as a deviation).\n- Estimates follow emmeans 1.8.8 on a brmsfit: predictions on the reference grid (covariates at\n  their means over the model's rows, factors at every level, equal weights when averaging),\n  posterior median, 95% HPD by the method of coda::HPDinterval (`hpd`).\n- Draws: 4 chains of 2000 after 1000 warm-up (Analysis.Rmd uses 4 x 8000 after 2000; fewer\n  draws is a standard choice that leaves the summaries within Monte Carlo error, shown by the\n  five-seed check in the notebook). target_accept_prob 0.95 (Stan's adapt_delta 0.99 in the\n  script; a sampler setting, standard choice).\n\"\"\"\n\nfrom __future__ import annotations\n\nimport hashlib\nimport io\nimport os\n\nos.environ.setdefault(\"XLA_FLAGS\", \"--xla_force_host_platform_device_count=4\")\n\nimport fsspec\nimport jax\nimport jax.numpy as jnp\nimport numpy as np\nimport numpyro\nimport numpyro.distributions as dist\nimport pandas as pd\nimport patsy\nfrom numpyro.infer import MCMC, NUTS\n\njax.config.update(\"jax_enable_x64\", True)\n\nOSF_ID = \"wh2m3\"\nPUBLISHED_VERSION = \"2025-08-06T06:48:58.707581\"\n\n# path: (download address, version, size, sha256), from targets/osf.json\nFILES = {\n    \"behavioural_data_long.csv\": (\"https://osf.io/download/ypu8f/\", 1, 146190,\n                                  \"82678496425fa2407ba004c162dda6c3b62ab3e344389f8593d1c395dc962d9b\"),\n    \"objective_measures.csv\": (\"https://osf.io/download/68346002ff42bc8943ab81ec/\", 1, 2241,\n                               \"3e642dd4d2d1978a17f6797f8c805a9ead7226122c91f402d8a3a1c6c8afeb91\"),\n    \"scores.csv\": (\"https://osf.io/download/683460046f8331e23ca4db59/\", 1, 2041,\n                   \"aa22bb39b90fbb1206d2ccc8692e764c87285c08920180f6e33fe05f2882e2e2\"),\n    \"accuracy_rates.csv\": (\"https://osf.io/download/68345ffde2e08f448185b221/\", 1, 1237,\n                           \"657cb87e952a634404c8edf841587083976c64ec05b504bc4347cfb6e1b261a2\"),\n    \"ROI_results_16s_TDDR.csv\": (\"https://osf.io/download/ja3yh/\", 1, 408347,\n                                 \"3cf05e80839428f7648977536e6c25f0d0b0baa878f1ba5c3182d2c966efd5a6\"),\n    \"Analysis.Rmd\": (\"https://osf.io/download/b2px9/\", 1, 34138,\n                     \"81d655dc5cbf919c8530463bf493c67356ba90b78836827951f1ef3ef8907a64\"),\n}\nFOLDER = \"Data and Code/\"\n\nROIS = [\"LIFG\", \"LMFG\", \"LPMC\", \"LMC\", \"LSTG\", \"LIPL\", \"RIFG\", \"RMFG\", \"RPMC\", \"RMC\", \"RSTG\", \"RIPL\"]\nCONDITIONS = [\"Performed\", \"Unknown\"]\nTRAITS = [\"extraversion\", \"selfEsteem\", \"bpq\", \"bcq\", \"iri\", \"cati\"]\nTRAIT_NAMES = {\"extraversion\": \"extraversion\", \"selfEsteem\": \"self-esteem\", \"bpq\": \"body perception\",\n               \"bcq\": \"body competence\", \"iri\": \"empathy\", \"cati\": \"autistic traits\"}\n\n\ndef read_bytes(name: str) -> bytes:\n    \"\"\"Stream one file at its pinned version and check its SHA-256.\"\"\"\n    url, version, size, sha = FILES[name]\n    fs = fsspec.filesystem(\"http\")\n    with fs.open(f\"{url}?version={version}\", block_size=2**20, size=size) as f:\n        data = f.read()\n    got = hashlib.sha256(data).hexdigest()\n    if got != sha:\n        raise ValueError(f\"{name}: sha256 {got} differs from the target list's {sha}\")\n    return data\n\n\ndef read_csv(name: str) -> pd.DataFrame:\n    return pd.read_csv(io.BytesIO(read_bytes(name)))\n\n\ndef load() -> dict:\n    \"\"\"The five tables, as read, keyed by file name.\"\"\"\n    return {n: read_csv(n) for n in FILES if n.endswith(\".csv\")}\n\n\ndef zscore(x):\n    \"\"\"R's scale(): (x - mean) / sd with n - 1.\"\"\"\n    x = np.asarray(x, float)\n    return (x - x.mean()) / x.std(ddof=1)\n\n\ndef behaviour(raw: dict) -> pd.DataFrame:\n    \"\"\"One row per dyad-video trial (Analysis.Rmd behav1 to behav4).\"\"\"\n    b = raw[\"behavioural_data_long.csv\"].rename(columns={\"Performed\": \"Condition\"})\n    b = b[[\"ID\", \"video\", \"Condition\", \"Similarity\", \"Enjoyment\", \"Accuracy\"]].copy()\n    b[\"ID\"] = b[\"ID\"].str[4:7]\n    obj = raw[\"objective_measures.csv\"].copy()\n    obj[\"M_similarity\"] = obj[\"M_similarity\"] * 100\n    b = b.merge(obj, left_on=\"video\", right_on=\"video_code\", how=\"outer\")\n    b[\"sim_dif\"] = b[\"M_similarity\"] - b[\"Similarity\"]\n    sc = raw[\"scores.csv\"].copy()\n    sc[\"ID\"] = sc[\"ID\"].astype(str)\n    b = b.merge(sc[[\"ID\", \"age\"] + TRAITS], on=\"ID\", how=\"outer\")\n    for t in TRAITS:\n        b[t + \"_z\"] = zscore(b[t])\n    acc = acc_long(raw)\n    b = b.merge(acc, on=[\"ID\", \"Condition\"], how=\"outer\")\n    # a reading of the claims file (recognition-none): the trial's own recognition column\n    b[\"Accuracy_trial\"] = b[\"Accuracy\"].astype(float)\n    b[\"said_performed\"] = np.where(b[\"Condition\"] == \"Performed\", b[\"Accuracy\"], 1 - b[\"Accuracy\"]).astype(float)\n    return b\n\n\ndef acc_long(raw: dict) -> pd.DataFrame:\n    a = raw[\"accuracy_rates.csv\"]\n    out = pd.concat([pd.DataFrame({\"ID\": a[\"ID\"].str[4:7], \"Condition\": c, \"Accuracy_M\": a[f\"{c.lower()}_rate\"]})\n                     for c in CONDITIONS])\n    return out\n\n\ndef brain(raw: dict, behav: pd.DataFrame) -> pd.DataFrame:\n    \"\"\"One row per participant, ROI and condition (Analysis.Rmd data1 to data.all), all rows;\n    `opposite` marks the rows Analysis.Rmd keeps (data.neg).\"\"\"\n    r = raw[\"ROI_results_16s_TDDR.csv\"]\n    r = r[r[\"Condition\"] != \"Mirroring\"].copy()\n    r[\"ROI\"] = r[\"ROI\"].str.replace(\"_\", \"\")\n    r[\"ID\"] = r[\"ID\"].astype(str)\n    w = r.pivot_table(index=[\"ROI\", \"Condition\", \"ID\"], columns=\"Chroma\", values=\"theta\").reset_index()\n    w = w.rename(columns={\"hbo\": \"HbO\", \"hbr\": \"HbR\"})\n    m = behav.groupby([\"ID\", \"Condition\"]).agg(sim_dif_M=(\"sim_dif\", \"mean\"),\n                                                Enjoyment_M=(\"Enjoyment\", \"mean\"),\n                                                said_performed_M=(\"said_performed\", \"mean\"),\n                                                Accuracy_trial_M=(\"Accuracy_trial\", \"mean\")).reset_index()\n    w = w.merge(m, on=[\"ID\", \"Condition\"], how=\"outer\").merge(acc_long(raw), on=[\"ID\", \"Condition\"], how=\"right\")\n    pooled = behav.groupby(\"ID\").sim_dif.mean().rename(\"sim_dif_P\")\n    w = w.merge(pooled, on=\"ID\", how=\"left\")\n    # recognition as the share of correct responses per condition (claims file reading a)\n    w[\"correct_rate\"] = np.where(w[\"Condition\"] == \"Performed\", w[\"Accuracy_M\"], 1 - w[\"Accuracy_M\"])\n    w[\"dif\"] = w[\"HbO\"] - w[\"HbR\"]\n    w[\"opposite\"] = ((w.HbO >= 0) & (w.HbR <= 0)) | ((w.HbO <= 0) & (w.HbR >= 0))\n    w[\"ROI\"] = pd.Categorical(w[\"ROI\"], ROIS)\n    return w.sort_values([\"ID\", \"Condition\", \"ROI\"]).reset_index(drop=True)\n\n\n# ---------------------------------------------------------------- priors\n\ndef r_mad(y):\n    \"\"\"R's mad(): 1.4826 x median absolute deviation.\"\"\"\n    y = np.asarray(y, float)\n    return 1.4826 * np.median(np.abs(y - np.median(y)))\n\n\ndef brms_default(y) -> dict:\n    \"\"\"brms 2.20 defaults for a Gaussian model with one random intercept.\"\"\"\n    s = round(max(2.5, r_mad(y)), 1)\n    return {\"Intercept\": (\"student_t\", 3, round(float(np.median(y)), 1), s), \"b\": (\"flat\",),\n            \"sd\": (\"half_student_t\", 3, s), \"sigma\": (\"half_student_t\", 3, s)}\n\n\ndef priors(kind: str, y, model: str) -> dict:\n    \"\"\"kind: 'code' (Analysis.Rmd), 'default' (brms defaults), 'sd_y' (normal(0, SD of y) on\n    slopes, otherwise brms defaults); model: 'behaviour' or 'brain'.\"\"\"\n    d = brms_default(y)\n    if kind == \"default\":\n        return d\n    if kind == \"sd_y\":\n        d[\"b\"] = (\"normal\", 0.0, float(np.std(y, ddof=1)))\n        return d\n    if model == \"behaviour\":\n        d.update({\"Intercept\": (\"normal\", 50.0, 10.0), \"b\": (\"normal\", 0.0, 10.0), \"sd\": (\"half_normal\", 1.0)})\n    else:\n        d.update({\"Intercept\": (\"normal\", 0.0, 7.0), \"b\": (\"normal\", 0.0, 2.0), \"sd\": (\"half_normal\", 1.0),\n                  \"sigma\": (\"half_normal\", 0.5)})\n    return d\n\n\ndef _prior(spec, shape=()):\n    k = spec[0]\n    if k == \"normal\":\n        return dist.Normal(spec[1], spec[2]).expand(shape) if shape else dist.Normal(spec[1], spec[2])\n    if k == \"student_t\":\n        return dist.StudentT(spec[1], spec[2], spec[3])\n    if k == \"half_normal\":\n        return dist.HalfNormal(spec[1])\n    if k == \"half_student_t\":\n        return dist.TruncatedDistribution(dist.StudentT(spec[1], 0.0, spec[2]), low=0.0)\n    if k == \"flat\":\n        return dist.ImproperUniform(dist.constraints.real, (), event_shape=shape)\n    raise ValueError(k)\n\n\n# ---------------------------------------------------------------- model\n\nclass Fit:\n    \"\"\"A brms-style Gaussian multilevel fit: y ~ X + (1|ID) [, sigma ~ Xs].\"\"\"\n\n    def __init__(self, formula: str, data: pd.DataFrame, prior: dict, seed: int, group: str = \"ID\",\n                 sigma_formula: str | None = None, draws: int = 2000, warmup: int = 1000, chains: int = 4):\n        cols = sorted(set(patsy.ModelDesc.from_formula(formula).lhs_termlist[0].factors[0].name().split()) & set(data.columns))\n        y_name = cols[0] if cols else formula.split(\"~\")[0].strip()\n        rhs = formula.split(\"~\", 1)[1]\n        need = [c for c in data.columns if c in formula or (sigma_formula and c in sigma_formula) or c == group]\n        d = data.dropna(subset=[c for c in need if c in data.columns]).reset_index(drop=True)\n        self.data = d\n        self.y = d[y_name].to_numpy(float)\n        X = patsy.dmatrix(rhs, d, return_type=\"dataframe\")\n        self.design_info = X.design_info\n        self.names = list(X.columns)\n        Xn = X.to_numpy(float)[:, 1:]\n        self.means = Xn.mean(0)\n        self.Xc = Xn - self.means\n        gid, self.groups = pd.factorize(d[group])\n        self.g = gid\n        self.sigma_info = None\n        if sigma_formula:\n            Xs = patsy.dmatrix(sigma_formula, d, return_type=\"dataframe\")\n            self.sigma_info = Xs.design_info\n            Xsn = Xs.to_numpy(float)[:, 1:]\n            self.s_means = Xsn.mean(0)\n            self.Xsc = Xsn - self.s_means\n        self.prior = prior\n        self.seed = seed\n        self._run(draws, warmup, chains)\n\n    def _model(self, Xc, g, ng, y, Xsc=None):\n        p = self.prior\n        k = Xc.shape[1]\n        intercept = numpyro.sample(\"Intercept\", _prior(p[\"Intercept\"]))\n        b = numpyro.sample(\"b\", _prior(p[\"b\"], (k,)))\n        sd = numpyro.sample(\"sd\", _prior(p[\"sd\"]))\n        z = numpyro.sample(\"z\", dist.Normal(0, 1).expand([ng]))\n        mu = intercept + Xc @ b + sd * z[g]\n        if Xsc is None:\n            sigma = numpyro.sample(\"sigma\", _prior(p[\"sigma\"]))\n        else:\n            s0 = numpyro.sample(\"Intercept_sigma\", dist.StudentT(3, 0.0, 2.5))\n            bs = numpyro.sample(\"b_sigma\", _prior((\"flat\",), (Xsc.shape[1],)))\n            sigma = jnp.exp(s0 + Xsc @ bs)\n        numpyro.sample(\"y\", dist.Normal(mu, sigma), obs=y)\n\n    def _run(self, draws, warmup, chains):\n        kernel = NUTS(self._model, target_accept_prob=0.95)\n        mcmc = MCMC(kernel, num_warmup=warmup, num_samples=draws, num_chains=chains,\n                    chain_method=\"parallel\", progress_bar=False)\n        args = (jnp.asarray(self.Xc), jnp.asarray(self.g), len(self.groups), jnp.asarray(self.y))\n        if self.sigma_info is not None:\n            args = args + (jnp.asarray(self.Xsc),)\n        mcmc.run(jax.random.PRNGKey(self.seed), *args)\n        s = mcmc.get_samples(group_by_chain=True)\n        self.rhat = {k: float(np.max(numpyro.diagnostics.split_gelman_rubin(np.asarray(v))))\n                     for k, v in s.items() if k != \"z\"}\n        s = {k: np.asarray(v).reshape((-1,) + np.asarray(v).shape[2:]) for k, v in s.items()}\n        self.samples = s\n        b = s[\"b\"]\n        b0 = s[\"Intercept\"] - b @ self.means\n        self.beta = np.column_stack([b0, b])          # draws x columns of the uncentred design\n        self.n_draws = len(b0)\n        self.divergences = int(np.asarray(mcmc.get_extra_fields()[\"diverging\"]).sum())\n\n    # ------------------------------------------------------------ emmeans\n    def X(self, grid: pd.DataFrame) -> np.ndarray:\n        return np.asarray(patsy.build_design_matrices([self.design_info], grid)[0])\n\n    def grid(self, at: dict | None = None) -> pd.DataFrame:\n        \"\"\"emmeans reference grid: every factor level, each covariate at its mean over the rows.\"\"\"\n        at = at or {}\n        levels, covs = {}, {}\n        for f in self.design_info.factor_infos.values():\n            name = f.factor.name()\n            col = name[2:-1].split(\",\")[0].strip() if name.startswith(\"C(\") else name\n            if f.type == \"categorical\":\n                levels[col] = list(f.categories)\n            else:\n                covs[col] = float(self.data[col].mean())\n        covs.update({k: v for k, v in at.items() if not isinstance(v, (list, tuple))})\n        for k, v in at.items():\n            if isinstance(v, (list, tuple)):\n                levels[k] = list(v)\n                covs.pop(k, None)\n        idx = pd.MultiIndex.from_product(list(levels.values()), names=list(levels)) if levels else None\n        g = idx.to_frame(index=False) if idx is not None else pd.DataFrame(index=[0])\n        for k, v in covs.items():\n            g[k] = v\n        return g\n\n    def emmeans(self, by: list[str], at: dict | None = None) -> pd.DataFrame:\n        g = self.grid(at)\n        L = self.X(g)\n        return self._summ(g, L, by)\n\n    def emtrends(self, var: str, by: list[str], at: dict | None = None) -> tuple[pd.DataFrame, np.ndarray, pd.DataFrame]:\n        g = self.grid(at)\n        g1 = g.copy()\n        g1[var] = g1[var] + 1.0\n        L = self.X(g1) - self.X(g)      # exact for a model linear in var\n        return self._summ(g, L, by)\n\n    def _summ(self, g, L, by):\n        draws = self.beta @ L.T          # draws x grid rows\n        keys = g[by].astype(str).agg(\"|\".join, axis=1) if by else pd.Series([\"all\"] * len(g))\n        out, D = [], []\n        for k in pd.unique(keys):\n            d = draws[:, (keys == k).to_numpy()].mean(1)\n            D.append(d)\n            out.append({\"level\": k, **summary(d)})\n        return pd.DataFrame(out), np.column_stack(D)\n\n\ndef hpd(x, prob=0.95):\n    \"\"\"coda::HPDinterval.\"\"\"\n    x = np.sort(np.asarray(x))\n    n = len(x)\n    gap = max(1, min(n - 1, int(round(n * prob))))\n    w = x[gap:] - x[: n - gap]\n    i = int(np.argmin(w))\n    return x[i], x[i + gap]\n\n\ndef summary(d) -> dict:\n    lo, hi = hpd(d, 0.95)\n    lo89, hi89 = hpd(d, 0.89)\n    med = float(np.median(d))\n    # Analysis.Rmd's trend rule: overlap = |lower| / (|upper| + |lower|) x 100, trend when < 10 or >= 90\n    overlap = abs(lo) / (abs(hi) + abs(lo)) * 100\n    substantial = (lo > 0) or (hi < 0)\n    return {\"median\": med, \"mean\": float(np.mean(d)), \"lower\": float(lo), \"upper\": float(hi),\n            \"substantial\": bool(substantial),\n            \"trend_a\": bool((not substantial) and (overlap < 10 or overlap >= 90)),\n            \"trend_b\": bool((not substantial) and (lo89 > 0 or hi89 < 0)),\n            \"trend_c\": bool((not substantial) and min((d > 0).mean(), (d < 0).mean()) < 0.10),\n            \"p_opposite\": float((d > 0).mean() if med < 0 else (d < 0).mean())}\n\n\ndef contrast_pairs(D: np.ndarray, labels: list[str]) -> pd.DataFrame:\n    \"\"\"emmeans pairs(): each earlier level minus each later level.\"\"\"\n    out = []\n    for i in range(len(labels)):\n        for j in range(i + 1, len(labels)):\n            out.append({\"contrast\": f\"{labels[i]} - {labels[j]}\", **summary(D[:, i] - D[:, j])})\n    return pd.DataFrame(out)\n"
}
```

```
File created successfully at: entries/moffat-2025/synchrony.py (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/moffat-2025/synchrony.py",
 "old_string": "        cols = sorted(set(patsy.ModelDesc.from_formula(formula).lhs_termlist[0].factors[0].name().split()) & set(data.columns))\n        y_name = cols[0] if cols else formula.split(\"~\")[0].strip()\n        rhs = formula.split(\"~\", 1)[1]\n        need = [c for c in data.columns if c in formula or (sigma_formula and c in sigma_formula) or c == group]\n        d = data.dropna(subset=[c for c in need if c in data.columns]).reset_index(drop=True)\n        self.data = d\n        self.y = d[y_name].to_numpy(float)\n        X = patsy.dmatrix(rhs, d, return_type=\"dataframe\")",
 "new_string": "        # rows with a missing value in any model variable are dropped, as brms drops them\n        full = formula + (\" + \" + sigma_formula.split(\"~\", 1)[-1] if sigma_formula else \"\")\n        yy, _ = patsy.dmatrices(full, data, return_type=\"dataframe\")\n        d = data.loc[yy.index].dropna(subset=[group]).reset_index(drop=True)\n        self.data = d\n        self.n_dropped = len(data) - len(d)\n        self.y = yy.loc[d.index if len(yy) == len(d) else yy.index].iloc[:, 0].to_numpy(float)[: len(d)]\n        X = patsy.dmatrix(formula.split(\"~\", 1)[1], d, return_type=\"dataframe\")"
}
```

```
The file entries/moffat-2025/synchrony.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/moffat-2025/synchrony.py",
 "old_string": "        self.y = yy.loc[d.index if len(yy) == len(d) else yy.index].iloc[:, 0].to_numpy(float)[: len(d)]",
 "new_string": "        self.y = d[formula.split(\"~\")[0].strip()].to_numpy(float)"
}
```

```
The file entries/moffat-2025/synchrony.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/moffat-2025; source $TMPDIR/v/bin/activate; python - <<'EOF' 2>&1 | grep -v Warning
import time, pickle, os
import synchrony as s
raw=pickle.load(open(os.environ['TMPDIR']+'/d/D.pkl','rb'))
raw={k:v for k,v in raw.items() if k in s.FILES}
b=s.behaviour(raw); print(b.shape, b.sim_dif.isna().sum(), b.ID.nunique())
br=s.brain(raw,b); print(br.shape, br.opposite.sum(), br.isna().sum().to_dict())
t=time.time()
f=s.Fit("sim_dif ~ " + " + ".join(f"{x}_z*C(Condition)" for x in s.TRAITS), b, s.priors('code',b.sim_dif,'behaviour'), seed=1)
print('trait fit', time.time()-t, f.rhat, f.divergences, f.n_dropped)
print(f.emmeans(['Condition'])[0])
for x in s.TRAITS:
    print(x, f.emtrends(x+'_z',[])[0].iloc[0,:5].to_dict())
print(f.samples['sd'].mean(), f.samples['sigma'].mean())
neg=br[br.opposite]
t=time.time()
f2=s.Fit("dif ~ C(Condition)*C(ROI, levels=s.ROIS)*sim_dif_M + Accuracy_M*C(Condition) + Enjoyment_M*C(Condition)", neg, s.priors('code',neg.dif,'brain'), seed=1)
print('brain fit', time.time()-t, max(f2.rhat.values()), f2.divergences, len(f2.data))
print(f2.emtrends('sim_dif_M',['ROI'])[0].round(3))
EOF
```

```
(1678, 26) 0 43
(1032, 14) 603 {'ROI': 0, 'Condition': 0, 'ID': 0, 'HbO': 0, 'HbR': 0, 'sim_dif_M': 0, 'Enjoyment_M': 0, 'said_performed_M': 0, 'Accuracy_trial_M': 0, 'Accuracy_M': 0, 'sim_dif_P': 0, 'correct_rate': 0, 'dif': 0, 'opposite': 0}
trait fit 7.961238384246826 {'Intercept': 1.00129308028394, 'b': 1.0025869095217785, 'sd': 1.0002383764775795, 'sigma': 0.9997420669612438} 0 0
       level     median       mean  ...  trend_b  trend_c  p_opposite
0  Performed  15.024594  15.037026  ...    False    False         0.0
1    Unknown  20.190455  20.195037  ...    False    False         0.0

[2 rows x 10 columns]
extraversion {'level': 'all', 'median': 0.10626035915425303, 'mean': 0.13801631284038862, 'lower': -2.632776949404185, 'upper': 2.98024990574903}
selfEsteem {'level': 'all', 'median': 3.368290412186949, 'mean': 3.35390586577464, 'lower': 0.5437383932846616, 'upper': 6.146251113151722}
bpq {'level': 'all', 'median': 1.6448800473103207, 'mean': 1.6776178708572638, 'lower': -0.8570691065054213, 'upper': 4.184565645738337}
bcq {'level': 'all', 'median': -4.274463122096796, 'mean': -4.260765233151095, 'lower': -6.886342659034332, 'upper': -1.6126588549399856}
iri {'level': 'all', 'median': -4.128902764823968, 'mean': -4.107338922969755, 'lower': -6.8558270969584205, 'upper': -1.4918215123743308}
cati {'level': 'all', 'median': 3.324895008037706, 'mean': 3.319816535161538, 'lower': -0.13524752301295578, 'upper': 6.32764544258829}
7.150705280840122 15.344283632159797
Traceback (most recent call last):
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/patsy/compat.py", line 40, in call_and_wrap_exc
    return f(*args, **kwargs)
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/patsy/eval.py", line 179, in eval
    return eval(code, {}, VarLookupDict([inner_namespace] + self._namespaces))
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/moffat-2025; source $TMPDIR/v/bin/activate; python - <<'EOF' 2>&1 | grep -v Warning
import time, pickle, os
import synchrony as s, numpy as np
raw=pickle.load(open(os.environ['TMPDIR']+'/d/D.pkl','rb'))
raw={k:v for k,v in raw.items() if k in s.FILES}
b=s.behaviour(raw); br=s.brain(raw,b)
neg=br[br.opposite]
t=time.time()
f2=s.Fit("dif ~ C(Condition)*ROI*sim_dif_M + Accuracy_M*C(Condition) + Enjoyment_M*C(Condition)", neg, s.priors('code',neg.dif,'brain'), seed=1)
print('brain fit', time.time()-t, max(f2.rhat.values()), f2.divergences, len(f2.data))
print(f2.emtrends('sim_dif_M',['ROI'])[0].iloc[:,:6].round(3))
print(f2.emtrends('sim_dif_M',['Condition','ROI'])[0].iloc[:,:6].round(3))
import statsmodels.formula.api as smf
m=smf.mixedlm("sim_dif ~ "+" + ".join(f"{x}_z*C(Condition)" for x in s.TRAITS), b, groups=b.ID).fit()
print(m.params.round(2))
EOF
```

```
brain fit 9.676809787750244 1.0029170537584233 0 603
   level  median   mean  lower  upper  substantial
0   LIFG  -0.018 -0.018 -0.118  0.084        False
1   LMFG  -0.008 -0.008 -0.115  0.092        False
2   LPMC  -0.062 -0.062 -0.170  0.041        False
3    LMC  -0.056 -0.056 -0.154  0.045        False
4   LSTG  -0.083 -0.082 -0.208  0.043        False
5   LIPL  -0.087 -0.087 -0.196  0.013        False
6   RIFG  -0.021 -0.021 -0.130  0.086        False
7   RMFG  -0.055 -0.055 -0.155  0.047        False
8   RPMC  -0.035 -0.035 -0.137  0.067        False
9    RMC  -0.057 -0.056 -0.163  0.050        False
10  RSTG  -0.049 -0.049 -0.168  0.075        False
11  RIPL  -0.103 -0.104 -0.209  0.005        False
             level  median   mean  lower  upper  substantial
0   Performed|LIFG  -0.124 -0.125 -0.243 -0.009         True
1   Performed|LMFG  -0.092 -0.092 -0.218  0.024        False
2   Performed|LPMC  -0.103 -0.103 -0.219  0.018        False
3    Performed|LMC  -0.108 -0.107 -0.223  0.017        False
4   Performed|LSTG  -0.188 -0.188 -0.330 -0.038         True
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/moffat-2025; source $TMPDIR/v/bin/activate; uv pip install -q rdata 2>&1|tail -1; date -u; timeout 900 python - <<'EOF' 2>&1 | tail -60
import fsspec, hashlib, rdata, io, numpy as np, time
url="https://osf.io/download/683465e6d782c0418c5392b3/?version=1"; size=33861738
t=time.time()
with fsspec.filesystem("http").open(url,block_size=2**22,size=size) as f: b=f.read()
print(time.time()-t, hashlib.sha256(b).hexdigest()=="413d51adbe1a4144fa7863ebd6cfb3d516bc1cef042928043d58c6b37c0f7afa")
p=rdata.parser.parse_data(b, extension='.rds') if hasattr(rdata.parser,'parse_data') else rdata.parser.parse_file(io.BytesIO(b))
obj=p.object
def names(o):
    a=o.attributes
    while a is not None:
        if a.tag and getattr(a.tag,'value',None) is not None and a.tag.value.value==b'names':
            return [x.value.decode() if x.value else None for x in a.value.value]
        a=a.value_next if hasattr(a,'value_next') else None
    return None
print(type(obj), obj.info.type)
try:
    conv=rdata.conversion.convert(p, default_encoding='utf8')
except Exception as e:
    print('convert fail',e); conv=None
if conv is not None:
    print(type(conv), list(conv.keys())[:40] if hasattr(conv,'keys') else '')
EOF
```

```
Mon Dec 21 01:09:19 UTC 2026
    ^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/rdata/parser/_parser.py", line 905, in parse_R_object
    value = self._parse_vector_value(
        reference_list,
        bytecode_rep_list,
    )
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/rdata/parser/_parser.py", line 745, in _parse_vector_value
    self.parse_R_object(
    ~~~~~~~~~~~~~~~~~~~^
        reference_list,
        ^^^^^^^^^^^^^^^
        bytecode_rep_list,
        ^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/rdata/parser/_parser.py", line 825, in parse_R_object
    tag = self.parse_R_object(reference_list, bytecode_rep_list)
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/rdata/parser/_parser.py", line 862, in parse_R_object
    frame = self.parse_R_object(reference_list, bytecode_rep_list)
[... 41 more lines not kept]
```

**Agent**

rdata cannot parse the brmsfit. The rendered Analysis.html should show the authors' own printed output; checking what it reports for the trait slopes.

**Agent calls Bash**

```bash
cd entries/moffat-2025; source $TMPDIR/v/bin/activate; python - <<'EOF' 
import fsspec, hashlib, re, html
url="https://osf.io/download/ntgc7/?version=1"; size=11574973
with fsspec.filesystem("http").open(url,block_size=2**22,size=size) as f: b=f.read()
print(hashlib.sha256(b).hexdigest()=="4217a5522b3c0bbe0f8c13885b80f09956f7cfe56234598e03341afce250d0c8")
t=b.decode('utf8','replace')
t=re.sub(r'<img[^>]*>','[img]',t)
pres=re.findall(r'<pre><code>(.*?)</code></pre>',t,re.S)
print(len(pres))
for p in pres:
    p=html.unescape(p)
    if len(p)<6000: print(p); print('=======')
    else: print(p[:3000]); print('...TRUNC', len(p)); print('=======')
EOF
```

```
True
61
## Installing package into '[removed: a home directory path]/Library/R/x86_64/4.5/library'
## (as 'lib' is unspecified)
=======
## 
## vtable installed
=======
## tibble [1,032 × 10] (S3: tbl_df/tbl/data.frame)
##  $ ROI        : Factor w/ 12 levels "LIFG","LMFG",..: 2 8 1 7 3 9 4 10 5 11 ...
##  $ Condition  : Factor w/ 2 levels "Performed","Unknown": 1 1 1 1 1 1 1 1 1 1 ...
##  $ ID         : Factor w/ 43 levels "101","102","103",..: 1 1 1 1 1 1 1 1 1 1 ...
##  $ HbO        : num [1:1032] -2.83 -3.94 -3.8 1.51 -3.23 ...
##  $ HbR        : num [1:1032] 1.608 1.556 -0.749 -2.026 0.554 ...
##  $ sim_dif_M  : num [1:1032] 6.46 6.46 6.46 6.46 6.46 ...
##  $ Enjoyment_M: num [1:1032] 65 65 65 65 65 ...
##  $ Accuracy_M : num [1:1032] 0.75 0.75 0.75 0.75 0.75 0.75 0.75 0.75 0.75 0.75 ...
##  $ dif        : num [1:1032] -4.44 -5.5 -3.06 3.54 -3.78 ...
##  $ Correlation: chr [1:1032] "Negative" "Negative" "Positive" "Negative" ...
=======
[... 562 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/moffat-2025; source $TMPDIR/v/bin/activate; which R Rscript; date -u; python - <<'EOF' 2>&1 | grep -v Warn
import pickle, os, numpy as np, pandas as pd
import synchrony as s
raw=pickle.load(open(os.environ['TMPDIR']+'/d/D.pkl','rb')); raw={k:v for k,v in raw.items() if k in s.FILES}
b=s.behaviour(raw)
print(b.groupby('Condition').sim_dif.agg(['mean','std']))
# within-ID variation of trait z
print(b.groupby('ID')[[t+'_z' for t in s.TRAITS]].std().max())
import statsmodels.formula.api as smf
for f in ["sim_dif ~ C(Condition)", "sim_dif ~ "+" + ".join(f"{x}_z*C(Condition)" for x in s.TRAITS)]:
    m=smf.mixedlm(f,b,groups=b.ID).fit(reml=True); print(f[:30], 'sigma',np.sqrt(m.scale).round(2),'sd',np.sqrt(m.cov_re.iloc[0,0]).round(2))
# what if scores were assigned to IDs by row order (sorted IDs)?
sc=raw['scores.csv'].copy(); ids=sorted(sc.ID); 
print('rows out of order:', (sc.ID.values!=np.array(ids)).sum())
EOF
```

```
Mon Dec 21 01:10:00 UTC 2026
                mean        std
Condition                      
Performed  14.506113  18.885059
Unknown    19.679965  19.829254
extraversion_z    0.0
selfEsteem_z      0.0
bpq_z             0.0
bcq_z             0.0
iri_z             0.0
cati_z            0.0
dtype: float64
sim_dif ~ C(Condition) sigma 15.3 sd 11.96
sim_dif ~ extraversion_z*C(Con sigma 15.3 sd 11.79
rows out of order: 14
```

**Agent calls Bash**

```bash
cd entries/moffat-2025; source $TMPDIR/v/bin/activate; python - <<'EOF' 2>&1 | grep -v Warn
import fsspec, gzip, struct, numpy as np, pickle, os, re, time
import synchrony as s
t=time.time()
url="https://osf.io/download/683465e6d782c0418c5392b3/?version=1"; size=33861738
with fsspec.filesystem("http").open(url,block_size=2**22,size=size) as f: b=f.read()
raw=gzip.decompress(b); print(len(raw), raw[:5], time.time()-t)
N=1678
hdr=struct.pack('>ii',14,N)  # REALSXP no attrs, length
pos=[m.start() for m in re.finditer(re.escape(hdr),raw)]
print('REALSXP len1678 at', len(pos))
cols=[]
for p in pos:
    v=np.frombuffer(raw[p+8:p+8+8*N],dtype='>f8')
    cols.append(v)
# also with attributes flag variants
for flag in (14|0x200, 14|0x100):
    print(flag, len(re.findall(re.escape(struct.pack('>ii',flag,N)),raw)))
# also string/int vectors
for typ in (13,16,19):
    print('type',typ,len(re.findall(re.escape(struct.pack('>ii',typ,N)),raw)))
D=pickle.load(open(os.environ['TMPDIR']+'/d/D.pkl','rb')); D={k:v for k,v in D.items() if k in s.FILES}
bb=s.behaviour(D)
for i,v in enumerate(cols[:40]):
    nu=len(np.unique(np.round(v,8)))
    print(i, nu, np.round(v[:6],3), round(v.mean(),3), round(v.std(),3))
pickle.dump(cols,open(os.environ['TMPDIR']+'/d/behm1cols.pkl','wb'))
EOF
```

```
51346068 b'X\n\x00\x00\x00' 3.501796007156372
REALSXP len1678 at 7
526 0
270 0
type 13 0
type 16 2
type 19 0
0 1638 [18.707 20.003  6.01  16.362 10.016  7.751] 17.093 19.524
1 24 [-1.187 -1.187 -1.187 -1.187 -1.187 -1.187] 0.0 1.0
2 18 [-1.178 -1.178 -1.178 -1.178 -1.178 -1.178] 0.0 1.0
3 33 [0.289 0.289 0.289 0.289 0.289 0.289] -0.0 1.0
4 13 [0.967 0.967 0.967 0.967 0.967 0.967] -0.0 1.0
5 29 [0.049 0.049 0.049 0.049 0.049 0.049] 0.0 1.0
6 35 [1.154 1.154 1.154 1.154 1.154 1.154] -0.0 1.0
```

**Agent**

Found the fit's data: sim_dif plus the six z-scored traits, and two string columns (likely ID and Condition). Parsing them and comparing with the deposited tables row by row.

**Agent calls Bash**

```bash
cd entries/moffat-2025; source $TMPDIR/v/bin/activate; python - <<'EOF' 2>&1 | grep -v Warn
import fsspec, gzip, struct, numpy as np, pickle, os, re, pandas as pd
import synchrony as s
url="https://osf.io/download/683465e6d782c0418c5392b3/?version=1"; size=33861738
with fsspec.filesystem("http").open(url,block_size=2**22,size=size) as f: raw=gzip.decompress(f.read())
N=1678
def strsxp(p):
    q=p+8; out=[]
    for _ in range(N):
        flags,ln=struct.unpack('>ii',raw[q:q+8]); q+=8
        if ln==-1: out.append(None); continue
        out.append(raw[q:q+ln].decode()); q+=ln
    return out
sp=[m.start() for m in re.finditer(re.escape(struct.pack('>ii',16,N)),raw)]
S=[strsxp(p) for p in sp]
for x in S: print(x[:5], len(set(x)))
cols=pickle.load(open(os.environ['TMPDIR']+'/d/behm1cols.pkl','rb'))
m=pd.DataFrame({'sim_dif':cols[0], **{t+'_z':cols[i+1] for i,t in enumerate(s.TRAITS)}})
for i,x in enumerate(S): m[f's{i}']=x
print(m.head())
D=pickle.load(open(os.environ['TMPDIR']+'/d/D.pkl','rb')); D={k:v for k,v in D.items() if k in s.FILES}
b=s.behaviour(D)
idc=[c for c in ['s0','s1'] if m[c].nunique()==43][0]; cc=[c for c in ['s0','s1'] if m[c].nunique()==2][0]
m=m.rename(columns={idc:'ID',cc:'Condition'})
# trait constancy within ID in model data
print('within-ID sd of traits in deposited model data:', m.groupby('ID')[[t+'_z' for t in s.TRAITS]].std().max().round(3).to_dict())
# row alignment: compare sim_dif per ID,Condition sorted
ours=b.sort_values(['ID','Condition','sim_dif']).reset_index(drop=True)
theirs=m.sort_values(['ID','Condition','sim_dif']).reset_index(drop=True)
print('sim_dif same multiset per ID x cond:', np.allclose(ours.sim_dif, theirs.sim_dif))
# is order the same as the csv?
print('same row order as ours:', np.allclose(b.sim_dif.values, m.sim_dif.values), (b.ID.values==m.ID.values).mean())
# trait mapping per row in original order
for t in s.TRAITS:
    print(t, 'rows equal:', np.isclose(b[t+'_z'].values, m[t+'_z'].values).mean().round(3))
EOF
```

```
['Performed', 'Unknown', 'Performed', 'Unknown', 'Unknown'] 2
['101', '101', '101', '101', '101'] 43
     sim_dif  extraversion_z  selfEsteem_z  ...   cati_z         s0   s1
0  18.707072       -1.187452     -1.177735  ...  1.15442  Performed  101
1  20.002640       -1.187452     -1.177735  ...  1.15442    Unknown  101
2   6.009726       -1.187452     -1.177735  ...  1.15442  Performed  101
3  16.361714       -1.187452     -1.177735  ...  1.15442    Unknown  101
4  10.015788       -1.187452     -1.177735  ...  1.15442    Unknown  101

[5 rows x 9 columns]
within-ID sd of traits in deposited model data: {'extraversion_z': 0.0, 'selfEsteem_z': 0.0, 'bpq_z': 0.0, 'bcq_z': 0.0, 'iri_z': 0.0, 'cati_z': 0.0}
sim_dif same multiset per ID x cond: True
same row order as ours: False 1.0
extraversion rows equal: 1.0
selfEsteem rows equal: 1.0
bpq rows equal: 1.0
bcq rows equal: 1.0
iri rows equal: 1.0
cati rows equal: 1.0
```

**Agent calls Bash**

```bash
cd entries/moffat-2025; source $TMPDIR/v/bin/activate; python - <<'EOF' 2>&1 | grep -v Warn
import fsspec, gzip, struct, numpy as np, re
url="https://osf.io/download/683465e6d782c0418c5392b3/?version=1"; size=33861738
with fsspec.filesystem("http").open(url,block_size=2**22,size=size) as f: raw=gzip.decompress(f.read())
for N in (10000,8000):
    pos=[m.start() for m in re.finditer(re.escape(struct.pack('>ii',14,N)),raw)]
    print(N,len(pos))
    if pos: break
vals=[np.frombuffer(raw[p+8:p+8+8*N],dtype='>f8')[-8000:] for p in pos]
print(len(vals))
# chain 1 first ~ k params
k=len(vals)//4
for i in range(k):
    v=vals[i]; print(i, round(v.mean(),3), round(v.std(),3))
    if i>30: break
# find printable strings mentioning priors
for m in re.finditer(rb'(normal|student_t)\([^)]{1,40}\)', raw):
    pass
ss=set(x.group(0) for x in re.finditer(rb'(normal|student_t)\([^)]{1,40}\)', raw))
print(ss)
EOF
```

```
10000 444
444
0 14.406 1.172
1 -0.424 1.127
2 4.719 0.6
3 1.68 1.158
4 1.157 1.097
5 -2.661 1.111
6 -2.119 1.128
7 1.698 1.237
8 0.623 0.714
9 0.185 0.723
10 0.027 0.656
11 0.796 0.688
12 -0.274 0.68
13 -0.033 0.787
14 7.309 0.454
15 12.908 0.167
16 16.765 1.131
17 -4.803 3.066
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/moffat-2025; source $TMPDIR/v/bin/activate; python - <<'EOF' 2>&1 | grep -v Warn
import fsspec, gzip, re, json
t=[x for x in json.load(open('../../targets/osf.json'))['targets'] if x['id']=='wh2m3'][0]
for f in t['files']:
    if not f['path'].endswith('.rds'): continue
    with fsspec.filesystem("http").open(f['download']+'?version=1',block_size=2**22,size=f['size']) as h: raw=gzip.decompress(h.read())
    ss=sorted(set(x.group(0).decode() for x in re.finditer(rb'(normal|student_t)\([^)]{1,40}\)', raw)))
    print(f['path'], ss)
EOF
```

```
Data and Code/models/beh_m1.rds ['normal(0, 0.5)', 'normal(0, 1)', 'normal(0, 2)', 'normal(0, 7)']
Data and Code/models/dif_bcq.rds ['normal(0, 0.5)', 'normal(0, 1)', 'normal(0, 2)', 'normal(0, 7)']
Data and Code/models/enj_m1.rds ['normal(0, 1)', 'normal(0, 10)', 'normal(50, 10)', 'student_t(3, 0, 20.6)']
Data and Code/models/dif_m1.rds ['normal(0, 0.5)', 'normal(0, 1)', 'normal(0, 2)', 'normal(0, 7)']
Data and Code/models/pred_m1.rds ['normal(0, 1)', 'normal(0, 10)', 'normal(50, 10)', 'student_t(3, 0, 20.6)']
Data and Code/models/rec_m1.rds ['normal(0, 1)', 'normal(0, 10)', 'normal(50, 10)', 'student_t(3, 0, 2.5)']
```

**Agent calls Bash**

```bash
cd entries/moffat-2025; source $TMPDIR/v/bin/activate; python - <<'EOF'
import requests, json
r=requests.get("https://api.osf.io/v2/nodes/wh2m3/wikis/").json(); print('wikis', len(r.get('data',[])), [w['attributes']['name'] for w in r.get('data',[])])
r=requests.get("https://api.osf.io/v2/nodes/wh2m3/").json()['data']['attributes']; print(r['date_modified'], r['title'])
r=requests.get("https://api.osf.io/v2/nodes/wh2m3/children/").json(); print('children', len(r['data']))
r=requests.get("https://api.osf.io/v2/nodes/wh2m3/files/").json(); print([p['attributes']['name'] for p in r['data']])
EOF
grep -n "osf" ../../tools/*.py | grep -i "def \|version" | head; ls ../../papers/datasets/ | grep moff; cat ../../papers/datasets/moffat-2025.yaml
```

```
wikis 0 []
Traceback (most recent call last):
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/requests/models.py", line 1116, in json
    return complexjson.loads(self.text, **kwargs)
           ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/json/__init__.py", line 352, in loads
    return _default_decoder.decode(s)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/requests/models.py", line 1120, in json
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/moffat-2025; cat >> synchrony.py <<'EOF'


def _get_json(url: str, tries: int = 5) -> dict:
    import time
    import requests
    for i in range(tries):
        r = requests.get(url, timeout=60)
        if r.ok:
            try:
                return r.json()
            except ValueError:
                pass
        time.sleep(5 * (i + 1))
    r.raise_for_status()
    raise RuntimeError(f"no JSON from {url}")


def list_current_files() -> pd.DataFrame:
    """Every file of the project at its current version, from the OSF API: one storage provider at
    a time, following each folder's relationships.files and each page's links.next."""
    rows = []

    def walk(url):
        while url:
            page = _get_json(url)
            for item in page["data"]:
                a = item["attributes"]
                if a["kind"] == "folder":
                    walk(item["relationships"]["files"]["links"]["related"]["href"])
                else:
                    h = a.get("extra", {}).get("hashes", {})
                    rows.append({"provider": a["provider"], "path": a["materialized_path"].lstrip("/"),
                                 "size": a["size"], "current_version": a.get("current_version"),
                                 "sha256": h.get("sha256")})
            url = page["links"].get("next")

    for prov in _get_json(f"https://api.osf.io/v2/nodes/{OSF_ID}/files/")["data"]:
        walk(prov["relationships"]["files"]["links"]["related"]["href"])
    return pd.DataFrame(rows)
EOF
source $TMPDIR/v/bin/activate; python -c "
import synchrony as s; d=s.list_current_files(); print(d.to_string())
" 2>&1 | grep -v Warn
```

```
provider                                         path      size  current_version                                                            sha256
0   osfstorage             Data and Code/accuracy_rates.csv      1237                1  657cb87e952a634404c8edf841587083976c64ec05b504bc4347cfb6e1b261a2
1   osfstorage      Data and Code/behavioural_data_long.csv    146190                1  82678496425fa2407ba004c162dda6c3b62ab3e344389f8593d1c395dc962d9b
2   osfstorage       Data and Code/ROI_results_16s_TDDR.csv    408347                1  3cf05e80839428f7648977536e6c25f0d0b0baa878f1ba5c3182d2c966efd5a6
3   osfstorage         Data and Code/objective_measures.csv      2241                1  3e642dd4d2d1978a17f6797f8c805a9ead7226122c91f402d8a3a1c6c8afeb91
4   osfstorage                     Data and Code/scores.csv      2041                1  aa22bb39b90fbb1206d2ccc8692e764c87285c08920180f6e33fe05f2882e2e2
5   osfstorage               Data and Code/Trait_plots.html   1318705                1  12f4b03cb3affca1060f2a2b481f5d1e1d02b1a46dac5f4bd1caa2edcdfed454
6   osfstorage                     Data and Code/data.Rproj       253                1  e91c8b08c692bd519ea4ed545c1fed7ebbc7ce6a9c4f117f8f201e701c1f8313
7   osfstorage                Data and Code/Trait_plots.Rmd      2702                1  4b85c8c06d396988479f348d19d01ae0a9ca6ce44442360231dc348f197e1602
8   osfstorage              Data and Code/models/beh_m1.rds  33861738                1  413d51adbe1a4144fa7863ebd6cfb3d516bc1cef042928043d58c6b37c0f7afa
9   osfstorage             Data and Code/models/dif_bcq.rds  33571865                1  13d109a42292137f0e6c35afa002ec64e10bc4a48e3bbc03e47b8fc63318615f
10  osfstorage              Data and Code/models/enj_m1.rds  30910855                1  fc71af3f8ab96ac10b87991899aea66ca741feab2db44b8a2586473b7bfa5bb8
11  osfstorage              Data and Code/models/dif_m1.rds  46376318                1  0781042d55fd7ae7950112b3dd808c186327245fb5bf7faadc269fa7b96a691b
12  osfstorage   
[... 14 more lines not kept]
```

**Agent**

All 27 files are at version 1 with the target list's sha256. Adding rds-inspection helpers for the finding cell, then writing the notebook.

**Agent calls Bash**

```bash
cd entries/moffat-2025; cat >> synchrony.py <<'EOF'


# The authors' fitted models, deposited as R serialisations (gzip XDR). They are read only to
# check which priors and data each fit used; no result of this attempt is taken from them.
RDS = {
    "beh_m1": ("https://osf.io/download/683465e6d782c0418c5392b3/", 1, 33861738,
               "413d51adbe1a4144fa7863ebd6cfb3d516bc1cef042928043d58c6b37c0f7afa"),
    "enj_m1": ("https://osf.io/download/683465efa2726da972ab80ad/", 1, 30910855,
               "fc71af3f8ab96ac10b87991899aea66ca741feab2db44b8a2586473b7bfa5bb8"),
    "pred_m1": ("https://osf.io/download/683465f5382035590f5392cd/", 1, 30859931,
                "96c24c4ebb4ca94e8d825b58261ab2bc4003e72ce325c0ec1ff256824877429a"),
    "rec_m1": ("https://osf.io/download/nw29v/", 1, 31361360,
               "821fa2cc1e2ba101c72a19a95bdfe19a121f263e5db524d42ea7008f97cb8352"),
    "dif_m1": ("https://osf.io/download/683465f12f37302b2da4da15/", 1, 46376318,
               "0781042d55fd7ae7950112b3dd808c186327245fb5bf7faadc269fa7b96a691b"),
    "dif_bcq": ("https://osf.io/download/683465e7bd3bcf6bcad6a392/", 1, 33571865,
                "13d109a42292137f0e6c35afa002ec64e10bc4a48e3bbc03e47b8fc63318615f"),
}
FILES.update({f"models/{k}.rds": v for k, v in RDS.items()})


def rds_bytes(model: str) -> bytes:
    import gzip
    return gzip.decompress(read_bytes(f"models/{model}.rds"))


def rds_priors(raw: bytes) -> list[str]:
    """The prior strings stored in a brmsfit (its `prior` table and Stan code)."""
    import re
    return sorted({m.group(0).decode() for m in re.finditer(rb"(normal|student_t)\([^)]{1,40}\)", raw)})


def rds_vectors(raw: bytes, n: int, rtype: int = 14) -> list:
    """Every attribute-free vector of length n in an XDR serialisation: REALSXP (14) as float
    arrays, STRSXP (16) as lists of str."""
    import re
    import struct
    out = []
    for m in re.finditer(re.escape(struct.pack(">ii", rtype, n)), raw):
        p = m.start() + 8
        if rtype == 14:
            out.append(np.frombuffer(raw[p:p + 8 * n], dtype=">f8").astype(float))
        else:
            vals = []
            for _ in range(n):
                _, ln = struct.unpack(">ii", raw[p:p + 8])
                p += 8
                vals.append(None if ln == -1 else raw[p:p + ln].decode())
                p += max(ln, 0)
            out.append(vals)
    return out
EOF
source $TMPDIR/v/bin/activate; python - <<'EOF' 2>&1 | grep -v Warn
import synchrony as s, pickle, os, time
raw=pickle.load(open(os.environ['TMPDIR']+'/d/D.pkl','rb')); raw={k:v for k,v in raw.items() if k in s.FILES}
b=s.behaviour(raw); print(s.brms_default(b.sim_dif))
t=time.time()
f=s.Fit("sim_dif ~ Enjoyment*C(Condition)", b, s.priors('code',b.sim_dif,'behaviour'), seed=3, draws=1000, warmup=1000)
print(time.time()-t, f.emtrends('Enjoyment',[])[0].iloc[0,:5].to_dict(), f.samples['sigma'].mean())
t=time.time()
f=s.Fit("sim_dif ~ Accuracy_M*C(Condition)", b, s.priors('default',b.sim_dif,'behaviour'), seed=3, sigma_formula="~C(Condition)", draws=1000)
print(time.time()-t, f.emtrends('Accuracy_M',[])[0].iloc[0,:5].to_dict(), f.divergences)
t=time.time()
f=s.Fit("sim_dif ~ Accuracy_M*C(Condition)", b, s.priors('code',b.sim_dif,'behaviour'), seed=3, sigma_formula="~C(Condition)", draws=1000)
print(time.time()-t, f.emtrends('Accuracy_M',[])[0].iloc[0,:5].to_dict(), f.divergences)
EOF
```

```
{'Intercept': ('student_t', 3, 15.2, np.float64(20.6)), 'b': ('flat',), 'sd': ('half_student_t', 3, np.float64(20.6)), 'sigma': ('half_student_t', 3, np.float64(20.6))}
6.026266813278198 {'level': 'all', 'median': -0.4040398664178317, 'mean': -0.4036962431877608, 'lower': -0.44630025804062745, 'upper': -0.36322054215507604} 13.941541886087267
7.378499984741211 {'level': 'all', 'median': -1.1470920106389983, 'mean': -1.2240733815333251, 'lower': -9.713677221770414, 'upper': 7.020762852397109} 0
6.490047931671143 {'level': 'all', 'median': -3.0223067465861515, 'mean': -2.924345518013011, 'lower': -10.02654025090867, 'upper': 4.718459164453563} 0
```

**Agent calls Bash**

```bash
date -u
```

```
Mon Dec 21 01:17:18 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude/build_nb.py",
 "content": "import nbformat as nbf\nimport sys\n\ncells = []\n\n\ndef md(s, tags=None):\n    c = nbf.v4.new_markdown_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\ndef code(s, tags=None):\n    c = nbf.v4.new_code_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\nexec(open(sys.argv[1]).read())\n\nnb = nbf.v4.new_notebook()\nnb.cells = cells\nnb.metadata[\"kernelspec\"] = {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}\nnbf.write(nb, sys.argv[2])\n"
}
```

```
File created successfully at: /tmp/claude/build_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
ls /tmp/claude/ 2>&1; echo $TMPDIR
```

```
build_nb.py
/tmp/claude-1001
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude/cells.py",
 "content": "md(r'''\n# Reproducing Moffat & Cross (2025) from OSF:wh2m3\n\n**Paper.** Moffat R, Cross ES (2025). Individual abilities to estimate levels of movement synchrony\npredict action observation network activation. *Imaging Neuroscience*.\n[doi:10.1162/imag.a.962](https://doi.org/10.1162/imag.a.962). The claims file\n(`claims/moffat-2025.yaml`) was written from the version of record as served by Europe PMC\n(PMC12556691) and its supplement (IMAG.a.962_supp.pdf).\n\n**Dataset.** [OSF:wh2m3](https://osf.io/wh2m3/), \"Estimating movement synchrony with and without\nembodied experience\", a project with no DOI and no components. OSF does not version a project; each\nfile has its own versions. Every file of the project is at version 1 (the API's `current_version`,\nchecked below against the target list), so version 1 is the only published version of each file\nand is the one pinned. The target list dates the project at `2025-08-06T06:48:58.707581`, its last\nmodification. The paper cites the project without a version. Files read, all at version 1:\n\n| File | SHA-256 |\n|---|---|\n| Data and Code/behavioural_data_long.csv | 82678496425fa2407ba004c162dda6c3b62ab3e344389f8593d1c395dc962d9b |\n| Data and Code/objective_measures.csv | 3e642dd4d2d1978a17f6797f8c805a9ead7226122c91f402d8a3a1c6c8afeb91 |\n| Data and Code/scores.csv | aa22bb39b90fbb1206d2ccc8692e764c87285c08920180f6e33fe05f2882e2e2 |\n| Data and Code/accuracy_rates.csv | 657cb87e952a634404c8edf841587083976c64ec05b504bc4347cfb6e1b261a2 |\n| Data and Code/ROI_results_16s_TDDR.csv | 3cf05e80839428f7648977536e6c25f0d0b0baa878f1ba5c3182d2c966efd5a6 |\n| Data and Code/Analysis.Rmd (the authors' analysis script) | 81d655dc5cbf919c8530463bf493c67356ba90b78836827951f1ef3ef8907a64 |\n| Data and Code/models/beh_m1.rds and the five other fitted models (priors and data checked only) | as in `synchrony.RDS` |\n\n**Code.** The project's `Analysis.Rmd` is the paper's analysis script (R, brms, emmeans). It\nsettles most of the details the claims file names as open: the model formulas, the priors, the\nrows of each model (trials for the behavioural models; one row per participant, ROI and condition,\nkept where HbO and HbR have opposite signs, for the fNIRS models), the scale of enjoyment and\ncomplexity (raw), and the recognition variable (the per-condition rates of accuracy_rates.csv).\nWhere it does, this notebook follows it and says so; every reading the claims file names is run\nas well. The models are refit here in Python (numpyro's NUTS, with brms's parameterisation and\npriors; `synchrony.py` says how), since the registry's environments are Python.\n\n**Claims.**\n\n| Claim | Tested here |\n|---|---|\n| sample-descriptives | tested |\n| underestimation-both-conditions | tested |\n| less-underestimation-performed | tested |\n| body-competence-empathy-negative | tested |\n| self-esteem-autistic-trends | tested |\n| extraversion-body-perception-none | tested |\n| trait-slopes-no-condition-difference | tested |\n| enjoyment-negative | tested |\n| complexity-negative | tested |\n| recognition-none | tested |\n| brain-aggregated-ipl-trends | tested |\n| brain-performed-negative | tested |\n| brain-unknown-none | tested |\n| brain-contrast-performed-unknown | tested |\n| brain-inverted-responses | tested |\n| body-competence-moderation | tested |\n''')\n\ncode(r'''\nimport time, zlib, warnings\nimport numpy as np\nimport pandas as pd\nimport synchrony as s\n\nwarnings.filterwarnings(\"ignore\")\npd.set_option(\"display.width\", 220); pd.set_option(\"display.max_columns\", 40); pd.set_option(\"display.max_rows\", 300)\nstarted = time.time()\n\nraw = s.load()\nbehav = s.behaviour(raw)\nbrain_all = s.brain(raw, behav)\nneg = brain_all[brain_all.opposite].reset_index(drop=True)\nprint(f\"loaded {len(raw)} tables from OSF:{s.OSF_ID} in {time.time() - started:.0f} s; each matched its SHA-256\")\n\ndef seed_of(claim):\n    return zlib.crc32(f\"moffat-2025/{claim}\".encode())\n\ndef within(x, v, tol):\n    return abs(x - v) <= tol + 1e-12\n\nSEED_OFFSETS = [0, 1000, 2000, 3000, 4000]\n''')\n\nmd(r'''\n## Data check\n\nThe target list was built from the OSF API; the files' current versions and hashes are checked\nagainst it first.\n''')\n\ncode(r'''\nimport json, os\ncurrent = s.list_current_files()\nprint(current[[\"provider\", \"path\", \"size\", \"current_version\"]].to_string(index=False))\npinned = {s.FOLDER + k: v for k, v in s.FILES.items() if not k.startswith(\"models/\")}\npinned.update({s.FOLDER + k: v for k, v in s.FILES.items() if k.startswith(\"models/\")})\ncur = current.set_index(\"path\")\nfor path, (url, version, size, sha) in pinned.items():\n    row = cur.loc[path]\n    print(f\"{path}: current version {row.current_version} (pinned {version}), size {row['size']} (pinned {size}), \"\n          f\"sha256 {'same' if row.sha256 == sha else 'DIFFERS'}\")\nprint(\"files in the project:\", len(current), \"; providers:\", sorted(current.provider.unique()))\n''', [\"sanity\"])\n\ncode(r'''\nb = raw[\"behavioural_data_long.csv\"]\nprint(\"behavioural_data_long.csv columns:\", list(b.columns))\nprint(\"participants:\", b.ID.nunique(), \"; trial rows:\", len(b), \"; expected 43 x 40 dyad videos =\", 43 * 40)\nprint(\"trials per participant:\", b.groupby(\"ID\").size().value_counts().sort_index().to_dict())\nprint(\"trials per condition:\", b.Performed.value_counts().to_dict())\nprint(\"distinct videos:\", b.video.nunique(), \"; conditions per video:\", b.groupby(\"video\").Performed.nunique().value_counts().to_dict(),\n      \"; videos per condition:\", b.groupby(\"Performed\").video.nunique().to_dict())\nprint(\"ranges:\", {c: (round(b[c].min(), 2), round(b[c].max(), 2)) for c in [\"Similarity\", \"Enjoyment\", \"Empathy\", \"Accuracy\"]})\no = raw[\"objective_measures.csv\"]\nprint(\"\\nobjective_measures.csv:\", o.shape, \"; M_similarity range\", o.M_similarity.min().round(3), o.M_similarity.max().round(3),\n      \"(0 to 1, Methods 'Movement synchrony'); M_entropy range\", o.M_entropy.min().round(4), o.M_entropy.max().round(4))\nprint(\"every trial's video has kinematic measures:\", set(b.video) <= set(o.video_code))\nsc = raw[\"scores.csv\"]\nprint(\"\\nscores.csv:\", sc.shape, \"; IDs\", sc.ID.min(), \"to\", sc.ID.max(), \"; unique\", sc.ID.nunique(),\n      \"; same participants as the trials:\", set(sc.ID.astype(str)) == set(b.ID.str[4:7]))\nprint(\"age: mean %.2f, SD %.2f (Methods: 23.40, 5.53)\" % (sc.age.mean(), sc.age.std()))\nprint(sc[s.TRAITS].describe().loc[[\"min\", \"max\", \"mean\", \"std\"]].round(2).to_string())\nprint(\"Possible ranges of the scales (Fig. 2A axes in Analysis.Rmd): extraversion 10-50, self-esteem 0-40 plotted (Rosenberg 0-30),\"\n      \" body perception 26-130, body competence 0-16, empathy 0-112, autistic traits 42-210\")\na = raw[\"accuracy_rates.csv\"]\nprint(\"\\naccuracy_rates.csv:\", a.shape, \"; overall_rate = mean of the two rates:\",\n      bool(np.allclose(a.overall_rate, (a.performed_rate + a.unknown_rate) / 2)))\nprint(\"rates are multiples of 1/20:\", bool(np.allclose((a[[\"performed_rate\", \"unknown_rate\"]] * 20) % 1, 0)))\nr = raw[\"ROI_results_16s_TDDR.csv\"]\nprint(\"\\nROI_results_16s_TDDR.csv columns:\", list(r.columns))\nprint(\"rows:\", len(r), \"= 43 participants x 12 ROIs x 3 conditions x 2 chromophores:\", 43 * 12 * 3 * 2,\n      \"; one row each:\", bool(r.groupby([\"ID\", \"ROI\", \"Condition\", \"Chroma\"]).size().eq(1).all()))\nprint(\"conditions:\", sorted(r.Condition.unique()), \"; chroma:\", sorted(r.Chroma.unique()), \"; Weighted:\", r.Weighted.unique().tolist())\nprint(\"theta range by chroma:\", r.groupby(\"Chroma\").theta.agg([\"min\", \"median\", \"max\"]).round(2).to_dict(\"index\"))\nprint(\"dfe values:\", sorted(r.dfe.unique())[:10])\n''', [\"sanity\"])\n\ncode(r'''\nprint(\"Rows used by the models (Analysis.Rmd):\")\nprint(\"trial rows:\", len(behav), \"; with estimation error:\", behav.sim_dif.notna().sum(), \"; participants:\", behav.ID.nunique())\nprint(\"estimation error range:\", behav.sim_dif.min().round(1), \"to\", behav.sim_dif.max().round(1))\nprint(\"z-scored traits over the trial rows, mean and SD:\",\n      {t: (round(behav[t + \"_z\"].mean(), 3), round(behav[t + \"_z\"].std(), 3)) for t in s.TRAITS})\nprint(\"\\nfNIRS rows (participant x ROI x condition, viewing conditions):\", len(brain_all))\nprint(\"rows whose HbO and HbR estimates have opposite signs (data.neg):\", int(brain_all.opposite.sum()))\nprint(brain_all.groupby([\"Condition\"]).opposite.sum().to_dict(), \"by condition\")\nprint(brain_all.groupby(\"ROI\", observed=True).opposite.sum().to_dict(), \"by ROI\")\nprint(\"participants per condition among opposite-sign rows:\", neg.groupby(\"Condition\").ID.nunique().to_dict())\nprint(\"mean estimation error per participant and condition, range:\", brain_all.sim_dif_M.min().round(2), brain_all.sim_dif_M.max().round(2))\nprint(\"HbO-HbR range:\", brain_all.dif.min().round(2), brain_all.dif.max().round(2))\n''', [\"sanity\"])\n\nmd(r'''\nThe fNIRS table holds GLM estimates only, one per participant, ROI, condition and chromophore; no\ntime series or event times are deposited, so whether the estimates share the clock of the trials\ncannot be checked. A contrast between conditions is consistent with the labels: if the\n`Mirroring` rows are the conditions in which participants moved, motor and premotor HbO should be\nhigher there than while only watching.\n''')\n\ncode(r'''\nr = raw[\"ROI_results_16s_TDDR.csv\"]\nhbo = r[r.Chroma == \"hbo\"].pivot_table(index=[\"ID\", \"ROI\"], columns=\"Condition\", values=\"theta\")\nm = hbo.groupby(\"ROI\").mean().round(2)\nm[\"mirroring minus viewing\"] = (m[\"Mirroring\"] - m[[\"Performed\", \"Unknown\"]].mean(1)).round(2)\nprint(\"mean HbO estimate by ROI and condition:\")\nprint(m.sort_values(\"mirroring minus viewing\", ascending=False).to_string())\nd = hbo[\"Mirroring\"] - hbo[[\"Performed\", \"Unknown\"]].mean(1)\nfor roi in [\"L_MC\", \"R_MC\", \"L_PMC\", \"R_PMC\"]:\n    x = d.xs(roi, level=\"ROI\")\n    print(f\"{roi}: mirroring > viewing in {int((x > 0).sum())} of {len(x)} participants\")\n''', [\"sanity\"])\n\nmd(r'''\nChecks of the description against the data, as printed above:\n\n- 43 participants in every table, the same IDs (Methods: 43 analysed; mean age 23.40, SD 5.53).\n- 40 dyad videos, each in one condition only, 20 per condition (Methods, \"Stimuli\"). Measured\n  synchrony lies between 0 and 1 and sample entropy between 0.01 and 0.10.\n- 3096 fNIRS rows: 43 x 12 ROIs x 3 conditions x 2 chromophores, one each; the 12 ROIs are those\n  of the paper, and the estimates are weighted by inverse standard error (Methods, \"fNIRS\").\n- Motor and premotor HbO is higher during mirroring than viewing, consistent with the condition\n  labels.\n- The trial table has 1678 rows, not 1720 (43 x 40): see the finding below.\n- The trait scores lie inside each scale's range.\n''')\n\nmd(r'''\n### Finding: dyad-video trials missing from the trial table\n\nThe Methods say each participant watched 40 dyad videos (20 blocks of a mirroring video and two\ndyad videos). The table holds fewer for 11 participants, with no note on why.\n''')\n\ncode(r'''\nb = raw[\"behavioural_data_long.csv\"]\nn = b.groupby(\"ID\").size()\nprint(\"rows:\", len(b), \"of\", 43 * 40, \"; missing:\", 43 * 40 - len(b))\nprint(\"participants with fewer than 40 trials:\", n[n < 40].to_dict())\nprint(\"per condition for them:\", b[b.ID.isin(n[n < 40].index)].groupby([\"ID\", \"Performed\"]).size().unstack().to_dict(\"index\"))\n''', [\"finding-missing-trials\"])\n\nmd(r'''\n### Finding: the recognition columns disagree and are not described\n\n`behavioural_data_long.csv` has a per-trial column `Accuracy` (0 or 1) and a column `Empathy`\n(-100 to 100); neither is described in the project, and the paper names no per-trial empathy\nrating. `accuracy_rates.csv` gives per participant a `performed_rate` and an `unknown_rate`, which\nAnalysis.Rmd uses as the recognition rate. Their means per participant do not agree with the\ntrial column.\n''')\n\ncode(r'''\nb = raw[\"behavioural_data_long.csv\"]\na = raw[\"accuracy_rates.csv\"].set_index(\"ID\")\nt = b.groupby([\"ID\", \"Performed\"]).Accuracy.mean().unstack()\ncmp = pd.DataFrame({\"trial Accuracy, performed\": t[\"Performed\"], \"performed_rate\": a.performed_rate,\n                    \"trial Accuracy, unknown\": t[\"Unknown\"], \"unknown_rate\": a.unknown_rate}).round(3)\nprint(cmp.head(8).to_string())\nprint(\"participants whose performed_rate equals the mean of trial Accuracy (performed):\",\n      int(np.isclose(cmp.iloc[:, 0], cmp.iloc[:, 1], atol=0.026).sum()), \"of 43\")\nprint(\"... whose unknown_rate equals the mean of trial Accuracy (unknown):\", int(np.isclose(cmp.iloc[:, 2], cmp.iloc[:, 3], atol=0.026).sum()),\n      \"; equals 1 minus it:\", int(np.isclose(1 - cmp.iloc[:, 2], cmp.iloc[:, 3], atol=0.026).sum()))\nprint(\"mean performed_rate %.3f, mean unknown_rate %.3f; mean trial Accuracy performed %.3f, unknown %.3f\"\n      % (a.performed_rate.mean(), a.unknown_rate.mean(), t.Performed.mean(), t.Unknown.mean()))\nprint(\"Empathy column range:\", b.Empathy.min(), b.Empathy.max())\n''', [\"finding-accuracy-columns\"])\n\nmd(r'''\n### Finding: the deposited trait model was fit with the fNIRS priors\n\nAnalysis.Rmd sets the behavioural priors (normal(50, 10) intercept, normal(0, 10) slopes, normal(0,\n1) SD) before the behavioural models and redefines `weakly_informative_priors` as the fNIRS priors\n(normal(0, 7), normal(0, 2), normal(0, 1), and normal(0, 0.5) on sigma) before the fNIRS models.\nThe fitted models are cached with `file =`, so the printed results come from the deposited `.rds`\nfiles. The prior strings stored in each file show which priors each fit used. The data stored in\n`beh_m1.rds` are those of the deposited tables, so the difference in its results (below, under the\ntrait claims) comes from the priors.\n''')\n\ncode(r'''\nfor k in s.RDS:\n    rb = s.rds_bytes(k)\n    print(f\"{k:8s} priors stored: {s.rds_priors(rb)}\")\nrb = s.rds_bytes(\"beh_m1\")\nreals = s.rds_vectors(rb, len(behav), 14)\nstrs = s.rds_vectors(rb, len(behav), 16)\nfit_data = pd.DataFrame({\"sim_dif\": reals[0], **{t + \"_z\": reals[i + 1] for i, t in enumerate(s.TRAITS)}})\nfor v in strs:\n    fit_data[\"ID\" if len(set(v)) == 43 else \"Condition\"] = v\nkey = [\"ID\", \"Condition\", \"sim_dif\"]\nsame = np.allclose(fit_data.sort_values(key).sim_dif.to_numpy(), behav.sort_values(key).sim_dif.to_numpy())\nprint(\"\\nbeh_m1.rds data:\", len(fit_data), \"rows; estimation errors per participant and condition the same as the deposited tables:\", same)\ntr = fit_data.groupby(\"ID\")[[t + \"_z\" for t in s.TRAITS]].first().sort_index()\nours = behav.groupby(\"ID\")[[t + \"_z\" for t in s.TRAITS]].first().sort_index()\nprint(\"z-scored traits per participant the same:\", bool(np.allclose(tr.to_numpy(), ours.to_numpy())))\ndraws = s.rds_vectors(rb, 10000, 14)\nprint(\"first chain, post-warm-up means of the first 16 parameters (b_Intercept, slopes, sd, sigma):\",\n      [round(float(d[2000:].mean()), 2) for d in draws[:16]])\n''', [\"finding-beh-m1-priors\"])\n\n# ------------------------------------------------------------------ descriptives\nmd(r'''\n## sample-descriptives\n\n> Across the 43 participants, estimated synchrony averaged 68 (SD 20), enjoyment 59 (SD 21),\n> measured synchrony 85 (SD 8.8, on the 0 to 100 scale), complexity 0.06 (SD 0.02) and estimation\n> error 17 (SD 20).\n\nOver all dyad-video trials (Analysis.Rmd builds Supplementary Table 1 with `st(behav3)`, over the\ntrial rows); the stimulus variables also over the 40 videos.\n''')\n\ncode(r'''\ndesc = pd.DataFrame({\n    \"trials: mean\": [behav.ID.nunique(), behav.Similarity.mean(), behav.Enjoyment.mean(), behav.M_similarity.mean(), behav.M_entropy.mean(), behav.sim_dif.mean()],\n    \"trials: SD\": [np.nan, behav.Similarity.std(), behav.Enjoyment.std(), behav.M_similarity.std(), behav.M_entropy.std(), behav.sim_dif.std()],\n}, index=[\"participants\", \"estimated synchrony\", \"enjoyment\", \"measured synchrony x 100\", \"complexity\", \"estimation error\"])\nvid = raw[\"objective_measures.csv\"]\ndesc[\"40 videos: mean\"] = [np.nan, np.nan, np.nan, vid.M_similarity.mean() * 100, vid.M_entropy.mean(), np.nan]\ndesc[\"40 videos: SD\"] = [np.nan, np.nan, np.nan, vid.M_similarity.std() * 100, vid.M_entropy.std(), np.nan]\nprint(desc.round(4).to_string())\nexp = [(\"number of participants analysed\", behav.ID.nunique(), 43, 0),\n       (\"mean estimated synchrony\", behav.Similarity.mean(), 68, 6.8),\n       (\"mean enjoyment rating\", behav.Enjoyment.mean(), 59, 5.9),\n       (\"mean measured synchrony x 100 (trials)\", behav.M_similarity.mean(), 85, 8.5),\n       (\"mean measured synchrony x 100 (videos)\", vid.M_similarity.mean() * 100, 85, 8.5),\n       (\"mean complexity (trials)\", behav.M_entropy.mean(), 0.06, 0.006),\n       (\"mean complexity (videos)\", vid.M_entropy.mean(), 0.06, 0.006),\n       (\"mean estimation error\", behav.sim_dif.mean(), 17, 1.7),\n       (\"SD of estimation error\", behav.sim_dif.std(), 20, 2)]\nfor q, x, v, tol in exp:\n    print(f\"{q:42s} {x:9.4f}  expected {v} +/- {tol}: {'within' if within(x, v, tol) else 'OUTSIDE'}\")\nprint(\"unexpected SDs not in the claim's expected values: estimated synchrony %.1f (20), enjoyment %.1f (21), measured synchrony %.2f (8.8), complexity %.3f (0.02)\"\n      % (behav.Similarity.std(), behav.Enjoyment.std(), behav.M_similarity.std(), behav.M_entropy.std()))\n''', [\"claim:sample-descriptives\"])\n\n# ------------------------------------------------------------------ trait model\nmd(r'''\n## The trait model\n\nClaims underestimation-both-conditions, less-underestimation-performed,\nbody-competence-empathy-negative, self-esteem-autistic-trends, extraversion-body-perception-none\nand trait-slopes-no-condition-difference rest on one model (Results, \"Influence of embodiment\"):\n`sim_dif ~ 1 + trait_z * Condition (six traits) + (1|ID)`.\n\nReadings run, from the claims file and from Analysis.Rmd:\n\n- Priors: `fit`, those stored in the deposited `beh_m1.rds` (the fNIRS priors, above); `code`,\n  those Analysis.Rmd sets for the behavioural models; `default`, brms defaults (claims file O1\n  reading a); `sd_y`, normal(0, SD of the outcome) on the slopes (O1 reading b).\n- Rows: `trials` (Analysis.Rmd fits `behav3`, one row per trial), or `means`, one mean per\n  participant and condition (claims file reading b).\n- Slopes (O3): averaged over the two conditions (emmeans' default, Analysis.Rmd's\n  `emtrends(specs = ~trait_z)`), or in the performed condition.\n''')\n\ncode(r'''\nTRAIT_FORMULA = \"sim_dif ~ \" + \" + \".join(f\"{t}_z*C(Condition)\" for t in s.TRAITS)\nbehav_means = behav.groupby([\"ID\", \"Condition\"]).agg(sim_dif=(\"sim_dif\", \"mean\"), **{t + \"_z\": (t + \"_z\", \"first\") for t in s.TRAITS}).reset_index()\n\ndef trait_fit(prior, rows, seed, draws=2000):\n    d = behav if rows == \"trials\" else behav_means\n    kind = {\"fit\": \"code_brain\"}.get(prior, prior)\n    pr = s.priors(\"code\", d.sim_dif, \"brain\") if prior == \"fit\" else s.priors(prior, d.sim_dif, \"behaviour\")\n    f = s.Fit(TRAIT_FORMULA, d, pr, seed=seed, draws=draws)\n    out = {\"prior\": prior, \"rows\": rows, \"n\": len(f.data), \"max_rhat\": max(f.rhat.values()), \"divergent\": f.divergences}\n    em, D = f.emmeans([\"Condition\"])\n    for _, r in em.iterrows():\n        out[f\"emm {r.level}\"] = r\n    out[\"contrast P-U\"] = s.contrast_pairs(D, list(em.level)).iloc[0]\n    for t in s.TRAITS:\n        out[f\"{t} avg\"] = f.emtrends(t + \"_z\", [])[0].iloc[0]\n        tc, Dt = f.emtrends(t + \"_z\", [\"Condition\"])\n        out[f\"{t} performed\"] = tc.iloc[0]\n        out[f\"{t} unknown\"] = tc.iloc[1]\n        out[f\"{t} P-U\"] = s.contrast_pairs(Dt, list(tc.level)).iloc[0]\n    out[\"sigma\"] = float(np.mean(f.samples[\"sigma\"])); out[\"sd\"] = float(np.mean(f.samples[\"sd\"]))\n    return out\n\ndef show(res, keys):\n    rows = []\n    for r in res:\n        row = {\"prior\": r[\"prior\"], \"rows\": r[\"rows\"]}\n        for k in keys:\n            e = r[k]\n            row[k] = f\"{e['median']:.2f} [{e['lower']:.2f}, {e['upper']:.2f}]\"\n        rows.append(row)\n    return pd.DataFrame(rows)\n\nt0 = time.time()\nseed_t = seed_of(\"underestimation-both-conditions\")\ntrait_readings = []\nfor i, (prior, rows) in enumerate([(p, r) for p in [\"fit\", \"code\", \"default\", \"sd_y\"] for r in [\"trials\", \"means\"]]):\n    trait_readings.append(trait_fit(prior, rows, seed_t + 1 + i))\nprint(f\"8 fits in {time.time() - t0:.0f} s\")\nprint(pd.DataFrame([{k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items() if not isinstance(v, pd.Series)} for r in trait_readings]).to_string(index=False))\n''')\n\n# underestimation-both-conditions\nmd(r'''\n## underestimation-both-conditions\n\n> Observers underestimated synchrony for both performed movements (estimate 14.40, 95% HPD 12.10\n> to 16.80) and unknown movements (19.10, HPD 16.80 to 21.40).\n\nCondition means from `emmeans(~Condition)` at the trait means, posterior median and 95% HPD.\nReproduced when both HPDs lie above 0 and both estimates are within tolerance (2.40, 2.30) under a\nprior reading.\n''')\n\ncode(r'''\nprint(show(trait_readings, [\"emm Performed\", \"emm Unknown\"]).to_string(index=False))\ndef judge_under(r):\n    p, u = r[\"emm Performed\"], r[\"emm Unknown\"]\n    pos = p[\"lower\"] > 0 and u[\"lower\"] > 0\n    tol = within(p[\"median\"], 14.40, 2.40) and within(u[\"median\"], 19.10, 2.30)\n    return \"reproduced\" if pos and tol else (\"partially_reproduced\" if pos else \"not_reproduced\")\nfor r in trait_readings:\n    print(r[\"prior\"], r[\"rows\"], \"->\", judge_under(r))\n''', [\"claim:underestimation-both-conditions\"])\n\ncode(r'''\nclaim = \"underestimation-both-conditions\"\nseeds = []\nfor off in SEED_OFFSETS:\n    r = trait_fit(\"fit\", \"trials\", seed_of(claim) + off)\n    seeds.append(r)\n    print(f\"seed +{off}: performed {r['emm Performed']['median']:.2f} [{r['emm Performed']['lower']:.2f}, {r['emm Performed']['upper']:.2f}], \"\n          f\"unknown {r['emm Unknown']['median']:.2f} [{r['emm Unknown']['lower']:.2f}, {r['emm Unknown']['upper']:.2f}] -> {judge_under(r)}\")\ntrait_main = seeds[0]\n''', [\"claim:underestimation-both-conditions\"])\n\n# less-underestimation-performed\nmd(r'''\n## less-underestimation-performed\n\n> Underestimation was larger for unknown than for performed movements (performed minus unknown\n> contrast -4.72, 95% HPD -5.93 to -3.55).\n\nThe emmeans contrast performed minus unknown. Reproduced when the HPD lies below 0 and the estimate\nis within 1.21 of -4.72 under a prior reading.\n''')\n\ncode(r'''\nprint(show(trait_readings, [\"contrast P-U\"]).to_string(index=False))\ndef judge_less(r):\n    c = r[\"contrast P-U\"]\n    neg_ = c[\"upper\"] < 0\n    return \"reproduced\" if neg_ and within(c[\"median\"], -4.72, 1.21) else (\"partially_reproduced\" if neg_ else \"not_reproduced\")\nfor r in trait_readings:\n    print(r[\"prior\"], r[\"rows\"], \"->\", judge_less(r))\nclaim = \"less-underestimation-performed\"\nfor off in SEED_OFFSETS:\n    r = trait_fit(\"fit\", \"trials\", seed_of(claim) + off)\n    c = r[\"contrast P-U\"]\n    print(f\"seed +{off}: {c['median']:.2f} [{c['lower']:.2f}, {c['upper']:.2f}] -> {judge_less(r)}\")\n''', [\"claim:less-underestimation-performed\"])\n\n# body competence & empathy\nmd(r'''\n## body-competence-empathy-negative\n\n> Higher body competence (slope -2.27, 95% HPD -4.36 to -0.05) and higher empathy (-2.25, HPD\n> -4.42 to -0.09) went with less underestimation of synchrony.\n\nSlopes from emtrends, averaged over conditions or in the performed condition (O3). Reproduced when,\nunder a reading, both HPDs lie below 0 and both estimates are within tolerance (2.22, 2.17).\n''')\n\ncode(r'''\nprint(show(trait_readings, [\"bcq avg\", \"iri avg\", \"bcq performed\", \"iri performed\"]).to_string(index=False))\ndef judge_bi(r, how):\n    a, e = r[f\"bcq {how}\"], r[f\"iri {how}\"]\n    ok = [a[\"upper\"] < 0 and within(a[\"median\"], -2.27, 2.22), e[\"upper\"] < 0 and within(e[\"median\"], -2.25, 2.17)]\n    return \"reproduced\" if all(ok) else (\"partially_reproduced\" if any(ok) else \"not_reproduced\")\nfor r in trait_readings:\n    print(r[\"prior\"], r[\"rows\"], \"averaged ->\", judge_bi(r, \"avg\"), \"; performed ->\", judge_bi(r, \"performed\"))\nclaim = \"body-competence-empathy-negative\"\nfor off in SEED_OFFSETS:\n    r = trait_fit(\"fit\", \"trials\", seed_of(claim) + off)\n    print(f\"seed +{off}: body competence {r['bcq avg']['median']:.2f} [{r['bcq avg']['lower']:.2f}, {r['bcq avg']['upper']:.2f}], \"\n          f\"empathy {r['iri avg']['median']:.2f} [{r['iri avg']['lower']:.2f}, {r['iri avg']['upper']:.2f}] -> {judge_bi(r, 'avg')}\")\n''', [\"claim:body-competence-empathy-negative\"])\n\n# self-esteem / autistic traits\nmd(r'''\n## self-esteem-autistic-trends\n\n> Higher self-esteem (slope 1.76, 95% HPD -0.44 to 3.99) and more autistic traits (1.66, HPD -0.83\n> to 3.98) showed trends towards greater underestimation.\n\nReproduced when, under a reading, both estimates are positive and within tolerance (2.23, 2.49) and\nboth 95% HPDs include 0; partially reproduced when this holds for one. The trend rule (O2) is\nreported under its three readings: (a) the share of the HPD across 0 under 10% (Analysis.Rmd's\n`overlap` rule), (b) the 89% HPD excludes 0, (c) the opposite-sign posterior mass under 10%.\n''')\n\ncode(r'''\nprint(show(trait_readings, [\"selfEsteem avg\", \"cati avg\", \"selfEsteem performed\", \"cati performed\"]).to_string(index=False))\ndef judge_sc(r, how):\n    a, c = r[f\"selfEsteem {how}\"], r[f\"cati {how}\"]\n    ok = [a[\"median\"] > 0 and within(a[\"median\"], 1.76, 2.23) and a[\"lower\"] <= 0 <= a[\"upper\"],\n          c[\"median\"] > 0 and within(c[\"median\"], 1.66, 2.49) and c[\"lower\"] <= 0 <= c[\"upper\"]]\n    return (\"reproduced\" if all(ok) else (\"partially_reproduced\" if any(ok) else \"not_reproduced\")), ok\nfor r in trait_readings:\n    for how in [\"avg\", \"performed\"]:\n        o, ok = judge_sc(r, how)\n        tr = {t: (r[f\"{t} {how}\"][\"trend_a\"], r[f\"{t} {how}\"][\"trend_b\"], r[f\"{t} {how}\"][\"trend_c\"], round(r[f\"{t} {how}\"][\"p_opposite\"], 3)) for t in [\"selfEsteem\", \"cati\"]}\n        print(f\"{r['prior']:8s} {r['rows']:7s} {how:9s} -> {o:22s} (self-esteem, autistic traits hold: {ok}); trend a/b/c and opposite-sign mass: {tr}\")\nclaim = \"self-esteem-autistic-trends\"\nfor off in SEED_OFFSETS:\n    r = trait_fit(\"fit\", \"trials\", seed_of(claim) + off)\n    print(f\"seed +{off}: self-esteem {r['selfEsteem avg']['median']:.2f} [{r['selfEsteem avg']['lower']:.2f}, {r['selfEsteem avg']['upper']:.2f}], \"\n          f\"autistic traits {r['cati avg']['median']:.2f} [{r['cati avg']['lower']:.2f}, {r['cati avg']['upper']:.2f}] -> {judge_sc(r, 'avg')[0]}\")\n''', [\"claim:self-esteem-autistic-trends\"])\n\n# extraversion / bpq\nmd(r'''\n## extraversion-body-perception-none\n\n> Extraversion (slope -0.10, 95% HPD -2.25 to 2.14) and body perception (1.16, HPD -1.02 to 3.27)\n> were not associated with estimation error.\n\nA claim of absence, judged as the criterion says on the trait model with brms default priors,\nslopes averaged over conditions. Rows: trials, as Analysis.Rmd fits them (the criterion leaves the\nrows to the model of underestimation-both-conditions). Reproduced when both 95% HPDs include 0.\nThe other readings are shown as variants.\n''')\n\ncode(r'''\nprint(show(trait_readings, [\"extraversion avg\", \"bpq avg\"]).to_string(index=False))\ndef judge_eb(r):\n    e, p = r[\"extraversion avg\"], r[\"bpq avg\"]\n    return \"reproduced\" if (e[\"lower\"] <= 0 <= e[\"upper\"]) and (p[\"lower\"] <= 0 <= p[\"upper\"]) else \"not_reproduced\"\nfor r in trait_readings:\n    print(r[\"prior\"], r[\"rows\"], \"->\", judge_eb(r))\nclaim = \"extraversion-body-perception-none\"\nfor off in SEED_OFFSETS:\n    r = trait_fit(\"default\", \"trials\", seed_of(claim) + off)\n    print(f\"seed +{off} (default priors, trials): extraversion {r['extraversion avg']['median']:.2f} [{r['extraversion avg']['lower']:.2f}, {r['extraversion avg']['upper']:.2f}], \"\n          f\"body perception {r['bpq avg']['median']:.2f} [{r['bpq avg']['lower']:.2f}, {r['bpq avg']['upper']:.2f}] -> {judge_eb(r)}\")\n''', [\"claim:extraversion-body-perception-none\"])\n\n# trait slopes no condition difference\nmd(r'''\n## trait-slopes-no-condition-difference\n\n> No trait's association with estimation error differed between performed and unknown movements.\n\nA claim of absence: for each trait the emtrends contrast of slopes, performed minus unknown, with\nbrms default priors (trials). Reproduced when all six HPDs include 0.\n''')\n\ncode(r'''\nprint(show(trait_readings, [f\"{t} P-U\" for t in s.TRAITS]).to_string(index=False))\ndef judge_tc(r):\n    return \"reproduced\" if all(r[f\"{t} P-U\"][\"lower\"] <= 0 <= r[f\"{t} P-U\"][\"upper\"] for t in s.TRAITS) else \"not_reproduced\"\nfor r in trait_readings:\n    print(r[\"prior\"], r[\"rows\"], \"->\", judge_tc(r))\nclaim = \"trait-slopes-no-condition-difference\"\nfor off in SEED_OFFSETS:\n    r = trait_fit(\"default\", \"trials\", seed_of(claim) + off)\n    print(f\"seed +{off}:\", {t: f\"{r[t + ' P-U']['median']:.2f} [{r[t + ' P-U']['lower']:.2f}, {r[t + ' P-U']['upper']:.2f}]\" for t in s.TRAITS}, \"->\", judge_tc(r))\n''', [\"claim:trait-slopes-no-condition-difference\"])\n\n# ------------------------------------------------------------------ enjoyment and complexity\nmd(r'''\n## enjoyment-negative\n\n> Higher enjoyment went with less underestimation (slope -0.40, 95% HPD -0.46 to -0.36), with no\n> substantial difference in this slope between unknown and performed movements (0.052, HPD -0.01 to\n> 0.11).\n\nAnalysis.Rmd fits reading (a) of the criterion, `sim_dif ~ 1 + Enjoyment * Condition + (1|ID)` on\ntrials, enjoyment in raw units, with the behavioural priors (stored in enj_m1.rds as such); its\ncontrast is `pairs(emtrends(~Condition))`, performed minus unknown. Readings run: model (a) or (b)\n(enjoyment * condition added to the trait model), raw or z-scored enjoyment, priors code, default\nand sd_y. Reproduced when, under one reading, the slope HPD lies below 0 with the estimate within\n0.06 of -0.40, and the contrast HPD includes 0.\n''')\n\ncode(r'''\ndef cov_fit(var, model, scale, prior, seed, draws=2000):\n    d = behav.copy()\n    if scale == \"z\":\n        d[var] = s.zscore(d[var])\n    form = f\"sim_dif ~ {var}*C(Condition)\" + (\"\" if model == \"a\" else \" + \" + TRAIT_FORMULA.split(\"~\")[1])\n    f = s.Fit(form, d, s.priors(prior, d.sim_dif, \"behaviour\"), seed=seed, draws=draws)\n    slope = f.emtrends(var, [])[0].iloc[0]\n    tc, Dt = f.emtrends(var, [\"Condition\"])\n    con = s.contrast_pairs(Dt, list(tc.level)).iloc[0]\n    return {\"model\": model, \"scale\": scale, \"prior\": prior, \"slope\": slope, \"performed\": tc.iloc[0], \"unknown\": tc.iloc[1], \"contrast\": con,\n            \"max_rhat\": max(f.rhat.values()), \"divergent\": f.divergences}\n\ndef show_cov(res):\n    return pd.DataFrame([{\"model\": r[\"model\"], \"scale\": r[\"scale\"], \"prior\": r[\"prior\"],\n                          **{k: f\"{r[k]['median']:.3f} [{r[k]['lower']:.3f}, {r[k]['upper']:.3f}]\" for k in [\"slope\", \"performed\", \"unknown\", \"contrast\"]},\n                          \"max_rhat\": round(r[\"max_rhat\"], 3)} for r in res])\n\ndef judge_cov(r, v, tol):\n    sl, c = r[\"slope\"], r[\"contrast\"]\n    ok_slope = sl[\"upper\"] < 0 and (within(sl[\"median\"], v, tol) if r[\"scale\"] == \"raw\" else True)\n    ok_con = c[\"lower\"] <= 0 <= c[\"upper\"]\n    return (\"reproduced\" if ok_slope and ok_con else (\"partially_reproduced\" if ok_slope or ok_con else \"not_reproduced\")), ok_slope, ok_con\n\nclaim = \"enjoyment-negative\"\nt0 = time.time()\nenj = [cov_fit(\"Enjoyment\", m, sc, p, seed_of(claim) + 1 + i)\n       for i, (m, sc, p) in enumerate([(m, sc, p) for m in \"ab\" for sc in [\"raw\", \"z\"] for p in [\"code\", \"default\", \"sd_y\"]])]\nprint(f\"{len(enj)} fits in {time.time() - t0:.0f} s\")\nprint(show_cov(enj).to_string(index=False))\nfor r in enj:\n    print(r[\"model\"], r[\"scale\"], r[\"prior\"], \"->\", judge_cov(r, -0.40, 0.06))\n''', [\"claim:enjoyment-negative\"])\n\ncode(r'''\nfor off in SEED_OFFSETS:\n    r = cov_fit(\"Enjoyment\", \"a\", \"raw\", \"code\", seed_of(claim) + off)\n    print(f\"seed +{off} (Analysis.Rmd reading): slope {r['slope']['median']:.3f} [{r['slope']['lower']:.3f}, {r['slope']['upper']:.3f}], \"\n          f\"contrast P-U {r['contrast']['median']:.3f} [{r['contrast']['lower']:.3f}, {r['contrast']['upper']:.3f}] -> {judge_cov(r, -0.40, 0.06)[0]}\")\n''', [\"claim:enjoyment-negative\"])\n\nmd(r'''\n## complexity-negative\n\n> More complex movement sequences went with less underestimation (slope -35.60, 95% HPD -54.70 to\n> -16.70), with no substantial difference in this slope between performed and unknown movements\n> (12.70, HPD -5.49 to 31.80).\n\nAnalysis.Rmd fits reading (a), `sim_dif ~ 1 + M_entropy * Condition + (1|ID)`, with raw sample\nentropy (reading i) and the behavioural priors. Readings as for enjoyment; tolerance 19.10 on the\nraw slope, the sign only under z-scoring.\n''')\n\ncode(r'''\nclaim = \"complexity-negative\"\nt0 = time.time()\ncpx = [cov_fit(\"M_entropy\", m, sc, p, seed_of(claim) + 1 + i)\n       for i, (m, sc, p) in enumerate([(m, sc, p) for m in \"ab\" for sc in [\"raw\", \"z\"] for p in [\"code\", \"default\", \"sd_y\"]])]\nprint(f\"{len(cpx)} fits in {time.time() - t0:.0f} s\")\nprint(show_cov(cpx).to_string(index=False))\nfor r in cpx:\n    print(r[\"model\"], r[\"scale\"], r[\"prior\"], \"->\", judge_cov(r, -35.60, 19.10))\nfor off in SEED_OFFSETS:\n    r = cov_fit(\"M_entropy\", \"a\", \"raw\", \"code\", seed_of(claim) + off)\n    print(f\"seed +{off} (Analysis.Rmd reading): slope {r['slope']['median']:.2f} [{r['slope']['lower']:.2f}, {r['slope']['upper']:.2f}], \"\n          f\"contrast P-U {r['contrast']['median']:.2f} [{r['contrast']['lower']:.2f}, {r['contrast']['upper']:.2f}] -> {judge_cov(r, -35.60, 19.10)[0]}\")\n''', [\"claim:complexity-negative\"])\n\n# ------------------------------------------------------------------ recognition\nmd(r'''\n## recognition-none\n\n> Recognition of a sequence as performed or unknown was not associated with estimation error\n> (slope -2.96, 95% HPD -10.60 to 4.77).\n\nA claim of absence, judged with brms default priors (criterion). Readings: the claims file's (a)\ncorrect recognition per trial or (b) the response \"performed\" per trial, taken here from the\ntrial column `Accuracy` (correct, by its name) and its complement in the unknown condition; model\n(1) alone or (2) added to the trait model. Analysis.Rmd's reading, `sim_dif ~ 1 + Accuracy_M *\nCondition + (1|ID), sigma ~ Condition` with `Accuracy_M` the per-condition rate of\naccuracy_rates.csv, is run too, with default and with the script's priors. Reproduced when the HPD\nincludes 0 under the reading whose estimate is nearest -2.96.\n''')\n\ncode(r'''\nclaim = \"recognition-none\"\ndef rec_fit(var, model, prior, seed, sigma_cond=False, draws=2000):\n    form = f\"sim_dif ~ {var}*C(Condition)\" + (\"\" if model == 1 else \" + \" + TRAIT_FORMULA.split(\"~\")[1])\n    f = s.Fit(form, behav, s.priors(prior, behav.sim_dif, \"behaviour\"), seed=seed, draws=draws,\n              sigma_formula=\"~ C(Condition)\" if sigma_cond else None)\n    sl = f.emtrends(var, [])[0].iloc[0]\n    return {\"reading\": f\"{var}, model {model}, {prior}\" + (\", sigma ~ Condition\" if sigma_cond else \"\"), **{k: sl[k] for k in [\"median\", \"lower\", \"upper\"]},\n            \"includes_0\": sl[\"lower\"] <= 0 <= sl[\"upper\"], \"max_rhat\": max(f.rhat.values()), \"divergent\": f.divergences}\nspecs = [(\"Accuracy_M\", 1, \"default\", True), (\"Accuracy_M\", 1, \"code\", True),\n         (\"Accuracy_trial\", 1, \"default\", False), (\"said_performed\", 1, \"default\", False),\n         (\"Accuracy_trial\", 2, \"default\", False), (\"said_performed\", 2, \"default\", False)]\nt0 = time.time()\nrec = pd.DataFrame([rec_fit(v, m, p, seed_of(claim) + 1 + i, sc) for i, (v, m, p, sc) in enumerate(specs)])\nprint(f\"{len(rec)} fits in {time.time() - t0:.0f} s\")\nrec[\"distance to -2.96\"] = (rec[\"median\"] + 2.96).abs()\nprint(rec.round(3).to_string(index=False))\nnearest = rec.loc[rec[\"distance to -2.96\"].idxmin()]\nprint(\"reading nearest -2.96:\", nearest.reading, \"; HPD includes 0:\", nearest.includes_0)\n''', [\"claim:recognition-none\"])\n\ncode(r'''\nbest = specs[int(rec[\"distance to -2.96\"].idxmin())]\nfor off in SEED_OFFSETS:\n    r = rec_fit(*best[:3], seed_of(claim) + off, best[3])\n    print(f\"seed +{off} ({r['reading']}): {r['median']:.2f} [{r['lower']:.2f}, {r['upper']:.2f}], includes 0: {r['includes_0']}\")\n''', [\"claim:recognition-none\"])\n\n# ------------------------------------------------------------------ brain\nmd(r'''\n## The brain model\n\nClaims brain-aggregated-ipl-trends to body-competence-moderation rest on the model of the Results\n(\"Estimation of movement synchrony and associated patterns of cortical activation\"),\n`HbO-HbR ~ 1 + Condition * ROI * mean estimation error + recognition rate + mean enjoyment + (1|ID)`.\nAnalysis.Rmd fits it as `dif ~ 1 + Condition * ROI * sim_dif_M + Accuracy_M * Condition +\nEnjoyment_M * Condition + (1|ID)` (recognition and enjoyment each interacting with condition, which\nthe paper's formula does not show) on `data.neg`, the rows whose HbO and HbR estimates have\nopposite signs, with the fNIRS priors, and estimation error per participant and condition in raw\nunits. That is the main reading here. The claims file's readings are run in every combination:\nerror (cond) per participant and condition or (pooled) over both; raw or z-scored; recognition\n(given) the rates of accuracy_rates.csv as Analysis.Rmd uses them or (correct) the share correct\n(1 minus unknown_rate in the unknown condition, reading the rates as shares of \"performed\"\nresponses); rows (opposite) or (all); priors fit (the script's and the deposited fit's), default,\nsd_y. 48 fits.\n''')\n\ncode(r'''\nBRAIN_FORMULA = \"dif ~ C(Condition)*ROI*err + rec*C(Condition) + Enjoyment_M*C(Condition)\"\nEXP_ERR_PRED = [\"LIFG\", \"LSTG\", \"RMC\", \"RIPL\"]\ndef brain_data(err=\"cond\", scale=\"raw\", recog=\"given\", rows=\"opposite\"):\n    d = (brain_all[brain_all.opposite] if rows == \"opposite\" else brain_all).copy().reset_index(drop=True)\n    d[\"err\"] = d[\"sim_dif_M\"] if err == \"cond\" else d[\"sim_dif_P\"]\n    if scale == \"z\":\n        d[\"err\"] = s.zscore(d[\"err\"])\n    d[\"rec\"] = d[\"Accuracy_M\"] if recog == \"given\" else d[\"correct_rate\"]\n    return d\n\ndef brain_fit(err=\"cond\", scale=\"raw\", recog=\"given\", rows=\"opposite\", prior=\"code\", seed=0, draws=2000, inverted=False):\n    d = brain_data(err, scale, recog, rows)\n    f = s.Fit(BRAIN_FORMULA, d, s.priors(prior, d.dif, \"brain\"), seed=seed, draws=draws)\n    agg = f.emtrends(\"err\", [\"ROI\"])[0].set_index(\"level\")\n    byc, D = f.emtrends(\"err\", [\"Condition\", \"ROI\"])\n    byc = byc.set_index(\"level\")\n    con = pd.DataFrame([{\"level\": roi, **s.summary(D[:, list(byc.index).index(f\"Performed|{roi}\")] - D[:, list(byc.index).index(f\"Unknown|{roi}\")])} for roi in s.ROIS]).set_index(\"level\")\n    out = {\"err\": err, \"scale\": scale, \"recog\": recog, \"rows\": rows, \"prior\": prior, \"n\": len(f.data),\n           \"agg\": agg, \"perf\": byc.loc[[f\"Performed|{r}\" for r in s.ROIS]].set_axis(s.ROIS), \"unk\": byc.loc[[f\"Unknown|{r}\" for r in s.ROIS]].set_axis(s.ROIS),\n           \"con\": con, \"max_rhat\": max(f.rhat.values()), \"divergent\": f.divergences}\n    if inverted:\n        perf_rows = d[d.Condition == \"Performed\"]\n        xmax = float(perf_rows.err.max())\n        zero = 0.0 if scale == \"raw\" else float((0 - brain_data(err, \"raw\", recog, rows)[\"err\"].mean()) / brain_data(err, \"raw\", recog, rows)[\"err\"].std())\n        preds = {}\n        for name, x in [(\"largest error\", xmax), (\"zero error\", zero)]:\n            em = f.emmeans([\"Condition\", \"ROI\"], at={\"err\": x})[0].set_index(\"level\")\n            preds[name] = em.loc[[f\"Performed|{r}\" for r in EXP_ERR_PRED]].set_axis(EXP_ERR_PRED)\n        out[\"pred\"] = preds; out[\"xmax\"] = xmax\n    return out\n\ndef fmt(e):\n    return f\"{e['median']:.3f} [{e['lower']:.3f}, {e['upper']:.3f}]\"\n\ncombos = [(e, sc, rc, rw, p) for e in [\"cond\", \"pooled\"] for sc in [\"raw\", \"z\"] for rc in [\"given\", \"correct\"] for rw in [\"opposite\", \"all\"] for p in [\"code\", \"default\", \"sd_y\"]]\nseed_b = seed_of(\"brain-aggregated-ipl-trends\")\nt0 = time.time()\nbrain_readings = [brain_fit(*c, seed=seed_b + 1 + i, draws=1000) for i, c in enumerate(combos)]\nprint(f\"{len(brain_readings)} fits in {time.time() - t0:.0f} s; rows per reading: opposite {brain_readings[0]['n']}, all {brain_readings[3]['n']}\")\nprint(\"largest R-hat over all fits: %.3f; divergent transitions: %d\" % (max(r[\"max_rhat\"] for r in brain_readings), sum(r[\"divergent\"] for r in brain_readings)))\n''')\n\nmd(r'''\n## brain-aggregated-ipl-trends\n\n> With performed and unknown conditions together, estimation error showed only trends of a negative\n> association with activation, over left IPL (-0.09, 95% HPD -0.19 to 0.01) and right IPL (-0.10,\n> HPD -0.21 to 0.00); no ROI showed a substantial association.\n\nSlopes per ROI from emtrends averaged over conditions. Reproduced when, under a combination of\nreadings, no ROI has a 95% HPD excluding 0 and both IPL estimates are negative, within tolerance\n(0.10, 0.11; raw error only) and meet the trend rule (O2; Analysis.Rmd's rule is reading a).\n''')\n\ncode(r'''\ndef judge_agg(r, rule=\"trend_a\"):\n    a = r[\"agg\"]\n    none_sub = not a.substantial.any()\n    ipl = []\n    for roi, v, tol in [(\"LIPL\", -0.09, 0.10), (\"RIPL\", -0.10, 0.11)]:\n        e = a.loc[roi]\n        ipl.append(e[\"median\"] < 0 and (within(e[\"median\"], v, tol) if r[\"scale\"] == \"raw\" else True) and bool(e[rule]))\n    if none_sub and all(ipl):\n        return \"reproduced\"\n    if none_sub and any(ipl):\n        return \"partially_reproduced\"\n    return \"not_reproduced\"\n\nrows = []\nfor r in brain_readings:\n    a = r[\"agg\"]\n    rows.append({\"err\": r[\"err\"], \"scale\": r[\"scale\"], \"recog\": r[\"recog\"], \"rows\": r[\"rows\"], \"prior\": r[\"prior\"],\n                 \"LIPL\": fmt(a.loc[\"LIPL\"]), \"RIPL\": fmt(a.loc[\"RIPL\"]), \"substantial ROIs\": \",\".join(a.index[a.substantial]) or \"-\",\n                 \"trend a\": \",\".join(a.index[a.trend_a]) or \"-\", \"rule a\": judge_agg(r, \"trend_a\"), \"rule b\": judge_agg(r, \"trend_b\"), \"rule c\": judge_agg(r, \"trend_c\")})\ntab = pd.DataFrame(rows)\nprint(tab.to_string(index=False))\nprint(\"\\noutcomes over the 48 combinations (trend rule a):\", tab[\"rule a\"].value_counts().to_dict())\n''', [\"claim:brain-aggregated-ipl-trends\"])\n\ncode(r'''\nclaim = \"brain-aggregated-ipl-trends\"\nbrain_main = {}\nfor off in SEED_OFFSETS:\n    r = brain_fit(seed=seed_of(claim) + off, inverted=False)\n    brain_main.setdefault(claim, r)\n    a = r[\"agg\"]\n    print(f\"seed +{off} (Analysis.Rmd reading): LIPL {fmt(a.loc['LIPL'])} trend a/b/c {bool(a.loc['LIPL'].trend_a)}/{bool(a.loc['LIPL'].trend_b)}/{bool(a.loc['LIPL'].trend_c)}; \"\n          f\"RIPL {fmt(a.loc['RIPL'])} trend a/b/c {bool(a.loc['RIPL'].trend_a)}/{bool(a.loc['RIPL'].trend_b)}/{bool(a.loc['RIPL'].trend_c)}; \"\n          f\"substantial: {list(a.index[a.substantial])} -> {judge_agg(r)}\")\nprint(\"\\nAll 12 ROIs, aggregated (claim's seed):\")\nprint(brain_main[claim][\"agg\"][[\"median\", \"lower\", \"upper\", \"substantial\", \"trend_a\", \"trend_b\", \"trend_c\", \"p_opposite\"]].round(3).to_string())\n''', [\"claim:brain-aggregated-ipl-trends\"])\n\nmd(r'''\n## brain-performed-negative\n\n> For performed movements, activation in left IFG and STG and right MC and IPL was substantially\n> negatively associated with estimation error, with trends in left PMC, MC and IPL and right MFG.\n\nPer ROI the slope within the performed condition. Reproduced when, under a combination of readings,\nthe four named ROIs have HPDs below 0; partially when two or three do. The trend ROIs are reported\nagainst the trend rule.\n''')\n\ncode(r'''\nNAMED = [\"LIFG\", \"LSTG\", \"RMC\", \"RIPL\"]; TRENDS = [\"LPMC\", \"LMC\", \"LIPL\", \"RMFG\"]\ndef judge_perf(r):\n    k = int(sum(r[\"perf\"].loc[x, \"upper\"] < 0 for x in NAMED))\n    return \"reproduced\" if k == 4 else (\"partially_reproduced\" if k >= 2 else \"not_reproduced\"), k\nrows = []\nfor r in brain_readings:\n    p = r[\"perf\"]\n    o, k = judge_perf(r)\n    rows.append({\"err\": r[\"err\"], \"scale\": r[\"scale\"], \"recog\": r[\"recog\"], \"rows\": r[\"rows\"], \"prior\": r[\"prior\"],\n                 \"named below 0\": k, \"substantial ROIs\": \",\".join(p.index[p.upper < 0]) or \"-\", \"trend a\": \",\".join(p.index[p.trend_a]) or \"-\", \"outcome\": o})\ntab = pd.DataFrame(rows)\nprint(tab.to_string(index=False))\nprint(\"\\noutcomes over the 48 combinations:\", tab.outcome.value_counts().to_dict())\nclaim = \"brain-performed-negative\"\nfor off in SEED_OFFSETS:\n    r = brain_fit(seed=seed_of(claim) + off)\n    brain_main.setdefault(claim, r)\n    p = r[\"perf\"]\n    print(f\"seed +{off}: \" + \"; \".join(f\"{x} {fmt(p.loc[x])}\" for x in NAMED) + f\" -> {judge_perf(r)[0]}; trend ROIs (rule a): {list(p.index[p.trend_a])}\")\nprint(\"\\nAll 12 ROIs, performed (claim's seed):\")\nprint(brain_main[claim][\"perf\"][[\"median\", \"lower\", \"upper\", \"substantial\", \"trend_a\", \"trend_b\", \"trend_c\"]].round(3).to_string())\n''', [\"claim:brain-performed-negative\"])\n\nmd(r'''\n## brain-unknown-none\n\n> For unknown movements, no ROI showed an association between activation and estimation error.\n\nA claim of absence: per ROI the slope within the unknown condition, under the combination used for\nbrain-performed-negative (Analysis.Rmd's). Reproduced when all 12 HPDs include 0.\n''')\n\ncode(r'''\ndef judge_unk(r):\n    return \"reproduced\" if not r[\"unk\"].substantial.any() else \"not_reproduced\"\nprint(\"over the 48 combinations:\", pd.Series([judge_unk(r) for r in brain_readings]).value_counts().to_dict())\nclaim = \"brain-unknown-none\"\nfor off in SEED_OFFSETS:\n    r = brain_fit(seed=seed_of(claim) + off)\n    brain_main.setdefault(claim, r)\n    u = r[\"unk\"]\n    print(f\"seed +{off}: substantial ROIs {list(u.index[u.substantial])}; largest |median| {u['median'].abs().max():.3f} -> {judge_unk(r)}\")\nprint(brain_main[claim][\"unk\"][[\"median\", \"lower\", \"upper\", \"substantial\"]].round(3).to_string())\n''', [\"claim:brain-unknown-none\"])\n\nmd(r'''\n## brain-contrast-performed-unknown\n\n> Associations between activation and estimation error were more negative for performed than\n> unknown movements in left IFG (-0.21, 95% HPD -0.33 to -0.09), left MFG (-0.17, HPD -0.30 to\n> -0.03), left STG (-0.21, HPD -0.38 to -0.05) and right MC (-0.15, HPD -0.28 to -0.01).\n\nPer ROI the contrast of slopes, performed minus unknown (Analysis.Rmd's `contrast()` with one\nvector per ROI). Reproduced when, under a combination, the four ROIs have HPDs below 0 with\nestimates in tolerance and the other eight include 0; partially when at least two of the four do.\n''')\n\ncode(r'''\nFOUR = {\"LIFG\": (-0.21, 0.12), \"LMFG\": (-0.17, 0.14), \"LSTG\": (-0.21, 0.17), \"RMC\": (-0.15, 0.14)}\ndef judge_con(r):\n    c = r[\"con\"]\n    ok = [c.loc[x, \"upper\"] < 0 and (within(c.loc[x, \"median\"], v, t) if r[\"scale\"] == \"raw\" else True) for x, (v, t) in FOUR.items()]\n    others_zero = all(c.loc[x, \"lower\"] <= 0 <= c.loc[x, \"upper\"] for x in s.ROIS if x not in FOUR)\n    if all(ok) and others_zero:\n        return \"reproduced\", sum(ok), others_zero\n    return (\"partially_reproduced\" if sum(ok) >= 2 else \"not_reproduced\"), sum(ok), others_zero\nrows = []\nfor r in brain_readings:\n    o, k, z = judge_con(r)\n    c = r[\"con\"]\n    rows.append({\"err\": r[\"err\"], \"scale\": r[\"scale\"], \"recog\": r[\"recog\"], \"rows\": r[\"rows\"], \"prior\": r[\"prior\"],\n                 \"four meeting\": k, \"other eight include 0\": z, \"substantial\": \",\".join(c.index[c.substantial]) or \"-\", \"outcome\": o})\ntab = pd.DataFrame(rows)\nprint(tab.to_string(index=False))\nprint(\"\\noutcomes over the 48 combinations:\", tab.outcome.value_counts().to_dict())\nclaim = \"brain-contrast-performed-unknown\"\nfor off in SEED_OFFSETS:\n    r = brain_fit(seed=seed_of(claim) + off)\n    brain_main.setdefault(claim, r)\n    c = r[\"con\"]\n    print(f\"seed +{off}: \" + \"; \".join(f\"{x} {fmt(c.loc[x])}\" for x in FOUR) + f\"; substantial {list(c.index[c.substantial])} -> {judge_con(r)[0]}\")\nprint(brain_main[claim][\"con\"][[\"median\", \"lower\", \"upper\", \"substantial\", \"trend_a\"]].round(3).to_string())\n''', [\"claim:brain-contrast-performed-unknown\"])\n\nmd(r'''\n## brain-inverted-responses\n\n> Participants who underestimated synchrony most showed inverted (negative HbO-HbR) haemodynamic\n> responses to performed movements, while those who estimated correctly showed responses near zero\n> or positive.\n\nFrom the brain model (Analysis.Rmd's reading), in the performed condition and the four ROIs of\nbrain-performed-negative, the predicted HbO-HbR (other predictors at their means, population\nlevel) at the largest observed mean estimation error and at an error of 0. Reproduced when in each\nROI the first is below 0 and the second is above it with its 95% interval including 0 or lying\nabove it.\n''')\n\ncode(r'''\ndef judge_inv(r):\n    ok = []\n    for x in EXP_ERR_PRED:\n        hi, z = r[\"pred\"][\"largest error\"].loc[x], r[\"pred\"][\"zero error\"].loc[x]\n        ok.append(hi[\"median\"] < 0 and z[\"median\"] > hi[\"median\"] and z[\"upper\"] >= 0)\n    k = sum(ok)\n    return (\"reproduced\" if k == 4 else (\"partially_reproduced\" if k >= 2 else \"not_reproduced\")), ok\nclaim = \"brain-inverted-responses\"\nfor off in SEED_OFFSETS:\n    r = brain_fit(seed=seed_of(claim) + off, inverted=True)\n    if off == 0:\n        main_inv = r\n        print(\"largest mean estimation error in the performed rows: %.2f\" % r[\"xmax\"])\n        for name in [\"largest error\", \"zero error\"]:\n            print(name); print(r[\"pred\"][name][[\"median\", \"lower\", \"upper\"]].round(3).to_string())\n        perf_obs = brain_data().query(\"Condition == 'Performed'\")\n        for x in EXP_ERR_PRED:\n            o = perf_obs[perf_obs.ROI == x]\n            hi = o[o.err >= o.err.quantile(0.8)].dif; lo = o[o.err.abs() <= 5].dif\n            print(f\"observed {x}: HbO-HbR of the top fifth of errors (n={len(hi)}) mean {hi.mean():.2f}, negative {int((hi < 0).sum())}; \"\n                  f\"of errors within 5 of 0 (n={len(lo)}) mean {lo.mean():.2f}, negative {int((lo < 0).sum())}\")\n    print(f\"seed +{off}: \" + \"; \".join(f\"{x} {r['pred']['largest error'].loc[x, 'median']:.2f} vs {r['pred']['zero error'].loc[x, 'median']:.2f} \"\n                                         f\"[{r['pred']['zero error'].loc[x, 'lower']:.2f}, {r['pred']['zero error'].loc[x, 'upper']:.2f}]\" for x in EXP_ERR_PRED)\n          + f\" -> {judge_inv(r)[0]}\")\n''', [\"claim:brain-inverted-responses\"])\n\nmd(r'''\n## body-competence-moderation\n\n> In an exploratory analysis, the negative associations between estimation error and activation for\n> performed movements were substantial at 1 SD above the mean body competence score, not at the mean\n> or 1 SD below, and the strength of the associations did not differ substantially between these\n> levels.\n\nAnalysis.Rmd fits `dif ~ 1 + sim_dif_M * ROI * bcq_z + (1|ID)` on the opposite-sign rows of the\nperformed condition in left IFG, left STG, right MC and right IPL, with body competence z-scored\nover the 43 participants, and the fNIRS priors; slopes by `emtrends(~ROI|bcq_z, at = -1, 0, 1)`\nand `pairs(simple = \"bcq_z\")`. The claims file's readings (a) (full interaction added to the brain\nmodel) and (b) (error x body competence x condition added) are run too, each with the three prior\nreadings. Reproduced when, under a reading, the +1 SD slopes have 95% HPDs below 0 in the four ROIs,\nthe 0 and -1 SD slopes include 0, and no pairwise difference excludes 0.\n''')\n\ncode(r'''\nclaim = \"body-competence-moderation\"\nbcq = raw[\"scores.csv\"][[\"ID\", \"bcq\"]].assign(ID=lambda d: d.ID.astype(str))\nbcq[\"bcq_z\"] = s.zscore(bcq.bcq)\ndef bcq_fit(reading, prior, seed, draws=2000):\n    d = brain_data().merge(bcq[[\"ID\", \"bcq_z\"]], on=\"ID\", how=\"left\")\n    if reading == \"code\":\n        d = d[(d.Condition == \"Performed\") & d.ROI.isin(EXP_ERR_PRED)].copy()\n        d[\"ROI\"] = pd.Categorical(d.ROI.astype(str), EXP_ERR_PRED)\n        form = \"dif ~ err*ROI*bcq_z\"\n    elif reading == \"a\":\n        form = \"dif ~ C(Condition)*ROI*err*bcq_z + rec*C(Condition) + Enjoyment_M*C(Condition)\"\n    else:\n        form = \"dif ~ C(Condition)*ROI*err + err*bcq_z*C(Condition) + rec*C(Condition) + Enjoyment_M*C(Condition)\"\n    f = s.Fit(form, d, s.priors(prior, d.dif, \"brain\"), seed=seed, draws=draws)\n    by = [\"ROI\", \"bcq_z\"] if reading == \"code\" else [\"Condition\", \"ROI\", \"bcq_z\"]\n    sl, D = f.emtrends(\"err\", by, at={\"bcq_z\": [-1.0, 0.0, 1.0]})\n    labels = list(sl.level)\n    res = {}\n    for roi in s.ROIS if reading != \"code\" else EXP_ERR_PRED:\n        pre = \"\" if reading == \"code\" else \"Performed|\"\n        idx = [labels.index(f\"{pre}{roi}|{v}\") for v in [\"-1.0\", \"0.0\", \"1.0\"]]\n        res[roi] = {\"slopes\": sl.iloc[idx].assign(level=[\"-1 SD\", \"mean\", \"+1 SD\"]).set_index(\"level\"),\n                    \"pairs\": s.contrast_pairs(D[:, idx], [\"-1 SD\", \"mean\", \"+1 SD\"]).set_index(\"contrast\")}\n    return {\"reading\": reading, \"prior\": prior, \"n\": len(f.data), \"ids\": f.data.ID.nunique(), \"res\": res, \"max_rhat\": max(f.rhat.values())}\n\ndef judge_bcq(r):\n    ok = []\n    for roi in EXP_ERR_PRED:\n        sl, pr = r[\"res\"][roi][\"slopes\"], r[\"res\"][roi][\"pairs\"]\n        ok.append(sl.loc[\"+1 SD\", \"upper\"] < 0 and sl.loc[\"mean\", \"lower\"] <= 0 <= sl.loc[\"mean\", \"upper\"]\n                  and sl.loc[\"-1 SD\", \"lower\"] <= 0 <= sl.loc[\"-1 SD\", \"upper\"] and not pr.substantial.any())\n    k = sum(ok)\n    return (\"reproduced\" if k == 4 else (\"partially_reproduced\" if k >= 1 else \"not_reproduced\")), ok\n\nt0 = time.time()\nbcq_readings = [bcq_fit(rd, p, seed_of(claim) + 1 + i, draws=1000) for i, (rd, p) in enumerate([(rd, p) for rd in [\"code\", \"a\", \"b\"] for p in [\"code\", \"default\", \"sd_y\"]])]\nprint(f\"{len(bcq_readings)} fits in {time.time() - t0:.0f} s\")\nfor r in bcq_readings:\n    print(f\"\\nreading {r['reading']}, priors {r['prior']}: {r['n']} rows, {r['ids']} participants -> {judge_bcq(r)}\")\n    for roi in EXP_ERR_PRED:\n        sl, pr = r[\"res\"][roi][\"slopes\"], r[\"res\"][roi][\"pairs\"]\n        print(f\"  {roi}: \" + \"; \".join(f\"{lv} {fmt(sl.loc[lv])}\" for lv in sl.index) + \" | pairs: \" + \"; \".join(f\"{c} {fmt(pr.loc[c])}\" for c in pr.index))\n''', [\"claim:body-competence-moderation\"])\n\ncode(r'''\nfor off in SEED_OFFSETS:\n    r = bcq_fit(\"code\", \"code\", seed_of(claim) + off)\n    print(f\"seed +{off} (Analysis.Rmd reading): \" + \"; \".join(\n        f\"{roi} -1/0/+1 SD {r['res'][roi]['slopes']['median'].round(3).tolist()}, +1 SD upper {r['res'][roi]['slopes'].loc['+1 SD', 'upper']:.3f}, mean HPD [{r['res'][roi]['slopes'].loc['mean', 'lower']:.3f}, {r['res'][roi]['slopes'].loc['mean', 'upper']:.3f}]\"\n        for roi in EXP_ERR_PRED) + f\" -> {judge_bcq(r)[0]}\")\nprint(f\"\\nnotebook ran in {(time.time() - started) / 60:.1f} min\")\n''', [\"claim:body-competence-moderation\"])\n\nmd(r'''\n## Summary\n\n(written after the run)\n''')\n"
}
```

```
File created successfully at: /tmp/claude/cells.py (file state is current in your context — no need to Read it back)
```

**Agent**

Notebook drafted. Building it and running it once in my own environment to get the numbers.

**Agent calls Bash**

```bash
cd entries/moffat-2025; source $TMPDIR/v/bin/activate; uv pip install -q nbformat nbconvert ipykernel 2>&1|tail -1; sed -i 's/    kind = {"fit": "code_brain"}.get(prior, prior)\n//' /tmp/claude/cells.py; python /tmp/claude/build_nb.py /tmp/claude/cells.py reproduce_moffat_2025.ipynb && date -u && timeout 3600 jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3000 reproduce_moffat_2025.ipynb --output $TMPDIR/run1.ipynb 2>&1 | tail -5; date -u
```

```
Mon Dec 21 01:20:40 UTC 2026
[32m    743[39m [38;5;28;01melif[39;00m [38;5;28misinstance[39m(e, _InvalidHeader):
[32m    744[39m     [38;5;28;01mraise[39;00m InvalidHeader(e, request=request)

[31mReadTimeout[39m: HTTPSConnectionPool(host='api.osf.io', port=443): Read timed out. (read timeout=60)

Mon Dec 21 01:22:42 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/moffat-2025; source $TMPDIR/v/bin/activate; python - <<'EOF'
p='synchrony.py'; t=open(p).read()
old='''    for i in range(tries):
        r = requests.get(url, timeout=60)
        if r.ok:
            try:
                return r.json()
            except ValueError:
                pass
        time.sleep(5 * (i + 1))
    r.raise_for_status()
    raise RuntimeError(f"no JSON from {url}")'''
new='''    for i in range(tries):
        try:
            r = requests.get(url, timeout=120)
            if r.ok:
                return r.json()
        except (requests.RequestException, ValueError):
            pass
        time.sleep(10 * (i + 1))
    raise RuntimeError(f"no JSON from {url} after {tries} tries")'''
assert old in t; open(p,'w').write(t.replace(old,new))
EOF
date -u; timeout 3600 jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3000 reproduce_moffat_2025.ipynb --output $TMPDIR/run1.ipynb 2>&1 | tail -5; date -u
```

```
Mon Dec 21 01:22:46 UTC 2026
[NbConvertApp] Converting notebook reproduce_moffat_2025.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 168006 bytes to /tmp/claude-1001/run1.ipynb
Mon Dec 21 01:54:28 UTC 2026
```

**Agent**

Ran without errors in 32 min. Reading the outputs.

**Agent calls Bash**

```bash
cd $TMPDIR; source v/bin/activate; python - <<'EOF'
import json
nb=json.load(open('run1.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    out=''.join(''.join(o.get('text','')) if o['output_type']=='stream' else str(o.get('data',{}).get('text/plain','')) for o in c['outputs'])
    print(f'##### cell {i} {c["metadata"].get("tags")}'); print(out[:7000])
EOF
```

```
<persisted-output>
Output too large (68.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e1839758-dec0-4f60-8c01-fdf28f1758e7/tool-results/bt1jp29mr.txt

Preview (first 2KB):
##### cell 1 None
/tmp/claude-1001/v/lib/python3.13/site-packages/tqdm/auto.py:21: TqdmWarning: IProgress not found. Please update jupyter and ipywidgets. See https://ipywidgets.readthedocs.io/en/stable/user_install.html
  from .autonotebook import tqdm as notebook_tqdm
loaded 5 tables from OSF:wh2m3 in 7 s; each matched its SHA-256

##### cell 3 ['sanity']
  provider                                        path     size  current_version
osfstorage            Data and Code/accuracy_rates.csv     1237                1
osfstorage     Data and Code/behavioural_data_long.csv   146190                1
osfstorage      Data and Code/ROI_results_16s_TDDR.csv   408347                1
osfstorage        Data and Code/objective_measures.csv     2241                1
osfstorage                    Data and Code/scores.csv     2041                1
osfstorage              Data and Code/Trait_plots.html  1318705                1
osfstorage                    Data and Code/data.Rproj      253                1
osfstorage               Data and Code/Trait_plots.Rmd     2702                1
osfstorage             Data and Code/models/beh_m1.rds 33861738                1
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e1839758-dec0-4f60-8c01-fdf28f1758e7/tool-results/bt1jp29mr.txt",
 "offset": 30,
 "limit": 330
}
```

```
30	osfstorage     Data and Code/tables/contrasts_ROIs.csv      489                1
31	osfstorage     Data and Code/tables/estimates_ROIs.csv     1184                1
32	osfstorage                  Data and Code/Analysis.Rmd    34138                1
33	osfstorage                 Data and Code/Analysis.html 11574973                1
34	osfstorage                  SupplementaryMaterials.pdf  1330239                1
35	Data and Code/behavioural_data_long.csv: current version 1 (pinned 1), size 146190 (pinned 146190), sha256 same
36	Data and Code/objective_measures.csv: current version 1 (pinned 1), size 2241 (pinned 2241), sha256 same
37	Data and Code/scores.csv: current version 1 (pinned 1), size 2041 (pinned 2041), sha256 same
38	Data and Code/accuracy_rates.csv: current version 1 (pinned 1), size 1237 (pinned 1237), sha256 same
39	Data and Code/ROI_results_16s_TDDR.csv: current version 1 (pinned 1), size 408347 (pinned 408347), sha256 same
40	Data and Code/Analysis.Rmd: current version 1 (pinned 1), size 34138 (pinned 34138), sha256 same
41	Data and Code/models/beh_m1.rds: current version 1 (pinned 1), size 33861738 (pinned 33861738), sha256 same
42	Data and Code/models/enj_m1.rds: current version 1 (pinned 1), size 30910855 (pinned 30910855), sha256 same
43	Data and Code/models/pred_m1.rds: current version 1 (pinned 1), size 30859931 (pinned 30859931), sha256 same
44	Data and Code/models/rec_m1.rds: current version 1 (pinned 1), size 31361360 (pinned 31361360), sha256 same
45	Data and Code/models/dif_m1.rds: current version 1 (pinned 1), size 46376318 (pinned 46376318), sha256 same
46	Data and Code/models/dif_bcq.rds: current version 1 (pinned 1), size 33571865 (pinned 33571865), sha256 same
47	files in the project: 27 ; providers: ['osfstorage']
48	
49	##### cell 4 ['sanity']
[... 310 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e1839758-dec0-4f60-8c01-fdf28f1758e7/tool-results/bt1jp29mr.txt",
 "offset": 359,
 "limit": 400
}
```

```
359	##### cell 34 ['claim:enjoyment-negative']
360	seed +0 (Analysis.Rmd reading): slope -0.404 [-0.445, -0.363], contrast P-U 0.052 [-0.010, 0.114] -> reproduced
361	seed +1000 (Analysis.Rmd reading): slope -0.404 [-0.445, -0.363], contrast P-U 0.052 [-0.012, 0.112] -> reproduced
362	seed +2000 (Analysis.Rmd reading): slope -0.404 [-0.446, -0.365], contrast P-U 0.052 [-0.008, 0.113] -> reproduced
363	seed +3000 (Analysis.Rmd reading): slope -0.404 [-0.444, -0.364], contrast P-U 0.051 [-0.010, 0.114] -> reproduced
364	seed +4000 (Analysis.Rmd reading): slope -0.404 [-0.445, -0.363], contrast P-U 0.053 [-0.007, 0.118] -> reproduced
365	
366	##### cell 36 ['claim:complexity-negative']
367	12 fits in 116 s
368	model scale   prior                         slope                    performed                      unknown                 contrast  max_rhat
369	    a   raw    code    -35.761 [-54.506, -17.064]   -29.439 [-46.745, -11.877]   -41.883 [-65.783, -17.881]  12.398 [-5.451, 31.369]     1.007
370	    a   raw default -145.332 [-182.164, -107.759] -137.054 [-186.027, -85.912] -153.799 [-209.687, -97.767] 16.294 [-59.904, 93.397]     1.004
371	    a   raw    sd_y   -81.050 [-108.987, -52.000]   -67.563 [-95.201, -40.096]  -94.432 [-131.194, -56.642]  26.885 [-6.152, 59.517]     1.016
372	    a     z    code       -2.832 [-3.569, -2.100]      -2.663 [-3.653, -1.723]      -2.994 [-4.171, -1.955]    0.327 [-1.135, 1.810]     1.004
373	    a     z default       -2.826 [-3.608, -2.117]      -2.660 [-3.625, -1.683]      -2.995 [-4.102, -1.889]    0.342 [-1.170, 1.763]     1.006
374	    a     z    sd_y       -2.836 [-3.526, -2.072]      -2.671 [-3.629, -1.705]      -2.987 [-4.074, -1.863]    0.336 [-1.119, 1.789]     1.003
375	    b   raw    code    -35.842 [-54.599, -17.332]   -29.376 [-46.510, -12.062]   -42.270 [-65.727, -18.034]  12.670 [-5.650, 31.368]     1.004
376	    b   raw default -145.790 [-184.072, -109.521] -136.912 [-183.907, -85.319] -154.120 [-210.540, -96.895]
[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/moffat-2025; date -u; source $TMPDIR/v/bin/activate; python - <<'EOF' 2>&1 | grep -v Warn
import time, pickle, os
import synchrony as s
raw=pickle.load(open(os.environ['TMPDIR']+'/d/D.pkl','rb')); raw={k:v for k,v in raw.items() if k in s.FILES}
b=s.behaviour(raw); br=s.brain(raw,b); neg=br[br.opposite].copy(); neg['err']=neg.sim_dif_M; neg['rec']=neg.Accuracy_M
for dr,wu in [(2000,1000),(8000,2000)]:
    t=time.time()
    f=s.Fit("dif ~ C(Condition)*ROI*err + rec*C(Condition) + Enjoyment_M*C(Condition)", neg, s.priors('code',neg.dif,'brain'), seed=5, draws=dr, warmup=wu)
    print('brain',dr, time.time()-t)
    t=time.time()
    f=s.Fit("sim_dif ~ " + " + ".join(f"{x}_z*C(Condition)" for x in s.TRAITS), b, s.priors('code',b.sim_dif,'brain'), seed=5, draws=dr, warmup=wu)
    print('trait',dr, time.time()-t)
EOF
```

```
Mon Dec 21 01:54:53 UTC 2026
brain 2000 9.760591506958008
trait 2000 7.694153070449829
brain 8000 19.000839948654175
trait 8000 15.379334926605225
```

**Agent calls Bash**

```bash
cd /tmp/claude; source $TMPDIR/v/bin/activate; python - <<'EOF'
p='cells.py'; t=open(p).read()
reps=[
("def trait_fit(prior, rows, seed, draws=2000):", "def trait_fit(prior, rows, seed, draws=2000, warmup=1000):"),
("    f = s.Fit(TRAIT_FORMULA, d, pr, seed=seed, draws=draws)", "    f = s.Fit(TRAIT_FORMULA, d, pr, seed=seed, draws=draws, warmup=warmup)"),
("def cov_fit(var, model, scale, prior, seed, draws=2000):", "def cov_fit(var, model, scale, prior, seed, draws=2000, warmup=1000):"),
("    f = s.Fit(form, d, s.priors(prior, d.sim_dif, \"behaviour\"), seed=seed, draws=draws)", "    f = s.Fit(form, d, s.priors(prior, d.sim_dif, \"behaviour\"), seed=seed, draws=draws, warmup=warmup)"),
("def rec_fit(var, model, prior, seed, sigma_cond=False, draws=2000):", "def rec_fit(var, model, prior, seed, sigma_cond=False, draws=2000, warmup=1000):"),
("    f = s.Fit(form, behav, s.priors(prior, behav.sim_dif, \"behaviour\"), seed=seed, draws=draws,", "    f = s.Fit(form, behav, s.priors(prior, behav.sim_dif, \"behaviour\"), seed=seed, draws=draws, warmup=warmup,"),
("def brain_fit(err=\"cond\", scale=\"raw\", recog=\"given\", rows=\"opposite\", prior=\"code\", seed=0, draws=2000, inverted=False):",
 "def brain_fit(err=\"cond\", scale=\"raw\", recog=\"given\", rows=\"opposite\", prior=\"code\", seed=0, draws=MAIN_DRAWS, warmup=MAIN_WARMUP, inverted=False):"),
("    f = s.Fit(BRAIN_FORMULA, d, s.priors(prior, d.dif, \"brain\"), seed=seed, draws=draws)", "    f = s.Fit(BRAIN_FORMULA, d, s.priors(prior, d.dif, \"brain\"), seed=seed, draws=draws, warmup=warmup)"),
("def bcq_fit(reading, prior, seed, draws=2000):", "def bcq_fit(reading, prior, seed, draws=MAIN_DRAWS, warmup=MAIN_WARMUP):"),
("    f = s.Fit(form, d, s.priors(prior, d.dif, \"brain\"), seed=seed, draws=draws)", "    f = s.Fit(form, d, s.priors(prior, d.dif, \"brain\"), seed=seed, draws=draws, warmup=warmup)"),
("SEED_OFFSETS = [0, 1000, 2000, 3000, 4000]", "SEED_OFFSETS = [0, 1000, 2000, 3000, 4000]\n# the fits that decide an outcome use Analysis.Rmd's draws (4 chains of 8000 after 2000 warm-up);\n# the readings shown as variants use fewer (4 x 1000 or 4 x 2000 after 1000)\nMAIN_DRAWS, MAIN_WARMUP = 8000, 2000\nRHAT_MAX = 1.05\ndef converged(r):\n    return r[\"max_rhat\"] <= RHAT_MAX and r.get(\"divergent\", 0) == 0"),
('    r = trait_fit("fit", "trials", seed_of(claim) + off)', '    r = trait_fit("fit", "trials", seed_of(claim) + off, MAIN_DRAWS, MAIN_WARMUP)'),
('    r = trait_fit("default", "trials", seed_of(claim) + off)', '    r = trait_fit("default", "trials", seed_of(claim) + off, MAIN_DRAWS, MAIN_WARMUP)'),
('    r = cov_fit("Enjoyment", "a", "raw", "code", seed_of(claim) + off)', '    r = cov_fit("Enjoyment", "a", "raw", "code", seed_of(claim) + off, MAIN_DRAWS, MAIN_WARMUP)'),
('    r = cov_fit("M_entropy", "a", "raw", "code", seed_of(claim) + off)', '    r = cov_fit("M_entropy", "a", "raw", "code", seed_of(claim) + off, MAIN_DRAWS, MAIN_WARMUP)'),
('    r = rec_fit(*best[:3], seed_of(claim) + off, best[3])', '    r = rec_fit(*best[:3], seed_of(claim) + off, best[3], MAIN_DRAWS, MAIN_WARMUP)'),
('enj = [cov_fit("Enjoyment", m, sc, p, seed_of(claim) + 1 + i)', 'enj = [cov_fit("Enjoyment", m, sc, p, seed_of(claim) + 1 + i, 1000)'),
('cpx = [cov_fit("M_entropy", m, sc, p, seed_of(claim) + 1 + i)', 'cpx = [cov_fit("M_entropy", m, sc, p, seed_of(claim) + 1 + i, 1000)'),
('rec = pd.DataFrame([rec_fit(v, m, p, seed_of(claim) + 1 + i, sc) for', 'rec = pd.DataFrame([rec_fit(v, m, p, seed_of(claim) + 1 + i, sc, 1000) for'),
('brain_readings = [brain_fit(*c, seed=seed_b + 1 + i, draws=1000) for', 'brain_readings = [brain_fit(*c, seed=seed_b + 1 + i, draws=1000, warmup=1000) for'),
('bcq_readings = [bcq_fit(rd, p, seed_of(claim) + 1 + i, draws=1000) for', 'bcq_readings = [bcq_fit(rd, p, seed_of(claim) + 1 + i, draws=1000, warmup=1000) for'),
# convergence flags in judgments of trait readings
('for r in trait_readings:\n    print(r["prior"], r["rows"], "->", judge_under(r))', 'for r in trait_readings:\n    print(r["prior"], r["rows"], "->", judge_under(r) if converged(r) else "fit did not converge (R-hat %.2f, %d divergent); not used" % (r["max_rhat"], r["divergent"]))'),
('for r in trait_readings:\n    print(r["prior"], r["rows"], "->", judge_less(r))', 'for r in trait_readings:\n    print(r["prior"], r["rows"], "->", judge_less(r) if converged(r) else "fit did not converge; not used")'),
('for r in trait_readings:\n    print(r["prior"], r["rows"], "averaged ->", judge_bi(r, "avg"), "; performed ->", judge_bi(r, "performed"))',
 'for r in trait_readings:\n    print(r["prior"], r["rows"], ("averaged -> " + judge_bi(r, "avg") + " ; performed -> " + judge_bi(r, "performed")) if converged(r) else "fit did not converge; not used")'),
('for r in trait_readings:\n    print(r["prior"], r["rows"], "->", judge_eb(r))', 'for r in trait_readings:\n    print(r["prior"], r["rows"], "->", judge_eb(r) if converged(r) else "fit did not converge; not used")'),
('for r in trait_readings:\n    print(r["prior"], r["rows"], "->", judge_tc(r))', 'for r in trait_readings:\n    print(r["prior"], r["rows"], "->", judge_tc(r) if converged(r) else "fit did not converge; not used")'),
('for r in trait_readings:\n    for how in ["avg", "performed"]:\n', 'for r in [x for x in trait_readings if converged(x)]:\n    for how in ["avg", "performed"]:\n'),
]
for a,b in reps:
    assert t.count(a)>=1, a
    t=t.replace(a,b)
open(p,'w').write(t)
EOF
grep -n "brain_fit(seed=\|bcq_fit(\"code\"" cells.py | head
```

```
763:    r = brain_fit(seed=seed_of(claim) + off, inverted=False)
800:    r = brain_fit(seed=seed_of(claim) + off)
823:    r = brain_fit(seed=seed_of(claim) + off)
862:    r = brain_fit(seed=seed_of(claim) + off)
893:    r = brain_fit(seed=seed_of(claim) + off, inverted=True)
974:    r = bcq_fit("code", "code", seed_of(claim) + off)
Shell cwd was reset to
```

**Agent**

Now the entry files (entry.yaml, requirements.in), then lock and a full run from a clean environment.

**Agent calls Bash**

```bash
cd  cat entries/fouke-2025/README.md | head -60; cat attempts/fouke-2025-01.yaml | head -150; python tools/entry.py --help 2>&1 | head -20
```

```
# Fouke, He, Loring & Naumann (2025) from dandiset 001453

Tests the findings of [Fouke et al. (2025)](https://doi.org/10.1016/j.cub.2025.04.027) that can be
tested on [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), which holds the
freely swimming tracking of 25 zebrafish and 12 *Danionella cerebrum* larvae (Figure 1 and Figure
S1). The imaging and head-fixed tail tracking of Figures 2 to 4 are not in it.

| Claim | Outcome |
|---|---|
| The stimulus codes can be linked to the paper's stimuli through its code | Reproduced |
| DC swim faster than ZF, over all stimulus codes | Reproduced |
| Median speed over whole-field stimuli, DC 9.8 and ZF 6.4 mm/s | Reproduced |
| ZF are faster to forward motion than to a static grating (8.8 against 5.0 mm/s) | Reproduced |
| DC do not modulate speed with stimulus direction | Not reproduced |
| DC are faster than ZF for oblique stimuli | Reproduced |
| Both species turn in the direction of motion | Partially reproduced |
| ZF have higher angular acceleration than DC | Not reproduced |
| DC turn less than ZF to monocular stimuli | Reproduced |
| ZF swim in bouts, DC continuously | Reproduced |
| Values from representative trials (Figure 1C, E, F) | Blocked: metadata insufficient |
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/moffat-2025; cat > entry.yaml <<'EOF'
schema_version: 1
name: moffat-2025
type: reproduction
title: Movement synchrony estimation and action observation network activation (Moffat and Cross 2025)
description: Tests the findings of Moffat and Cross (2025) on OSF project wh2m3, which holds the
  trial-level synchrony estimates and enjoyment ratings of 43 participants, the kinematic measures
  of the 40 dyad videos, the trait questionnaire scores, the recognition rates and the per-ROI fNIRS
  GLM estimates, with the authors' analysis script. It refits the paper's Bayesian multilevel models
  of estimation error on traits, enjoyment, complexity and recognition, and of HbO-HbR on estimation
  error per ROI and condition.
license: Apache-2.0
notebooks:
- path: reproduce_moffat_2025.ipynb
  title: Reproducing Moffat and Cross (2025) from OSF wh2m3
  runtime_minutes: 40
helpers:
- synchrony.py
related:
- id: osf:wh2m3/2025-08-06T06:48:58.707581
  relation: uses_data
- id: doi:10.1162/imag.a.962
  relation: reproduces
EOF
printf "fsspec\naiohttp\nrequests\nnumpy\npandas\npatsy\njax\nnumpyro\n" > requirements.in
cd ../..; source $TMPDIR/v/bin/activate 2>/dev/null; deactivate 2>/dev/null; python tools/entry.py lock entries/moffat-2025 2>&1 | tail -5; cat entries/moffat-2025/entry.yaml | tail -3; grep -E "^(jax|numpyro|pandas|numpy|patsy)==" entries/moffat-2025/requirements.lock.txt
```

```
wrote moffat-2025/requirements.lock.txt (Python 3.13, with hashes)
  relation: uses_data
- id: doi:10.1162/imag.a.962
  relation: reproduces
jax==0.12.1 \
numpy==2.5.5 \
numpyro==0.22.0 \
pandas==3.1.2 \
patsy==1.0.3 \
```

**Agent calls Bash**

```bash
cd  source $TMPDIR/v/bin/activate; python /tmp/claude/build_nb.py /tmp/claude/cells.py entries/moffat-2025/reproduce_moffat_2025.ipynb; deactivate; python tools/entry.py check entries/moffat-2025 2>&1 | tail -20; date -u
```

```
0 error(s)
Mon Dec 21 01:57:15 UTC 2026
```

**Agent**

Check passes. Running the entry from a clean environment (about 40 min expected).

**Agent calls Bash**

```bash
cd  time python tools/entry.py all entries/moffat-2025 2>&1 | tail -15; date -u
```

```
[32m    387[39m     [38;5;28;01mwhile[39;00m url:
[32m--> [39m[32m388[39m         page = [30;43m_get_json[39;49m[30;43m([39;49m[30;43murl[39;49m[30;43m)[39;49m
[32m    389[39m         [38;5;28;01mfor[39;00m item [38;5;129;01min[39;00m page[[33m"[39m[33mdata[39m[33m"[39m]:
[32m    390[39m             a = item[[33m"[39m[33mattributes[39m[33m"[39m]

[36mFile [39m[32m~/work/encore-registry/encore-registry/entries/moffat-2025/synchrony.py:378[39m, in [36m_get_json[39m[34m(url, tries)[39m
[32m    376[39m         [38;5;28;01mpass[39;00m
[32m    377[39m     time.sleep([32m10[39m * (i + [32m1[39m))
[32m--> [39m[32m378[39m [38;5;28;01mraise[39;00m [38;5;167;01mRuntimeError[39;00m([33mf[39m[33m"[39m[33mno JSON from [39m[38;5;132;01m{[39;00murl[38;5;132;01m}[39;00m[33m after [39m[38;5;132;01m{[39;00mtries[38;5;132;01m}[39;00m[33m tries[39m[33m"[39m)

[31mRuntimeError[39m: no JSON from https://api.osf.io/v2/nodes/wh2m3/files/osfstorage/ after 5 tries


0 error(s)
FAIL  reproduce_moffat_2025.ipynb  (246 s)

real	4m19.768s
user	0m16.650s
sys	0m1.989s
Mon Dec 21 02:01:37 UTC 2026
```

**Agent calls Bash**

```bash
curl -s -o /dev/null -w "%{http_code} %{time_total}\n" https://api.osf.io/v2/nodes/wh2m3/files/osfstorage/; curl -s -I https://api.osf.io/v2/nodes/wh2m3/files/osfstorage/ | grep -i -E "retry|ratelimit|^HTTP"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd /tmp/claude; source $TMPDIR/v/bin/activate; python - <<'EOF'
p='cells.py'; t=open(p).read()
old='''current = s.list_current_files()
print(current[["provider", "path", "size", "current_version"]].to_string(index=False))'''
new='''try:
    current = s.list_current_files()
except Exception as e:   # the OSF API is sometimes down; the files' SHA-256 are checked on every read regardless
    current = None
    print("The OSF API listing could not be read now:", e)
    print("Each file read is still checked against the target list's SHA-256 (synchrony.read_bytes).")
if current is not None:
  print(current[["provider", "path", "size", "current_version"]].to_string(index=False))'''
assert old in t; t=t.replace(old,new)
old2='''pinned = {s.FOLDER + k: v for k, v in s.FILES.items() if not k.startswith("models/")}
pinned.update({s.FOLDER + k: v for k, v in s.FILES.items() if k.startswith("models/")})
cur = current.set_index("path")
for path, (url, version, size, sha) in pinned.items():
    row = cur.loc[path]
    print(f"{path}: current version {row.current_version} (pinned {version}), size {row['size']} (pinned {size}), "
          f"sha256 {'same' if row.sha256 == sha else 'DIFFERS'}")
print("files in the project:", len(current), "; providers:", sorted(current.provider.unique()))'''
new2='''  cur = current.set_index("path")
  for name, (url, version, size, sha) in s.FILES.items():
      row = cur.loc[s.FOLDER + name]
      print(f"{s.FOLDER + name}: current version {row.current_version} (pinned {version}), size {row['size']} (pinned {size}), "
            f"sha256 {'same' if row.sha256 == sha else 'DIFFERS'}")
  print("files in the project:", len(current), "; providers:", sorted(current.provider.unique()))'''
assert old2 in t; t=t.replace(old2,new2)
open(p,'w').write(t)
EOF
cd  python /tmp/claude/build_nb.py /tmp/claude/cells.py entries/moffat-2025/reproduce_moffat_2025.ipynb; sed -i 's/tries: int = 5/tries: int = 3/' entries/moffat-2025/synchrony.py; deactivate; date -u; time python tools/entry.py all entries/moffat-2025 2>&1 | tail -8; date -u
```

```
Mon Dec 21 02:01:49 UTC 2026
Installed kernelspec registry-moffat-2025 in executed/moffat-2025/.venv/share/jupyter/kernels/registry-moffat-2025
0 error(s)
pass  reproduce_moffat_2025.ipynb  (2372 s)

real	39m46.687s
user	114m33.444s
sys	0m33.847s
Mon Dec 21 02:41:36 UTC 2026
```

**Agent**

Passed in 40 min. Reading the executed copy.

**Agent calls Bash**

```bash
cd  ls executed/moffat-2025/; source $TMPDIR/v/bin/activate; python - <<'EOF' > $TMPDIR/out2.txt
import json
nb=json.load(open('executed/moffat-2025/reproduce_moffat_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    out=''.join(''.join(o.get('text','')) if o['output_type']=='stream' else str(o.get('data',{}).get('text/plain','')) for o in c['outputs'])
    print(f'##### cell {i} {c["metadata"].get("tags")}'); print(out)
EOF
wc -l $TMPDIR/out2.txt; sed -n 1,20p $TMPDIR/out2.txt; grep -n "seed +\|fits in\|did not converge\|R-hat\|nearest\|over the 48" $TMPDIR/out2.txt
```

```
reproduce_moffat_2025.ipynb
result.json
711 /tmp/claude-1001/out2.txt
##### cell 1 None
executed/moffat-2025/.venv/lib/python3.13/site-packages/tqdm/auto.py:21: TqdmWarning: IProgress not found. Please update jupyter and ipywidgets. See https://ipywidgets.readthedocs.io/en/stable/user_install.html
  from .autonotebook import tqdm as notebook_tqdm
loaded 5 tables from OSF:wh2m3 in 8 s; each matched its SHA-256

##### cell 3 ['sanity']
The OSF API listing could not be read now: no JSON from https://api.osf.io/v2/nodes/wh2m3/files/osfstorage/68345beb2b71a9d18da4daa0/ after 3 tries
Each file read is still checked against the target list's SHA-256 (synchrony.read_bytes).

##### cell 4 ['sanity']
behavioural_data_long.csv columns: ['Unnamed: 0', 'ID', 'video', 'Performed', 'Enjoyment', 'Similarity', 'Empathy', 'Accuracy']
participants: 43 ; trial rows: 1678 ; expected 43 x 40 dyad videos = 1720
trials per participant: {30: 2, 36: 2, 38: 7, 40: 32}
trials per condition: {'Performed': 839, 'Unknown': 839}
distinct videos: 40 ; conditions per video: {1: 40} ; videos per condition: {'Performed': 20, 'Unknown': 20}
ranges: {'Similarity': (np.float64(0.21), np.float64(100.0)), 'Enjoyment': (np.float64(1.0), np.float64(100.0)), 'Empathy': (np.float64(-100.0), np.float64(100.0)), 'Accuracy': (np.int64(0), np.int64(1))}

[... 96 more lines not kept]
```

**Agent**

With the script's draw count, the brain outcomes are stable across all five seeds. Only body-competence-empathy-negative flips (seed +4000: empathy upper bound 0.01). Viewing the remaining tables.

**Agent calls Bash**

```bash
sed -n 100,157p $TMPDIR/out2.txt; sed -n 188,235p $TMPDIR/out2.txt
```

```
dif_m1   priors stored: ['normal(0, 0.5)', 'normal(0, 1)', 'normal(0, 2)', 'normal(0, 7)']
dif_bcq  priors stored: ['normal(0, 0.5)', 'normal(0, 1)', 'normal(0, 2)', 'normal(0, 7)']

beh_m1.rds data: 1678 rows; estimation errors per participant and condition the same as the deposited tables: True
z-scored traits per participant the same: True
first chain, post-warm-up means of the first 16 parameters (b_Intercept, slopes, sd, sigma): [14.41, -0.42, 4.72, 1.68, 1.16, -2.66, -2.12, 1.7, 0.62, 0.18, 0.03, 0.8, -0.27, -0.03, 7.31, 12.91]

##### cell 16 ['claim:sample-descriptives']
                          trials: mean  trials: SD  40 videos: mean  40 videos: SD
participants                   43.0000         NaN              NaN            NaN
estimated synchrony            67.9233     20.0631              NaN            NaN
enjoyment                      58.7996     21.2961              NaN            NaN
measured synchrony x 100       85.0164      8.7725          85.0297         8.8599
complexity                      0.0601      0.0195           0.0601         0.0198
estimation error               17.0930     19.5293              NaN            NaN
number of participants analysed              43.0000  expected 43 +/- 0: within
mean estimated synchrony                     67.9233  expected 68 +/- 6.8: within
mean enjoyment rating                        58.7996  expected 59 +/- 5.9: within
mean measured synchrony x 100 (trials)       85.0164  expected 85 +/- 8.5: within
mean measured synchrony x 100 (videos)       85.0297  expected 85 +/- 8.5: within
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 376,384p $TMPDIR/out2.txt; sed -n 412,433p $TMPDIR/out2.txt; sed -n 607,639p $TMPDIR/out2.txt; sed -n 647,700p $TMPDIR/out2.txt | grep "reading"
```

```
##### cell 41 None
48 fits in 515 s; rows per reading: opposite 603, all 1032
largest R-hat over all fits: 1.022; divergent transitions: 0

##### cell 43 ['claim:brain-aggregated-ipl-trends']
   err scale   recog     rows   prior                   LIPL                    RIPL substantial ROIs        trend a               rule a               rule b               rule c
  cond   raw   given opposite    code -0.089 [-0.187, 0.015] -0.107 [-0.213, -0.001]             RIPL           LIPL       not_reproduced       not_reproduced       not_reproduced
  cond   raw   given opposite default -0.070 [-0.183, 0.045]  -0.106 [-0.223, 0.018]                -           RIPL partially_reproduced partially_reproduced partially_reproduced
  cond   raw   given opposite    sd_y -0.074 [-0.183, 0.048]  -0.108 [-0.229, 0.009]                -           RIPL partially_reproduced partially_reproduced partially_reproduced
pooled   raw correct opposite    code -0.088 [-0.199, 0.014]  -0.098 [-0.213, 0.011]                -      LIPL,RIPL           reproduced partially_reproduced           reproduced
pooled   raw correct opposite default -0.066 [-0.183, 0.050]  -0.103 [-0.222, 0.019]                -      LSTG,RIPL partially_reproduced partially_reproduced partially_reproduced
pooled   raw correct opposite    sd_y -0.075 [-0.193, 0.037]  -0.106 [-0.232, 0.008]                -      LSTG,RIPL partially_reproduced partially_reproduced           reproduced
pooled   raw correct      all    code -0.052 [-0.143, 0.036]  -0.065 [-0.159, 0.017]                -           RIPL partially_reproduced       not_reproduced partially_reproduced
pooled   raw correct      all default -0.044 [-0.142, 0.049]  -0.068 [-0.171, 0.023]                -              -       not_reproduced       not_reproduced partially_reproduced
pooled   raw correct      all    sd_y -0.046 [-0.137, 0.047]  -0.068 [-0.163, 0.023]                -              -       not_reproduced       not_reproduced partially_reproduced
pooled  
[... 57 more lines not kept]
```

**Agent**

All 16 claims are tested. Outcomes: 15 reproduced, and body-competence-moderation partially reproduced. Now I'll write the conclusion cells and summary, then the record, then do the final run.

**Agent calls Bash**

```bash
sed -n 296,318p $TMPDIR/out2.txt; sed -n 326,350p $TMPDIR/out2.txt; sed -n 359,368p $TMPDIR/out2.txt; sed -n 513,529p $TMPDIR/out2.txt; date -u
```

```
a     z    code -8.577 [-9.398, -7.687] -7.974 [-9.121, -6.934] -9.179 [-10.295, -8.063] 1.197 [-0.143, 2.526]     1.004
    a     z default -8.537 [-9.380, -7.644] -7.944 [-8.962, -6.828] -9.131 [-10.248, -8.031] 1.194 [-0.136, 2.513]     1.010
    a     z    sd_y -8.556 [-9.459, -7.635] -7.958 [-9.050, -6.796] -9.153 [-10.278, -8.030] 1.178 [-0.126, 2.542]     1.008
    b   raw    code -0.403 [-0.446, -0.365] -0.371 [-0.422, -0.321]  -0.435 [-0.485, -0.381]  0.065 [0.004, 0.130]     1.004
    b   raw default -0.400 [-0.441, -0.359] -0.365 [-0.421, -0.317]  -0.435 [-0.489, -0.385]  0.068 [0.011, 0.136]     1.002
    b   raw    sd_y -0.401 [-0.439, -0.357] -0.367 [-0.424, -0.318]  -0.435 [-0.486, -0.380]  0.068 [0.004, 0.134]     1.008
    b     z    code -8.567 [-9.370, -7.653] -7.808 [-8.886, -6.741] -9.327 [-10.451, -8.259]  1.528 [0.166, 2.919]     1.007
    b     z default -8.547 [-9.431, -7.679] -7.802 [-8.883, -6.643] -9.289 [-10.280, -8.066]  1.488 [0.103, 2.797]     1.006
    b     z    sd_y -8.529 [-9.433, -7.633] -7.788 [-8.877, -6.679] -9.267 [-10.505, -8.205]  1.467 [0.143, 2.868]     1.005
a raw code -> ('reproduced', np.True_, np.True_)
a raw default -> ('reproduced', np.True_, np.True_)
a raw sd_y -> ('reproduced', np.True_, np.True_)
a z code -> ('reproduced', True, np.True_)
a z default -> ('reproduced', True, np.True_)
a z sd_y -> ('reproduced', True, np.True_)
b raw code -> ('partially_reproduced', np.True_, np.False_)
b raw default -> ('partially_reproduced', np.True_, np.False_)
b raw sd_y -> ('partially_reproduced', np.True_, np.False_)
b z code -> ('partially_reproduced', True, np.False_)
b z default -> ('partially_reproduced', True, np.False_)
[... 56 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude/results.py",
 "content": "RESULTS = {\n\"sample-descriptives\": r'''\n**Result: reproduced.** Over the 1678 trials of the 43 participants, estimated synchrony averages\n67.92 (SD 20.06), enjoyment 58.80 (SD 21.30), measured synchrony 85.02 (SD 8.77), complexity\n0.0601 (SD 0.0195) and estimation error 17.09 (SD 19.53). All seven expected values are within\ntolerance. Over the 40 videos, measured synchrony is 85.03 and complexity 0.0601, so either\nreading gives the same result.\n''',\n\"underestimation-both-conditions\": r'''\n**Result: reproduced.** With the priors stored in the deposited fit, on trials, the condition means\nare 14.36 [12.05, 16.75] for performed and 19.06 [16.74, 21.41] for unknown movements (paper 14.40\n[12.10, 16.80] and 19.10 [16.80, 21.40]). Every converged reading, including brms default priors\n(14.57 and 19.73), gives positive HPDs and estimates within tolerance. Over the five seeds the\nestimates range from 14.36 to 14.40 and from 19.06 to 19.11. One variant (the script's priors on\nparticipant means) did not converge (R-hat 2.89) and is not used.\n''',\n\"less-underestimation-performed\": r'''\n**Result: reproduced.** The contrast performed minus unknown is -4.70 [-5.90, -3.53] (paper -4.72\n[-5.93, -3.55]); over the five seeds it ranges from -4.71 to -4.70. Every converged reading has an\nHPD below 0 and an estimate within tolerance (-5.20 to -4.71).\n''',\n\"body-competence-empathy-negative\": r'''\n**Result: reproduced, with a seed-sensitive bound.** With the priors stored in the deposited\n`beh_m1.rds` (normal(0, 2) on slopes), the averaged slopes are -2.25 [-4.44, -0.10] for body\ncompetence and -2.26 [-4.39, -0.03] for empathy, the paper's values. Under four of the five seeds\nboth HPDs exclude 0. Under seed +4000 the empathy bound is 0.01, which makes that run partially\nreproduced. With the priors the script states for the behavioural models (normal(0, 10)), the\nslopes are about twice as large (-4.23 [-6.87, -1.56] and -4.09 [-6.70, -1.39]), still within\ntolerance, and the claim also holds. Under the claims file's prior readings O1 (a) and (b) the\nestimates are -4.42 and -4.19 with upper bounds 0.07 and 0.25 (default priors, trials), so it does\nnot hold there. The criterion accepts a reading, and the priors come from the authors' own code.\n''',\n\"self-esteem-autistic-trends\": r'''\n**Result: reproduced.** With the deposited fit's priors, self-esteem is 1.75 [-0.54, 3.94] and\nautistic traits 1.63 [-0.69, 4.13], both positive, within tolerance and with HPDs including 0;\nthe five seeds give 1.74 to 1.77 and 1.61 to 1.65. Under brms default priors (O1 a) the claim also\nholds (3.49 [-1.34, 7.95] and 3.46 [-1.90, 8.65]). Under the priors the script states, the\nself-esteem HPD excludes 0 (3.38 [0.63, 6.22]), so that reading gives a partial result. On the\ntrend rule, in the deposited-fit reading self-esteem meets reading (a) and (c), and autistic\ntraits meets only (c) (opposite-sign mass 0.099), as the claims file anticipated from the paper's\nown numbers.\n''',\n\"extraversion-body-perception-none\": r'''\n**Result: reproduced.** On the paper's test as the criterion fixes it (brms default priors,\ntrials), extraversion is 0.15 [-4.60, 4.66] and body perception 1.69 [-2.71, 5.87]; both HPDs\ninclude 0 under all five seeds and under every converged reading. With the deposited fit's priors\nthe values are -0.11 [-2.33, 2.04] and 1.21 [-0.86, 3.26], close to the paper's -0.10 and 1.16.\n''',\n\"trait-slopes-no-condition-difference\": r'''\n**Result: reproduced.** With brms default priors, the six performed minus unknown slope contrasts\nall have HPDs including 0 under the five seeds; the largest is body competence, -1.22\n[-2.95, 0.52]. One variant (normal(0, SD of y) priors on participant means) gives a body\ncompetence contrast of -1.27 [-2.74, -0.00].\n''',\n\"enjoyment-negative\": r'''\n**Result: reproduced.** In Analysis.Rmd's model, reading (a) with raw enjoyment, the slope is\n-0.404 [-0.445, -0.363] and the performed minus unknown contrast 0.052 [-0.012, 0.113], matching\nthe paper's -0.40 and 0.052 (the paper prints the slope's lower bound as -0.46; the authors'\nrendered output in Analysis.html gives -0.445). Five seeds give a slope of -0.404 and a contrast of\n0.052 each time, with the contrast HPD including 0. Reading (b), enjoyment added to the trait\nmodel, gives a contrast whose HPD excludes 0 (0.065 [0.004, 0.130]).\n''',\n\"complexity-negative\": r'''\n**Result: reproduced.** In Analysis.Rmd's model with raw sample entropy, the slope is -35.70\n[-54.65, -16.48] and the contrast 12.70 [-5.95, 31.02] (paper -35.60 and 12.70); five seeds give\n-35.72 to -35.60. The value depends on the prior: with brms default (flat) slope priors the raw\nslope is -145.34 [-180.84, -106.47], and with normal(0, SD of y) -81.00. The script's normal(0, 10)\nprior shrinks the raw-entropy slope, whose scale is set by the entropy SD of 0.02. Under every\nprior the slope is substantially negative and the contrast includes 0. Under z-scoring it is\n-2.84 [-3.57, -2.10] per SD.\n''',\n\"recognition-none\": r'''\n**Result: reproduced.** The reading whose estimate is nearest -2.96 is Analysis.Rmd's (per-condition\nrecognition rate from accuracy_rates.csv, sigma by condition, the script's priors): -2.80\n[-10.76, 4.88], with the HPD including 0 under all five seeds (-2.95 to -2.79). Under default\npriors the same model gives -1.12 [-9.64, 7.74]. The claims file's per-trial readings use the\ntrial column `Accuracy`, whose meaning is not documented (finding above). Taken as correct\nrecognition it gives 0.46 [-2.28, 3.35]. Taken as the response \"performed\" it gives -4.16\n[-7.01, -1.48], an HPD that excludes 0.\n''',\n\"brain-aggregated-ipl-trends\": r'''\n**Result: reproduced.** In Analysis.Rmd's reading, with its draws, the aggregated slopes are left\nIPL -0.085 [-0.189, 0.017] and right IPL -0.104 [-0.210, 0.006] (paper -0.09 [-0.19, 0.01] and\n-0.10 [-0.21, 0.00]); no ROI is substantial, and both IPL slopes meet all three trend rules, under\nall five seeds. The right IPL upper bound lies between 0.000 and 0.006 over the seeds. With fewer\ndraws in the table of readings, the same reading gives an upper bound of -0.001 and so a\nsubstantial right IPL. The other readings give a reproduced result in 2 of 48 combinations and a\npartial one in 31.\n''',\n\"brain-performed-negative\": r'''\n**Result: reproduced.** In Analysis.Rmd's reading the performed-condition slopes are LIFG -0.124\n[-0.240, -0.005], LSTG -0.187 [-0.334, -0.038], RMC -0.129 [-0.252, -0.004] and RIPL -0.157\n[-0.283, -0.028], all below 0 under the five seeds, and the trend ROIs by rule (a) are exactly left\nPMC, MC and IPL and right MFG. Over the 48 combinations of readings, 6 give all four ROIs and 31\ntwo or three.\n''',\n\"brain-unknown-none\": r'''\n**Result: reproduced.** In the unknown condition no ROI's slope has an HPD excluding 0 under any of\nthe five seeds (largest absolute median 0.090), and 47 of the 48 combinations of readings agree.\n''',\n\"brain-contrast-performed-unknown\": r'''\n**Result: reproduced.** The performed minus unknown contrasts are LIFG -0.212 [-0.326, -0.092],\nLMFG -0.167 [-0.298, -0.033], LSTG -0.210 [-0.379, -0.045] and RMC -0.145 [-0.285, -0.012] (paper\n-0.21, -0.17, -0.21, -0.15). These four are the only substantial ROIs, under all five seeds. Left\nMC (-0.103 [-0.230, 0.023]) meets trend rule (a); right MFG (-0.104 [-0.232, 0.028]) does not.\n''',\n\"brain-inverted-responses\": r'''\n**Result: reproduced.** At the largest mean estimation error in the performed rows (36.13), the\npredicted HbO-HbR is below 0 in all four ROIs (-4.94 to -4.24, upper bounds -0.23 to -1.73). At an\nerror of 0 it is higher, with 95% HPDs including 0 (medians -0.33 to 2.49), under all five seeds.\nThe raw values agree: in each ROI the participants with the top fifth of errors have a negative\nmean HbO-HbR (-5.51 to -2.68).\n''',\n\"body-competence-moderation\": r'''\n**Result: partially reproduced.** In Analysis.Rmd's model (performed condition, four ROIs, 90 rows\nfrom 41 participants), the slope at +1 SD of body competence has an HPD below 0 in left IFG, left\nSTG and right IPL (upper bounds -0.042, -0.017, -0.015) but not in right MC (0.018). The slope at\nthe mean is substantial in left IFG (-0.146 [-0.277, -0.009]), against the claim. No pairwise\ndifference between levels is substantial. The full pattern holds in left STG and right IPL, two of\nfour ROIs, under all five seeds. The claims file's readings (a) and (b) give the pattern in\nbetween none and two of the four ROIs.\n''',\n}\n\nSUMMARY = r'''\n## Summary\n\n| Claim | Outcome |\n|---|---|\n| sample-descriptives | reproduced |\n| underestimation-both-conditions | reproduced |\n| less-underestimation-performed | reproduced |\n| body-competence-empathy-negative | reproduced (seed-sensitive: one of five seeds puts the empathy bound at 0.01) |\n| self-esteem-autistic-trends | reproduced |\n| extraversion-body-perception-none | reproduced |\n| trait-slopes-no-condition-difference | reproduced |\n| enjoyment-negative | reproduced |\n| complexity-negative | reproduced |\n| recognition-none | reproduced |\n| brain-aggregated-ipl-trends | reproduced |\n| brain-performed-negative | reproduced |\n| brain-unknown-none | reproduced |\n| brain-contrast-performed-unknown | reproduced |\n| brain-inverted-responses | reproduced |\n| body-competence-moderation | partially reproduced |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning\nand the differences from the paper's method.\n\n**How the analysis differs from the paper's.** The models are refit in Python with numpyro's NUTS\nsampler in place of Stan, with brms's parameterisation and the priors stored in the authors'\nfitted models. The fits that decide each outcome use the script's draws (4 x 8000). The variants\nuse fewer draws, so their HPD bounds can differ from the main fit's by a few thousandths. The\ndetails the paper leaves open (priors, the rows of each model, scales, the recognition variable,\nthe HbO-HbR selection) are taken from Analysis.Rmd. Each reading the claims file names is run as\nwell.\n\n**What was found about the dataset.** The deposited tables and the deposited script reproduce the\npaper's numbers. The trait model's numbers come out only with the fNIRS priors that the deposited\n`beh_m1.rds` stores, not with the behavioural priors the script assigns to it; with the script's\npriors the trait slopes are about twice the reported ones. The trial table lacks 42 of 1720\ndyad-video trials (11 participants), with no note on why. The per-trial `Accuracy` and `Empathy`\ncolumns are not described, and the trial `Accuracy` disagrees with `accuracy_rates.csv` for 11 of\n43 participants in the performed condition. The OSF API listing could not be read during this run\n(server errors); every file read was checked against the target list's SHA-256.\n'''\n"
}
```

```
File created successfully at: /tmp/claude/results.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd /tmp/claude; python - <<'EOF'
p='build_nb.py'; t=open(p).read()
t=t.replace('''exec(open(sys.argv[1]).read())
''','''exec(open(sys.argv[1]).read())
if len(sys.argv) > 3:
    ns = {}
    exec(open(sys.argv[3]).read(), ns)
    for claim, text in ns["RESULTS"].items():
        last = max(i for i, c in enumerate(cells) if f"claim:{claim}" in c.metadata.get("tags", []))
        cells.insert(last + 1, nbf.v4.new_markdown_cell(text.strip("\\n")))
    assert cells[-1].cell_type == "markdown" and "Summary" in cells[-1].source
    cells[-1] = nbf.v4.new_markdown_cell(ns["SUMMARY"].strip("\\n"))
''')
open(p,'w').write(t)
EOF
cd  source $TMPDIR/v/bin/activate; python /tmp/claude/build_nb.py /tmp/claude/cells.py entries/moffat-2025/reproduce_moffat_2025.ipynb /tmp/claude/results.py && python -c "
import json;nb=json.load(open('entries/moffat-2025/reproduce_moffat_2025.ipynb'));print(len(nb['cells']), sum('Result:' in ''.join(c['source']) for c in nb['cells']))"
```

```
73 16
```

**Agent**

Conclusion numbers checked against the outputs. Writing the entry README before the final run, since the run's stamp covers the entry's files.

**Agent calls Bash**

```bash
cd /tmp/claude; python - <<'EOF'
p='results.py'; t=open(p).read()
old='''draws in the table of readings, the same reading gives an upper bound of -0.001 and so a
substantial right IPL. The other readings give a reproduced result in 2 of 48 combinations and a
partial one in 31.'''
new='''draws in the table of readings, the same reading gives an upper bound of -0.001 and so a
substantial right IPL. Over the 48 combinations of readings in that table, 2 give a reproduced
result and 31 a partial one.'''
assert old in t; open(p,'w').write(t.replace(old,new))
EOF
cat > entries/moffat-2025/README.md <<'EOF'
# Moffat and Cross (2025) from OSF wh2m3

Tests the findings of [Moffat and Cross (2025)](https://doi.org/10.1162/imag.a.962) on
[OSF:wh2m3](https://osf.io/wh2m3/), which holds the trial-level synchrony estimates and enjoyment
ratings of 43 participants, the kinematic measures of the 40 dyad videos, the trait scores, the
recognition rates, the per-ROI fNIRS GLM estimates, and the authors' analysis script and fitted
models. Every file is at version 1.

| Claim | Outcome |
|---|---|
| Descriptive statistics (Supplementary Table 1) | Reproduced |
| Underestimation in both conditions | Reproduced |
| Less underestimation for performed movements | Reproduced |
| Body competence and empathy go with less underestimation | Reproduced (seed-sensitive) |
| Self-esteem and autistic traits: trends | Reproduced |
| Extraversion and body perception: no association | Reproduced |
| No trait slope differs between conditions | Reproduced |
| Enjoyment goes with less underestimation | Reproduced |
| Complexity goes with less underestimation | Reproduced |
| Recognition: no association | Reproduced |
| Brain, conditions aggregated: IPL trends only | Reproduced |
| Brain, performed: left IFG, STG, right MC, IPL | Reproduced |
| Brain, unknown: no association | Reproduced |
| Brain, performed minus unknown contrasts | Reproduced |
| Inverted responses with large underestimation | Reproduced |
| Body competence moderation (exploratory) | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper's numbers come out of the deposited data with the deposited script's models, refit
here in Python. The trait model's reported slopes need the fNIRS priors that the deposited fit
`beh_m1.rds` stores; the priors the script assigns to it give slopes about twice as large. The
attempt record, with the reasons and the differences from the paper's method, is
[`attempts/moffat-2025-01.yaml`](../../attempts/moffat-2025-01.yaml).

Checks made on the data: the files' hashes against the target list; participant, trial, video,
ROI and condition counts; ranges of every variable used; the age summary against the Methods; the
data stored in the deposited trait-model fit against the tables; and a contrast of motor HbO
between mirroring and viewing, consistent with the condition labels. The fNIRS table holds GLM
estimates only, so their timing against the trials cannot be checked.

- `reproduce_moffat_2025.ipynb`: the analysis. It takes about 40 minutes, almost all of it
  sampling about 170 Bayesian model fits.
- `synchrony.py`: loading the tables as Analysis.Rmd prepares them, brms-style Gaussian multilevel
  models in numpyro, emmeans-style estimates and HPD intervals, and readers for the priors and
  data stored in the authors' fitted models. Other notebooks on this project can import it.
EOF
cd  source $TMPDIR/v/bin/activate; python /tmp/claude/build_nb.py /tmp/claude/cells.py entries/moffat-2025/reproduce_moffat_2025.ipynb /tmp/claude/results.py; deactivate; date -u; python tools/entry.py all entries/moffat-2025 2>&1 | tail -4; date -u
```

```
Mon Dec 21 02:43:28 UTC 2026
Installed kernelspec registry-moffat-2025 in executed/moffat-2025/.venv/share/jupyter/kernels/registry-moffat-2025
0 error(s)
pass  reproduce_moffat_2025.ipynb  (2241 s)
Mon Dec 21 03:21:04 UTC 2026
```

**Agent**

Final run passed (37 min). Checking that its outputs match the numbers the conclusions cite.

**Agent calls Bash**

```bash
cd  source $TMPDIR/v/bin/activate; python - <<'EOF' > $TMPDIR/out3.txt
import json
nb=json.load(open('executed/moffat-2025/reproduce_moffat_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    out=''.join(''.join(o.get('text','')) if o['output_type']=='stream' else str(o.get('data',{}).get('text/plain','')) for o in c['outputs'])
    print(f'##### cell {c["metadata"].get("tags")}'); print(out)
EOF
sed -i 's/^##### cell [0-9]* /##### cell /' $TMPDIR/out2.txt; diff $TMPDIR/out2.txt $TMPDIR/out3.txt | head -40
```

```
4c4
< loaded 5 tables from OSF:wh2m3 in 8 s; each matched its SHA-256
---
> loaded 5 tables from OSF:wh2m3 in 9 s; each matched its SHA-256
7,8c7,47
< The OSF API listing could not be read now: no JSON from https://api.osf.io/v2/nodes/wh2m3/files/osfstorage/68345beb2b71a9d18da4daa0/ after 3 tries
< Each file read is still checked against the target list's SHA-256 (synchrony.read_bytes).
---
>   provider                                        path     size  current_version
> osfstorage            Data and Code/accuracy_rates.csv     1237                1
> osfstorage     Data and Code/behavioural_data_long.csv   146190                1
> osfstorage      Data and Code/ROI_results_16s_TDDR.csv   408347                1
> osfstorage        Data and Code/objective_measures.csv     2241                1
> osfstorage                    Data and Code/scores.csv     2041                1
> osfstorage              Data and Code/Trait_plots.html  1318705                1
> osfstorage                    Data and Code/data.Rproj      253                1
> osfstorage               Data and Code/Trait_plots.Rmd     2702                1
> osfstorage             Data and Code/models/beh_m1.rds 33861738                1
> osfstorage            Data and Code/models/dif_bcq.rds 33571865                1
> osfstorage             Data and Code/models/enj_m1.rds 30910855                1
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
diff <(sed '1,50d' $TMPDIR/out2.txt) <(sed '1,89d' $TMPDIR/out3.txt) | head -20; grep -c "" $TMPDIR/out3.txt
```

```
77c77
< 8 fits in 59 s
---
> 8 fits in 60 s
309c309
< 6 fits in 49 s
---
> 6 fits in 50 s
327c327
< 48 fits in 515 s; rows per reading: opposite 603, all 1032
---
> 48 fits in 519 s; rows per reading: opposite 603, all 1032
597c597
< 9 fits in 89 s
---
> 9 fits in 90 s
660c660
< notebook ran in 39.4 min
---
> notebook ran in 37.2 min
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^findings" -A 60 attempts/fouke-2025-01.yaml | head -90; ls schemas 2>/dev/null | head; ls questions | head -3
```

```
244:findings:
245-- kind: data_missing
246-  statement: The dandiset holds only the freely swimming tracking of Figure 1 and Figure S1. The
247-    two-photon imaging and the head-fixed tail tracking behind Figures 2 to 4 are not in it, and
248-    the GitLab repository the paper names for all behavioural and imaging data holds analysis
249-    notebooks only. Nine of the paper's main findings cannot be tested.
250-- kind: metadata_insufficient
251-  statement: The stimulus codes 0 to 20 have no names or description in the files or the
252-    dandiset metadata. They can be named only from the paper's analysis notebook and the protocol
253-    file of its stimulus software.
254-- kind: code_mismatch
255-  statement: The paper's analysis notebook labels code 9 as lateral right and 11 as lateral left,
256-    while its conversion of the stimulus software's names gives the reverse (it carries a remap
257-    that swaps them). The data do not settle which is right; zebrafish barely turn to either, and
258-    Danionella turn more to the right for code 11, which fits the stimulus software's assignment
259-    only if the fish turn with lateral motion.
260-- kind: metadata_error
261-  statement: Subject ids 0 to 11 are each used for one zebrafish and one Danionella cerebrum, so
262-    subject_id does not identify an animal. The archive's summary counts 25 subjects and lists
263-    only Danio rerio; the files hold 37 fish of two species.
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(s.get('required'), list(s['properties']))
for k in ['datasets','provenance','outcomes','findings','inputs']:
    print(k, json.dumps(s['properties'][k])[:1500])
print(json.dumps(s.get('$defs',s.get('definitions',{})))[:4000])
EOF
```

```
['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes'] ['schema_version', 'id', 'datasets', 'missing_datasets', 'paper', 'date', 'entry', 'deprecated', 'provenance', 'outcomes', 'verifications', 'findings', 'reconciliation', 'inputs', 'findings_review']
datasets {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "version": {"description": "The version the attempt read, e.g. 0.220127.0436, or draft.", "type": "string", "minLength": 1}, "modified": {"description": "For a version that can still change, such as a draft, when the archive says it was last modified. A published version is fixed and needs none; it usually has a DOI instead.", "type": "string", "format": "date-time"}, "doi": {"description": "The DOI of the version read, when it has one: an identifier that holds across archives.", "type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$"}, "relation": {"description": "primary: the data the paper was published with; reuses: data the paper reuses from another study.", "enum": ["primary", "reuses"]}}, "if": {"properties": {"archive": {"const": "dandi"}}}, "then": {"properties": {"id"
provenance {"type": "object", "additionalProperties": false, "required": ["kind", "accountable"], "properties": {"kind": {"enum": ["agent", "person"]}, "accountable": {"description": "The person or organisation 
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(list(s['properties']['outcomes']['items']['properties']))
print(list(s['properties']['findings']['items']['properties']))
print(s['properties']['schema_version'])
EOF
head -5 attempts/*.yaml | grep -h schema_version | sort | uniq -c
```

```
['claim', 'outcome', 'blocked_by', 'notes', 'notebook', 'output', 'measured', 'deviations', 'assumed', 'seed_sensitive', 'proposed']
['kind', 'statement', 'found', 'about', 'severity', 'datasets', 'versions', 'fixed_in', 'notebook', 'output']
{'const': 3}
    539 schema_version: 3
```

**Agent**

Writing the attempt record.

**Agent calls Write**

```json
{
 "file_path": "attempts/moffat-2025-01.yaml",
 "content": "schema_version: 3\nid: moffat-2025-01\ndatasets:\n- archive: osf\n  id: wh2m3\n  version: '2025-08-06T06:48:58.707581'\n  relation: primary\npaper: doi:10.1162/imag.a.962\ndate: 2026-12-21\nentry: moffat-2025\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/50704280468\noutcomes:\n- claim: sample-descriptives\n  outcome: reproduced\n  notebook: reproduce_moffat_2025.ipynb\n  output: claim:sample-descriptives\n  measured:\n  - 43\n  - 67.92\n  - 58.80\n  - 85.02\n  - 0.0601\n  - 17.09\n  - 19.53\n  notes: Over the 1678 trials of 43 participants, estimated synchrony 67.92 (SD 20.06), enjoyment\n    58.80 (SD 21.30), measured synchrony x 100 85.02 (SD 8.77), complexity 0.0601 (SD 0.0195),\n    estimation error 17.09 (SD 19.53). Over the 40 videos measured synchrony is 85.03 and\n    complexity 0.0601, so both readings of the criterion match. The SDs the claim states without\n    expected values also agree (20, 21, 8.8, 0.02).\n  deviations:\n  - Means over the trial rows, as Analysis.Rmd builds Supplementary Table 1 (`st(behav3)`); the\n    trial table holds 1678 of the 1720 dyad-video trials the design implies.\n- claim: underestimation-both-conditions\n  outcome: reproduced\n  notebook: reproduce_moffat_2025.ipynb\n  output: claim:underestimation-both-conditions\n  measured:\n  - 14.36\n  - 19.06\n  notes: With the priors stored in the deposited fit beh_m1.rds, on trials, performed 14.36 [12.05,\n    16.75] and unknown 19.06 [16.74, 21.41] (paper 14.40 [12.10, 16.80] and 19.10 [16.80, 21.40]).\n    Over the five seeds 14.36 to 14.40 and 19.06 to 19.11. Every converged reading of the priors\n    (deposited fit, script, brms default, normal(0, SD of y)) and of the rows (trials, participant\n    means) gives positive HPDs and estimates within tolerance, from 14.24 to 15.18 and 19.01 to\n    20.25. One variant, the script's behavioural priors on participant means, did not converge\n    (R-hat 2.89, 1039 divergent transitions) and is not used.\n  deviations:\n  - The model is refit in Python with numpyro's NUTS sampler in place of brms and Stan, with brms's\n    parameterisation (centred predictors, intercept prior on the centred intercept, non-centred\n    random intercepts); estimates as emmeans gives them (posterior median, 95% HPD by the method of\n    coda::HPDinterval). The fits that decide the outcome use the script's 4 chains of 8000 draws\n    after 2000 warm-up.\n  - The priors, which the paper does not give, are taken from the authors' fitted model\n    beh_m1.rds in the dataset (normal(0, 7) intercept, normal(0, 2) slopes, normal(0, 1) SD,\n    normal(0, 0.5) sigma). Analysis.Rmd assigns this model the behavioural priors (normal(50, 10),\n    normal(0, 10), normal(0, 1)), but the fit it loads from file was made with the fNIRS priors\n    (finding below). Both, and the claims file's readings O1 (a) and (b), are run.\n  - The rows are trials, as Analysis.Rmd fits `behav3`; participant means are run as the claims\n    file's other reading.\n- claim: less-underestimation-performed\n  outcome: reproduced\n  notebook: reproduce_moffat_2025.ipynb\n  output: claim:less-underestimation-performed\n  measured: -4.70\n  notes: Performed minus unknown -4.70 [-5.90, -3.53] (paper -4.72 [-5.93, -3.55]); five seeds\n    -4.71 to -4.70. All converged readings give an HPD below 0 and an estimate within tolerance\n    (-5.20 to -4.71).\n  deviations:\n  - As for underestimation-both-conditions (sampler, priors from beh_m1.rds, trial rows).\n- claim: body-competence-empathy-negative\n  outcome: reproduced\n  seed_sensitive: true\n  notebook: reproduce_moffat_2025.ipynb\n  output: claim:body-competence-empathy-negative\n  measured:\n  - -2.25\n  - -2.26\n  notes: With the deposited fit's priors, on trials, slopes averaged over conditions, body\n    competence -2.25 [-4.44, -0.10] and empathy -2.26 [-4.39, -0.03] (paper -2.27 [-4.36, -0.05]\n    and -2.25 [-4.42, -0.09]). Over the five seeds body competence -2.25 to -2.22 and empathy -2.26\n    to -2.24; the empathy upper bound ranges from -0.09 to 0.01, and under seed +4000 it is 0.01, so\n    that run is partially reproduced. With the script's behavioural priors the slopes are about\n    twice as large, -4.23 [-6.87, -1.56] and -4.09 [-6.70, -1.39], still within tolerance and below\n    0, so the claim holds under both readings taken from the authors' code. Under the claims file's\n    readings O1 (a), brms default priors, -4.42 [-8.60, 0.07] and -4.19 [-8.38, 0.25], and O1 (b),\n    -4.28 [-8.52, 0.02] and -4.10 [-8.51, 0.26], both HPDs reach above 0 and the claim does not hold.\n    In the performed condition alone (O3 b) the deposited-fit reading gives body competence -2.62\n    [-4.88, -0.47] and empathy -2.08 [-4.34, 0.00], partially reproduced.\n  deviations:\n  - As for underestimation-both-conditions (sampler, priors from beh_m1.rds, trial rows).\n  - The outcome holds under the priors of the authors' code (fit and script) and not under the\n    claims file's prior readings O1 (a) and (b); the criterion accepts a reading.\n- claim: self-esteem-autistic-trends\n  outcome: reproduced\n  notebook: reproduce_moffat_2025.ipynb\n  output: claim:self-esteem-autistic-trends\n  measured:\n  - 1.75\n  - 1.63\n  notes: With the deposited fit's priors, self-esteem 1.75 [-0.54, 3.94] and autistic traits 1.63\n    [-0.69, 4.13] (paper 1.76 [-0.44, 3.99] and 1.66 [-0.83, 3.98]); five seeds 1.74 to 1.77 and\n    1.61 to 1.65, all with HPDs including 0. Under brms default priors (O1 a) the claim also holds,\n    3.49 [-1.34, 7.95] and 3.46 [-1.90, 8.65]. Under the script's behavioural priors the\n    self-esteem HPD excludes 0 (3.38 [0.63, 6.22]), a partial result. Trend rule in the\n    deposited-fit reading (averaged slopes), self-esteem meets readings (a) and (c) of O2 and\n    autistic traits only (c), with 0.099 of the posterior on the opposite sign, as the claims file\n    expected from the paper's own values.\n  deviations:\n  - As for underestimation-both-conditions (sampler, priors from beh_m1.rds, trial rows).\n- claim: extraversion-body-perception-none\n  outcome: reproduced\n  notebook: reproduce_moffat_2025.ipynb\n  output: claim:extraversion-body-perception-none\n  notes: On the paper's test as the criterion fixes it (brms default priors, slopes averaged over\n    conditions, trial rows), extraversion 0.15 [-4.60, 4.66] and body perception 1.69 [-2.71,\n    5.87]; both include 0 under all five seeds and every converged reading. With the deposited\n    fit's priors -0.11 [-2.33, 2.04] and 1.21 [-0.86, 3.26] (paper -0.10 and 1.16).\n  deviations:\n  - Sampler as for underestimation-both-conditions. The criterion fixes brms default priors; the\n    rows (trials) are Analysis.Rmd's.\n- claim: trait-slopes-no-condition-difference\n  outcome: reproduced\n  notebook: reproduce_moffat_2025.ipynb\n  output: claim:trait-slopes-no-condition-difference\n  notes: With brms default priors on trials, all six performed minus unknown slope contrasts have\n    HPDs including 0 under all five seeds; the largest is body competence, -1.22 [-2.95, 0.52]. With\n    the deposited fit's priors the contrasts match the authors' printed ones (body competence -0.80\n    [-2.14, 0.55], paper output -0.805). One variant, normal(0, SD of y) priors on participant\n    means, gives a body competence contrast of -1.27 [-2.74, -0.00].\n  deviations:\n  - Sampler as for underestimation-both-conditions. The criterion fixes brms default priors; the\n    rows (trials) are Analysis.Rmd's.\n- claim: enjoyment-negative\n  outcome: reproduced\n  notebook: reproduce_moffat_2025.ipynb\n  output: claim:enjoyment-negative\n  measured:\n  - -0.404\n  - 0.052\n  notes: Analysis.Rmd's model (reading a, raw enjoyment, behavioural priors, as stored in\n    enj_m1.rds) gives a slope of -0.404 [-0.445, -0.363] and a performed minus unknown contrast of\n    0.052 [-0.012, 0.113]; five seeds give -0.404 and 0.052 each time, the contrast HPD always\n    including 0. All readings of model (a) reproduce the claim. In reading (b), enjoyment added to\n    the trait model, the contrast HPD excludes 0 (0.065 [0.004, 0.130]). The paper prints the\n    slope's lower bound as -0.46; the authors' rendered output gives -0.445, as here.\n  deviations:\n  - The model formula, the raw scale and the priors are Analysis.Rmd's (model enj_m1); the paper\n    gives none. Sampler as for underestimation-both-conditions.\n- claim: complexity-negative\n  outcome: reproduced\n  notebook: reproduce_moffat_2025.ipynb\n  output: claim:complexity-negative\n  measured:\n  - -35.70\n  - 12.70\n  notes: Analysis.Rmd's model with raw sample entropy and the behavioural priors gives a slope of\n    -35.70 [-54.65, -16.48] and a contrast of 12.70 [-5.95, 31.02] (paper -35.60 and 12.70); five\n    seeds -35.72 to -35.60. The slope's size depends on the prior. With brms default (flat) slope\n    priors it is -145.34 [-180.84, -106.47], with normal(0, SD of y) -81.00, outside tolerance in\n    both, while the HPD stays below 0 and the contrast includes 0. Z-scored complexity gives -2.84\n    [-3.57, -2.10] per SD under every prior.\n  deviations:\n  - The model formula, the raw scale and the priors are Analysis.Rmd's (model pred_m1). Sampler as\n    for underestimation-both-conditions.\n- claim: recognition-none\n  outcome: reproduced\n  notebook: reproduce_moffat_2025.ipynb\n  output: claim:recognition-none\n  notes: The reading nearest -2.96 is Analysis.Rmd's, the per-condition recognition rate of\n    accuracy_rates.csv with sigma varying by condition and the script's behavioural priors, -2.80\n    [-10.76, 4.88]; five seeds -2.95 to -2.79, HPD including 0 each time. With brms default priors\n    the same model gives -1.12 [-9.64, 7.74]. The claims file's per-trial readings rest on the\n    trial column Accuracy, which is not described. As correct recognition it gives 0.46 [-2.28,\n    3.35] (model 1) and 0.36 (model 2), including 0. As the response \"performed\" it gives -4.16\n    [-7.01, -1.48] and -3.96 [-6.80, -1.17], excluding 0.\n  deviations:\n  - The recognition variable and the model (distributional, sigma by condition) are Analysis.Rmd's\n    (rec_m1); the criterion's rule picks the reading nearest the paper's estimate. The criterion\n    fixes brms default priors, and under them the nearest reading is the same model (-1.12); the\n    script's priors give the value nearest -2.96. Both include 0.\n- claim: brain-aggregated-ipl-trends\n  outcome: reproduced\n  notebook: reproduce_moffat_2025.ipynb\n  output: claim:brain-aggregated-ipl-trends\n  measured:\n  - -0.085\n  - -0.104\n  notes: In Analysis.Rmd's reading (opposite-sign rows, 603 of 1032; estimation error per\n    participant and condition, raw; recognition rates of accuracy_rates.csv; fNIRS priors), left\n    IPL -0.085 [-0.189, 0.017] and right IPL -0.104 [-0.210, 0.006] (paper -0.09 [-0.19, 0.01] and\n    -0.10 [-0.21, 0.00]); no ROI substantial and both IPL slopes meet trend rules (a), (b) and (c),\n    under all five seeds. The right IPL upper bound is 0.000 to 0.006 over the seeds, at the edge;\n    in the variant table, with 4000 draws, the same reading gives -0.001, a substantial right IPL.\n    Over the 48 combinations of readings in that table, 2 reproduce the claim, 31 partially and 15\n    not.\n  deviations:\n  - The model is Analysis.Rmd's dif_m1, which adds condition interactions with recognition and\n    enjoyment to the paper's formula; rows, error and recognition as in the notes, all from the\n    script. Sampler as for underestimation-both-conditions.\n- claim: brain-performed-negative\n  outcome: reproduced\n  notebook: reproduce_moffat_2025.ipynb\n  output: claim:brain-performed-negative\n  notes: Performed-condition slopes LIFG -0.124 [-0.240, -0.005], LSTG -0.187 [-0.334, -0.038], RMC\n    -0.129 [-0.252, -0.004] and RIPL -0.157 [-0.283, -0.028], all below 0 under the five seeds; the\n    trend ROIs by rule (a) are exactly left PMC, MC and IPL and right MFG. These equal the authors'\n    printed table (estimates_ROIs.csv) to two decimals. Over the 48 combinations of readings, 6\n    give all four ROIs, 31 two or three, 11 fewer.\n  deviations:\n  - As for brain-aggregated-ipl-trends.\n- claim: brain-unknown-none\n  outcome: reproduced\n  notebook: reproduce_moffat_2025.ipynb\n  output: claim:brain-unknown-none\n  notes: No unknown-condition slope has an HPD excluding 0 under any of the five seeds (largest\n    absolute median 0.090, left IFG 0.089 [-0.028, 0.200]); 47 of the 48 combinations of readings\n    agree.\n  deviations:\n  - As for brain-aggregated-ipl-trends.\n- claim: brain-contrast-performed-unknown\n  outcome: reproduced\n  notebook: reproduce_moffat_2025.ipynb\n  output: claim:brain-contrast-performed-unknown\n  measured:\n  - -0.212\n  - -0.167\n  - -0.210\n  - -0.145\n  notes: Performed minus unknown, LIFG -0.212 [-0.326, -0.092], LMFG -0.167 [-0.298, -0.033], LSTG\n    -0.210 [-0.379, -0.045], RMC -0.145 [-0.285, -0.012]; these are the only substantial ROIs under\n    all five seeds, the others include 0. Left MC (-0.103 [-0.230, 0.023]) meets trend rule (a),\n    right MFG (-0.104 [-0.232, 0.028]) does not. Over the 48 combinations, 3 reproduce the claim,\n    30 partially.\n  deviations:\n  - As for brain-aggregated-ipl-trends.\n- claim: brain-inverted-responses\n  outcome: reproduced\n  notebook: reproduce_moffat_2025.ipynb\n  output: claim:brain-inverted-responses\n  notes: At the largest mean estimation error in the performed rows (36.13), predicted HbO-HbR is\n    -4.94 to -4.24 across the four ROIs, with upper bounds from -1.73 to -0.23; at an error of 0 it\n    is -0.33 to 2.49 with HPDs including 0, under all five seeds. In the raw data, the top fifth of\n    errors has a negative mean HbO-HbR in each ROI (-5.51 to -2.68).\n  deviations:\n  - The points at which the description of Fig. 3B is judged are the claims file's; the model and\n    readings as for brain-aggregated-ipl-trends.\n- claim: body-competence-moderation\n  outcome: partially_reproduced\n  notebook: reproduce_moffat_2025.ipynb\n  output: claim:body-competence-moderation\n  notes: In Analysis.Rmd's model (dif ~ error x ROI x body competence + (1|ID), performed\n    condition, the four ROIs, 90 rows from 41 participants), the slope at +1 SD has an HPD below 0\n    in left IFG, left STG and right IPL (upper bounds -0.042, -0.017, -0.015) but not right MC\n    (0.018). The slope at the mean is substantial in left IFG (-0.146 [-0.277, -0.009]), against the\n    claim. No pairwise difference between levels is substantial. The pattern holds in left STG and\n    right IPL, 2 of 4, under all five seeds. Under the claims file's readings (a) and (b), with\n    three priors each, it holds in 0 to 2 of the four ROIs.\n  deviations:\n  - The model is Analysis.Rmd's dif_bcq, which the claims file did not list among its readings;\n    its readings (a) and (b) are run as variants. Priors as stored in dif_bcq.rds. Sampler as for\n    underestimation-both-conditions.\nfindings:\n- kind: data_missing\n  about: data\n  severity: minor\n  statement: The trial table (behavioural_data_long.csv) holds 1678 dyad-video trials, not the 1720\n    that 43 participants watching 40 dyad videos make. Eleven participants have fewer (two have 30,\n    two 36, seven 38), the same number in each condition. Neither the project nor the paper says\n    why.\n  notebook: reproduce_moffat_2025.ipynb\n  output: finding-missing-trials\n- kind: metadata_insufficient\n  about: data\n  severity: major\n  statement: The recognition measures are not described and disagree. behavioural_data_long.csv has\n    per-trial columns Accuracy (0 or 1) and Empathy (-100 to 100) with no description.\n    accuracy_rates.csv gives a performed_rate and an unknown_rate per participant, which the\n    analysis script uses as recognition accuracy. The unknown_rate equals 1 minus the mean trial\n    Accuracy in the unknown condition for all 43 participants, so it is a rate of \"performed\"\n    responses, not of correct ones. The performed_rate differs from the mean trial Accuracy in the\n    performed condition for 11 of 43 participants (for sub-101, 0.75 against 1.00). Whether the\n    recognition claim holds depends on which of these is meant.\n  notebook: reproduce_moffat_2025.ipynb\n  output: finding-accuracy-columns\n- kind: code_mismatch\n  statement: The trait model the paper reports (beh_m1) was fit with the fNIRS priors (normal(0, 2)\n    on slopes, normal(0, 0.5) on sigma), as its deposited fit stores them, while Analysis.Rmd\n    assigns it the behavioural priors (normal(0, 10) on slopes). The script redefines\n    `weakly_informative_priors` for the fNIRS models, and the cached fit evidently came from a\n    session where that had happened. With the script's stated priors the trait slopes are about\n    twice the reported ones (body competence -4.23, empathy -4.09, self-esteem 3.38 with an HPD\n    excluding 0), and the residual SD is 15.3 in place of 12.9. The paper says only that weakly\n    informed priors let the data dominate. Question for the authors, which priors were intended\n    for the trait model?\n  notebook: reproduce_moffat_2025.ipynb\n  output: finding-beh-m1-priors\n- kind: other\n  about: paper\n  statement: The reported complexity slope (-35.60) is shaped by the prior. Complexity enters in raw\n    sample entropy (SD 0.02), where a slope of normal(0, 10) prior is narrow; with flat slope priors\n    the slope is -145.3 and with normal(0, SD of the outcome) -81.0. The Methods say predictors\n    were z-scored and priors weakly informative, neither of which holds for this model. The sign\n    and the contrast between conditions do not depend on it.\n  notebook: reproduce_moffat_2025.ipynb\n  output: claim:complexity-negative\n- kind: paper_inconsistency\n  statement: The Results give the enjoyment slope's HPD as -0.46 to -0.36; the authors' own\n    rendered output (Analysis.html) and this attempt give -0.445 to -0.363.\n"
}
```

```
File created successfully at: attempts/moffat-2025-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd /tmp/claude; python - <<'EOF'
p='results.py'; t=open(p).read()
old='''43 participants in the performed condition. The OSF API listing could not be read during this run
(server errors); every file read was checked against the target list's SHA-256.'''
new='''43 participants in the performed condition. Every file read was checked against the target
list's SHA-256; the OSF API, which lists the current versions, returned server errors at times
during this work, and the notebook says so when it does.'''
assert old in t; open(p,'w').write(t.replace(old,new))
EOF
cd  grep -nE "^ +[^-#][^:]*: " attempts/moffat-2025-01.yaml | grep -vE "^\s*[0-9]+:\s+(- )?[a-z_]+: " | head; python -c "import yaml;yaml.safe_load(open('attempts/moffat-2025-01.yaml'))" && echo yaml ok; python tools/entry.py check entries/moffat-2025 2>&1 | tail -15
```

```
yaml ok
0 error(s)
```

**Agent**

Checking two record numbers against the executed output.

**Agent calls Bash**

```bash
grep -n -A14 "brain-unknown-none'\]" $TMPDIR/out3.txt | sed -n 1,20p
```

```
568:##### cell ['claim:brain-unknown-none']
569-over the 48 combinations: {'reproduced': 47, 'not_reproduced': 1}
570-seed +0: substantial ROIs []; largest |median| 0.089 -> reproduced
571-seed +1000: substantial ROIs []; largest |median| 0.090 -> reproduced
572-seed +2000: substantial ROIs []; largest |median| 0.090 -> reproduced
573-seed +3000: substantial ROIs []; largest |median| 0.090 -> reproduced
574-seed +4000: substantial ROIs []; largest |median| 0.089 -> reproduced
575-      median  lower  upper  substantial
576-LIFG   0.089 -0.027  0.206        False
577-LMFG   0.076 -0.048  0.202        False
578-LPMC  -0.022 -0.148  0.108        False
579-LMC   -0.004 -0.120  0.118        False
580-LSTG   0.025 -0.129  0.180        False
581-LIPL  -0.054 -0.176  0.071        False
582-RIFG  -0.000 -0.118  0.119        False
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='attempts/moffat-2025-01.yaml'; t=open(p).read()
reps=[("means) gives positive HPDs and estimates within tolerance, from 14.24 to 15.18 and 19.01 to\n    20.25.","means) gives positive HPDs and estimates within tolerance, from 14.24 to 15.01 and 19.01 to\n    20.15."),
("absolute median 0.090, left IFG 0.089 [-0.028, 0.200]); 47","absolute median 0.090, left IFG 0.089 [-0.027, 0.206]); 47"),
("    trend ROIs by rule (a) are exactly left PMC, MC and IPL and right MFG. These equal the authors'\n    printed table (estimates_ROIs.csv) to two decimals. Over","    trend ROIs by rule (a) are exactly left PMC, MC and IPL and right MFG. Over"),
("sample entropy (SD 0.02), where a slope of normal(0, 10) prior is narrow; with flat slope priors","sample entropy (SD 0.02), on which scale the normal(0, 10) slope prior is narrow; with flat priors"),
]
for a,b in reps:
    assert a in t, a; t=t.replace(a,b)
open(p,'w').write(t)
EOF
source $TMPDIR/v/bin/activate; python /tmp/claude/build_nb.py /tmp/claude/cells.py entries/moffat-2025/reproduce_moffat_2025.ipynb /tmp/claude/results.py; deactivate; date -u; python tools/entry.py all entries/moffat-2025 2>&1 | tail -3; date -u
```

```
Mon Dec 21 03:22:51 UTC 2026
Installed kernelspec registry-moffat-2025 in executed/moffat-2025/.venv/share/jupyter/kernels/registry-moffat-2025
0 error(s)
pass  reproduce_moffat_2025.ipynb  (2246 s)
Mon Dec 21 04:00:32 UTC 2026
```

**Agent**

Final run passed. Checking the outputs are unchanged, scanning the prose rules, then building the handover.

**Agent calls Bash**

```bash
cd  source $TMPDIR/v/bin/activate; python - <<'EOF' > $TMPDIR/out4.txt
import json
nb=json.load(open('executed/moffat-2025/reproduce_moffat_2025.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    out=''.join(''.join(o.get('text','')) if o['output_type']=='stream' else str(o.get('data',{}).get('text/plain','')) for o in c['outputs'])
    print(f'##### cell {c["metadata"].get("tags")}'); print(out)
EOF
diff $TMPDIR/out3.txt $TMPDIR/out4.txt | grep "^[<>]" | grep -v "fits in\|ran in\|loaded 5" | head; deactivate
grep -n "—\|rather\|\*\*" entries/moffat-2025/README.md attempts/moffat-2025-01.yaml entries/moffat-2025/synchrony.py | head; python -c "
import json;nb=json.load(open('entries/moffat-2025/reproduce_moffat_2025.ipynb'))
import re
for c in nb['cells']:
    s=''.join(c['source'])
    for m in re.finditer(r'\*\*[^*]+\*\*',s):
        if not m.group(0).startswith('**Result'): print(m.group(0))
    if '—' in s or 'rather' in s: print('BAD', s[:80])
" | sort | uniq -c; python tools/entry.py handover entries/moffat-2025 2>&1 | tail -3
```

```
entries/moffat-2025/synchrony.py:93:    with fs.open(f"{url}?version={version}", block_size=2**20, size=size) as f:
entries/moffat-2025/synchrony.py:329:            out.append({"level": k, **summary(d)})
entries/moffat-2025/synchrony.py:363:            out.append({"contrast": f"{labels[i]} - {labels[j]}", **summary(D[:, i] - D[:, j])})
      1 **Claims.**
      1 **Code.**
      1 **Dataset.**
      1 **How the analysis differs from the paper's.**
      1 **Paper.**
      1 **What was found about the dataset.**
wrote executed/moffat-2025/handover
```

**Agent calls Bash**

```bash
cd /tmp/claude; sed -i -E 's/\*\*(Paper|Dataset|Code|Claims|How the analysis differs from the paper.s|What was found about the dataset)\.\*\*/\1./' cells.py results.py; grep -c '\*\*' cells.py results.py; cd  source $TMPDIR/v/bin/activate; python /tmp/claude/build_nb.py /tmp/claude/cells.py entries/moffat-2025/reproduce_moffat_2025.ipynb /tmp/claude/results.py; python -c "
import json,re;nb=json.load(open('entries/moffat-2025/reproduce_moffat_2025.ipynb'))
print([m for c in nb['cells'] for m in re.findall(r'\*\*[^*]+\*\*',''.join(c['source'])) if not m.startswith('**Result')])"; deactivate; date -u; python tools/entry.py all entries/moffat-2025 2>&1 | tail -2; date -u
```

```
cells.py:5
results.py:16
[]
Mon Dec 21 04:01:09 UTC 2026
0 error(s)
pass  reproduce_moffat_2025.ipynb  (2253 s)
Mon Dec 21 04:38:58 UTC 2026
```

**Agent calls Bash**

```bash
cd  source $TMPDIR/v/bin/activate; python - <<'EOF' > $TMPDIR/out5.txt
import json
nb=json.load(open('executed/moffat-2025/reproduce_moffat_2025.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    out=''.join(''.join(o.get('text','')) if o['output_type']=='stream' else str(o.get('data',{}).get('text/plain','')) for o in c['outputs'])
    print(f'##### cell {c["metadata"].get("tags")}'); print(out)
EOF
deactivate; diff $TMPDIR/out4.txt $TMPDIR/out5.txt | grep "^[<>]" | grep -v "fits in\|ran in\|loaded 5" | head -5; python tools/entry.py handover entries/moffat-2025 2>&1 | tail -2; python tools/entry.py check entries/moffat-2025 2>&1 | tail -2; git status --short; date -u
```

```
wrote executed/moffat-2025/handover
0 error(s)
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? attempts/moffat-2025-01.yaml
?? entries/moffat-2025/
?? scripts
Mon Dec 21 04:39:36 UTC 2026
```

**Agent**

Outputs are identical, check passes and the handover is built. There are untracked dotfiles at the repository root that I did not create; checking what they are.

**Agent calls Bash**

```bash
cd  ls -la .bash_profile .bashrc .gitconfig .mcp.json .profile .ripgreprc .zprofile .zshrc; ls -la .idea .vscode scripts | head -20
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 21 00:56 .bash_profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 21 00:56 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 21 00:56 .gitconfig
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 21 00:56 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 21 00:56 .profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 21 00:56 .ripgreprc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 21 00:56 .zprofile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 21 00:56 .zshrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 21 00:56 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 21 00:56 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 21 00:56 scripts
```

**Agent**

I tested all 16 claims: 15 reproduced and 1 partially reproduced. The entry passes its checks from a clean environment (`entry.py all`, about 38 min per run), and the verifier's package is built in `executed/moffat-2025/handover/`. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| sample-descriptives | reproduced |
| underestimation-both-conditions | reproduced (14.36 / 19.06; paper 14.40 / 19.10) |
| less-underestimation-performed | reproduced (-4.70; paper -4.72) |
| body-competence-empathy-negative | reproduced, seed-sensitive (1 of 5 seeds puts the empathy HPD bound at 0.01) |
| self-esteem-autistic-trends | reproduced |
| extraversion-body-perception-none | reproduced |
| trait-slopes-no-condition-difference | reproduced |
| enjoyment-negative | reproduced (-0.404; paper -0.40) |
| complexity-negative | reproduced (-35.70; paper -35.60) |
| recognition-none | reproduced |
| brain-aggregated-ipl-trends | reproduced (right IPL upper bound 0.000 to 0.006 across seeds, right at 0) |
| brain-performed-negative | reproduced |
| brain-unknown-none | reproduced |
| brain-contrast-performed-unknown | reproduced |
| brain-inverted-responses | reproduced |
| body-competence-moderation | partially reproduced (pattern holds in 2 of 4 ROIs) |

## 2. The dataset

- **Version.** All 27 files in OSF:wh2m3 are at version 1, with sha256 matching the target list. That is the only version, so it is the one pinned.
- **The authors' script.** The project includes the analysis script `Analysis.Rmd`. It settles most details the claims file left open: priors, model formulas, the rows of each model, raw scales, the recognition variable, and keeping only HbO/HbR pairs with opposite signs. I followed it and also ran every reading the claims file names.
- **Main finding (about the paper's code).** The deposited trait-model fit `beh_m1.rds` stores the fNIRS priors (normal(0, 2) on slopes, normal(0, 0.5) on sigma). The script assigns that model the behavioural priors (normal(0, 10) on slopes).
  - Only the stored priors reproduce the paper's trait slopes.
  - With the script's own priors the slopes are about twice as large (body competence -4.23 against -2.27), and the self-esteem interval excludes 0.
  - The data stored inside the fit are identical to the deposited tables, so the difference comes from the priors alone.
  - This is recorded as a question for the authors: which priors were intended for the trait model?
- **Data findings.**
  - 42 of the 1720 expected dyad trials are missing, across 11 participants, with no explanation (rated minor).
  - The per-trial `Accuracy` and `Empathy` columns have no description. `unknown_rate` in `accuracy_rates.csv` turns out to be the share of "performed" responses, not of correct ones. `performed_rate` disagrees with the trial `Accuracy` column for 11 of 43 participants (rated major).
- **Paper findings.**
  - The reported complexity slope depends heavily on the prior: -145 with flat priors against the paper's -35.6. Its sign and the condition contrast do not depend on it.
  - The paper prints the enjoyment HPD lower bound as -0.46; the authors' own rendered output gives -0.445.
- **Assumptions:** none. Every open detail was settled by the authors' code, so no outcome is marked as resting on an assumption.
- **Questions to a reader:** none.

## 3. Where the protocol was unclear

1. **Several claims share one model**, but the seed rule is per claim. I refit each claim's main model under its own seed plus the four offsets. The variant fits use seeds derived from the first claim that uses the model.
2. **The authors' script and their deposited fitted model disagree.** The protocol orders Methods, then code, then other software, but does not cover the code contradicting its own cached output. I took the priors from the deposited fit, since that is what produced the paper's numbers, and showed the script's priors as a variant.
3. **Reading the authors' fitted `.rds` files.** The protocol forbids taking numbers from files. I read them only to check which priors and data each fit used (a finding cell), never to supply a result.
4. **A criterion that accepts "any reading" against step 1.6's "the outcome is the one all readings give".** I followed the claim's criterion. This decides body-competence-empathy-negative: it holds under the code's priors but not under the claims file's prior readings, and the notes say so.
5. **Monte Carlo error near 0.** Some HPD bounds sit within sampling error of 0, and the protocol does not address draw counts. The fits that decide outcomes use the script's 4 × 8000 draws; variants use fewer.
6. **Runtime.** The protocol asks for under 10 minutes; running every reading the claims file names (about 170 Bayesian fits) takes about 38 minutes, under the 60-minute limit.
7. **OSF API outages.** The API returned 500 errors at times. I made the listing cell print the failure instead of stopping, since every file is still checked against its sha256.
8. **Bold labels.** The example entry's notebook header uses bold labels, which your instructions forbid. I removed them.

## 4. Runtime and failures

- The session ran from 00:58 to about 04:40 UTC; the notebook takes about 38 minutes.
- One `entry.py all` run failed on an OSF API 500 error; I fixed it as in point 7 above.
- One variant fit did not converge (script priors on participant means, R-hat 2.89). It is flagged in the notebook and not used for any outcome.
- The repository root has untracked entries (`.bashrc`, `.idea`, `scripts` and others) that are sandbox device mounts created before this run started. I left them alone; they should not be committed.

Files are in `entries/moffat-2025/`:
- `reproduce_moffat_2025.ipynb`
- `synchrony.py`
- `README.md`
- `entry.yaml`
- `requirements.in`
- `requirements.lock.txt`

The attempt record is `attempts/moffat-2025-01.yaml`.

## End of run

71 turns, 216 minutes, $7.37 at API prices, result: success.
