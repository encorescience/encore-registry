# karimi-rouzbahani-2025 · author · run 53120496757

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries claims attempts docs docs/archives tools; wc docs/*.md README.md paper/* claims/karimi*; nproc; free -g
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
[... 860 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/karimi-rouzbahani-2025.yaml"
}
```

```
1	# Claims for Karimi-Rouzbahani & McGonigal (2025), "Directionality of neural activity in and out of
2	# the seizure onset zone in focal epilepsy", Network Neuroscience, doi:10.1162/netn_a_00454, tested
3	# on OpenNeuro ds004100 (the paper cites version 1.1.3).
4	#
5	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
6	# 2027-01-01, protocol as stated in docs/protocol.md. Nothing of the dataset's files was looked at.
7	#
8	# TEXT READ. The full text as served by PubMed Central (PMC12226147, JATS flattened): main text,
9	# Methods, legends. The supplement (PDF: Table S1, Text S1, Figures S1 to S5), read in full, with the
10	# Bayes factors (BF) and medians printed in Figures S1 to S5 read from the page images. The PDF of the
11	# main article was not supplied, so the numbers printed inside Figures 3 to 6 (each BF, each r and P of
12	# Figure 4, the median AUCs of Figure 6A) were not read. Claims on those figures rest on the text.
13	#
14	# CODE READ. github.com/HamidKarimi-Rouzbahani/Intracranial_epilepsy_connectivity, commit
15	# 0ffc3fb5fc4d6cbc449b42e7ab4c3b57104fdc1e: ten MATLAB scripts (Pap_*.m) for plotting, statistics and
16	# classification, and Pap_method_visulisation.m, which repeats the preprocessing for one patient. It
17	# does NOT hold the scripts that ran PySpi, drew the channels or computed the node metrics. To see what
18	# the named toolboxes do, their public code was read: PySpi (github.com/DynamicsAndNeuralSystems/pyspi,
19	# tags v0.4 and v1.1.1, and CHANGELOG.md at 23d2e9f), the Brain Connectivity Toolbox (BCT, copy at
20	# github.com/brainlife/BCT 049f05b) and bayesFactor (github.com/klabhub/bayesFactor 8253c13).
[... 713 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives.md docs/archives/openneuro.md; ls -la paper tools entries/fouke-2025 papers/datasets/karimi* papers/author-notes questions | head -80; cat papers/datasets/karimi*; ls papers/author-notes | grep karimi; wc docs/design.md README.md paper/*; nproc; free -g; lscpu | grep Model; python --version; uv --version
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md | head -250; cat docs/design.md | head -300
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
[... 438 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | cut -c1-600 | head -330; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; ls -la entries/fouke-2025; head -c 6000 entries/fouke-2025/*.py
```

```
schema_version: 3
id: fouke-2025-01
datasets:
- archive: dandi
  id: "001453"
  version: 0.250518.1950
  doi: 10.48324/dandi.001453/0.250518.1950
  relation: primary
paper: doi:10.1016/j.cub.2025.04.027
date: 2026-10-14
entry: fouke-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code (GitHub Actions)
    model: claude-opus-5-5
    protocol: pilot-5
  runner:
[... 493 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | cut -c1-6000 | head -230
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w && cd $TMPDIR/w && echo $PWD; for r in HamidKarimi-Rouzbahani/Intracranial_epilepsy_connectivity DynamicsAndNeuralSystems/pyspi brainlife/BCT klabhub/bayesFactor; do git clone -q https://github.com/$r $(basename $r) 2>&1 | tail -1; done; ls -la Intra*; cd Intra* && git log | head -5
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/ls.py <<'E'
import requests,json,os,collections
q='{ snapshot(datasetId: "ds004100", tag: "1.1.3") { hexsha description{Name DatasetDOI ReferencesAndLinks} files(recursive: true) { filename size annexed directory id urls } } }'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()
s=r["data"]["snapshot"]; print(s["hexsha"],s["description"])
F=[f for f in s["files"] if not f["directory"]]
json.dump(F,open(os.environ["TMPDIR"]+"/w/files.json","w"))
c=collections.Counter(f["filename"].split("_")[-1] if "sub-" in f["filename"] else f["filename"] for f in F); print(c)
print(sum(f["size"] for f in F)/1e9)
for f in F[:12]+F[200:212]: print(f["filename"],f["size"],f["annexed"],f["urls"][0])
for f in F:
    if f["filename"] in("README","participants.json","dataset_description.json","CHANGES","participants.tsv"): print("=====",f["filename"]); print(requests.get(f["urls"][0]).text)
q='{ dataset(id:"ds004100"){ snapshots{tag created} } }'
print(requests.post("https://openneuro.org/crn/graphql",json={"query":q}).text)
E
python $TMPDIR/w/ls.py
```

```
/tmp/claude-1001/w
total 132
drwxr-xr-x 3 runner runner  4096 Jan  1 09:54 .
drwxr-xr-x 6 runner runner  4096 Jan  1 09:54 ..
drwxr-xr-x 7 runner runner  4096 Jan  1 09:54 .git
-rw-r--r-- 1 runner runner 15818 Jan  1 09:54 Pap_Classification_of_channels_usampling_per_epoch_sel.m
-rw-r--r-- 1 runner runner  7905 Jan  1 09:54 Pap_Classification_of_channels_usampling_plotting_ANOVA.m
-rw-r--r-- 1 runner runner 14736 Jan  1 09:54 Pap_Classification_of_channels_usampling_pooled_trials_epchs.m
-rw-r--r-- 1 runner runner  8996 Jan  1 09:54 Pap_Measures_SOZ_NON_plotting.m
-rw-r--r-- 1 runner runner  7984 Jan  1 09:54 Pap_Measures_across_contacts_and_time_comparison_plotting.m
-rw-r--r-- 1 runner runner  8574 Jan  1 09:54 Pap_Measures_across_time_comparison_plotting.m
-rw-r--r-- 1 runner runner  9131 Jan  1 09:54 Pap_Measures_cross_time_correlation.m
-rw-r--r-- 1 runner runner  6494 Jan  1 09:54 Pap_Measures_cross_time_correlation_SOZ_NON.m
-rw-r--r-- 1 runner runner  6638 Jan  1 09:54 Pap_Measures_plotting.m
-rw-r--r-- 1 runner runner 19783 Jan  1 09:54 Pap_method_visulisation.m
commit 0ffc3fb5fc4d6cbc449b42e7ab4c3b57104fdc1e
Author: Hamid Karimi-Rouzbahani <59529027+HamidKarimi-Rouzbahani@users.noreply.github.com>
Date:   Wed Jul 31 15:22:46 2024 +1000

    Initial_upload
[... 1 more lines not kept]
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/w/ls.py", line 1, in <module>
    import requests,json,os,collections
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
cat paper/*.txt | sed -n '231,330p'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w/Intra*; cat Pap_method_visulisation.m Pap_Measures_plotting.m
```

```
% This code extracts features from the interictal and ictal recordings
% and saves the extracted features in new files
% Some features are extracted using external functions which should be
% available in paths accissible to Matlab

% INPUTS: epoched and cleaned data from C1_ds4100_ictal_interictal_epoching
% OUTPUTS: features data to be used by C3_Separating_target_non_target_contacts_all_feats
%% Feature extraction
clc
clear all;
close all;
% adding eeglab toolbox
addpath(genpath('F:\Toolbox\eeglab2021.1'))
ictal_or_inter='interictal'; % 'ictal' or 'interictal'

Patient=23
if Patient==1
    Patient_initials='060';
    modality='seeg';
    ictal_trials=[1:3];
[... 783 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && uv venv -q -p 3.13 v && . v/bin/activate && uv pip install -q numpy scipy pandas requests mne fsspec aiohttp h5py matplotlib numba scikit-learn nibabel bctpy nbformat edfio pymupdf 2>&1 | tail -3; python ls.py
```

```
da07f99bcd7a801f86191eceb2d35b0520c55d1a {'Name': 'HUP iEEG Epilepsy Dataset', 'DatasetDOI': 'doi:10.18112/openneuro.ds004100.v1.1.3', 'ReferencesAndLinks': None}
Counter({'channels.tsv': 319, 'ieeg.edf': 319, 'ieeg.json': 319, 'events.tsv': 208, 'scans.tsv': 57, 'coordsystem.json': 57, 'electrodes.tsv': 57, 'CHANGES': 1, 'README': 1, 'dataset_description.json': 1, '.gitattributes': 1, 'participants.json': 1, 'participants.tsv': 1, '.datalad/config': 1})
14.196260851
CHANGES 287 False https://s3.amazonaws.com/openneuro.org/ds004100/CHANGES?versionId=WPFk_B7LQGFAgxXjRQvVTXPI6RK1UGOl
README 2376 False https://s3.amazonaws.com/openneuro.org/ds004100/README?versionId=L_VZ5VbOGlUE6wnyhdbLNxbIbcppjiO7
dataset_description.json 462 False https://s3.amazonaws.com/openneuro.org/ds004100/dataset_description.json?versionId=If4JRCma6BMnsvFtWP.hODnANt4JG3jN
.gitattributes 284 False https://s3.amazonaws.com/openneuro.org/ds004100/.gitattributes?versionId=50NABtF7Z5dCSCL2tB48TdMRJWz0Gt_.
participants.json 2352 False https://s3.amazonaws.com/openneuro.org/ds004100/participants.json?versionId=rPkdDgtrJrzR8hjQcX26DCAussucti0Z
participants.tsv 3552 False https://s3.amazonaws.com/openneuro.org/ds004100/participants.tsv?versionId=I6Zag4uBTEawRc8O4r_82xwJBhJ8qUXT
sub-HUP190/ses-presurgery/sub-HUP190_ses-presurgery_scans.tsv 505 False https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP190/ses-presurgery/sub-HUP190_ses-presurgery_scans.tsv?versionId=0isCZ.mpJwrDlmhTh0RPx_4PUsMVLurP
sub-HUP190/ses-presurgery/ieeg/sub-HUP190_ses-presurgery_acq-seeg_space-fsaverage_coordsystem.json 278 False https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP132/ses-presurgery/ieeg/sub-HUP132_ses-presurgery_acq-seeg_space-fsaverage_coordsystem.json?versionId=e9QnYC_jw2O.gumrBe9lLT8pZEBenkCs
sub-HUP190/ses-presurgery/ieeg/sub-HUP190_ses-presurgery_acq-seeg_space-fsaverage_electrodes.tsv 6147 False https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP190/ses-presurgery/ieeg/sub-HUP190_ses-presurgery_ac
[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | sed -n '331,428p' | cut -c1-5000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w/Intra*; cat Pap_Classification_of_channels_usampling_pooled_trials_epchs.m;  cat Pap_Classification_of_channels_usampling_plotting_ANOVA.m
```

```
clc
clear all;
close all;
%% Classification: Within ictal or interictal
ictal_or_inter='interictal';
all_patients=[1:39 41:56]; % patient indices

addpath(genpath('F:\RESEARCH\Hamid\Matlab\Tools\dkbsl-matlab_smote-41e4193'))

p=0;
for Patient=all_patients % patient indices
    if strcmp(ictal_or_inter,'interictal')
        if Patient==2
            trials=2;
        else
            trials=1:2;
        end
    else
        if (Patient==2 || Patient==6 || Patient==27)
            trials=1;
[... 645 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/Intra*; diff Pap_Classification_of_channels_usampling_pooled_trials_epchs.m Pap_Classification_of_channels_usampling_per_epoch_sel.m; tail -120 Pap_Measures_across_contacts_and_time_comparison_plotting.m; tail -70 Pap_Measures_cross_time_correlation.m
```

```
14c14
<             trials=2;
---
>             trls=2;
16c16
<             trials=1:2;
---
>             trls=1:2;
20c20
<             trials=1;
---
>             trls=1;
22c22
<             trials=1:2;
---
>             trls=1:2;
24c24
<             trials=1:3;
---
>             trls=1:3;
[... 632 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
import fitz,glob
d=fitz.open(glob.glob('paper/*.pdf')[0])
for i,p in enumerate(d): print('---',i); print(p.get_text()[:9000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w; git clone -q https://github.com/dmascali/mni2atlas 2>&1|tail -1; (cd mni2atlas; git log -1 --format='%H %cd'; ls -laR . | grep -v '^d' | head -60); cd pyspi; git checkout -q v1.1.1; git log -1 --format=%cd; git tag | tail -12; ls; ls pyspi pyspi/statistics pyspi/lib; grep -n -A12 -i "transpos" CHANGELOG.md | head -40; git show 23d2e9f:CHANGELOG.md 2>/dev/null | head -90
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/pyspi; cat pyspi/statistics/causal.py pyspi/statistics/spectral.py
```

```
Fri Jan  1 09:55:52 UTC 2027
d05afff7081ddade66afc39c28d76c8cda1d6d39 Thu Apr 1 23:33:26 2021 +0200
.:
total 52
-rw-r--r-- 1 runner runner    20 Jan  1 09:55 .gitignore
-rw-r--r-- 1 runner runner  2697 Jan  1 09:55 README.md
-rw-r--r-- 1 runner runner  4734 Jan  1 09:55 licence_FSL.txt
-rw-r--r-- 1 runner runner 19163 Jan  1 09:55 mni2atlas.m

./.git:
total 56
-rw-r--r-- 1 runner runner   23 Jan  1 09:55 HEAD
-rw-r--r-- 1 runner runner  262 Jan  1 09:55 config
-rwxr-xr-x 1 runner runner   73 Jan  1 09:55 description
-rw-r--r-- 1 runner runner 9856 Jan  1 09:55 index
-rw-r--r-- 1 runner runner  224 Jan  1 09:55 packed-refs

./.git/hooks:
total 72
-rwxr-xr-x 1 runner runner  478 Jan  1 09:55 applypatch-msg.sample
[... 184 more lines not kept]
```

```
import numpy as np
import pandas as pd
from cdt.causality.pairwise import ANM, CDS, IGCI, RECI
import pyEDM
from sklearn.gaussian_process import GaussianProcessRegressor
from cdt.causality.pairwise.ANM import normalized_hsic

from pyspi.base import Directed, Unsigned, Signed, parse_bivariate, parse_multivariate


class AdditiveNoiseModel(Directed, Unsigned):

    name = "Additive noise model"
    identifier = "anm"
    labels = ["unsigned", "causal", "unordered", "linear", "directed"]
    
    # monkey-patch the anm_score function, see cdt PR #155
    def corrected_anm_score(self, x, y):
        gp = GaussianProcessRegressor(random_state=42).fit(x, y)
        y_predict = gp.predict(x).reshape(-1, 1) 
[... 582 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/pyspi; cat pyspi/statistics/infotheory.py | head -520; grep -n -B3 -A25 "class LinearModel\|class linear" -r pyspi/statistics/misc.py; cat setup.py pyproject.toml | head -90
```

```
import jpype as jp
import numpy as np
from pyspi import utils
try:
    from oct2py import octave, Struct
except Exception:
    pass
import copy
import os
import logging

from pyspi.base import Undirected, Directed, Unsigned, parse_univariate, parse_bivariate

"""
Contains relevant dependence statistics from the information theory community.
"""
# if not jp.isJVMStarted():
#     jarloc = (
#         os.path.dirname(os.path.abspath(__file__)) + "/../lib/jidt/infodynamics.jar"
#     )
[... 620 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/pyspi; python - <<'E'
import re
t=open('pyspi/config.yaml').read()
for k in ['AdditiveNoiseModel','InformationGeometric','ConditionalDistribution','RegressionError','CausalEntropy','DirectedInfo','GroupDelay','PhaseSlope','DirectedTransferFunction','DirectedCoherence','PartialDirectedCoherence','SpectralGranger','LinearModel']:
    i=t.find(k); print('#####',k); print(t[i-50:i+1500])
E
sed -n 1,140p pyspi/data.py; grep -n "zscore\|normali\|detrend" -r pyspi/data.py pyspi/calculator.py pyspi/utils.py pyspi/base.py; ls pyspi/lib/cdt; cat pyspi/lib/cdt/*.py | head -400
```

```
##### AdditiveNoiseModel
:

.statistics.causal:
  # Additive noise model
  AdditiveNoiseModel:
    labels:
      - directed
      - nonlinear
      - unsigned
      - bivariate
      - contemporaneous
    dependencies:
    configs:

  # Conditional distribution similarity statistic
  ConditionalDistributionSimilarity:
    labels:
      - directed
      - nonlinear
[... 1291 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > look.py <<'E'
import json,os,requests,io,pandas as pd,collections
F={f["filename"]:f for f in json.load(open(os.environ["TMPDIR"]+"/w/files.json"))}
g=lambda n: requests.get(F[n]["urls"][0]).text
b="sub-HUP123/ses-presurgery/ieeg/"
for n in sorted(F):
    if n.startswith("sub-HUP123/") and not n.endswith("edf"): print("==",n); print(g(n)[:900])
subs=sorted({n.split("/")[0] for n in F if n.startswith("sub-")}); print(len(subs),subs)
c={}
for s in subs:
    i=[n for n in F if n.startswith(s+"/") and n.endswith("edf")]
    c[s]=(sorted(x.split("run-")[1][:2] for x in i if "task-ictal" in x),sorted(x.split("run-")[1][:2] for x in i if "interictal" in x),{x.split("acq-")[1][:4] for x in i})
    print(s,c[s])
E
. v/bin/activate; python look.py
```

```
== sub-HUP123/ses-presurgery/ieeg/sub-HUP123_ses-presurgery_acq-ecog_space-fsaverage_coordsystem.json
{
    "iEEGCoordinateSystem": "fsaverage",
    "iEEGCoordinateSystemDescription": "Defined by FreeSurfer, the MRI (surface RAS) origin is at the center of a 256\u00d7256\u00d7256 mm^3 anisotropic volume (may not be in the center of the head).",
    "iEEGCoordinateUnits": "m"
}

== sub-HUP123/ses-presurgery/ieeg/sub-HUP123_ses-presurgery_acq-ecog_space-fsaverage_electrodes.tsv
ï»¿name	x	y	z	size
DNET11	43.7052	-54.5369	20.59946476	n/a
DNET12	46.7902	-58.7001	21.47808829	n/a
DNET13	49.2208	-61.933	21.92211125	n/a
DNET14	50.91	-66.3006	22.79421622	n/a
DNET15	50.6958	-70.3403	24.47522279	n/a
DNET16	49.2447	-73.3281	28.872442	n/a
DNET17	46.4694	-75.4802	31.86449678	n/a
DNET18	41.4341	-78.6338	34.23194593	n/a
DNET21	33.4818	-52.3513	19.44933426	n/a
DNET22	38.7803	-56.5397	18.94997806	n/a
DNET23	43.9298	-58.5221	19.97662976	n/a
[... 306 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 520,560p pyspi/pyspi/statistics/infotheory.py; mkdir -p pk; cd pk; . ../v/bin/activate; uv pip install -q pip; python -m pip download -q --no-deps --no-binary :all: cdt==0.5.23 2>&1|tail -2; python -m pip download -q --no-deps spectral-connectivity==1.1.2 2>&1|tail -2; curl -s https://pypi.org/pypi/spectral-connectivity/json | python -c "import json,sys;d=json.load(sys.stdin);print([(k,v[0]['upload_time'][:10]) for k,v in d['releases'].items() if v])"; ls; for f in *.tar.gz; do tar xzf $f; done; for f in *.whl; do unzip -qo $f -d whl; done; cd cdt*/ && cat cdt/causality/pairwise/ANM.py cdt/causality/pairwise/CDS.py cdt/causality/pairwise/IGCI.py cdt/causality/pairwise/RECI.py | grep -v '^#'
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat mni2atlas/mni2atlas.m | sed -n 1,330p; cat mni2atlas/README.md
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/BCT; find . -name "strengths_dir.m" -o -name "mean_first_passage_time.m" -o -name "clustering_coef_wd.m" -o -name "charpath.m" -o -name "distance_wei.m" -o -name "betweenness_wei.m" -o -name weight_conversion.m | while read f; do echo "=== $f"; grep -v '^%' "$f"; done; cat ../bayesFactor/+bf/ttest2.m | grep -v "^%" | head -80; cat ../bayesFactor/+bf/anova.m | head -150; ls ../bayesFactor/+bf ../bayesFactor/+bf/+internal
```

Result: the fetched text is not kept.

```
function [atlas]=mni2atlas(roi,atlas_selector,thr_or_res)
%MNI2ATLAS: from MNI VECTOR/ROI to FSL anatomical labels
%
%In VECTOR modality labels are returned in probability values (same results
%of FSL atlas tool).
%In ROI modality the probability value reported for a label represents the
%frequency of that label in the ROI for a given threshold of the FSL atlas
%probability map (0%, 25% or 50%; default = 25%).
%__________________________________________________________________________
%HOW TO USE
%   MNI2ATLAS(VECTOR/ROI) the first input can be a MNI vector or an ROI in
%   the MNI space. Depending on the input the script switches between two
%   different work modalities. With no other input the script will seek labels
%   among the available fsl atalses.
%
%   MNI2ATLAS(VECTOR/ROI,ATLAS_SELECTOR) allows to choose among the 
%   following atlases:
%       1) Juelich Histological Atlas
%       2) Harvard-Oxford Cortical Structural Atlas
%       3) Harvard-Oxford Subcortical Structural Atlas
[... 354 more lines not kept]
```

```
=== ./BCT/2019_03_03_BCT/strengths_dir.m
function [is,os,str] = strengths_dir(CIJ)


is = sum(CIJ,1);    % instrength = column sum of CIJ
os = sum(CIJ,2)';   % outstrength = row sum of CIJ
str = is+os;        % strength = instrength+outstrength


=== ./BCT/2019_03_03_BCT/clustering_coef_wd.m
function C=clustering_coef_wd(W)




A=W~=0;                     %adjacency matrix
S=W.^(1/3)+(W.').^(1/3);	%symmetrized weights matrix ^1/3
K=sum(A+A.',2);            	%total degree (in + out)
cyc3=diag(S^3)/2;           %number of 3-cycles (ie. directed triangles)
K(cyc3==0)=inf;             %if no 3-cycles exist, make C=0 (via K=inf)
[... 408 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/pyspi; for t in v0.4 v0.4.1 v0.4.2 v1.0.0 v1.0.1 v1.0.2 v1.0.3 v1.1.0 v1.1.1 v2.0.0; do git log -1 --format="$t %cs" $t 2>/dev/null; done; for t in v0.4 v1.0.3 v1.1.0; do echo "#### $t vs v1.1.1"; git diff $t v1.1.1 --stat -- pyspi/statistics | tail -8; done; git diff v0.4 v1.1.1 -- pyspi/statistics/causal.py pyspi/statistics/spectral.py pyspi/data.py | grep '^[+-]' | head -150; sed -n 150,200p pyspi/data.py
```

```
v0.4 2023-01-10
v0.4.1 2024-02-09
v0.4.2 2024-02-14
v1.0.0 2024-03-15
v1.0.1 2024-03-16
v1.0.2 2024-04-11
v1.0.3 2024-04-22
v1.1.0 2024-05-21
v1.1.1 2024-08-27
v2.0.0 2025-04-13
#### v0.4 vs v1.1.1
 pyspi/statistics/causal.py     | 12 +++++++++
 pyspi/statistics/distance.py   | 59 ++++++++++++++++++++++++++++++++++++++++++
 pyspi/statistics/infotheory.py | 31 ++++++++++++----------
 pyspi/statistics/misc.py       |  7 ++++-
 4 files changed, 95 insertions(+), 14 deletions(-)
#### v1.0.3 vs v1.1.1
 pyspi/statistics/causal.py     | 11 +++++++++++
 pyspi/statistics/infotheory.py | 10 +++++-----
 pyspi/statistics/misc.py       |  7 ++++++-
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/pk/whl/spectral_connectivity; cat minimum_phase_decomposition.py; grep -n "def \|lru\|expectation" connectivity.py | head -120; sed -n 1,140p transforms.py; grep -n "n_fft_samples" -A12 transforms.py | sed -n 1,60p
```

```
"""A spectral density matrix can be decomposed into minimum phase functions. This is used in computing the
pairwise spectral granger prediction."""

import os
from logging import getLogger

import numpy as np

if os.environ.get("SPECTRAL_CONNECTIVITY_ENABLE_GPU") == "true":
    try:
        import cupy as xp
        from cupyx.scipy.fft import fft, ifft
    except ImportError:
        import numpy as xp
        from scipy.fft import fft, ifft
else:
    import numpy as xp
    from scipy.fft import fft, ifft


[... 499 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/bayesFactor/+bf/+internal; grep -v '^ *%' nWayAnova.m; grep -v '^ *%' rouderS.m; grep -v '^ *%' mcIntegral.m; grep -v '^ *%' scaledInverseChiPdf.m; grep -v '^ *%' zeroSumConstraint.m; cat ../options.m | tail -40; grep -v '^ *%' ../ttest.m | sed -n 1,90p; grep -v '^ *%' ../bfFromT.m | head -60
```

```
function bf10 = nWayAnova(y,X,varargin)
nrEffects = size(X,2);

p =inputParser;
p.addParameter('sharedPriors',{},@iscell); % Which effects share a prior? A cell array with indices corresponding to columns of X
p.addParameter('options',bf.options);
p.addParameter('scalePerSharedPrior',{sqrt(2)/2},@iscell); 
p.addParameter('continuousIx',[],@isnumeric); % Index (column of X) of continuous covariates
p.addParameter('almostZero',0.00001,@isnumeric); % Integrating from zero can cause problems. Start at something not quite zero. (This is effect size so this is 0 for practical purposes)
p.parse(varargin{:});

if isempty(p.Results.sharedPriors)
    sharedPriors = {1:nrEffects};
else
    sharedPriors = p.Results.sharedPriors;
end
nrDims = numel(sharedPriors);

for i=1:nrDims
    scalesThisDim = size(p.Results.scalePerSharedPrior(i),2);
[... 253 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/meta.py <<'E'
import json,os,requests,io,pandas as pd,pickle,collections
from concurrent.futures import ThreadPoolExecutor
W=os.environ["TMPDIR"]+"/w/"
F=json.load(open(W+"files.json"))
small=[f for f in F if f["size"]<2e6 and not f["filename"].endswith("edf")]
s=requests.Session()
def g(f): return f["filename"],s.get(f["urls"][0]).content
T=dict(ThreadPoolExecutor(16).map(g,small))
pickle.dump(T,open(W+"small.pkl","wb"))
# dup annex ids
c=collections.defaultdict(list)
for f in F:
    if f["filename"].endswith("edf"): c[f["id"]].append(f["filename"].split("/")[-1])
print("identical edf ids:",[v for v in c.values() if len(v)>1])
rows=[]
for n,b in T.items():
    if n.endswith("channels.tsv"):
        d=pd.read_csv(io.BytesIO(b),sep="\t",encoding="utf-8-sig"); sd=d.status_description.astype(str)
        el=[m for m in T if m.startswith(n.split("/")[0]+"/") and m.endswith("electrodes.tsv")][0]
        e=pd.read_csv(io.BytesIO(T[el]),sep="\t",encoding="utf-8-sig"); 
        j=json.loads(T[n.replace("channels.tsv","ieeg.json")])
        rows.append(dict(f=n.split("/")[-1].replace("_ses-presurgery","").replace("_channels.tsv",""),n=len(d),bad=(d.status!="good").sum(),soz=sd.str.contains("soz").sum(),sozgood=(sd.str.contains("soz")&(d.status=="good")).sum(),res=sd.str.contains("resect").sum(),nel=len(e),xy=e.x.notna().sum(),inel=d.name.isin(e.name).sum(),fs=j["SamplingFrequency"],dur=j["RecordingDuration"],types=",".join(d.type.unique()), sozxy=d.name[sd.str.contains("soz")].isin(e.name[e.x.notna()]).sum(), names_same=list(d.name)==list(e.name)))
R=pd.DataFrame(rows); R.to_pickle(W+"R.pkl")
pd.set_option("display.width",250,"display.max_rows",400,"display.max_columns",30)
R["sub"]=R.f.str[:10]
print(R.groupby("sub").agg(["min","max"])[["n","bad","soz","sozgood","res","nel","xy","inel","fs","sozxy","names_same"]].to_string())
print(R.types.value_counts())
sd=collections.Counter(); ev=collections.Counter()
for n,b in T.items():
    if n.endswith("channels.tsv"): sd.update(pd.read_csv(io.BytesIO(b),sep="\t",encoding="utf-8-sig").status_description.astype(str))
    if n.endswith("events.tsv"):
        d=pd.read_csv(io.BytesIO(b),sep="\t",encoding="utf-8-sig"); ev[tuple(d.trial_type)]+=1
print(sd); print(ev)
E
cd $TMPDIR/w; . v/bin/activate; python meta.py
```

```
identical edf ids: []
              n      bad     soz     sozgood     res      nel        xy      inel           fs         sozxy     names_same      
            min  max min max min max     min max min max  min  max  min  max  min  max     min     max   min max        min   max
sub                                                                                                                              
sub-HUP060   59   59  23  23   4   4       4   4   9   9   59   59   38   38   59   59   500.0   500.0     4   4       True  True
sub-HUP064   94   94   8   8   2   2       2   2  21  21   94   94   86   86   94   94   512.0   512.0     2   2       True  True
sub-HUP065   82   82  18  18  21  21      14  14  15  15   82   82   78   78   82   82   512.0   512.0    21  21       True  True
sub-HUP070   82   82  19  19  10  10      10  10  23  23   82   82   78   78   82   82   512.0   512.0    10  10       True  True
sub-HUP074  122  122   8   8   6   6       6   6  59  59  122  122  120  120  122  122   512.0   512.0     6   6       True  True
sub-HUP075  118  118  12  12   9   9       9   9  15  15  118  118  114  114  118  118   512.0   512.0     9   9       True  True
sub-HUP080  104  104   8   8  16  16      16  16  12  12  104  104  102  102  104  104   512.0   512.0    16  16       True  True
sub-HUP082   92   92   6   6  13  13      13  13  43  43   92   92   90   90   92   92   512.0   512.0    13  13       True  True
sub-HUP086  118  118  18  18   7   7       7   7  10  10  118  118  116  116  118  118   512.0   512.0     7   7       True  True
sub-HUP087   90   90   6   6  12  12      11  11   5   5   90   90   88   88   90   90   512.0   512.0    12  12       True  True
sub-HUP088   63   63   9   9   8   8       8   8   7   7   63   63   62   62   63   63   512.0   512.0     8   8       True  True
sub-HUP089   98   98   4   4   3   3       3   3  10  10   98   98   26   26   98   98   512.0   512.0     3   3       True  True
sub-HUP094   88   88   5   5
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/pk/whl/spectral_connectivity; sed -n 185,290p connectivity.py; sed -n 698,845p connectivity.py; sed -n 902,990p connectivity.py; sed -n 1061,1288p connectivity.py; sed -n 1313,1484p connectivity.py
```

```
"""Positive and negative frequencies of the transform"""
        if self._frequencies is not None:
            return self._frequencies

    @property
    def _power(self):
        return self._expectation(
            self.fourier_coefficients * self.fourier_coefficients.conjugate()
        ).real

    @property
    def _cross_spectral_matrix(self):
        """The complex-valued linear association between fourier
        coefficients at each frequency.

        Returns
        -------
        cross_spectral_matrix : array, shape (n_time_windows, n_trials, n_tapers, n_fft_samples, n_signals, n_signals)

        """
[... 722 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > edf.py <<'E'
import json,os,fsspec,numpy as np,time,collections
F=json.load(open("files.json"))
from concurrent.futures import ThreadPoolExecutor
fs=fsspec.filesystem("https")
def hdr(f):
    u=f["urls"][0]
    h=fs.cat_file(u,start=0,end=256)
    ns=int(h[252:256]); hb=int(h[184:192]); nr=int(h[236:244]); dr=float(h[244:252])
    b=fs.cat_file(u,start=256,end=256+256*ns)
    off=0; out={}
    for k,w in [("label",16),("trans",80),("dim",8),("pmin",8),("pmax",8),("dmin",8),("dmax",8),("pre",80),("spr",8),("res",32)]:
        out[k]=[b[off+i*w:off+(i+1)*w].decode("latin1").strip() for i in range(ns)]; off+=w*ns
    return f["filename"].split("/")[-1],ns,hb,nr,dr,out,f["size"]
E_=[f for f in F if f["filename"].endswith("edf")]
t=time.time(); R=list(ThreadPoolExecutor(16).map(hdr,E_)); print(time.time()-t)
import pickle; pickle.dump(R,open("hdr.pkl","wb"))
print(collections.Counter((r[4],tuple(sorted(set(r[5]["spr"]))),tuple(sorted(set(r[5]["dim"])))) for r in R))
for r in R[:6]: print(r[:5],r[6],{k:v[:3] for k,v in r[5].items()})
bad=[r[0] for r in R if r[2]+2*r[3]*sum(map(int,r[5]["spr"]))!=r[6]]; print("size mismatch",bad)
rng=np.array([[min(map(float,r[5]["pmin"])),max(map(float,r[5]["pmax"]))] for r in R]); print(np.percentile(rng,[0,5,50,95,100],axis=0))
E
. v/bin/activate; python edf.py
python - <<'E'
import pickle,pandas as pd,io,os
T=pickle.load(open(os.environ["TMPDIR"]+"/w/small.pkl","rb"))
rows=[]
for n,b in sorted(T.items()):
    if n.endswith("events.tsv"):
        d=pd.read_csv(io.BytesIO(b),sep="\t",encoding="utf-8-sig"); rows.append((n.split("/")[-1][4:10],n.split("run-")[1][:2],d.onset[0],d.onset[1],d["sample"][0],d["sample"][1]))
e=pd.DataFrame(rows,columns="s r on off s0 s1".split()); e["dur"]=e.off-e.on
print(e.dur.describe()); print(e[e.dur<8]); print(e.groupby("s").filter(lambda g:g.duplicated(["off","s1"],keep=False).any()).to_string())
for s in ["HUP180"]:
    for n,b in T.items():
        if s in n and n.endswith("channels.tsv"):
            d=pd.read_csv(io.BytesIO(b),sep="\t"); print(n.split("/")[-1],list(d.name[d.status_description.astype(str).str.contains("soz")]))
E
```

```
3.3830342292785645
Counter({(1.0, ('512', '57'), ('', 'uV')): 165, (1.0, ('1024', '57'), ('', 'uV')): 78, (1.0, ('500', '57'), ('', 'uV')): 69, (1.0, ('256', '57'), ('', 'uV')): 7})
('sub-HUP190_ses-presurgery_task-ictal_acq-seeg_run-01_ieeg.edf', 163, 41984, 274, 1.0) 90979844 {'label': ['C3', 'C4', 'CZ'], 'trans': ['seeg', 'seeg', 'seeg'], 'dim': ['uV', 'uV', 'uV'], 'pmin': ['-50000', '-50000', '-50000'], 'pmax': ['50000', '50000', '50000'], 'dmin': ['-32768', '-32768', '-32768'], 'dmax': ['32767', '32767', '32767'], 'pre': ['', '', ''], 'spr': ['1024', '1024', '1024'], 'res': ['', '', '']}
('sub-HUP190_ses-presurgery_task-ictal_acq-seeg_run-02_ieeg.edf', 163, 41984, 272, 1.0) 90316064 {'label': ['C3', 'C4', 'CZ'], 'trans': ['seeg', 'seeg', 'seeg'], 'dim': ['uV', 'uV', 'uV'], 'pmin': ['-50000', '-50000', '-50000'], 'pmax': ['50000', '50000', '50000'], 'dmin': ['-32768', '-32768', '-32768'], 'dmax': ['32767', '32767', '32767'], 'pre': ['', '', ''], 'spr': ['1024', '1024', '1024'], 'res': ['', '', '']}
('sub-HUP190_ses-presurgery_task-ictal_acq-seeg_run-03_ieeg.edf', 163, 41984, 253, 1.0) 84010154 {'label': ['C3', 'C4', 'CZ'], 'trans': ['seeg', 'seeg', 'seeg'], 'dim': ['uV', 'uV', 'uV'], 'pmin': ['-50000', '-50000', '-50000'], 'pmax': ['50000', '50000', '50000'], 'dmin': ['-32768', '-32768', '-32768'], 'dmax': ['32767', '32767', '32767'], 'pre': ['', '', ''], 'spr': ['1024', '1024', '1024'], 'res': ['', '', '']}
('sub-HUP190_ses-presurgery_task-interictal_acq-seeg_run-01_ieeg.edf', 163, 41984, 300, 1.0) 99608984 {'label': ['C3', 'C4', 'CZ'], 'trans': ['seeg', 'seeg', 'seeg'], 'dim': ['uV', 'uV', 'uV'], 'pmin': ['-50000', '-50000', '-50000'], 'pmax': ['50000', '50000', '50000'], 'dmin': ['-32768', '-32768', '-32768'], 'dmax': ['32767', '32767', '32767'], 'pre': ['', '', ''], 'spr': ['1024', '1024', '1024'], 'res': ['', '', '']}
('sub-HUP190_ses-presurgery_task-interictal_acq-seeg_run-02_ieeg.edf', 163, 41984, 300, 1.0) 99608984 {'label': ['C3', 'C4', 'CZ'], 'trans': 
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w; sed -n 420,640p mni2atlas/mni2atlas.m; cat pk/whl/spectral_connectivity/statistics.py | sed -n 1,260p; grep -n "import" pk/whl/spectral_connectivity/connectivity.py | head -40; cd pyspi; for t in v0.4 v1.0.3 v1.1.0; do echo "== $t"; git show $t:requirements.txt; git show $t:setup.py | sed -n '/install_requires/,/]/p'; done
```

```
Fri Jan  1 09:58:38 UTC 2027
return
end

function [a] = select_atlas_vector(atlas_selector)

global roi2atlas_atlas_vector_struct

a=roi2atlas_atlas_vector_struct;

for l = length(a):-1:1
    if sum(l==atlas_selector) == 0  
        a(l) = [];      
    end
end

return
end

function [a] = vector_process(xyz,a)
[... 519 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for u in "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOSPA_desc-th0_dseg.nii.gz" "https://api.github.com/repos/templateflow/tpl-MNI152NLin6Asym/contents/" ; do curl -sIL "$u" | egrep -i "HTTP|version|length|etag"; done; curl -s "https://api.github.com/repos/templateflow/tpl-MNI152NLin6Asym/commits?per_page=1" | head -5; curl -s https://raw.githubusercontent.com/templateflow/tpl-MNI152NLin6Asym/master/tpl-MNI152NLin6Asym_res-01_atlas-HOSPA_desc-th0_dseg.nii.gz | head -c 300; echo; curl -s "https://api.github.com/repos/templateflow/tpl-MNI152NLin6Asym/contents/" | grep '"name"' | grep -i "HOSPA\|HOCPA"; curl -s "https://api.github.com/search/repositories?q=HarvardOxford+atlas" | grep full_name | head; curl -sI "https://git.fmrib.ox.ac.uk/fsl/data_atlases" | head -3
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p entries/karimi-rouzbahani-2025; cat > entries/karimi-rouzbahani-2025/pairwise.py <<'E'
"""The 13 directed connectivity measures of PySpi, rewritten for speed (Karimi-Rouzbahani 2025).

Each function gives, for one 2 s epoch of N contacts, an N x N matrix W with W[i, j] the measure from
contact i to contact j. They follow PySpi v1.1.0 (2024-05-21, the last release before the paper's code
was uploaded on 2024-07-31; its definitions of these measures are the same in v0.4 to v1.1.1) and the
packages it calls: cdt 0.5.23 (ANM, CDS, IGCI, RECI) and spectral_connectivity 1.1.2 (the spectral
measures). `tests` in the notebook compare them with those packages' own formulas.

Where the parameters come from:
- z-scoring (ddof 1) and linear detrending of each epoch: PySpi's default (pyspi/data.py).
- CCE and DI: Gaussian estimator and history length 10, from the paper's Text S1 (PySpi's default is 5,
  kept as the variant `cce5`, `di5`).
- SGC: nonparametric, mean over frequencies (Text S1 and Methods).
- All spectral measures: full band, averaged over frequency (Methods, Calculation of Directed
  Connectivity Measures). Tapers (time half-bandwidth 3, 5 tapers) are the packages' defaults.
- LMFIT: ridge regression with penalty 1 (Text S1, scikit-learn's default penalty).
"""
import numpy as np
from numba import njit
from scipy.linalg import cho_factor, cho_solve
from scipy.signal import detrend
from scipy.signal.windows import dpss
from scipy.special import ndtr, digamma

T = 512                       # 2 s at 256 Hz
NF = T // 2                   # frequencies 0..255 (the packages drop the Nyquist bin)
MEASURES = ["ANM", "IGCI", "CDS", "RECI", "CCE", "DI", "GD", "PSI", "DTF", "DCOH", "PDCOH", "SGC",
            "LMFIT"]          # the order of the paper's figures
SPECTRAL_T = ["DTF", "DCOH", "PDCOH", "SGC"]   # stored as (target, source) by PySpi before 3.0 (O1)
VARIANTS = ["CDS_raw", "CCE5", "DI5"]


def normalise(x):
    z = (x - x.mean(1, keepdims=True)) / x.std(1, ddof=1, keepdims=True)
    return detrend(z, axis=1)


# ---------------------------------------------------------------- causal-discovery measures (cdt)
@njit(cache=True, fastmath=True)
def _rbf_centred(v):
    """cdt's rbf_dot with the median-distance width, centred on both sides."""
    m = v.size
    d = np.empty(m * (m - 1) // 2)
    c = 0
    for i in range(m):
        for j in range(i + 1, m):
            q = (v[i] - v[j]) ** 2
            if q > 0:
                d[c] = q
                c += 1
    deg2 = 0.5 * np.median(d[:c])
    K = np.empty((m, m))
    for i in range(m):
        K[i, i] = 1.0
        for j in range(i + 1, m):
            K[i, j] = K[j, i] = np.exp(-(v[i] - v[j]) ** 2 / 2.0 / deg2)
    r = np.zeros(m)
    for i in range(m):
        r[i] = K[i].sum() / m
    g = r.mean()
    for i in range(m):
        for j in range(m):
            K[i, j] += g - r[i] - r[j]
    return K


@njit(cache=True, fastmath=True)
def _hsic_all(Kx, R):
    out = np.empty(R.shape[0])
    for k in range(R.shape[0]):
        out[k] = (Kx * _rbf_centred(R[k])).sum() / Kx.shape[0]
    return out


def anm(z):
    """HSIC between x and the residual of a Gaussian-process fit of y on x (fixed unit RBF, alpha 1e-10)."""
    n = len(z)
    idx = np.floor(np.r_[0:T:float(T - 1) / 199]).astype(int)   # cdt uses at most 200 points
    W = np.zeros((n, n))
    for i in range(n):
        K = np.exp(-0.5 * (z[i][:, None] - z[i][None]) ** 2)
        A = K.copy()
        A[np.diag_indices(T)] += 1e-10
        alpha = cho_solve(cho_factor(A, lower=True, check_finite=False), z.T, check_finite=False)
        r = (K @ alpha - z.T).T
        r = (r - r.mean(1, keepdims=True)) / r.std(1, keepdims=True)
        x = (z[i] - z[i].mean()) / z[i].std()
        W[i] = _hsic_all(_rbf_centred(x[idx]), r[:, idx].copy())
    return W


def igci(z):
    s = np.sort((z - z.mean(1, keepdims=True)) / z.std(1, keepdims=True), axis=1)
    d = np.diff(s, axis=1)
    with np.errstate(divide="ignore"):
        h = np.where(d > 0, np.log(np.where(d > 0, d, 1)), 0).sum(1) / (T - 1) + digamma(T) - digamma(1)
    return h[:, None] - h[None]


@njit(cache=True)
def _cds(z):
    n, t = z.shape
    d = np.empty((n, t), np.int64)
    for i in range(n):
        x = (z[i] - z[i].mean()) / z[i].std()
        xf = x[np.abs(x) < 3]
        x = (x - xf.mean()) / xf.std()
        for k in range(t):
            d[i, k] = int(min(6.0, max(-6.0, np.rint(x[k] * 2))))
    W = np.zeros((n, n))
    for i in range(n):
        cnt = np.zeros(13)
        for k in range(t):
            cnt[d[i, k] + 6] += 1
        for j in range(n):
            if i == j:
                continue
            sm = np.zeros(13)
            for k in range(t):
                sm[d[i, k] + 6] += z[j, k]
            sd = z[j].std()
            H = np.zeros((13, 13))
            for k in range(t):
                a = d[i, k] + 6
                v = np.rint((z[j, k] - sm[a] / cnt[a]) / sd * 2)
                H[a, int(min(6.0, max(-6.0, v))) + 6] += 1
            keep = cnt > 12
            m = keep.sum()
            P = np.zeros((m, 13))
            c = 0
            for a in range(13):
                if keep[a]:
                    P[c] = H[a] / cnt[a]
                    c += 1
            for b in range(13):
                P[:, b] -= P[:, b].mean()
            W[i, j] = P.std()
    return W


def reci(z):
    r = z.max(1, keepdims=True) - z.min(1, keepdims=True)
    u = (z - z.min(1, keepdims=True)) / r
    c = u ** 3
    c = c - c.mean(1, keepdims=True)
    y = u - u.mean(1, keepdims=True)
    sxy = c @ y.T
    return ((y ** 2).sum(1)[None] - sxy ** 2 / (c ** 2).sum(1)[:, None]) / T


def lmfit(z):
    y = z - z.mean(1, keepdims=True)
    s = y @ y.T
    b = s / (np.diag(s)[:, None] + 1.0)
    return (np.diag(s)[None] - 2 * b * s + b ** 2 * np.diag(s)[:, None]) / T


# ---------------------------------------------------------------- information theory (Gaussian)
@njit(cache=True)
def _last_pivot(A, n):
    """Variance of the last variable given the others, by Cholesky; nan when not positive definite."""
    for j in range(n):
        for k in range(j):
            A[j, j] -= A[j, k] ** 2
        if not A[j, j] > 0:
            return np.nan
        if j == n - 1:
            return A[j, j]
        A[j, j] = np.sqrt(A[j, j])
        for i in range(j + 1, n):
            s = A[i, j]
            for k in range(j):
                s -= A[i, k] * A[j, k]
            A[i, j] = s / A[j, j]
    return np.nan


@njit(cache=True)
def _lagcov(z, L):
    """S[a, b, i, j] = sum over t = L-1 .. T-1 of z_i[t-a] z_j[t-b], plus lag-trimmed means."""
    n, t = z.shape
    S = np.empty((L, L, n, n))
    for a in range(L):
        for b in range(L):
            S[a, b] = z[:, L - 1 - a:t - a] @ z[:, L - 1 - b:t - b].T
    return S


def cce_di(z, n_hist=(5, 10)):
    """Causally conditioned entropy and directed information, Gaussian, for each history length."""
    nmax = max(n_hist)
    N = len(z)
    cce = np.zeros((N, N))
    ent = np.zeros(N)
    out = {}
    for L in range(1, nmax + 1):
        S = _lagcov(z, L)
        m = np.stack([z[:, L - 1 - a:T - a].mean(1) for a in range(L)])
        nt = T - L + 1
        C = (S - nt * m[:, None, :, None] * m[None, :, None, :]) / (nt - 1)
        h, e = _cce_step(C)
        cce = cce + h
        ent = ent + e / L
        if L in n_hist:
            out[L] = (cce.copy(), ent[None] - cce)
    return out


@njit(cache=True)
def _cce_step(C):
    """H(y_t | y past L-1, x past L with the present) for x=i, y=j; and H of y's L-long embedding."""
    L, _, N, _ = C.shape
    c0 = np.log(2 * np.pi * np.e)
    h = np.zeros((N, N))
    e = np.zeros(N)
    for j in range(N):
        A = np.empty((L, L))
        for a in range(L):
            for b in range(L):
                A[a, b] = C[a, b, j, j]
        s = 0.0
        for k in range(1, L + 1):      # chain rule over the embedding
            s += 0.5 * (c0 + np.log(_last_pivot(A[:k, :k].copy(), k)))
        e[j] = s
    B = np.empty((2 * L, 2 * L))
    for i in range(N):
        for j in range(N):
            if i == j:
                continue
            for a in range(L):
                for b in range(L):
                    B[a, b] = C[a, b, i, i]
                    if a > 0 and b > 0:
                        B[L + a - 1, L + b - 1] = C[a, b, j, j]
                    if a > 0:
                        B[L + a - 1, b] = C[a, b, j, i]
                        B[b, L + a - 1] = B[L + a - 1, b]
            n = 2 * L
            for b in range(L):
                B[n - 1, b] = B[b, n - 1] = C[0, b, j, i]
                if b > 0:
                    B[n - 1, L + b - 1] = B[L + b - 1, n - 1] = C[0, b, j, j]
            B[n - 1, n - 1] = C[0, 0, j, j]
            h[i, j] = 0.5 * (c0 + np.log(_last_pivot(B.copy(), n)))
    return h, e


# ---------------------------------------------------------------- spectral measures
_w, _r = dpss(T, 3, 5, return_ratios=True)
TAPERS = _w[_r > 0.9]
N_TAPERS = len(TAPERS)


@njit(cache=True)
def _fft_tables(n):
    rev = np.zeros(n, np.int64)
    bits = int(np.round(np.log2(n)))
    for i in range(n):
        r = 0
        for b in range(bits):
            if i >> b & 1:
                r |= 1 << (bits - 1 - b)
        rev[i] = r
    return rev, np.exp(-2j * np.pi * np.arange(n // 2) / n)


REV, TW = _fft_tables(T)


@njit(cache=True, fastmath=True)
def _fft(x, rev, tw, inverse):
    n = x.size
    for i in range(n):
        j = rev[i]
        if j > i:
            x[i], x[j] = x[j], x[i]
    size = 2
    while size <= n:
        half = size // 2
        step = n // size
        for s in range(0, n, size):
            for k in range(half):
                w = tw[k * step]
                if inverse:
                    w = np.conj(w)
                a = x[s + k]
                b = x[s + k + half] * w
                x[s + k] = a + b
                x[s + k + half] = a - b
        size *= 2
    if inverse:
        for i in range(n):
            x[i] /= n


@njit(cache=True)
def _wilson(s11, s22, s12, rev, tw, tol=1e-8, maxit=60):
    """Minimum-phase factor of a 2 x 2 cross-spectrum (Wilson), as spectral_connectivity computes it.

    s11, s22 (real) and s12 are given at all T frequencies. Returns psi (T, 4), its zero-lag
    coefficients, and whether it converged.
    """
    n = s11.size
    psi = np.empty((n, 4), np.complex128)
    a = s11.mean()
    d = s22.mean()
    b = s12.real.mean()
    l11 = np.sqrt(a)
    l21 = b / l11
    l22 = np.sqrt(d - l21 * l21)
    for f in range(n):
        psi[f, 0], psi[f, 1], psi[f, 2], psi[f, 3] = l11, l21, 0.0, l22
    u = np.empty(n, np.complex128)
    v = np.empty(n, np.complex128)
    conv = False
    for it in range(maxit):
        for f in range(n):
            p0, p1, p2, p3 = psi[f, 0], psi[f, 1], psi[f, 2], psi[f, 3]
            det = p0 * p3 - p1 * p2
            i0, i1, i2, i3 = p3 / det, -p1 / det, -p2 / det, p0 / det
            sa, sd, sb = s11[f], s22[f], s12[f]
            t0 = i0 * sa + i1 * np.conj(sb)
            t1 = i0 * sb + i1 * sd
            t2 = i2 * sa + i3 * np.conj(sb)
            t3 = i2 * sb + i3 * sd
            g11 = (t0 * np.conj(i0) + t1 * np.conj(i1)).real + 1.0
            g22 = (t2 * np.conj(i2) + t3 * np.conj(i3)).real + 1.0
            g12 = t0 * np.conj(i2) + t1 * np.conj(i3)
            u[f] = complex(g11, g22)
            v[f] = g12
        _fft(u, rev, tw, True)           # lag coefficients: u = c11 + i c22, v = c12 (real)
        _fft(v, rev, tw, True)
        half = (n + 1) // 2
        c21 = np.empty(half)
        for k in range(half):
            c21[k] = v[(n - k) % n].real
        u[0] *= 0.5
        v[0] = complex(v[0].real * 0.5, 0.0)
        for k in range(1, half):
            v[k] = complex(v[k].real, c21[k])
        u[half:] = 0
        v[half:] = 0
        _fft(u, rev, tw, False)
        _fft(v, rev, tw, False)
        err = 0.0
        for f in range(n):
            m = (n - f) % n
            um, vm = np.conj(u[m]), np.conj(v[m])
            a11 = 0.5 * (u[f] + um)
            a22 = -0.5j * (u[f] - um)
            a12 = 0.5 * (v[f] + vm)
            a21 = -0.5j * (v[f] - vm)
            p0, p1, p2, p3 = psi[f, 0], psi[f, 1], psi[f, 2], psi[f, 3]
            q0 = p0 * a11 + p1 * a21
            q1 = p0 * a12 + p1 * a22
            q2 = p2 * a11 + p3 * a21
            q3 = p2 * a12 + p3 * a22
            err = max(err, abs(q0 - p0), abs(q1 - p1), abs(q2 - p2), abs(q3 - p3))
            psi[f, 0], psi[f, 1], psi[f, 2], psi[f, 3] = q0, q1, q2, q3
        if not np.isfinite(err):
            break
        if err < tol:
            conv = True
            break
    z0 = np.zeros(4)
    for f in range(n):
        for k in range(4):
            z0[k] += psi[f, k].real / n
    return psi, z0, conv


@njit(cache=True)
def _directed(P, X, rev, tw):
    """DTF, DCOH, PDCOH and SGC of every pair; out[m, i, j] is i to j (source, target)."""
    n = P.shape[0]
    nf = rev.size // 2
    out = np.full((4, n, n), np.nan)
    nconv = 0
    for i in range(n):
        for j in range(i + 1, n):
            psi, z0, conv = _wilson(P[i], P[j], X[i, j], rev, tw)
            nconv += conv
            det = z0[0] * z0[3] - z0[1] * z0[2]
            if not np.isfinite(det) or det == 0:
                continue
            b0, b1, b2, b3 = z0[3] / det, -z0[1] / det, -z0[2] / det, z0[0] / det
            c11 = z0[0] ** 2 + z0[1] ** 2
            c22 = z0[2] ** 2 + z0[3] ** 2
            c12 = z0[0] * z0[2] + z0[1] * z0[3]
            rot_ij = c22 - c12 ** 2 / c11       # row i (target), source j
            rot_ji = c11 - c12 ** 2 / c22
            acc = np.zeros(6)
            g = np.zeros(2)
            ng = np.zeros(2)
            for f in range(nf):
                p0, p1, p2, p3 = psi[f, 0], psi[f, 1], psi[f, 2], psi[f, 3]
                h11 = abs(p0 * b0 + p1 * b2) ** 2
                h12 = abs(p0 * b1 + p1 * b3) ** 2
                h21 = abs(p2 * b0 + p3 * b2) ** 2
                h22 = abs(p2 * b1 + p3 * b3) ** 2
                if f > 0:
                    acc[0] += h12 / (h11 + h12)
                    acc[1] += h21 / (h21 + h22)
                    acc[2] += h12 / np.sqrt(h11 + h12)
                    acc[3] += h21 / np.sqrt(h21 + h22)
                    acc[4] += h12 / (h12 + h11)     # |A12| = |H12/det|, |A22| = |H11/det|
                    acc[5] += h21 / (h21 + h22)
                    q = P[i, f] - rot_ij * h12
                    if q > 0:
                        q = np.log(P[i, f]) - np.log(q)
                        if q > 0:
                            g[0] += q
                            ng[0] += 1
                    q = P[j, f] - rot_ji * h21
                    if q > 0:
                        q = np.log(P[j, f]) - np.log(q)
                        if q > 0:
                            g[1] += q
                            ng[1] += 1
            m = nf - 1
            # entry (i, j) of the packages has i as target and j as source, so it is j to i
            out[0, j, i], out[0, i, j] = acc[0] / m, acc[1] / m
            out[1, j, i], out[1, i, j] = acc[2] / m, acc[3] / m
            out[2, j, i], out[2, i, j] = acc[4] / m, acc[5] / m
            if ng[0] >= 0.5 * m:
                out[3, j, i] = g[0] / ng[0]
            if ng[1] >= 0.5 * m:
                out[3, i, j] = g[1] / ng[1]
    return out, nconv


@njit(cache=True)
def _group_delay(sig, ph, df, step=6, mingroup=3):
    """|slope / 2 pi| of phase on frequency over the longest significant run, at independent bins."""
    P, F = sig.shape
    out = np.zeros(P)
    for p in range(P):
        best, bs, run = 0, 0, 0
        for f in range(F):
            if sig[p, f]:
                run += 1
                if run > best:
                    best, bs = run, f - run + 1
            else:
                run = 0
        k = (best + step - 1) // step
        if best == 0 or k < mingroup:
            continue
        sx = sy = sxx = sxy = 0.0
        for q in range(k):
            x = (bs + q * step) * df
            y = ph[p, bs + q * step]
            sx += x; sy += y; sxx += x * x; sxy += x * y
        out[p] = abs((sxy - sx * sy / k) / (sxx - sx * sx / k) / (2 * np.pi))
    return out


def spectral(z):
    """DTF, DCOH, PDCOH, SGC (source, target) and |PSI|, with what GD needs for any subset."""
    n = len(z)
    y = z - z.mean(1, keepdims=True)
    J = np.fft.fft(y[:, None] * TAPERS[None], axis=-1)
    P = (np.abs(J) ** 2).mean(1)
    X = np.einsum("ikf,jkf->ijf", J, J.conj()) / N_TAPERS
    D, nconv = _directed(P, X, REV, TW)
    iu, ju = np.triu_indices(n, 1)
    C = X[iu, ju, 1:NF] / np.sqrt(P[iu, 1:NF] * P[ju, 1:NF])
    c = C[:, ::6]
    cum = np.cumsum(c.conj(), axis=1)
    psi = np.zeros((n, n))
    psi[iu, ju] = psi[ju, iu] = np.abs((cum[:, :-1] * c[:, 1:]).sum(1).imag)
    bias = 1.0 / (2 * N_TAPERS - 2)
    mag = np.minimum(np.abs(C), 1 - np.finfo(float).eps)
    pval = 1 - ndtr((np.arctanh(mag) - bias) / np.sqrt(bias))
    return dict(zip(SPECTRAL_T, D)), psi, (pval, np.unwrap(np.angle(C), axis=1)), nconv


def group_delay(gd, n_all, sel):
    """GD of the contacts `sel`; its multiple-comparison threshold spans the pairs analysed together."""
    pval, ph = gd
    pos = np.full((n_all, n_all), -1)
    iu, ju = np.triu_indices(n_all, 1)
    pos[iu, ju] = np.arange(len(iu))
    a, b = np.triu_indices(len(sel), 1)
    k = pos[sel[a], sel[b]]
    p = pval[k]
    s = np.sort(p, axis=None)
    ok = np.nonzero(s <= 0.05 * np.arange(1, s.size + 1) / s.size)[0]
    thr = s[ok[-1]] if len(ok) else -1
    d = _group_delay(p <= thr, ph[k], 1.0 / T)
    W = np.zeros((len(sel),) * 2)
    W[a, b] = W[b, a] = d
    return W


def all_measures(x):
    """Every measure on one epoch (contacts x 512): raw matrices, GD's ingredients, pairs converged."""
    z = normalise(x)
    it = cce_di(z)
    M = {"ANM": anm(z), "IGCI": igci(z), "CDS": _cds(z), "RECI": reci(z), "CCE": it[10][0],
         "DI": it[10][1], "LMFIT": lmfit(z), "CCE5": it[5][0], "DI5": it[5][1]}
    sp, M["PSI"], gd, nconv = spectral(z)
    M.update(sp)
    return M, gd, nconv


def to_weights(M):
    """The paper's conversion before the network step (Pap_method_visulisation.m), undefined as 0."""
    out = {}
    for k, W in M.items():
        W = np.array(W, float)
        np.fill_diagonal(W, 0)
        if k in ("CCE", "CCE5", "GD", "PSI"):
            W = np.abs(W)
        elif k in ("IGCI", "LMFIT", "CDS", "RECI"):
            if k == "CDS":
                out["CDS_raw"] = np.abs(W)
            W = np.abs(W)
            W = np.divide(1.0, W, out=np.zeros_like(W), where=W > 0)
        W[~np.isfinite(W)] = 0
        out[k] = W
    return out
E
cat > $TMPDIR/w/test_pw.py <<'E'
import sys,os,time,warnings; warnings.filterwarnings("ignore")
W=os.environ["TMPDIR"]+"/w"; sys.path.insert(0,"entries/karimi-rouzbahani-2025")
import numpy as np, types
t=time.time(); import pairwise as pw; 
rng=np.random.default_rng(0)
from scipy.signal import lfilter
N=8; e=rng.normal(size=(N,2000)); x=lfilter([1],[1,-.9],e,axis=1); 
for k in range(1,N): x[k,3:]+=.6*x[k-1,:-3]
x=x[:,-512:]
M,gd,nc=pw.all_measures(x); print("compile",time.time()-t,"conv",nc,"tapers",pw.N_TAPERS)
t=time.time(); M,gd,nc=pw.all_measures(x); print("run",time.time()-t)
z=pw.normalise(x)
# references: cdt source files
import importlib.util,pandas as pd
base=W+"/pk/cdt-0.5.23/cdt/causality/pairwise/"
def load(n):
    s=open(base+n+".py").read().replace("from .model import PairwiseModel","class PairwiseModel(object):\n    pass\n")
    m=types.ModuleType(n); exec(s,m.__dict__); return m
A,C,I,R=[load(n) for n in("ANM","CDS","IGCI","RECI")]
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.linear_model import Ridge
Z=z[:,:,None]
def ref(f): 
    o=np.zeros((N,N))
    for i in range(N):
        for j in range(N):
            if i!=j: o[i,j]=f(Z[i],Z[j])
    return o
def fanm(a,b):
    gp=GaussianProcessRegressor(random_state=42).fit(a,b); return A.normalized_hsic(gp.predict(a).reshape(-1,1)-b,a)
def ent(v):
    v=np.atleast_2d(v); d=v.shape[0]; c=np.atleast_2d(np.cov(v)); return .5*(d*np.log(2*np.pi*np.e)+np.linalg.slogdet(c)[1])
def emb(v,k): return np.stack([v[k-1-a:len(v)-a] for a in range(k)]) if k else np.empty((0,len(v)+1))
def fcce(a,b,n=10):
    a=a.ravel();b=b.ravel();s=0
    for i in range(1,n+1):
        Yp=emb(b,i-1)[:,:-1]; Xp=emb(a,i); XY=np.concatenate([Yp,Xp]); s+=ent(np.concatenate([b[i-1:][None],XY]))-ent(XY)
    return s
def fdi(a,b,n=10): return sum(ent(emb(b.ravel(),i))/i for i in range(1,n+1))-fcce(a,b,n)
def flm(a,b):
    m=Ridge().fit(a,b.ravel()); return np.mean((m.predict(a)-b.ravel())**2)
off=~np.eye(N,dtype=bool)
def cmp(n,a,b): 
    a=a[off];b=b[off]; print(f"{n:6s} max rel diff {np.nanmax(np.abs(a-b)/np.nanmax(np.abs(b))):.2e}  nan {np.isnan(a).sum()} {np.isnan(b).sum()} range {np.nanmin(b):.3g} {np.nanmax(b):.3g}")
cmp("ANM",M["ANM"],ref(fanm)); cmp("CDS",M["CDS"],ref(lambda a,b:C.CDS().cds_score(a,b)))
cmp("IGCI",M["IGCI"],ref(lambda a,b:I.IGCI().predict_proba((a,b)))); cmp("RECI",M["RECI"],ref(lambda a,b:R.RECI().b_fit_score(a,b)))
cmp("LMFIT",M["LMFIT"],ref(flm)); cmp("CCE",M["CCE"],ref(fcce)); cmp("DI",M["DI"],ref(fdi)); cmp("DI5",M["DI5"],ref(lambda a,b:fdi(a,b,5)))
sys.path.insert(0,W+"/pk/whl")
if not hasattr(np,"in1d"): np.in1d=np.isin
if not hasattr(np.linalg,"linalg"): np.linalg.linalg=np.linalg
import spectral_connectivity as sc
m=sc.Multitaper(z.T,sampling_frequency=1); conn=sc.Connectivity.from_multitaper(m); print("sc tapers",m.tapers.shape, conn.n_observations)
fr=conn.frequencies
g=conn.pairwise_spectral_granger_prediction()[0]; k=(fr>=1e-5)&(fr<=.5); S=np.nanmean(g[k],0); S[np.isnan(g[k]).mean(0)>.5]=np.nan
cmp("SGC",M["SGC"],S.T)
for n,meth in (("DTF","directed_transfer_function"),("DCOH","directed_coherence"),("PDCOH","partial_directed_coherence")):
    o=np.zeros((N,N))
    for i in range(N):
        for j in range(N):
            if i==j: continue
            c=sc.Connectivity.from_multitaper(sc.Multitaper(z[[i,j]].T,sampling_frequency=1)); v=getattr(c,meth)(); f=c.frequencies
            o[i,j]=np.nanmean(v[0,np.where((f>0)&(f<.5))[0],0,1])
    cmp(n,M[n],o.T)
p=conn.phase_slope_index(frequencies_of_interest=[0,.5],frequency_resolution=.01)[0]; cmp("PSI",M["PSI"],np.abs(p))
d=conn.group_delay(frequencies_of_interest=[0,.5],frequency_resolution=.01)[0][0]; d=np.nan_to_num(np.ma.filled(np.ma.asarray(d),np.nan)); cmp("GD",pw.group_delay(gd,N,np.arange(N)),np.abs(d))
x=rng.normal(size=(45,2000)); x=lfilter([1],[1,-.9],x+.5*x[:1],axis=1)[:,-512:]; z=pw.normalise(x)
for n,f in dict(anm=pw.anm,cds=pw._cds,reci=pw.reci,cce=pw.cce_di,spec=pw.spectral,all=pw.all_measures).items():
    t=time.time(); f(z); print(n,round(time.time()-t,3))
s=pw.spectral(z); t=time.time(); pw.group_delay(s[2],45,np.arange(30)); print("gd",time.time()-t)
E
cd $TMPDIR/w; . v/bin/activate; OPENBLAS_NUM_THREADS=1 python test_pw.py; date -u
```

```
compile 13.25060510635376 conv 28 tapers 5
run 0.11261653900146484
ANM    max rel diff 8.52e-01  nan 0 0 range 0.138 3.6
CDS    max rel diff 2.34e-16  nan 0 0 range 0.0297 0.0592
IGCI   max rel diff 5.71e-12  nan 0 0 range -0.138 0.138
RECI   max rel diff 1.16e-15  nan 0 0 range 0.0183 0.0418
LMFIT  max rel diff 1.12e-15  nan 0 0 range 0.62 0.995
CCE    max rel diff 1.02e-14  nan 0 0 range 4.32 7.26
DI     max rel diff 1.16e-14  nan 0 0 range 1.43 3.54
DI5    max rel diff 7.01e-15  nan 0 0 range 0.946 1.65
Traceback (most recent call last):
  File "/tmp/claude-1001/w/test_pw.py", line 51, in <module>
    import spectral_connectivity as sc
  File "/tmp/claude-1001/w/pk/whl/spectral_connectivity/__init__.py", line 4, in <module>
    from spectral_connectivity.wrapper import multitaper_connectivity
  File "/tmp/claude-1001/w/pk/whl/spectral_connectivity/wrapper.py", line 5, in <module>
    import xarray as xr
ModuleNotFoundError: No module named 'xarray'
Fri Jan  1 10:01:55 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; uv pip install -q xarray 2>&1|tail -1; cat > dbg.py <<'E'
import sys,os,types; W=os.environ["TMPDIR"]+"/w"; sys.path.insert(0,"entries/karimi-rouzbahani-2025")
import numpy as np, pairwise as pw
from scipy.signal import lfilter
rng=np.random.default_rng(0); N=3; x=lfilter([1],[1,-.9],rng.normal(size=(N,2000)),axis=1)[:,-512:]; x[1]+=.6*x[0]; z=pw.normalise(x)
s=open(W+"/pk/cdt-0.5.23/cdt/causality/pairwise/ANM.py").read().replace("from .model import PairwiseModel","class PairwiseModel(object):\n    pass\n")
A=types.ModuleType("A"); exec(s,A.__dict__)
from sklearn.gaussian_process import GaussianProcessRegressor
a,b=z[0][:,None],z[1][:,None]
gp=GaussianProcessRegressor(random_state=42).fit(a,b); print(gp.kernel_)
r=gp.predict(a).reshape(-1,1)-b
K=np.exp(-.5*(a-a.T)**2)
from scipy.linalg import cho_factor,cho_solve
al=cho_solve(cho_factor(K+1e-10*np.eye(512),lower=True),b); r2=K@al-b
print("resid",np.abs(r-r2).max(),r.std(),(r+1e-10*al).std())
rs=(r-r.mean())/r.std(); xs=(a-a.mean())/a.std()
idx=np.floor(np.r_[0:512:float(511)/199]).astype(int); print(len(idx), idx[-1])
print("hsic",A.normalized_hsic(r,a), pw._hsic_all(pw._rbf_centred(xs[idx,0]),rs[idx].T.copy()), pw.anm(z)[0,1])
L=A.rbf_dot(xs[idx],-1); H=np.eye(len(idx))-1/len(idx); print("K diff",np.abs(H@L@H-pw._rbf_centred(xs[idx,0])).max(), np.abs(L-L.T).max())
L=A.rbf_dot(rs[idx],-1); print("L diff",np.abs(H@L@H-pw._rbf_centred(rs[idx,0])).max())
E
(OPENBLAS_NUM_THREADS=1 timeout 60 python dbg.py) & (sed 's/^cmp("ANM".*$//;s/^cmp("LMFIT".*$//;s/^cmp("IGCI".*$//' test_pw.py > test_sp.py; OPENBLAS_NUM_THREADS=1 timeout 90 python test_sp.py 2>&1 | tail -22) ; wait
```

```
/tmp/claude-1001/w/v/lib/python3.13/site-packages/sklearn/gaussian_process/kernels.py:441: ConvergenceWarning: The optimal value found for dimension 0 of parameter k2__length_scale is close to the specified lower bound 1e-05. Decreasing the bound and calling fit again may find a better value.
  warnings.warn(
0.998**2 * RBF(length_scale=1e-05)
resid 2.348762713331976 1.0097611132592764e-10 0.8278977372685623
200 511
hsic 4.7269846735537815 [4.72698467] 0.7878763609166339
K diff 2.4424906541753444e-15 0.0
L diff 1.9984014443252818e-15
compile 0.959465742111206 conv 28 tapers 5
run 0.10810375213623047
sc tapers (512, 5) 5
SGC    max rel diff 6.64e-15  nan 0 0 range 0.0695 0.652
DTF    max rel diff 3.83e-03  nan 0 0 range 0.0956 0.342
DCOH   max rel diff 4.41e-03  nan 0 0 range 0.121 0.654
PDCOH  max rel diff 3.83e-03  nan 0 0 range 0.0956 0.342
PSI    max rel diff 8.57e-15  nan 0 0 range 0.963 73
GD     max rel diff nan  nan 0 0 range 0 0
anm 0.997
cds 0.008
reci 0.0
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
import sklearn,inspect; print(sklearn.__version__)
from sklearn.gaussian_process import GaussianProcessRegressor as G
s=inspect.getsource(G.fit); i=s.find("kernel is None"); print(s[i-50:i+400])
E
for v in 0.24.1 1.0.1 1.4.2; do curl -s https://raw.githubusercontent.com/scikit-learn/scikit-learn/$v/sklearn/gaussian_process/_gpr.py > gpr_$v.py; echo "== $v"; grep -n -A3 "kernel is None" gpr_$v.py | head -8; grep -n -A4 "y_mean.shape\[1\] == 1\|squeeze" gpr_$v.py | head -12; done
cat > t2.py <<'E'
import sys,os,types; W=os.environ["TMPDIR"]+"/w"; sys.path.insert(0,"entries/karimi-rouzbahani-2025"); sys.path.insert(0,W+"/pk/whl")
import numpy as np, pairwise as pw
from scipy.signal import lfilter
np.in1d=np.isin; np.linalg.linalg=np.linalg
import spectral_connectivity as sc
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF,ConstantKernel as CK
rng=np.random.default_rng(0); N=6; x=lfilter([1],[1,-.9],rng.normal(size=(N,2000)),axis=1)
for k in range(1,N): x[k]=.3*x[k]+np.roll(x[k-1],2)
x=x[:,-512:]; M,gd,nc=pw.all_measures(x); z=pw.normalise(x)
conn=sc.Connectivity.from_multitaper(sc.Multitaper(z.T,sampling_frequency=1))
d=conn.group_delay(frequencies_of_interest=[0,.5],frequency_resolution=.01)[0][0]; d=np.nan_to_num(np.ma.filled(np.ma.asarray(d),np.nan))
g=pw.group_delay(gd,N,np.arange(N)); print("GD",np.abs(g-np.abs(d)).max(),np.round(g[0],3))
E=0;L=0
for i in range(N):
  for j in range(N):
    if i==j: continue
    c=sc.Connectivity.from_multitaper(sc.Multitaper(z[[i,j]].T,sampling_frequency=1)); f=c.frequencies; v=np.nanmean(c.directed_transfer_function()[0,np.where((f>0)&(f<.5))[0],0,1]); e=abs(v-M["DTF"][j,i])
    if i<j: E=max(E,e)
    else: L=max(L,e)
print("DTF pair order as given",E,"reversed",L)
s=open(W+"/pk/cdt-0.5.23/cdt/causality/pairwise/ANM.py").read().replace("from .model import PairwiseModel","class PairwiseModel(object):\n    pass\n")
A=types.ModuleType("A"); exec(s,A.__dict__)
k=CK(1.0,"fixed")*RBF(1.0,"fixed"); r=[]
for i in range(N):
  for j in range(N):
    if i!=j:
      a,b=z[i][:,None],z[j][:,None]; r.append(abs(A.normalized_hsic(GaussianProcessRegressor(kernel=k).fit(a,b).predict(a).reshape(-1,1)-b,a)-M["ANM"][i,j]))
print("ANM",max(r),M["ANM"].max())
E
OPENBLAS_NUM_THREADS=1 python t2.py
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > atl.py <<'E'
import fsspec,gzip,hashlib,nibabel as nib,numpy as np,os,pickle,io,pandas as pd,json,requests
u="https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOSPA_desc-th0_dseg.nii.gz?versionId=O.Tcu_rzLVaU4GFk0n8H.vfqK8s11tRK"
b=requests.get(u).content; print(len(b),hashlib.md5(b).hexdigest())
im=nib.Nifti1Image.from_bytes(gzip.decompress(b)); A=np.asarray(im.dataobj).astype(int); print(im.affine,A.shape,np.unique(A))
for n in ("tpl-MNI152NLin6Asym_atlas-HOSPA_dseg.tsv",):
    print(requests.get("https://raw.githubusercontent.com/templateflow/tpl-MNI152NLin6Asym/318c81a96ed68654e4f07f369866060b538daedd/"+n).text)
T=pickle.load(open("small.pkl","rb")); inv=np.linalg.inv(im.affine)
rows=[]; 
for s in sorted({n.split("/")[0] for n in T if n.startswith("sub-")}):
    el=[m for m in T if m.startswith(s+"/") and m.endswith("electrodes.tsv")][0]; ch=sorted(m for m in T if m.startswith(s+"/") and m.endswith("channels.tsv"))[0]
    e=pd.read_csv(io.BytesIO(T[el]),sep="\t",encoding="utf-8-sig").set_index("name"); d=pd.read_csv(io.BytesIO(T[ch]),sep="\t",encoding="utf-8-sig")
    assert e.index.is_unique
    d=d[(d.status=="good")&d.name.map(e.x.notna())]; xyz=e.loc[d.name,["x","y","z"]].to_numpy(float); soz=d.status_description.astype(str).str.contains("soz").to_numpy()
    ijk=np.rint(nib.affines.apply_affine(inv,xyz)).astype(int); ok=((ijk>=0)&(ijk<A.shape)).all(1); lab=np.where(ok,A[tuple(np.clip(ijk,0,np.array(A.shape)-1).T)],0)
    gray=(lab>0)&~np.isin(lab,[1,12])
    keep=[0]
    for i in range(1,len(xyz)):
        if soz[i] or (np.linalg.norm(xyz[keep]-xyz[i],axis=1)>=10).all(): keep.append(i)
    dist=np.zeros(len(xyz),bool); dist[keep]=True
    pool=gray&dist&~soz; left=d.name.str.upper().str.startswith("L").to_numpy()
    rows.append((s,len(d),soz.sum(),(lab==0).sum(),np.isin(lab,[1,12]).sum(),gray.sum(),pool.sum(),pool.sum()+soz.sum(),max(0,min(30-soz.sum(),pool.sum())),np.abs(xyz).max(),np.median(xyz[left,0]) if left.any() else np.nan, np.median(xyz[~left,0]) if (~left).any() else np.nan))
r=pd.DataFrame(rows,columns="s n soz unlab white gray pool union nnon maxabs medxL medxnonL".split()); print(r.round(1).to_string()); print(r.describe().round(1)); U=r.union.to_numpy(); print((U**2).mean(),(U**2).mean()/45**2)
E
python atl.py
```

```
144435 4b70d3b8f3dcb4ccdfcc1f04977d120a
[[   1.    0.    0.  -91.]
 [   0.    1.    0. -126.]
 [   0.    0.    1.  -72.]
 [   0.    0.    0.    1.]] (182, 218, 182) [ 0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21]
index	name	xyz
1	Left Cerebral White Matter	32, 37, 50
2	Left Cerebral Cortex	20, 63, 35
3	Left Lateral Ventricle	33, 40, 41
4	Left Thalamus	39, 51, 39
5	Left Caudate	39, 71, 38
6	Left Putamen	34, 67, 34
7	Left Pallidum	36, 62, 35
8	Brain-Stem	46, 49, 18
9	Left Hippocampus	31, 54, 27
10	Left Amygdala	33, 61, 27
11	Left Accumbens	40, 70, 33
12	Right Cerebral White Matter	61, 38, 51
13	Right Cerebral Cortex	65, 42, 61
14	Right Lateral Ventricle	55, 45, 44
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/karimi-rouzbahani-2025/seeg_flow.py <<'E'
"""Loading, contact selection, network metrics and statistics for OpenNeuro ds004100 (v1.1.3).

Karimi-Rouzbahani & McGonigal (2025), Network Neuroscience, doi:10.1162/netn_a_00454. Everything is
streamed from the snapshot's pinned addresses; nothing is written to disk.

Where the parameters come from (claims file, M1 to M7, which cites the paper and its code
github.com/HamidKarimi-Rouzbahani/Intracranial_epilepsy_connectivity at 0ffc3fb):
- 256 Hz, 55 to 65 Hz bandstop after resampling, on the window the code cuts (the first 120 s of an
  interictal file; an ictal file from 4 s before onset to 4 s after the end): Methods, Preprocessing,
  and Pap_method_visulisation.m. The filter's design is a standard choice: a zero-phase Kaiser FIR with
  60 dB stopband and 0.75 Hz transitions, which are MATLAB bandstop's defaults as understood here.
- Three 2 s epochs per recording: Methods, Calculation of Directed Connectivity Measures.
- Contacts: good status, with coordinates; SOZ when status_description contains "soz"; non-SOZ ones from
  grey matter at 10 mm or more from contacts kept before them in file order; 30 in all, 10 random
  draws: Methods, Preprocessing, and Pap_method_visulisation.m.
- Grey matter: the Harvard-Oxford subcortical atlas (atlas 3 of mni2atlas), most probable label at the
  contact's voxel, not white matter and not unlabelled, as the code does. Here the same FSL atlas's
  maximum-probability volume (threshold 0, 1 mm) comes from TemplateFlow, pinned by object version.
- Node metrics: BCT's strengths_dir, mean_first_passage_time, clustering_coef_wd, charpath on
  distance_wei, betweenness_wei (Methods, Node Metrics).
- Bayes factors: bayesFactor's bf.ttest2 and bf.ttest (JZS prior, scale sqrt(2)/2) and bf.anova.
Choices the paper leaves open (O1 to O4 of the claims file) are kept as separate outputs.
"""
import gzip
import io
import json
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import nibabel as nib
import numpy as np
import pandas as pd
import requests
from numba import njit
from scipy.integrate import quad
from scipy.signal import fftconvolve, firwin, kaiserord, resample_poly

import pairwise as pw

DATASET, TAG = "ds004100", "1.1.3"
API = "https://openneuro.org/crn/graphql"
ATLAS = ("https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-"
         "HOSPA_desc-th0_dseg.nii.gz?versionId=O.Tcu_rzLVaU4GFk0n8H.vfqK8s11tRK")
WHITE = (1, 12)               # left and right cerebral white matter in that atlas
FS = 256
N_CONTACTS, MIN_MM, N_DRAWS = 30, 10.0, 10
PAPER_KEY = "karimi-rouzbahani-2025"
MEASURES = pw.MEASURES + pw.VARIANTS
# metric names; "_t" is the value on the transposed matrix (reading b of O1)
METRICS = ["in", "out", "fpt_from", "fpt_to", "fpt_from_t", "fpt_to_t", "cc", "ecc", "ecc_t",
           "ecc_raw", "ecc_raw_t", "btw", "btw_raw"]


def seed(claim, k=0):
    return zlib.crc32(f"{PAPER_KEY}/{claim}".encode()) + k


# ------------------------------------------------------------------------------------ reading
def get(url, start=None, end=None, tries=5):
    h = {} if start is None else {"Range": f"bytes={start}-{end - 1}"}
    for k in range(tries):
        try:
            r = requests.get(url, headers=h, timeout=60)
            r.raise_for_status()
            if start is not None and len(r.content) != end - start:
                raise IOError("short read")
            return r.content
        except (requests.RequestException, IOError):
            if k == tries - 1:
                raise
            time.sleep(2 ** k)


def snapshot_files():
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size directory id urls } } }' % (DATASET, TAG))
    r = requests.post(API, json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def read_small(files):
    """Every TSV and JSON file of the snapshot, as bytes by name."""
    names = [n for n in files if n.endswith((".tsv", ".json")) or n in ("README", "CHANGES")]
    with ThreadPoolExecutor(16) as ex:
        return dict(zip(names, ex.map(lambda n: get(files[n]["urls"][0]), names)))


def tsv(raw):
    return pd.read_csv(io.BytesIO(raw), sep="\t", encoding="utf-8-sig")


def recordings(files, small):
    """One row per EDF file, with its JSON and its events."""
    rows = []
    for n in sorted(f for f in files if f.endswith("_ieeg.edf")):
        b = n[:-len("_ieeg.edf")]
        j = json.loads(small[b + "_ieeg.json"])
        r = dict(name=n, base=b, sub=n[4:10], period="ictal" if "task-ictal" in n else "interictal",
                 run=int(n.split("run-")[1][:2]), fs=j["SamplingFrequency"],
                 duration=j["RecordingDuration"], size=files[n]["size"], id=files[n]["id"],
                 url=files[n]["urls"][0], onset=np.nan, offset=np.nan)
        if r["period"] == "ictal":
            e = tsv(small[b + "_events.tsv"])
            r["onset"] = float(e.onset[e.trial_type == "sz onset"].iloc[0])
            r["offset"] = float(e.onset[e.trial_type == "sz offset"].iloc[0]) + 1 / r["fs"]
        rows.append(r)
    return pd.DataFrame(rows)


def edf_header(url):
    h = get(url, 0, 256)
    ns = int(h[252:256])
    b = get(url, 256, 256 + 256 * ns)
    lab = [b[16 * i:16 * i + 16].decode("latin1").strip() for i in range(ns)]
    spr = np.array([int(b[216 * ns + 8 * i:216 * ns + 8 * i + 8]) for i in range(ns)])
    return dict(labels=lab, spr=spr, start=int(h[184:192]), n_records=int(h[236:244]),
                record_s=float(h[244:252]), dim=[b[96 * ns + 8 * i:96 * ns + 8 * i + 8].decode("latin1").strip()
                                                 for i in range(ns)],
                scale=(float(b[112 * ns:112 * ns + 8]) - float(b[104 * ns:104 * ns + 8])) / 65535)


def read_edf(url, hdr, t0, t1):
    """Seconds t0 to t1 (whole records of 1 s) of all data channels, in the file's unit."""
    bl = 2 * hdr["spr"].sum()
    raw = np.frombuffer(get(url, hdr["start"] + t0 * bl, hdr["start"] + t1 * bl), "<i2")
    raw = raw.reshape(t1 - t0, -1)
    n = hdr["spr"][0]
    m = len(hdr["labels"]) - 1                 # the last signal is the annotations
    assert (hdr["spr"][:m] == n).all() and hdr["record_s"] == 1.0
    return raw[:, :m * n].reshape(t1 - t0, m, n).transpose(1, 0, 2).reshape(m, -1) * hdr["scale"]


_n, _beta = kaiserord(60, 0.75 / (FS / 2))
BANDSTOP = firwin(_n | 1, [55.375, 64.625], window=("kaiser", _beta), fs=FS, pass_zero="bandstop")
PAD = 4                                        # s; the filter reaches 2.4 s


def epoch_starts(rec):
    """Start of the early, mid and late epochs, and the analysed window, in seconds."""
    if rec["period"] == "interictal":
        return [0.0, 59.0, 118.0], (0.0, 120.0)
    a, b = rec["onset"], rec["offset"]
    return [a, (a + b - 2) / 2, b - 2], (a - 4, b + 4)


def load_epochs(rec, hdr):
    """(3, channels, 512) at 256 Hz, notch filtered, reading only the seconds around each epoch."""
    starts, (w0, w1) = epoch_starts(rec)
    fs, out = int(round(rec["fs"])), []
    g = np.gcd(FS, fs)
    for s in starts:
        a = max(int(np.floor(s)) - PAD, int(np.floor(w0)), 0)
        b = min(int(np.ceil(s)) + 2 + PAD, int(np.ceil(w1)), hdr["n_records"])
        x = resample_poly(read_edf(rec["url"], hdr, a, b), FS // g, fs // g, axis=1, window=("kaiser", 5.0))
        y = fftconvolve(x, BANDSTOP[None], mode="same", axes=1)
        k = int(round((s - a) * FS))
        out.append(y[:, k:k + 512])
    return np.stack(out)


# ------------------------------------------------------------------------------------ contacts
def load_atlas():
    im = nib.Nifti1Image.from_bytes(gzip.decompress(get(ATLAS)))
    return np.asarray(im.dataobj).astype(int), im.affine


def contact_table(small, recs, sub, atlas):
    """Good contacts with coordinates, in file order, with SOZ, grey-matter and distance flags.

    One SOZ list per patient, that of its first ictal recording: the lists are the same in all
    recordings of a patient but one (HUP180 interictal run 2 keeps the list before v1.1.3).
    """
    r = recs[(recs["sub"] == sub)].sort_values(["period", "run"]).iloc[0]
    ch = tsv(small[r.base + "_channels.tsv"])
    el = tsv(small[[n for n in small if n.startswith(f"sub-{sub}/") and n.endswith("electrodes.tsv")][0]])
    d = ch.merge(el[["name", "x", "y", "z"]], on="name", how="left", validate="1:1")
    d["index"] = np.arange(len(d))
    d["soz"] = d.status_description.astype(str).str.contains("soz")
    d = d[(d.status == "good") & d.x.notna()].reset_index(drop=True)
    xyz = d[["x", "y", "z"]].to_numpy(float)
    A, aff = atlas
    ijk = np.rint(nib.affines.apply_affine(np.linalg.inv(aff), xyz)).astype(int)
    inside = ((ijk >= 0) & (ijk < A.shape)).all(1)
    d["label"] = np.where(inside, A[tuple(np.clip(ijk, 0, np.array(A.shape) - 1).T)], 0)
    d["grey"] = (d.label > 0) & ~d.label.isin(WHITE)
    keep = [0]
    for i in range(1, len(d)):
        if d.soz[i] or (np.linalg.norm(xyz[keep] - xyz[i], axis=1) >= MIN_MM).all():
            keep.append(i)
    d["spaced"] = np.isin(np.arange(len(d)), keep)
    d["pool"] = d.grey & d.spaced & ~d.soz
    return d


def draw_contacts(d, rng, cap=False):
    """Positions in `d` of one draw. cap=False keeps every SOZ contact (reading a of O4);
    cap=True draws 30 from all eligible contacts when SOZ contacts number 30 or more (reading b)."""
    soz, pool = np.nonzero(d.soz)[0], np.nonzero(d["pool"])[0]
    if cap and len(soz) >= N_CONTACTS:
        return np.sort(rng.choice(np.r_[soz, pool], N_CONTACTS, replace=False))
    k = min(max(N_CONTACTS - len(soz), 0), len(pool))
    return np.sort(np.r_[soz, rng.choice(pool, k, replace=False)]).astype(int)


# ------------------------------------------------------------------------------------ node metrics
@njit(cache=True)
def _floyd(L):
    n = L.shape[0]
    D = np.where(L > 0, L, np.inf)
    for i in range(n):
        D[i, i] = 0.0
    for k in range(n):
        for i in range(n):
            a = D[i, k]
            for j in range(n):
                if a + D[k, j] < D[i, j]:
                    D[i, j] = a + D[k, j]
    return D


@njit(cache=True)
def _betweenness(L):
    """BCT betweenness_wei (Brandes) on a dense length matrix, zero meaning no link."""
    n = L.shape[0]
    BC = np.zeros(n)
    for u in range(n):
        D = np.full(n, np.inf)
        NP = np.zeros(n)
        P = np.zeros((n, n), np.bool_)
        done = np.zeros(n, np.bool_)
        order = np.empty(n, np.int64)
        D[u] = 0.0
        NP[u] = 1.0
        q = 0
        for _ in range(n):
            v, best = -1, np.inf
            for w in range(n):
                if not done[w] and D[w] < best:
                    v, best = w, D[w]
            if v < 0:
                break
            done[v] = True
            order[q] = v
            q += 1
            for w in range(n):
                if done[w] or L[v, w] <= 0:
                    continue
                d = D[v] + L[v, w]
                if d < D[w]:
                    D[w] = d
                    NP[w] = NP[v]
                    P[w, :] = False
                    P[w, v] = True
                elif d == D[w]:
                    NP[w] += NP[v]
                    P[w, v] = True
        DP = np.zeros(n)
        for k in range(q - 1, 0, -1):
            w = order[k]
            BC[w] += DP[w]
            for v in range(n):
                if P[w, v]:
                    DP[v] += (1 + DP[w]) * NP[v] / NP[w]
    return BC


@njit(cache=True)
def _mfpt(W):
    n = W.shape[0]
    P = np.empty((n, n))
    for i in range(n):
        P[i] = W[i] / W[i].sum()
    w = np.linalg.solve(np.eye(n) - P.T + 1.0, np.ones(n))
    Z = np.linalg.inv(np.eye(n) - P + np.ones((n, 1)) * w.reshape(1, n))
    M = np.empty((n, n))
    for i in range(n):
        for j in range(n):
            M[i, j] = (Z[j, j] - Z[i, j]) / w[j]
    return M


@njit(cache=True)
def _node(W, transposed):
    """The 13 METRICS of one weight matrix (source, target), zero diagonal."""
    n = W.shape[0]
    out = np.full((13, n), np.nan)
    for i in range(n):
        out[0, i] = W[:, i].sum()
        out[1, i] = W[i].sum()
    L = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if W[i, j] != 0:
                L[i, j] = 1.0 / W[i, j]
    DL, DR = _floyd(L), _floyd(W)
    if np.isfinite(DL).all():
        M = _mfpt(W)
        N = _mfpt(W.T.copy()) if transposed else M
        for i in range(n):
            out[2, i], out[3, i] = M[i].mean(), M[:, i].mean()
            out[4, i], out[5, i] = N[i].mean(), N[:, i].mean()
    for k, D in ((7, DL), (9, DR)):
        for i in range(n):
            a = b = -1.0
            for j in range(n):
                if i != j:
                    if np.isfinite(D[i, j]):
                        a = max(a, D[i, j])
                    if np.isfinite(D[j, i]):
                        b = max(b, D[j, i])
            if a >= 0:
                out[k, i] = a
            if (b if transposed else a) >= 0:
                out[k + 1, i] = b if transposed else a
    out[11], out[12] = _betweenness(L), _betweenness(W)
    S = np.cbrt(W) + np.cbrt(W.T)
    A = (W != 0).astype(np.float64)
    S3, A2 = S @ S @ S, A @ A
    for i in range(n):
        K = A[i].sum() + A[:, i].sum()
        c = S3[i, i] / 2
        out[6, i] = 0.0 if c == 0 else c / (K * (K - 1) - 2 * A2[i, i])
    return out


def node_metrics(M, gd, n_all, sel):
    """(contacts, measures, metrics) for the contacts `sel`, in absolute value (M6)."""
    out = np.empty((len(sel), len(MEASURES), len(METRICS)))
    sub = {k: v[np.ix_(sel, sel)] for k, v in M.items()}
    sub["GD"] = pw.group_delay(gd, n_all, sel)
    for m, k in enumerate(MEASURES):
        v = _node(sub[k], k in pw.SPECTRAL_T)
        out[:, m] = np.abs(v).T
    return out


def rescale(F):
    """0 to 1 over the contacts of one recording, epoch and draw (M6); axis 0 is contacts."""
    lo, hi = np.nanmin(F, 0), np.nanmax(F, 0)
    with np.errstate(invalid="ignore", divide="ignore"):
        return (F - lo) / (hi - lo)


def analyse_patient(job):
    """All epochs of one patient. job: recordings (dicts), contact table, draws {set: [positions]}.

    Sets: 'main' holds the 10 draws whose contact-level metrics are returned; other sets return only
    the SOZ and non-SOZ means of the rescaled metrics.
    """
    import warnings
    warnings.filterwarnings("ignore", message="(Mean of empty|All-NaN)")
    d, out = job["contacts"], dict(sub=job["sub"], recs=[], F={}, G={}, check=[])
    soz = d.soz.to_numpy()
    union = np.unique(np.concatenate([p for s in job["draws"].values() for p in s]))
    at = {p: i for i, p in enumerate(union)}
    chan = d["index"].to_numpy()[union]

    def fetch(r):
        h = edf_header(r["url"])
        return h, load_epochs(r, h)
    with ThreadPoolExecutor(4) as ex:
        loaded = ex.map(fetch, job["recs"])
        for r, (h, X) in zip(job["recs"], loaded):
            names = [h["labels"][c] for c in chan]
            x = X[:, chan]
            out["recs"].append((r["period"], r["run"]))
            c = dict(name=r["base"].split("/")[-1], labels_match=names == list(d.name.to_numpy()[union]),
                     units=sorted({h["dim"][i] for i in chan}), flat=int((x.std(2) == 0).sum()),
                     sd=float(np.median(x.std(2))), peak=float(np.abs(x).max()), conv=0, pairs=0, neg_di=0,
                     n_header_s=h["n_records"], hash=[zlib.crc32(np.round(e, 3).tobytes()) for e in x])
            for e in range(3):
                good = x[e].std(1) > 0
                M, gd, nconv = pw.all_measures(np.where(good[:, None], x[e], np.random.default_rng(0).normal(
                    size=x[e].shape)) if not good.all() else x[e])
                off = ~np.eye(len(union), dtype=bool)
                c["neg_di"] += int((M["DI"][off] < 0).sum())
                c["conv"] += int(nconv)
                c["pairs"] += len(union) * (len(union) - 1) // 2
                M = pw.to_weights(M)
                for s, sets in job["draws"].items():
                    for k, p in enumerate(sets):
                        sel = np.array([at[q] for q in p])
                        F = node_metrics(M, gd, len(union), sel)
                        F[~good[sel]] = np.nan
                        R, z = rescale(F), soz[p]
                        g = np.full((2,) + F.shape[1:], np.nan)
                        if z.any():
                            g[0] = np.nanmean(R[z], 0)
                        if (~z).any():
                            g[1] = np.nanmean(R[~z], 0)
                        out["G"].setdefault(s, []).append(g.astype(np.float32))
                        if s in ("main", "cap"):
                            out["F"].setdefault(s, []).append(F.astype(np.float32))
            out["check"].append(c)
    nr = len(out["recs"])
    for s in out["G"]:
        out["G"][s] = np.stack(out["G"][s]).reshape(nr, 3, -1, 2, len(MEASURES), len(METRICS))
    for s in out["F"]:
        out["F"][s] = np.stack(out["F"][s]).reshape(nr, 3, N_DRAWS, -1, len(MEASURES), len(METRICS))
    out["soz"] = {s: np.array([soz[p] for p in job["draws"][s]]) for s in out["F"]}
    out["pos"] = {s: np.array(job["draws"][s]) for s in out["F"]}
    return out


# ------------------------------------------------------------------------------------ statistics
def _jzs(t, neff, df, r=np.sqrt(2) / 2):
    if not np.isfinite(t):
        return np.nan
    f = lambda g: ((1 + neff * g * r * r) ** -0.5 * (1 + t * t / ((1 + neff * g * r * r) * df)) ** (-(df + 1) / 2)
                   * (2 * np.pi) ** -0.5 * g ** -1.5 * np.exp(-1 / (2 * g)))
    h = lambda u: f(u / (1 - u)) / (1 - u) ** 2          # the half line mapped to 0..1
    return quad(h, 0, 1, limit=200)[0] / (1 + t * t / df) ** (-(df + 1) / 2)


def bf_ttest2(x, y):
    """bayesFactor bf.ttest2: BF10 of an unpaired t test, and the difference of means (x minus y)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    x, y = x[np.isfinite(x)], y[np.isfinite(y)]
    nx, ny = len(x), len(y)
    if nx < 2 or ny < 2:
        return np.nan, np.nan
    sp = np.sqrt(((nx - 1) * x.var(ddof=1) + (ny - 1) * y.var(ddof=1)) / (nx + ny - 2))
    d = x.mean() - y.mean()
    return _jzs(d / (sp * np.sqrt(1 / nx + 1 / ny)) if sp > 0 else np.nan, nx * ny / (nx + ny), nx + ny - 2), d


def bf_ttest(x, y=0.0):
    """bayesFactor bf.ttest: BF10 of a paired (or one-sample) t test, and the mean difference."""
    v = np.asarray(x, float) - y
    v = v[np.isfinite(v)]
    if len(v) < 2 or v.std() == 0:
        return np.nan, np.nan
    return _jzs(v.mean() / (v.std(ddof=1) / np.sqrt(len(v))), len(v), len(v) - 1), v.mean()


def bf_anova(y, factors, rng, n=20000):
    """BF of the main-effects model over the intercept-only one (Rouder et al. 2012), as bf.anova:
    zero-sum coded fixed effects, one g per factor with a scaled inverse chi-square prior of scale
    1/2, integrated by Monte Carlo. factors: list of label arrays."""
    y = np.asarray(y, float)
    N, Xs = len(y), []
    for f in factors:
        lev = np.unique(f)
        D = (np.asarray(f)[:, None] == lev[None]).astype(float)
        k = len(lev)
        w, V = np.linalg.eigh(np.eye(k) - 1.0 / k)
        Xs.append(D @ V[:, 1:])
    sizes = [x.shape[1] for x in Xs]
    X = np.concatenate(Xs, 1)
    X = X - X.mean(0)
    yt = y - y.mean()
    g = 0.5 / rng.chisquare(1, size=(n, len(Xs)))
    gi = np.repeat(1 / g, sizes, axis=1)
    V = X.T @ X + gi[:, :, None] * np.eye(X.shape[1])
    b = X.T @ yt
    q = np.einsum("j,nj->n", b, np.linalg.solve(V, np.broadcast_to(b, (n, len(b)))[..., None])[..., 0])
    logp = 0.5 * np.log(gi).sum(1) - 0.5 * np.linalg.slogdet(V)[1]
    return float(np.mean(np.exp(logp - (N - 1) / 2 * np.log1p(-q / (yt @ yt)))))


def drop_outliers(v):
    """MATLAB rmoutliers: beyond three scaled median absolute deviations of the median."""
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    m = np.median(v)
    return v[np.abs(v - m) <= 3 * 1.4826022185056018 * np.median(np.abs(v - m))]
E
cat > $TMPDIR/w/run1.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,"entries/karimi-rouzbahani-2025")
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np, seeg_flow as sf, resource
t=time.time(); files=sf.snapshot_files(); small=sf.read_small(files); recs=sf.recordings(files,small); at=sf.load_atlas(); print("meta",time.time()-t,len(recs))
subs=sys.argv[1].split(",")
for s in subs:
    d=sf.contact_table(small,recs,s,at); rng=np.random.default_rng(1); 
    job=dict(sub=s,contacts=d,recs=recs[(recs["sub"]==s)].to_dict("records")[:int(sys.argv[2])],draws={"main":[sf.draw_contacts(d,rng) for _ in range(10)],"s1":[sf.draw_contacts(d,rng) for _ in range(10)]})
    t=time.time(); o=sf.analyse_patient(job); print(s,len(job["recs"]),"recs",time.time()-t,"s; rss",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
    for c in o["check"]: print({k:v for k,v in c.items() if k!="hash"})
    print({m:np.isnan(o["F"]["main"][...,j,:]).mean((0,1,2,3)).round(2).tolist() for j,m in enumerate(sf.MEASURES) if np.isnan(o["F"]["main"][...,j,:]).any()})
    g=np.nanmean(o["G"]["main"],(0,1,2)); print((g[0]-g[1])[:,:2].round(2).tolist())
E
cd $TMPDIR/w; . v/bin/activate; (python run1.py HUP190 2)& (python run1.py HUP070,HUP116 3) ; wait; date -u
```

```
meta 7.925516366958618 319
HUP190 2 recs 25.1505708694458 s; rss 0.576928
{'name': 'sub-HUP190_ses-presurgery_task-ictal_acq-seeg_run-01', 'labels_match': True, 'units': ['uV'], 'flat': 0, 'sd': 248.79985618663713, 'peak': 21811.246122277385, 'conv': 2966, 'pairs': 2970, 'neg_di': 0, 'n_header_s': 274}
{'name': 'sub-HUP190_ses-presurgery_task-ictal_acq-seeg_run-02', 'labels_match': True, 'units': ['uV'], 'flat': 0, 'sd': 214.1281171433725, 'peak': 8182.320932363652, 'conv': 2968, 'pairs': 2970, 'neg_di': 0, 'n_header_s': 272}
{'GD': [0.0, 0.0, 0.15, 0.15, 0.15, 0.15, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]}
[[0.09000000357627869, 0.17000000178813934], [0.05000000074505806, 0.05000000074505806], [0.009999999776482582, -0.019999999552965164], [0.019999999552965164, 0.25], [-0.029999999329447746, 0.27000001072883606], [0.07000000029802322, 0.23999999463558197], [-0.0, -0.0], [0.07999999821186066, 0.07999999821186066], [0.09000000357627869, -0.009999999776482582], [0.15000000596046448, -0.009999999776482582], [0.09000000357627869, -0.009999999776482582], [0.07000000029802322, 0.029999999329447746], [0.14000000059604645, 0.23999999463558197], [-0.019999999552965164, 0.029999999329447746], [-0.03999999910593033, 0.23000000417232513], [0.05999999865889549, 0.25]]
meta 7.926549911499023 319
HUP070 3 recs 31.450060844421387 s; rss 0.562416
{'name': 'sub-HUP070_ses-presurgery_task-ictal_acq-ecog_run-01', 'labels_match': True, 'units': ['uV'], 'flat': 0, 'sd': 68.4154055184174, 'peak': 1300.2428557126516, 'conv': 2709, 'pairs': 2709, 'neg_di': 0, 'n_header_s': 193}
{'name': 'sub-HUP070_ses-presurgery_task-ictal_acq-ecog_run-02', 'labels_match': True, 'units': ['uV'], 'flat': 0, 'sd': 65.92980593413684, 'peak': 1754.3444167469797, 'conv': 2709, 'pairs': 2709, 'neg_di': 0, 'n_header_s': 189}
{'name': 'sub-HUP070_ses-presurgery_task-ictal_acq-ecog_run-03', 'labels_match': True, 'units': ['uV'], 'flat': 0, 'sd': 62.46847423791616, 'peak': 1389.0796044306835, 'conv': 2709, 'pairs': 2709
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/karimi-rouzbahani-2025; python3 - <<'E'
s=open("pairwise.py").read()
s=s.replace('''@njit(cache=True)
def _wilson(''','''FM = {"contract", "reassoc", "arcp", "nsz"}      # fast arithmetic that keeps nan and inf checks valid


@njit(cache=True, fastmath=FM)
def _wilson(''')
s=s.replace('''            det = p0 * p3 - p1 * p2
            i0, i1, i2, i3 = p3 / det, -p1 / det, -p2 / det, p0 / det
''','''            det = p0 * p3 - p1 * p2
            det = np.conj(det) * (1.0 / (det.real ** 2 + det.imag ** 2))
            i0, i1, i2, i3 = p3 * det, -p1 * det, -p2 * det, p0 * det
''')
s=s.replace('''            err = max(err, abs(q0 - p0), abs(q1 - p1), abs(q2 - p2), abs(q3 - p3))
''','''            for d in (q0 - p0, q1 - p1, q2 - p2, q3 - p3):
                e2 = d.real ** 2 + d.imag ** 2
                if not e2 <= err:
                    err = e2
''').replace("if err < tol:","if err < tol * tol:")
s=s.replace('''                h11 = abs(p0 * b0 + p1 * b2) ** 2
                h12 = abs(p0 * b1 + p1 * b3) ** 2
                h21 = abs(p2 * b0 + p3 * b2) ** 2
                h22 = abs(p2 * b1 + p3 * b3) ** 2
''','''                h11 = _sq(p0 * b0 + p1 * b2)
                h12 = _sq(p0 * b1 + p1 * b3)
                h21 = _sq(p2 * b0 + p3 * b2)
                h22 = _sq(p2 * b1 + p3 * b3)
''').replace('''@njit(cache=True)
def _directed(''','''@njit(cache=True)
def _sq(x):
    return x.real ** 2 + x.imag ** 2


@njit(cache=True, fastmath=FM)
def _directed(''')
open("pairwise.py","w").write(s)
E
cd $TMPDIR/w; . v/bin/activate; sed -i 's/for n,f in dict(anm.*$/for n,f in dict(anm=pw.anm,hsic=lambda z: pw._hsic_all(pw._rbf_centred(z[0,:200]),z[:,:200].copy()),spec=pw.spectral,all=pw.all_measures).items():\n    f(z)/' test_sp.py; OPENBLAS_NUM_THREADS=1 python test_sp.py 2>&1 | tail -11; OPENBLAS_NUM_THREADS=1 python t2.py
```

```
SGC    max rel diff 7.32e-15  nan 0 0 range 0.0695 0.652
DTF    max rel diff 3.83e-03  nan 0 0 range 0.0956 0.342
DCOH   max rel diff 4.41e-03  nan 0 0 range 0.121 0.654
PDCOH  max rel diff 3.83e-03  nan 0 0 range 0.0956 0.342
PSI    max rel diff 8.57e-15  nan 0 0 range 0.963 73
GD     max rel diff nan  nan 0 0 range 0 0
anm 0.947
hsic 0.015
spec 0.956
all 1.999
gd 0.005236387252807617
GD 1.0658141036401503e-14 [ 0.     1.998  4.021  5.999  7.879 10.   ]
DTF pair order as given 1.532107773982716e-14 reversed 0.018187200278058313
ANM 8.508113169602982e-05 4.11366439571204
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/karimi-rouzbahani-2025; python3 - <<'E'
s=open("pairwise.py").read()
a=s.index("    m = v.size\n    d = np.empty(m"); b=s.index("    K = np.empty((m, m))\n    for i in range(m):\n        K[i, i] = 1.0")
s=s[:a]+'''    m = v.size
    s = np.sort(v)
    half = m * (m - 1) // 4
    lo, hi = 0.0, s[-1] - s[0]
    for _ in range(30):                  # median of |v_i - v_j| over pairs, by bisection
        t = 0.5 * (lo + hi)
        c, j = 0, 0
        for i in range(m):
            while s[i] - s[j] > t:
                j += 1
            c += i - j
        if c > half:
            hi = t
        else:
            lo = t
    deg2 = 0.5 * (0.5 * (lo + hi)) ** 2
'''+s[b:]
open("pairwise.py","w").write(s)
E
cd $TMPDIR/w; . v/bin/activate; OPENBLAS_NUM_THREADS=1 python t2.py;  OPENBLAS_NUM_THREADS=1 python test_sp.py 2>&1 | tail -5; date -u
```

```
entries/karimi-rouzbahani-2025/pairwise.py:191: NumbaPerformanceWarning: '@' is faster on contiguous arrays, called on (Array(float64, 2, 'A', False, aligned=True), Array(float64, 2, 'A', False, aligned=True))
  S[a, b] = z[:, L - 1 - a:t - a] @ z[:, L - 1 - b:t - b].T
GD 1.0658141036401503e-14 [ 0.     1.998  4.021  5.999  7.879 10.   ]
DTF pair order as given 1.532107773982716e-14 reversed 0.018187200278058313
ANM 0.00010493055652444072 4.113556106400854
anm 0.554
hsic 0.007
spec 0.888
all 1.509
gd 0.005187273025512695
Fri Jan  1 10:06:23 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/karimi-rouzbahani-2025; python3 - <<'E'
s=open("seeg_flow.py").read()
s=s.replace("# ------------------------------------------------------------------------------------ statistics\n",'''SEED_STEPS = (0, 1000, 2000, 3000, 4000)


def make_jobs(small, recs, subs, atlas, claim="fig3a-sink-five-measures"):
    """One job per patient. The contact draws are one step shared by every claim, so they take the seed
    of the first claim that uses them; the sets s1000 to s4000 repeat them under the other seeds."""
    tables = {s: contact_table(small, recs, s, atlas) for s in subs}
    jobs = [dict(sub=s, contacts=tables[s], draws={}, recs=recs[recs["sub"] == s].to_dict("records"))
            for s in subs]
    for k in SEED_STEPS:
        rng = np.random.default_rng(seed(claim, k))
        for j in jobs:
            d = j["contacts"]
            sets = [draw_contacts(d, rng) for _ in range(N_DRAWS)]
            j["random"] = bool(0 < N_CONTACTS - d.soz.sum() < d["pool"].sum())
            if k == 0 or j["random"]:
                j["draws"]["main" if k == 0 else f"s{k}"] = sets
    rng = np.random.default_rng(seed(claim, 1))
    for j in jobs:
        if j["contacts"].soz.sum() >= N_CONTACTS:
            j["draws"]["cap"] = [draw_contacts(j["contacts"], rng, cap=True) for _ in range(N_DRAWS)]
    return jobs


def analyse_all(jobs, workers=4):
    """analyse_patient over processes with one linear-algebra thread each, largest patients first."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    cost = lambda j: len(j["recs"]) * (j["contacts"].soz.sum() + j["contacts"]["pool"].sum()) ** 2
    order = sorted(jobs, key=cost, reverse=True)
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as ex:
        out = {o["sub"]: o for o in ex.map(analyse_patient, order)}
    return {j["sub"]: out[j["sub"]] for j in jobs}


# ------------------------------------------------------------------------------------ statistics
''')
open("seeg_flow.py","w").write(s)
E
cat > $TMPDIR/w/full.py <<'E'
import sys,os,time,pickle
for v in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","NUMBA_NUM_THREADS"): os.environ[v]="1"
sys.path.insert(0,"entries/karimi-rouzbahani-2025")
import numpy as np, seeg_flow as sf
if __name__=="__main__":
    t=time.time(); files=sf.snapshot_files(); small=sf.read_small(files); recs=sf.recordings(files,small); at=sf.load_atlas()
    c=recs.groupby("sub").period.nunique(); subs=list(c.index[c==2]); print(len(subs),"patients with both")
    jobs=sf.make_jobs(small,recs,subs,at); print("meta",time.time()-t,flush=True)
    res=sf.analyse_all(jobs); print("all",time.time()-t)
    pickle.dump((recs,jobs,res),open(os.environ["TMPDIR"]+"/w/full.pkl","wb"),protocol=5)
E
cd $TMPDIR/w; . v/bin/activate; python full.py; free -g | head -2; ls -la full.pkl; date -u
```

**Agent calls Write**

```json
{
 "file_path": "entries/karimi-rouzbahani-2025/forest.py",
 "content": "\"\"\"A random forest like MATLAB's TreeBagger, compiled, with the paper's cross-validation around it.\n\nFrom the paper (Methods, Multivariate Pattern Classification) and its code\n(Pap_Classification_of_channels_usampling_pooled_trials_epchs.m): 50 trees, k-fold cross-validation with\nclass-stratified folds, the smaller class repeated to equal size in the training folds only, training and\ntest folds z-scored apart, AUC averaged over folds, and the contribution of a feature taken as\nOOBPermutedPredictorDeltaError averaged over folds. From TreeBagger's documented defaults for\nclassification: bootstrap of the full training size, sqrt(p) features tried per split (9 of 78), Gini\nimpurity, leaves of one observation. Features that are undefined (nan) are set to the fold mean.\n\"\"\"\nimport numpy as np\nfrom numba import njit, prange\n\nN_TREES = 50\n\n\n@njit(cache=True)\ndef _tree(X, y, w, order, mtry, feat, thr, left, right, prob):\n    \"\"\"Grow one tree on rows with weight w > 0; order[j] sorts column j. Returns the node count.\"\"\"\n    n, p = X.shape\n    idx = np.nonzero(w > 0)[0]\n    node_of = np.full(n, -1)\n    node_of[idx] = 0\n    start, stop = np.zeros(2 * n + 1, np.int64), np.zeros(2 * n + 1, np.int64)\n    stop[0] = idx.size\n    cols = np.arange(p)\n    count, cur = 1, 0\n    while cur < count:\n        a, b = start[cur], stop[cur]\n        W = W1 = 0.0\n        for k in range(a, b):\n            W += w[idx[k]]\n            W1 += w[idx[k]] * y[idx[k]]\n        prob[cur] = W1 / W\n        feat[cur] = -1\n        if W1 > 0 and W1 < W:\n            best, bf, bt = W1 * W1 / W + (W - W1) ** 2 / W + 1e-12, -1, 0.0\n            m = b - a\n            for t in range(mtry):\n                r = t + int(np.random.random() * (p - t))\n                cols[t], cols[r] = cols[r], cols[t]\n                j = cols[t]\n                if m * 8 < n:\n                    sub = idx[a:b]\n                    seq = sub[np.argsort(X[sub, j])]\n                else:\n                    seq = order[j]\n                L = L1 = 0.0\n                prev = np.nan\n                for i in seq:\n                    if node_of[i] != cur:\n                        continue\n                    v = X[i, j]\n                    if L > 0 and v > prev:\n                        R, R1 = W - L, W1 - L1\n                        s = (L1 * L1 + (L - L1) ** 2) / L + (R1 * R1 + (R - R1) ** 2) / R\n                        if s > best:\n                            best, bf, bt = s, j, 0.5 * (v + prev)\n                            if bt >= v:\n                                bt = prev\n                    L += w[i]\n                    L1 += w[i] * y[i]\n                    prev = v\n            if bf >= 0:\n                lo, hi = a, b - 1\n                while lo <= hi:\n                    if X[idx[lo], bf] <= bt:\n                        lo += 1\n                    else:\n                        idx[lo], idx[hi] = idx[hi], idx[lo]\n                        hi -= 1\n                feat[cur], thr[cur], left[cur], right[cur] = bf, bt, count, count + 1\n                start[count], stop[count] = a, lo\n                start[count + 1], stop[count + 1] = lo, b\n                for k in range(a, lo):\n                    node_of[idx[k]] = count\n                for k in range(lo, b):\n                    node_of[idx[k]] = count + 1\n                count += 2\n        cur += 1\n    return count\n\n\n@njit(cache=True)\ndef _walk(X, i, feat, thr, left, right, swap=-1, val=0.0):\n    k = 0\n    while feat[k] >= 0:\n        v = val if feat[k] == swap else X[i, feat[k]]\n        k = left[k] if v <= thr[k] else right[k]\n    return k\n\n\n@njit(cache=True)\ndef _forest(X, y, mult, Xt, mtry, importance):\n    \"\"\"mult[i]: copies of row i after up-sampling. Returns test scores and feature contributions.\"\"\"\n    n, p = X.shape\n    up = np.repeat(np.arange(n), mult)\n    N = up.size\n    order = np.empty((p, n), np.int64)\n    for j in range(p):\n        order[j] = np.argsort(X[:, j])\n    feat, left, right = np.empty(2 * n + 1, np.int64), np.empty(2 * n + 1, np.int64), np.empty(2 * n + 1, np.int64)\n    thr, prob = np.empty(2 * n + 1), np.empty(2 * n + 1)\n    score = np.zeros(Xt.shape[0])\n    d1, d2 = np.zeros(p), np.zeros(p)\n    for _ in range(N_TREES):\n        w = np.zeros(n)\n        inbag = np.zeros(N, np.bool_)\n        for _k in range(N):\n            r = int(np.random.random() * N)\n            inbag[r] = True\n            w[up[r]] += 1\n        m = _tree(X, y, w, order, mtry, feat, thr, left, right, prob)\n        for i in range(Xt.shape[0]):\n            score[i] += prob[_walk(Xt, i, feat, thr, left, right)] / N_TREES\n        if importance:\n            oob = up[~inbag]\n            if oob.size == 0:\n                continue\n            base = 0.0\n            for i in oob:\n                base += (prob[_walk(X, i, feat, thr, left, right)] > 0.5) != (y[i] > 0.5)\n            used = np.zeros(p, np.bool_)\n            for k in range(m):\n                if feat[k] >= 0:\n                    used[feat[k]] = True\n            for j in range(p):\n                if used[j]:\n                    q = oob[np.random.permutation(oob.size)]\n                    e = 0.0\n                    for k in range(oob.size):\n                        z = _walk(X, oob[k], feat, thr, left, right, j, X[q[k], j])\n                        e += (prob[z] > 0.5) != (y[oob[k]] > 0.5)\n                    d = (e - base) / oob.size\n                    d1[j] += d\n                    d2[j] += d * d\n    imp = np.zeros(p)\n    for j in range(p):\n        mean = d1[j] / N_TREES\n        var = (d2[j] - N_TREES * mean * mean) / (N_TREES - 1)\n        if var > 0:\n            imp[j] = mean / np.sqrt(var)\n    return score, imp\n\n\n@njit(cache=True)\ndef _auc(s, y):\n    \"\"\"Area under the ROC curve, ties counted half; nan without both classes.\"\"\"\n    num = n1 = n0 = 0.0\n    for i in range(y.size):\n        if y[i] > 0.5:\n            n1 += 1\n            for j in range(y.size):\n                if y[j] < 0.5:\n                    num += 1.0 if s[i] > s[j] else (0.5 if s[i] == s[j] else 0.0)\n        else:\n            n0 += 1\n    return num / (n1 * n0) if n1 * n0 > 0 else np.nan\n\n\n@njit(cache=True)\ndef _zscore(X):\n    Z = np.empty_like(X)\n    for j in range(X.shape[1]):\n        m = s = c = 0.0\n        for i in range(X.shape[0]):\n            if np.isfinite(X[i, j]):\n                m += X[i, j]\n                c += 1\n        m = m / c if c else 0.0\n        for i in range(X.shape[0]):\n            if np.isfinite(X[i, j]):\n                s += (X[i, j] - m) ** 2\n        s = np.sqrt(s / (c - 1)) if c > 1 else 0.0\n        for i in range(X.shape[0]):\n            Z[i, j] = (X[i, j] - m) / s if s > 0 and np.isfinite(X[i, j]) else 0.0\n    return Z\n\n\n@njit(cache=True)\ndef _cv(X, y, unit, k, importance):\n    \"\"\"One k-fold run. unit[i] >= 0 assigns rows with the same value to one fold (folds by contact).\"\"\"\n    n, p = X.shape\n    nu = unit.max() + 1\n    uy = np.zeros(nu)\n    for i in range(n):\n        uy[unit[i]] = y[i]\n    fold_u = np.empty(nu, np.int64)\n    c = int(np.random.random() * k)\n    for cls in (0.0, 1.0):                       # stratified: each class dealt out over the folds\n        u = np.nonzero(uy == cls)[0]\n        for i in np.random.permutation(u.size):\n            fold_u[u[i]] = c % k\n            c += 1\n    fold = fold_u[unit]\n    a1 = a2 = m = 0.0\n    imp, mi = np.zeros(p), 0\n    for f in range(k):\n        tr, te = np.nonzero(fold != f)[0], np.nonzero(fold == f)[0]\n        ytr = y[tr]\n        n1 = int(ytr.sum())\n        n0 = tr.size - n1\n        if n1 == 0 or n0 == 0 or te.size == 0:\n            continue\n        small = 1.0 if n1 < n0 else 0.0\n        big, sm = max(n0, n1), min(n0, n1)\n        mult = np.ones(tr.size, np.int64)        # repeat the smaller class in order, cut to size\n        if n0 != n1:\n            r = 0\n            for i in range(tr.size):\n                if ytr[i] == small:\n                    mult[i] = big // sm + (1 if r < big % sm else 0)\n                    r += 1\n        both = np.repeat(np.arange(tr.size), mult)\n        Xtr = X[tr]\n        M, S = np.zeros(p), np.zeros(p)\n        for j in range(p):                       # z-score with the up-sampled rows, as the code does\n            v = Xtr[both, j]\n            v = v[np.isfinite(v)]\n            if v.size > 1:\n                M[j], S[j] = v.mean(), v.std() * np.sqrt(v.size / (v.size - 1))\n        Z = np.zeros_like(Xtr)\n        for i in range(tr.size):\n            for j in range(p):\n                if S[j] > 0 and np.isfinite(Xtr[i, j]):\n                    Z[i, j] = (Xtr[i, j] - M[j]) / S[j]\n        s, im = _forest(Z, ytr, mult, _zscore(X[te]), int(np.ceil(np.sqrt(p))), importance)\n        imp += im\n        mi += 1\n        a = _auc(s, y[te])\n        if np.isfinite(a):\n            a1 += _auc((s > 0.5).astype(np.float64), y[te])\n            a2 += a\n            m += 1\n    if m == 0:\n        return np.nan, np.nan, imp * np.nan\n    return a1 / m, a2 / m, imp / mi\n\n\n@njit(cache=True, parallel=True)\ndef _many(Xs, ys, units, which, seeds, shuffle, k, importance):\n    R = seeds.size\n    out, imp = np.empty((R, 2)), np.empty((R, Xs.shape[2]))\n    for r in prange(R):\n        np.random.seed(seeds[r])\n        d = which[r]\n        y, u = ys[d].copy(), units[d]\n        if shuffle[r]:                           # shuffle labels over rows, or over whole contacts\n            nu = u.max() + 1\n            q = np.random.permutation(nu)\n            uy = np.zeros(nu)\n            for i in range(u.size):\n                uy[u[i]] = y[i]\n            for i in range(u.size):\n                y[i] = uy[q[u[i]]]\n        out[r, 0], out[r, 1], imp[r] = _cv(Xs[d], y, u, k, importance and not shuffle[r])\n    return out, imp\n\n\ndef classify(Xs, ys, rng, repeats=1, shuffles=1, k=10, units=None, importance=False):\n    \"\"\"Cross-validate every data set of Xs (draws, rows, features).\n\n    Returns the AUC from predicted classes and from class scores for true labels (draws, repeats, 2) and\n    shuffled labels (draws, shuffles, 2), and the contributions (draws, features) averaged over repeats.\n    \"\"\"\n    Xs, ys = np.ascontiguousarray(Xs, np.float64), np.ascontiguousarray(ys, np.float64)\n    D, n, _ = Xs.shape\n    units = np.tile(np.arange(n), (D, 1)) if units is None else np.ascontiguousarray(units, np.int64)\n    which = np.repeat(np.arange(D), repeats + shuffles)\n    shuf = np.tile(np.r_[np.zeros(repeats, bool), np.ones(shuffles, bool)], D)\n    a, im = _many(Xs, ys, units, which, rng.integers(0, 2 ** 31, which.size), shuf, k, importance)\n    a = a.reshape(D, repeats + shuffles, 2)\n    im = im.reshape(D, repeats + shuffles, -1)[:, :repeats]\n    return a[:, :repeats], a[:, repeats:], im.mean(1)\n"
}
```

```
55 patients with both
meta 8.1408212184906
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 255, in _process_worker
    r = call_item.fn(*call_item.args, **call_item.kwargs)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 204, in _process_chunk
    return [fn(*args) for args in chunk]
            ~~^^^^^^^
  File "entries/karimi-rouzbahani-2025/seeg_flow.py", line 375, in analyse_patient
    M, gd, nconv = pw.all_measures(np.where(good[:, None], x[e], np.random.default_rng(0).normal(
                   ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        size=x[e].shape)) if not good.all() else x[e])
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/karimi-rouzbahani-2025/pairwise.py", line 520, in all_measures
    sp, M["PSI"], gd, nconv = spectral(z)
                              ~~~~~~~~^^^
  File "entries/karimi-rouzbahani-2025/pairwise.py", line 483, in spectral
    D, nconv = _directed(P, X, REV, TW)
[... 32 more lines not kept]
```

```
File created successfully at: entries/karimi-rouzbahani-2025/forest.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/karimi-rouzbahani-2025; python3 - <<'E'
s=open("pairwise.py").read()
s=s.replace("@njit(cache=True, fastmath=FM)\ndef _wilson","@njit(cache=True, fastmath=FM, error_model=\"numpy\")\ndef _wilson").replace("@njit(cache=True, fastmath=FM)\ndef _directed","@njit(cache=True, fastmath=FM, error_model=\"numpy\")\ndef _directed")
s=s.replace('def _group_delay(','def _group_delay(').replace("@njit(cache=True)\ndef _cds","@njit(cache=True, error_model=\"numpy\")\ndef _cds").replace("@njit(cache=True)\ndef _last_pivot","@njit(cache=True, error_model=\"numpy\")\ndef _last_pivot")
open("pairwise.py","w").write(s)
s=open("seeg_flow.py").read()
for f in ("_floyd","_betweenness","_mfpt","_node"):
    s=s.replace(f"@njit(cache=True)\ndef {f}(",f"@njit(cache=True, error_model=\"numpy\")\ndef {f}(")
s=s.replace("                off = ~np.eye(len(union), dtype=bool)\n","                off = ~np.eye(len(union), dtype=bool)\n                c[\"twins\"] = max(c[\"twins\"], int((np.abs(np.corrcoef(x[e][good])) > 1 - 1e-6).sum() - good.sum()) // 2)\n").replace("conv=0, pairs=0, neg_di=0,","conv=0, pairs=0, neg_di=0, twins=0,")
open("seeg_flow.py","w").write(s)
E
cat > $TMPDIR/w/full.py <<'E'
import sys,os,time,pickle
for v in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","NUMBA_NUM_THREADS"): os.environ[v]="1"
sys.path.insert(0,"entries/karimi-rouzbahani-2025")
import numpy as np, seeg_flow as sf
W=os.environ["TMPDIR"]+"/w/"
def one(j):
    t=time.time(); f=W+"out/"+j["sub"]+".pkl"
    if os.path.exists(f): return j["sub"],0,""
    try: o=sf.analyse_patient(j)
    except Exception as e:
        import traceback; return j["sub"],time.time()-t,traceback.format_exc()[-600:]
    pickle.dump(o,open(f,"wb"),protocol=5); return j["sub"],time.time()-t,""
if __name__=="__main__":
    import multiprocessing as mp; os.makedirs(W+"out",exist_ok=True)
    t=time.time(); files=sf.snapshot_files(); small=sf.read_small(files); recs=sf.recordings(files,small); at=sf.load_atlas()
    c=recs.groupby("sub").period.nunique(); subs=list(c.index[c==2])
    jobs=sf.make_jobs(small,recs,subs,at); pickle.dump((recs,jobs),open(W+"jobs.pkl","wb"))
    only=sys.argv[1].split(",") if len(sys.argv)>1 else None
    J=sorted([j for j in jobs if not only or j["sub"] in only],key=lambda j:-len(j["recs"])*(j["contacts"].soz.sum()+j["contacts"]["pool"].sum())**2)
    with mp.get_context("spawn").Pool(4) as p:
        for s,dt,e in p.imap_unordered(one,J): print(s,round(dt),e,flush=True)
    print("all",time.time()-t)
E
cd $TMPDIR/w; . v/bin/activate; python full.py > full.log 2>&1 & 
cat > $TMPDIR/w/rft.py <<'E'
import sys,os,time; os.environ["NUMBA_NUM_THREADS"]="1"
sys.path.insert(0,"entries/karimi-rouzbahani-2025")
import numpy as np, forest as f
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import roc_auc_score
rng=np.random.default_rng(0); n=120;p=78
def mk(eff,n): y=(np.arange(n)<n//4).astype(float); X=rng.normal(size=(n,p)); X[:,:3]+=eff*y[:,None]; return X,y
t=time.time(); X,y=mk(1,40); f.classify(X[None],y[None],rng,1,1,importance=True); print("compile",time.time()-t)
for eff in (0,.5,1,2):
    A=[];B=[]
    for r in range(6):
        X,y=mk(eff,n); a,s,im=f.classify(X[None],y[None],rng,2,2,importance=True); A.append([a[0,:,0].mean(),a[0,:,1].mean(),s[0,:,1].mean(),im[0,:3].mean(),im[0,3:].mean()])
        q=[]
        for tr,te in StratifiedKFold(10,shuffle=True,random_state=r).split(X,y):
            yi=y[tr]; ix=np.r_[np.nonzero(yi==0)[0],np.resize(np.nonzero(yi==1)[0],(yi==0).sum())]; q.append(roc_auc_score(y[te],RandomForestClassifier(50,max_features=9,random_state=r).fit(X[tr][ix],yi[ix]).predict_proba(X[te])[:,1]))
        B.append(np.mean(q))
    print(eff,np.mean(A,0).round(3),"sklearn",np.mean(B).round(3))
for n in (30,180,450):
    X,y=mk(.7,n); t=time.time(); f.classify(X[None],y[None],rng,2,0); a=time.time()-t; t=time.time(); f.classify(X[None],y[None],rng,2,0,importance=True); print(n,"per 10-fold run",a/2,(time.time()-t)/2)
E
python $TMPDIR/w/rft.py; wait; cat $TMPDIR/w/full.log | tail -70; date -u
```

```
compile 28.9035542011261
0 [0.479 0.431 0.48  0.313 0.301] sklearn 0.481
0.5 [0.54  0.569 0.5   0.398 0.296] sklearn 0.576
1 [0.642 0.735 0.501 0.641 0.276] sklearn 0.754
2 [0.912 0.96  0.52  0.814 0.222] sklearn 0.969
30 per 10-fold run 0.0073108673095703125 0.007553815841674805
180 per 10-fold run 0.1660463809967041 0.24087536334991455
450 per 10-fold run 0.5416338443756104 0.6391286849975586
HUP097 139 
HUP082 101 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        size=x[e].shape)) if not good.all() else x[e])
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/karimi-rouzbahani-2025/pairwise.py", line 520, in all_measures
    sp, M["PSI"], gd, nconv = spectral(z)
                              ~~~~~~~~^^^
  File "entries/karimi-rouzbahani-2025/pairwise.py", line 483, in spectral
    D, nconv = _directed(P, X, REV, TW)
               ~~~~~~~~~^^^^^^^^^^^^^^^
ZeroDivisionError: division by zero

[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/dbg2.py <<'E'
import sys,os,pickle,time
for v in ("OPENBLAS_NUM_THREADS","NUMBA_NUM_THREADS"): os.environ[v]="1"
sys.path.insert(0,"entries/karimi-rouzbahani-2025")
import numpy as np, seeg_flow as sf, pairwise as pw
W=os.environ["TMPDIR"]+"/w/"; recs,jobs=pickle.load(open(W+"jobs.pkl","rb"))
for s in ("HUP162","HUP082"):
    j=[j for j in jobs if j["sub"]==s][0]; d=j["contacts"]; un=np.unique(np.concatenate([p for q in j["draws"].values() for p in q])); ch=d["index"].to_numpy()[un]
    from concurrent.futures import ThreadPoolExecutor
    def f(r): h=sf.edf_header(r["url"]); return r,sf.load_epochs(r,h)[:,ch]
    for r,X in ThreadPoolExecutor(7).map(f,j["recs"]):
        for e in range(3):
            sd=X[e].std(1); 
            if (sd<1e-3).any(): print(r["name"][-45:],e,"low sd",[(d.name.iloc[un[i]],float(sd[i]),bool(d.soz.iloc[un[i]])) for i in np.nonzero(sd<1e-3)[0]][:6],(sd<1e-3).sum(),len(un))
X=np.random.default_rng(0).normal(size=(66,600)).cumsum(1)[:,-512:]; M,gd,_=pw.all_measures(X); M=pw.to_weights(M); sel=np.arange(30)
sf.node_metrics(M,gd,66,sel); t=time.time(); [sf.node_metrics(M,gd,66,sel) for _ in range(10)]; print("node_metrics ms",100*(time.time()-t))
w=M["ANM"][:30,:30].copy()
for n,g in dict(floyd=lambda:sf._floyd(w),btw=lambda:sf._betweenness(w),mfpt=lambda:sf._mfpt(w),node=lambda:sf._node(w,False),gd=lambda:pw.group_delay(gd,66,sel)).items():
    g(); t=time.time(); [g() for _ in range(30)]; print(n,(time.time()-t)/30*1e3,"ms")
E
cd $TMPDIR/w; . v/bin/activate; python dbg2.py
```

```
node_metrics ms 10.382747650146484
floyd 0.0162045160929362 ms
btw 0.054939587910970054 ms
mfpt 0.02075831095377604 ms
node 0.36570231119791663 ms
gd 4.867124557495117 ms
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/karimi-rouzbahani-2025; python3 - <<'E'
s=open("pairwise.py").read()
a=s.index("    psi = np.empty((n, 4), np.complex128)\n"); b=s.index("@njit(cache=True)\ndef _sq(")
s=s[:a]+'''    nh = n // 2 + 1                       # the spectra of real signals: f and -f are conjugates
    psi = np.empty((nh, 4), np.complex128)
    a, d, b = s11.mean(), s22.mean(), s12.real.mean()
    l11 = np.sqrt(a)
    l21 = b / l11
    l22 = np.sqrt(d - l21 * l21)
    for f in range(nh):
        psi[f, 0], psi[f, 1], psi[f, 2], psi[f, 3] = l11, l21, 0.0, l22
    u = np.empty(n, np.complex128)
    v = np.empty(n, np.complex128)
    half = (n + 1) // 2
    c21 = np.empty(half)
    conv = False
    for it in range(maxit):
        for f in range(nh):
            p0, p1, p2, p3 = psi[f, 0], psi[f, 1], psi[f, 2], psi[f, 3]
            det = p0 * p3 - p1 * p2
            det = np.conj(det) * (1.0 / (det.real ** 2 + det.imag ** 2))
            i0, i1, i2, i3 = p3 * det, -p1 * det, -p2 * det, p0 * det
            sa, sd, sb = s11[f], s22[f], s12[f]
            t0 = i0 * sa + i1 * np.conj(sb)
            t1 = i0 * sb + i1 * sd
            t2 = i2 * sa + i3 * np.conj(sb)
            t3 = i2 * sb + i3 * sd
            g11 = (t0 * np.conj(i0) + t1 * np.conj(i1)).real + 1.0
            g22 = (t2 * np.conj(i2) + t3 * np.conj(i3)).real + 1.0
            u[f] = complex(g11, g22)
            v[f] = t0 * np.conj(i2) + t1 * np.conj(i3)
        for f in range(1, n - nh + 1):
            u[n - f] = u[f]
            v[n - f] = np.conj(v[f])
        _fft(u, rev, tw, True)           # lag coefficients: u = c11 + i c22, v = c12 (real)
        _fft(v, rev, tw, True)
        for k in range(half):
            c21[k] = v[(n - k) % n].real
        u[0] = complex(u[0].real * 0.5, u[0].imag * 0.5)
        v[0] = complex(v[0].real * 0.5, 0.0)
        for k in range(1, half):
            v[k] = complex(v[k].real, c21[k])
        u[half:] = 0
        v[half:] = 0
        _fft(u, rev, tw, False)
        _fft(v, rev, tw, False)
        err = 0.0
        for f in range(nh):
            m = (n - f) % n
            um, vm = np.conj(u[m]), np.conj(v[m])
            a11 = 0.5 * (u[f] + um)
            a22 = -0.5j * (u[f] - um)
            a12 = 0.5 * (v[f] + vm)
            a21 = -0.5j * (v[f] - vm)
            p0, p1, p2, p3 = psi[f, 0], psi[f, 1], psi[f, 2], psi[f, 3]
            q0 = p0 * a11 + p1 * a21
            q1 = p0 * a12 + p1 * a22
            q2 = p2 * a11 + p3 * a21
            q3 = p2 * a12 + p3 * a22
            for d in (q0 - p0, q1 - p1, q2 - p2, q3 - p3):
                e2 = d.real ** 2 + d.imag ** 2
                if not e2 <= err:
                    err = e2
            psi[f, 0], psi[f, 1], psi[f, 2], psi[f, 3] = q0, q1, q2, q3
        if not np.isfinite(err):
            break
        if err < tol * tol:
            conv = True
            break
    z0 = np.zeros(4)
    for f in range(nh):
        for k in range(4):
            z0[k] += psi[f, k].real / n * (1.0 if f == 0 or 2 * f == n else 2.0)
    return psi, z0, conv


'''+s[b:]
s=s.replace("        for i in range(n):\n            x[i] /= n\n","        c = 1.0 / n\n        for i in range(n):\n            x[i] *= c\n")
open("pairwise.py","w").write(s)
E
cat > $TMPDIR/w/dbg3.py <<'E'
import sys,os,pickle,time
for v in ("OPENBLAS_NUM_THREADS","NUMBA_NUM_THREADS"): os.environ[v]="1"
sys.path.insert(0,"entries/karimi-rouzbahani-2025")
import numpy as np, seeg_flow as sf, pairwise as pw
W=os.environ["TMPDIR"]+"/w/"; recs,jobs=pickle.load(open(W+"jobs.pkl","rb"))
s=sys.argv[1]
j=[j for j in jobs if j["sub"]==s][0]; d=j["contacts"]; un=np.unique(np.concatenate([p for q in j["draws"].values() for p in q])); ch=d["index"].to_numpy()[un]
for r in j["recs"]:
    X=sf.load_epochs(r,sf.edf_header(r["url"]))[:,ch]
    for e in range(3):
        try: pw.spectral(pw.normalise(X[e]))
        except ZeroDivisionError:
            z=pw.normalise(X[e]); J=np.fft.fft(z[:,None]*pw.TAPERS[None]); P=(np.abs(J)**2).mean(1); print(r["name"][-45:],e,"sd",np.sort(X[e].std(1))[:4],"minP",np.sort(P.min(1))[:3],np.argsort(P.min(1))[:3]); 
            C=np.corrcoef(X[e])-np.eye(len(un)); print(" max corr",np.abs(C).max(),[(d.name.iloc[un[a]],d.name.iloc[un[b]]) for a,b in np.argwhere(np.abs(C)>1-1e-9) if a<b])
E
cd $TMPDIR/w; . v/bin/activate; (python dbg3.py HUP162)& (python dbg3.py HUP082)& OPENBLAS_NUM_THREADS=1 python test_sp.py 2>&1 | grep -v Warn | tail -11;  wait
```

```
SGC    max rel diff 6.81e-15  nan 0 0 range 0.0695 0.652
DTF    max rel diff 3.83e-03  nan 0 0 range 0.0956 0.342
DCOH   max rel diff 4.41e-03  nan 0 0 range 0.121 0.654
PDCOH  max rel diff 3.83e-03  nan 0 0 range 0.0956 0.342
PSI    max rel diff 8.57e-15  nan 0 0 range 0.963 73
GD     max rel diff nan  nan 0 0 range 0 0
anm 0.557
hsic 0.007
spec 0.72
all 1.323
gd 0.0051844120025634766
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python full.py HUP082,HUP162; ls out | wc -l; cat > diag.py <<'E'
import os,pickle,glob,numpy as np,collections,sys
sys.path.insert(0,"entries/karimi-rouzbahani-2025"); import seeg_flow as sf
W=os.environ["TMPDIR"]+"/w/"; tot=collections.Counter(); H=collections.defaultdict(list)
for f in sorted(glob.glob(W+"out/*.pkl")):
    o=pickle.load(open(f,"rb")); 
    for c in o["check"]:
        for k in("conv","pairs","neg_di","flat"): tot[k]+=c[k]
        if c["flat"] or c.get("twins",0) or not c["labels_match"] or c["neg_di"]: print(c["name"],{k:v for k,v in c.items() if k not in("hash","name")})
        for e,h in enumerate(c["hash"]): H[h].append((c["name"],e))
    F=o["F"]["main"]; n=np.isnan(F).mean((0,1,2,3)); 
    if (n>0).any(): print(o["sub"],"nan",{sf.MEASURES[m]:n[m].max().round(2) for m in range(16) if n[m].any()})
print(tot); print("dups",[v for v in H.values() if len(v)>1]); print(sorted((round(c["sd"]),c["name"]) for f in glob.glob(W+"out/*.pkl") for c in pickle.load(open(f,"rb"))["check"])[::30])
E
python diag.py
```

```
HUP162 36 
HUP082 66 
all 76.53107500076294
54
HUP064 nan {'GD': np.float64(0.02)}
HUP070 nan {'GD': np.float64(0.02)}
HUP074 nan {'GD': np.float64(0.2)}
HUP075 nan {'GD': np.float64(0.1)}
HUP082 nan {'GD': np.float64(0.02)}
HUP087 nan {'GD': np.float64(0.13)}
HUP088 nan {'GD': np.float64(0.25)}
HUP094 nan {'GD': np.float64(0.01)}
sub-HUP106_ses-presurgery_task-interictal_acq-ecog_run-01 {'labels_match': True, 'units': ['uV'], 'flat': 0, 'sd': 48.02275967212086, 'peak': 12471.637703686321, 'conv': 7883, 'pairs': 7884, 'neg_di': 6, 'twins': 0, 'n_header_s': 300}
HUP106 nan {'GD': np.float64(0.01)}
sub-HUP107_ses-presurgery_task-interictal_acq-ecog_run-02 {'labels_match': True, 'units': ['uV'], 'flat': 0, 'sd': 47.590324247812575, 'peak': 11506.852969194217, 'conv': 10962, 'pairs': 10965, 'neg_di': 12, 'twins': 0, 'n_header_s': 300}
HUP107 nan {'GD': np.float64(0.23)}
HUP111 nan {'GD': np.float64(0.03)}
HUP117 nan {'GD': np.float64(0.07)}
HUP126 nan {'GD': np.float64(0.04)}
sub-HUP133_ses-presurgery_task-ictal_acq-seeg_run-01 {'labels_match': True, 'units': ['uV'], 'flat': 0, 'sd': 145.9610837467706, 'peak': 1639.406323653888, 'conv': 570, 'pairs': 570, 'neg_di': 0, 'twins': 1, 'n_header_s': 257}
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/st.py <<'E'
import os,pickle,glob,numpy as np,sys
sys.path.insert(0,"entries/karimi-rouzbahani-2025"); import seeg_flow as sf, warnings; warnings.filterwarnings("ignore")
W=os.environ["TMPDIR"]+"/w/"; recs,jobs=pickle.load(open(W+"jobs.pkl","rb")); R={os.path.basename(f)[:-4]:pickle.load(open(f,"rb")) for f in sorted(glob.glob(W+"out/*.pkl"))}
print(len(R), set(j["sub"] for j in jobs)-set(R))
def val(period,s="main",cap=False,ep=slice(None)):
    V=[]
    for p,o in R.items():
        k=[i for i,(a,b) in enumerate(o["recs"]) if a==period and (p,a,b)!=("HUP111","ictal",4)]
        g=o["G"]["cap"] if cap and "cap" in o["G"] else o["G"].get(s,o["G"]["main"])
        V.append(np.nanmean(g[k][:,ep],(0,1,2)))
    return np.array(V)   # patient, group, measure, metric
if __name__=="__main__":
    I,C=val("interictal"),val("ictal"); m=sf.METRICS
    def row(V,k,test=sf.bf_ttest2):
        out=[]
        for j in range(16):
            b,d=test(V[:,0,j,m.index(k)],V[:,1,j,m.index(k)]); out.append(f"{sf.MEASURES[j]}:{b:.2g}{'+' if d>0 else '-'}")
        return " ".join(out)
    for nm,V in(("INTER",I),("ICTAL",C)):
        for k in m: print(nm,k.ljust(10),row(V,k))
    print("paired"); print(row(I,"in",sf.bf_ttest)); print(row(C,"out",sf.bf_ttest))
    print("epochs"); 
    for e in range(3): print(row(val("interictal",ep=slice(e,e+1)),"in")); print(row(val("ictal",ep=slice(e,e+1)),"out"))
    print("cap",row(val("interictal",cap=True),"in"))
E
cd $TMPDIR/w; . v/bin/activate; python st.py; python - <<'E'
import os,sys,pickle; sys.path.insert(0,"entries/karimi-rouzbahani-2025")
import numpy as np, seeg_flow as sf
W=os.environ["TMPDIR"]+"/w/"; recs,jobs=pickle.load(open(W+"jobs.pkl","rb"))
q=recs[(recs["sub"]=="HUP111")&(recs.period=="ictal")]; print(q[["run","duration","onset","offset","size","id"]].to_string())
X={}
for r in q.to_dict("records"):
    h=sf.edf_header(r["url"]); X[r["run"]]=sf.read_edf(r["url"],h,118,126); 
for a,b in((2,4),(2,5),(4,5),(1,3)): print(a,b,"max diff",np.abs(X[a]-X[b]).max(),"median r",np.median([np.corrcoef(x,y)[0,1] for x,y in zip(X[a],X[b])]))
E
```

```
54 {'HUP114'}
INTER in         ANM:1.1e+02+ IGCI:0.29- CDS:68- RECI:0.47+ CCE:1.9+ DI:1.8e+06+ GD:0.48- PSI:1.6+ DTF:1.8- DCOH:0.32- PDCOH:1.8- SGC:5.3e+02+ LMFIT:2.8e+03+ CDS_raw:1.8e+02+ CCE5:0.24- DI5:3.8e+06+
INTER out        ANM:3.2e+02+ IGCI:0.29- CDS:3.9- RECI:3.7e+03+ CCE:6.9e+02+ DI:69+ GD:0.48- PSI:1.6+ DTF:1.2e+05+ DCOH:4.3e+04+ PDCOH:1.2e+05+ SGC:0.21+ LMFIT:3.9e+04+ CDS_raw:7.1+ CCE5:3.2e+03+ DI5:70+
INTER fpt_from   ANM:1.5e+03+ IGCI:0.24- CDS:75- RECI:0.49+ CCE:1.8+ DI:1.3e+06+ GD:0.32- PSI:10+ DTF:2.6- DCOH:0.44- PDCOH:2.6- SGC:3.8e+02+ LMFIT:1.2e+04+ CDS_raw:3.6e+02+ CCE5:0.28- DI5:4.4e+05+
INTER fpt_to     ANM:8.4e+02- IGCI:0.21+ CDS:76+ RECI:0.41- CCE:1.8- DI:1.2e+06- GD:0.33+ PSI:3.9- DTF:2.2+ DCOH:0.41+ PDCOH:2.2+ SGC:2.6e+02- LMFIT:4.9e+03- CDS_raw:3.1e+02- CCE5:0.26+ DI5:4.5e+05-
INTER fpt_from_t ANM:1.5e+03+ IGCI:0.24- CDS:75- RECI:0.49+ CCE:1.8+ DI:1.3e+06+ GD:0.32- PSI:10+ DTF:6.1e+03+ DCOH:3.9e+03+ PDCOH:6.1e+03+ SGC:0.24+ LMFIT:1.2e+04+ CDS_raw:3.6e+02+ CCE5:0.28- DI5:4.4e+05+
INTER fpt_to_t   ANM:8.4e+02- IGCI:0.21+ CDS:76+ RECI:0.41- CCE:1.8- DI:1.2e+06- GD:0.33+ PSI:3.9- DTF:4.4e+03- DCOH:2.7e+04- PDCOH:4.4e+03- SGC:0.22- LMFIT:4.9e+03- CDS_raw:3.1e+02- CCE5:0.26+ DI5:4.5e+05-
INTER cc         ANM:4e+03+ IGCI:0.25- CDS:1.3e+02- RECI:1.8+ CCE:3.6+ DI:3e+04+ GD:1.8- PSI:0.81+ DTF:83+ DCOH:2.4e+04+ PDCOH:83+ SGC:2.4+ LMFIT:2.1e+03+ CDS_raw:1.8e+02+ CCE5:0.21- DI5:6.6e+04+
INTER ecc        ANM:78- IGCI:0.88- CDS:1.2e+02+ RECI:0.3- CCE:0.23- DI:0.23+ GD:1.1+ PSI:24- DTF:5.6e+02- DCOH:1.3e+02- PDCOH:5.6e+02- SGC:0.27+ LMFIT:0.21+ CDS_raw:0.22- CCE5:0.37- DI5:0.25+
INTER ecc_t      ANM:78- IGCI:0.88- CDS:1.2e+02+ RECI:0.3- CCE:0.23- DI:0.23+ GD:1.1+ PSI:24- DTF:4.7+ DCOH:1.1+ PDCOH:4.7+ SGC:9.7- LMFIT:0.21+ CDS_raw:0.22- CCE5:0.37- DI5:0.25+
INTER ecc_raw    ANM:1.9e+02+ IGCI:0.94+ CDS:0.22- RECI:15+ CCE:0.33+ DI:2.6e+03+ GD:3.5- PSI:0.21- DTF:1.4e+05+ DCOH:2.9e+03+ PDCOH:1.4e+05+ SGC:1.3+ LMFIT:4.3e+02+ CDS_raw:1.2e+02+ CCE5:0.32+ DI5:2.6e+0
[... 38 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** role of a reproduction attempt in the reproduction registry (repo at ` branch `attempt/karimi-rouzbahani-2025`). Follow `docs/protocol.md` (version **`pilot-21`**) exactly, Author steps 1 to 5, then step 6 `python tools/entry.py handover entries/karimi-rouzbahani-2025`. Target: paper doi:10.1162/netn_a_00454 on OPENNEURO:ds004100 snapshot **1.1.3** (DOI 10.18112/openneuro.ds004100.v1.1.3). The user's full prompt is reproduced in section 6.

Deliverables:
- `entries/karimi-rouzbahani-2025/`: `entry.yaml`, `requirements.in`, lock file (made by the `lock` command), helper modules, notebook(s) committed without outputs, `README.md`
- `attempts/karimi-rouzbahani-2025-01.yaml`
- maybe `questions/karimi-rouzbahani-2025.yaml` (only if the claims file misreads the paper)
- executed copy in `executed/karimi-rouzbahani-2025/` and handover
- final report message

## 2. Key Technical Concepts
- PySpi's 13 directed measures reimplemented in numba/numpy; BCT node metrics; JZS Bayes-factor t tests; Rouder ANOVA BF; TreeBagger-like random forest with OOB permuted importance; Wilson spectral factorisation; Harvard-Oxford subcortical atlas grey-matter labels; EDF range streaming.
- Protocol essentials to respect:
  - Seeds `zlib.crc32(b"karimi-rouzbahani-2025/<claim id>")`; random results also under +1000, +2000, +3000, +4000, range given in notes, `seed_sensitive: true` if outcomes differ.
  - Every open reading run; `assumed: true` plus a deviation when an outcome rests on an assumption; `methods_unavailable` findings (about the paper) for questions to the authors.
  - Notebook parts: header (paper, dataset/version and why, text the claims file was written from, claims table, ids of files read); data check cell tagged `sanity`; one section per claim with cells tagged `claim:<id>`, printed numbers, plot, breakdown, and a conclusion beginning "**Result: ...**" (every sentence backed by a printed number); `finding-<short-name>` tagged cells for data problems (plot for critical/major); summary with outcome table.
  - If any outcome is not_reproduced or partially_reproduced, README and summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
  - No embedded data, no local file reads, no disk downloads; notebook under 60 min (aim under 10), memory under 12 GB; openneuro relation `openneuro:ds004100/1.1.3`.
  - If OPENBLAS_CORETYPE is set to Haswell, also set OPENBLAS_L2_SIZE="2048" (not currently set).
  - `data: with_labels` for all claims: the atlas is listed under `inputs`.
  - Finding severities critical/major/minor; critical/major need `notebook` + `output` tag.
  - Outcomes record: claim, outcome, notebook, output, notes, measured, deviations, assumed, seed_sensitive, blocked_by.
- Attempt-record format (from `attempts/fouke-2025-01.yaml`): `schema_version: 3`, `id`, `datasets` (archive, id, version, doi, relation: primary), `paper: doi:...`, `date`, `entry`, `provenance` (kind, accountable.name, agent.harness/model/protocol, runner.platform/url), `inputs` (what, source), `outcomes`, `findings` (kind, statement, about, severity, notebook, output, versions...). No `verifications` (not verified by me).
- `entry.yaml` format: `schema_version: 1, name, type: reproduction, title, description, license: Apache-2.0, notebooks: [{path, title, runtime_minutes}], helpers: [...], related: [{id: openneuro:ds004100/1.1.3, relation: uses_data}, {id: doi:10.1162/netn_a_00454, relation: reproduces}]`.

## 3. Files and Code Sections
**Created by me (entry directory `entries/karimi-rouzbahani-2025/`)**
- `pairwise.py`: the 13 measures. API: `MEASURES` order ANM, IGCI, CDS, RECI, CCE, DI, GD, PSI, DTF, DCOH, PDCOH, SGC, LMFIT; `VARIANTS = ["CDS_raw","CCE5","DI5"]`; `SPECTRAL_T = [DTF,DCOH,PDCOH,SGC]`; `all_measures(x)` -> (M dict [i,j]= i to j, gd ingredients, n converged); `to_weights(M)` (code's |.| and 1/|.| conversion, undefined to 0); `group_delay(gd, n_all, sel)` (BH threshold over the selected pairs); `normalise`, `spectral`, `anm`, `_cds`, `reci`, `lmfit`, `igci`, `cce_di`. Its docstring says comparisons are in "`tests` in the notebook" so the notebook should include such a check, or the docstring be changed. A NumbaPerformanceWarning about '@' on non-contiguous arrays in `_lagcov` is still emitted (silence or make contiguous).
- `seeg_flow.py`: `snapshot_files`, `read_small`, `recordings` (df with sub, period, run, fs, onset, offset, url, id...), `edf_header`, `read_edf`, `load_epochs`, `load_atlas`, `contact_table`, `draw_contacts`, `node_metrics`, `rescale`, `make_jobs(small, recs, subs, atlas)`, `analyse_patient(job)`, `analyse_all(jobs, workers=4)` (spawn pool), `bf_ttest2(x,y)->(BF,diff)`, `bf_ttest` (paired), `bf_anova(y, factors, rng, n)`, `drop_outliers`, `seed(claim,k)`, `SEED_STEPS`. `METRICS = ["in","out","fpt_from","fpt_to","fpt_from_t","fpt_to_t","cc","ecc","ecc_t","ecc_raw","ecc_raw_t","btw","btw_raw"]` ("_t" = on the transpose: O1 reading b; `_raw` = O2 reading b; for O1b in/out are swapped for the 4 spectral measures). Docstring says filter design "MATLAB bandstop's defaults as understood here".
  Output per patient: `o["recs"]` [(period, run)], `o["F"]["main"|"cap"]` (nrec, 3 epochs, 10 draws, contacts, 16 measures, 13 metrics; absolute, not rescaled), `o["G"][set]` (nrec, 3, ndraw, 2 [SOZ, non], 16, 13; rescaled group means), sets `main`, `s1000`..`s4000` (only when draws are random), `cap` (HUP179, O4b), `o["soz"]`, `o["pos"]`, `o["check"]` (name, labels_match, units, flat, sd, peak, conv, pairs, neg_di, twins, n_header_s, hash per epoch).
  Contact draws are one shared step seeded from claim `fig3a-sink-five-measures` (state this as a choice).
- `forest.py`: numba random forest; `classify(Xs (draws,n,p), ys (draws,n), rng, repeats, shuffles, k=10, units=None (folds/shuffle by contact), importance=False)` -> true AUCs (draws, repeats, [class, score]), shuffled AUCs, importances (draws, features). Not yet run on real data.

**Dev files** in `$TMPDIR/w` (= /tmp/claude-1001/w): venv `v`; `files.json`, `small.pkl`, `jobs.pkl` (recs, jobs), `out/<SUB>.pkl` per-patient results; `full.py` (re-runs missing patients, accepts comma list), `diag.py`, `test_pw.py`, `test_sp.py`, `t2.py`, `rft.py`, `atl.py`; clones of Intracranial_epilepsy_connectivity, pyspi, BCT, bayesFactor, mni2atlas; `pk/` (cdt 0.5.23 source, spectral_connectivity 1.1.2).

**Read, not changed:** docs/protocol.md, docs/archives.md, docs/archives/openneuro.md, README.md, docs/design.md, claims/karimi-rouzbahani-2025.yaml, paper text and supplement, fouke-2025 entry/attempt. Must not read docs/pilot-notes.md or other attempts. I changed nothing I did not create.

**Claims (31, all `with_labels`)**: fig3a-sink-five-measures, fig3a-cds-opposite, fig3a-seven-insufficient, fig3b-source-anm-sgc, fig3b-eleven-insufficient, fig3-anm-supports-both, figs1-engel-groups-similar, figs2-in-strength-stable, figs2-out-strength-stable, figs3-interictal-out-strength, figs3-ictal-in-strength, fig4a-cross-patient-correlation, fig4b-within-patient-correlation, fig4b-negative-frequency-domain, fig5a-first-passage-time, fig5a-eccentricity, fig5a-clustering-coefficient, fig5a-betweenness, fig5b-eccentricity, fig5b-betweenness, fig5b-passage-clustering-inconsistent, fig6a-interictal-above-chance, fig6a-ictal-above-chance, fig6a-patient-range, fig6a-interictal-as-good-as-ictal, figs4-no-demographic-effects, figs5-epochs-above-chance, figs5-interictal-epochs-equal, figs5-ictal-early-higher, fig6-separate-windows-better, fig6b-eccentricity-highest, fig6b-betweenness-lowest, fig6b-measures-di-anm, fig6c-metrics-ictal, fig6c-measures-ictal. Count them from the file; re-read `claims/karimi-rouzbahani-2025.yaml` for exact criteria, shared method M1 to M7 and readings O1 to O6 when writing each section.

## 4. Errors and fixes
- `requests` missing in system python: made a dev venv (numpy, scipy, pandas, requests, mne, fsspec, numba, scikit-learn 1.10.0, nibabel, xarray, pymupdf...).
- ANM mismatch vs sklearn 1.10: that version optimises the default kernel; 0.24.1, 1.0.1 and 1.4.2 (checked in source) fix the unit kernel, so my fixed kernel is right for the paper's period. With fixed bounds ANM agrees to about 1e-4 (max value 4.1).
- First full run died with `ZeroDivisionError` in `_directed` (HUP082, HUP162; results of that whole run lost since no per-patient saving). Adding `error_model="numpy"` did not fix it; rewriting `_wilson` on half the frequencies (and replacing complex `/ n` in `_fft`) made it disappear. Exact cause not identified; both patients then ran without error and only GD path metrics contain nan.
- System reminders (not user) repeatedly noted slow commands: keep dev checks to about a minute, split independent work and run in parallel in one tool call, without overloading the machine or dropping checks. Another reminder: give the user brief updates.

## 5. Problem Solving
**Checks run and results**
- Kernels vs original package code on synthetic data: CDS, RECI, LMFIT, CCE, DI, DI5 about 1e-14 to 1e-16, IGCI 6e-12, SGC 7e-15, PSI 9e-15, GD 1e-14 (test with real delays), all pass. ANM 1e-4 pass. DTF/DCOH/PDCOH exact (1.5e-14) for the pair order as given, but up to 0.018 off for the reversed order, because PySpi factorises each ordered pair separately and Wilson's solution depends slightly on order (documented in PySpi's changelog); accepted as a deviation. CCE/DI compared with a numpy Gaussian formula, not with the Java JIDT itself.
- PySpi v0.4 to v1.1.1 have the same definitions (v1.1.0 only patches ANM for newer sklearn); v1.1.0 (2024-05-21) chosen (O5), before the paper's code upload 2024-07-31.
- Forest vs sklearn on synthetic data: AUC (scores) 0.569/0.735/0.960 vs 0.576/0.754/0.969 at effects 0.5/1/2; null 0.431 vs 0.481 (noise, 6 sims); informative features get higher importance. Speed (1 thread, per 10-fold run): 30 rows 7 ms, 180 rows 0.17 s, 450 rows 0.54 s (0.24 and 0.64 with importance).
- node_metrics 10 ms per draw; group_delay 5 ms; all_measures 1.3 s for 45 contacts.
- Full feature pass (4 processes): 902 s wall with a forest test running beside it and the older, slower Wilson; expected somewhat faster now. Reused outputs of the other patients came from the version before the half-frequency Wilson rewrite (tested numerically equivalent).
- RF budget estimate: one pooled ictal reading about 100 s, interictal 30 s, per-epoch set about 35 s on 4 threads; five feature readings plus importance about 11 min, main reading under 5 seeds about 9 min more. Keep the total notebook under 60 min (reduce seeds' draws if needed, or split notebooks).
- `diag.py` on all outputs (**54 files listed by `ls out | wc -l`, but 55 patients have both periods: one patient is missing or failed; find which and run it**): labels match everywhere, units uV, no flat channels, 981,091 of 985,713 pair factorisations converged, 18 negative DI pairs (HUP106 interictal run 1: 6; HUP107 interictal run 2: 12), nan only in GD path metrics (disconnected graphs; up to 62% in HUP138), one identical-trace contact pair in HUP133 ictal run 1, and a duplicate recording (below). `twins` exists only in outputs made after I added it.

**Dataset facts/findings so far**
- 57 subject folders, README says 58, participants.tsv lists 58 incl. HUP132 with no data. HUP158 has one ictal recording (run-04) and no interictal; HUP165 has no ictal; HUP064 has interictal run-02 only. 55 patients with both periods. 208 ictal recordings in the dataset and 111 interictal; the code uses 203 and 109 over its 55 (HUP070 and HUP074 have 5 ictal runs, the code uses 3 each). Patient lists in code indices 1:39, 41:56 match.
- **HUP111 ictal run-02 and run-04 are identical in all three epochs** (same onset 120, offset 180.998; run-05 has the same duration but is not identical in the hash). Candidate `critical` finding (one recording deposited twice); protocol says count each recording once, so drop run-04 and report; needs a finding cell with both traces overlaid and max difference, over the whole recording if feasible. EDF annex ids are all distinct. HUP123 runs 01/02 share event times but are not identical.
- **HUP180** interictal run-02 channels.tsv lists 2 SOZ contacts (LC11, LF11), the other 6 files list 8 (CHANGES 1.1.3 says SOZ corrected); I use the 8-contact list for all its runs (deviation; the code reads each file).
- **HUP133** ictal run-01 has two contacts with identical traces (|r| > 1-1e-6): identify the names, check other runs, possible finding.
- coordsystem.json says fsaverage, units "m", while electrodes are in MNI mm (values about -100 to 100, README says ICBM152 MNI): minor metadata error.
- participants.tsv has "sub-HUP151 " with a trailing space. Files have a BOM and "ÂµV" encoding. Few contacts have coordinates in HUP060 (38/59), HUP089 (26/98), HUP116 (12/52).
- EDF: 1 s records, last signal annotations, physical range ±50000 uV so 1.53 uV resolution; fs 256 to 1024. All sizes consistent. Seizures as short as 5 s (HUP070 run-04, HUP188 run-02), HUP148 run-01 7 s.
- SOZ contacts (good) 2 to 38; only HUP179 has 30 or more (38), so O4 bears only on it: missing for group comparisons under (a), `cap` set under (b). HUP116 has 1 non-SOZ contact, HUP060 3. Mean good contacts with coordinates 108.5.
- 1.1.3 is the newest snapshot, and the one the paper cites. Snapshot commit da07f99bcd7a801f86191eceb2d35b0520c55d1a.
- Atlas: TemplateFlow S3 `tpl-MNI152NLin6Asym_res-01_atlas-HOSPA_desc-th0_dseg.nii.gz?versionId=O.Tcu_rzLVaU4GFk0n8H.vfqK8s11tRK`, md5 4b70d3b8f3dcb4ccdfcc1f04977d120a, 144435 bytes; labels 1 and 12 white matter (label names from TemplateFlow GitHub commit 318c81a96ed68654e4f07f369866060b538daedd). Record under `inputs`, with the paper's code (0ffc3fb), PySpi v1.1.0, cdt 0.5.23, spectral_connectivity 1.1.2, BCT 049f05b, bayesFactor 8253c13 as applicable.

**Method decisions to record as deviations/assumptions**: history length 10 for CCE/DI (Text S1), 5 as variant; the PySpi "kernel" estimator variant not run (estimated ~13 h); 1/|value| for CDS with CDS_raw as variant; filter design standard choice; MFPT undefined when the graph is disconnected; infinite path lengths ignored for eccentricity; GP kernel per 2024 sklearn; fewer repeats/shuffles than 1,000; nan features set to fold mean; O1 to O4 readings with (a) main; form of BF test vs chance (two-sample / paired), AUC from classes (code) vs scores; 10 folds (Methods) main, 5 folds x 10 repeats variant; folds by contact variant. PSI, GD and IGCI weights are symmetric after |.|, so in and out strength are equal. ANOVA excludes INSULAR, FP, PARIETAL, MFL targets and HUP060 (lesion n/a).

## 6. All user messages
Only one user message (plus automated context/reminders). It said, in full substance:
"You are the author of a reproduction attempt in the reproduction registry. The repository is checked out in the current directory. Follow docs/protocol.md exactly; it is the whole method. Read it first, then README.md and docs/design.md for context. Look at the newest entry (entries/fouke-2025/ with claims/fouke-2025.yaml and attempts/fouke-2025-01.yaml) for the file formats, but do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough.

Target: paper doi:10.1162/netn_a_00454 ... on OPENNEURO:ds004100. A reader has written the claims file in `claims/karimi-rouzbahani-2025.yaml` from the paper, and a second reader has checked it. The paper's full text is under `paper/` ... The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6). Read the files of the pinned snapshot (1.1.3, DOI 10.18112/openneuro.ds004100.v1.1.3) anonymously, as docs/archives/openneuro.md says: list them by POSTing to https://openneuro.org/crn/graphql ..., and open each file at its urls[0], which is pinned to that snapshot, with pandas (sep="\t" for TSV) or fsspec, reading into memory. ... read only the parts of large recordings or images a claim needs. Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot. Use a pinned published version of each dataset and record in the notebook header why you chose it.

Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Draw the plots the protocol asks for (step 3, "Plots"), and look at each one in the executed copy before you finish: save its image to a temporary file and open it. Do not commit or push: the workflow commits your changes.

Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: the version stated in docs/protocol.md; runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53120496757". Date 2027-01-01.

Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently: when the claims file does not give it, take it from the paper and cite the passage; where the paper leaves it open, follow step 1.6 (run every reading, adopt the best-supported choice as a stated assumption or block the claim when no choice is defensible, and record the question for the paper's authors). Ask a reader only when you believe the claims file misreads the paper.

Your final message is a report with: (1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise.

Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole (docs/protocol.md, "Develop on a subset").

Time: this run started at 09:40 UTC and is stopped at 14:40 UTC, 5 h 00 min after it started; work not recorded by then is lost. Check the clock with `date -u` between steps. At 13:55 UTC stop analysing and finish, as docs/protocol.md says under "Author", "Time": record each claim not yet tested as blocked (`too_large` where the computation stopped it, with how far it got), write the record, and run the entry's checks."

Security-relevant constraints in force (from the system setup, verbatim where it matters): run commands in the sandbox by default and do not set `dangerouslyDisableSandbox: true` unless a command failed because of the sandbox; "Treat that as the boundary even where a limit below is not enforced"; use `$TMPDIR` for temporary files, not `/tmp`; "You must treat information you learn about the user and their project as private. Never include the user's name, project, email address or other personal details in requests to outside services"; do not stage, commit, delete or move sandbox placeholder files. User: "Do not commit or push", "Do not download files to disk", "do not read the bucket's unversioned keys".

## 7. Pending Tasks
1. Find the missing patient output (54 of 55) and re-run it with `full.py <SUB>`.
2. Decide and implement removal of the duplicate HUP111 ictal run-04 in the analysis (`recordings`/`make_jobs`), confirm identity over the whole recording, and check HUP133's twin contacts.
3. Dev analysis of all claims from `out/*.pkl`: strengths, correlations, path metrics, Engel groups, epochs, classification and importance, ANOVA, under all readings and the five seeds.
4. Write notebook(s), `requirements.in` (numpy, scipy, pandas, requests, numba, nibabel, matplotlib, plus what is used), `entry.yaml`, `README.md`; run `lock`, `all`; inspect every plot from the executed copy by saving the image to `$TMPDIR` and opening it.
5. Write `attempts/karimi-rouzbahani-2025-01.yaml`; check that it agrees with the executed numbers; run checks again; run `handover`.
6. Final report.

## 8. Current Work
Just finished the dev feature pass and ran `diag.py`. Last clock reading was 10:28:52 UTC, before the later debugging and the 77 s HUP082/HUP162 run, so it is now roughly 10:35 UTC. No claim has been evaluated yet; no notebook, entry metadata or attempt record exists yet.

## 9. Optional Next Step
Check `date -u`, identify and run the missing 55th patient, handle the HUP111 duplicate, then write a dev script that loads `$TMPDIR/w/out/*.pkl` and computes the Figure 3 to 5 claims under O1 to O4 (about a minute), with the classification timing run in parallel. This continues the user's instruction: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/15c8349a-88d5-4dc7-916f-eee6677982ff.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

HUP114 is the missing patient. HUP111 runs 02 and 04 are confirmed identical around onset. I'll run HUP114 now and re-read the claims and the protocol.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w; . v/bin/activate; time timeout 600 python full.py HUP114 2>&1 | tail -15; ls out | wc -l
```

**Agent calls Read**

```json
{
 "file_path": "claims/karimi-rouzbahani-2025.yaml",
 "allow_large": true
}
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "allow_large": true
}
```

**Agent calls Read**

```json
{
 "file_path": "entries/karimi-rouzbahani-2025/forest.py"
}
```

**Agent calls Read**

```json
{
 "file_path": "entries/karimi-rouzbahani-2025/seeg_flow.py"
}
```

```
Fri Jan  1 10:33:35 UTC 2027
HUP114 79 
all 88.74063229560852

real	1m30.076s
user	1m33.496s
sys	0m1.935s
55
Shell cwd was reset to
```

```
1	# Claims for Karimi-Rouzbahani & McGonigal (2025), "Directionality of neural activity in and out of
2	# the seizure onset zone in focal epilepsy", Network Neuroscience, doi:10.1162/netn_a_00454, tested
3	# on OpenNeuro ds004100 (the paper cites version 1.1.3).
4	#
5	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
6	# 2027-01-01, protocol as stated in docs/protocol.md. Nothing of the dataset's files was looked at.
7	#
8	# TEXT READ. The full text as served by PubMed Central (PMC12226147, JATS flattened): main text,
9	# Methods, legends. The supplement (PDF: Table S1, Text S1, Figures S1 to S5), read in full, with the
10	# Bayes factors (BF) and medians printed in Figures S1 to S5 read from the page images. The PDF of the
11	# main article was not supplied, so the numbers printed inside Figures 3 to 6 (each BF, each r and P of
12	# Figure 4, the median AUCs of Figure 6A) were not read. Claims on those figures rest on the text.
13	#
14	# CODE READ. github.com/HamidKarimi-Rouzbahani/Intracranial_epilepsy_connectivity, commit
15	# 0ffc3fb5fc4d6cbc449b42e7ab4c3b57104fdc1e: ten MATLAB scripts (Pap_*.m) for plotting, statistics and
16	# classification, and Pap_method_visulisation.m, which repeats the preprocessing for one patient. It
17	# does NOT hold the scripts that ran PySpi, drew the channels or computed the node metrics. To see what
18	# the named toolboxes do, their public code was read: PySpi (github.com/DynamicsAndNeuralSystems/pyspi,
19	# tags v0.4 and v1.1.1, and CHANGELOG.md at 23d2e9f), the Brain Connectivity Toolbox (BCT, copy at
20	# github.com/brainlife/BCT 049f05b) and bayesFactor (github.com/klabhub/bayesFactor 8253c13).
[... 713 more lines not kept]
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
[... 860 more lines not kept]
```

```
1	"""A random forest like MATLAB's TreeBagger, compiled, with the paper's cross-validation around it.
2	
3	From the paper (Methods, Multivariate Pattern Classification) and its code
4	(Pap_Classification_of_channels_usampling_pooled_trials_epchs.m): 50 trees, k-fold cross-validation with
5	class-stratified folds, the smaller class repeated to equal size in the training folds only, training and
6	test folds z-scored apart, AUC averaged over folds, and the contribution of a feature taken as
7	OOBPermutedPredictorDeltaError averaged over folds. From TreeBagger's documented defaults for
8	classification: bootstrap of the full training size, sqrt(p) features tried per split (9 of 78), Gini
9	impurity, leaves of one observation. Features that are undefined (nan) are set to the fold mean.
10	"""
11	import numpy as np
12	from numba import njit, prange
13	
14	N_TREES = 50
15	
16	
17	@njit(cache=True)
18	def _tree(X, y, w, order, mtry, feat, thr, left, right, prob):
19	    """Grow one tree on rows with weight w > 0; order[j] sorts column j. Returns the node count."""
20	    n, p = X.shape
[... 255 more lines not kept]
```

```
1	"""Loading, contact selection, network metrics and statistics for OpenNeuro ds004100 (v1.1.3).
2	
3	Karimi-Rouzbahani & McGonigal (2025), Network Neuroscience, doi:10.1162/netn_a_00454. Everything is
4	streamed from the snapshot's pinned addresses; nothing is written to disk.
5	
6	Where the parameters come from (claims file, M1 to M7, which cites the paper and its code
7	github.com/HamidKarimi-Rouzbahani/Intracranial_epilepsy_connectivity at 0ffc3fb):
8	- 256 Hz, 55 to 65 Hz bandstop after resampling, on the window the code cuts (the first 120 s of an
9	  interictal file; an ictal file from 4 s before onset to 4 s after the end): Methods, Preprocessing,
10	  and Pap_method_visulisation.m. The filter's design is a standard choice: a zero-phase Kaiser FIR with
11	  60 dB stopband and 0.75 Hz transitions, which are MATLAB bandstop's defaults as understood here.
12	- Three 2 s epochs per recording: Methods, Calculation of Directed Connectivity Measures.
13	- Contacts: good status, with coordinates; SOZ when status_description contains "soz"; non-SOZ ones from
14	  grey matter at 10 mm or more from contacts kept before them in file order; 30 in all, 10 random
15	  draws: Methods, Preprocessing, and Pap_method_visulisation.m.
16	- Grey matter: the Harvard-Oxford subcortical atlas (atlas 3 of mni2atlas), most probable label at the
17	  contact's voxel, not white matter and not unlabelled, as the code does. Here the same FSL atlas's
18	  maximum-probability volume (threshold 0, 1 mm) comes from TemplateFlow, pinned by object version.
19	- Node metrics: BCT's strengths_dir, mean_first_passage_time, clustering_coef_wd, charpath on
20	  distance_wei, betweenness_wei (Methods, Node Metrics).
[... 485 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/karimi-rouzbahani-2025/study.py <<'E'
"""From node metrics to the tested numbers: group values, correlations, classification, contributions.

Works on the dictionaries seeg_flow.analyse_patient returns. Definitions are those of the claims file
(M5 to M7 and the readings O1 to O4, which cite the paper and its code). A reading is a short string:
"" is the main one, and the letters it holds switch a detail to its reading (b): "1" PySpi's old
orientation of DTF, DCOH, PDCOH and SGC; "2" weights passed as lengths; "3" passage time to the contact;
"4" a random 30 contacts for the patient with 30 or more SOZ contacts.
"""
import numpy as np
import pandas as pd
from scipy.stats import pearsonr

import forest
import pairwise as pw
import seeg_flow as sf

M13 = pw.MEASURES                                   # the paper's measures; sf.MEASURES adds variants
NODE = ["in", "out", "fpt", "cc", "ecc", "btw"]     # the paper's six node metrics
FREQ = ["GD", "PSI", "DTF", "DCOH", "PDCOH", "SGC"]
SPEC = np.array([m in pw.SPECTRAL_T for m in sf.MEASURES])
_ix = {m: i for i, m in enumerate(sf.METRICS)}


def column(metric, reading=""):
    """Index into sf.METRICS for each measure, for a node metric under a reading."""
    b1, b2, b3 = ("1" in reading), ("2" in reading), ("3" in reading)
    n = len(sf.MEASURES)
    if metric in ("in", "out"):
        other = {"in": "out", "out": "in"}[metric]
        return np.where(SPEC & b1, _ix[other], _ix[metric])
    name = {"fpt": "fpt_to" if b3 else "fpt_from", "cc": "cc", "ecc": "ecc_raw" if b2 else "ecc",
            "btw": "btw_raw" if b2 else "btw"}[metric]
    if b1 and metric in ("fpt", "ecc"):             # the same value as untransposed for other measures
        name += "_t"
    return np.full(n, _ix[name])


def pick(A, metric, reading=""):
    """A (..., measures, metrics) -> (..., measures) for one node metric."""
    c = column(metric, reading)[:A.shape[-2]]
    return np.take_along_axis(A, c.reshape((1,) * (A.ndim - 2) + (-1, 1)), -1)[..., 0]


def which_set(o, reading="", k=0):
    """The set of contact draws: k is the seed step; draws without a random part keep the main set."""
    if "4" in reading and "cap" in o["G"]:
        return "cap"
    s = f"s{k}" if k else "main"
    return s if s in o["G"] else "main"


def rows_of(o, period):
    return [i for i, (p, _) in enumerate(o["recs"]) if p == period]


def group_values(out, period, metric, reading="", k=0, epoch=None):
    """(patients, 2 [SOZ, non-SOZ], measures): the patient values of M6. nan where a group is missing."""
    e = slice(None) if epoch is None else slice(epoch, epoch + 1)
    V = []
    with np.errstate(all="ignore"):
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            for o in out.values():
                g = o["G"][which_set(o, reading, k)][rows_of(o, period)][:, e]
                V.append(np.nanmean(pick(g, metric, reading), (0, 1, 2)))
    return np.array(V, float)


def tests(V, paired=False):
    """BF and SOZ minus non-SOZ difference of means per measure."""
    f = sf.bf_ttest if paired else sf.bf_ttest2
    r = [f(V[:, 0, m], V[:, 1, m]) for m in range(V.shape[2])]
    n = [int(np.isfinite(V[:, :, m]).all(1).sum()) for m in range(V.shape[2])]
    return pd.DataFrame(r, columns=["BF", "diff"], index=sf.MEASURES[:V.shape[2]]).assign(n=n)


def higher(t, names=M13):
    """Measures with BF > 10 and SOZ higher, and with BF > 10 and SOZ lower."""
    t = t.loc[list(names)]
    return [m for m in t.index if t.BF[m] > 10 and t["diff"][m] > 0], \
           [m for m in t.index if t.BF[m] > 10 and t["diff"][m] < 0]


def cross_patient(out, reading="", k=0):
    """Pearson r and p over patients of SOZ minus non-SOZ, interictal in against ictal out strength."""
    a, b = group_values(out, "interictal", "in", reading, k), group_values(out, "ictal", "out", reading, k)
    x, y = a[:, 0] - a[:, 1], b[:, 0] - b[:, 1]
    r = []
    for m in range(len(M13)):
        ok = np.isfinite(x[:, m] + y[:, m])
        r.append(tuple(pearsonr(x[ok, m], y[ok, m])) + (int(ok.sum()),))
    return pd.DataFrame(r, columns=["r", "p", "n"], index=M13), x, y


def soz_strengths(o, reading="", k=0):
    """Per SOZ contact and measure: interictal in and ictal out strength, absolute, averaged over
    draws, epochs and recordings."""
    s = which_set(o, reading, k)
    F, pos, soz = o["F"][s][..., :len(M13), :], o["pos"][s], o["soz"][s]
    ids = np.unique(pos[soz])
    res = []
    for period, metric in (("interictal", "in"), ("ictal", "out")):
        v = pick(F[rows_of(o, period)], metric, reading)             # rec, epoch, draw, contact, measure
        v = np.nanmean(v, (0, 1))
        res.append(np.array([np.nanmean(v[pos == c], 0) for c in ids]))
    return res


def within_patient(out, reading="", k=0, least=2):
    """(patients, measures) Pearson r over SOZ contacts of interictal in with ictal out strength."""
    R = np.full((len(out), len(M13)), np.nan)
    for i, o in enumerate(out.values()):
        x, y = soz_strengths(o, reading, k)
        if len(x) >= least:
            with np.errstate(all="ignore"):
                a, b = x - x.mean(0), y - y.mean(0)
                R[i] = (a * b).sum(0) / np.sqrt((a * a).sum(0) * (b * b).sum(0))
    return R


# ------------------------------------------------------------------------------------ classification
def features(o, rows, epochs=(0, 1, 2), reading="", k=0, draws=None):
    """Xs (draws, observations, 78), ys, and the contact each observation comes from."""
    s = which_set(o, reading, k)
    F = o["F"][s][rows][:, list(epochs), :draws][..., :len(M13), :]
    X = np.stack([pick(F, m, reading) for m in NODE], -1)            # rec, epoch, draw, contact, measure, metric
    nr, ne, nd, nc = X.shape[:4]
    X = X.transpose(2, 0, 1, 3, 4, 5).reshape(nd, nr * ne * nc, -1)
    y = np.tile(o["soz"][s][:nd], (1, nr * ne)).astype(float)
    u = np.tile(np.arange(nc), (nd, nr * ne))
    return X.astype(float), y, u


FEATURES = [(m, n) for m in M13 for n in NODE]


def classify(out, period, rng, reading="", k=0, epochs=(0, 1, 2), run=None, by_contact=False,
             importance=False, folds=10, repeats=1, shuffles=1, draws=None):
    """One row per patient: AUC and chance AUC from classes (c) and scores (d); contributions.

    run=None pools the recordings of the period; otherwise the n-th recording of each patient that has
    one. Patients without both classes are nan (reading a of O4)."""
    T, I = np.full((len(out), 4), np.nan), np.full((len(out), len(FEATURES)), np.nan)
    last = I.copy()
    for i, o in enumerate(out.values()):
        rows = rows_of(o, period)
        if run is not None:
            rows = rows[run:run + 1]
        if not rows:
            continue
        X, y, u = features(o, rows, epochs, reading, k, draws)
        if y.min() == y.max():
            continue
        t, s, im = forest.classify(X, y, rng, repeats, shuffles, folds, u if by_contact else None, importance)
        T[i] = np.r_[np.nanmean(t, (0, 1)), np.nanmean(s, (0, 1))] if np.isfinite(t).any() else np.nan
        I[i], last[i] = np.nanmean(im, 0), im[-1]
    return pd.DataFrame(T, index=list(out), columns=["auc_c", "auc_d", "chance_c", "chance_d"]), I, last


def chance_tests(T):
    """BF against chance: two-sample (a) and paired (b), from classes (c) and from scores (d)."""
    r = {}
    for s in "cd":
        for name, f in (("a", sf.bf_ttest2), ("b", sf.bf_ttest)):
            b, d = f(T["auc_" + s].to_numpy(), T["chance_" + s].to_numpy())
            r[name + s] = (b, d)
    return pd.DataFrame(r, index=["BF", "diff"]).T


def contributions(I, by):
    """Values concatenated per node metric or per measure, outliers dropped."""
    names = NODE if by == "metric" else M13
    at = 1 if by == "metric" else 0
    return {n: sf.drop_outliers(I[:, [f[at] == n for f in FEATURES]]) for n in names}


def pair_table(C):
    """BF of every pair (row against column), signed + when the row's mean is higher."""
    n = list(C)
    B = pd.DataFrame(np.nan, index=n, columns=n)
    for i, a in enumerate(n):
        for b in n[i + 1:]:
            bf, d = sf.bf_ttest2(C[a], C[b])
            B.loc[a, b], B.loc[b, a] = bf * np.sign(d), -bf * np.sign(d)
    return B
E
cat > $TMPDIR/w/rf1.py <<'E'
import os,sys,pickle,glob,time,numpy as np,warnings; warnings.filterwarnings("ignore")
sys.path.insert(0,"entries/karimi-rouzbahani-2025"); import seeg_flow as sf, study as st
W=os.environ["TMPDIR"]+"/w/"; R={os.path.basename(f)[:-4]:pickle.load(open(f,"rb")) for f in sorted(glob.glob(W+"out/*.pkl"))}
for o in R.values():
    for s in o["F"]: o["F"][s]=o["F"][s]
t0=time.time(); res={}
for p in("interictal","ictal"):
    T,I,L=st.classify(R,p,np.random.default_rng(sf.seed("fig6a-%s-above-chance"%p)),importance=True,draws=3); res[p]=(T,I,L)
    print(p,round(time.time()-t0),"n",T.auc_c.notna().sum(),T.median().round(3).to_dict(),T.auc_c.min().round(2),T.auc_c.max().round(2)); print(st.chance_tests(T))
    for by in("metric","measure"):
        C=st.contributions(I,by); print({k:round(float(np.median(v)),3) for k,v in C.items()}); print(st.pair_table(C).map(lambda x:"%.2g"%x).to_string())
pickle.dump(res,open(W+"rf1.pkl","wb")); print(round(time.time()-t0))
E
cat > $TMPDIR/w/ori.py <<'E'
import sys,numpy as np; sys.path.insert(0,"entries/karimi-rouzbahani-2025"); import pairwise as pw
rng=np.random.default_rng(0); D=[]
for t in range(20):
    e=rng.normal(size=(2,612)); x=e.copy()
    for k in range(2,612): x[0,k]=.5*x[0,k-1]+e[0,k]; x[1,k]=.5*x[1,k-1]+.6*x[0,k-2]+e[1,k]
    M,gd,c=pw.all_measures(x[:,100:]); D.append([(M[m][0,1],M[m][1,0]) for m in M])
D=np.array(D)
for i,m in enumerate(M): print(m.ljust(8),"0->1 %.4f  1->0 %.4f  share first larger %.2f"%(*D[:,i].mean(0),(D[:,i,0]>D[:,i,1]).mean()))
E
cat > $TMPDIR/w/tw.py <<'E'
import sys,os,pickle,numpy as np; sys.path.insert(0,"entries/karimi-rouzbahani-2025"); import seeg_flow as sf
recs,jobs=pickle.load(open(os.environ["TMPDIR"]+"/w/jobs.pkl","rb"))
for r in recs[recs["sub"]=="HUP133"].to_dict("records"):
    h=sf.edf_header(r["url"]); X=sf.read_edf(r["url"],h,120,122); C=np.corrcoef(X)-np.eye(len(X)); i,j=np.unravel_index(np.nanargmax(np.triu(np.abs(C),1)),C.shape)
    print(r["period"],r["run"],h["labels"][i],h["labels"][j],C[i,j],np.abs(X[i]-X[j]).max(),X[i].std())
E
cd $TMPDIR/w; . v/bin/activate; python rf1.py & python ori.py 2>&1 | grep -v Warn; python tw.py; wait; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
import pickle,io,pandas as pd,os
s=pickle.load(open("small.pkl","rb")); p=pd.read_csv(io.BytesIO(s["participants.tsv"]),sep="\t",encoding="utf-8-sig"); print(p.columns.tolist()); print(p.head(3).to_string())
for c in p.columns:
    if p[c].nunique()<15: print(c,p[c].value_counts(dropna=False).to_dict())
E
sed -n 1,80p Intracranial_epilepsy_connectivity/*ANOVA*.m; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml
```

```
ANM      0->1 0.2411  1->0 0.2718  share first larger 0.35
IGCI     0->1 0.0049  1->0 -0.0049  share first larger 0.45
CDS      0->1 0.0359  1->0 0.0375  share first larger 0.45
RECI     0->1 0.0284  1->0 0.0273  share first larger 0.55
CCE      0->1 10.3085  1->0 12.7937  share first larger 0.00
DI       0->1 2.0667  1->0 0.3702  share first larger 1.00
LMFIT    0->1 0.9680  1->0 0.9687  share first larger 0.50
CCE5     0->1 5.4638  1->0 6.4883  share first larger 0.00
DI5      0->1 0.9359  1->0 0.2142  share first larger 1.00
PSI      0->1 73.9894  1->0 73.9894  share first larger 0.00
DTF      0->1 0.2364  1->0 0.1708  share first larger 1.00
DCOH     0->1 0.3702  1->0 0.2096  share first larger 1.00
PDCOH    0->1 0.2364  1->0 0.1708  share first larger 1.00
SGC      0->1 0.4801  1->0 0.1237  share first larger 1.00
ictal 1 LB1 LB2 0.9999964447283453 3.0518043793392735 319.18105927049396
ictal 2 LB1 LB2 0.9999486961947498 3.0518043793392806 82.37083927069364
ictal 3 LB1 LB2 0.9999908973140174 3.051804379339302 194.22083809136095
ictal 4 LB1 LB2 0.9999911883421173 1.5259021896696936 205.93310814618206
ictal 5 LB1 LB2 0.9999925128726537 3.0518043793392735 230.73884891375576
interictal 1 LG6 LH8 0.9853474786151375 13.73311970702678 16.3928018536735
[... 62 more lines not kept]
```

```
['participant_id', 'age', 'sex', 'hand', 'outcome', 'engel', 'therapy', 'implant', 'target', 'lesion_status', 'age_onset']
  participant_id  age sex hand outcome engel    therapy implant    target lesion_status  age_onset
0     sub-HUP060   42   F    R       F    3A   ABLATION    SEEG   FRONTAL           NaN         12
1     sub-HUP064   21   M    L       S    1D  RESECTION    ECOG   FRONTAL      LESIONAL          3
2     sub-HUP065   36   M    R       S    1B  RESECTION    ECOG  TEMPORAL      LESIONAL          2
sex {'F': 31, 'M': 27}
hand {'L': 26, 'R': 17, nan: 15}
outcome {'S': 36, 'F': 22}
engel {'1A': 15, '3A': 13, '1B': 11, '1D': 8, '2A': 6, '1C': 2, '4A': 2, '2C': 1}
therapy {'ABLATION': 29, 'RESECTION': 29}
implant {'SEEG': 38, 'ECOG': 20}
target {'TEMPORAL': 25, 'MTL': 17, 'FRONTAL': 10, 'MFL': 2, 'INSULAR': 2, 'FP': 1, 'PARIETAL': 1}
lesion_status {'NON-LESIONAL': 30, 'LESIONAL': 27, nan: 1}
%% BF Anova 4 factors
clc;
clear all;
close all;
addpath(genpath('bayesFactor-master'))
participants_info=tdfread(['F:\RESEARCH\Hamid\Multicentre dataset\ds004100\participants.tsv']);
subjects_analysed=[1:25 27:40 42:45 47:58]; % already remove 41 becuase "data" does not exist
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/karimi-rouzbahani-2025; grep -n "_lagcov" -A22 pairwise.py | head -50; head -30 pairwise.py; grep -n "tests. in" *.py; cat $TMPDIR/w/full.py
python3 - <<'E'
p="seeg_flow.py"; s=open(p).read()
s=s.replace('''                        if s in ("main", "cap"):
                            out["F"].setdefault(s, []).append(F.astype(np.float32))''','''                        keep = F if s in ("main", "cap") else F[:, :len(pw.MEASURES)]
                        out["F"].setdefault(s, []).append(keep.astype(np.float32))''')
s=s.replace('''        out["F"][s] = np.stack(out["F"][s]).reshape(nr, 3, N_DRAWS, -1, len(MEASURES), len(METRICS))''','''        f = np.stack(out["F"][s])
        out["F"][s] = f.reshape((nr, 3, N_DRAWS) + f.shape[1:])''')
s=s.replace('''    Sets: 'main' holds the 10 draws whose contact-level metrics are returned; other sets return only
    the SOZ and non-SOZ means of the rescaled metrics.
''','''    Sets: 'main' holds the 10 draws of the claim's seed, 's1000' to 's4000' those of the other seeds
    (the paper's 13 measures only at contact level), 'cap' reading (b) of O4. Returned per set: F, the
    absolute metrics per contact, and G, the SOZ and non-SOZ means of the rescaled ones.
''')
s=s.replace('''conv=0, pairs=0, neg_di=0, twins=0,''','''conv=0, pairs=0, neg_di=0,''')
s=s.replace('''                c["twins"] = max(c["twins"], int((np.abs(np.corrcoef(x[e][good])) > 1 - 1e-6).sum() - good.sum()) // 2)
''','')
s=s.replace('''            for e in range(3):
                good = x[e]''','''            r3 = np.min([np.abs(np.corrcoef(v)) for v in x], 0) if c["flat"] == 0 else np.eye(len(union))
            c["twins"] = [(names[i], names[j]) for i, j in zip(*np.nonzero(np.triu(r3, 1) > 0.9999))]
            for e in range(3):
                good = x[e]''')
s=s.replace('''SEED_STEPS = (0''','''def without(o, period, run):
    """A patient's results without one recording."""
    k = [i for i, r in enumerate(o["recs"]) if r != (period, run)]
    return dict(o, recs=[o["recs"][i] for i in k], check=[o["check"][i] for i in k],
                F={s: f[k] for s, f in o["F"].items()}, G={s: g[k] for s, g in o["G"].items()})


SEED_STEPS = (0''')
open(p,"w").write(s)
E
git diff --no-index --stat /dev/null seeg_flow.py | tail -1; free -g | head -2; nproc
```

```
185:def _lagcov(z, L):
186-    """S[a, b, i, j] = sum over t = L-1 .. T-1 of z_i[t-a] z_j[t-b], plus lag-trimmed means."""
187-    n, t = z.shape
188-    S = np.empty((L, L, n, n))
189-    for a in range(L):
190-        for b in range(L):
191-            S[a, b] = z[:, L - 1 - a:t - a] @ z[:, L - 1 - b:t - b].T
192-    return S
193-
194-
195-def cce_di(z, n_hist=(5, 10)):
196-    """Causally conditioned entropy and directed information, Gaussian, for each history length."""
197-    nmax = max(n_hist)
198-    N = len(z)
199-    cce = np.zeros((N, N))
200-    ent = np.zeros(N)
201-    out = {}
202-    for L in range(1, nmax + 1):
203:        S = _lagcov(z, L)
204-        m = np.stack([z[:, L - 1 - a:T - a].mean(1) for a in range(L)])
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/karimi-rouzbahani-2025; python3 - <<'E'
p="pairwise.py"; s=open(p).read()
s=s.replace('''            S[a, b] = z[:, L - 1 - a:t - a] @ z[:, L - 1 - b:t - b].T
''','''            S[a, b] = z[:, L - 1 - a:t - a].copy() @ z[:, L - 1 - b:t - b].copy().T
''')
s=s.replace("measures). `tests` in the notebook compare them with those packages' own formulas.","measures). Agreement with those packages was checked while preparing the entry and is not run here; the\nnotebook checks on simulated signals that W[i, j] is the influence of i on j.")
s=s.replace("kept as the variant `cce5`, `di5`)","kept as the variants CCE5 and DI5)")
open(p,"w").write(s)
p="forest.py"; s=open(p).read()
s=s.replace("    a1 = a2 = m = 0.0\n","    a1 = a2 = m = 0.0\n    last = np.nan\n")
s=s.replace("        a = _auc(s, y[te])\n        if np.isfinite(a):\n            a1 += _auc((s > 0.5).astype(np.float64), y[te])\n","        a = _auc(s, y[te])\n        last = _auc((s > 0.5).astype(np.float64), y[te])\n        if np.isfinite(a):\n            a1 += last\n")
s=s.replace("return np.nan, np.nan, imp * np.nan","return np.nan, np.nan, np.nan, imp * np.nan").replace("return a1 / m, a2 / m, imp / mi","return a1 / m, a2 / m, last, imp / mi")
s=s.replace("out, imp = np.empty((R, 2))","out, imp = np.empty((R, 3))").replace("out[r, 0], out[r, 1], imp[r] =","out[r, 0], out[r, 1], out[r, 2], imp[r] =")
s=s.replace('''    Returns the AUC from predicted classes and from class scores for true labels (draws, repeats, 2) and
    shuffled labels (draws, shuffles, 2), and''','''    Returns AUCs for true labels (draws, repeats, 3) and shuffled labels (draws, shuffles, 3): from
    predicted classes, from class scores, and from predicted classes in the last fold alone; and''').replace("repeats + shuffles, 2)","repeats + shuffles, 3)")
open(p,"w").write(s)
p="study.py"; s=open(p).read()
s=s.replace('''np.full((len(out), 4), np.nan)''','''np.full((len(out), 5), np.nan)''').replace('''        T[i] = np.r_[np.nanmean(t, (0, 1)), np.nanmean(s, (0, 1))] if np.isfinite(t).any() else np.nan
''','''        if np.isfinite(t[..., 0]).any():
            T[i] = np.r_[np.nanmean(t[..., :2], (0, 1)), np.nanmean(s[..., :2], (0, 1)), t[0, 0, 2]]
''').replace('"chance_c", "chance_d"])','"chance_c", "chance_d", "one_fold"])').replace("One row per patient: AUC and chance AUC from classes (c) and scores (d); contributions.","One row per patient: AUC and chance AUC from classes (c) and scores (d), the AUC of the last fold of\n    the first run alone, and the contributions (mean over draws and repeats, and of the last draw).")
open(p,"w").write(s)
E
cd $TMPDIR/w; sed -i 's#W+"out/"#W+"out2/"#; s#W+"out"#W+"out2"#' full.py; . v/bin/activate; date -u; python full.py 2>&1 | tail -4; ls out2 | wc -l; date -u
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/w/nb_src.py",
 "content": "#%% md\n# Reproducing Karimi-Rouzbahani & McGonigal (2025) from OpenNeuro ds004100\n\n**Paper.** Karimi-Rouzbahani H, McGonigal A (2025), \"Directionality of neural activity in and out of the seizure onset zone in focal epilepsy\", Network Neuroscience, [doi:10.1162/netn_a_00454](https://doi.org/10.1162/netn_a_00454).\n\n**Dataset.** OpenNeuro ds004100, the HUP intracranial EEG dataset, snapshot **1.1.3** ([doi:10.18112/openneuro.ds004100.v1.1.3](https://doi.org/10.18112/openneuro.ds004100.v1.1.3)). It is the version the paper cites and also the newest published one. Every file is streamed from the snapshot's pinned addresses.\n\n**Claims file.** `claims/karimi-rouzbahani-2025.yaml`, written from the full text on PubMed Central (PMC12226147), the supplement (Table S1, Text S1, Figures S1 to S5) and the authors' code at commit 0ffc3fb. The numbers printed inside Figures 3 to 6 were not available to its writer.\n\n**Outside inputs.** The Harvard-Oxford subcortical atlas (from TemplateFlow, pinned by object version) labels the tissue at each contact, as the paper's method asks. Public code was read to rewrite the measures: PySpi v1.1.0, cdt 0.5.23, spectral_connectivity 1.1.2, the Brain Connectivity Toolbox (BCT) and bayesFactor.\n\n**The idea.** In each 2 s epoch, 13 directed connectivity measures give a contact by contact matrix. Node metrics of that matrix (in strength, out strength and four others) are compared between the seizure onset zone (SOZ) and other contacts. The paper reports that the SOZ receives more between seizures (\"sink\") and sends more during them (\"source\").\n\n**Readings.** The claims file names details the paper leaves open. They are written below as:\n- O1, the direction of the matrices of DTF, DCOH, PDCOH and SGC. (a) in strength is what a contact receives, as the Methods define it; (b) PySpi's output of the time, which is the transpose for these four, is used unchanged, so in and out are exchanged.\n- O2, lengths for shortest paths. (a) 1/weight; (b) the weights themselves.\n- O3, first passage time. (a) from the contact; (b) to the contact.\n- O4, the patient with 30 or more SOZ contacts. (a) all are kept and the patient has no non-SOZ contact; (b) 30 random contacts.\n\nReading (a) is the main one throughout, as the claims file says. In the tables \"1b\" means reading (b) of O1 with the rest at (a).\n\n**Bayes factors** are written with a sign: \"+\" when the SOZ mean is higher, \"-\" when it is lower. BF > 10 is evidence for a difference, BF < 0.1 for none.\n\n@@CLAIMS_TABLE@@\n\nIds of the files read: every `_ieeg.edf` of the 55 patients with both periods, with their `_channels.tsv`, `_events.tsv`, `_electrodes.tsv` and JSON files, `participants.tsv`, `README` and `CHANGES`.\n\n#%% code\nimport os\nos.environ[\"OPENBLAS_NUM_THREADS\"] = \"1\"      # many small matrices: one linear-algebra thread per process\nos.environ[\"OPENBLAS_L2_SIZE\"] = \"2048\"       # avoids an OpenBLAS crash on some AMD processors\nimport time\nimport warnings\nfrom concurrent.futures import ThreadPoolExecutor\nfrom itertools import product\n\nimport matplotlib.pyplot as plt\nimport numpy as np\nimport pandas as pd\n\nimport pairwise as pw\nimport seeg_flow as sf\nimport study as st\nfrom study import M13, NODE, group_values, higher, tests\n\nwarnings.filterwarnings(\"ignore\", message=\"(Mean of empty|All-NaN|Degrees of freedom|An input array is constant)\")\npd.set_option(\"display.width\", 200, \"display.max_columns\", 40, \"display.max_rows\", 200)\nplt.rcParams.update({\"figure.dpi\": 72, \"axes.spines.top\": False, \"axes.spines.right\": False, \"font.size\": 10})\nBLUE, ORANGE, GREY = \"#0072B2\", \"#D55E00\", \"#888888\"\nT0 = time.time()\n\nfiles = sf.snapshot_files()\nsmall = sf.read_small(files)\nrecs = sf.recordings(files, small)\npeople = sf.tsv(small[\"participants.tsv\"])\npeople[\"sub\"] = people.participant_id.str.strip().str[4:]\npeople = people.set_index(\"sub\")\nperiods = recs.groupby(\"sub\").period.nunique()\nSUBS = list(periods.index[periods == 2])\natlas = sf.load_atlas()\njobs = sf.make_jobs(small, recs, SUBS, atlas)\nprint(len(files), \"files,\", len(recs), \"recordings,\", recs[\"sub\"].nunique(), \"patients,\", len(SUBS), \"with both periods\")\n\n#%% md\nThe next cell is the long one. It reads three 2 s epochs of each recording, computes the 13 measures between all contacts that any draw selects, and the node metrics of each draw of 30 contacts.\n\n#%% code\nOUT = sf.analyse_all(jobs)\nprint(f\"{len(OUT)} patients, {sum(len(o['recs']) for o in OUT.values())} recordings, {time.time() - T0:.0f} s since the start\")\n\n#%% md\n## Data check\n\nWhat was loaded, and the metadata against the values. The sink, source and localisation analyses rest on the contact labels, the seizure times and the signals, so those are checked here.\n\n#%% code sanity\nn = recs.groupby([\"period\", \"sub\"]).size().unstack(0).fillna(0).astype(int)\nprint(\"recordings per period:\", recs.period.value_counts().to_dict(), \"| in the 55 patients:\", recs[recs[\"sub\"].isin(SUBS)].period.value_counts().to_dict())\nprint(\"patients without interictal:\", list(n.index[n.interictal == 0]), \"| without ictal:\", list(n.index[n.ictal == 0]),\n      \"| with one interictal:\", list(n.index[n.interictal == 1]))\np55 = people.loc[SUBS]\nprint(\"implant\", p55.implant.value_counts().to_dict(), \"| outcome S (Engel I), F (Engel II-IV)\", p55.outcome.value_counts().to_dict())\nprint(\"the paper's Table 1: SEEG 35, ECoG 20; Engel I 35, Engel II-IV 20\")\nprint(\"outcome S against Engel class 1:\", bool(((people.outcome == \"S\") == people.engel.str.startswith(\"1\")).all()))\n\nck = pd.DataFrame([dict(c, sub=s, period=r[0], run=r[1]) for s, o in OUT.items() for r, c in zip(o[\"recs\"], o[\"check\"])])\nprint(\"\\nsampling rates (Hz):\", recs.fs.value_counts().to_dict())\nprint(\"JSON duration against the EDF header, largest difference (s):\",\n      round(float((ck.merge(recs, on=[\"sub\", \"period\", \"run\"]).eval(\"duration - n_header_s\")).abs().max()), 3))\nprint(\"channel names equal between channels.tsv and EDF, all recordings:\", bool(ck.labels_match.all()), \"| units in the EDF:\", set(sum(ck.units, [])))\nprint(\"flat contacts in any epoch:\", int(ck.flat.sum()), f\"| median SD per recording {ck.sd.min():.1f} to {ck.sd.max():.1f} uV | largest |value| {ck.peak.max():.0f} uV\")\nprint(f\"spectral factorisations converged: {ck.conv.sum()} of {ck.pairs.sum()} | negative directed information pairs: {ck.neg_di.sum()}\")\n\nict = recs[recs.period == \"ictal\"]\nd = ict.offset - ict.onset\nprint(f\"\\nseizure onset (s): {ict.onset.min():.0f} to {ict.onset.max():.0f} | seizure length (s): {d.min():.1f} to {d.max():.1f}, median {d.median():.1f}, {int((d < 6).sum())} under 6 s (epochs overlap)\")\n\ntab = pd.DataFrame([dict(sub=j[\"sub\"], good_with_xyz=len(j[\"contacts\"]), soz=int(j[\"contacts\"].soz.sum()), grey_10mm=int(j[\"contacts\"][\"pool\"].sum()),\n                         used=len(j[\"draws\"][\"main\"][0]), random=j[\"random\"]) for j in jobs]).set_index(\"sub\")\ntab[\"non_soz_used\"] = tab.used - tab.soz\nprint(\"\\ncontacts per patient:\\n\", tab[[\"good_with_xyz\", \"soz\", \"grey_10mm\", \"used\", \"non_soz_used\"]].describe().loc[[\"min\", \"50%\", \"max\"]].to_string())\nprint(\"patients whose contacts are a random draw:\", int(tab.random.sum()), \"| fewer than 30 contacts:\", int((tab.used < 30).sum()),\n      \"| 30 or more SOZ contacts:\", list(tab.index[tab.soz >= 30]), \"| fewer than 4 non-SOZ:\", tab.non_soz_used[tab.non_soz_used < 4].to_dict())\n\nh = {}\nfor r in ck.itertuples():\n    for e, v in enumerate(r.hash):\n        h.setdefault(v, []).append((r.sub, r.period, r.run, e))\nsame = sorted({tuple((a[0], a[1], a[2]) for a in v) for v in h.values() if len(v) > 1})\nprint(\"\\nrecordings with identical epochs:\", same)\ntw = ck[ck.twins.map(len) > 0]\nprint(\"pairs of contacts with |r| > 0.9999 in all three epochs:\", [(r.sub, r.period, r.run, r.twins) for r in tw.itertuples()])\n\nOUT[\"HUP111\"] = sf.without(OUT[\"HUP111\"], \"ictal\", 4)          # the same recording as run 2, see the finding below\nNREC = {p: sum(len(st.rows_of(o, p)) for o in OUT.values()) for p in (\"interictal\", \"ictal\")}\nprint(\"recordings analysed after leaving out HUP111 ictal run 4:\", NREC)\n\n#%% md\n**Clock and labels.** The events give a seizure onset, and the channel tables name SOZ contacts. If both are right, activity should rise at the marked onset, and first or most in SOZ contacts. The cell reads 30 s on each side of the onset in each patient's first seizure and computes the line length (mean absolute step between samples) per second.\n\n#%% code sanity\ndef around_onset(s):\n    r = recs[(recs[\"sub\"] == s) & (recs.period == \"ictal\")].iloc[0].to_dict()\n    j = jobs[SUBS.index(s)][\"contacts\"]\n    hd = sf.edf_header(r[\"url\"])\n    t = int(round(r[\"onset\"]))\n    x = sf.read_edf(r[\"url\"], hd, t - 30, t + 30)[j[\"index\"]]\n    L = np.abs(np.diff(x.reshape(len(x), 60, -1), axis=2)).mean(2)\n    L = L / np.median(L[:, :25], 1, keepdims=True)              # relative to the contact's own baseline\n    return np.median(L[j.soz], 0), np.median(L[~j.soz], 0)\n\nwith ThreadPoolExecutor(4) as ex:\n    LL = np.array(list(ex.map(around_onset, SUBS)))             # patients, group, second\npre, post = LL[:, :, 20:28].mean(2), LL[:, :, 30:50].mean(2)\nprint(\"median over patients of the line length relative to baseline\")\nprint(f\"  10 to 2 s before onset: SOZ {np.median(pre[:, 0]):.2f}, other {np.median(pre[:, 1]):.2f}\")\nprint(f\"  0 to 20 s after onset:  SOZ {np.median(post[:, 0]):.2f}, other {np.median(post[:, 1]):.2f}\")\nup = post[:, 0] > pre[:, 0]\nprint(f\"SOZ rises after the onset in {up.sum()} of {len(SUBS)} patients; more than the other contacts in {(post[:, 0] > post[:, 1]).sum()}\")\nprint(\"no rise in:\", [s for s, u in zip(SUBS, up) if not u])\nfig, ax = plt.subplots(figsize=(7, 3.2))\ntt = np.arange(-30, 30) + .5\nfor g, c, l in ((0, ORANGE, \"SOZ\"), (1, BLUE, \"other contacts\")):\n    q = np.percentile(LL[:, g], [25, 50, 75], axis=0)\n    ax.fill_between(tt, q[0], q[2], color=c, alpha=.2)\n    ax.plot(tt, q[1], color=c, label=l)\nax.axvline(0, color=\"k\", lw=1, ls=\"--\")\nax.set(xlabel=\"time from the marked onset (s)\", ylabel=\"line length / baseline\", title=\"Activity rises at the marked onset, more in SOZ contacts\\n(median and quartiles of 55 patients, first seizure)\")\nax.legend(frameon=False)\nplt.show()\nprint(f\"range drawn: {np.percentile(LL, 25, axis=0).min():.2f} to {np.percentile(LL, 75, axis=0).max():.2f}\")\n\n#%% md\n@@MD:sanity@@\n\n**Direction of each measure.** In 20 simulated pairs, signal 0 drives signal 1 with a delay of two samples. `W[0,1]` should then exceed `W[1,0]` for a measure of influence stored as (source, target). This matters for O1.\n\n#%% code sanity\nrng = np.random.default_rng(sf.seed(\"fig3a-sink-five-measures\", 2))\nsim = []\nfor _ in range(20):\n    e = rng.normal(size=(2, 612))\n    x = e.copy()\n    for k in range(2, 612):\n        x[0, k] = .5 * x[0, k - 1] + e[0, k]\n        x[1, k] = .5 * x[1, k - 1] + .6 * x[0, k - 2] + e[1, k]\n    M = pw.all_measures(x[:, 100:])[0]\n    sim.append([(M[m][0, 1], M[m][1, 0]) for m in M13 if m in M])\nsim = np.array(sim)\nsm = [m for m in M13 if m in M]\nprint(pd.DataFrame({\"W[0,1]\": sim[:, :, 0].mean(0), \"W[1,0]\": sim[:, :, 1].mean(0), \"share W[0,1] larger\": (sim[:, :, 0] > sim[:, :, 1]).mean(0)}, index=sm).round(3).to_string())\nprint(\"CCE is an entropy of the target, so it is lower where there is influence. GD needs more than two contacts and is left out.\")\n\n#%% md\n## Problems found in the data\n\n### One seizure of HUP111 is deposited twice\n\n#%% code finding-hup111-duplicate\nq = recs[(recs[\"sub\"] == \"HUP111\") & (recs.period == \"ictal\")].set_index(\"run\")\nprint(q[[\"duration\", \"onset\", \"offset\", \"size\"]].to_string())\nX = {k: sf.read_edf(q.url[k], sf.edf_header(q.url[k]), 0, int(q.duration[k] + .5)) for k in (2, 4, 5)}\nfor a, b in ((2, 4), (2, 5)):\n    print(f\"run {a} against run {b}: {X[a].shape[0]} channels, {X[a].shape[1]} samples, largest difference {np.abs(X[a] - X[b]).max():.1f} uV, identical samples {(X[a] == X[b]).mean():.1%}\")\nfs = int(q.fs[2])\nk = slice(118 * fs, 124 * fs)\nc = int(jobs[SUBS.index(\"HUP111\")][\"contacts\"].query(\"soz\")[\"index\"].iloc[0])\nname = sf.edf_header(q.url[2])[\"labels\"][c]\nfig, ax = plt.subplots(2, 1, figsize=(8, 4), sharex=True, sharey=True)\nfor a, b in zip(ax, (4, 5)):\n    a.plot(np.arange(k.start, k.stop) / fs, X[2][c, k], color=ORANGE, lw=3, alpha=.6, label=\"run 2\")\n    a.plot(np.arange(k.start, k.stop) / fs, X[b][c, k], color=\"k\", lw=.8, label=f\"run {b}\")\n    a.set_ylabel(\"uV\")\n    a.set_title(f\"run 2 and run {b}, contact {name}: largest difference {np.abs(X[2] - X[b]).max():.0f} uV over all channels\" + (\" (one recording)\" if b == 4 else \" (reference: two recordings)\"), fontsize=10)\n    a.legend(frameon=False, loc=\"upper left\", ncol=2)\nax[1].set_xlabel(\"time in the file (s); seizure onset marked at 120 s\")\nplt.tight_layout(); plt.show()\ndel X\n\n#%% md\n### Two contacts of HUP133 carry one signal in every seizure\n\n#%% code finding-hup133-twin\nfig, ax = plt.subplots(1, 2, figsize=(9, 3))\nfor r in recs[recs[\"sub\"] == \"HUP133\"].sort_values([\"period\", \"run\"]).to_dict(\"records\"):\n    hd = sf.edf_header(r[\"url\"])\n    t = int(r[\"onset\"]) if r[\"period\"] == \"ictal\" else 60\n    x = sf.read_edf(r[\"url\"], hd, t, t + 10)\n    i, j, l = (hd[\"labels\"].index(v) for v in (\"LB1\", \"LB2\", \"LB3\"))\n    s = sf.tsv(small[r[\"base\"] + \"_channels.tsv\"]).set_index(\"name\").loc[[\"LB1\", \"LB2\"], [\"status\", \"status_description\"]]\n    print(f\"{r['period']} run {r['run']}: LB1 and LB2 r = {np.corrcoef(x[i], x[j])[0, 1]:.6f}, largest difference {np.abs(x[i] - x[j]).max():.1f} uV, SD {x[i].std():.0f} uV | LB2 and LB3 r = {np.corrcoef(x[j], x[l])[0, 1]:.3f} | status {s.status.tolist()} {s.status_description.tolist()}\")\n    if r[\"run\"] == 1:\n        a = ax[0 if r[\"period\"] == \"ictal\" else 1]\n        n = int(3 * r[\"fs\"])\n        a.plot(np.arange(n) / r[\"fs\"], x[i, :n], color=ORANGE, lw=3, alpha=.6, label=\"LB1\")\n        a.plot(np.arange(n) / r[\"fs\"], x[j, :n], color=\"k\", lw=.8, label=\"LB2\")\n        a.set(title=f\"HUP133 {r['period']} run 1\" + (\": one signal\" if r[\"period\"] == \"ictal\" else \" (reference)\"), xlabel=\"time (s)\", ylabel=\"uV\")\n        a.legend(frameon=False, ncol=2)\nplt.tight_layout(); plt.show()\n\n#%% md\n### One recording of HUP180 lists two SOZ contacts where the others list eight\n\n#%% code finding-hup180-soz\nq = recs[recs[\"sub\"] == \"HUP180\"].sort_values([\"period\", \"run\"])\nL = {f\"{r.period} {r.run}\": sf.tsv(small[r.base + \"_channels.tsv\"]).set_index(\"name\").status_description.astype(str).str.contains(\"soz\") for r in q.itertuples()}\nL = pd.DataFrame(L)\nL = L[L.any(axis=1)].astype(int)\nprint(L.to_string())\nprint(\"SOZ contacts listed:\", L.sum().to_dict())\nprint(\"CHANGES:\", [l.strip() for l in small[\"CHANGES\"].decode(\"utf-8-sig\").splitlines() if \"soz\" in l.lower() or \"1.1.3\" in l])\nothers = {}\nfor s, g in recs.groupby(\"sub\"):\n    k = {tuple(sorted(c.name[c.status_description.astype(str).str.contains(\"soz\")])) for c in (sf.tsv(small[b + \"_channels.tsv\"]) for b in g.base)}\n    if len(k) > 1:\n        others[s] = len(k)\nprint(\"patients whose recordings disagree on the SOZ contacts:\", others)\nfig, ax = plt.subplots(figsize=(5, 3))\nax.imshow(L.T, cmap=\"Greys\", vmin=0, vmax=1.4, aspect=\"auto\")\nax.set_xticks(range(len(L)), L.index, rotation=60)\nax.set_yticks(range(L.shape[1]), L.columns)\nax.set_title(\"HUP180: contacts marked SOZ (dark), by file\")\nplt.show()\n\n#%% md\n### Smaller problems in the metadata\n\n#%% code finding-metadata\nfolders = {n[4:10] for n in files if n.startswith(\"sub-\")}\nreadme = small[\"README\"].decode(\"utf-8-sig\")\nprint(\"patients listed in participants.tsv:\", len(people), \"| with a folder:\", len(folders), \"| listed without any file:\", sorted(set(people.index) - folders))\nprint(\"README:\", [l.strip()[:160] for l in readme.splitlines() if \"58\" in l])\nprint(\"participant_id with stray spaces:\", [v for v in people.participant_id if v != v.strip()])\nimport json\ncs = [n for n in files if n.endswith(\"coordsystem.json\")]\nu = pd.Series([(json.loads(small[n].decode(\"utf-8-sig\")).get(\"iEEGCoordinateSystem\"), json.loads(small[n].decode(\"utf-8-sig\")).get(\"iEEGCoordinateUnits\")) for n in cs]).value_counts()\nxyz = pd.concat([sf.tsv(small[n])[[\"x\", \"y\", \"z\"]] for n in files if n.endswith(\"electrodes.tsv\")])\nprint(\"coordsystem.json states:\", u.to_dict(), \"| electrode coordinates range\", float(np.nanmin(xyz)), \"to\", float(np.nanmax(xyz)))\nprint(\"README on coordinates:\", [l.strip()[:200] for l in readme.splitlines() if \"MNI\" in l])\nmiss = {}\nfor s in sorted(folders):\n    g = recs[recs[\"sub\"] == s].iloc[0]\n    c = sf.tsv(small[g.base + \"_channels.tsv\"])\n    e = sf.tsv(small[[n for n in small if n.startswith(f\"sub-{s}/\") and n.endswith(\"electrodes.tsv\")][0]])\n    d = c[c.status == \"good\"].merge(e[[\"name\", \"x\"]], on=\"name\", how=\"left\")\n    miss[s] = (int(d.x.notna().sum()), len(d))\nprint(\"patients with coordinates for under 70% of good contacts:\", {s: f\"{a} of {b}\" for s, (a, b) in miss.items() if a < .7 * b})\n# No plot: each line above shows its problem.\n\n#%% md\n## Tools for the tests\n\nEach claim has a function that applies its criterion to one reading and one seed, and returns the outcome and the numbers behind it. The contact draws are one random step shared by all claims, seeded from the first claim. The tables below repeat them under the other four seeds.\n\n#%% code\nRP, PP, NP = \"reproduced\", \"partially_reproduced\", \"not_reproduced\"\nOUTCOME, SEEDS = {}, range(5)\nstep = lambda s: sf.SEED_STEPS[s]\nlabel = lambda r: \"main (all a)\" if r == \"\" else \" \".join(c + \"b\" for c in r)\ncombos = lambda letters: [\"\".join(c for c, on in zip(letters, f) if on) for f in sorted(product((0, 1), repeat=len(letters)), key=lambda f: (sum(f), [-v for v in f]))]\nsig = lambda b, d: (\"%.3g\" % b if b < 1e4 else \"%.0e\" % b) + (\"+\" if d > 0 else \"-\")\n_cache = {}\n\n\ndef G(period, metric, reading=\"\", s=0, epoch=None):\n    k = (period, metric, reading, s, epoch)\n    if k not in _cache:\n        V = group_values(OUT, period, metric, reading, step(s), epoch)\n        _cache[k] = V, tests(V)\n    return _cache[k]\n\n\ndef judge(claim, f, readings, decide=\"\", seeds=SEEDS):\n    \"\"\"Apply f(reading, seed index) -> (outcome, text); print all; keep the outcome of the deciding reading.\"\"\"\n    print(\"criterion applied to each reading (claim's own seed):\")\n    for r in readings:\n        o, t = f(r, 0)\n        print(f\"  {label(r):14s} {o:21s} {t}\")\n    five = [f(decide, s) for s in seeds]\n    print(\"five seeds, deciding reading:\")\n    for s, (o, t) in zip(seeds, five):\n        print(f\"  seed +{step(s):<5d} {o:21s} {t}\")\n    OUTCOME[claim] = dict(outcome=five[0][0], seed_sensitive=len({o for o, _ in five}) > 1, readings={label(r): f(r, 0)[0] for r in readings})\n    print(\"OUTCOME\", claim, OUTCOME[claim][\"outcome\"], \"| seed sensitive:\", OUTCOME[claim][\"seed_sensitive\"])\n\n\ndef bf_table(period, metric, readings, paired=True, epoch=None):\n    \"\"\"Signed BF of all measures by reading, the paired variant, the difference, and patients with SOZ higher.\"\"\"\n    V, t = G(period, metric, \"\", 0, epoch)\n    d = {label(r): [sig(*v) for v in G(period, metric, r, 0, epoch)[1][[\"BF\", \"diff\"]].to_numpy()] for r in readings}\n    if paired:\n        d[\"paired, main\"] = [sig(*v) for v in tests(V, True)[[\"BF\", \"diff\"]].to_numpy()]\n    d[\"diff main\"] = t[\"diff\"].round(3).tolist()\n    d[\"SOZ higher in\"] = [f\"{int((V[:, 0, m] > V[:, 1, m]).sum())}/{t.n.iloc[m]}\" for m in range(len(t))]\n    T = pd.DataFrame(d, index=t.index)\n    print(f\"{period}, {metric}: signed BF per measure (last three rows: variants of the measure)\")\n    print(T.to_string())\n\n\ndef strips(ax, period, metric, reading, title, named=(), epoch=None):\n    \"\"\"One dot per patient: SOZ minus non-SOZ; bar the mean; BF above.\"\"\"\n    V, t = G(period, metric, reading, 0, epoch)\n    j = np.random.default_rng(0).uniform(-.25, .25, len(V))\n    for m, k in enumerate(M13):\n        y = V[:, 0, m] - V[:, 1, m]\n        b, d = t.BF[k], t[\"diff\"][k]\n        c = GREY if not b > 10 else (ORANGE if d > 0 else BLUE)\n        ax.plot(m + j, y, \".\", color=c, ms=4, alpha=.6)\n        ax.plot([m - .35, m + .35], [d, d], color=\"k\", lw=2)\n        ax.text(m, 1.04, \"%.2g\" % b if b < 1000 else \">1000\", ha=\"center\", fontsize=8, color=c if b > 10 else \"k\")\n    ax.axhline(0, color=\"k\", lw=.6)\n    ax.set_xticks(range(13), [(\"*\" if k in named else \"\") + k for k in M13], rotation=45, ha=\"right\")\n    ax.set_ylim(-1.05, 1.15)\n    ax.set_title(title, fontsize=10)\n    ax.set_ylabel(\"SOZ minus non-SOZ\")\n\n\ndef strip_pair(period, metric, readings, titles, named, sup):\n    fig, ax = plt.subplots(len(readings), 1, figsize=(8.5, 2.9 * len(readings)), squeeze=False)\n    for a, r, t in zip(ax[:, 0], readings, titles):\n        strips(a, period, metric, r, t, named)\n    fig.suptitle(sup + \"\\none dot per patient, bar = mean, number = BF; orange SOZ higher, blue lower (BF > 10); * named by the paper\", fontsize=10)\n    plt.tight_layout(); plt.show()\n    v = [G(period, metric, r)[0][:, :, :13] for r in readings]\n    print(\"range of the dots:\", \" | \".join(f\"{np.nanmin(x[:, 0] - x[:, 1]):.2f} to {np.nanmax(x[:, 0] - x[:, 1]):.2f}\" for x in v), \"(axis -1.05 to 1.15, none outside)\")\n\n\nR14, O1T = combos(\"14\"), [\"O1 (a): in strength is what the contact receives (main)\", \"O1 (b): PySpi's transposed output used unchanged\"]\nSINK5, SEVEN = [\"ANM\", \"DI\", \"DTF\", \"DCOH\", \"PDCOH\"], [\"IGCI\", \"RECI\", \"CCE\", \"GD\", \"PSI\", \"SGC\", \"LMFIT\"]\n\n#%% md\n## Figure 3A: interictal in strength\n\n@@Q:fig3a-sink-five-measures@@\n\n#%% code claim:fig3a-sink-five-measures\ndef f(r, s):\n    hi, _ = higher(G(\"interictal\", \"in\", r, s)[1])\n    k = [m for m in SINK5 if m in hi]\n    return RP if len(k) == 5 else PP if len(k) >= 3 else NP, f\"{len(k)} of 5: {k}; BF \" + \", \".join(f\"{m} {sig(*G('interictal', 'in', r, s)[1].loc[m, ['BF', 'diff']])}\" for m in SINK5)\n\nbf_table(\"interictal\", \"in\", R14)\njudge(\"fig3a-sink-five-measures\", f, R14)\nstrip_pair(\"interictal\", \"in\", [\"\", \"1\"], O1T, SINK5, \"Interictal in strength\")\n\n#%% md\n@@R:fig3a-sink-five-measures@@\n\n@@Q:fig3a-cds-opposite@@\n\n#%% code claim:fig3a-cds-opposite\ndef f(r, s):\n    _, lo = higher(G(\"interictal\", \"in\", r, s)[1])\n    return (RP if lo == [\"CDS\"] else PP if \"CDS\" in lo else NP), f\"measures with non-SOZ higher: {lo}, CDS BF {sig(*G('interictal', 'in', r, s)[1].loc['CDS', ['BF', 'diff']])}\"\n\njudge(\"fig3a-cds-opposite\", f, R14)\nV, t = G(\"interictal\", \"in\")\nprint(\"without the 1/|value| conversion: BF\", sig(*t.loc[\"CDS_raw\", [\"BF\", \"diff\"]]), \"| with it: BF\", sig(*t.loc[\"CDS\", [\"BF\", \"diff\"]]))\nfig, ax = plt.subplots(1, 2, figsize=(7, 3), sharey=True)\nfor a, k in zip(ax, (\"CDS\", \"CDS_raw\")):\n    m = sf.MEASURES.index(k)\n    a.plot([0, 1], V[:, :, m].T, color=GREY, lw=.5, alpha=.6)\n    a.plot([0, 1], np.nanmean(V[:, :, m], 0), color=\"k\", lw=3, marker=\"o\")\n    a.set_xticks([0, 1], [\"SOZ\", \"non-SOZ\"])\n    a.set_title({\"CDS\": \"CDS as the code uses it, 1/|value|\", \"CDS_raw\": \"CDS without the conversion\"}[k] + f\"\\nBF {sig(*t.loc[k, ['BF', 'diff']])}\", fontsize=10)\n    print(k, f\"range drawn {np.nanmin(V[:, :, m]):.2f} to {np.nanmax(V[:, :, m]):.2f}\")\nax[0].set_ylabel(\"interictal in strength (rescaled 0 to 1)\")\nplt.tight_layout(); plt.show()\n\n#%% md\n@@R:fig3a-cds-opposite@@\n\n@@Q:fig3a-seven-insufficient@@\n\n#%% code claim:fig3a-seven-insufficient\ndef absent(period, metric, names):\n    def f(r, s):\n        t = G(period, metric, r, s)[1].loc[names]\n        ev = [f\"{m} {sig(*t.loc[m, ['BF', 'diff']])}\" for m in names if t.BF[m] > 10]\n        return NP if ev else RP, f\"BF > 10: {ev}; BF < 0.1: {[m for m in names if t.BF[m] < .1]}\"\n    return f\n\njudge(\"fig3a-seven-insufficient\", absent(\"interictal\", \"in\", SEVEN), R14)\nV, t = G(\"interictal\", \"in\")\npt = tests(V, True)\nprint(\"\\nsize of each difference (SOZ minus non-SOZ, 0 to 1 scale) and the paired variant\")\nprint(pd.DataFrame({\"diff\": t[\"diff\"].round(3), \"BF\": t.BF.map(\"{:.3g}\".format), \"BF paired\": pt.BF.map(\"{:.3g}\".format)}).loc[SEVEN].to_string())\n\n\ndef forest_plot(period, metric, names, title):\n    fig, ax = plt.subplots(figsize=(6.5, .32 * len(names) + 1.3))\n    V, t = G(period, metric)\n    for i, k in enumerate(names):\n        m = sf.MEASURES.index(k)\n        v = V[:, 0, m] - V[:, 1, m]\n        v = v[np.isfinite(v)]\n        se = np.sqrt(np.nanvar(V[:, 0, m], ddof=1) / len(v) + np.nanvar(V[:, 1, m], ddof=1) / len(v))\n        c = GREY if t.BF[k] <= 10 else ORANGE if v.mean() > 0 else BLUE\n        ax.errorbar(v.mean(), i, xerr=1.96 * se, fmt=\"o\", color=c, capsize=3)\n        ax.text(1.02, i, f\"BF {t.BF[k]:.3g}\", transform=ax.get_yaxis_transform(), va=\"center\", fontsize=9)\n    ax.axvline(0, color=\"k\", lw=.6)\n    ax.set_yticks(range(len(names)), names)\n    ax.invert_yaxis()\n    ax.set(xlabel=\"SOZ minus non-SOZ (mean, 95% interval of an unpaired comparison)\")\n    ax.set_title(title, fontsize=10)\n    plt.tight_layout(); plt.show()\n\nforest_plot(\"interictal\", \"in\", SEVEN, \"The seven measures without evidence in the paper\\n(grey: BF between 0.1 and 10, as the paper reports for all)\")\n\n#%% md\n@@R:fig3a-seven-insufficient@@\n\n## Figure 3B: ictal out strength\n\n@@Q:fig3b-source-anm-sgc@@\n\n#%% code claim:fig3b-source-anm-sgc\ndef f(r, s):\n    t = G(\"ictal\", \"out\", r, s)[1]\n    k = [m for m in (\"ANM\", \"SGC\") if m in higher(t)[0]]\n    return {2: RP, 1: PP, 0: NP}[len(k)], f\"{k}; BF ANM {sig(*t.loc['ANM', ['BF', 'diff']])}, SGC {sig(*t.loc['SGC', ['BF', 'diff']])}\"\n\nbf_table(\"ictal\", \"out\", R14)\njudge(\"fig3b-source-anm-sgc\", f, R14)\nstrip_pair(\"ictal\", \"out\", [\"\", \"1\"], [x.replace(\"in strength is what the contact receives\", \"out strength is what the contact sends\") for x in O1T], [\"ANM\", \"SGC\"], \"Ictal out strength\")\n\n#%% md\n@@R:fig3b-source-anm-sgc@@\n\n@@Q:fig3b-eleven-insufficient@@\n\n#%% code claim:fig3b-eleven-insufficient\nELEVEN = [m for m in M13 if m not in (\"ANM\", \"SGC\")]\njudge(\"fig3b-eleven-insufficient\", absent(\"ictal\", \"out\", ELEVEN), R14)\nV, t = G(\"ictal\", \"out\")\npt = tests(V, True)\nprint(pd.DataFrame({\"diff\": t[\"diff\"].round(3), \"BF\": t.BF.map(\"{:.3g}\".format), \"BF paired\": pt.BF.map(\"{:.3g}\".format)}).loc[ELEVEN].to_string())\nprint(\"against the source hypothesis (BF > 10, non-SOZ higher):\", [m for m in ELEVEN if m in higher(t)[1]])\nforest_plot(\"ictal\", \"out\", ELEVEN, \"The eleven measures without evidence in the paper\\n(grey: BF between 0.1 and 10, as the paper reports for all)\")\n\n#%% md\n@@R:fig3b-eleven-insufficient@@\n\n@@Q:fig3-anm-supports-both@@\n\n#%% code claim:fig3-anm-supports-both\ndef f(r, s):\n    a, b = higher(G(\"interictal\", \"in\", r, s)[1])[0], higher(G(\"ictal\", \"out\", r, s)[1])[0]\n    k = [m for m in M13 if m in a and m in b]\n    return (RP if k == [\"ANM\"] else PP if \"ANM\" in k else NP), f\"both hypotheses: {k}\"\n\njudge(\"fig3-anm-supports-both\", f, R14)\nfig, ax = plt.subplots(1, 2, figsize=(9, 4), sharex=True, sharey=True)\nfor a, r, ti in zip(ax, (\"\", \"1\"), (\"O1 (a), main\", \"O1 (b)\")):\n    x, y = (G(p, k, r)[1].loc[M13] for p, k in ((\"interictal\", \"in\"), (\"ictal\", \"out\")))\n    u, v = (np.clip(np.log10(z.BF) * np.sign(z[\"diff\"]), -6, 6) for z in (x, y))\n    for m in M13:\n        c = ORANGE if (x.BF[m] > 10 and y.BF[m] > 10 and x[\"diff\"][m] > 0 and y[\"diff\"][m] > 0) else GREY\n        a.plot(u[m], v[m], \"o\", color=c)\n        a.annotate(m, (u[m], v[m]), xytext=(4, 3), textcoords=\"offset points\", fontsize=8)\n    a.axvline(1, ls=\"--\", lw=.8, color=\"k\"); a.axhline(1, ls=\"--\", lw=.8, color=\"k\")\n    a.set(title=ti, xlabel=\"sink: interictal in strength,\\nlog10 BF with the sign of SOZ minus non-SOZ\")\nax[0].set_ylabel(\"source: ictal out strength,\\nsigned log10 BF\")\nfig.suptitle(\"Measures in the upper right (beyond the lines, BF > 10) support both hypotheses; values clipped at 6\", fontsize=10)\nplt.tight_layout(); plt.show()\nprint(\"values clipped at 6:\", sum(int((G(p, k, r)[1].loc[M13].BF > 1e6).sum()) for r in (\"\", \"1\") for p, k in ((\"interictal\", \"in\"), (\"ictal\", \"out\"))), \"of 52\")\n\n#%% md\n@@R:fig3-anm-supports-both@@\n\n## Supplementary Figures S1 to S3\n\n@@Q:figs1-engel-groups-similar@@\n\n#%% code claim:figs1-engel-groups-similar\ngood = (people.loc[SUBS].outcome == \"S\").to_numpy()\nEIGHT = [(\"interictal\", \"in\", m) for m in (\"ANM\", \"CDS\", \"DI\", \"DTF\", \"DCOH\", \"PDCOH\")] + [(\"ictal\", \"out\", m) for m in (\"ANM\", \"SGC\")]\n\n\ndef groups(r, s):\n    return {(p, k, g): tests(G(p, k, r, s)[0][w]) for p, k in ((\"interictal\", \"in\"), (\"ictal\", \"out\")) for g, w in ((\"I\", good), (\"II-IV\", ~good))}\n\n\ndef f(r, s):\n    t = groups(r, s)\n    same = [f\"{p} {m}\" for p, k, m in EIGHT if t[p, k, \"I\"][\"diff\"][m] * t[p, k, \"II-IV\"][\"diff\"][m] > 0]\n    clash = [f\"{p} {m}\" for p, k in ((\"interictal\", \"in\"), (\"ictal\", \"out\")) for m in M13\n             if t[p, k, \"I\"].BF[m] > 10 and t[p, k, \"II-IV\"].BF[m] > 10 and t[p, k, \"I\"][\"diff\"][m] * t[p, k, \"II-IV\"][\"diff\"][m] < 0]\n    a, b = len(same) >= 7, not clash\n    return (RP if a and b else PP if a or b else NP), f\"same sign {len(same)} of 8, contradictions {clash}\"\n\n\nt = groups(\"\", 0)\nprint(\"patients:\", int(good.sum()), \"Engel I,\", int((~good).sum()), \"Engel II-IV\")\nfor p, k in ((\"interictal\", \"in\"), (\"ictal\", \"out\")):\n    print(f\"\\n{p} {k} strength, signed BF and difference\")\n    print(pd.DataFrame({f\"{g} {c}\": ([sig(*v) for v in t[p, k, g].loc[M13, [\"BF\", \"diff\"]].to_numpy()] if c == \"BF\" else t[p, k, g].loc[M13, \"diff\"].round(3)) for g in (\"I\", \"II-IV\") for c in (\"BF\", \"diff\")}, index=M13).to_string())\njudge(\"figs1-engel-groups-similar\", f, R14)\nfig, ax = plt.subplots(1, 2, figsize=(9, 4))\nfor a, (p, k) in zip(ax, ((\"interictal\", \"in\"), (\"ictal\", \"out\"))):\n    x, y = t[p, k, \"I\"].loc[M13, \"diff\"], t[p, k, \"II-IV\"].loc[M13, \"diff\"]\n    for m in M13:\n        named = (p, k, m) in EIGHT\n        a.plot(x[m], y[m], \"o\", color=ORANGE if named else GREY)\n        a.annotate(m, (x[m], y[m]), xytext=(4, 3), textcoords=\"offset points\", fontsize=8)\n    l = 1.15 * max(x.abs().max(), y.abs().max())\n    a.plot([-l, l], [-l, l], color=\"k\", lw=.6, ls=\"--\"); a.axhline(0, lw=.6, color=\"k\"); a.axvline(0, lw=.6, color=\"k\")\n    a.set(xlabel=\"Engel I, SOZ minus non-SOZ\", ylabel=\"Engel II-IV, SOZ minus non-SOZ\")\n    a.set_title(f\"{p} {k} strength (orange: the paper's effects)\", fontsize=10)\nplt.tight_layout(); plt.show()\n\n#%% md\n@@R:figs1-engel-groups-similar@@\n\n@@Q:figs2-in-strength-stable@@\n\n#%% code claim:figs2-in-strength-stable\nSIX = {\"ANM\": 1, \"DI\": 1, \"DTF\": 1, \"DCOH\": 1, \"PDCOH\": 1, \"CDS\": -1}\nEP = [\"early\", \"mid\", \"late\"]\n\n\ndef f(r, s):\n    t = [G(\"interictal\", \"in\", r, s, e)[1] for e in range(3)]\n    full = [m for m, d in SIX.items() if all(x.BF[m] > 10 and x[\"diff\"][m] * d > 0 for x in t)]\n    way = [m for m, d in SIX.items() if all(x[\"diff\"][m] * d > 0 for x in t)]\n    return (RP if len(full) >= 5 else PP if len(way) == 6 else NP), f\"BF > 10 in all three epochs: {full}; stated direction in all three: {way}\"\n\n\ndef epoch_table(period, metric, readings):\n    print(f\"{period} {metric} strength by epoch, signed BF\")\n    print(pd.DataFrame({f\"{label(r)} {EP[e]}\": [sig(*v) for v in G(period, metric, r, 0, e)[1].loc[M13, [\"BF\", \"diff\"]].to_numpy()] for r in readings for e in range(3)}, index=M13).to_string())\n\n\ndef epoch_plot(period, metric, named):\n    fig, ax = plt.subplots(1, 2, figsize=(10, 3.4), sharey=True)\n    for a, r, ti in zip(ax, (\"\", \"1\"), (\"O1 (a), main\", \"O1 (b)\")):\n        for e, mk in zip(range(3), \"osD\"):\n            t = G(period, metric, r, 0, e)[1].loc[M13]\n            a.scatter(np.arange(13) + .2 * (e - 1), t[\"diff\"], marker=mk, s=28, c=[ORANGE if b > 10 and d > 0 else BLUE if b > 10 else \"#cccccc\" for b, d in zip(t.BF, t[\"diff\"])], edgecolors=\"k\", linewidths=.4, label=EP[e])\n        a.axhline(0, color=\"k\", lw=.6)\n        a.set_xticks(range(13), [(\"*\" if m in named else \"\") + m for m in M13], rotation=45, ha=\"right\")\n        a.set_title(ti, fontsize=10)\n    ax[0].set_ylabel(\"SOZ minus non-SOZ (mean)\")\n    ax[1].legend(frameon=False, fontsize=8)\n    fig.suptitle(f\"{period} {metric} strength by epoch: orange SOZ higher, blue lower (BF > 10), grey BF below 10; * the paper's effects\", fontsize=10)\n    plt.tight_layout(); plt.show()\n\n\nepoch_table(\"interictal\", \"in\", [\"\", \"1\"])\njudge(\"figs2-in-strength-stable\", f, R14)\nepoch_plot(\"interictal\", \"in\", SIX)\n\n#%% md\n@@R:figs2-in-strength-stable@@\n\n@@Q:figs2-out-strength-stable@@\n\n#%% code claim:figs2-out-strength-stable\ndef f(r, s):\n    t = [G(\"ictal\", \"out\", r, s, e)[1] for e in range(3)]\n    n = sum(x.BF[\"SGC\"] > 10 and x[\"diff\"][\"SGC\"] > 0 for x in t)\n    anm, sgc = all(x[\"diff\"][\"ANM\"] > 0 for x in t), all(x[\"diff\"][\"SGC\"] > 0 for x in t)\n    return (RP if n == 3 and anm else PP if anm and sgc and n in (1, 2) else NP), f\"SGC BF {[sig(*x.loc['SGC', ['BF', 'diff']]) for x in t]}, ANM BF {[sig(*x.loc['ANM', ['BF', 'diff']]) for x in t]}\"\n\nepoch_table(\"ictal\", \"out\", [\"\", \"1\"])\njudge(\"figs2-out-strength-stable\", f, R14)\nepoch_plot(\"ictal\", \"out\", [\"ANM\", \"SGC\"])\na = G(\"ictal\", \"out\")[1].loc[M13, \"diff\"]\nprint(\"correlation over measures of each epoch's differences with the average over epochs:\", [round(float(np.corrcoef(a, G(\"ictal\", \"out\", \"\", 0, e)[1].loc[M13, \"diff\"])[0, 1]), 2) for e in range(3)])\n\n#%% md\n@@R:figs2-out-strength-stable@@\n\n@@Q:figs3-interictal-out-strength@@\n\n#%% code claim:figs3-interictal-out-strength\ndef f(r, s):\n    hi, lo = higher(G(\"interictal\", \"out\", r, s)[1])\n    k = [(\"CDS\" in lo), (\"ANM\" in hi), (\"SGC\" in hi)]\n    return (RP if all(k) and lo == [\"CDS\"] else PP if sum(k) >= 2 else NP), f\"SOZ higher: {hi}; non-SOZ higher: {lo}\"\n\nbf_table(\"interictal\", \"out\", R14)\njudge(\"figs3-interictal-out-strength\", f, R14)\nstrip_pair(\"interictal\", \"out\", [\"\", \"1\"], [x.replace(\"in strength is what the contact receives\", \"out strength is what the contact sends\") for x in O1T], [\"CDS\", \"ANM\", \"SGC\"], \"Interictal out strength\")\n\n#%% md\n@@R:figs3-interictal-out-strength@@\n\n@@Q:figs3-ictal-in-strength@@\n\n#%% code claim:figs3-ictal-in-strength\ndef f(r, s):\n    hi, lo = higher(G(\"ictal\", \"in\", r, s)[1])\n    k = [(\"CDS\" in lo), (\"ANM\" in hi)]\n    return (RP if all(k) and lo == [\"CDS\"] else PP if any(k) else NP), f\"SOZ higher: {hi}; non-SOZ higher: {lo}\"\n\nbf_table(\"ictal\", \"in\", R14)\njudge(\"figs3-ictal-in-strength\", f, R14)\nstrip_pair(\"ictal\", \"in\", [\"\", \"1\"], O1T, [\"CDS\", \"ANM\"], \"Ictal in strength\")\n\n#%% md\n@@R:figs3-ictal-in-strength@@\n\n## Figure 4: from the interictal to the ictal period\n\n@@Q:fig4a-cross-patient-correlation@@\n\n#%% code claim:fig4a-cross-patient-correlation\ndef f(r, s):\n    t = st.cross_patient(OUT, r, step(s))[0]\n    pos, sg, neg = int((t.r > 0).sum()), int(((t.r > 0) & (t.p < .01)).sum()), int(((t.r < 0) & (t.p < .01)).sum())\n    return (RP if pos == 8 and sg == 5 and neg == 0 else PP if pos >= 7 and sg >= 1 and neg == 0 else NP), f\"positive {pos}, of them p < 0.01 {sg}, negative at p < 0.01 {neg}\"\n\nprint(\"Pearson r and p over patients\")\nprint(pd.DataFrame({f\"{label(r)} {c}\": st.cross_patient(OUT, r)[0][c].map(\"{:.2g}\".format) for r in (\"\", \"1\", \"4\") for c in (\"r\", \"p\")}).to_string())\njudge(\"fig4a-cross-patient-correlation\", f, R14)\nt, x, y = st.cross_patient(OUT)\nfig, ax = plt.subplots(3, 5, figsize=(11, 6.6), sharex=True, sharey=True)\nfor m, a in zip(range(13), ax.flat):\n    a.plot(x[:, m], y[:, m], \".\", color=(ORANGE if t.r.iloc[m] > 0 else BLUE) if t.p.iloc[m] < .01 else GREY, ms=5)\n    a.axhline(0, lw=.5, color=\"k\"); a.axvline(0, lw=.5, color=\"k\")\n    a.set_title(f\"{M13[m]}: r {t.r.iloc[m]:.2f}, p {t.p.iloc[m]:.1g}\", fontsize=9)\nfor a in ax.flat[13:]:\n    a.axis(\"off\")\nfig.supxlabel(\"interictal in strength, SOZ minus non-SOZ\"); fig.supylabel(\"ictal out strength, SOZ minus non-SOZ\")\nfig.suptitle(\"One dot per patient, main reading (orange: positive at p < 0.01)\", fontsize=10)\nplt.tight_layout(); plt.show()\nprint(f\"range drawn: x {np.nanmin(x):.2f} to {np.nanmax(x):.2f}, y {np.nanmin(y):.2f} to {np.nanmax(y):.2f}\")\n\n#%% md\n@@R:fig4a-cross-patient-correlation@@\n\n@@Q:fig4b-within-patient-correlation@@\n\n#%% code claim:fig4b-within-patient-correlation\n_w = {}\n\n\ndef W(r, s=0, least=2):\n    if (r, s, least) not in _w:\n        _w[r, s, least] = st.within_patient(OUT, r, step(s), least)\n    return _w[r, s, least]\n\n\ndef npos(r, s, least=2):\n    return int((np.nanmedian(W(r, s, least), 0) > 0).sum()), int((np.nanmean(W(r, s, least), 0) > 0).sum())\n\n\ndef f(r, s):\n    a, b = npos(r, s)\n    return (RP if 9 in (a, b) else PP if max(a, b) >= 7 else NP), f\"positive measures: {a} by the median r, {b} by the mean r\"\n\nA = W(\"\")\nprint(\"r over the SOZ contacts of a patient, by measure\")\nprint(pd.DataFrame({\"median\": np.nanmedian(A, 0), \"mean\": np.nanmean(A, 0), \"median O1b\": np.nanmedian(W(\"1\"), 0), \"median, 3+ contacts\": np.nanmedian(W(\"\", 0, 3), 0), \"patients\": np.isfinite(A).sum(0), \"r > 0\": (A > 0).sum(0)}, index=M13).round(3).to_string())\njudge(\"fig4b-within-patient-correlation\", f, R14)\nprint(\"with at least 3 SOZ contacts:\", npos(\"\", 0, 3), \"| patients with 2 SOZ contacts:\", int((tab.soz == 2).sum()))\nfig, ax = plt.subplots(figsize=(8.5, 3.4))\njit = np.random.default_rng(0).uniform(-.2, .2, len(A))\nfor m in range(13):\n    v = A[:, m]\n    ax.plot(m + jit, v, \".\", color=GREY, ms=4, alpha=.7)\n    ax.boxplot(v[np.isfinite(v)], positions=[m], widths=.6, showfliers=False, medianprops=dict(color=ORANGE if np.nanmedian(v) > 0 else BLUE, lw=3))\nax.axhline(0, color=\"k\", lw=.6)\nax.set_xticks(range(13), M13, rotation=45, ha=\"right\")\nax.set_ylabel(\"r over SOZ contacts\")\nax.set_title(\"Interictal in strength against ictal out strength, one dot per patient\\n(median orange when positive, blue when negative; main reading)\", fontsize=10)\nplt.tight_layout(); plt.show()\nprint(f\"range drawn {np.nanmin(A):.2f} to {np.nanmax(A):.2f}\")\n\n#%% md\n@@R:fig4b-within-patient-correlation@@\n\n@@Q:fig4b-negative-frequency-domain@@\n\n#%% code claim:fig4b-negative-frequency-domain\ndef neg(r, s, how=np.nanmedian):\n    return [m for m, v in zip(M13, how(W(r, s), 0)) if v < 0]\n\n\ndef f(r, s):\n    o = []\n    for how in (np.nanmedian, np.nanmean):\n        k = neg(r, s, how)\n        o.append(NP if not k or not set(k) <= set(st.FREQ) else RP if len(k) == 4 else PP)\n    return o[0], f\"negative by the median r: {neg(r, s)} ({o[0]}); by the mean r: {neg(r, s, np.nanmean)} ({o[1]})\"\n\njudge(\"fig4b-negative-frequency-domain\", f, R14)\nfrom scipy.stats import t as tdist\nrows = []\nfor m in range(13):\n    v, nc = A[:, m], tab.soz.loc[SUBS].to_numpy()\n    with np.errstate(all=\"ignore\"):\n        pv = 2 * tdist.sf(np.abs(v) * np.sqrt((nc - 2) / (1 - v ** 2)), nc - 2)\n    b, d = sf.bf_ttest(v)\n    rows.append((np.nanmedian(v), int(((pv < .01) & (v > 0) & (nc > 2)).sum()), int(((pv < .01) & (v < 0) & (nc > 2)).sum()), sig(b, d)))\nT = pd.DataFrame(rows, columns=[\"median r\", \"patients p<0.01, r>0\", \"patients p<0.01, r<0\", \"BF of r against 0\"], index=M13)\nprint(T.round(3).to_string())\nfig, ax = plt.subplots(figsize=(8, 3))\nfor o, (r, c) in enumerate(((\"\", ORANGE), (\"1\", BLUE))):\n    ax.bar(np.arange(13) + .4 * o - .2, np.nanmedian(W(r), 0), .38, color=c, label=\"O1 (a), main\" if r == \"\" else \"O1 (b)\")\nax.axhline(0, color=\"k\", lw=.6)\nax.set_xticks(range(13), M13, rotation=45, ha=\"right\")\nfor m, l in zip(M13, ax.get_xticklabels()):\n    l.set_fontweight(\"bold\" if m in st.FREQ else \"normal\")\nax.set_ylabel(\"median r over patients\"); ax.legend(frameon=False)\nax.set_title(\"Sign of the within-patient correlation (frequency-domain measures in bold)\", fontsize=10)\nplt.tight_layout(); plt.show()\n\n#%% md\n@@R:fig4b-negative-frequency-domain@@\n\n## Figure 5: other node metrics\n\n@@Q:fig5a-first-passage-time@@\n\n#%% code claim:fig5a-first-passage-time\ndef f(r, s):\n    hi, lo = higher(G(\"interictal\", \"fpt\", r, s)[1])\n    k = [m for m in SINK5 if m in hi]\n    return (RP if len(k) == 5 and not lo else PP if len(k) >= 3 and not lo else NP), f\"named, SOZ higher: {k}; other SOZ higher: {[m for m in hi if m not in SINK5]}; non-SOZ higher: {lo}\"\n\nR134 = combos(\"134\")\nbf_table(\"interictal\", \"fpt\", [\"\", \"1\", \"3\", \"13\", \"4\"])\njudge(\"fig5a-first-passage-time\", f, R134)\nnan = np.isnan(np.concatenate([np.nanmin(st.pick(o[\"F\"][\"main\"][st.rows_of(o, \"interictal\")], \"fpt\"), 3).reshape(-1, len(sf.MEASURES)) for o in OUT.values()])).mean(0)\nprint(\"share of networks where it is undefined (no path between some contacts):\", {m: round(float(v), 3) for m, v in zip(sf.MEASURES, nan) if v > 0})\nstrip_pair(\"interictal\", \"fpt\", [\"\", \"1\", \"3\"], [\"main\", \"O1 (b)\", \"O3 (b): time to the contact\"], SINK5, \"Interictal first passage time\")\n\n#%% md\n@@R:fig5a-first-passage-time@@\n\n@@Q:fig5a-eccentricity@@\n\n#%% code claim:fig5a-eccentricity\ndef five_up(period, metric, names):\n    def f(r, s):\n        hi, lo = higher(G(period, metric, r, s)[1])\n        k = [m for m in names if m in hi]\n        return (RP if len(k) == 5 else PP if len(k) >= 3 else NP), f\"named, SOZ higher: {k}; other SOZ higher: {[m for m in hi if m not in names]}; non-SOZ higher: {lo}\"\n    return f\n\nECC5, R124 = [\"ANM\", \"RECI\", \"DI\", \"SGC\", \"LMFIT\"], combos(\"124\")\nbf_table(\"interictal\", \"ecc\", [\"\", \"1\", \"2\", \"12\", \"4\"])\njudge(\"fig5a-eccentricity\", five_up(\"interictal\", \"ecc\", ECC5), R124)\nstrip_pair(\"interictal\", \"ecc\", [\"\", \"2\", \"12\"], [\"main: lengths 1/weight\", \"O2 (b): weights as lengths\", \"O1 (b) and O2 (b)\"], ECC5, \"Interictal eccentricity\")\n\n#%% md\n@@R:fig5a-eccentricity@@\n\n@@Q:fig5a-clustering-coefficient@@\n\n#%% code claim:fig5a-clustering-coefficient\ndef mixed(period, metric, ups, down):\n    def f(r, s):\n        hi, lo = higher(G(period, metric, r, s)[1])\n        k, d = [m for m in ups if m in hi], down in lo\n        return (RP if len(k) == 3 and d else PP if (d and k) or len(k) == 3 else NP), f\"named, SOZ higher: {k}; {down} lower: {d}; all SOZ higher: {hi}; all lower: {lo}\"\n    return f\n\nbf_table(\"interictal\", \"cc\", [\"\", \"4\"])\njudge(\"fig5a-clustering-coefficient\", mixed(\"interictal\", \"cc\", [\"ANM\", \"DI\", \"DCOH\"], \"CDS\"), [\"\", \"4\"])\nstrip_pair(\"interictal\", \"cc\", [\"\"], [\"main\"], [\"ANM\", \"DI\", \"DCOH\", \"CDS\"], \"Interictal clustering coefficient\")\n\n#%% md\n@@R:fig5a-clustering-coefficient@@\n\n@@Q:fig5a-betweenness@@\n\n#%% code claim:fig5a-betweenness\nR24 = combos(\"24\")\nbf_table(\"interictal\", \"btw\", R24)\njudge(\"fig5a-betweenness\", mixed(\"interictal\", \"btw\", [\"ANM\", \"RECI\", \"LMFIT\"], \"CDS\"), R24)\nstrip_pair(\"interictal\", \"btw\", [\"\", \"2\"], [\"main: lengths 1/weight\", \"O2 (b): weights as lengths\"], [\"ANM\", \"RECI\", \"LMFIT\", \"CDS\"], \"Interictal betweenness centrality\")\n\n#%% md\n@@R:fig5a-betweenness@@\n\n@@Q:fig5b-eccentricity@@\n\n#%% code claim:fig5b-eccentricity\nbf_table(\"ictal\", \"ecc\", [\"\", \"1\", \"2\", \"12\", \"4\"])\nEI = [\"ANM\", \"RECI\", \"PSI\", \"SGC\", \"LMFIT\"]\njudge(\"fig5b-eccentricity\", five_up(\"ictal\", \"ecc\", EI), R124)\nstrip_pair(\"ictal\", \"ecc\", [\"\", \"2\", \"12\"], [\"main: lengths 1/weight\", \"O2 (b): weights as lengths\", \"O1 (b) and O2 (b)\"], EI, \"Ictal eccentricity\")\n\n#%% md\n@@R:fig5b-eccentricity@@\n\n@@Q:fig5b-betweenness@@\n\n#%% code claim:fig5b-betweenness\nbf_table(\"ictal\", \"btw\", R24)\njudge(\"fig5b-betweenness\", mixed(\"ictal\", \"btw\", [\"RECI\", \"DCOH\", \"SGC\"], \"IGCI\"), R24)\nstrip_pair(\"ictal\", \"btw\", [\"\", \"2\"], [\"main: lengths 1/weight\", \"O2 (b): weights as lengths\"], [\"RECI\", \"DCOH\", \"SGC\", \"IGCI\"], \"Ictal betweenness centrality\")\n\n#%% md\n@@R:fig5b-betweenness@@\n\n@@Q:fig5b-passage-clustering-inconsistent@@\n\n#%% code claim:fig5b-passage-clustering-inconsistent\ndef f(r, s):\n    a, b = higher(G(\"ictal\", \"fpt\", r, s)[1]), higher(G(\"ictal\", \"cc\", r.replace(\"1\", \"\").replace(\"3\", \"\"), s)[1])\n    n = [(len(x[0]), len(x[1])) for x in (a, b)]\n    both = (n[0][0] + n[1][0], n[0][1] + n[1][1])\n    ok = n == [(2, 1), (2, 1)] or both == (2, 1)\n    return (RP if ok else PP if any(u and v for u, v in n) else NP), f\"passage time higher {a[0]}, lower {a[1]}; clustering higher {b[0]}, lower {b[1]}\"\n\nbf_table(\"ictal\", \"fpt\", [\"\", \"1\", \"3\", \"4\"])\nbf_table(\"ictal\", \"cc\", [\"\", \"4\"])\njudge(\"fig5b-passage-clustering-inconsistent\", f, R134)\nfig, ax = plt.subplots(2, 1, figsize=(8.5, 5.8))\nstrips(ax[0], \"ictal\", \"fpt\", \"\", \"Ictal first passage time, main reading\")\nstrips(ax[1], \"ictal\", \"cc\", \"\", \"Ictal clustering coefficient, main reading\")\nfig.suptitle(\"one dot per patient, bar = mean, number = BF; orange SOZ higher, blue lower (BF > 10)\", fontsize=10)\nplt.tight_layout(); plt.show()\nfor k in (\"fpt\", \"cc\"):\n    v = G(\"ictal\", k)[0][:, :, :13]\n    print(k, f\"range of the dots {np.nanmin(v[:, 0] - v[:, 1]):.2f} to {np.nanmax(v[:, 0] - v[:, 1]):.2f} (axis -1.05 to 1.15)\")\n\n#%% md\n@@R:fig5b-passage-clustering-inconsistent@@\n\n## Figure 6: localising the SOZ with a random forest\n\nOne forest of 50 trees per training fold, on the 78 absolute metrics of a contact in one epoch. The 10 draws of contacts serve as repeats: each gets one 10-fold cross-validation with the true labels and one with shuffled labels, so a patient's AUC and chance AUC are each the mean of 10 runs. The paper used 1,000. Readings of O1 to O3 use 5 draws. O4 (b) adds one patient. The claims on contributions and ranges use these same runs and so share their seeds.\n\n#%% code\nPER = (\"interictal\", \"ictal\")\nRUN = {}\nt1 = time.time()\nfor p in PER:\n    c = f\"fig6a-{p}-above-chance\"\n    for s in SEEDS:\n        RUN[p, \"\", s] = st.classify(OUT, p, np.random.default_rng(sf.seed(c, step(s))), k=step(s), importance=True)\n    for i, r in enumerate(\"123\"):\n        RUN[p, r, 0] = st.classify(OUT, p, np.random.default_rng(sf.seed(c, 1 + i)), reading=r, importance=True, draws=5)\n    big = {s: o for s, o in OUT.items() if \"cap\" in o[\"G\"]}\n    x = st.classify(big, p, np.random.default_rng(sf.seed(c, 4)), reading=\"4\", importance=True)\n    T, I, L = (v.copy() for v in RUN[p, \"\", 0])\n    for i, s in enumerate(big):\n        T.loc[s] = x[0].loc[s]; I[SUBS.index(s)] = x[1][i]; L[SUBS.index(s)] = x[2][i]\n    RUN[p, \"4\", 0] = T, I, L\n    print(p, \"main and readings,\", round(time.time() - t1), \"s\")\n    RUN[p, \"5 folds\", 0] = st.classify(OUT, p, np.random.default_rng(sf.seed(c, 5)), folds=5, repeats=2)\n    RUN[p, \"folds by contact\", 0] = st.classify(OUT, p, np.random.default_rng(sf.seed(c, 6)), by_contact=True)\n    rng = np.random.default_rng(sf.seed(c, 7))\n    per = [st.classify(OUT, p, rng, run=q, draws=5)[0] for q in range(5)]\n    RUN[p, \"per recording\", 0] = (pd.DataFrame(np.nanmean(np.stack(per), 0), index=SUBS, columns=per[0].columns),)\n    print(p, \"variants,\", round(time.time() - t1), \"s\")\nAUC = lambda p, r=\"\", s=0: RUN[p, r, s][0]\nKINDS = [\"\", \"1\", \"2\", \"3\", \"4\", \"5 folds\", \"folds by contact\", \"per recording\"]\nname = lambda r: label(r) if set(r) <= set(\"1234\") else r\n\n#%% md\n@@Q:fig6a-interictal-above-chance@@\n\n#%% code claim:fig6a-interictal-above-chance\ndef above(p):\n    def f(r, s):\n        T = AUC(p, r, s)\n        t = st.chance_tests(T)\n        ok = (t.BF > 10) & (t[\"diff\"] > 0)\n        return (RP if ok[\"ac\"] else NP), f\"n {int(T.auc_c.notna().sum())}, median AUC classes {T.auc_c.median():.3f}, scores {T.auc_d.median():.3f}, chance {T.chance_c.median():.3f}; BF two-sample {t.BF['ac']:.2g} (c) {t.BF['ad']:.2g} (d), paired {t.BF['bc']:.2g} (c) {t.BF['bd']:.2g} (d)\"\n    return f\n\n\ndef auc_plot(p):\n    T = AUC(p).sort_values(\"auc_c\")\n    fig, ax = plt.subplots(1, 2, figsize=(10, 3.4), gridspec_kw=dict(width_ratios=[1.3, 1]))\n    x = np.arange(len(T))\n    ax[0].plot(x, T.auc_c, \"o\", color=ORANGE, ms=4, label=\"AUC (classes)\")\n    ax[0].plot(x, T.auc_d, \"^\", color=BLUE, ms=4, label=\"AUC (scores)\")\n    ax[0].plot(x, T.chance_c, \".\", color=GREY, label=\"shuffled labels\")\n    ax[0].axhline(.5, color=\"k\", lw=.6)\n    ax[0].set(xlabel=\"patients, sorted\", ylabel=\"AUC\", ylim=(.2, 1.02)); ax[0].legend(frameon=False, fontsize=8, loc=\"lower right\")\n    ax[0].set_title(f\"{p}: every patient\", fontsize=10)\n    data = [AUC(p, k).auc_c.dropna() for k in KINDS]\n    ax[1].boxplot(data, vert=False, medianprops=dict(color=ORANGE, lw=2), flierprops=dict(ms=3))\n    ax[1].set_yticks(range(1, len(KINDS) + 1), [name(k) for k in KINDS]); ax[1].invert_yaxis()\n    ax[1].axvline(.5, color=\"k\", lw=.6); ax[1].set_xlim(.2, 1.02)\n    ax[1].set_title(\"AUC (classes) under every reading and variant\", fontsize=10)\n    plt.tight_layout(); plt.show()\n    v = np.concatenate([T[[\"auc_c\", \"auc_d\", \"chance_c\"]].to_numpy().ravel()] + data)\n    print(f\"range of the plotted values {np.nanmin(v):.2f} to {np.nanmax(v):.2f} (axis 0.2 to 1.02)\")\n\njudge(\"fig6a-interictal-above-chance\", above(\"interictal\"), KINDS)\nauc_plot(\"interictal\")\nprint(\"by implant, median AUC:\", AUC(\"interictal\").auc_c.groupby(people.implant.loc[SUBS]).median().round(3).to_dict(), \"| patients above their chance:\", int((AUC(\"interictal\").auc_c > AUC(\"interictal\").chance_c).sum()), \"| without both classes:\", list(AUC(\"interictal\").index[AUC(\"interictal\").auc_c.isna()]))\n\n#%% md\n@@R:fig6a-interictal-above-chance@@\n\n@@Q:fig6a-ictal-above-chance@@\n\n#%% code claim:fig6a-ictal-above-chance\njudge(\"fig6a-ictal-above-chance\", above(\"ictal\"), KINDS)\nauc_plot(\"ictal\")\nprint(\"by implant, median AUC:\", AUC(\"ictal\").auc_c.groupby(people.implant.loc[SUBS]).median().round(3).to_dict(), \"| patients above their chance:\", int((AUC(\"ictal\").auc_c > AUC(\"ictal\").chance_c).sum()), \"| without both classes:\", list(AUC(\"ictal\").index[AUC(\"ictal\").auc_c.isna()]))\n\n#%% md\n@@R:fig6a-ictal-above-chance@@\n\n@@Q:fig6a-patient-range@@\n\n#%% code claim:fig6a-patient-range\ndef ends(v):\n    return v.min() <= .55, v.max() > .9\n\n\ndef f(r, s, col=\"auc_c\", drop=False):\n    v = {p: AUC(p, r, s)[col].dropna().to_numpy() for p in PER}\n    if drop:\n        v = {p: sf.drop_outliers(x) for p, x in v.items()}\n    a = ends(np.concatenate(list(v.values())))\n    b = [ends(x) for x in v.values()]\n    full = all(a) or all(map(all, b))\n    return (RP if full else PP if any(a) else NP), \"; \".join(f\"{p} {x.min():.3f} to {x.max():.3f}\" for p, x in v.items()) + f\"; both ends together {all(a)}, in each period {all(map(all, b))}\"\n\njudge(\"fig6a-patient-range\", f, [\"\", \"1\", \"2\", \"3\", \"4\", \"5 folds\", \"folds by contact\", \"per recording\"])\nprint(\"outliers dropped (main):\", *f(\"\", 0, drop=True)); print(\"AUC from scores:\", *f(\"\", 0, \"auc_d\")); print(\"AUC from scores, outliers dropped:\", *f(\"\", 0, \"auc_d\", True))\nfig, ax = plt.subplots(figsize=(7, 3))\nfor i, p in enumerate(PER):\n    for s in SEEDS:\n        v = AUC(p, \"\", s).auc_c.dropna()\n        ax.plot(v, np.full(len(v), i + .13 * (s - 2)), \".\", color=ORANGE if s == 0 else GREY, ms=5)\nax.axvline(.55, color=\"k\", ls=\"--\", lw=.8); ax.axvline(.9, color=\"k\", ls=\"--\", lw=.8)\nax.set_yticks([0, 1], PER); ax.set_ylim(1.5, -.5)\nax.set(xlabel=\"patient AUC (classes)\"); ax.set_title(\"Patients' AUCs under five seeds (orange: the claim's own)\\nlines: the criterion's ends, at or below 0.55 and above 0.9\", fontsize=10)\nplt.tight_layout(); plt.show()\n\n#%% md\n@@R:fig6a-patient-range@@\n\n@@Q:fig6a-interictal-as-good-as-ictal@@\n\n#%% code claim:fig6a-interictal-as-good-as-ictal\ndef f(r, s, col=\"auc_c\"):\n    i, c = AUC(\"interictal\", r, s), AUC(\"ictal\", r, s)\n    a = all(above(p)(r, s)[0] == RP for p in PER)\n    bf, d = sf.bf_ttest2(i[col], c[col])\n    b = not (bf > 10 and d < 0)\n    mi, mc = i[col].median(), c[col].median()\n    k = mi >= .9 * mc\n    return (NP if not a else RP if b and k else PP), f\"(a) {a}; (b) BF interictal against ictal {sig(bf, d)}: {b}; (c) medians {mi:.3f} and {mc:.3f}, difference {mi - mc:+.3f}: {k}\"\n\njudge(\"fig6a-interictal-as-good-as-ictal\", f, KINDS)\nprint(\"AUC from scores:\", *f(\"\", 0, \"auc_d\"))\nx, y = AUC(\"interictal\").auc_c, AUC(\"ictal\").auc_c\nprint(\"paired variant: BF\", sig(*sf.bf_ttest(x, y)), \"| correlation of the two over patients\", round(float(x.corr(y)), 2), \"| interictal higher in\", int((x > y).sum()), \"of\", int((x + y).notna().sum()))\nfig, ax = plt.subplots(figsize=(4, 4))\nax.plot(x, y, \"o\", color=ORANGE, ms=4); ax.plot([.3, 1], [.3, 1], \"k--\", lw=.8)\nax.plot(x.median(), y.median(), \"P\", color=\"k\", ms=10, label=\"medians\")\nax.set(xlabel=\"interictal AUC\", ylabel=\"ictal AUC\", xlim=(.3, 1), ylim=(.3, 1)); ax.legend(frameon=False)\nax.set_title(\"One dot per patient (classes)\", fontsize=10)\nplt.tight_layout(); plt.show()\nprint(\"dots outside the axes:\", int(((x < .3) | (y < .3)).sum()))\n\n#%% md\n@@R:fig6a-interictal-as-good-as-ictal@@\n\n@@Q:figs4-no-demographic-effects@@\n\n#%% code claim:figs4-no-demographic-effects\ninfo = people.loc[SUBS]\nFACT = [\"outcome\", \"target\", \"lesion_status\", \"implant\"]\nNAMES = [\"outcome\", \"region\", \"pathology\", \"modality\"]\nuse = info.target.isin([\"FRONTAL\", \"TEMPORAL\", \"MTL\"]) & info.lesion_status.notna()\nbycode = pd.Series(True, index=info.index)\nbycode.iloc[[0, 3, 24, 29, 36, 37]] = False                          # the code's nans(1) and nans([4 25 30 37 38])\n\n\ndef anova(y, rows, s=0):\n    ok = rows & y.notna()\n    F = [info[f][ok].astype(str).to_numpy() for f in FACT]\n    b = [sf.bf_anova(y[ok], Fs, np.random.default_rng(sf.seed(\"figs4-no-demographic-effects\", step(s)))) for Fs in [F] + [[g for j, g in enumerate(F) if j != i] for i in range(4)]]\n    return [b[0] / v for v in b[1:]], int(ok.sum())\n\n\ndef f(r, s, col=\"auc_c\", rows=use):\n    t, ev = [], False\n    for p in PER:\n        b, n = anova(AUC(p, r, s)[col], rows, s)\n        ev |= max(b) > 10\n        t.append(f\"{p} (n {n}) \" + \", \".join(f\"{k} {v:.2g}\" for k, v in zip(NAMES, b)))\n    return (NP if ev else RP), \"; \".join(t)\n\nprint(\"left out:\", info[~use][[\"target\", \"lesion_status\"]].to_dict(\"index\"))\njudge(\"figs4-no-demographic-effects\", f, KINDS)\nprint(\"the code's patients (kept with other targets:\", info[bycode & ~use].target.to_dict(), \"):\", *f(\"\", 0, rows=bycode))\nprint(\"AUC from scores:\", *f(\"\", 0, \"auc_d\")); print(\"one run, last fold only:\", *f(\"\", 0, \"one_fold\"))\nfig, ax = plt.subplots(2, 4, figsize=(11, 5), sharey=True)\nfor a, p in zip(ax, PER):\n    b = anova(AUC(p).auc_c, use)[0]\n    for x, k, nm, v in zip(a, FACT, NAMES, b):\n        g = AUC(p).auc_c[use].groupby(info[k][use].astype(str))\n        for i, (l, w) in enumerate(g):\n            x.plot(i + np.random.default_rng(0).uniform(-.15, .15, len(w)), w, \".\", color=GREY)\n            x.plot([i - .3, i + .3], [w.mean()] * 2, color=ORANGE, lw=3)\n        x.set_xticks(range(g.ngroups), [f\"{l}\\n{w.notna().sum()}\" for l, w in g], fontsize=8)\n        x.set_title(f\"{p}, {nm}: BF {v:.2g}\", fontsize=10)\n    a[0].set_ylabel(\"AUC (classes)\")\nfig.suptitle(\"Patient AUC by group (orange: mean; number of patients under each name)\", fontsize=10)\nplt.tight_layout(); plt.show()\n\n#%% md\n@@R:figs4-no-demographic-effects@@\n\n## Figure S5: single recordings and epochs\n\n@@Q:figs5-epochs-above-chance@@\n\n#%% code claim:figs5-epochs-above-chance\nPAPER = {(\"interictal\", 0): (.69, .76, .71), (\"interictal\", 1): (.69, .69, .67), (\"ictal\", 0): (.77, .72, .72), (\"ictal\", 1): (.77, .78, .71),\n         (\"ictal\", 2): (.80, .78, .76), (\"ictal\", 3): (.80, .72, .72), (\"ictal\", 4): (.75, .73, .74)}      # Figure S5, from the claims file\nSETS = [(p, q, e) for (p, q) in PAPER for e in range(3)]\nES, t1 = {}, time.time()\nc = \"figs5-epochs-above-chance\"\nfor key, kw, sd in [((\"\", s), dict(k=step(s)), step(s)) for s in SEEDS] + [((r, 0), dict(reading=r, draws=5), 1 + i) for i, r in enumerate(\"123\")] + [((\"5 folds\", 0), dict(folds=5, repeats=2), 5)]:\n    rng = np.random.default_rng(sf.seed(c, sd))\n    for p, q, e in SETS:\n        ES[key + (p, q, e)] = st.classify(OUT, p, rng, run=q, epochs=(e,), **kw)[0]\nprint(\"runs,\", round(time.time() - t1), \"s\")\nmed = lambda v: float(np.median(sf.drop_outliers(v)))\n\n\ndef f(r, s, col=\"c\", form=\"a\"):\n    n = w = 0\n    for p, q, e in SETS:\n        T = ES[r, s, p, q, e]\n        t = st.chance_tests(T).loc[form + col]\n        n += t.BF > 10 and t[\"diff\"] > 0\n        x = PAPER[p, q][e]\n        w += abs(med(T[\"auc_\" + col]) - x) <= .1 * x + 1e-9\n    return (RP if n == 21 and w >= 17 else PP if n >= 17 else NP), f\"sets above chance {n} of 21, medians within 10% of the paper {w} of 21\"\n\nrows = []\nfor p, q, e in SETS:\n    T = ES[\"\", 0, p, q, e]\n    t = st.chance_tests(T)\n    rows.append((p, q + 1, EP[e], int(T.auc_c.notna().sum()), PAPER[p, q][e], med(T.auc_c), T.auc_c.median(), med(T.auc_d), t.BF[\"ac\"], t.BF[\"bc\"], t.BF[\"ad\"],\n                 \" \".join(f\"{med(ES['', s, p, q, e].auc_c):.2f}\" for s in SEEDS)))\nS5 = pd.DataFrame(rows, columns=[\"period\", \"rec\", \"epoch\", \"n\", \"paper\", \"median (c)\", \"no outlier rule\", \"median (d)\", \"BF (a,c)\", \"BF (b,c)\", \"BF (a,d)\", \"median (c), five seeds\"])\nprint(S5.to_string(index=False, float_format=lambda v: f\"{v:.3g}\"))\nER = [\"\", \"1\", \"2\", \"3\", \"5 folds\"]\njudge(c, f, ER)\nprint(\"AUC from scores (d):\", *f(\"\", 0, \"d\")); print(\"paired test (b):\", *f(\"\", 0, \"c\", \"b\"))\nfig, ax = plt.subplots(figsize=(10, 3.6))\nfor i, (p, q, e) in enumerate(SETS):\n    v = ES[\"\", 0, p, q, e].auc_c.dropna()\n    ax.plot(i + np.random.default_rng(0).uniform(-.2, .2, len(v)), v, \".\", color=\"#bbbbbb\", ms=4)\n    ax.errorbar(i - .12, PAPER[p, q][e], yerr=.1 * PAPER[p, q][e], color=\"k\", fmt=\"_\", ms=10, capsize=3, label=\"paper, 10%\" if i == 0 else None)\n    ax.plot(i + .12, med(v), \"o\", color=ORANGE, label=\"median AUC (classes)\" if i == 0 else None)\n    ax.plot(i + .3, med(ES[\"\", 0, p, q, e].auc_d), \"^\", color=BLUE, label=\"median AUC (scores)\" if i == 0 else None)\nax.axhline(.5, color=\"k\", lw=.6)\nax.set_xticks(range(21), [f\"{p[:5]} {q + 1}\\n{EP[e]}\" for p, q, e in SETS], fontsize=7)\nax.set_ylabel(\"AUC\"); ax.legend(frameon=False, fontsize=8, loc=\"lower left\", ncol=3)\nax.set_title(\"Each recording and epoch on its own (grey: patients)\", fontsize=10)\nplt.tight_layout(); plt.show()\nv = np.concatenate([ES[\"\", 0, *k].auc_c.dropna() for k in SETS]); print(f\"range of the patients' values {v.min():.2f} to {v.max():.2f}, all drawn\")\n\n#%% md\n@@R:figs5-epochs-above-chance@@\n\n@@Q:figs5-interictal-epochs-equal@@\n\n#%% code claim:figs5-interictal-epochs-equal\nPAIRS = [(0, 1), (1, 2), (0, 2)]\n\n\ndef ep_bf(p, q, a, b, r=\"\", s=0, col=\"auc_c\", paired=False):\n    return (sf.bf_ttest if paired else sf.bf_ttest2)(ES[r, s, p, q, a][col].to_numpy(), ES[r, s, p, q, b][col].to_numpy())\n\n\ndef f(r, s, col=\"auc_c\", paired=False):\n    v = {(q, a, b): ep_bf(\"interictal\", q, a, b, r, s, col, paired) for q in range(2) for a, b in PAIRS}\n    return (NP if any(x[0] > 10 for x in v.values()) else RP), \"; \".join(f\"rec {q + 1} \" + \", \".join(f\"{EP[a]}-{EP[b]} {sig(*v[q, a, b])}\" for a, b in PAIRS) for q in range(2))\n\nprint(\"sign: + when the earlier epoch has the higher mean AUC\")\njudge(\"figs5-interictal-epochs-equal\", f, ER)\nprint(\"paired variant:\", *f(\"\", 0, paired=True)); print(\"AUC from scores:\", *f(\"\", 0, \"auc_d\"))\n\n\ndef epoch_lines(p, n):\n    fig, ax = plt.subplots(1, n, figsize=(2.3 * n + 1.5, 3), sharey=True)\n    for q, a in enumerate(ax):\n        v = np.array([ES[\"\", 0, p, q, e].auc_c for e in range(3)])\n        a.plot(range(3), v, color=GREY, lw=.5, alpha=.5)\n        a.errorbar(range(3), np.nanmean(v, 1), yerr=1.96 * np.nanstd(v, 1, ddof=1) / np.sqrt(np.isfinite(v).sum(1)), color=ORANGE, lw=2.5, capsize=3)\n        a.set_xticks(range(3), EP)\n        a.set_title(f\"{p} recording {q + 1}\\n(n {int(np.isfinite(v[0]).sum())})\", fontsize=10)\n    ax[0].set_ylabel(\"AUC (classes)\")\n    fig.suptitle(\"Patients (grey), mean and its 95% interval (orange)\", fontsize=10)\n    plt.tight_layout(); plt.show()\n    print(\"mean AUC by epoch:\", {f\"rec {q + 1}\": [round(float(ES[\"\", 0, p, q, e].auc_c.mean()), 3) for e in range(3)] for q in range(n)})\n\nepoch_lines(\"interictal\", 2)\n\n#%% md\n@@R:figs5-interictal-epochs-equal@@\n\n@@Q:figs5-ictal-early-higher@@\n\n#%% code claim:figs5-ictal-early-higher\ndef f(r, s, col=\"auc_c\", paired=False):\n    up, down, t = 0, 0, []\n    for q in range(5):\n        v = [ep_bf(\"ictal\", q, 0, b, r, s, col, paired) for b in (1, 2)]\n        up += any(b > 10 and d > 0 for b, d in v)\n        down += any(b > 10 and d < 0 for b, d in v)\n        t.append(f\"rec {q + 1} {sig(*v[0])}, {sig(*v[1])}\")\n    return (RP if up >= 2 and not down else PP if up == 1 and not down else NP), f\"recordings with early higher {up}, lower {down}; early-mid, early-late: \" + \"; \".join(t)\n\njudge(\"figs5-ictal-early-higher\", f, ER)\nprint(\"paired (b):\", *f(\"\", 0, paired=True)); print(\"AUC from scores:\", *f(\"\", 0, \"auc_d\")); print(\"AUC from scores, paired:\", *f(\"\", 0, \"auc_d\", True))\nprint(\"paired (b), five seeds:\", [f(\"\", s, paired=True)[0] for s in SEEDS])\nepoch_lines(\"ictal\", 5)\n\n#%% md\n@@R:figs5-ictal-early-higher@@\n\n@@Q:fig6-separate-windows-better@@\n\n#%% code claim:fig6-separate-windows-better\ndef f(r, s, col=\"auc_c\", m=med):\n    a, b, t = [], [], []\n    for p in PER:\n        pool = m(AUC(p, r, s)[col])\n        w = [m(ES[r, s, *k][col]) for k in SETS if k[0] == p]\n        a.append(np.mean(w) > pool); b.append(min(w) > pool)\n        t.append(f\"{p} pooled {pool:.3f}, single windows mean {np.mean(w):.3f}, {min(w):.3f} to {max(w):.3f}, above pooled {sum(x > pool for x in w)} of {len(w)}\")\n    return (RP if all(a) and all(b) else PP if any(a) else NP), \"; \".join(t)\n\njudge(\"fig6-separate-windows-better\", f, ER)\nprint(\"AUC from scores:\", *f(\"\", 0, \"auc_d\")); print(\"medians with no outlier rule:\", *f(\"\", 0, m=lambda v: float(np.nanmedian(v))))\nfig, ax = plt.subplots(1, 2, figsize=(8, 3.8), sharex=True, sharey=True)\nfor a, p in zip(ax, PER):\n    w = np.nanmean([ES[\"\", 0, *k].auc_c for k in SETS if k[0] == p], 0)\n    b = AUC(p).auc_c.to_numpy()\n    for form, g in ((\"two-sample\", sf.bf_ttest2), (\"paired\", sf.bf_ttest)):\n        print(f\"{p}: each patient's mean single-window AUC against the pooled AUC, {form} BF\", sig(*g(w, b)), \"difference\", round(g(w, b)[1], 3))\n    a.plot(b, w, \"o\", color=ORANGE, ms=4); a.plot([.2, 1], [.2, 1], \"k--\", lw=.8)\n    a.set(xlabel=\"pooled AUC\", title=f\"{p}: single windows higher in {int((w > b).sum())} of {int(np.isfinite(w + b).sum())}\")\n    print(f\"  plotted {np.nanmin(np.r_[w, b]):.2f} to {np.nanmax(np.r_[w, b]):.2f}\")\nax[0].set_ylabel(\"mean AUC of single windows\")\nplt.tight_layout(); plt.show()\n\n#%% md\n@@R:fig6-separate-windows-better@@\n\n## Figures 6B and 6C: what the forest relies on\n\nContribution is the out-of-bag permuted importance (mean over trees of the rise in error, over its standard deviation).\n\n@@Q:fig6b-eccentricity-highest@@\n\n#%% code claim:fig6b-eccentricity-highest\n_c = {}\n\n\ndef C(p, by, r=\"\", s=0, last=False):\n    k = (p, by, r, s, last)\n    if k not in _c:\n        _c[k] = st.contributions(RUN[p, r, s][2 if last else 1], by)\n    return _c[k]\n\n\ndef beats(c, a, b):\n    bf, d = sf.bf_ttest2(c[a], c[b])\n    return bf > 10 and d > 0\n\n\ndef order(c):\n    return sorted(c, key=lambda k: -np.median(c[k]))\n\n\ndef show(p, by):\n    c = C(p, by)\n    print(f\"{p}: median contribution per {by}, by reading\")\n    print(pd.DataFrame({label(r): {k: np.median(v) for k, v in C(p, by, r).items()} for r in (\"\", \"1\", \"2\", \"3\", \"4\")} | {\"last repeat\": {k: np.median(v) for k, v in C(p, by, last=True).items()}}).round(3).to_string())\n    print(\"signed BF of the row against the column (+ row higher), main reading\")\n    print(st.pair_table(c).map(lambda v: \"\" if np.isnan(v) else f\"{v:.2g}\").to_string())\n    print(\"values per group and dropped as outliers:\", {k: (len(v), int(np.isfinite(RUN[p, \"\", 0][1]).sum() / len(c)) - len(v)) for k, v in c.items()})\n\n\ndef contrib_plot(p, by, marks):\n    c = C(p, by)\n    k = order(c)\n    fig, ax = plt.subplots(figsize=(.45 * len(k) + 3.5, 3.2))\n    ax.boxplot([c[m] for m in k], showfliers=False, medianprops=dict(color=\"k\", lw=2), patch_artist=True, boxprops=dict(facecolor=\"#dddddd\"))\n    for i, m in enumerate(k):\n        if m in marks:\n            ax.patches[i].set_facecolor(ORANGE)\n    ax.axhline(0, color=\"k\", lw=.6)\n    ax.set_xticks(range(1, len(k) + 1), k, rotation=45, ha=\"right\")\n    ax.set_ylabel(\"contribution\"); ax.set_title(f\"{p}, by {by}, sorted by median\\n(orange: named by the paper; whiskers 1.5 IQR, points beyond not drawn)\", fontsize=10)\n    plt.tight_layout(); plt.show()\n    print(\"values beyond the whiskers, not drawn:\", sum(int(((v < np.percentile(v, 25) - 1.5 * np.subtract(*np.percentile(v, [75, 25]))) | (v > np.percentile(v, 75) + 1.5 * np.subtract(*np.percentile(v, [75, 25])))).sum()) for v in c.values()), \"of\", sum(map(len, c.values())))\n\nR5 = [\"\", \"1\", \"2\", \"3\", \"4\"]\n\n\ndef f(r, s, last=False):\n    c = C(\"interictal\", \"metric\", r, s, last)\n    a, b = beats(c, \"ecc\", \"fpt\") and beats(c, \"ecc\", \"cc\"), order(c)[0] == \"ecc\"\n    return (RP if a and b else PP if a or b else NP), f\"higher than fpt and cc with BF > 10: {a} (BF {sig(*sf.bf_ttest2(c['ecc'], c['fpt']))}, {sig(*sf.bf_ttest2(c['ecc'], c['cc']))}); order of medians {order(c)}\"\n\nshow(\"interictal\", \"metric\")\njudge(\"fig6b-eccentricity-highest\", f, R5)\nprint(\"last repeat only:\", *f(\"\", 0, True))\ncontrib_plot(\"interictal\", \"metric\", [\"ecc\"])\n\n#%% md\n@@R:fig6b-eccentricity-highest@@\n\n@@Q:fig6b-betweenness-lowest@@\n\n#%% code claim:fig6b-betweenness-lowest\ndef f(r, s, last=False):\n    c = C(\"interictal\", \"metric\", r, s, last)\n    k = [m for m in NODE if m != \"btw\" and beats(c, m, \"btw\")]\n    return (RP if len(k) == 5 else PP if order(c)[-1] == \"btw\" and len(k) >= 3 else NP), f\"lower with BF > 10 than {k}; medians {', '.join(f'{m} {np.median(c[m]):.3f}' for m in order(c))}\"\n\njudge(\"fig6b-betweenness-lowest\", f, R5)\nprint(\"last repeat only:\", *f(\"\", 0, True))\ncontrib_plot(\"interictal\", \"metric\", [\"btw\"])\n\n#%% md\n@@R:fig6b-betweenness-lowest@@\n\n@@Q:fig6b-measures-di-anm@@\n\n#%% code claim:fig6b-measures-di-anm\ndef wins(c, m):\n    return [k for k in M13 if k != m and beats(c, m, k)]\n\n\ndef f(r, s, last=False):\n    c = C(\"interictal\", \"measure\", r, s, last)\n    d, a, l = wins(c, \"DI\"), wins(c, \"ANM\"), [k for k in M13 if k != \"SGC\" and beats(c, k, \"SGC\")]\n    parts = [len(d) >= 3 and len(a) >= 3, set(order(c)[:2]) == {\"DI\", \"ANM\"}, len(l) >= 3]\n    return (RP if all(parts) else PP if sum(parts) == 2 else NP), f\"DI beats {d}, ANM beats {a}, two highest medians {order(c)[:2]}, SGC below {l}\"\n\nshow(\"interictal\", \"measure\")\njudge(\"fig6b-measures-di-anm\", f, R5)\nprint(\"last repeat only:\", *f(\"\", 0, True))\ncontrib_plot(\"interictal\", \"measure\", [\"DI\", \"ANM\", \"SGC\"])\n\n#%% md\n@@R:fig6b-measures-di-anm@@\n\n@@Q:fig6c-metrics-ictal@@\n\n#%% code claim:fig6c-metrics-ictal\ndef f(r, s, last=False):\n    o = order(C(\"ictal\", \"metric\", r, s, last))\n    n = (o[0] == \"ecc\") + (o[-1] == \"btw\")\n    return {2: RP, 1: PP, 0: NP}[n], f\"order of medians {o}\"\n\nshow(\"ictal\", \"metric\")\njudge(\"fig6c-metrics-ictal\", f, R5)\nprint(\"last repeat only:\", *f(\"\", 0, True))\ncontrib_plot(\"ictal\", \"metric\", [\"ecc\", \"btw\"])\n\n#%% md\n@@R:fig6c-metrics-ictal@@\n\n@@Q:fig6c-measures-ictal@@\n\n#%% code claim:fig6c-measures-ictal\ndef f(r, s, last=False):\n    c = C(\"ictal\", \"measure\", r, s, last)\n    w = {m: wins(c, m) for m in (\"DI\", \"ANM\")}\n    top = order(c)[:2]\n    ok = {m: m in top and len(w[m]) >= 3 for m in w}\n    return {2: RP, 1: PP, 0: NP}[sum(ok.values())], f\"two highest medians {top}; DI beats {w['DI']}; ANM beats {w['ANM']}\"\n\nshow(\"ictal\", \"measure\")\njudge(\"fig6c-measures-ictal\", f, R5)\nprint(\"last repeat only:\", *f(\"\", 0, True))\ncontrib_plot(\"ictal\", \"measure\", [\"DI\", \"ANM\"])\n\n#%% md\n@@R:fig6c-measures-ictal@@\n\n## Summary\n\n#%% code summary\nS = pd.DataFrame({k: dict(outcome=v[\"outcome\"], seed_sensitive=v[\"seed_sensitive\"], readings_that_differ=\", \".join(f\"{r}: {o}\" for r, o in v[\"readings\"].items() if o != v[\"outcome\"])) for k, v in OUTCOME.items()}).T\nprint(S.to_string())\nprint(S.outcome.value_counts().to_dict(), f\"| {len(S)} claims | {time.time() - T0:.0f} s in all\")\n\n#%% md\n@@SUMMARY@@\n"
}
```

```
Fri Jan  1 10:38:39 UTC 2027
HUP060 2 
HUP117 6 
HUP116 3 
all 840.4467244148254
55
Fri Jan  1 10:52:42 UTC 2027
Shell cwd was reset to 
[This command modified 1 file you've previously read: entries/karimi-rouzbahani-2025/forest.py. Call Read before editing.]
```

```
File created successfully at: /tmp/claude-1001/w/nb_src.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > devrun.py <<'E'
import os,sys,re,io,pickle,glob,time,contextlib,traceback
part,fast,thr=sys.argv[1],int(sys.argv[2]),sys.argv[3]; os.environ["NUMBA_NUM_THREADS"]=thr
E="entries/karimi-rouzbahani-2025"; sys.path.insert(0,E)
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
W=os.environ["TMPDIR"]+"/w/"; D=W+"dev_"+part+"/"; os.makedirs(D,exist_ok=True)
for f in glob.glob(D+"*"): os.remove(f)
cells=[]
for b in re.split(r"(?m)^#%% ",open(W+"nb_src.py").read())[1:]:
    h,_,t=b.partition("\n"); cells.append((h.split(),t))
code=[(h[1] if len(h)>1 else "code%d"%i,t) for i,(h,t) in enumerate(cells) if h[0]=="code"]
i6=next(i for i,(n,t) in enumerate(code) if "RUN = {}" in t)
if part=="A": sel=code[:i6]
else: sel=[c for c in code[:i6] if c[0].startswith("code") or "ck = pd.DataFrame" in c[1]]+code[i6:]
ns={"__name__":"__main__"}; cur=[None,0]
def show():
    cur[1]+=1; plt.savefig(D+cur[0].replace(":","_")+"_%d.png"%cur[1]); plt.close("all")
for n,t in sel:
    cur[:]=[n,0]; t=t.replace("OUT = sf.analyse_all(jobs)","import pickle,glob; OUT={s: pickle.load(open(W+'out2/%s.pkl'%s,'rb')) for s in SUBS}"); ns["W"]=W if "analyse" in t or "pickle" in t else ns.get("W")
    buf=io.StringIO(); t0=time.time()
    with contextlib.redirect_stdout(buf):
        try: exec(compile(t,n,"exec"),ns)
        except Exception: traceback.print_exc(file=buf); print("FAILED")
    plt.show=show
    if fast and "st" in ns and not hasattr(ns["st"],"_o"):
        st=ns["st"]; st._o=st.classify
        def g(*a,**k): k["draws"]=1; k["repeats"]=1; return st._o(*a,**k)
        st.classify=g
    s=buf.getvalue(); open(D+"out.txt","a").write("\n==== %s (%.0f s)\n%s"%(n,time.time()-t0,s))
    if "FAILED" in s: print(n,s[-900:])
print(part,"done")
E
. v/bin/activate; (time python devrun.py A 0 1) > a.log 2>&1 & (cd $TMPDIR/w; . v/bin/activate; time python devrun.py B 1 3) > $TMPDIR/w/b.log 2>&1 & wait; cat $TMPDIR/w/a.log $TMPDIR/w/b.log; date -u
```

```
sanity:8: RuntimeWarning: invalid value encountered in divide
A done

real	0m38.040s
user	0m23.429s
sys	0m3.037s
claim:fig6a-interictal-above-chance:21: MatplotlibDeprecationWarning: vert: bool was deprecated in Matplotlib 3.11 and will be removed in 3.13. Use orientation: {'vertical', 'horizontal'} instead.
claim:fig6a-interictal-above-chance:21: MatplotlibDeprecationWarning: vert: bool was deprecated in Matplotlib 3.11 and will be removed in 3.13. Use orientation: {'vertical', 'horizontal'} instead.
claim:figs5-epochs-above-chance runs, 42 s
Traceback (most recent call last):
  File "/tmp/claude-1001/w/devrun.py", line 21, in <module>
    try: exec(compile(t,n,"exec"),ns)
         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "claim:figs5-epochs-above-chance", line 28, in <module>
NameError: name 'EP' is not defined. Did you mean: 'RP'?
FAILED

claim:figs5-interictal-epochs-equal sign: + when the earlier epoch has the higher mean AUC
Traceback (most recent call last):
  File "/tmp/claude-1001/w/devrun.py", line 21, in <module>
[... 29 more lines not kept]
```

**Agent**

Part A runs cleanly. I'll move `EP` to the tools cell, fix the boxplot deprecation, and read part A's output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("nb_src.py").read()
s=s.replace('EP = ["early", "mid", "late"]\n','',1).replace('_cache = {}\n','EP = ["early", "mid", "late"]\n_cache = {}\n',1).replace("vert=False","orientation=\"horizontal\"")
open("nb_src.py","w").write(s)
E
cat dev_A/out.txt | cut -c1-420 | head -330
```

```
==== code1 (10 s)
1343 files, 319 recordings, 57 patients, 55 with both periods

==== code3 (0 s)
55 patients, 316 recordings, 9 s since the start

==== sanity (0 s)
recordings per period: {'ictal': 208, 'interictal': 111} | in the 55 patients: {'ictal': 207, 'interictal': 109}
patients without interictal: ['HUP158'] | without ictal: ['HUP165'] | with one interictal: ['HUP064']
implant {'SEEG': 35, 'ECOG': 20} | outcome S (Engel I), F (Engel II-IV) {'S': 36, 'F': 19}
the paper's Table 1: SEEG 35, ECoG 20; Engel I 35, Engel II-IV 20
outcome S against Engel class 1: True

sampling rates (Hz): {512.0: 165, 1024.0: 78, 500.0: 69, 256.0: 7}
JSON duration against the EDF header, largest difference (s): 0.004
channel names equal between channels.tsv and EDF, all recordings: True | units in the EDF: {'uV'}
flat contacts in any epoch: 0 | median SD per recording 21.7 to 510.6 uV | largest |value| 40163 uV
spectral factorisations converged: 1032268 of 1037013 | negative directed information pairs: 18

seizure onset (s): 120 to 120 | seizure length (s): 5.0 to 1128.0, median 68.0, 2 under 6 s (epochs overlap)
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cut -c1-420 dev_A/out.txt | tail -n +331
```

```
<persisted-output>
Output too large (41.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/15c8349a-88d5-4dc7-916f-eee6677982ff/tool-results/bnn2jh9lc.txt

Preview (first 2KB):
ANM                9.42+            6.57+              356+    9.42+      6.57+       356+
IGCI               1.09-            3.58-            0.321-    1.09-      3.58-     0.321-
CDS               0.768+           0.271+            0.384+   0.768+     0.271+     0.384+
RECI               11.9+            2.42+         2.45e+03+    11.9+      2.42+  2.45e+03+
CCE               0.231+           0.534+             41.5+   0.231+     0.534+      41.5+
DI                0.279-           0.204-             7.05+   0.279-     0.204-      7.05+
GD                 0.55+           0.359+            0.261-    0.55+     0.359+     0.261-
PSI                14.1+           0.252+             7.42+    14.1+     0.252+      7.42+
DTF               0.853+           0.254+             6.64+   0.304-     0.204-     0.204-
DCOH               2.79+           0.569+              375+   0.269+     0.321+      2.73+
PDCOH             0.853+           0.254+             6.64+   0.304-     0.204-     0.204-
SGC                1.98+           0.392-            0.527+   3e+14+  3.31e+03+  4.24e+03+
LMFIT               196+             108+            6e+05+     196+       108+     6e+05+
criterion applied to each reading (claim's own seed):
  main (all a)   not_reproduced        SGC BF ['1.98+', '0.392-', '0.527+'], ANM BF ['9.42+', '6.57+', '356+']
  1b             reproduced            SGC BF ['3e+14+', '3.31e+03+', '4.24e+03+'], ANM BF ['9.42+', '6.57+', '356+']
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -v "^  seed" dev_B/out.txt | cut -c1-520 | sed -n '/variants/,$p'
```

```
interictal variants, 64 s
ictal main and readings, 166 s
ictal variants, 184 s

==== claim:fig6a-interictal-above-chance (0 s)
criterion applied to each reading (claim's own seed):
  main (all a)   reproduced            n 54, median AUC classes 0.674, scores 0.807, chance 0.500; BF two-sample 9.5e+14 (c) 3e+20 (d), paired 5.2e+12 (c) 8.4e+15 (d)
  1b             reproduced            n 54, median AUC classes 0.702, scores 0.798, chance 0.494; BF two-sample 3.9e+17 (c) 4.1e+22 (d), paired 9e+13 (c) 9.9e+16 (d)
  2b             reproduced            n 54, median AUC classes 0.692, scores 0.791, chance 0.494; BF two-sample 4.2e+15 (c) 3.8e+21 (d), paired 6e+11 (c) 6.1e+16 (d)
  3b             reproduced            n 54, median AUC classes 0.692, scores 0.806, chance 0.492; BF two-sample 6.8e+16 (c) 1.8e+24 (d), paired 1.6e+12 (c) 2.5e+16 (d)
  4b             reproduced            n 55, median AUC classes 0.675, scores 0.807, chance 0.499; BF two-sample 3.8e+15 (c) 1.1e+21 (d), paired 1.5e+13 (c) 2.3e+16 (d)
  5b  b fb ob lb db sb reproduced            n 54, median AUC classes 0.696, scores 0.794, chance 0.493; BF two-sample 9.2e+20 (c) 6.8e+23 (d), paired 2.5e+16 (c) 3.9e+17 (d)
  fb ob lb db sb  b bb yb  b cb ob nb tb ab cb tb reproduced            n 52, median AUC classes 0.671, scores 0.780, chance 0.488; BF two-sample 5.3e+10 (c) 1.3e+13 (d), paired 7.2e+07 (c) 1.7e+10 (d)
  pb eb rb  b rb eb cb ob rb db ib nb gb reproduced            n 54, median AUC classes 0.706, scores 0.788, chance 0.493; BF two-sample 8.4e+15 (c) 2.6e+17 (d), paired 4.2e+11 (c) 1.2e+13 (d)
five seeds, deciding reading:
OUTCOME fig6a-interictal-above-chance reproduced | seed sensitive: False
range of the plotted values 0.17 to 0.98 (axis 0.2 to 1.02)
by implant, median AUC: {'ECOG': 0.659, 'SEEG': 0.689} | patients above their chance: 51 | without both classes: ['HUP179']

==== claim:fig6a-ictal-above-chance (0 s)
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -v "^  seed" dev_A/out.txt | cut -c1-330 | sed -n '/claim:figs3-interictal/,$p' | grep -vE "^(CDS_raw|CCE5|DI5)" | head -330
```

```
==== claim:figs3-interictal-out-strength (0 s)
interictal, out: signed BF per measure (last three rows: variants of the measure)
        main (all a)         1b         4b      1b 4b paired, main  diff main SOZ higher in
ANM             402+       402+       679+       679+         130+      0.062         40/54
IGCI          0.289-     0.289-     0.289-     0.289-       0.275-     -0.010         25/54
CDS            1.87-      1.87-      2.97-      2.97-        1.09-     -0.028         22/54
RECI       4.49e+03+  4.49e+03+     1e+04+     1e+04+         260+      0.119         40/54
CCE        1.29e+03+  1.29e+03+  1.62e+03+  1.62e+03+         161+      0.104         41/54
DI             84.7+      84.7+       111+       111+        17.9+      0.095         39/54
GD            0.492-     0.492-     0.473-     0.473-        1.52-     -0.030         17/54
PSI            1.47+      1.47+      1.07+      1.07+       0.922+      0.029         34/54
DTF           2e+05+       2.3-     5e+05+      3.13-       5e+04+      0.101         38/54
DCOH          1e+05+     0.343-     3e+05+     0.313-       3e+04+      0.095         42/54
PDCOH         2e+05+       2.3-     5e+05+      3.13-       5e+04+      0.101         38/54
SGC           0.203+       371+     0.202+       593+       0.149+      0.001         24/54
LMFIT         6e+04+     6e+04+     2e+05+     2e+05+    5.88e+03+      0.150         43/54
criterion applied to each reading (claim's own seed):
  main (all a)   not_reproduced        SOZ higher: ['ANM', 'RECI', 'CCE', 'DI', 'DTF', 'DCOH', 'PDCOH', 'LMFIT']; non-SOZ higher: []
  1b             partially_reproduced  SOZ higher: ['ANM', 'RECI', 'CCE', 'DI', 'SGC', 'LMFIT']; non-SOZ higher: []
  4b             not_reproduced        SOZ higher: ['ANM', 'RECI', 'CCE', 'DI', 'DTF', 'DCOH', 'PDCOH', 'LMFIT']; non-SOZ higher: []
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > inv.py <<'E'
import sys,os,pickle,numpy as np,warnings; warnings.filterwarnings("ignore"); sys.path.insert(0,"entries/karimi-rouzbahani-2025"); import seeg_flow as sf
from concurrent.futures import ThreadPoolExecutor
W=os.environ["TMPDIR"]+"/w/"; recs,jobs=pickle.load(open(W+"jobs.pkl","rb"))
q=recs[(recs["sub"]=="HUP111")&(recs.period=="ictal")].set_index("run")
h=sf.edf_header(q.url[2]); X={k:sf.read_edf(q.url[k],sf.edf_header(q.url[k]),0,241) for k in(2,4)}
d=X[2]!=X[4]; print("differing",d.sum(),"of",d.size,"channels",[h["labels"][c] for c in np.nonzero(d.any(1))[0]][:12],d.any(1).sum(),"samples",np.nonzero(d.any(0))[0][[0,-1]],d.any(0).sum(), "labels equal",h["labels"]==sf.edf_header(q.url[4])["labels"])
c=np.nonzero(d.any(1))[0]; s=np.nonzero(d.any(0))[0]; print(X[2][c[:3]][:,s[:8]],X[4][c[:3]][:,s[:8]])
for s in ("HUP144",):
  for r in recs[recs["sub"]==s].to_dict("records"):
    hd=sf.edf_header(r["url"]); t=120 if r["period"]=="ictal" else 60; x=sf.read_edf(r["url"],hd,t,min(t+10,hd["n_records"])); i,j=hd["labels"].index("RA9"),hd["labels"].index("RA10"); k=hd["labels"].index("RA8")
    print(r["period"],r["run"],np.corrcoef(x[i],x[j])[0,1],np.abs(x[i]-x[j]).max(),x[i].std(),np.corrcoef(x[i],x[k])[0,1])
def fl(j):
    r=[a for a in j["recs"] if a["period"]=="ictal"][0]; hd=sf.edf_header(r["url"]); x=sf.read_edf(r["url"],hd,90,150)[j["contacts"]["index"]]; L=np.abs(np.diff(x.reshape(len(x),60,-1),axis=2)).mean(2); z=np.median(L[:,:25],1)==0
    return j["sub"],list(j["contacts"].name[z]),[int((L[i]==0).sum()) for i in np.nonzero(z)[0]],list(j["contacts"].soz[z]),list(j["contacts"]["pool"][z])
with ThreadPoolExecutor(4) as ex: print([v for v in ex.map(fl,jobs) if v[1]])
import glob
for f in sorted(glob.glob(W+"out2/*.pkl")):
    o=pickle.load(open(f,"rb")); 
    for r,c in zip(o["recs"],o["check"]):
        if c["twins"]: print(o["sub"],r,c["twins"])
small=pickle.load(open(W+"small.pkl","rb")); k=[l for l in small["README"].decode().splitlines()]; import re; print([l[max(0,l.find("58")-60):l.find("58")+300] for l in k if "58" in l]); print([x for l in k for x in re.findall(r"[^.]*MNI[^.]*\.",l)][:4])
E
python inv.py
```

**Agent calls Bash**

```bash
cd paper 2>/dev/null && ls; grep -rn -i "table S1" --include=*.txt . | head; f=$(ls | grep -i supp | head -1); grep -n "HUP\|Engel" *supp*.txt 2>/dev/null | head -90
```

```
differing 5195 of 12532000 channels ['EKG1', 'EKG2', 'LAST1', 'LAST2', 'LAST3', 'LAST4', 'LDA1', 'LDA2', 'LDA3', 'LDA4', 'LDH1', 'LDH2'] 104 samples [120175 120224] 50 labels equal True
[[0. 0. 0. 0. 0. 0. 0. 0.]
 [0. 0. 0. 0. 0. 0. 0. 0.]
 [0. 0. 0. 0. 0. 0. 0. 0.]] [[-5293.35469596 -5362.0202945  -5232.31860838 -5375.75341421
  -5706.87418936 -5651.94171054 -5754.17715724 -5703.82238499]
 [-3591.97375448 -3607.23277638 -3622.49179828 -3674.37247272
  -3666.74296178 -3640.80262455 -3646.90623331 -3605.70687419]
 [  483.71099413   485.23689631   468.45197223   431.83031968
    474.55558099   479.13328756   482.18509194   515.75494011]]
ictal 1 0.9999129724295689 3.0518043793392877 63.25410509700061 0.9327991294817157
ictal 2 0.9999731724969502 3.051804379339302 113.18198381950684 0.5278294191686044
ictal 3 0.999977343015544 3.051804379339302 125.04186412358084 0.44636041765793605
ictal 4 0.9999835965555554 3.0518043793393304 145.4286049332519 0.191227637281307
ictal 5 0.9999898513843938 3.0518043793393304 186.52693569186397 0.08876207806579646
interictal 1 0.9999258400126252 3.0518043793392877 67.4779217437313 0.8276595448486873
interictal 2 0.9999505199417561 3.0518043793392806 80.86391633174897 0.926481214896523
[('HUP160', ['RL1'], [60], [False], [True])]
HUP133 ('ictal', 1) [('LB1', 'LB2')]
HUP133 ('ictal', 2) [('LB1', 'LB2')]
HUP133 ('ictal', 3) [('LB1', 'LB2')]
[... 9 more lines not kept]
```

```
10.1162-netn_a_00454.supp-netn-9-2-798-s001.pdf
10.1162-netn_a_00454.txt
./10.1162-netn_a_00454.txt:33:This study uses a well-structured open-access intracranial dataset that brings together data from multiple centres ( Bernabei et al., 2022 ; Kini et al., 2019 ). The dataset includes 57 patients who had been implanted with either subdural grid/strip (termed “electrocorticography” [ECoG]) or stereoelectroencephalography (SEEG) as their presurgical workup and subsequently treated with surgical resection or laser ablation. Two patients’ data were excluded from our analyses as one patient had no interictal and the other no ictal recording data for analyses. A summary of patients’ demographic information and the dataset is provided in Table 1 (see patients’ detailed demographics in Supporting Information Table S1 ). Clinically determined seizure onset channels were provided in the dataset. Each patient had two interictal recordings and between 1 and 5 ( mean = 3.7) ictal recordings/seizures (110 interictal and 204 ictal recordings over all patients). The interictal data were selected from awake brain activities determined both by the selection of daytime recordings (8 am–8 pm) and the use of a custom non-rapid-eye-movement sleep detector (explained in detail in Bernabei et al., 2022 ). The interictal data were at least 2 hr before the beginning of a seizure and at least 2 hr after a subclinical seizure, 6 hr after a focal seizure and 12 hr after a generalised seizure, free of spikes and HFOs if possible, and not within the first 72 hr of recording to minimise immediate implant and anaesthesia effects. EZs/resected areas ranged from frontal to frontoparietal, mesiofrontal, temporal, mesiotemporal, parietal, and insular areas. Bad channels, as marked in the original dataset, were excluded from analyses. An average of 105.6 contacts ( std = 38.04) per patient remained after bad channels were removed.
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > inv2.py <<'E'
import sys,os,pickle,io,re,numpy as np,pandas as pd,warnings; sys.path.insert(0,"entries/karimi-rouzbahani-2025"); import seeg_flow as sf
W=os.environ["TMPDIR"]+"/w/"; recs,jobs=pickle.load(open(W+"jobs.pkl","rb"))
from concurrent.futures import ThreadPoolExecutor
def scan(a):
    j,r=a; h=sf.edf_header(r["url"]); x=sf.load_epochs(r,h)[:,j["contacts"]["index"]]; s=x.std(2); u=np.unique(np.concatenate([p for q in j["draws"].values() for p in q]))
    return [(j["sub"],r["period"],r["run"],j["contacts"].name[c],s[:,c].round(9).tolist(),bool(j["contacts"].soz[c]),c in u) for c in np.nonzero((s<.5).any(0))[0]]
import time; t=time.time()
todo=[(j,r) for j in jobs for r in j["recs"]]
with ThreadPoolExecutor(8) as ex: out=[v for o in ex.map(scan,todo) for v in o]
print(time.time()-t,len(out)); [print(v) for v in out]
import pymupdf
d=pymupdf.open("paper/10.1162-netn_a_00454.supp-netn-9-2-798-s001.pdf"); txt="\n".join(p.get_text() for p in d)
p=sf.tsv(pickle.load(open(W+"small.pkl","rb"))["participants.tsv"])
i=txt.find("HUP"); print(txt[:1500]); 
E
python inv2.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/karimi-rouzbahani-2025; python3 - <<'E'
p="seeg_flow.py"; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''    """(3, channels, 512) at 256 Hz, notch filtered, reading only the seconds around each epoch."""
    starts, (w0, w1) = epoch_starts(rec)
    fs, out = int(round(rec["fs"])), []''','''    """(3, channels, 512) at 256 Hz, notch filtered, reading only the seconds around each epoch; and
    (3, channels), true where the stored trace is constant there."""
    starts, (w0, w1) = epoch_starts(rec)
    fs, out, flat = int(round(rec["fs"])), [], []''')
r('''        x = resample_poly(read_edf(rec["url"], hdr, a, b), FS''','''        raw = read_edf(rec["url"], hdr, a, b)
        flat.append((raw == raw[:, :1]).all(1))
        x = resample_poly(raw, FS''')
r('''    return np.stack(out)


# ------------------------------------------------------------------------------------ contacts''','''    return np.stack(out), np.stack(flat)


# ------------------------------------------------------------------------------------ contacts''')
r('''        return h, load_epochs(r, h)''','''        return (h,) + load_epochs(r, h)''')
r('''for r, (h, X) in zip(''','''for r, (h, X, flat) in zip(''')
r('''            x = X[:, chan]
''','''            x, flat = X[:, chan], flat[:, chan]
            x[flat] = np.random.default_rng(0).normal(size=(int(flat.sum()), x.shape[2]))   # placeholder, never used
''')
r('''flat=int((x.std(2) == 0).sum()),''','''flat=[names[i] for i in np.nonzero(flat.any(0))[0]],''')
r('''            r3 = np.min([np.abs(np.corrcoef(v)) for v in x], 0) if c["flat"] == 0 else np.eye(len(union))
''','''            r3 = np.min([np.abs(np.corrcoef(v)) for v in x], 0)
''')
r('''                good = x[e].std(1) > 0
                M, gd, nconv = pw.all_measures(np.where(good[:, None], x[e], np.random.default_rng(0).normal(
                    size=x[e].shape)) if not good.all() else x[e])
''','''                good = ~flat[e]
                M, gd, nconv = pw.all_measures(x[e])
''')
r('''                        F = node_metrics(M, gd, len(union), sel)
                        F[~good[sel]] = np.nan
''','''                        F = np.full((len(sel), len(MEASURES), len(METRICS)), np.nan)
                        F[good[sel]] = node_metrics(M, gd, len(union), sel[good[sel]])   # without constant traces
''')
open(p,"w").write(s)
E
cd $TMPDIR/w; . v/bin/activate; mkdir -p old; mv out2/HUP138.pkl out2/HUP160.pkl old/; python full.py HUP138,HUP160 | tail -3
python - <<'E'
import pickle,os,re,pymupdf,sys,pandas as pd
sys.path.insert(0,"entries/karimi-rouzbahani-2025"); import seeg_flow as sf
W=os.environ["TMPDIR"]+"/w/"
for s in ("HUP138","HUP160"): print(s,[(r,c["flat"],c["twins"]) for o in [pickle.load(open(W+"out2/%s.pkl"%s,"rb"))] for r,c in zip(o["recs"],o["check"])])
d=pymupdf.open("paper/10.1162-netn_a_00454.supp-netn-9-2-798-s001.pdf"); txt="\n".join(p.get_text() for p in d)
rows=re.findall(r"\b([SF]) *\n *([1-4][A-D])? *\n* *(RESECTION|ABLATION)",txt); print(len(rows)); 
p=sf.tsv(pickle.load(open(W+"small.pkl","rb"))["participants.tsv"]); q=p[~p.participant_id.str.contains("HUP132|HUP158|HUP165")]
print(pd.Series([r[0] for r in rows]).value_counts().to_dict(), len(q))
a=[r[:2] for r in rows]; b=list(zip(q.outcome,q.engel))
import difflib; [print(x, a[x[1]:x[2]], b[x[3]:x[4]], list(q.participant_id)[x[3]:x[4]]) for x in difflib.SequenceMatcher(None,a,b).get_opcodes() if x[0]!="equal"]
E
grep -n -i "Engel" paper/*.txt | grep -i -n "table 1\|35\|20 " | cut -c1-600 | head; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("nb_src.py").read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
r('''label = lambda r: "main (all a)" if r == "" else " ".join(c + "b" for c in r)''','''label = lambda r: "main (all a)" if r == "" else " ".join(c + "b" for c in r) if set(r) <= set("1234") else r''')
r('''name = lambda r: label(r) if set(r) <= set("1234") else r\n''','')
r('[name(k) for k in KINDS]','[label(k) for k in KINDS]')
r('{label(r):14s}','{label(r):16s}')
r('''print("flat contacts in any epoch:", int(ck.flat.sum()), f"| median SD''','''print("contacts with a constant trace, left out of that recording:", [(r.sub, r.period, r.run, r.flat) for r in ck.itertuples() if r.flat])
print(f"median SD''')
r('''    L = L / np.median(L[:, :25], 1, keepdims=True)              # relative to the contact's own baseline
''','''    b = np.median(L[:, :25], 1, keepdims=True)                  # the contact's own baseline
    L, j = L[b[:, 0] > 0] / b[b[:, 0] > 0], j[b[:, 0] > 0]      # without constant traces
''')
r('''    print(f"run {a} against run {b}: {X[a].shape[0]} channels, {X[a].shape[1]} samples, largest difference {np.abs(X[a] - X[b]).max():.1f} uV, identical samples {(X[a] == X[b]).mean():.1%}")
fs = int(q.fs[2])''','''    d = (X[a] != X[b]).any(0)
    print(f"run {a} against run {b}: {X[a].shape[0]} channels, {d.size} samples; samples that differ in any channel: {d.sum()}, from sample {np.nonzero(d)[0][0]} to {np.nonzero(d)[0][-1]}")
fs = int(q.fs[2])
n = X[2].shape[1] - 2 * fs
print(f"largest difference before the last 2 s: run 2 and 4 {np.abs(X[2] - X[4])[:, :n].max():.1f} uV, run 2 and 5 {np.abs(X[2] - X[5])[:, :n].max():.1f} uV")
print("values where runs 2 and 4 differ, first channel: run 2", X[2][0, (X[2] != X[4]).any(0)][:4], "run 4", X[4][0, (X[2] != X[4]).any(0)][:4].round(1))''')
r('''largest difference {np.abs(X[2] - X[b]).max():.0f} uV over all channels"''','''largest difference {np.abs(X[2] - X[b])[:, :n].max():.0f} uV over all channels"''')
# twins
a=s.index("### Two contacts of HUP133"); b=s.index("#%% md\n### One recording of HUP180")
s=s[:a]+'''### Pairs of contacts that carry one signal, in HUP133 and HUP144

#%% code finding-twin-contacts
fig, ax = plt.subplots(1, 3, figsize=(11, 3))
SHOW = {("HUP133", "ictal", 1): 0, ("HUP133", "interictal", 1): 1, ("HUP144", "ictal", 5): 2}
for s, (a, b, c) in {"HUP133": ("LB1", "LB2", "LB3"), "HUP144": ("RA9", "RA10", "RA8")}.items():
    for r in recs[recs["sub"] == s].sort_values(["period", "run"]).to_dict("records"):
        hd = sf.edf_header(r["url"])
        t = int(r["onset"]) if r["period"] == "ictal" else 60
        x = sf.read_edf(r["url"], hd, t, min(t + 10, hd["n_records"]))
        i, j, l = (hd["labels"].index(v) for v in (a, b, c))
        st2 = sf.tsv(small[r["base"] + "_channels.tsv"]).set_index("name").loc[[a, b], "status"].tolist()
        print(f"{s} {r['period']} {r['run']}: {a} and {b} r = {np.corrcoef(x[i], x[j])[0, 1]:.6f}, largest difference {np.abs(x[i] - x[j]).max():.1f} uV, SD {x[i].std():.0f} uV | next contact {c}: r = {np.corrcoef(x[i], x[l])[0, 1]:.3f} | status {st2}")
        if (s, r["period"], r["run"]) in SHOW:
            p = ax[SHOW[s, r["period"], r["run"]]]
            n = int(2 * r["fs"])
            p.plot(np.arange(n) / r["fs"], x[i, :n], color=ORANGE, lw=3, alpha=.6, label=a)
            p.plot(np.arange(n) / r["fs"], x[j, :n], color="k", lw=.8, label=b)
            p.set_title(f"{s} {r['period']} run {r['run']}" + (": one signal" if np.abs(x[i] - x[j]).max() < 4 else " (reference: two signals)"), fontsize=10)
            p.set(xlabel="time (s)", ylabel="uV"); p.legend(frameon=False, ncol=2)
print("one step of the files' 16-bit scale is", round(hd["scale"], 2), "uV")
plt.tight_layout(); plt.show()

#%% md
### Constant traces marked good

#%% code finding-flat-contacts
for s, c in {"HUP138": "RF04", "HUP160": "RL1"}.items():
    for r in recs[recs["sub"] == s].sort_values(["period", "run"]).to_dict("records"):
        hd = sf.edf_header(r["url"])
        k = int(hd["n_records"]) // 2
        x = sf.read_edf(r["url"], hd, k, k + 10)[hd["labels"].index(c)]
        q = sf.tsv(small[r["base"] + "_channels.tsv"]).set_index("name").status[c]
        print(f"{s} {r['period']} {r['run']}: {c} ranges {x.min():.1f} to {x.max():.1f} uV over 10 s in mid file, status {q}")
# No plot: a constant trace is a straight line, and the printed range shows it.

'''+s[b:]
r('''print("README:", [l.strip()[:160] for l in readme.splitlines() if "58" in l])''','''i = readme.find("58 subjects")
print("README:", repr(readme[i - 12:i + 40]))''')
r('''print("README on coordinates:", [l.strip()[:200] for l in readme.splitlines() if "MNI" in l])''','''i = readme.find("MNI")
print("README on coordinates:", repr(readme[i - 45:i + 12]))
print("HUP157 in participants.tsv:", people.loc["HUP157", ["outcome", "engel"]].to_dict(), "| the paper's Table S1 gives F, 3A for the same row; Engel I in the 55:", int((people.loc[SUBS].outcome == "S").sum()), "here, 35 in the paper")
print("CHANGES on outcomes:", [l.strip() for l in small["CHANGES"].decode("utf-8-sig").splitlines() if "outcome" in l.lower() or "engel" in l.lower()])''')
r('''def groups(r, s):
    return {(p, k, g): tests(G(p, k, r, s)[0][w]) for p, k in (("interictal", "in"), ("ictal", "out")) for g, w in (("I", good), ("II-IV", ~good))}


def f(r, s):
    t = groups(r, s)''','''def groups(r, s, good=good):
    return {(p, k, g): tests(G(p, k, r, s)[0][w]) for p, k in (("interictal", "in"), ("ictal", "out")) for g, w in (("I", good), ("II-IV", ~good))}


def f(r, s, good=good):
    t = groups(r, s, good)''')
r('''judge("figs1-engel-groups-similar", f, R14)
''','''judge("figs1-engel-groups-similar", f, R14)
print("with HUP157 in Engel II-IV, as in the paper's Table S1:", *f("", 0, good & (np.array(SUBS) != "HUP157")))
''')
r('''#%% md
@@SUMMARY@@''','''#%% md
**Which readings give the paper's pattern.** For each panel, the number of measures (of 13) whose evidence agrees with the paper's: BF > 10 with SOZ higher, BF > 10 with SOZ lower, or neither. This decides no outcome. It is meant for the paper's authors, who can say which reading they used.

#%% code reading-match
PANELS = {"3A interictal in": ("interictal", "in", SINK5, ["CDS"]), "3B ictal out": ("ictal", "out", ["ANM", "SGC"], []),
          "S3 interictal out": ("interictal", "out", ["ANM", "SGC"], ["CDS"]), "S3 ictal in": ("ictal", "in", ["ANM"], ["CDS"]),
          "5A passage time": ("interictal", "fpt", SINK5, []), "5A eccentricity": ("interictal", "ecc", ECC5, []),
          "5A clustering": ("interictal", "cc", ["ANM", "DI", "DCOH"], ["CDS"]), "5A betweenness": ("interictal", "btw", ["ANM", "RECI", "LMFIT"], ["CDS"]),
          "5B eccentricity": ("ictal", "ecc", EI, []), "5B betweenness": ("ictal", "btw", ["RECI", "DCOH", "SGC"], ["IGCI"])}
RR = ["", "1", "2", "12", "3", "13"]
rows = {}
for nm, (p, k, up, down) in PANELS.items():
    want = {m: 1 if m in up else -1 if m in down else 0 for m in M13}
    rows[nm] = [sum(want[m] == (0 if not t.BF[m] > 10 else int(np.sign(t["diff"][m]))) for m in M13) for t in (G(p, k, r)[1] for r in RR)]
T = pd.DataFrame(rows, index=[label(r) for r in RR]).T
print(T.to_string()); print("total of 130:", T.sum().to_dict())

#%% md
@@SUMMARY@@''')
open("nb_src.py","w").write(s)
d=open("devrun.py").read()
i=d.index("    if fast and"); j=d.index("    s=buf.getvalue()")
d=d[:i]+'''    if "st" in ns and not hasattr(ns["st"],"_o"):
        import hashlib,inspect; st=ns["st"]; st._o=st.classify; os.makedirs(W+"cache",exist_ok=True); src=open(E+"/forest.py").read()+inspect.getsource(st._o)+inspect.getsource(st.features)
        def g(o,p,rng,**k):
            key=W+"cache/"+hashlib.md5(repr((list(o),p,sorted(k.items()),rng.bit_generator.state,src)).encode()).hexdigest()
            if not os.path.exists(key): v=st._o(o,p,rng,**k); pickle.dump((v,rng.bit_generator.state),open(key+"t","wb")); os.rename(key+"t",key)
            v,s=pickle.load(open(key,"rb")); rng.bit_generator.state=s; return v
        st.classify=g
'''+d[j:]
open("devrun.py","w").write(d)
E
cp nb_src.py nb_run.py; . v/bin/activate; python devrun.py A 0 4 2>&1 | tail -30; python3 - <<'E'
import pickle,os; s=pickle.load(open(os.environ["TMPDIR"]+"/w/small.pkl","rb")); print(s["CHANGES"].decode()[:2500])
E
grep -n -A12 "sanity\|finding\|figs1" dev_A/out.txt | cut -c1-330 | head -150; date -u
```

```
A done
1.1.3 2023-03-22
  - Added correct SOZ listing for HUP 171, 172, 180, 181, 188
1.1.2 2023-03-22
  - Updated success/failure in participants field to reflect most updated Engel assessment
1.1.1 2022-11-21
  - updated participants file and engel score
1.1.0 2022-09-21
  - Added new files

8:==== sanity (0 s)
9-recordings per period: {'ictal': 208, 'interictal': 111} | in the 55 patients: {'ictal': 207, 'interictal': 109}
10-patients without interictal: ['HUP158'] | without ictal: ['HUP165'] | with one interictal: ['HUP064']
11-implant {'SEEG': 35, 'ECOG': 20} | outcome S (Engel I), F (Engel II-IV) {'S': 36, 'F': 19}
12-the paper's Table 1: SEEG 35, ECoG 20; Engel I 35, Engel II-IV 20
13-outcome S against Engel class 1: True
14-
15-sampling rates (Hz): {512.0: 165, 1024.0: 78, 500.0: 69, 256.0: 7}
16-JSON duration against the EDF header, largest difference (s): 0.004
17-channel names equal between channels.tsv and EDF, all recordings: True | units in the EDF: {'uV'}
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; date -u; (time python devrun.py B 0 4) 2>&1 | tail -40; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > snaps.py <<'E'
import requests,io,pandas as pd,json,sys
from concurrent.futures import ThreadPoolExecutor
A="https://openneuro.org/crn/graphql"
q='{ dataset(id:"ds004100"){ snapshots { tag created } } }'; print(requests.post(A,json={"query":q},timeout=60).text[:600])
def files(t):
    r=requests.post(A,json={"query":'{ snapshot(datasetId:"ds004100", tag:"%s"){ files(recursive:true){ filename size id urls directory } } }'%t},timeout=120).json()
    return {f["filename"]:f for f in (r.get("data",{}).get("snapshot") or {}).get("files",[]) if not f["directory"]}
F={}
for t in ("1.1.0","1.1.1","1.1.2","1.1.3"):
    try: F[t]=files(t); print(t,len(F[t]))
    except Exception as e: print(t,repr(e)[:200])
P={}
for t,f in F.items():
    if "participants.tsv" in f:
        p=pd.read_csv(io.BytesIO(requests.get(f["participants.tsv"]["urls"][0],timeout=60).content),sep="\t"); P[t]=p; x=p[p.participant_id.str.contains("HUP157")]; print(t,x.to_string(header=False), p.outcome.value_counts().to_dict())
a=F["1.1.3"]
for t in F:
    if t=="1.1.3": continue
    f=F[t]; d=[n for n in a if n in f and a[n]["id"]!=f[n]["id"]]; print(t,"edf changed",sum(n.endswith("edf") for n in d),"only new",len(set(a)-set(f)),"only old",len(set(f)-set(a)),"channels changed",len([n for n in d if n.endswith("channels.tsv")]),sorted({n[4:10] for n in d if n.endswith("channels.tsv")})[:60], [n for n in d if not n.startswith("sub-")])
if "1.1.2" in F:
    f=F["1.1.2"]
    def s(u): 
        c=pd.read_csv(io.BytesIO(requests.get(u,timeout=60).content),sep="\t"); return sorted(c.name[c.status_description.astype(str).str.contains("soz")])
    for n in [n for n in a if n in f and a[n]["id"]!=f[n]["id"] and n.endswith("channels.tsv")][:45]: print(n.split("/")[-1],"old",s(f[n]["urls"][0]),"new",s(a[n]["urls"][0]))
E
python snaps.py 2>&1 | cut -c1-700
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/dev_A/claim_fig3a-sink-five-measures_1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/dev_A/finding-hup111-duplicate_1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/dev_A/finding-twin-contacts_1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/dev_A/claim_fig3-anm-supports-both_1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/dev_A/claim_figs1-engel-groups-similar_1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/dev_A/claim_figs2-in-strength-stable_1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/dev_A/claim_fig4a-cross-patient-correlation_1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/dev_A/claim_fig4b-within-patient-correlation_1.png"
}
```

```
Fri Jan  1 11:01:56 UTC 2027
reading-match Traceback (most recent call last):
  File "/tmp/claude-1001/w/devrun.py", line 21, in <module>
    try: exec(compile(t,n,"exec"),ns)
         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "reading-match", line 3, in <module>
NameError: name 'ECC5' is not defined
FAILED

B done

real	17m45.344s
user	66m26.761s
sys	0m2.049s
Fri Jan  1 11:19:41 UTC 2027
Shell cwd was reset to
```

```
{"data":{"dataset":{"snapshots":[{"tag":"1.0.0","created":"2022-04-17T19:12:42.000Z"},{"tag":"1.0.1","created":"2022-06-28T14:48:14.000Z"},{"tag":"1.0.2","created":"2022-08-09T03:35:56.000Z"},{"tag":"1.0.3","created":"2022-08-12T16:08:11.000Z"},{"tag":"1.1.0","created":"2022-09-21T20:03:57.000Z"},{"tag":"1.1.1","created":"2022-11-21T19:36:27.000Z"},{"tag":"1.1.2","created":"2023-03-22T17:18:46.000Z"},{"tag":"1.1.3","created":"2023-03-22T21:26:14.000Z"}]}},"extensions":{"openneuro":{"version":"5.14.0"}}}

1.1.0 1343
1.1.1 1343
1.1.2 1343
1.1.3 1343
1.1.0 Empty DataFrame
Columns: [participant_id, age, sex, hand, outcome, therapy, implant, target, lesion_status, age_onset]
Index: [] {'S': 41, 'F': 16}
1.1.1 39  sub-HUP157  25.0  M  L  S  1B  ABLATION  SEEG  MTL  NON-LESIONAL  16.0 {'S': 41, 'F': 17}
1.1.2 39  sub-HUP157  25  M  L  S  1B  ABLATION  SEEG  MTL  NON-LESIONAL  16 {'S': 36, 'F': 22}
1.1.3 39  sub-HUP157  25  M  L  S  1B  ABLATION  SEEG  MTL  NON-LESIONAL  16 {'S': 36, 'F': 22}
1.1.0 edf changed 0 only new 0 only old 0 channels changed 33 ['HUP171', 'HUP172', 'HUP180', 'HUP181', 'HUP188'] ['CHANGES', 'dataset_description.json', 'participants.json', 'participants.tsv']
1.1.1 edf changed 0 only new 0 only old 0 channels changed 33 ['HUP171', 'HUP172', 'HUP180', 'HUP181', 'HUP188'] ['CHANGES', 'dataset_description.json', 'participants.tsv']
1.1.2 edf changed 0 only new 0 only old 0 channels changed 33 ['HUP171', 'HUP172', 'HUP180', 'HUP181', 'HUP188'] ['CHANGES', 'dataset_description.json']
sub-HUP188_ses-presurgery_task-ictal_acq-seeg_run-01_channels.tsv old ['LD10', 'LD11'] new ['LD07', 'LD08', 'LD09', 'LD10', 'LD11', 'LF05', 'LG09', 'LH07', 'LH08', 'LH09', 'LI01', 'LI02', 'LI03', 'LI04', 'LI05', 'LI06', 'LI07', 'LL05']
sub-HUP188_ses-presurgery_task-ictal_acq-seeg_run-02_channels.tsv old ['LD10', 'LD11'] new ['LD07', 'LD08', 'LD09', 'LD10', 'LD11', 'LF05', 'LG09', 'LH07', 'LH08', 'LH09', 'LI01', 'LI02', 'LI03', 'LI04', 'LI05', 'LI06', 'LI07', 'LL05']
sub-HUP1
[... 31 more lines not kept]
```

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

**Agent**

DTF and PDCOH are mathematically identical for pairwise spectra, and Figure S1 prints the same BF for both, so I'll note that. Now part B's results.

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -vE "^(  seed|values per group|Shell)" dev_B/out.txt | cut -c1-560 | sed -n '/variants/,/claim:fig6b-ecc/p'
```

```
interictal variants, 226 s
ictal main and readings, 738 s
ictal variants, 851 s

==== claim:fig6a-interictal-above-chance (0 s)
criterion applied to each reading (claim's own seed):
  main (all a)     reproduced            n 54, median AUC classes 0.687, scores 0.786, chance 0.501; BF two-sample 3.2e+19 (c) 2.3e+28 (d), paired 8.2e+14 (c) 1.5e+20 (d)
  1b               reproduced            n 54, median AUC classes 0.686, scores 0.784, chance 0.500; BF two-sample 6.9e+19 (c) 4.8e+27 (d), paired 6.9e+14 (c) 4.8e+19 (d)
  2b               reproduced            n 54, median AUC classes 0.680, scores 0.780, chance 0.493; BF two-sample 6.4e+20 (c) 2.4e+29 (d), paired 2.9e+15 (c) 1.8e+21 (d)
  3b               reproduced            n 54, median AUC classes 0.692, scores 0.798, chance 0.498; BF two-sample 3.3e+22 (c) 5.2e+30 (d), paired 4.4e+16 (c) 1.1e+20 (d)
  4b               reproduced            n 55, median AUC classes 0.691, scores 0.787, chance 0.501; BF two-sample 1.9e+20 (c) 2.2e+29 (d), paired 2.6e+15 (c) 6.1e+20 (d)
  5 folds          reproduced            n 54, median AUC classes 0.684, scores 0.779, chance 0.499; BF two-sample 1.1e+20 (c) 1.9e+27 (d), paired 4.2e+14 (c) 3.8e+18 (d)
  folds by contact reproduced            n 52, median AUC classes 0.691, scores 0.762, chance 0.498; BF two-sample 2.7e+16 (c) 1.3e+24 (d), paired 2.3e+12 (c) 1.4e+17 (d)
  per recording    reproduced            n 54, median AUC classes 0.688, scores 0.770, chance 0.498; BF two-sample 3.5e+18 (c) 1.3e+26 (d), paired 1.6e+14 (c) 4.2e+18 (d)
five seeds, deciding reading:
OUTCOME fig6a-interictal-above-chance reproduced | seed sensitive: False
range of the plotted values 0.40 to 0.97 (axis 0.2 to 1.02)
by implant, median AUC: {'ECOG': 0.657, 'SEEG': 0.708} | patients above their chance: 52 | without both classes: ['HUP179']

==== claim:fig6a-ictal-above-chance (0 s)
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -E "^==== claim|OUTCOME|^  seed" dev_B/out.txt | cut -c1-420; sed -n '/claim:fig6b-ecc/,$p' dev_B/out.txt | grep -vE "^  seed" | cut -c1-360
```

```
==== claim:fig6a-interictal-above-chance (0 s)
  seed +0     reproduced            n 54, median AUC classes 0.687, scores 0.786, chance 0.501; BF two-sample 3.2e+19 (c) 2.3e+28 (d), paired 8.2e+14 (c) 1.5e+20 (d)
  seed +1000  reproduced            n 54, median AUC classes 0.692, scores 0.789, chance 0.501; BF two-sample 2.8e+19 (c) 1.6e+27 (d), paired 2.8e+14 (c) 6.2e+18 (d)
  seed +2000  reproduced            n 54, median AUC classes 0.689, scores 0.785, chance 0.497; BF two-sample 1.3e+20 (c) 7.3e+28 (d), paired 1.2e+15 (c) 4.7e+20 (d)
  seed +3000  reproduced            n 54, median AUC classes 0.683, scores 0.787, chance 0.498; BF two-sample 1.9e+20 (c) 6.3e+29 (d), paired 4.2e+14 (c) 9e+19 (d)
  seed +4000  reproduced            n 54, median AUC classes 0.684, scores 0.782, chance 0.501; BF two-sample 1.3e+19 (c) 4.9e+28 (d), paired 1.4e+14 (c) 2.8e+19 (d)
OUTCOME fig6a-interictal-above-chance reproduced | seed sensitive: False
==== claim:fig6a-ictal-above-chance (0 s)
  seed +0     reproduced            n 54, median AUC classes 0.665, scores 0.798, chance 0.498; BF two-sample 2.8e+18 (c) 7e+27 (d), paired 7.9e+13 (c) 1.1e+19 (d)
  seed +1000  reproduced            n 54, median AUC classes 0.672, scores 0.797, chance 0.500; BF two-sample 1.8e+18 (c) 9.9e+27 (d), paired 2.5e+13 (c) 1.2e+19 (d)
  seed +2000  reproduced            n 54, median AUC classes 0.665, scores 0.802, chance 0.496; BF two-sample 1.9e+19 (c) 7.2e+27 (d), paired 2.3e+14 (c) 5.3e+19 (d)
  seed +3000  reproduced            n 54, median AUC classes 0.673, scores 0.804, chance 0.504; BF two-sample 1.6e+18 (c) 1.2e+27 (d), paired 5.1e+13 (c) 1.7e+19 (d)
  seed +4000  reproduced            n 54, median AUC classes 0.671, scores 0.808, chance 0.503; BF two-sample 5.9e+18 (c) 5.2e+27 (d), paired 1e+14 (c) 1.7e+19 (d)
OUTCOME fig6a-ictal-above-chance reproduced | seed sensitive: False
==== claim:fig6a-patient-range (0 s)
  seed +0     reproduced            interictal 0.468 to 0.910; ictal 0.471 to 0
[... 265 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("nb_src.py").read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
r('''print("runs,", round(time.time() - t1), "s")
med =''','''rng = np.random.default_rng(sf.seed(c, 4))
for p, q, e in SETS:                                                 # O4 (b): the main runs and one more patient
    T = ES["", 0, p, q, e].copy()
    x = st.classify({v: o for v, o in OUT.items() if "cap" in o["G"]}, p, rng, run=q, epochs=(e,), reading="4")[0]
    T.loc[x.index] = x
    ES["4", 0, p, q, e] = T
print("runs,", round(time.time() - t1), "s")
med =''')
r('ER = ["", "1", "2", "3", "5 folds"]','ER = ["", "1", "2", "3", "4", "5 folds"]')
r('''print("CCE is an entropy of the target''','''i, j = sm.index("DTF"), sm.index("PDCOH")
print("DTF and PDCOH, largest difference:", float(np.abs(sim[:, i] - sim[:, j]).max()), "(for two channels the two formulas are the same, so they count as one measure twice)")
print("CCE is an entropy of the target''')
# labels
r('''    for m in M13:
        c = ORANGE if (x.BF[m] > 10''','''    for m in M13:
        if m == "PDCOH":                                            # the same point as DTF
            continue
        c = ORANGE if (x.BF[m] > 10''')
r('''        a.annotate(m, (u[m], v[m]), xytext=(4, 3), textcoords="offset points", fontsize=8)''','''        a.annotate("DTF, PDCOH" if m == "DTF" else m, (u[m], v[m]), xytext=(4, -10) if m in ("GD", "DI", "DTF") else (4, 3), textcoords="offset points", fontsize=8)''')
r('''    for m in M13:
        named = (p, k, m) in EIGHT''','''    for m in M13:
        if m == "PDCOH":                                            # the same point as DTF
            continue
        named = (p, k, m) in EIGHT''')
r('''        a.annotate(m, (x[m], y[m]), xytext=(4, 3), textcoords="offset points", fontsize=8)''','''        a.annotate("DTF, PDCOH" if m == "DTF" else m, (x[m], y[m]), xytext=(4, 3) if m not in ("DI", "DTF", "RECI", "SGC") else (4, -9), textcoords="offset points", fontsize=8)''')
r('''del X
''','''del X
same_id = {}
for tag in ("1.1.0", "1.1.1", "1.1.2"):
    f = sf.snapshot_files(tag)
    same_id[tag] = sum(f[n]["id"] == files[n]["id"] for n in files if n.endswith(".edf") and n in f)
print("EDF files with the same content id as in 1.1.3, by earlier version:", same_id, "of", len(recs))
''')
open("nb_src.py","w").write(s)
p="entries/karimi-rouzbahani-2025/seeg_flow.py"; t=open(p).read()
t=t.replace("def snapshot_files():","def snapshot_files(tag=TAG):").replace("% (DATASET, TAG))","% (DATASET, tag))"); open(p,"w").write(t)
d=open("devrun.py").read()
d=d.replace('if part=="A": sel=code[:i6]','if part=="A": sel=code[:i6]\nelif part=="C": sel=code'); open("devrun.py","w").write(d)
E
. v/bin/activate; (time python devrun.py C 0 4) 2>&1 | tail -12; ls dev_C | wc -l
python - <<'E'
import glob,os; from PIL import Image
D=os.environ["TMPDIR"]+"/w/dev_C/"; f=sorted(glob.glob(D+"*.png")); print(len(f)); 
for k in range(0,len(f),8):
    im=[Image.open(x).convert("RGB") for x in f[k:k+8]]; w=max(i.width for i in im); cols=[im[:len(im)//2+len(im)%2],im[len(im)//2+len(im)%2:]]
    H=max(sum(i.height for i in c) for c in cols if c); S=Image.new("RGB",(2*w,H),"white")
    for c,col in enumerate(cols):
        y=0
        for i in col: S.paste(i,(c*w,y)); y+=i.height
    S.save(D+"../sheet%d.png"%(k//8)); print(k//8,S.size,[os.path.basename(x)[:-6] for x in f[k:k+8]])
E
grep -A12 "reading-match" dev_C/out.txt; grep -B2 -A45 "^==== summary" dev_C/out.txt | cut -c1-260; grep -E -A22 "claim:fig4b-within" dev_C/out.txt | tail -5;  date -u
```

```
C done

real	0m53.850s
user	0m29.834s
sys	0m3.123s
40
39
0 (1584, 1455) ['claim_fig3-anm-supports-both', 'claim_fig3a-cds-opposite', 'claim_fig3a-seven-insufficient', 'claim_fig3a-sink-five-measures', 'claim_fig3b-eleven-insufficient', 'claim_fig3b-source-anm-sgc', 'claim_fig4a-cross-patient-correlation', 'claim_fig4b-negative-frequency-domain']
1 (1224, 2086) ['claim_fig4b-within-patient-correlation', 'claim_fig5a-betweenness', 'claim_fig5a-clustering-coefficient', 'claim_fig5a-eccentricity', 'claim_fig5a-first-passage-time', 'claim_fig5b-betweenness', 'claim_fig5b-eccentricity', 'claim_fig5b-passage-clustering-inconsistent']
2 (1440, 1049) ['claim_fig6-separate-windows-better', 'claim_fig6a-ictal-above-chance', 'claim_fig6a-interictal-above-chance', 'claim_fig6a-interictal-as-good-as-ictal', 'claim_fig6a-patient-range', 'claim_fig6b-betweenness-lowest', 'claim_fig6b-eccentricity-highest', 'claim_fig6b-measures-di-anm']
3 (1584, 1438) ['claim_fig6c-measures-ictal', 'claim_fig6c-metrics-ictal', 'claim_figs1-engel-groups-similar', 'claim_figs2-in-strength-stable', 'claim_figs2-out-strength-stable', 'claim_figs3-ictal-in-strength', 'claim_figs3-interictal-out-strength', 'claim_figs4-no-demographic-effects']
4 (1872, 979) ['claim_figs5-epochs-above-chance', 'claim_figs5-ictal-early-higher', 'claim_figs5-interictal-epochs-equal', 'finding-hup111-duplicate', 'finding-hup180-soz', 'finding-twin-contacts', 'sanity']
==== reading-match (0 s)
                   main (all a)  1b  2b  1b 2b  3b  1b 3b
3A interictal in              8  12   8     12   8     12
3B ictal out                  9  11   9     11   9     11
S3 interictal out             4   8   4      8   4      8
S3 ictal in                  10  10  10     10  10     10
5A passage time               6  10   6     10   5      6
5A eccentricity               3   6   9     13   3      6
[... 60 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet1.png"
}
```

Result: no output.

**Message**

[Image: original 1224x2086, displayed at 1174x2000. Multiply coordinates by 1.04 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet4.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; for c in fig3a-sink fig3a-cds fig3a-seven fig3b-source fig3b-eleven fig3-anm figs1 figs2-in figs2-out figs3-inter figs3-ictal fig4a fig4b-within fig4b-neg fig5a-first fig5a-ecc fig5a-clu fig5a-bet fig5b-ecc fig5b-bet fig5b-pass; do awk -v c="claim:$c" '/^====/{p=index($0,c)>0} p' dev_C/out.txt | grep -E "^====|^  (main|1b|2b|3b|4b|seed|1b 2b) |^with|^without|correlation over|negative by|share of|^(ANM|IGCI|CDS|RECI|CCE|DI|GD|PSI|DTF|DCOH|PDCOH|SGC|LMFIT) " | cut -c1-330; done > key.txt; wc key.txt; sed -n 1,175p key.txt
```

```
495  5355 47764 key.txt
==== claim:fig3a-sink-five-measures (0 s)
ANM             142+       142+      318+      318+        68.1+      0.061         39/54
IGCI          0.297-     0.297-    0.297-    0.297-       0.283-     -0.011         25/54
CDS            77.1-      77.1-      112-      112-        17.8-     -0.069         18/54
RECI          0.473+     0.473+    0.475+    0.475+       0.415+      0.029         36/54
CCE            2.18+      2.18+     2.75+     2.75+        6.82+      0.048         33/54
DI            4e+06+     4e+06+    7e+06+    7e+06+       4e+04+      0.115         43/54
GD            0.495-     0.495-    0.476-    0.476-        1.55-     -0.030         17/54
PSI            1.56+      1.56+     1.12+     1.12+       0.975+      0.029         34/54
DTF            2.22-     2e+05+     3.02-    4e+05+        7.14-     -0.054         20/54
DCOH          0.323-     8e+04+    0.295-    2e+05+       0.236-     -0.019         21/54
PDCOH          2.22-     2e+05+     3.02-    4e+05+        7.14-     -0.054         20/54
SGC             380+     0.203+      608+    0.202+    4.36e+03+      0.067         41/54
LMFIT      4.14e+03+  4.14e+03+  8.8e+03+  8.8e+03+    2.15e+03+      0.118         43/54
  main (all a)     not_reproduced        2 of 5: ['ANM', 'DI']; BF ANM 142+, DI 4e+06+, DTF 2.22-, DCOH 0.323-, PDCOH 2.22-
  1b               reproduced            5 of 5: ['ANM', 'DI', 'DTF', 'DCOH', 'PDCOH']; BF ANM 142+, DI 4e+06+, DTF 2e+05+, DCOH 8e+04+, PDCOH 2e+05+
  4b               not_reproduced        2 of 5: ['ANM', 'DI']; BF ANM 318+, DI 7e+06+, DTF 3.02-, DCOH 0.295-, PDCOH 3.02-
  1b 4b            reproduced            5 of 5: ['ANM', 'DI', 'DTF', 'DCOH', 'PDCOH']; BF ANM 318+, DI 7e+06+, DTF 4e+05+, DCOH 2e+05+, PDCOH 4e+05+
  seed +0     not_reproduced        2 of 5: ['ANM', 'DI']; BF ANM 142+, DI 4e+06+, DTF 2.22-, DCOH 0.323-, PDCOH 2.22-
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '176,$p' key.txt; sed -n '/^==== sanity/,/^==== finding/p' dev_C/out.txt | grep -E "constant|converged|DTF and|pairs of|JSON" | cut -c1-900; grep -A25 "finding-hup111" dev_C/out.txt | grep -E "EDF files|values where"
```

```
<persisted-output>
Output too large (34.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/15c8349a-88d5-4dc7-916f-eee6677982ff/tool-results/bwf45ryy6.txt

Preview (first 2KB):
DTF                0.76+           0.244+              5.5+   0.265-     0.203-     0.203-
DCOH                2.5+           0.534+              307+   0.296+     0.338+      3.72+
PDCOH              0.76+           0.244+              5.5+   0.265-     0.203-     0.203-
SGC                1.98+           0.405-            0.549+   3e+14+  2.76e+03+  3.12e+03+
LMFIT               173+             101+            6e+05+     173+       101+     6e+05+
  main (all a)     not_reproduced        SGC BF ['1.98+', '0.405-', '0.549+'], ANM BF ['8.1+', '6.58+', '567+']
  1b               reproduced            SGC BF ['3e+14+', '2.76e+03+', '3.12e+03+'], ANM BF ['8.1+', '6.58+', '567+']
  4b               not_reproduced        SGC BF ['2.05+', '0.375-', '0.606+'], ANM BF ['10.5+', '8.86+', '1.1e+03+']
  1b 4b            reproduced            SGC BF ['2e+14+', '2.61e+03+', '2.99e+03+'], ANM BF ['10.5+', '8.86+', '1.1e+03+']
  seed +0     not_reproduced        SGC BF ['1.98+', '0.405-', '0.549+'], ANM BF ['8.1+', '6.58+', '567+']
  seed +1000  not_reproduced        SGC BF ['1.51+', '0.344-', '0.637+'], ANM BF ['14.9+', '13+', '702+']
  seed +2000  not_reproduced        SGC BF ['1.7+', '0.337-', '0.555+'], ANM BF ['9.74+', '8.76+', '481+']
  seed +3000  not_reproduced        SGC BF ['1.75+', '0.359-', '0.581+'], ANM BF ['10.2+', '7.78+', '865+']
  seed +4000  not_reproduced        SGC BF ['1.83+', '0.36-', '0.613+'], ANM BF ['11.5+', '7.96+', '719+']
correlation over measures of each epoch's differences with the average over epochs: [0.85, 0.93, 0.88]
==== claim:figs3-interictal-out-strength (0 s)
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "claim:figs3-interictal" key.txt; awk '/claim:figs3-interictal/{p=1} /claim:fig5a-ecc/{p=0} p' key.txt | cut -c1-240
```

```
191:==== claim:figs3-interictal-out-strength (0 s)
==== claim:figs3-interictal-out-strength (0 s)
ANM             348+       348+       583+       583+         117+      0.062         40/54
IGCI          0.297-     0.297-     0.297-     0.297-       0.283-     -0.011         25/54
CDS            1.88-      1.88-      2.99-      2.99-        1.09-     -0.028         22/54
RECI          1e+04+     1e+04+     3e+04+     3e+04+         306+      0.122         40/54
CCE         1.5e+03+   1.5e+03+  1.89e+03+  1.89e+03+         164+      0.105         41/54
DI             99.1+      99.1+       130+       130+        18.6+      0.096         39/54
GD            0.495-     0.495-     0.476-     0.476-        1.55-     -0.030         17/54
PSI            1.56+      1.56+      1.12+      1.12+       0.975+      0.029         34/54
DTF           2e+05+      2.22-     4e+05+      3.02-       4e+04+      0.100         38/54
DCOH          8e+04+     0.323-     2e+05+     0.295-       3e+04+      0.095         42/54
PDCOH         2e+05+      2.22-     4e+05+      3.02-       4e+04+      0.100         38/54
SGC           0.203+       380+     0.202+       608+        0.15+      0.001         24/54
LMFIT         7e+04+     7e+04+     2e+05+     2e+05+    5.88e+03+      0.150         43/54
  main (all a)     not_reproduced        SOZ higher: ['ANM', 'RECI', 'CCE', 'DI', 'DTF', 'DCOH', 'PDCOH', 'LMFIT']; non-SOZ higher: []
  1b               partially_reproduced  SOZ higher: ['ANM', 'RECI', 'CCE', 'DI', 'SGC', 'LMFIT']; non-SOZ higher: []
  4b               not_reproduced        SOZ higher: ['ANM', 'RECI', 'CCE', 'DI', 'DTF', 'DCOH', 'PDCOH', 'LMFIT']; non-SOZ higher: []
  1b 4b            partially_reproduced  SOZ higher: ['ANM', 'RECI', 'CCE', 'DI', 'SGC', 'LMFIT']; non-SOZ higher: []
  seed +0     not_reproduced        SOZ higher: ['ANM', 'RECI', 'CCE', 'DI', 'DTF', 'DCOH', 'PDCOH', 'LMFIT']; non-SOZ higher: []
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; awk '/claim:fig5a-ecc/{p=1} p' key.txt | grep -vE "^  (4b|1b 4b|2b 4b|3b 4b|1b 3b 4b|1b 2b 4b)" | cut -c1-260
```

```
==== claim:fig5a-eccentricity (0 s)
ANM            51.3-   51.3-      43.8+      43.8+      68.4-          12-     -0.037         13/54
IGCI          0.541-  0.541-     0.909+     0.909+     0.591-        1.11-     -0.019         21/54
CDS            61.5+   61.5+     0.204-     0.204-       115+        19.3+      0.041         39/54
RECI          0.306-  0.306-      36.1+      36.1+     0.334-        0.28-     -0.019         25/54
CCE           0.225-  0.225-     0.319+     0.319+     0.213-       0.218-     -0.011         22/54
DI            0.221+  0.221+  2.72e+03+  2.72e+03+      0.21+        0.17+      0.013         29/54
GD             1.28+   1.28+      3.66-      3.66-      1.62+        1.61+      0.022         35/54
PSI            27.4-   27.4-      0.21-      0.21-        29-        14.3-     -0.038         18/54
DTF             972-   6.55+     3e+05+     0.955-  1.84e+03-       3e+04-     -0.099         15/54
DCOH            260-   1.36+  4.02e+03+      1.69-       480-       4e+04-     -0.090         12/54
PDCOH           972-   6.55+     3e+05+     0.955-  1.84e+03-       3e+04-     -0.099         15/54
SGC           0.293+   7.87-       1.1+     3e+04+     0.299+       0.206+      0.011         27/54
LMFIT         0.209+  0.209+       490+       490+     0.207+       0.158+      0.004         30/54
  main (all a)     not_reproduced        named, SOZ higher: []; other SOZ higher: ['CDS']; non-SOZ higher: ['ANM', 'PSI', 'DTF', 'DCOH', 'PDCOH']
  1b               not_reproduced        named, SOZ higher: []; other SOZ higher: ['CDS']; non-SOZ higher: ['ANM', 'PSI']
  2b               partially_reproduced  named, SOZ higher: ['ANM', 'RECI', 'DI', 'LMFIT']; other SOZ higher: ['DTF', 'DCOH', 'PDCOH']; non-SOZ higher: []
  1b 2b            reproduced            named, SOZ higher: ['ANM', 'RECI', 'DI', 'SGC', 'LMFIT']; other SOZ higher: []; non-SOZ higher: []
  seed +0     not_reproduced        named, SOZ higher: []; other SOZ higher: ['CDS']; non-SOZ higher:
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -A12 "claim:figs5-epochs" dev_C/out.txt | head -3; grep -E "  4b  " dev_C/out.txt | tail -12 | cut -c1-250; sed -n '/^==== sanity/,/^==== finding/p' dev_C/out.txt | grep -E "constant|converged|DTF and|pairs of|JSON" | cut -c1-1100; grep -A25 "finding-hup111" dev_C/out.txt | grep -E "EDF files"; grep -B3 -A12 "BF of r against 0" dev_C/out.txt; grep -E "with at least 3|r > 0" -A1 dev_C/out.txt; date -u; sed -n 1,60p attempts/fouke-2025-01.yaml; cat entries/fouke-2025/README.md | head -60
```

```
==== claim:figs5-epochs-above-chance (1 s)
runs, 1 s
    period  rec epoch  n  paper  median (c)  no outlier rule  median (d)  BF (a,c)  BF (b,c)  BF (a,d)   median (c), five seeds
  4b               reproduced            rec 1 early-mid 0.262-, mid-late 0.206-, early-late 0.282-; rec 2 early-mid 0.208+, mid-late 0.207+, early-late 0.209+
  4b               not_reproduced        recordings with early higher 0, lower 0; early-mid, early-late: rec 1 0.206-, 0.234-; rec 2 0.222+, 0.234+; rec 3 0.238-, 0.226-; rec 4 0.322+, 0.273+; rec 5 0.311+, 0.299+
  4b               reproduced            interictal pooled 0.691, single windows mean 0.745, 0.732 to 0.778, above pooled 6 of 6; ictal pooled 0.665, single windows mean 0.783, 0.750 to 0.812, above pooled 15 of 15
     main (all a)     1b     2b     3b     4b  last repeat
  4b               not_reproduced        higher than fpt and cc with BF > 10: False (BF 0.41+, 0.0595+); order of medians ['out', 'in', 'ecc', 'cc', 'fpt', 'btw']
  4b               reproduced            lower with BF > 10 than ['in', 'out', 'fpt', 'cc', 'ecc']; medians out 0.307, in 0.302, ecc 0.281, cc 0.279, fpt 0.275, btw 0.164
       main (all a)     1b     2b     3b     4b  last repeat
  4b               not_reproduced        DI beats ['IGCI', 'GD'], ANM beats ['IGCI', 'GD'], two highest medians ['LMFIT', 'DCOH'], SGC below ['DCOH', 'LMFIT']
     main (all a)     1b     2b     3b     4b  last repeat
  4b               partially_reproduced  order of medians ['in', 'out', 'cc', 'ecc', 'fpt', 'btw']
       main (all a)     1b     2b     3b     4b  last repeat
  4b               not_reproduced        two highest medians ['LMFIT', 'SGC']; DI beats []; ANM beats ['CDS', 'GD']
JSON duration against the EDF header, largest difference (s): 0.004
contacts with a constant trace, left out of that recording: [('HUP138', 'ictal', 3, ['RF04']), ('HUP138', 'ictal', 4, ['RF04']), ('HUP138', 'ictal', 5, ['RF04']), ('HUP138', 'interictal', 1, ['RF04']), ('HUP138', '
[... 121 more lines not kept]
```

**Agent**

All the numbers are settled. Next I'll write the conclusions once, as a single source for both the notebook and the attempt record, and build the entry.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > texts.py <<'E'
RP,PP,NP="reproduced","partially_reproduced","not_reproduced"
NB="reproduce_karimi_rouzbahani_2025.ipynb"
# claim -> (outcome, assumed, text)
R={
"fig3a-sink-five-measures":(NP,True,"""Two of the five named measures have evidence for higher interictal in strength in the SOZ, ANM (BF 142) and DI (BF 4e6). DTF, DCOH and PDCOH do not (BF 2.22, 0.323 and 2.22), and their differences point the other way. This is reading (a) of O1, where in strength is what a contact receives, as the Methods define it. Under reading (b), where PySpi's transposed output for these measures is used unchanged, all five have BF above 10 with the SOZ higher and the claim would be reproduced. So for DTF, DCOH and PDCOH it is what SOZ contacts send that is higher here. O4 and the other four seeds do not change the outcome (two of five in each)."""),
"fig3a-cds-opposite":(RP,False,"""CDS is the only measure with evidence for higher interictal in strength outside the SOZ (BF 77.1). This holds under both readings of O1 and O4 and under all five seeds (BF 76.1 to 161). The direction comes from the code's conversion of CDS to 1/|value|. Without it the SOZ is higher (BF 184)."""),
"fig3a-seven-insufficient":(NP,False,"""Two of the seven measures have evidence for a difference, SGC (BF 380, SOZ higher by 0.067 on the 0 to 1 scale) and LMFIT (BF 4.14e3, SOZ higher by 0.118). The other five have BF between 0.297 and 2.18, as the paper says, and none is below 0.1. Under reading (b) of O1 SGC has no evidence (BF 0.203) but LMFIT still does. All five seeds give SGC and LMFIT. The paired variant gives the same two measures."""),
"fig3b-source-anm-sgc":(PP,True,"""Ictal out strength is higher in the SOZ for ANM (BF 2.88e3) but not for SGC (BF 0.375) under reading (a) of O1, where out strength is what a contact sends. Under reading (b), with PySpi's transposed output used unchanged, SGC has BF 8e11 and the claim would be reproduced. So for SGC it is what SOZ contacts receive that is higher during seizures here. O4 and the seeds do not change the outcome."""),
"fig3b-eleven-insufficient":(NP,False,"""Three of the eleven measures have evidence for higher ictal out strength in the SOZ, RECI (BF 228, difference 0.083), DCOH (BF 33.6, 0.056) and LMFIT (BF 1.18e4, 0.121). PSI is close to the threshold (BF 8.96) and passes it under three of the other four seeds. No measure has evidence against the source hypothesis, as the paper says, and no BF is below 0.1. RECI and LMFIT keep BF above 10 under every reading, every seed and the paired variant."""),
"fig3-anm-supports-both":(PP,False,"""ANM supports both the interictal sink and the ictal source hypothesis, as the paper reports, but so does LMFIT. This is the same under both readings of O1 and O4 and under all five seeds."""),
"figs1-engel-groups-similar":(RP,False,"""All eight named differences have the same sign in the Engel I and Engel II-IV groups, and no measure has evidence in opposite directions in the two groups. The outcome is the same under both readings of O1 and O4, under five seeds, and when HUP157 is moved to Engel II-IV as in the paper's Table S1. The shared sign is not always the paper's. DTF, DCOH and PDCOH are lower in the SOZ in both groups under reading (a) of O1."""),
"figs2-in-strength-stable":(NP,True,"""Under reading (a) of O1 only DI has BF above 10 in the stated direction in all three interictal epochs, and only ANM, DI and CDS keep the stated direction in all three. ANM (BF 28.9, 5.01, 10.1) and CDS (BF 12.8, 6.82, 47.3) fall below 10 in the mid epoch. Under reading (b) DTF, DCOH and PDCOH also have BF above 10 in every epoch and all six keep their direction, which would be partially reproduced. The seeds do not change the outcome."""),
"figs2-out-strength-stable":(NP,True,"""Under reading (a) of O1 SGC has no evidence in any ictal epoch (BF 1.98, 0.405, 0.549) and its difference changes sign in the mid epoch. ANM is higher in the SOZ in all three epochs (BF 8.1, 6.58, 567). Under reading (b) SGC has BF above 1000 in every epoch and the claim would be reproduced. Over the 13 measures, each epoch's differences correlate with the average over epochs at 0.85, 0.93 and 0.88, so the general pattern is stable. The seeds do not change the outcome."""),
"figs3-interictal-out-strength":(NP,True,"""Of the three named effects only the higher interictal out strength of ANM in the SOZ holds (BF 348). CDS points towards non-SOZ without evidence (BF 1.88), and SGC shows no difference (BF 0.203). Under reading (b) of O1 SGC has BF 380 with the SOZ higher, which would be partially reproduced. RECI, CCE, DI, DTF, DCOH, PDCOH and LMFIT also have BF above 10 with the SOZ higher, which the paper does not report. The seeds do not change the outcome."""),
"figs3-ictal-in-strength":(RP,False,"""Ictal in strength is higher outside the SOZ for CDS only (BF 25.4) and higher in the SOZ for ANM (BF above 1000), under both readings of O1 and O4 and all five seeds. RECI, SGC and LMFIT also have BF above 10 with the SOZ higher. The paper's figure shows them below 10, which the criterion does not judge."""),
"fig4a-cross-patient-correlation":(PP,False,"""Ten of the 13 correlations over patients are positive (the paper has 8) and five of them have p < 0.01 (the paper has 5), IGCI, CDS, DI, GD and LMFIT. None of the three negative ones has p < 0.01. Both readings of O1 and O4 give ten and five. Over the five seeds the counts are 10 to 12 positive and 4 or 5 with p < 0.01, and the outcome is the same."""),
"fig4b-within-patient-correlation":(RP,True,"""Nine measures have a positive correlation over the SOZ contacts of a patient when the sign is read from the mean r over patients, as in the paper, and eight when it is read from the median r. DCOH is the one that differs (median -0.005, mean 0.018). The match is fragile. Reading (b) of O1 gives eight under both, a minimum of three SOZ contacts gives eight under both, and one of the five seeds gives eight and ten. DI (median r 0.564) and LMFIT (0.690) have clear positive correlations."""),
"fig4b-negative-frequency-domain":(NP,False,"""IGCI, which is not a frequency-domain measure, has a negative correlation (median r -0.118) beside DTF, DCOH, PDCOH and SGC. By the mean r the negative ones are IGCI, DTF, PDCOH and SGC. Every reading gives the same outcome. The negative correlations have no evidence against zero (BF 0.154 to 8.95), which agrees with the paper's "nonsignificant". In one of the five seeds the mean r has only frequency-domain measures below zero, three of them."""),
"fig5a-first-passage-time":(NP,False,"""Only ANM and DI of the five named measures have evidence for a longer first passage time in the SOZ under the main reading, and CDS has evidence for the opposite (BF 75.9). Under reading (b) of O1 all five named measures have BF above 10 with the SOZ higher, as in the paper, but CDS still goes the other way, which the paper excludes. Under reading (b) of O3, the time to reach a contact, the directions reverse. Every reading and seed gives not reproduced."""),
"fig5a-eccentricity":(NP,True,"""With lengths of 1/weight, as BCT documents, none of the five named measures has higher eccentricity in the SOZ, and ANM (BF 51.3), PSI, DTF, DCOH and PDCOH are lower. When the weights themselves are used as lengths, reading (b) of O2, four of the five are higher in the SOZ. When PySpi's transposed output is also used, all five are and no other measure is, which is the paper's result exactly. So the outcome rests on the main readings of O1 and O2. With weights as lengths a large value means a strong link, and then higher eccentricity does not mean that the SOZ is far from the network. The seeds do not change the outcome."""),
"fig5a-clustering-coefficient":(RP,False,"""The clustering coefficient is higher in the SOZ for ANM (BF 5.13e3), DI and DCOH and lower for CDS (BF 70.3), under both readings of O4 and all five seeds. DTF, PDCOH (BF 97) and LMFIT are also higher in the SOZ."""),
"fig5a-betweenness":(NP,False,"""RECI and LMFIT have evidence for higher betweenness in the SOZ. ANM (BF 5.43, SOZ higher) and CDS (BF 6.31, SOZ lower) point the paper's way but stay below 10, so the criterion is not met. The result depends on the draw of contacts. Two of the five seeds give all four named effects, one gives three of them, and two give RECI and LMFIT only. With weights as lengths, reading (b) of O2, none of the named effects holds."""),
"fig5b-eccentricity":(NP,False,"""None of the five named measures has higher ictal eccentricity in the SOZ under the main reading, and ANM is lower (BF 804). With weights as lengths ANM is higher (BF 39.4), and with PySpi's transposed output also SGC, which is two of five. Every reading and seed gives not reproduced."""),
"fig5b-betweenness":(PP,True,"""RECI, DCOH and SGC have evidence for higher ictal betweenness in the SOZ, as the paper reports. The lower value for IGCI has the right direction without evidence (BF 2.57). DTF, PDCOH and LMFIT are also higher in the SOZ. The outcome rests on lengths of 1/weight. With weights as lengths none of the named effects holds. The seeds do not change the outcome."""),
"fig5b-passage-clustering-inconsistent":(PP,False,"""Measures with evidence exist in both directions for both metrics, so the ictal results are mixed, as the paper says, but the counts differ. First passage time is higher in the SOZ for four measures and lower for two, and the clustering coefficient is higher for five and lower for one, where the paper has two and one. Every reading and seed gives partially reproduced."""),
"fig6a-interictal-above-chance":(RP,False,"""The classifier tells SOZ from non-SOZ contacts above chance from interictal data. The median AUC over 54 patients is 0.687 from predicted classes and 0.786 from class scores, against 0.501 for shuffled labels (BF 3.2e19 two-sample, 8.2e14 paired, from classes). Every reading and variant gives the same, including folds split by contact (median 0.691, 52 patients). The median AUC is 0.683 to 0.692 over the five seeds."""),
"fig6a-ictal-above-chance":(RP,False,"""The classifier tells SOZ from non-SOZ contacts above chance from ictal data. The median AUC over 54 patients is 0.665 from predicted classes and 0.798 from class scores, against 0.498 for shuffled labels (BF 2.8e18 two-sample, 7.9e13 paired, from classes). Every reading and variant gives the same. The median AUC is 0.665 to 0.673 over the five seeds."""),
"fig6a-patient-range":(RP,False,"""Patients range from an AUC of 0.468 to 0.910 in the interictal period and from 0.471 to 0.917 in the ictal period, so both ends hold together and in each period. The upper end is only just above 0.9. Over the five seeds the highest AUC is 0.903 to 0.910 interictal and 0.917 to 0.933 ictal, and the outcome is the same. In the per-recording variant the highest is 0.898, below 0.9."""),
"fig6a-interictal-as-good-as-ictal":(RP,False,"""Both periods are above chance, there is no evidence that ictal AUCs are higher (BF 0.215, interictal mean slightly higher), and the medians are 0.687 interictal and 0.665 ictal, a difference of 0.022. Every reading, variant and seed gives the same outcome."""),
"figs4-no-demographic-effects":(RP,True,"""No effect of outcome, region, pathology or modality on the AUC has BF above 10 in either period, over 48 patients. The largest is region in ictal data (BF 8), with frontal patients lower, and it is 6.3 to 8.8 over the five seeds. This rests on the AUC from predicted classes, as the code computes it. With the AUC from class scores region has BF 480 in ictal data, and in the per-recording variant BF 20, so the absence of a region effect is not firm. No BF is below 0.1."""),
"figs5-epochs-above-chance":(RP,True,"""All 21 sets of single recordings and epochs are above chance with BF above 10, and 19 of 21 medians are within 10% of the paper's. The seeds give 18 or 19. O1 to O4 and the code's 5 folds all meet the criterion (18 to 21 medians). This rests on the AUC from predicted classes, as the code computes it. From class scores the medians are higher and only 7 of 21 match, which would be partially reproduced."""),
"figs5-interictal-epochs-equal":(RP,False,"""None of the six comparisons between interictal epochs has BF above 10. The largest is 0.29, and the mean AUCs lie between 0.722 and 0.748. Every reading, the paired variant and all five seeds agree."""),
"figs5-ictal-early-higher":(NP,False,"""No ictal recording has evidence for a higher AUC in the early epoch. The BF lie between 0.207 and 0.322, and the mean AUCs of the early, mid and late epochs differ by at most 0.025 within a recording. The paired form, the AUC from class scores, O1 to O4, the 5 folds of the code and all five seeds give the same outcome."""),
"fig6-separate-windows-better":(RP,True,"""Every single-window median AUC exceeds the pooled median, 6 of 6 in the interictal period (mean 0.743 against 0.687) and 15 of 15 in the ictal period (0.786 against 0.665), under O1 to O4, the 5-fold variant and all five seeds. This rests on the AUC from predicted classes. With class scores it holds for 4 of 6 interictal windows, which would be partially reproduced. Within patients the gain is 0.026 interictal (paired BF 62.1) and 0.072 ictal (paired BF 2e5)."""),
"fig6b-eccentricity-highest":(NP,False,"""Eccentricity does not contribute more than first passage time (BF 0.367) or clustering coefficient (BF 0.061), and out strength and in strength have higher medians (0.307 and 0.304 against 0.283). Neither part holds under any reading or seed, including weights used as lengths."""),
"fig6b-betweenness-lowest":(RP,False,"""Betweenness centrality contributes less than each of the other five node metrics (all BF above 1e40, median 0.166 against 0.276 or more), under every reading and seed."""),
"fig6b-measures-di-anm":(NP,False,"""DI has evidence for a higher contribution against one measure (GD) and ANM against two (IGCI and GD), fewer than three. The two highest medians are LMFIT and DCOH, with DI third at 0.299. SGC is lower than two measures (DCOH and LMFIT). None of the three parts holds, under any reading or seed."""),
"fig6c-metrics-ictal":(PP,False,"""Betweenness centrality has the lowest median contribution in the ictal period (0.229), as the paper reports, but in strength (0.415) and out strength (0.404) are above eccentricity (0.378). Every reading and seed gives the same outcome."""),
"fig6c-measures-ictal":(NP,False,"""The two highest median contributions in the ictal period are LMFIT (0.412) and SGC (0.399), not DI (0.396) and ANM (0.368). DI has evidence against no measure and ANM against two (CDS and GD). Every reading and seed gives the same outcome."""),
}
SENS={"fig4b-within-patient-correlation","fig5a-betweenness"}
S_MD="""**What the checks show.** Counts, sampling rates, durations, channel names and units agree with the metadata, apart from the problems shown below. The 55 patients include 36 with Engel I outcome where the paper has 35. Line length rises at the marked onset in the SOZ contacts of 50 of 55 patients and more there than elsewhere in 45, which is consistent with the onset times and the SOZ labels. In five patients it does not rise, so the labels are supported there only by the metadata. Interictal files carry no events to check. HUP179 has 38 SOZ contacts, so under reading (a) of O4 no non-SOZ contact is left and the group tests have 54 patients."""
DEVSUM=["The 13 measures were rewritten from PySpi v1.1.0 and the packages it calls. PySpi factorises the spectrum separately for each order of a pair; here each pair is factorised once. DI and CCE use the Gaussian estimator with the history of 10 from Text S1. PySpi's \"kernel\" estimator was not run, as it was estimated at about 13 hours.",
"The PySpi release, the lengths for shortest paths, the form of first passage time and the orientation of the spectral matrices are not given by the paper. All readings were run except PySpi releases, which share these definitions up to v1.1.1.",
"The classifier used 10 runs per patient (one for each draw of contacts) and 10 label shuffles where the Methods give 1,000. The forest is a compiled rewrite of MATLAB's TreeBagger with its documented defaults.",
"The notch filter's design and the atlas file (the same Harvard-Oxford atlas, from TemplateFlow) are standard choices.",
"One recording of HUP111 was left out as a duplicate. HUP180's corrected list of SOZ contacts was used for all its recordings. Two contacts with constant traces were left out where constant."]
SENT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
MATCH_MD="""The main reading agrees with the paper's pattern on 73 of 130 measure by panel entries, and the combination of O1 (b) and O2 (b) on 97. With that combination the interictal eccentricity panel agrees for all 13 measures. For betweenness, lengths of 1/weight agree better (7 and 9 of 13 against 5 and 8). This suggests, without proving it, that the paper's DTF, DCOH, PDCOH and SGC matrices were PySpi's transposed ones, so that "in" and "out" are exchanged for these four measures, and that weights were used as lengths for eccentricity. The paper's authors can settle it."""
E
cat > build.py <<'E'
import re,os,json,yaml,nbformat,sys
sys.path.insert(0,"."); from texts import *
ROOT=""; E=ROOT+"entries/karimi-rouzbahani-2025/"
C={c["id"]:c for c in yaml.safe_load(open(ROOT+"claims/karimi-rouzbahani-2025.yaml"))["claims"]}
assert list(C)==list(C) and set(C)==set(R),set(C)^set(R)
dev=open("dev_C/out.txt").read()
for k,o in re.findall(r"^OUTCOME (\S+) (\S+)",dev,re.M): assert R[k][0]==o,(k,o)
for k,o in re.findall(r"^OUTCOME (\S+) \S+ \| seed sensitive: (\S+)",dev,re.M): assert (k in SENS)==(o=="True"),k
nice=lambda o:o.replace("_"," ")
s=open("nb_src.py").read()
s=s.replace("@@CLAIMS_TABLE@@","All 35 claims are tested, none is blocked.\n\n| Claim | Source in the paper | Status |\n|---|---|---|\n"+"\n".join(f"| {k} | {' '.join(c['source'].split())} | tested |" for k,c in C.items()))
def q(m):
    c=C[m[1]]; t=f"### {m[1]}\n\n**Claim.** {' '.join(c['statement'].split())} ({' '.join(c['source'].split())})\n\n"
    return t+("> "+" ".join(c["quote"].split()) if "quote" in c else "Inferred: "+" ".join(c["inferred"].split()))
s=s.replace("**Claim.** ","Claim. ")
s=re.sub(r"@@Q:(\S+?)@@",lambda m:q(m).replace("**Claim.** ","Claim. "),s)
s=re.sub(r"@@R:(\S+?)@@",lambda m:f"**Result: {nice(R[m[1]][0])}.** {R[m[1]][2]}"+(" The outcome rests on an assumption about an open detail of the method." if R[m[1]][1] else ""),s)
s=s.replace("@@MD:sanity@@",S_MD.replace("**What the checks show.**","What the checks show."))
s=s.replace("**Clock and labels.**","Clock and labels.").replace("**Direction of each measure.**","Direction of each measure.").replace("**Which readings give the paper's pattern.**","Which readings give the paper's pattern.")
for w in ("Paper","Dataset","Claims file","Outside inputs","The idea","Readings"): s=s.replace(f"**{w}.**",f"{w}.")
s=s.replace("**Bayes factors**","Bayes factors").replace("snapshot **1.1.3**","snapshot 1.1.3")
n={o:sum(v[0]==o for v in R.values()) for o in (RP,PP,NP)}
S=MATCH_MD+f"\n\n### Outcomes\n\n{n[RP]} claims are reproduced, {n[PP]} partially reproduced and {n[NP]} not reproduced.\n\n| Claim | Outcome | Rests on an assumption | Seed sensitive |\n|---|---|---|---|\n"+"\n".join(f"| {k} | {nice(v[0])} | {'yes' if v[1] else ''} | {'yes' if k in SENS else ''} |" for k,v in R.items())
S+="\n\n"+SENT+"\n\n### Differences from the paper's method\n\n"+"\n".join("- "+d for d in DEVSUM)
S+="""

### What was found about the dataset

- HUP111's ictal runs 2 and 4 are one recording deposited twice.
- HUP133's contacts LB1 and LB2 carry one signal in all five seizures, and HUP144's RA9 and RA10 in all seven recordings, and all are marked good.
- HUP180's interictal run 2 lists 2 SOZ contacts where its other six files list 8.
- HUP138's RF04 and HUP160's RL1 are constant in some recordings and marked good.
- HUP157 has Engel class 1B in the files and 3A in the paper's Table S1.
- Smaller points: HUP132 is listed without files, a participant identifier has a trailing space, coordsystem.json names fsaverage and meters for MNI coordinates in millimeters, and two patients have coordinates for under 70% of their good contacts."""
s=s.replace("@@SUMMARY@@",S); assert "@@" not in s, re.findall("@@.{30}",s)
cells=[]
for i,b in enumerate(re.split(r"(?m)^#%% ",s)[1:]):
    h,_,t=b.partition("\n"); h=h.split(); t=t.strip("\n")
    c=nbformat.v4.new_markdown_cell(t) if h[0]=="md" else nbformat.v4.new_code_cell(t)
    c["id"]=f"c{i:03d}"
    if len(h)>1: c.metadata["tags"]=[h[1]]
    cells.append(c)
nb=nbformat.v4.new_notebook(cells=cells,metadata={"kernelspec":{"name":"python3","display_name":"Python 3","language":"python"},"language_info":{"name":"python"}})
nbformat.validate(nb); nbformat.write(nb,E+NB)
open(E+"requirements.in","w").write("matplotlib\nnibabel\nnumba\nnumpy\npandas\nrequests\nscipy\n")
open(E+"entry.yaml","w").write(f"""schema_version: 1
name: karimi-rouzbahani-2025
type: reproduction
title: Directed connectivity of the seizure onset zone (Karimi-Rouzbahani & McGonigal 2025)
description: Tests the findings of Karimi-Rouzbahani and McGonigal (2025) on OpenNeuro ds004100, the
  HUP intracranial EEG dataset. It computes 13 directed connectivity measures between contacts in
  short interictal and ictal epochs of 55 patients, compares in strength, out strength and four other
  node metrics between seizure onset zone and other contacts, and localises the zone with a random
  forest. Details the paper leaves open are run under every reading.
license: Apache-2.0
notebooks:
- path: {NB}
  title: Reproducing Karimi-Rouzbahani & McGonigal (2025) from ds004100
  runtime_minutes: 38
helpers:
- seeg_flow.py
- pairwise.py
- study.py
- forest.py
related:
- id: openneuro:ds004100/1.1.3
  relation: uses_data
- id: doi:10.1162/netn_a_00454
  relation: reproduces
""")
short={k:" ".join(c["statement"].split()) for k,c in C.items()}
open(E+"README.md","w").write(f"""# Karimi-Rouzbahani & McGonigal (2025) from OpenNeuro ds004100

Tests the findings of [Karimi-Rouzbahani & McGonigal (2025)](https://doi.org/10.1162/netn_a_00454) on
[ds004100](https://openneuro.org/datasets/ds004100/versions/1.1.3), version 1.1.3, the intracranial EEG of
57 patients with focal epilepsy. {n[RP]} claims are reproduced, {n[PP]} partially reproduced and {n[NP]} not reproduced.

| Claim | Outcome |
|---|---|
"""+"\n".join(f"| {short[k]} | {nice(v[0]).capitalize()} |" for k,v in R.items())+f"""

{SENT}

Much depends on how the matrices of four spectral measures (DTF, DCOH, PDCOH, SGC) were oriented. The
PySpi releases of the time returned them transposed. Read as the paper's Methods define in and out
strength, several of its main effects do not hold here. Read with the transposed matrices, its
interictal sink and ictal source results do. The notebook shows both.

Checks made on the data: counts of patients and recordings, sampling rates, durations, channel names and
units against the metadata; a rise in activity at the marked seizure onsets, larger in SOZ contacts;
duplicate recordings, duplicate contacts and constant traces. The problems found are in the attempt record,
[`attempts/karimi-rouzbahani-2025-01.yaml`](../../attempts/karimi-rouzbahani-2025-01.yaml).

- `{NB}`: the analysis, about 38 minutes on four processors.
- `seeg_flow.py`: streaming the files, contacts, node metrics and Bayes factor tests.
- `pairwise.py`: the 13 directed measures.
- `study.py`: group values, correlations and the classification under each reading.
- `forest.py`: the random forest and its cross-validation.
""")
print(n)
E
python3 - <<'E'
s=open("nb_src.py").read()
s=s.replace('''ax.set_title("HUP180: contacts marked SOZ (dark), by file")
plt.show()''','''ax.set_title("HUP180: contacts marked SOZ (dark), by file")
plt.tight_layout(); plt.show()''')
open("nb_src.py","w").write(s)
E
. v/bin/activate; python -c "import nbformat,yaml" || pip install -q nbformat pyyaml; python build.py && cd  && (python tools/entry.py lock entries/karimi-rouzbahani-2025 && python tools/entry.py check entries/karimi-rouzbahani-2025) 2>&1 | tail -20; date -u; grep -n "—\|rather" -r entries/karimi-rouzbahani-2025/*.py entries/karimi-rouzbahani-2025/*.ipynb entries/karimi-rouzbahani-2025/README.md | cut -c1-150 | head
```

```
{'reproduced': 14, 'partially_reproduced': 6, 'not_reproduced': 15}
wrote karimi-rouzbahani-2025/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Fri Jan  1 11:23:47 UTC 2027
```

**Agent**

Lock and check both pass. I'll start the real run (about 35 to 40 minutes) and write the attempt-record builder alongside it.

**Agent calls Bash**

```bash
cd $TMPDIR/w && . v/bin/activate && sed -i 's/(BF 0.154 to 8.95)/(BF 0.151 to 8.95)/' texts.py && python build.py && deactivate; cd  date -u; (time python tools/entry.py all entries/karimi-rouzbahani-2025) 2>&1 | tail -25; date -u; ls -la executed/karimi-rouzbahani-2025
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/w/record.py",
 "content": "import json, re, sys, yaml\nsys.path.insert(0, \".\")\nfrom texts import *\nROOT = \"\"\nnb = json.load(open(ROOT + \"executed/karimi-rouzbahani-2025/\" + NB))\nout = {}\nfor c in nb[\"cells\"]:\n    for t in c[\"metadata\"].get(\"tags\", []):\n        out.setdefault(t, \"\")\n        out[t] += \"\".join(\"\".join(o.get(\"text\", \"\")) for o in c.get(\"outputs\", []))\nfor k, v in R.items():                                     # the record must agree with the executed copy\n    m = re.search(rf\"OUTCOME {re.escape(k)} (\\S+) \\| seed sensitive: (\\S+)\", out[\"claim:\" + k])\n    assert m and m[1] == v[0] and (m[2] == \"True\") == (k in SENS), (k, m and m.groups())\nS5 = [float(l.split()[5]) for l in out[\"claim:figs5-epochs-above-chance\"].splitlines() if re.match(r\"\\s*(interictal|ictal)\\s+\\d\\s+(early|mid|late)\\s\", l)]\nassert len(S5) == 21, len(S5)\nMEAS = {\"fig4a-cross-patient-correlation\": [10, 5], \"fig4b-within-patient-correlation\": 9, \"figs5-epochs-above-chance\": S5}\n\nPIPE = (\"The 13 measures were rewritten from PySpi v1.1.0 and the packages it calls, as the paper names PySpi without a release (O5). That release \"\n        \"existed when the paper's code was uploaded, and v0.4 to v1.1.1 define these measures alike. Each pair's spectral matrix is factorised once, \"\n        \"where PySpi does it for each order of the pair. DI and CCE use the Gaussian estimator and the history of 10 of Text S1. PySpi's \"\n        \"\\\"kernel\\\" estimator, a variant in the claims file, was not run, as it was estimated at about 13 hours.\")\nDATA = (\"Contacts are drawn 10 times (Methods, Preprocessing), in one step shared by all claims and seeded from fig3a-sink-five-measures. The notch filter's \"\n        \"design and the atlas file (Harvard-Oxford subcortical, from TemplateFlow) are standard choices. HUP111 ictal run 4 is left out as a duplicate \"\n        \"of run 2, HUP180's corrected SOZ list is used for all its recordings, and two contacts are left out of the recordings where their trace is \"\n        \"constant. HUP179 has 38 SOZ contacts and so no non-SOZ contact under reading (a) of O4, which leaves 54 patients in the group tests.\")\nO1 = (\"Assumed, reading (a) of O1, that in and out strength follow the Methods' definition (inward and outward links) for DTF, DCOH, PDCOH and SGC. \"\n      \"The paper does not say whether PySpi's transposed matrices for these measures were turned. Reading (a) is the claims file's main one. \"\n      \"Reading (b) was run and gives another outcome.\")\nO12 = (\"Assumed, reading (a) of O1 (orientation true to the Methods) and reading (a) of O2 (lengths of 1/weight, as the Brain Connectivity Toolbox \"\n       \"documents for the functions the Methods cite). The paper states neither. The other readings were run and give other outcomes.\")\nO2 = (\"Assumed, reading (a) of O2, lengths of 1/weight, as the Brain Connectivity Toolbox documents for the function the Methods cite. The paper does not \"\n      \"state it. Reading (b) was run and gives another outcome.\")\nFPT = (\"First passage time is undefined where a network has no path between some contacts (GD only) and is left out there. The paper does not say how the \"\n       \"pairwise times become one value per contact, so both readings of O3 were run.\")\nRF = (\"The classifier used one 10-fold cross-validation with true and one with shuffled labels for each of the 10 draws of contacts, where the Methods \"\n      \"give 1,000 repeats and 1,000 shuffles. Readings (b) of O1 to O3 used 5 draws. The forest is a compiled rewrite of MATLAB's TreeBagger with its documented defaults. Undefined features are set to the fold's mean.\")\nAUC = (\"Assumed that the AUC is computed from predicted classes, as the paper's code does (its plotting and ANOVA scripts). The Methods say only AUC. \"\n       \"The AUC from the forest's class scores was also computed and gives another outcome.\")\nCON = (\"Contribution is MATLAB's OOBPermutedPredictorDeltaError, which the Methods and the code name, averaged over the 10 draws where the code keeps the last repeat (a variant, same outcome).\")\nASK = {\"o1\": \" Question for the paper's authors, were the matrices of DTF, DCOH, PDCOH and SGC transposed before the node metrics were computed?\",\n       \"o2\": \" Question for the paper's authors, were weights or their inverses passed as lengths for eccentricity and for betweenness?\",\n       \"auc\": \" Question for the paper's authors, was the reported AUC computed from predicted classes or from class scores?\",\n       \"sign\": \" Question for the paper's authors, was the sign of a measure in Figure 4B read from the median or the mean r over patients?\"}\n\n\ndef dev(k):\n    d = []\n    if k in (\"fig3a-sink-five-measures\", \"fig3b-source-anm-sgc\", \"figs2-in-strength-stable\", \"figs2-out-strength-stable\", \"figs3-interictal-out-strength\"):\n        d.append(O1)\n    if k == \"fig4b-within-patient-correlation\":\n        d += [O1, \"The paper does not say how the sign of a measure is read from one r per patient. The criterion accepts the median or the mean r. The mean gives nine, the median eight.\"]\n    if k == \"fig5a-eccentricity\":\n        d.append(O12)\n    if k == \"fig5b-betweenness\":\n        d.append(O2)\n    if k in (\"figs4-no-demographic-effects\", \"figs5-epochs-above-chance\", \"fig6-separate-windows-better\"):\n        d.append(AUC)\n    if \"passage\" in k:\n        d.append(FPT)\n    if k == \"figs4-no-demographic-effects\":\n        d.append(\"Patients with insular, frontoparietal, parietal and mesiofrontal targets are left out (Methods, Statistical Analysis), and HUP060, which has no lesion status.\")\n    if k in (\"figs5-epochs-above-chance\", \"figs5-interictal-epochs-equal\", \"figs5-ictal-early-higher\", \"fig6-separate-windows-better\"):\n        d.append(\"Recording n is the n-th recording a patient has, so HUP064's only interictal recording (run 2) counts as its first. The paper does not say how recordings were numbered.\")\n    if k == \"figs5-epochs-above-chance\":\n        d.append(\"The criterion's readings on the form of the test (two-sample, paired) both give BF above 10 in all 21 sets.\")\n    if k.startswith((\"fig6\", \"figs4\", \"figs5\")):\n        d.append(RF)\n    if k.startswith((\"fig6b\", \"fig6c\")):\n        d.append(CON)\n    return d + [PIPE, DATA]\n\n\ndef ask(k):\n    if k in (\"figs4-no-demographic-effects\", \"figs5-epochs-above-chance\", \"fig6-separate-windows-better\"):\n        return ASK[\"auc\"]\n    if k == \"fig5b-betweenness\":\n        return ASK[\"o2\"]\n    if k == \"fig5a-eccentricity\":\n        return ASK[\"o1\"] + ASK[\"o2\"]\n    if k == \"fig4b-within-patient-correlation\":\n        return ASK[\"sign\"] + ASK[\"o1\"]\n    return ASK[\"o1\"] if R[k][1] else \"\"\n\n\noutcomes = []\nfor k, (o, a, t) in R.items():\n    d = dict(claim=k, outcome=o, notebook=NB, output=\"claim:\" + k, notes=\" \".join(t.split()) + ask(k))\n    if k in MEAS:\n        d[\"measured\"] = MEAS[k]\n    d[\"deviations\"] = dev(k)\n    if a:\n        d[\"assumed\"] = True\n    if k in SENS:\n        d[\"seed_sensitive\"] = True\n    outcomes.append(d)\n\nD = lambda kind, sev, tag, st, **k: dict(kind=kind, about=\"data\", severity=sev, statement=st, notebook=NB, output=tag, **k)\nP = lambda kind, st, tag=None: dict(kind=kind, about=\"paper\", statement=st, **(dict(notebook=NB, output=tag) if tag else {}))\nfindings = [\n    D(\"metadata_error\", \"critical\", \"finding-hup111-duplicate\",\n      \"One seizure of HUP111 is deposited twice, as ictal run-02 and ictal run-04. All 104 channels are identical over the whole file but for 50 samples (0.1 s) at the end, \"\n      \"where run-02 holds zeros and run-04 the signal. Both files give the same onset, offset and duration, and nothing says that they are one recording. \"\n      \"Run-05 has the same length and is a different recording.\", versions=[\"1.1.0\", \"1.1.1\", \"1.1.2\", \"1.1.3\"]),\n    D(\"other\", \"major\", \"finding-twin-contacts\",\n      \"Two contacts carry one signal and are both marked good, LB1 and LB2 of HUP133 in all five ictal recordings and RA9 and RA10 of HUP144 in all seven recordings. They differ \"\n      \"by at most 3.1 uV, two steps of the files' scale, while their neighbours differ clearly. In HUP133's interictal recordings LB1 and LB2 are two signals. A short \"\n      \"circuit between the contacts or one channel written twice would look like this. LB1 and LB2 are both seizure onset contacts.\"),\n    D(\"metadata_error\", \"major\", \"finding-hup180-soz\",\n      \"The channels table of HUP180's interictal run-02 marks 2 contacts as seizure onset zone (LC11, LF11), and the tables of its other six recordings mark 8. CHANGES says that \"\n      \"version 1.1.3 corrected the list for HUP180, so this file appears to have been missed. An analysis that reads each recording's own table takes six onset contacts as non-onset ones there.\"),\n    D(\"metadata_error\", \"minor\", \"finding-flat-contacts\",\n      \"RF04 of HUP138 (ictal runs 3 to 5, both interictal runs) and RL1 of HUP160 (ictal runs 1 to 3) are constant at -34844 uV and marked good in the channels tables.\"),\n    D(\"metadata_error\", \"minor\", \"finding-metadata\",\n      \"HUP157 has outcome S and Engel class 1B in participants.tsv, and F and 3A in the paper's Table S1, whose other rows agree with the file. So 36 of the 55 patients have Engel I here and 35 in the paper.\"),\n    D(\"data_missing\", \"minor\", \"finding-metadata\", \"participants.tsv lists 58 patients and the README speaks of 58, but HUP132 has no files.\"),\n    D(\"metadata_error\", \"minor\", \"finding-metadata\",\n      \"The 57 coordsystem.json files name fsaverage and meters, while the electrode coordinates run from -103 to 92 and the README says that they are in ICBM152 MNI space, so they are in millimeters. \"\n      \"The identifier of HUP151 in participants.tsv has a trailing space, so an exact match with its folder fails.\"),\n    D(\"metadata_insufficient\", \"minor\", \"finding-metadata\",\n      \"HUP089 and HUP116 have coordinates for only 25 of 94 and 12 of 50 good contacts. An analysis by location loses the rest.\"),\n    P(\"methods_unavailable\",\n      \"The paper does not say whether the matrices of DTF, DCOH, PDCOH and SGC were transposed before the node metrics. PySpi before 3.0 returned these four as (target, source), unlike its other measures, and \"\n      \"the Brain Connectivity Toolbox reads (source, target). Used unchanged they exchange in and out strength. The paper's interictal sink result for DTF, DCOH and PDCOH and its ictal source result for SGC appear here only with \"\n      \"the unchanged matrices. Question for the authors, were these matrices transposed? If not, the four measures speak for the opposite direction.\", \"reading-match\"),\n    P(\"methods_unavailable\",\n      \"The paper does not say whether weights or their inverses were given as lengths to the shortest-path functions. Its interictal eccentricity results are matched for all 13 measures with weights as lengths and \"\n      \"untransposed spectral matrices, while its betweenness results agree better with inverse weights. Question for the authors, what was passed for each of the two metrics? With weights as lengths, high eccentricity does not mean a distant node.\", \"reading-match\"),\n    P(\"methods_unavailable\",\n      \"The scripts that ran PySpi, drew the contacts and computed the node metrics are not in the paper's repository, and the PySpi release is not named. Questions for the authors, which release was used, was the \"\n      \"\\\"Gaussian kernel\\\" of Text S1 PySpi's gaussian or its kernel estimator, how did the matrix of first passage times become one value per contact, and what was done for the patient with 38 seizure onset contacts?\"),\n    P(\"methods_unavailable\",\n      \"The Methods do not say whether the AUC is computed from predicted classes or class scores, or whether the test against chance is paired. The code uses predicted classes. From class scores AUCs are about 0.1 higher, and the region of \"\n      \"resection has an effect on ictal localisation (BF 480). Question for the authors, which was reported?\", \"claim:figs4-no-demographic-effects\"),\n    P(\"methods_unavailable\",\n      \"The paper does not say how the sign of a measure in Figure 4B is read from one correlation per patient. The median gives eight positive measures here and the mean nine. Question for the authors, which was used?\", \"claim:fig4b-within-patient-correlation\"),\n    P(\"code_mismatch\", \"The published classification scripts use 5 folds and 10 repeats, and the Methods give 10 folds and 1,000 repeats.\"),\n    P(\"paper_inconsistency\",\n      \"The section on switching of activity direction (paragraph 1) and the Discussion (paragraph 2) describe ictal out strength as higher outside the seizure onset zone, where the Results and Figure S1 show it higher inside. The ictal half of Figure S4 \"\n      \"prints the region panel twice, so the result for pathology is not shown. The legend of Figure 4B describes a difference where the Results and the code use a correlation. The Methods count 110 interictal and 204 ictal recordings, and the code uses 109 and 203.\"),\n    P(\"other\",\n      \"DTF and PDCOH are the same quantity when computed for two channels at a time, as PySpi does, so the 13 measures count one twice (Figure S1 prints BF 9.84 for both). After the code's absolute values, \"\n      \"PSI, GD and IGCI give symmetric matrices, so their in and out strengths are equal and cannot tell a sink from a source.\", \"claim:fig3a-sink-five-measures\"),\n]\nrec = dict(schema_version=3, id=\"karimi-rouzbahani-2025-01\",\n           datasets=[dict(archive=\"openneuro\", id=\"ds004100\", version=\"1.1.3\", doi=\"10.18112/openneuro.ds004100.v1.1.3\", relation=\"primary\")],\n           paper=\"doi:10.1162/netn_a_00454\", date=__import__(\"datetime\").date(2027, 1, 1), entry=\"karimi-rouzbahani-2025\",\n           provenance=dict(kind=\"agent\", accountable=dict(name=\"CatalystNeuro\"), agent=dict(harness=\"Claude Code\", model=\"claude-opus-5-6\", protocol=\"pilot-21\"),\n                           runner=dict(platform=\"GitHub Actions\", url=\"https://github.com/encorescience/encore-registry/actions/runs/53120496757\")),\n           inputs=[dict(what=\"Harvard-Oxford subcortical atlas in MNI152 space (1 mm, threshold 0), which names the tissue at each contact, as atlas 3 of the mni2atlas tool does in the paper's code. Labels 1 and 12 are white matter.\",\n                        source=\"TemplateFlow, tpl-MNI152NLin6Asym_res-01_atlas-HOSPA_desc-th0_dseg.nii.gz, object version O.Tcu_rzLVaU4GFk0n8H.vfqK8s11tRK, md5 4b70d3b8f3dcb4ccdfcc1f04977d120a. Label names from github.com/templateflow/tpl-MNI152NLin6Asym at commit 318c81a96ed68654e4f07f369866060b538daedd\"),\n                   dict(what=\"The paper's analysis code, read for the preprocessing, the conversion of the measures, the rescaling and the tests.\",\n                        source=\"https://github.com/HamidKarimi-Rouzbahani/Intracranial_epilepsy_connectivity at commit 0ffc3fb5fc4d6cbc449b42e7ab4c3b57104fdc1e\"),\n                   dict(what=\"Code of the 13 connectivity measures, read to rewrite them.\", source=\"https://github.com/DynamicsAndNeuralSystems/pyspi at tag v1.1.0, with the PyPI packages cdt 0.5.23 and spectral_connectivity 1.1.2\"),\n                   dict(what=\"Code of the node metrics (Brain Connectivity Toolbox), read to rewrite them.\", source=\"https://github.com/brainlife/BCT at commit 049f05b\"),\n                   dict(what=\"Code of the Bayes factor tests, read to rewrite them.\", source=\"https://github.com/klabhub/bayesFactor at commit 8253c13\")],\n           outcomes=outcomes, findings=findings)\ntxt = yaml.safe_dump(rec, sort_keys=False, width=100, allow_unicode=True)\nopen(ROOT + \"attempts/karimi-rouzbahani-2025-01.yaml\", \"w\").write(txt)\nprint(len(outcomes), len(findings), S5)\nprint(\"em dash or banned word:\", re.findall(r\".{20}(?:\\u2014|\\brather\\b).{20}\", txt))\n"
}
```

```
{'reproduced': 14, 'partially_reproduced': 6, 'not_reproduced': 15}
Fri Jan  1 11:23:57 UTC 2027
Installed kernelspec registry-karimi-rouzbahani-2025 in executed/karimi-rouzbahani-2025/.venv/share/jupyter/kernels/registry-karimi-rouzbahani-2025
0 error(s)
pass  reproduce_karimi_rouzbahani_2025.ipynb  (1893 s)

real	31m50.613s
user	116m59.008s
sys	0m15.207s
Fri Jan  1 11:55:47 UTC 2027
total 2316
drwxr-xr-x 3 runner runner    4096 Jan  1 11:55 .
drwxr-xr-x 3 runner runner    4096 Jan  1 11:24 ..
-rw-r--r-- 1 runner runner     339 Jan  1 11:55 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  1 11:24 .venv
-rw-r--r-- 1 runner runner 2349871 Jan  1 11:55 reproduce_karimi_rouzbahani_2025.ipynb
-rw-r--r-- 1 runner runner     193 Jan  1 11:55 result.json
```

```
File created successfully at: /tmp/claude-1001/w/record.py (file state is current in your context — no need to Read it back)
```

**Agent**

It ran clean in 1,893 s. Now I'll diff the executed outputs against the dev run the conclusions came from, build the record, and pull out the plots.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; sed -i "s/, whose other rows agree with the file\. So/ (the outcome and Engel class of its other rows agree with the file). So/" record.py; python record.py; python - <<'E'
import json,re,base64,os,difflib
from texts import NB
nb=json.load(open("executed/karimi-rouzbahani-2025/"+NB))
ex="";n=0;os.makedirs("ex",exist_ok=True)
for c in nb["cells"]:
    if c["cell_type"]!="code": continue
    tag=(c["metadata"].get("tags") or ["code"])[0]; ex+="\n==== %s\n"%tag
    for o in c["outputs"]:
        if o["output_type"]=="stream":
            if o["name"]=="stderr": print("STDERR",tag,"".join(o["text"])[:300])
            else: ex+="".join(o["text"])
        elif "image/png" in o.get("data",{}): n+=1; open("ex/%02d_%s.png"%(n,tag.replace(":","_")),"wb").write(base64.b64decode(o["data"]["image/png"]))
open("ex.txt","w").write(ex); print(n,"images")
f=lambda t:[re.sub(r" \(\d+ s\)$","",l).rstrip() for l in t.splitlines() if l.strip() and not re.search(r"\d+ s( |$|in all| since)",l)]
d=[l for l in difflib.unified_diff(f(open("dev_C/out.txt").read()),f(ex),lineterm="",n=0) if not l.startswith(("@@","---","+++"))]
print(len(d)); print("\n".join(x[:220] for x in d[:30]))
from PIL import Image; import glob
F=sorted(glob.glob("ex/*.png")); 
for k in range(0,len(F),10):
    im=[Image.open(x).convert("RGB") for x in F[k:k+10]]; cols=[im[0::2],im[1::2]]; w=max(i.width for i in im); H=max(sum(i.height for i in c) for c in cols if c); S=Image.new("RGB",(2*w,H),"white")
    for c,col in enumerate(cols):
        y=0
        for i in col: S.paste(i,(c*w,y)); y+=i.height
    S.save("exs%d.png"%(k//10))
E
cd  python tools/entry.py check entries/karimi-rouzbahani-2025 2>&1 | tail; ls tools | head -40; git status --short; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/record.py", line 13, in <module>
    assert m and m[1] == v[0] and (m[2] == "True") == (k in SENS), (k, m and m.groups())
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: ('fig4b-within-patient-correlation', ('reproduced', 'False'))
39 images
796
-==== code1
+==== code
-==== code3
+==== code
-==== code21
+==== code
-ANM             142+       142+      318+      318+        68.1+      0.061         39/54
+ANM             142+       142+      319+      319+        68.2+      0.061         39/54
-DTF            2.22-     2e+05+     3.02-    4e+05+        7.14-     -0.054         20/54
-DCOH          0.323-     8e+04+    0.295-    2e+05+       0.236-     -0.019         21/54
-PDCOH          2.22-     2e+05+     3.02-    4e+05+        7.14-     -0.054         20/54
-SGC             380+     0.203+      608+    0.202+    4.36e+03+      0.067         41/54
+DTF            2.22-     2e+05+     3.02-    3e+05+        7.14-     -0.054         20/54
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > numcheck.py <<'E'
import re
from texts import *
ex=open("ex.txt").read(); sec={}
for p in re.split(r"(?m)^==== ",ex)[1:]: h,_,b=p.partition("\n"); sec[h]=sec.get(h,"")+b
for k,(o,a,t) in R.items():
    b=sec["claim:"+k]; nums=re.findall(r"-?\d+\.\d+(?:e\d+)?|\d+e\d+|\b\d{2,}\b",t); body=b.replace("e+0","e").replace("e+","e")
    miss=[n for n in nums if n not in body and n.lstrip("-") not in body]
    print(k,re.findall(r"OUTCOME \S+ (\S+) \| seed sensitive: (\S+)",b),"MISSING",miss)
E
python numcheck.py
for c in fig4b-within fig5a-bet fig4b-neg figs4 fig4a figs5-ictal fig6b-measures; do awk -v c="claim:$c" '/^====/{p=index($0,c)>0} p' ex.txt | grep -E "^====|^  (main|1b|2b|3b|seed|per rec) |with at least|^DCOH|scores" | cut -c1-330; done; grep -A13 "^==== reading" ex.txt; grep -E "SOZ rises|38|36," ex.txt | head
```

```
fig3a-sink-five-measures [('not_reproduced', 'False')] MISSING ['0.323']
fig3a-cds-opposite [('reproduced', 'False')] MISSING []
fig3a-seven-insufficient [('not_reproduced', 'False')] MISSING ['380', '0.203']
fig3b-source-anm-sgc [('partially_reproduced', 'False')] MISSING ['0.375']
fig3b-eleven-insufficient [('not_reproduced', 'False')] MISSING ['33.6']
fig3-anm-supports-both [('partially_reproduced', 'False')] MISSING []
figs1-engel-groups-similar [('reproduced', 'False')] MISSING []
figs2-in-strength-stable [('not_reproduced', 'False')] MISSING ['28.9', '5.01']
figs2-out-strength-stable [('not_reproduced', 'False')] MISSING ['0.549', '567']
figs3-interictal-out-strength [('not_reproduced', 'False')] MISSING ['380']
figs3-ictal-in-strength [('reproduced', 'False')] MISSING []
fig4a-cross-patient-correlation [('partially_reproduced', 'False')] MISSING []
fig4b-within-patient-correlation [('reproduced', 'False')] MISSING ['-0.005', '0.018']
fig4b-negative-frequency-domain [('not_reproduced', 'False')] MISSING ['0.151']
fig5a-first-passage-time [('not_reproduced', 'False')] MISSING []
fig5a-eccentricity [('not_reproduced', 'False')] MISSING []
fig5a-clustering-coefficient [('reproduced', 'False')] MISSING []
fig5a-betweenness [('not_reproduced', 'True')] MISSING ['5.43']
fig5b-eccentricity [('not_reproduced', 'False')] MISSING ['804', '39.4']
fig5b-betweenness [('partially_reproduced', 'False')] MISSING []
[... 115 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/exs0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/exs1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/exs2.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/exs3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > det.py <<'E'
import sys,os,pickle,hashlib
for v in ("OPENBLAS_NUM_THREADS",): os.environ[v]="1"
if sys.argv[1]=="L2": os.environ["OPENBLAS_L2_SIZE"]="2048"
sys.path.insert(0,"entries/karimi-rouzbahani-2025"); import numpy as np,scipy,numba,seeg_flow as sf
recs,jobs=pickle.load(open("jobs.pkl","rb")); j=[j for j in jobs if j["sub"]=="HUP117"][0]; o=sf.analyse_patient(j); G=np.nan_to_num(o["F"]["main"])
b=pickle.load(open("out2/HUP117.pkl","rb"))["F"]["main"]; d=np.abs(G-np.nan_to_num(b))/(np.abs(G)+1e-12)
print(sys.argv[1:],np.__version__,scipy.__version__,numba.__version__,hashlib.md5(G.tobytes()).hexdigest()[:8],"max rel diff by measure vs dev",dict(zip(sf.MEASURES,d.max((0,1,2,3,5)).round(6))),sum(c["conv"] for c in o["check"]))
E
L=executed/karimi-rouzbahani-2025/.venv/bin/python; D=v/bin/python
$L det.py L2 a & $L det.py L2 b & $D det.py L2 c & $D det.py no d & wait; date -u
```

```
['L2', 'c'] 2.5.5 1.18.1 0.68.1 86ecc20e max rel diff by measure vs dev {'ANM': np.float32(0.027778), 'IGCI': np.float32(0.0), 'CDS': np.float32(0.0), 'RECI': np.float32(0.0), 'CCE': np.float32(0.0), 'DI': np.float32(0.0), 'GD': np.float32(0.0), 'PSI': np.float32(0.0), 'DTF': np.float32(0.0), 'DCOH': np.float32(1e-06), 'PDCOH': np.float32(0.0), 'SGC': np.float32(0.0), 'LMFIT': np.float32(0.0), 'CDS_raw': np.float32(0.0), 'CCE5': np.float32(0.0), 'DI5': np.float32(0.0)} 1571
['no', 'd'] 2.5.5 1.18.1 0.68.1 f7380548 max rel diff by measure vs dev {'ANM': np.float32(0.0), 'IGCI': np.float32(0.0), 'CDS': np.float32(0.0), 'RECI': np.float32(0.0), 'CCE': np.float32(0.0), 'DI': np.float32(0.0), 'GD': np.float32(0.0), 'PSI': np.float32(0.0), 'DTF': np.float32(0.0), 'DCOH': np.float32(1e-06), 'PDCOH': np.float32(0.0), 'SGC': np.float32(0.0), 'LMFIT': np.float32(0.0), 'CDS_raw': np.float32(0.0), 'CCE5': np.float32(0.0), 'DI5': np.float32(0.0)} 1571
['L2', 'b'] 2.5.5 1.18.1 0.68.1 86ecc20e max rel diff by measure vs dev {'ANM': np.float32(0.027778), 'IGCI': np.float32(0.0), 'CDS': np.float32(0.0), 'RECI': np.float32(0.0), 'CCE': np.float32(0.0), 'DI': np.float32(0.0), 'GD': np.float32(0.0), 'PSI': np.float32(0.0), 'DTF': np.float32(0.0), 'DCOH': np.float32(1e-06), 'PDCOH': np.float32(0.0), 'SGC': np.float32(0.0), 'LMFIT': np.float32(0.0), 'CDS_raw': np.float32(0.0), 'CCE5': np.float32(0.0), 'DI5': np.float32(0.0)} 1571
['L2', 'a'] 2.5.5 1.18.1 0.68.1 86ecc20e max rel diff by measure vs dev {'ANM': np.float32(0.027778), 'IGCI': np.float32(0.0), 'CDS': np.float32(0.0), 'RECI': np.float32(0.0), 'CCE': np.float32(0.0), 'DI': np.float32(0.0), 'GD': np.float32(0.0), 'PSI': np.float32(0.0), 'DTF': np.float32(0.0), 'DCOH': np.float32(1e-06), 'PDCOH': np.float32(0.0), 'SGC': np.float32(0.0), 'LMFIT': np.float32(0.0), 'CDS_raw': np.float32(0.0), 'CCE5': np.float32(0.0), 'DI5': np.float32(0.0)} 1571
Fri Jan  1 11:56:47 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sec(){ awk -v c="claim:$1" '/^====/{p=index($0,c)>0} p' ex.txt; }
for c in fig3a-sink fig3a-seven fig3b-source fig3b-eleven figs3-inter fig5a-bet fig5b-ecc fig6a-inter fig6a-ictal fig6a-patient fig6-sep fig6b-ecc fig6b-bet fig6b-measures fig6c-met fig6c-meas figs5-inter figs5-epochs; do sec $c | grep -E "^====|^  (main|seed|per rec|folds by|5 folds)|^interictal: each|^ictal: each|scores|mean AUC|last|^  1b " | cut -c1-290; done
sec figs2-in | grep -E "^(ANM|CDS) "; sec figs2-out | grep -E "^SGC|^ANM|  main|  1b |seed|correl" | cut -c1-200; sec figs5-ictal | grep "mean AUC"; sec figs4 | grep -E "per rec|last fold"|cut -c1-260; sec fig6b-measures | grep -E "^(DI|LMFIT|DCOH) " | head -3; sec fig6c-meas | grep -E "^(DI|LMFIT|SGC|ANM) "|head -4; sec fig4b-neg | tail -16 | head -14; sec fig5b-ecc | grep -E "^ANM|^SGC"
```

```
==== claim:fig3a-sink-five-measures
interictal, in: signed BF per measure (last three rows: variants of the measure)
  main (all a)     not_reproduced        2 of 5: ['ANM', 'DI']; BF ANM 142+, DI 4e+06+, DTF 2.22-, DCOH 0.324-, PDCOH 2.22-
  1b               reproduced            5 of 5: ['ANM', 'DI', 'DTF', 'DCOH', 'PDCOH']; BF ANM 142+, DI 4e+06+, DTF 2e+05+, DCOH 8e+04+, PDCOH 2e+05+
  1b 4b            reproduced            5 of 5: ['ANM', 'DI', 'DTF', 'DCOH', 'PDCOH']; BF ANM 319+, DI 7e+06+, DTF 3e+05+, DCOH 2e+05+, PDCOH 3e+05+
  seed +0     not_reproduced        2 of 5: ['ANM', 'DI']; BF ANM 142+, DI 4e+06+, DTF 2.22-, DCOH 0.324-, PDCOH 2.22-
  seed +1000  not_reproduced        2 of 5: ['ANM', 'DI']; BF ANM 365+, DI 6e+06+, DTF 3.1-, DCOH 0.372-, PDCOH 3.1-
  seed +2000  not_reproduced        2 of 5: ['ANM', 'DI']; BF ANM 135+, DI 3e+06+, DTF 2.54-, DCOH 0.364-, PDCOH 2.54-
  seed +3000  not_reproduced        2 of 5: ['ANM', 'DI']; BF ANM 110+, DI 5e+06+, DTF 2.51-, DCOH 0.339-, PDCOH 2.51-
  seed +4000  not_reproduced        2 of 5: ['ANM', 'DI']; BF ANM 234+, DI 2e+06+, DTF 2.66-, DCOH 0.351-, PDCOH 2.66-
==== claim:fig3a-seven-insufficient
  main (all a)     not_reproduced        BF > 10: ['SGC 381+', 'LMFIT 4.14e+03+']; BF < 0.1: []
  1b               not_reproduced        BF > 10: ['LMFIT 4.14e+03+']; BF < 0.1: []
  1b 4b            not_reproduced        BF > 10: ['LMFIT 8.8e+03+']; BF < 0.1: []
  seed +0     not_reproduced        BF > 10: ['SGC 381+', 'LMFIT 4.14e+03+']; BF < 0.1: []
  seed +1000  not_reproduced        BF > 10: ['SGC 201+', 'LMFIT 4.88e+03+']; BF < 0.1: []
  seed +2000  not_reproduced        BF > 10: ['SGC 623+', 'LMFIT 2.75e+03+']; BF < 0.1: []
  seed +3000  not_reproduced        BF > 10: ['SGC 273+', 'LMFIT 4.44e+03+']; BF < 0.1: []
  seed +4000  not_reproduced        BF > 10: ['SGC 310+', 'LMFIT 3.64e+03+']; BF < 0.1: []
==== claim:fig3b-source-anm-sgc
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; cat > upd.py <<'E'
import re
s=open("texts.py").read()
def e(k,*ps):
    global s
    i=s.index(f'"{k}":('); j=s.index('"""),',i); b=s[i:j]
    for a,c in ps:
        assert b.count(a)>=1,(k,a); b=b.replace(a,c)
    s=s[:i]+b+s[j:]
e("fig3a-sink-five-measures",("0.323","0.324"))
e("fig3a-seven-insufficient",("BF 380","BF 381"),)
e("fig3b-source-anm-sgc",("0.375","0.374"))
e("fig3b-eleven-insufficient",("33.6","33.7"))
e("figs2-in-strength-stable",("28.9, 5.01","29, 5.02"))
e("figs2-out-strength-stable",("0.549","0.548"),("567","566"))
e("figs3-interictal-out-strength",("BF 380","BF 381"))
e("fig4b-within-patient-correlation",("median -0.005, mean 0.018","median -0.001, mean 0.029"),("a minimum of three SOZ contacts gives eight under both, and one of the five seeds gives eight and ten.","and a minimum of three SOZ contacts gives eight by the median and nine by the mean. Under the five seeds the median gives eight or nine and the mean nine or ten, and the outcome is the same."),("gives eight under both, and a minimum","gives eight under both, and a minimum"))
e("fig4b-negative-frequency-domain",("0.151","0.154"))
e("fig5a-betweenness",("5.43","5.46"))
e("fig5b-eccentricity",("804","805"),("39.4","39.3"))
e("fig6a-interictal-above-chance",("is 0.687","is 0.685"),("3.2e19","1.1e20"),("8.2e14","2.2e15"),("median 0.691, 52","median 0.689, 52"),("0.683 to 0.692","0.684 to 0.699"))
e("fig6a-ictal-above-chance",("is 0.665 from","is 0.667 from"),("0.798","0.794"),("against 0.498","against 0.500"),("2.8e18","3.7e18"),("7.9e13","9.7e13"),("is 0.665 to 0.673","is 0.667 to 0.677"))
e("fig6a-patient-range",("0.910 in","0.909 in"),("0.917 in","0.922 in"),("0.903 to 0.910","0.903 to 0.909"),("0.917 to 0.933","0.917 to 0.935"))
e("fig6a-interictal-as-good-as-ictal",("0.215","0.212"),("0.687","0.685"),("0.665","0.667"),("of 0.022","of 0.017"))
e("figs4-no-demographic-effects",("(BF 8), with frontal patients lower, and it is 6.3 to 8.8 over the five seeds","(BF 9.9), with frontal patients lower. That is just under the threshold, and it is 5.3 to 9.9 over the five seeds"),("BF 480","BF 390"),("BF 20,","BF 21,"))
e("figs5-interictal-epochs-equal",("0.29,","0.289,"),("0.748","0.749"))
e("figs5-ictal-early-higher",("0.322","0.321"))
e("fig6-separate-windows-better",("0.687","0.685"),("0.665","0.667"),("62.1","64.8"),("0.072","0.071"))
e("fig6b-eccentricity-highest",("0.367","0.532"),("0.061","0.0622"),("0.304","0.306"),("0.283","0.284"))
e("fig6b-betweenness-lowest",("0.166","0.164"))
e("fig6b-measures-di-anm",("against one measure (GD) and ANM against two (IGCI and GD), fewer than three","against two measures (IGCI and GD) and ANM against the same two, fewer than three"))
e("fig6c-metrics-ictal",("0.229","@B"),("0.415","@I"),("0.404","@O"),("0.378","@E"))
e("fig6c-measures-ictal",("0.412","0.413"),("0.399","0.400"),("0.368","0.367"))
s=s.replace('SENS={"fig4b-within-patient-correlation","fig5a-betweenness"}','SENS={"fig5a-betweenness"}')
s=s.replace('left out where constant."]','left out where constant.",\n"ANM and a few spectral fits amplify rounding, so another processor or linear-algebra setting changes some Bayes factors in the third digit and some AUCs by about 0.01. Runs with the same settings are identical."]')
ex=open("ex.txt").read(); b=ex[ex.index("==== claim:fig6c-metrics-ictal"):]; v={l.split()[0]:l.split()[1] for l in b.splitlines()[3:9]}; print(v)
for a,k in(("@B","btw"),("@I","in"),("@O","out"),("@E","ecc")): s=s.replace(a,v[k])
open("texts.py","w").write(s)
r=open("record.py").read(); r=r.replace("BF 480","BF 390").replace("gives eight positive measures here and the mean nine","gives eight positive measures here and the mean nine"); open("record.py","w").write(r)
E
python upd.py; python numcheck.py | grep -v "MISSING \[\]"
python - <<'E'
import re
s=open("build.py").read(); s=s.replace('dev=open("dev_C/out.txt").read()','dev=open("ex.txt").read()').replace("runtime_minutes: 38","runtime_minutes: 32").replace("about 38 minutes","about 32 minutes"); open("build.py","w").write(s)
E
awk '/claim:fig4b-within/{p=1}/claim:fig4b-neg/{p=0}p' ex.txt | grep -i "least"; grep -n "ANM   *5.4" ex.txt|head -3; python build.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/w/upd.py", line 22, in <module>
    e("fig6a-patient-range",("0.910 in","0.909 in"),("0.917 in","0.922 in"),("0.903 to 0.910","0.903 to 0.909"),("0.917 to 0.933","0.917 to 0.935"))
    ~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/upd.py", line 7, in e
    assert b.count(a)>=1,(k,a); b=b.replace(a,c)
           ^^^^^^^^^^^^^
AssertionError: ('fig6a-patient-range', '0.903 to 0.910')
fig3a-sink-five-measures [('not_reproduced', 'False')] MISSING ['0.323']
fig3a-seven-insufficient [('not_reproduced', 'False')] MISSING ['380', '0.203']
fig3b-source-anm-sgc [('partially_reproduced', 'False')] MISSING ['0.375']
fig3b-eleven-insufficient [('not_reproduced', 'False')] MISSING ['33.6']
figs2-in-strength-stable [('not_reproduced', 'False')] MISSING ['28.9', '5.01']
figs2-out-strength-stable [('not_reproduced', 'False')] MISSING ['0.549', '567']
figs3-interictal-out-strength [('not_reproduced', 'False')] MISSING ['380']
fig4b-within-patient-correlation [('reproduced', 'False')] MISSING ['-0.005', '0.018']
fig4b-negative-frequency-domain [('not_reproduced', 'False')] MISSING ['0.151']
fig5a-betweenness [('not_reproduced', 'True')] MISSING ['5.43']
fig5b-eccentricity [('not_reproduced', 'False')] MISSING ['804', '39.4']
[... 19 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** role of a reproduction attempt in the reproduction registry (repo ` branch `attempt/karimi-rouzbahani-2025`). Follow `docs/protocol.md` (version **`pilot-21`**) exactly, Author steps 1 to 5, then step 6 `python tools/entry.py handover entries/karimi-rouzbahani-2025`. Target: paper doi:10.1162/netn_a_00454 on OPENNEURO:ds004100 snapshot **1.1.3**. The user's full prompt is in section 6.

Deliverables: `entries/karimi-rouzbahani-2025/` (done, texts need number updates and a re-run), `attempts/karimi-rouzbahani-2025-01.yaml` (NOT yet written; builder exists), executed copy in `executed/karimi-rouzbahani-2025/`, handover, and a final report message. No `questions/` file is needed (I do not believe the claims file misreads the paper).

## 2. Key Technical Concepts
- 13 PySpi directed measures in numba/numpy, BCT node metrics, JZS Bayes factor t tests, Rouder ANOVA BF, TreeBagger-like forest, 10 contact draws, five seeds (+0, +1000..+4000), readings O1 to O4 ("1b" etc.), reading (a) main.
- Outcome follows the claim's own seed and the main reading; `assumed: true` where readings disagree.
- Protocol essentials: conclusions begin "**Result: ...**", every sentence backed by a printed number in the executed copy; the "A failure to reproduce here may be..." sentence in README and summary (already included by build.py); findings with `notebook`+`output`; critical/major findings with plots.
- Writing rules: no em dashes, never the word "rather", no bold except "**Result: ...**", YAML plain scalars without ": ".

## 3. Files and Code Sections
**Entry dir `entries/karimi-rouzbahani-2025/` (all created by me):** `pairwise.py`, `seeg_flow.py`, `forest.py`, `study.py` (new: readings, group values, tests, correlations, classify, contributions), `reproduce_karimi_rouzbahani_2025.ipynb`, `entry.yaml` (runtime_minutes 38), `requirements.in`, `requirements.lock.txt` (Python 3.13), `README.md`. `check`: 0 errors.

**Dev dir `$TMPDIR/w` (= /tmp/claude-1001/w, venv `v`):**
- `nb_src.py`: notebook source (`#%% md` / `#%% code <tag>` cells with @@Q/@@R placeholders).
- `texts.py`: single source of outcomes and conclusion texts: `R = {claim: (outcome, assumed, text)}`, `SENS` (set of seed-sensitive claims), `S_MD`, `DEVSUM`, `SENT`, `MATCH_MD`, `NB`.
- `build.py`: builds notebook, entry.yaml, README.md, requirements.in from nb_src.py + texts.py + claims file. **It asserts outcomes and SENS against `dev_C/out.txt` (dev run)**; since fig4b-within is no longer seed sensitive in the executed copy, change build.py to check against the executed output instead (`ex.txt`, whose lines "OUTCOME <claim> <outcome> | seed sensitive: <bool>" have the same form), e.g. `dev=open("ex.txt").read()`.
- `record.py`: writes `attempts/karimi-rouzbahani-2025-01.yaml` from the executed notebook + texts.py (asserts outcome and seed sensitivity agree; takes the 21 S5 medians from the executed output; MEAS fig4a [10, 5], fig4b 9; 16 findings). In its fourth-last paper finding it says "region of resection has an effect on ictal localisation (BF 480)": **change to BF 390**. Also uses "AUCs are about 0.1 higher" (0.785/0.794 vs 0.685/0.667, fine).
- `numcheck.py`: lists numbers in each text missing from the executed section output (`ex.txt`).
- `ex.txt` (text outputs of the executed copy), `ex/*.png` (39 images), `exs0..3.png` contact sheets; `devrun.py` (A/B/C parts with cached classification), `out2/*.pkl`, `det.py`.

**Read, unchanged:** docs/protocol.md, claims/karimi-rouzbahani-2025.yaml, paper, supplement, fouke-2025 files. I changed nothing I did not create. `git status` shows sandbox placeholders (.bashrc, .mcp.json, .idea, .vscode, scripts, etc.); leave them alone.

## 4. Errors and fixes
- Missing patient HUP114: run, 55/55 done.
- Flat contacts (HUP138 RF04, HUP160 RL1, constant at -34844 uV) were missed because filtering left numerical noise: flatness now detected on raw samples and those contacts are left out of networks.
- HUP111 run-04 removed via `sf.without(...)` in the sanity cell.
- NameErrors (`EP`, `ER`, `label` for variants), boxplot deprecation, nan in onset check: fixed.
- `record.py` assertion failed because the executed copy has fig4b-within seed sensitive False (dev had True).
- Cause of small dev/executed differences: `OPENBLAS_L2_SIZE=2048` (set only in the notebook) changes rounding; ANM and a few spectral fits amplify it. Verified with det.py: with the same setting runs are bit-identical (locked venv twice and dev venv give the same hash), so a re-run will give the same numbers as the first executed copy.
- System reminders (not from the user) repeatedly ask: split slow commands, run independent ones in parallel in one tool call, keep checks about a minute, do not drop checks, do not overload the machine.

## 5. Problem Solving
**First full run** `python tools/entry.py all`: pass, 0 errors, notebook 1893 s (31m50s wall), no stderr, ended 11:55:47 UTC. All 39 plots from the executed copy were viewed: correct and readable. Counts: 14 reproduced, 6 partially, 15 not reproduced (35 claims, none blocked).

**Outcomes (executed):** reproduced: fig3a-cds-opposite, figs1, figs3-ictal-in-strength, fig4b-within (assumed), fig5a-clustering, fig6a-interictal/ictal-above-chance, fig6a-patient-range, fig6a-interictal-as-good, figs4 (assumed), figs5-epochs-above (assumed), figs5-interictal-epochs-equal, fig6-separate-windows (assumed), fig6b-betweenness-lowest. Partial: fig3b-source (assumed), fig3-anm-supports-both, fig4a, fig5b-betweenness (assumed), fig5b-passage-clustering, fig6c-metrics. Not reproduced: fig3a-sink (assumed), fig3a-seven, fig3b-eleven, figs2-in (assumed), figs2-out (assumed), figs3-interictal-out (assumed), fig4b-negative, fig5a-first-passage, fig5a-eccentricity (assumed), fig5a-betweenness (seed sensitive), fig5b-eccentricity, figs5-ictal-early, fig6b-eccentricity, fig6b-measures, fig6c-measures. Seed sensitive in the executed copy: **only fig5a-betweenness**.

**Text corrections needed in `texts.py` (old → executed value):**
- fig3a-sink: 0.323 → 0.324
- fig3a-seven: SGC BF 380 → 381; the O1b SGC BF 0.203 is printed only in the fig3a-sink table: drop the number or keep "no evidence"
- fig3b-source: SGC 0.375 → 0.374
- fig3b-eleven: DCOH 33.6 → 33.7
- figs2-in: ANM 28.9, 5.01 → 29, 5.02
- figs2-out: 0.549 → 0.548; 567 → 566
- figs3-interictal-out: O1b SGC 380 → check its table value (about 381)
- fig4b-within: DCOH median -0.005, mean 0.018 → -0.001, 0.029; minimum three contacts now gives 8 (median) and 9 (mean), so it also meets the criterion; seeds: +0, +4000 8/9; +1000, +2000 9/9; +3000 9/10, all reproduced. Rewrite "fragile" sentences (only O1b, with 8/8, misses), remove from `SENS`
- fig4b-negative: BF range 0.151 → 0.154 (to 8.95); in the seeds DCOH is sometimes positive by the median; +3000 mean r negative only DTF, PDCOH, SGC (still valid)
- fig5a-betweenness: ANM 5.43 → about 5.5 (read the exact table value)
- fig5b-eccentricity: 804 → 805; 39.4 → 39.3
- fig6a-interictal: 0.687 → 0.685; BF 3.2e19 → 1.1e20, 8.2e14 → 2.2e15; by contact 0.691 → 0.689; seeds 0.683 to 0.692 → 0.684 to 0.699
- fig6a-ictal: 0.665 → 0.667; 0.798 → 0.794; chance 0.498 → 0.500; BF 3.7e18, 9.7e13; seeds 0.667 to 0.677
- fig6a-patient-range: interictal 0.468 to 0.909, ictal 0.471 to 0.922; highest over seeds interictal 0.903 to 0.909, ictal 0.917 to 0.935; per recording highest 0.898
- fig6a-as-good: BF 0.212; medians 0.685, 0.667; difference 0.017 (printed rounding)
- figs4: ictal region BF 8 → 9.9 (just below the threshold), seeds 5.3 to 9.9; class scores BF 480 → 390 (printed 3.9e+02); per recording 20 → 21
- figs5-interictal-equal: 0.29 → 0.289; means 0.722 to 0.749
- figs5-ictal-early: BF 0.207 to 0.321; means differ by at most 0.025 (0.778 vs 0.753, derived)
- fig6-separate: pooled 0.685, 0.667; paired BF 62.1 → 64.8; ictal gain 0.072 → 0.071
- fig6b-eccentricity: 0.367 → 0.532; 0.061 → 0.0622; in 0.304 → 0.306; ecc 0.283 → 0.284
- fig6b-betweenness: median 0.166 → 0.164; "all BF above 1e40" check in the fig6b-eccentricity table
- fig6b-measures: DI has evidence against two (IGCI, GD) and ANM against two, fewer than three; LMFIT 0.314, DCOH 0.302, DI third 0.299
- fig6c-metrics: btw 0.229, in 0.415 → read the exact executed values from the fig6c-metrics table in ex.txt
- fig6c-measures: LMFIT 0.413, SGC 0.400, DI 0.396, ANM 0.367; in one seed DI beats GD
- reading-match totals unchanged (73, 90, 78, 97, 72, 86 of 130), so MATCH_MD stands.

**Dataset findings (confirmed in the notebook):** HUP111 ictal run-02 = run-04 (identical but for the last 50 samples, zeros in run-02; EDF ids the same in 1.1.0 to 1.1.3) critical; HUP133 LB1/LB2 (5 ictal) and HUP144 RA9/RA10 (all 7) carry one signal, major; HUP180 interictal run-02 SOZ list 2 vs 8, major; constant traces RF04, RL1 minor; HUP157 Engel 1B vs 3A in Table S1 minor (1B in every snapshot that has Engel scores); HUP132 listed without files minor; coordsystem.json fsaverage/m and HUP151 trailing space minor; HUP089 25/94 and HUP116 12/50 coordinates minor. Seizure onset check: SOZ line length rises in 50 of 55 patients, more than elsewhere in 45.
**Paper findings:** orientation of DTF/DCOH/PDCOH/SGC (O1), lengths (O2; O1b+O2b match 13 of 13 in the interictal eccentricity panel), missing scripts and PySpi release, AUC form, Fig 4B sign, 5 vs 10 folds, internal slips, DTF = PDCOH for pairs and symmetric PSI/GD/IGCI.

Checks outside the notebook: kernels vs packages agree (1e-14 to 1e-16, ANM 1e-4, reversed-order spectral up to 0.018); PySpi "kernel" estimator not run (about 13 h).

## 6. All user messages
Only one substantive user message, plus an image-dimension note ("[Image: original 1224x2086, displayed at 1174x2000. Multiply coordinates by 1.04 to map to original image.]") and automated reminders. It said, in full substance:
"You are the author of a reproduction attempt in the reproduction registry. The repository is checked out in the current directory. Follow docs/protocol.md exactly; it is the whole method. Read it first, then README.md and docs/design.md for context. Look at the newest entry (entries/fouke-2025/ with claims/fouke-2025.yaml and attempts/fouke-2025-01.yaml) for the file formats, but do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough.

Target: paper doi:10.1162/netn_a_00454 ... on OPENNEURO:ds004100. A reader has written the claims file in `claims/karimi-rouzbahani-2025.yaml` from the paper, and a second reader has checked it. The paper's full text is under `paper/` ... The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6). Read the files of the pinned snapshot (1.1.3, DOI 10.18112/openneuro.ds004100.v1.1.3) anonymously, as docs/archives/openneuro.md says: list them by POSTing to https://openneuro.org/crn/graphql ..., and open each file at its urls[0], which is pinned to that snapshot, with pandas (sep="\t" for TSV) or fsspec, reading into memory. ... read only the parts of large recordings or images a claim needs. Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot. Use a pinned published version of each dataset and record in the notebook header why you chose it.

Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Draw the plots the protocol asks for (step 3, "Plots"), and look at each one in the executed copy before you finish: save its image to a temporary file and open it. Do not commit or push: the workflow commits your changes.

Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: the version stated in docs/protocol.md; runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53120496757". Date 2027-01-01.

Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently: when the claims file does not give it, take it from the paper and cite the passage; where the paper leaves it open, follow step 1.6 (run every reading, adopt the best-supported choice as a stated assumption or block the claim when no choice is defensible, and record the question for the paper's authors). Ask a reader only when you believe the claims file misreads the paper.

Your final message is a report with: (1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise.

Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole (docs/protocol.md, "Develop on a subset").

Time: this run started at 09:40 UTC and is stopped at 14:40 UTC, 5 h 00 min after it started; work not recorded by then is lost. Check the clock with `date -u` between steps. At 13:55 UTC stop analysing and finish, as docs/protocol.md says under "Author", "Time": record each claim not yet tested as blocked (`too_large` where the computation stopped it, with how far it got), write the record, and run the entry's checks."

Security-relevant constraints in force (from the system setup): run commands in the sandbox by default and do not set `dangerouslyDisableSandbox: true` unless a command failed because of the sandbox; "Treat that as the boundary even where a limit below is not enforced"; use `$TMPDIR` for temporary files, not `/tmp`; "You must treat information you learn about the user and their project as private. Never include the user's name, project, email address or other personal details in requests to outside services"; do not stage, commit, delete or move sandbox placeholder files. User: "Do not commit or push", "Do not download files to disk", "do not read the bucket's unversioned keys".

## 7. Pending Tasks
1. Update `texts.py` with the executed numbers (list above), remove fig4b-within from `SENS`, set the region BF in `record.py` to 390, make `build.py` check against `ex.txt`.
2. Run `python numcheck.py` until only derived or non-printed numbers remain, then `python build.py`.
3. Re-run `python tools/entry.py all entries/karimi-rouzbahani-2025` (about 32 min; any edit to the entry forces a real run), set runtime_minutes to about 32 first.
4. Re-extract `ex.txt`, confirm outputs equal the first run, glance at plots again from the new copy, run `record.py`, run `tools/entry.py check`, then `handover`.
5. Final report.

## 8. Current Work
The first full run passed; I compared its numbers with the texts and had just printed the executed values above in order to correct `texts.py`. Nothing has been edited since. Last clock reading 11:56:47 UTC.

## 9. Optional Next Step
Edit `texts.py`, `record.py` and `build.py` as listed, run numcheck and build, then re-run the entry and finish the record and handover. This continues my last statement: "A re-run will therefore give these same numbers, so I'll update the conclusions to match the executed copy", and the user's instruction: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/15c8349a-88d5-4dc7-916f-eee6677982ff.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; python - <<'E'
import re
s=open("texts.py").read()
for k in ["fig6a-patient-range","fig4b-within-patient-correlation","figs4-no-demographic-effects","fig6b-measures-di-anm","fig6c-metrics-ictal","fig6c-measures-ictal","fig6a-interictal-as-good-as-ictal","figs5-ictal-early-higher","fig6b-eccentricity-highest","fig4b-negative-frequency-domain","fig5a-betweenness"]:
    i=s.index(f'"{k}":('); print(s[i:s.index('"""),',i)],"\n")
i=s.index("SENS"); print(s[i:i+200])
E
awk '/==== claim:fig6a-patient-range/{p=1}/==== claim:fig6a-interictal-as/{p=0}p' ex.txt; awk '/==== claim:fig6c-metrics/{p=1}p' ex.txt | head -60; grep -n "380\|0\.203" texts.py | cut -c1-80
```

```
Fri Jan  1 11:58:14 UTC 2027
"fig6a-patient-range":(RP,False,"""Patients range from an AUC of 0.468 to 0.910 in the interictal period and from 0.471 to 0.917 in the ictal period, so both ends hold together and in each period. The upper end is only just above 0.9. Over the five seeds the highest AUC is 0.903 to 0.910 interictal and 0.917 to 0.933 ictal, and the outcome is the same. In the per-recording variant the highest is 0.898, below 0.9. 

"fig4b-within-patient-correlation":(RP,True,"""Nine measures have a positive correlation over the SOZ contacts of a patient when the sign is read from the mean r over patients, as in the paper, and eight when it is read from the median r. DCOH is the one that differs (median -0.005, mean 0.018). The match is fragile. Reading (b) of O1 gives eight under both, a minimum of three SOZ contacts gives eight under both, and one of the five seeds gives eight and ten. DI (median r 0.564) and LMFIT (0.690) have clear positive correlations. 

"figs4-no-demographic-effects":(RP,True,"""No effect of outcome, region, pathology or modality on the AUC has BF above 10 in either period, over 48 patients. The largest is region in ictal data (BF 8), with frontal patients lower, and it is 6.3 to 8.8 over the five seeds. This rests on the AUC from predicted classes, as the code computes it. With the AUC from class scores region has BF 480 in ictal data, and in the per-recording variant BF 20, so the absence of a region effect is not firm. No BF is below 0.1. 

"fig6b-measures-di-anm":(NP,False,"""DI has evidence for a higher contribution against one measure (GD) and ANM against two (IGCI and GD), fewer than three. The two highest medians are LMFIT and DCOH, with DI third at 0.299. SGC is lower than two measures (DCOH and LMFIT). None of the three parts holds, under any reading or seed. 

"fig6c-metrics-ictal":(PP,False,"""Betweenness centrality has the lowest median contribution in the ictal period (0.229), as the paper reports, but in strength (0.
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for k in fig4b-within fig4b-negative fig5a-betweenness fig6b-ecc fig6b-measures figs5-ictal-early figs4-no fig6a-interictal-as; do awk -v k="claim:$k" '/^==== claim:/{p=index($0,k)>0}p' ex.txt | cut -c1-190 | head -75; done; python - <<'E'
s=open("texts.py").read()
for k in ["fig3a-seven-insufficient","fig6a-interictal-above-chance","fig6a-ictal-above-chance","fig6-separate-windows-better"]:
    i=s.index(f'"{k}":('); print(s[i:s.index('"""),',i)],"\n")
E
```

```
==== claim:fig4b-within-patient-correlation
r over the SOZ contacts of a patient, by measure
       median   mean  median O1b  median, 3+ contacts  patients  r > 0
ANM     0.283  0.128       0.283                0.297        55     33
IGCI   -0.118 -0.020      -0.118               -0.127        55     19
CDS     0.154  0.168       0.154                0.158        55     34
RECI    0.258  0.184       0.258                0.223        55     36
CCE     0.221  0.179       0.221                0.218        55     34
DI      0.564  0.432       0.564                0.538        55     44
GD      0.175  0.121       0.175                0.191        55     37
PSI     0.213  0.187       0.213                0.243        55     33
DTF    -0.400 -0.236      -0.463               -0.402        55     19
DCOH   -0.001  0.029      -0.149               -0.003        55     27
PDCOH  -0.400 -0.236      -0.463               -0.402        55     19
SGC    -0.066 -0.033      -0.241               -0.059        55     24
LMFIT   0.690  0.549       0.690                0.676        55     49
criterion applied to each reading (claim's own seed):
  main (all a)     reproduced            positive measures: 8 by the median r, 9 by the mean r
  1b               partially_reproduced  positive measures: 8 by the median r, 8 by the mean r
  4b               reproduced            positive measures: 8 by the median r, 9 by the mean r
[... 226 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python - <<'E'
s=open("upd.py").read()
s=s.replace(',("0.903 to 0.910","0.903 to 0.909")','').replace('("BF 380","BF 381"),)','("BF 380","BF 381"),("no evidence (BF 0.203)","no evidence"))',1)
i=s.index("s=s.replace('left out where"); j=s.index("\n",i); s=s[:i]+s[j+1:]
open("upd.py","w").write(s)
E
python upd.py; sed -i 's/BF 480/BF 390/' record.py; python numcheck.py | grep -v "MISSING \[\]"
python - <<'E'
s=open("build.py").read(); s=s.replace('dev=open("dev_C/out.txt").read()','dev=open("ex.txt").read()').replace("runtime_minutes: 38","runtime_minutes: 32").replace("38 minutes","32 minutes"); open("build.py","w").write(s)
t=open("texts.py").read(); print(t[t.index("SENS="):])
E
grep -n "38\|dev_C\|32 min" build.py | cut -c1-200; grep -n "minutes\|OPENBLAS" nb_src.py | head
```

```
{'in': '0.414', 'out': '0.404', 'fpt': '0.374', 'cc': '0.374', 'ecc': '0.377', 'btw': '0.226'}
figs4-no-demographic-effects [('reproduced', 'False')] MISSING ['390', '0.1']
figs5-ictal-early-higher [('not_reproduced', 'False')] MISSING ['0.025']
fig6b-betweenness-lowest [('reproduced', 'False')] MISSING ['1e40']
SENS={"fig5a-betweenness"}
S_MD="""**What the checks show.** Counts, sampling rates, durations, channel names and units agree with the metadata, apart from the problems shown below. The 55 patients include 36 with Engel I outcome where the paper has 35. Line length rises at the marked onset in the SOZ contacts of 50 of 55 patients and more there than elsewhere in 45, which is consistent with the onset times and the SOZ labels. In five patients it does not rise, so the labels are supported there only by the metadata. Interictal files carry no events to check. HUP179 has 38 SOZ contacts, so under reading (a) of O4 no non-SOZ contact is left and the group tests have 54 patients."""
DEVSUM=["The 13 measures were rewritten from PySpi v1.1.0 and the packages it calls. PySpi factorises the spectrum separately for each order of a pair; here each pair is factorised once. DI and CCE use the Gaussian estimator with the history of 10 from Text S1. PySpi's \"kernel\" estimator was not run, as it was estimated at about 13 hours.",
"The PySpi release, the lengths for shortest paths, the form of first passage time and the orientation of the spectral matrices are not given by the paper. All readings were run except PySpi releases, which share these definitions up to v1.1.1.",
"The classifier used 10 runs per patient (one for each draw of contacts) and 10 label shuffles where the Methods give 1,000. The forest is a compiled rewrite of MATLAB's TreeBagger with its documented defaults.",
"The notch filter's design and the atlas file (the same Harvard-Oxford atlas, from TemplateFlow) are standard choices.",
"One recording of HUP111 was left out as a duplicate. HUP180's corrected
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "DEVSUM\|S_MD\|SENT\|NB\b\|MATCH_MD" build.py record.py nb_src.py | cut -c1-200; grep -n -i "seed sensitive\|seed-sensitive\|fragile\|depends on the draw" nb_src.py record.py build.py | cut -c1-250; grep -no "[^.]*0\.\(685\|687\|665\|798\|794\|785\)[^.]*" nb_src.py record.py build.py| cut -c1-250
```

```
build.py:18:s=s.replace("@@MD:sanity@@",S_MD.replace("**What the checks show.**","What the checks show."))
build.py:23:S=MATCH_MD+f"\n\n### Outcomes\n\n{n[RP]} claims are reproduced, {n[PP]} partially reproduced and {n[NP]} not reproduced.\n\n| Claim | Outcome | Rests on an assumption | Seed sensitive |\n|
build.py:24:S+="\n\n"+SENT+"\n\n### Differences from the paper's method\n\n"+"\n".join("- "+d for d in DEVSUM)
build.py:44:nbformat.validate(nb); nbformat.write(nb,E+NB)
build.py:57:- path: {NB}
build.py:82:{SENT}
build.py:94:- `{NB}`: the analysis, about 32 minutes on four processors.
record.py:5:nb = json.load(open(ROOT + "executed/karimi-rouzbahani-2025/" + NB))
record.py:87:    d = dict(claim=k, outcome=o, notebook=NB, output="claim:" + k, notes=" ".join(t.split()) + ask(k))
record.py:97:D = lambda kind, sev, tag, st, **k: dict(kind=kind, about="data", severity=sev, statement=st, notebook=NB, output=tag, **k)
record.py:98:P = lambda kind, st, tag=None: dict(kind=kind, about="paper", statement=st, **(dict(notebook=NB, output=tag) if tag else {}))
nb_src.py:338:    print("OUTCOME", claim, OUTCOME[claim]["outcome"], "| seed sensitive:", OUTCOME[claim]["seed_sensitive"])
record.py:12:    m = re.search(rf"OUTCOME {re.escape(k)} (\S+) \| seed sensitive: (\S+)", out["claim:" + k])
build.py:8:for k,o in re.findall(r"^OUTCOME (\S+) \S+ \| seed sensitive: (\S+)",dev,re.M): assert (k in SENS)==(o=="True"),k
build.py:23:S=MATCH_MD+f"\n\n### Outcomes\n\n{n[RP]} claims are reproduced, {n[PP]} partially reproduced and {n[NP]} not reproduced.\n\n| Claim | Outcome | Rests on an assumption | Seed sensitive |\n|---|---|---|---|\n"+"\n".join(f"| {k} | {nice(v[0]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python - <<'E'
s=open("texts.py").read()
s=s.replace('left out where constant."]','left out where constant.",\n"ANM and a few spectral fits amplify rounding. A development run with another OpenBLAS cache setting gave slightly different Bayes factors and AUCs, and in one seed another result for the within-patient correlation claim. Its outcomes for the claims\' own seed were the same. Runs with the setting in the notebook were identical on this machine."]')
assert "amplify rounding" in s; open("texts.py","w").write(s)
E
python - <<'E'
import re
d=lambda f:dict(re.findall(r"^OUTCOME (\S+) (\S+)",open(f).read(),re.M))
a,b=d("dev_C/out.txt"),d("ex.txt"); print(len(a),len(b),[k for k in b if a.get(k)!=b[k]])
E
cp ex.txt ex1.txt; cp -r ex ex_first; python build.py; cd  grep -n "—\|rather" -r entries/karimi-rouzbahani-2025/*.{md,yaml,py} | head; python tools/entry.py check entries/karimi-rouzbahani-2025; date -u
```

```
35 35 []
{'reproduced': 14, 'partially_reproduced': 6, 'not_reproduced': 15}
0 error(s)
Fri Jan  1 11:58:55 UTC 2027
```

**Agent calls Bash**

```bash
cd  python tools/entry.py all entries/karimi-rouzbahani-2025 2>&1 | tail -15; date -u; git status --short | head -30
```

```
Installed kernelspec registry-karimi-rouzbahani-2025 in executed/karimi-rouzbahani-2025/.venv/share/jupyter/kernels/registry-karimi-rouzbahani-2025
0 error(s)
pass  reproduce_karimi_rouzbahani_2025.ipynb  (1881 s)
Fri Jan  1 12:30:37 UTC 2027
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
?? entries/karimi-rouzbahani-2025/
?? scripts
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
import json,re,base64,os
nb=json.load(open("executed/karimi-rouzbahani-2025/reproduce_karimi_rouzbahani_2025.ipynb"))
t=[];n=0;same=0;err=0;os.makedirs("ex2",exist_ok=True)
old=sorted(os.listdir("ex_first"));oldb={open("ex_first/"+f,"rb").read() for f in old}
for c in nb["cells"]:
    for o in c.get("outputs",[]):
        if o["output_type"]=="error" or o.get("name")=="stderr": err+=1
        if "text" in o: t.append("".join(o["text"]))
        p=o.get("data",{}).get("image/png")
        if p:
            b=base64.b64decode("".join(p)); open(f"ex2/{n:02d}.png","wb").write(b); n+=1; same+=b in oldb
        
new="".join(t); open("ex_new.txt","w").write(new)
strip=lambda s:[l for l in s.splitlines() if l.strip() and not l.startswith("====")]
import difflib
print("images",n,"identical",same,"errors",err)
d=[l for l in difflib.unified_diff(strip(open("ex1.txt").read()),strip(new),lineterm="",n=0)]
print(len(d)); print("\n".join(x[:160] for x in d[:30]))
E
python record.py && cd  && python tools/entry.py check entries/karimi-rouzbahani-2025; grep -n "—\|rather" attempts/karimi-rouzbahani-2025-01.yaml; ls tools; sed -n 1,45p attempts/karimi-rouzbahani-2025-01.yaml
```

```
images 39 identical 39 errors 0
15
--- 
+++ 
@@ -2 +2 @@
-55 patients, 316 recordings, 786 s since the start
+55 patients, 316 recordings, 774 s since the start
@@ -737,3 +737,3 @@
-interictal variants, 227 s
-ictal main and readings, 740 s
-ictal variants, 853 s
+interictal variants, 228 s
+ictal main and readings, 741 s
+ictal variants, 854 s
@@ -1140 +1140 @@
-{'not_reproduced': 15, 'reproduced': 14, 'partially_reproduced': 6} | 35 claims | 1883 s in all
+{'not_reproduced': 15, 'reproduced': 14, 'partially_reproduced': 6} | 35 claims | 1871 s in all
35 16 [0.732, 0.752, 0.778, 0.738, 0.733, 0.725, 0.815, 0.789, 0.813, 0.758, 0.793, 0.812, 0.797, 0.796, 0.761, 0.793, 0.75, 0.761, 0.8, 0.779, 0.778]
em dash or banned word: []
0 error(s)
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/entry.py handover entries/karimi-rouzbahani-2025 2>&1 | tail -40; date -u; git status --short | grep -v "^?? \."; sed -n '/^findings/,$p' attempts/karimi-rouzbahani-2025-01.yaml; grep -n -i "handover\|readme_row\|validate" docs/protocol.md | cut -c1-220
```

```
wrote executed/karimi-rouzbahani-2025/handover
Fri Jan  1 12:31:37 UTC 2027
?? attempts/karimi-rouzbahani-2025-01.yaml
?? entries/karimi-rouzbahani-2025/
?? scripts
findings:
- kind: metadata_error
  about: data
  severity: critical
  statement: One seizure of HUP111 is deposited twice, as ictal run-02 and ictal run-04. All 104 channels
    are identical over the whole file but for 50 samples (0.1 s) at the end, where run-02 holds zeros
    and run-04 the signal. Both files give the same onset, offset and duration, and nothing says that
    they are one recording. Run-05 has the same length and is a different recording.
  notebook: reproduce_karimi_rouzbahani_2025.ipynb
  output: finding-hup111-duplicate
  versions:
  - 1.1.0
  - 1.1.1
  - 1.1.2
  - 1.1.3
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -R executed/karimi-rouzbahani-2025/handover | head -20; python3 - <<'E'
import json,re,glob
f=glob.glob("/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/15c8349a*.jsonl")[0]
seen=set()
for l in open(f):
    d=json.loads(l)
    if d.get("type")!="assistant":continue
    for b in d["message"]["content"]:
        t=b.get("text") or b.get("thinking") or ""
        for s in re.split(r"(?<=[.\n])\s+",t):
            if re.search(r"protocol|claims file|report point",s,re.I) and s not in seen: seen.add(s); print("-",s[:330])
E
grep -n -i "protocol\|assum" entries/karimi-rouzbahani-2025/README.md attempts/karimi-rouzbahani-2025-01.yaml | cut -c1-260 | head -40
```

```
executed/karimi-rouzbahani-2025/handover:
forest.py
karimi-rouzbahani-2025.yaml
pairwise.py
reproduce_karimi_rouzbahani_2025.ipynb
seeg_flow.py
study.py
- I'll run HUP114 now and re-read the claims and the protocol.
attempts/karimi-rouzbahani-2025-01.yaml:19:    protocol: pilot-21
attempts/karimi-rouzbahani-2025-01.yaml:54:  - Assumed, reading (a) of O1, that in and out strength follow the Methods' definition (inward and outward
attempts/karimi-rouzbahani-2025-01.yaml:69:  assumed: true
attempts/karimi-rouzbahani-2025-01.yaml:120:  - Assumed, reading (a) of O1, that in and out strength follow the Methods' definition (inward and outward
attempts/karimi-rouzbahani-2025-01.yaml:135:  assumed: true
attempts/karimi-rouzbahani-2025-01.yaml:207:  - Assumed, reading (a) of O1, that in and out strength follow the Methods' definition (inward and outward
attempts/karimi-rouzbahani-2025-01.yaml:222:  assumed: true
attempts/karimi-rouzbahani-2025-01.yaml:234:  - Assumed, reading (a) of O1, that in and out strength follow the Methods' definition (inward and outward
attempts/karimi-rouzbahani-2025-01.yaml:249:  assumed: true
attempts/karimi-rouzbahani-2025-01.yaml:261:  - Assumed, reading (a) of O1, that in and out strength follow the Methods' definition (inward and outward
attempts/karimi-rouzbahani-2025-01.yaml:276:  assumed: true
attempts/karimi-rouzbahani-2025-01.yaml:335:  - Assumed, reading (a) of O1, that in and out strength follow the Methods' definition (inward and outward
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "seed\|reading\|subset\|runtime\|too_large\|hour\|minutes" docs/protocol.md | cut -c1-260 | head -70; sed -n 690,712p docs/protocol.md; grep -n "assumptions" -A40 attempts/karimi-rouzbahani-2025-01.yaml | head -60; grep -n "O1\b\|O2\b\|O3\b\|O4\b" $TMPDIR/w/nb_src.py | head -20 | cut -c1-400
```

```
91:     then a reading of the paper, and the note says what it was
115:     form the denominator, which subset is meant), list in the criterion the
116:     readings the paper's text plausibly allows, before the analysis. The
118:     notebook shows every reading, the notes say which ones match, and the
127:     If it cannot change the outcome (a plotting bin, a random seed), use a
130:     is chosen), the criterion names the readings the paper's text allows,
133:     adopts the reading the paper best supports, as an assumption, or blocks
141:     several readings does not apply: absence is judged on the paper's test
207:**Time.** An author run is stopped five hours after it starts, and whatever
211:blocked, `too_large` where the computation is what stopped it, saying how far
285:     applies (`too_large`, `not_runnable`, `data_unreadable` and so on),
305:   - `data_unreadable` and `too_large`.
319:   a method detail the claims file does not give (which trials, which subset,
327:   - When the paper allows more than one reading of a detail that could
328:     change the outcome, run every reading, as for the readings a criterion
330:   - When the readings give different outcomes, or the paper does not settle
335:     result under every plausible reading, so that the outcome's dependence
340:     with the result of every reading that was run.
343:     notes (what is open, the passages that bear on it, how the readings
346:     plotting bin, a random seed) takes a standard choice, said to be one.
[... 61 more lines not kept]
```

**Agent**

The reproduction attempt is finished and handed over: of 35 claims, 14 are reproduced, 6 partially reproduced, 15 not reproduced and none blocked. The entry passes its checks with 0 errors. The attempt record is `attempts/karimi-rouzbahani-2025-01.yaml`. I have not verified my own work, and nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| fig3a-sink-five-measures (A) | not reproduced |
| fig3a-seven-insufficient | not reproduced |
| fig3a-cds-opposite | reproduced |
| fig3b-source-anm-sgc (A) | partially reproduced |
| fig3b-eleven-insufficient | not reproduced |
| fig3-anm-supports-both | partially reproduced |
| figs1 | reproduced |
| figs2-in-strength-stable (A) | not reproduced |
| figs2-out-strength-stable (A) | not reproduced |
| figs3-ictal-in-strength | reproduced |
| figs3-interictal-out-strength (A) | not reproduced |
| fig4a | partially reproduced |
| fig4b-within-patient-correlation (A) | reproduced |
| fig4b-negative-frequency-domain | not reproduced |
| fig5a-first-passage | not reproduced |
| fig5a-clustering | reproduced |
| fig5a-eccentricity (A) | not reproduced |
| fig5a-betweenness (S) | not reproduced |
| fig5b-passage-clustering | partially reproduced |
| fig5b-eccentricity | not reproduced |
| fig5b-betweenness (A) | partially reproduced |
| fig6a-interictal-above-chance | reproduced |
| fig6a-ictal-above-chance | reproduced |
| fig6a-patient-range | reproduced |
| fig6a-interictal-as-good-as-ictal | reproduced |
| figs4-no-demographic-effects (A) | reproduced |
| figs5-epochs-above (A) | reproduced |
| figs5-interictal-epochs-equal | reproduced |
| figs5-ictal-early-higher | not reproduced |
| fig6-separate-windows-better (A) | reproduced |
| fig6b-eccentricity-highest | not reproduced |
| fig6b-betweenness-lowest | reproduced |
| fig6b-measures-di-anm | not reproduced |
| fig6c-metrics-ictal | partially reproduced |
| fig6c-measures-ictal | not reproduced |

- **(A)** The outcome rests on a stated assumption.
- **(S)** The outcome changes with the random seed. For fig5a-betweenness, two of the five seeds reproduce it, one partially reproduces it and two do not.

The localisation results hold: median AUC is 0.685 interictal and 0.667 ictal, against about 0.50 for shuffled labels. Most of the failures are claims that name specific measures or metrics. A failure here may be a failure of this attempt, not of the paper.

## 2. Dataset, assumptions and questions

**Dataset problems**
- **Critical:** HUP111 ictal run-02 and run-04 are the same seizure. I left run-04 out.
- **Major:** LB1 and LB2 of HUP133 (ictal) and RA9 and RA10 of HUP144 (all recordings) carry the same signal.
- **Major:** HUP180 interictal run-02 marks 2 seizure onset contacts, while its other recordings mark 8. I used the 8.
- **Minor:**
  - HUP138 RF04 and HUP160 RL1 are constant but marked good.
  - HUP157's Engel class differs from the paper's Table S1.
  - HUP132 is listed but has no files.
  - The coordinate-system files name the wrong space and units.
  - HUP151's identifier has a trailing space.
  - HUP089 and HUP116 have coordinates for only some contacts.

**Assumptions**
- In strength is what a contact receives, as the Methods define it.
- Shortest-path lengths are 1/weight.
- AUC is computed from predicted classes, as in the paper's code.
- The sign of a measure in Figure 4B is read from the mean correlation over patients.

**Questions for the authors**
1. Were the DTF, DCOH, PDCOH and SGC matrices transposed before the node metrics? If not, those four measures point in the opposite direction.
2. Were weights or their inverses passed as path lengths? With untransposed matrices and weights as lengths, the interictal eccentricity panel matches for all 13 measures.
3. Which PySpi release and which Gaussian estimator were used?
4. How did first passage times become one value per contact?
5. How was the patient with 38 onset contacts handled?
6. Was the reported AUC from predicted classes or from class scores? With class scores, the region of resection affects ictal localisation (BF 390).
7. Was the median or the mean correlation used for the signs in Figure 4B?

I had no questions for a reader.

## 3. Points where the protocol was unclear or missing something

1. **Several open details at once.** It says to run every reading, but not whether to run all combinations. I varied one at a time, plus the combinations that matter for the match.
2. **Readings versus variants.** It does not say how a variant outside the named readings counts. I kept the main outcome and described disagreements in the notes, as for figs4.
3. **Seed-sensitive outcomes.** The claim's own seed decides, even when the seeds split evenly. I followed that and described the split.
4. **Rounding.** It says nothing about processor or linear-algebra settings. Changing one OpenBLAS setting altered some values, and in one seed the result for fig4b-within. I fixed the setting in the notebook and noted it in the README.
5. **Costly repeats.** The paper's 1,000 repeats were not practical, and there is no rule for reducing them. I used 10 repeats and 10 label shuffles, and stated it.
6. **Duplicated or faulty recordings.** It does not say whether to keep the paper's likely input or correct it. I corrected it and recorded the change as a difference from the paper.
7. **Runtime target.** It asks for under ten minutes. This took about 31, within its 60-minute limit.

## 4. Runtime and failures

- The final notebook run took 1,881 s with no errors. Apart from timings, its printed results and all 39 plots are identical to the first full run. I viewed every plot in that first run.
- I ran the entry twice because several conclusion texts quoted numbers from a development run. They now match the executed copy, and no outcome changed.
- I did not run PySpi's "kernel" estimator, which I estimated at about 13 hours.

## End of run

115 turns, 157 minutes, $12.48 at API prices, result: success.
