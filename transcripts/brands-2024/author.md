# brands-2024 · author · run 52598031218

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat docs/protocol.md; ls paper entries entries/* claims attempts docs docs/archives
```

**Agent calls Bash**

```bash
cat claims/brands-2024.yaml; cat docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (184.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7ff52f7d-94f5-404b-88c4-0e9a29050cbd/tool-results/b5iu53zgs.txt

Preview (first 2KB):
Tue Dec 29 19:56:45 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
[... 44 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
wc docs/protocol.md; grep -n '^#' docs/protocol.md; ls paper entries entries/* claims docs docs/archives; wc claims/brands-2024.yaml docs/archives/openneuro.md paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 420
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
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 420
}
```

```
420	  the notes. The outcome is the one under the claim's own seed: the criterion
421	  is applied as it is written. When the five do not all give that outcome,
422	  set `seed_sensitive: true` on the outcome (step 5).
423	- **Put loading and reusable measures in a helper module**, so later notebooks
424	  on the dataset can import it. Say in its docstring where a parameter comes
425	  from: the claim's criterion (which cites the paper or its code), the
426	  passage of the paper it was taken from (author, step 1.6), an assumption
427	  (say what and why), or a standard choice for a detail that cannot change a
428	  result (say so).
429	- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
430	  Aim for under ten minutes, and keep every notebook under sixty in your own
431	  run. The verifier's re-run and the pull request's checks allow eighty, as a
432	  download from the archive can be slower there; that margin is not for
433	  using. If the analysis
434	  runs many small model fits, limit linear-algebra threads to one.
435	- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
436	  with the agent itself. Read a large file as a stream (decompress and iterate
437	  over it, or read the slices needed), not whole into memory; hold one large
438	  file's contents at a time; and run in parallel only as many as fit. A run
439	  that exhausts the memory ends the whole job, with nothing saved: on
[... 381 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/brands-2024.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "docs/archives/openneuro.md"
}
```

```
1	# OpenNeuro
2	
3	- **Datasets.** An OpenNeuro dataset, named by its accession number:
4	  `https://openneuro.org/datasets/ds002778` is `OPENNEURO:ds002778`, in folders
5	  `openneuro-ds002778`. Every dataset is in BIDS, mostly human MRI, EEG, MEG
6	  and iEEG. The registry's list, `targets/openneuro.json`, is built from
7	  chosen accession numbers by `tools/build_openneuro_targets.py`, which reads
8	  each snapshot's metadata and file tree from OpenNeuro's GraphQL API and
9	  records its layout (how many files of each BIDS kind, with their sizes),
10	  the BIDS validator's errors, whether it has events files and derivatives,
11	  and its top-level files with their checksums; for now it holds three
12	  datasets with a paper in PubMed Central, one each of scalp EEG, iEEG and
13	  fMRI, to test the pipeline on OpenNeuro. A dataset names its paper in
14	  several places, none required: the paper DOI fields of OpenNeuro's metadata
15	  (`associatedPaperDOI`, and `openneuroPaperDOI`, which is often a whole
16	  citation), and `ReferencesAndLinks` and `HowToAcknowledge` in
17	  `dataset_description.json`, as DOIs, PubMed links, journal links or bare
18	  citations. The builder reads DOIs, PubMed ids and Nature links from all of
19	  them; otherwise give the paper's DOI to the builder (`<id>=<paper DOI>`).
20	- **Versions.** A snapshot, tagged `1.0.5` (older datasets also have
[... 56 more lines not kept]
```

```
1	# Claims for Brands et al. (2024), "Temporal dynamics of short-term neural adaptation across human
2	# visual cortex", PLOS Computational Biology, doi:10.1371/journal.pcbi.1012161, tested on
3	# OPENNEURO:ds004194.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
5	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
6	#
7	# Text read. The version of record, paper/10.1371-journal.pcbi.1012161.txt (PubMed Central
8	# PMC11166327, JATS flattened), with main text, Methods and all supplement legends. Of the supplement
9	# PDFs, S1, S2, S4, S5, S7 and S8 Figs and S1 to S4 Tables were opened; S3, S6, S9, S10 and S11 Figs
10	# were read from their legends only, and
11	# the three files after S4 Table (s016 to s018) are the published review correspondence. The authors' replies in
12	# it (cited as "review reply") are used only where they explain a method; no claim comes from them.
13	# Figures 3 to 9 were opened at the publisher. Equation 1 and the Data
14	# Availability statement were read in the JATS XML (Europe PMC). The text prints no value of any
15	# summary metric and no exact p-value. Values quoted below "from the figure" were read by eye and are
16	# context for the reader, not targets, except where a claim lists them under expected.
17	#
18	# Seen of the dataset: its title and its archive description (README, first part), which says that sub-p11 to
19	# sub-p14 saw the color images and that processed data and model fits of this paper are among its
20	# derivatives. No file listing, file or data was opened.
[... 720 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper entries/fouke-2025; ls questions | grep -i brands; wc docs/design.md README.md paper/* entries/fouke-2025/*; nproc; free -g|head -2
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md docs/design.md; cat entries/fouke-2025/{README.md,entry.yaml,requirements.in}; python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in n['cells'][:6]+n['cells'][-3:]:
  print('=====',c['cell_type'],c['metadata']); print(''.join(c['source'])[:2500])
E
```

```
<persisted-output>
Output too large (38.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7ff52f7d-94f5-404b-88c4-0e9a29050cbd/tool-results/bgxml2r86.txt

Preview (first 2KB):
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
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | cut -c1-700 | head -330; cat papers/datasets/brands-2024.yaml; ls papers papers/author-notes | grep -i -E 'brands|notes'; which python uv; sed -n 1,80p tools/entry.py; ls schemas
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
[... 406 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 75000 | tail -c 72000 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.1371-journal.pcbi.1012161.txt').read()
i=t.find('Materials and methods'); print(len(t),i, [m for m in range(0)])
import re
for m in re.finditer(r'^#+ .*',t,re.M): print(m.start(),m.group())
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.1371-journal.pcbi.1012161.txt').read()
print(t[34407:40500]); print(t[55260:57800]); print(t[86991:88500]); print(t[93165:95700])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; which pdftotext; for i in 012 013 014 015; do pdftotext -layout *s$i.pdf - ; done; cd ..; date -u
cat > $TMPDIR/ls.py <<'E'
import requests,json,os
q='{ snapshot(datasetId: "ds004194", tag: "3.0.0") { description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed directory id urls } } }'
r=requests.post('https://openneuro.org/crn/graphql',json={'query':q}).json()
json.dump(r,open(os.environ['TMPDIR']+'/files.json','w'))
s=r['data']['snapshot'];print(s['description']);f=s['files'];print(len(f))
from collections import Counter
print(Counter(tuple(x['filename'].split('/')[:3]) for x in f if x['filename'].startswith('deriv')))
E
python3 $TMPDIR/ls.py
```

```
Exit code 1
/bin/bash: line 1: pdftotext: command not found
/bin/bash: line 1: pdftotext: command not found
/bin/bash: line 1: pdftotext: command not found
/bin/bash: line 1: pdftotext: command not found
Tue Dec 29 19:57:03 UTC 2026
Traceback (most recent call last):
  File "/tmp/claude-1001/ls.py", line 1, in <module>
    import requests,json,os
ModuleNotFoundError: No module named 'requests'
```

**Agent**

I've read the protocol and claims. Next I'm building a scratch environment and listing the pinned snapshot.

**Agent calls Bash**

```bash
pwd; cd $TMPDIR && uv venv -q v --python 3.13 && uv pip install -q --python v/bin/python requests numpy scipy pandas h5py matplotlib fsspec aiohttp pypdf joblib threadpoolctl nbformat && v/bin/python ls.py; cd - ; cat > $TMPDIR/pdf.py <<'E'
import pypdf,glob
for i in ['012','013','014','015']:
    p=glob.glob(f'paper/*s{i}.pdf')[0]
    for pg in pypdf.PdfReader(p).pages: print(pg.extract_text(extraction_mode='layout'))
E
$TMPDIR/v/bin/python $TMPDIR/pdf.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/l2.py <<'E'
import json,os,re
from collections import Counter,defaultdict
f=json.load(open(os.environ['TMPDIR']+'/files.json'))['data']['snapshot']['files']
b=[x for x in f if 'Brandsetal' in x['filename'] and not x.get('directory')]
g=defaultdict(list)
for x in b:
    g[re.sub(r'\d+','#',x['filename'].split('Brandsetal2024TemporalAdaptationECoG/')[1])].append(x)
for k,v in sorted(g.items()): print(len(v),sum(int(y['size']) for y in v)//1000,'kB',k,'|',v[0]['filename'].split('/')[-1])
E
cd $TMPDIR; v/bin/python l2.py > l2.txt; wc l2.txt; cut -c1-230 l2.txt | head -230
```

```
393  2362 33938 l2.txt
1 2 kB README.md | README.md
1 0 kB data_figures/Fig#/LOTC_n_CI.npy | LOTC_n_CI.npy
1 0 kB data_figures/Fig#/LOTC_n_avg.npy | LOTC_n_avg.npy
1 0 kB data_figures/Fig#/LOTC_sigma_CI.npy | LOTC_sigma_CI.npy
1 0 kB data_figures/Fig#/LOTC_sigma_avg.npy | LOTC_sigma_avg.npy
1 0 kB data_figures/Fig#/LOTC_tau_CI.npy | LOTC_tau_CI.npy
1 0 kB data_figures/Fig#/LOTC_tau_a_CI.npy | LOTC_tau_a_CI.npy
1 0 kB data_figures/Fig#/LOTC_tau_a_avg.npy | LOTC_tau_a_avg.npy
1 0 kB data_figures/Fig#/LOTC_tau_avg.npy | LOTC_tau_avg.npy
1 0 kB data_figures/Fig#/V#-V#_n_CI.npy | V1-V3_n_CI.npy
1 0 kB data_figures/Fig#/V#-V#_n_avg.npy | V1-V3_n_avg.npy
1 0 kB data_figures/Fig#/V#-V#_sigma_CI.npy | V1-V3_sigma_CI.npy
1 0 kB data_figures/Fig#/V#-V#_sigma_avg.npy | V1-V3_sigma_avg.npy
1 0 kB data_figures/Fig#/V#-V#_tau_CI.npy | V1-V3_tau_CI.npy
1 0 kB data_figures/Fig#/V#-V#_tau_a_CI.npy | V1-V3_tau_a_CI.npy
1 0 kB data_figures/Fig#/V#-V#_tau_a_avg.npy | V1-V3_tau_a_avg.npy
1 0 kB data_figures/Fig#/V#-V#_tau_avg.npy | V1-V3_tau_avg.npy
1 0 kB data_figures/Fig#/VOTC_n_CI.npy | VOTC_n_CI.npy
1 0 kB data_figures/Fig#/VOTC_n_avg.npy | VOTC_n_avg.npy
[... 212 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > rd.py <<'E'
import json,os,io,sys,requests
F={x['filename']:x for x in json.load(open(os.environ['TMPDIR']+'/files.json'))['data']['snapshot']['files']}
def get(n):
    for k in range(4):
        r=requests.get(F[n]['urls'][0],timeout=300)
        if r.ok: return r.content
    r.raise_for_status()
if __name__=='__main__':
    for n in sys.argv[1:]: print('#####',n,F[n]['size']); print(get(n).decode()[:9000])
E
v/bin/python rd.py derivatives/Brandsetal2024TemporalAdaptationECoG/README.md README
v/bin/python - <<'E'
from rd import F
for n,x in F.items():
    if ('sub-p14' in n or n.count('/')==0) and 'freesurfer' not in n and 'Brands' not in n and ('sixcat' in n or 'sub-p14/' not in n or 'electrodes' in n or n.endswith('.mat')): print(x['size'],n)
E
```

```
##### derivatives/Brandsetal2024TemporalAdaptationECoG/README.md 2731
# Temporal dynamics of short-term adaptation across human visual cortex

This folder contains the values derived from data analysis and computational modelling. See below for more details.

------------
subfolder: **data_figures**

Contains the data used for plotting the metrcis:
* Fig. 3 (cross-validated $R^{2}$ values)
* Fig. 4 (time-to-peak and full-width-half-maximum)
* Fig. 6 (averge adaptation and long-term adaptation determined by the intercept)
* Fig. 7 (fitted parameter values)
* Fig. 8 (averge adaptation and long-term adaptation determined by the intercept)
* Supp. Fig. 1 (cross-validated $R^{2}$ values)
* Supp. Fig. 2 (time-to-peak and full-width-half-maximum)
* Supp. Fig. 4 (averge adaptation and long-term adaptation determined by the intercept)
* Supp. Fig. 5 (averge adaptation and long-term adaptation determined by the intercept)
* Supp. Fig. 7 (averge adaptation and long-term adaptation determined by the intercept)
* Supp. Fig. 8 (averge adaptation and long-term adaptation determined by the intercept)
[... 256 more lines not kept]
```

**Agent**

The authors' electrode lists, broadband and fits are all in the snapshot. Next I'll read the small files and the paper's code.

**Agent calls Bash**

```bash
cd $TMPDIR; git clone -q https://github.com/ABra1993/tAdaptation_ECoG code && (cd code && git checkout -q 09cd778fac545d406cba39ba408f0f00fbe39975; git log --oneline | head -3; ls -R . | grep -v pyc | head -80; wc -l *.py models/*.py)
cat > sm.py <<'E'
from rd import *
B='derivatives/Brandsetal2024TemporalAdaptationECoG/data_subjects/'
for n in F:
    if n.startswith(B) and 'epochs_b/' not in n:
        t=get(n).decode(); L=t.splitlines(); print('#####',n,len(L)); print('\n'.join(l[:420] for l in L[:4 if 'electrodes_' not in n else 90]))
E
v/bin/python sm.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python rd.py CHANGES dataset_description.json participants.tsv task-sixcatloctemporal_events.json; v/bin/python - <<'E'
from rd import *
for n in F:
    if 'sixcatloctemporal' in n and n.endswith('events.tsv') and n.startswith('sub-'): print(n)
print(get('sub-p14/ses-nyuecog01/ieeg/sub-p14_ses-nyuecog01_task-sixcatloctemporal_acq-clinical_run-01_events.tsv').decode()[:900])
p='derivatives/ECoGBroadband/sub-p14/ses-nyuecog01/ieeg/sub-p14_ses-nyuecog01_task-sixcatloctemporal_run-01_desc-broadband_'
for s in ['channels.tsv','ieeg.json','ieeg.vhdr']: print(get(p+s).decode()[:1500])
E
```

```
09cd778 Update README.md - update data access
eb98956 Update README.md - citation
0db4fc6 modify name script for creating scrambled stimuli
.:
README.md
READMEDATA.md
analysis_baselineCorrection.py
analysis_selectElectrodes.py
analysis_selectEpochs.py
data_m_to_txt.m
environment.yml
mkFigure
mkFigure2.py
mkFigure2_scrambled.m
mkFigure3.py
mkFigure4.py
mkFigure5_6.py
mkFigure7.py
mkFigure8.py
mkFigure9.py
[... 362 more lines not kept]
```

```
##### CHANGES 375
3.0.0 2025-04-01
  - added derivative dataset reported in Yuasa et al., (2023)
2.0.0 2024-05-03
  - added new data from four patients reported in Brands et al., (2024), and updated dataset description accordingly, plus added links to publication by Yuasa et al., (2023) 
1.0.1 2022-10-06
  - updated references and links to published paper
1.0.0 2022-07-06
  - first version

##### dataset_description.json 2351
{
    "Name": "Visual ECoG dataset",
    "BIDSVersion": "1.9.2",
    "DatasetType": "raw",
    "License": "CC0",
    "Authors": [
        "Iris Groen",
        "Kenichi Yuasa",
        "Amber Brands",
[... 248 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat analysis_selectEpochs.py analysis_baselineCorrection.py; sed -n 20,325p analysis_selectElectrodes.py; cat modelling_computeData.py
```

```
# import required packages
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


"""
Author: A. Brands

Description: excludes epochs based on maximal response

"""

# define root directory
file = open('setDir.txt')
dir = file.readline()

# threshold for epoch selection (n x standard deviation)
n_std = 2

[... 553 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat utils.py
```

```
import numpy as np
from scipy.signal import savgol_filter
import scipy.stats as st
import math
import numpy as np
import pandas as pd


def import_info(subject, dir):
    """ Returns experimental info of the subject.

    params
    -----------------------
    subject : string
        indicates subject
    dir : string
        indicates root directory

    returns
    -----------------------
[... 735 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat modelling_utils_paramInit.py modelling_utils_fitObjective.py modelling_modelFit.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat models/Models_DN.py; sed -n 1,302p models/Models_TTC17.py
```

```
def paramInit(model_type, scaling):
    """ Initiate parameters as well as defines the initial values and lower/upper bounds.

    params
    -----------------------
    model : string
        model that will be used for fitting (e.g. CbDN, Zhou, Groen or Brands)

    returns
    -----------------------
    params_names: string
        array containing the names of the free model parameters
    x0 : float
        array containing the initial values of the model parameters
    lb: float
        array containing the lower bound values of the model parameters
    ub : float
        array containing the upper bound values of the model parameters

    """
[... 710 more lines not kept]
```

```
import numpy as np
import math

class Models_DN:
    """ Simulation of several temporal models to predict a neuronal response given a stimulus
    time series as input.

    This class contains the following modeling components:
    lin : convolves input with an Impulse Response Function (IRF)
    rectf : full-wave rectification
    exp : exponentiation

    Options for divise normalization (i.e. computation for the value of the denominator):
    norm : normalization of the input with a semi-saturation constant
    delay: delayed normalization of the input with a semi-saturation constant

    params
    -----------------------
    stim : array dim(T)
        stimulus time course
[... 617 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat models/Models_TTC19.py; sed -n 60,333p mkSuppFigure1.py
```

```
import numpy as np
import math
import matplotlib.pyplot as plt
import pandas as pd

def generate_stimulus_timecourse(trial, cond, dir):
    """ Generates stimulus timecourse

    params
    -----------------------
    trial : string
        indicates type of trial (e.g. 'onepulse')
    cond : int
        ISI condition
    dir : str
        root directory

    returns
    -----------------------
    T_input : array dim(1, T)
[... 741 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; for f in variables/*; do echo "== $f"; head -c 400 $f; echo; done; sed -n 30,330p mkFigure4.py
```

```
== variables/cond_stim.txt
BODIES BUILDINGS FACES OBJECTS SCENES SCRAMBLED

== variables/cond_temp.txt
17 33 67 133 267 533

== variables/t.txt
-0.199219
-0.197266
-0.195312
-0.193359
-0.191406
-0.189453
-0.187500
-0.185547
-0.183594
-0.181641
-0.179688
-0.177734
-0.175781
[... 349 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 20,480p mkFigure5_6.py
```

```
Author: A. Brands

"""

############################################################################################## ADAPT CODE HERES
##############################################################################################################
##############################################################################################################
##############################################################################################################

# define root directory
file = open('setDir.txt')
dir = file.readline().strip('\n')
print(dir)

# specifiy the trial types
img_type = 'all'
img_type = 'preferred'
img_type = 'nonpreferred'

##############################################################################################################
[... 441 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 20,330p mkFigure7.py; grep -n "boots\|resample\|median\|mean(" mkFigure3.py | head -40
```

```
Author: A. Brands

"""

############################################################################################## ADAPT CODE HERE
##############################################################################################################
##############################################################################################################
##############################################################################################################

# define root directory
file = open('setDir.txt')
dir = file.readline().strip('\n')
print(dir)

##############################################################################################################
##############################################################################################################
##############################################################################################################
##############################################################################################################


[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 20,470p mkFigure8.py; sed -n 640,778p mkFigure8.py
```

```
Author: A. Brands

"""

############################################################################################## ADAPT CODE HERE
##############################################################################################################
##############################################################################################################
##############################################################################################################

# define root directory
file = open('setDir.txt')
dir = file.readline().strip('\n')
print(dir)

# import info responsive electrodes showing category-selectivity
threshold_d_prime = 0.5
threshold_d_prime = 0.75
threshold_d_prime = 1.0

##############################################################################################################
[... 571 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 20,287p mkFigure9.py; date -u
```

```
Author: A. Brands

"""

############################################################################################## ADAPT CODE HERE
##############################################################################################################
##############################################################################################################
##############################################################################################################

# define root directory
file = open('setDir.txt')
dir = file.readline().strip('\n')
print(dir)

# import info responsive electrodes showing category-selectivity
threshold_d_prime = 0.5
# threshold_d_prime = 0.75
# threshold_d_prime = 1.0

##############################################################################################################
[... 250 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > figs.py <<'E'
from rd import *
import numpy as np, pandas as pd, io
np.set_printoptions(precision=4,suppress=True,linewidth=180)
B='derivatives/Brandsetal2024TemporalAdaptationECoG/'
for n in sorted(F):
    if n.startswith(B+'data_figures') and n.endswith('.npy'):
        a=np.load(io.BytesIO(get(n))); print(n[len(B)+13:],a.shape,a.ravel())
from concurrent.futures import ThreadPoolExecutor
E
v/bin/python figs.py
cat > pars.py <<'E'
from rd import *
import numpy as np, pandas as pd, io
from concurrent.futures import ThreadPoolExecutor
pd.set_option('display.width',250,'display.max_rows',500,'display.max_columns',50)
B='derivatives/Brandsetal2024TemporalAdaptationECoG/model_fit/'
def g(n):
    d=pd.read_csv(io.BytesIO(get(n)),sep=' '); d['file']=n[len(B):]; return d
for m in ['visuallyResponsive','categorySelective']:
  for p in ['DN_S','DN_P','DN_none','TTC19_S','TTC17_S','TTC19_none','TTC17_none']:
    ns=[n for n in F if n.startswith(B+m) and n.endswith('/param_'+p+'.txt')]
    if not ns: continue
    with ThreadPoolExecutor(16) as ex: d=pd.concat(list(ex.map(g,ns)),ignore_index=True)
    d.to_pickle(f'par_{m}_{p}.pkl')
    print(m,p,len(d)); print(d.drop(columns='file').describe().T[['count','min','25%','50%','75%','max']].round(4))
E
v/bin/python pars.py
```

```
Fig3/r2_CI.npy (2, 3, 1, 2) [0.1755 0.4243 0.0006 0.2128 0.2208 0.3219 0.3679 0.483  0.2339 0.3768 0.3704 0.4145]
Fig3/r2_avg.npy (3, 1, 2) [0.3518 0.4622 0.0984 0.2551 0.2824 0.3818]
Fig4/fwhm_CI.npy (3, 6, 2) [0.0625 0.0742 0.0684 0.0742 0.0762 0.084  0.0996 0.1113 0.0859 0.0996 0.0918 0.1097 0.082  0.1055 0.084  0.1133 0.084  0.125  0.1094 0.1738 0.1797 0.2695 0.2871 0.3613 0.1211
 0.1348 0.1348 0.1504 0.168  0.1855 0.2148 0.2324 0.332  0.3496 0.2988 0.3711]
Fig4/fwhm_CI_model.npy (3, 6, 2) [0.0273 0.0332 0.0371 0.041  0.0664 0.0703 0.1074 0.123  0.1074 0.125  0.1074 0.125  0.0488 0.0898 0.0563 0.0879 0.0898 0.1133 0.1484 0.1777 0.2617 0.293  0.3105 0.5293 0.1016
 0.1504 0.1113 0.1484 0.1406 0.1562 0.1934 0.2051 0.3047 0.3184 0.5195 0.5391]
Fig4/fwhm_avg.npy (3, 6) [0.0684 0.0703 0.0801 0.1055 0.0898 0.0996 0.0898 0.0918 0.0918 0.127  0.2422 0.3242 0.127  0.1426 0.1777 0.2227 0.3398 0.3242]
Fig4/fwhm_avg_model.npy (3, 6) [0.0293 0.0391 0.0684 0.1172 0.1172 0.1172 0.0615 0.0664 0.0977 0.1641 0.2773 0.4902 0.125  0.1309 0.1484 0.1992 0.3105 0.5293]
Fig4/ttp_CI.npy (3, 2) [0.1016 0.1074 0.1211 0.1406 0.1582 0.1719]
Fig4/ttp_CI_model.npy (3, 2) [0.0898 0.0957 0.1094 0.1758 0.1836 0.2012]
Fig4/ttp_avg.npy (3,) [0.1055 0.1309 0.168 ]
Fig4/ttp_avg_model.npy (3,) [0.0918 0.125  0.1934]
Fig6/adaptation_CI.npy (3, 2) [0.6125 0.6522 0.4809 0.5537 0.4683 0.5026]
Fig6/adaptation_CI_model.npy (3, 2) [0.6303 0.6627 0.5721 0.6197 0.5519 0.574 ]
Fig6/adaptation_avg.npy (3,) [0.6319 0.5171 0.4858]
Fig6/adaptation_avg_model.npy (3,) [0.6465 0.5958 0.5628]
Fig6/intercept_CI.npy (3, 2) [0.9173 0.9726 0.7177 0.7888 0.719  0.7849]
Fig6/intercept_CI_model.npy (3, 2) [0.9411 0.9867 0.775  0.8693 0.7433 0.7921]
Fig6/intercept_avg.npy (3,) [0.9443 0.7532 0.75  ]
Fig6/intercept_avg_model.npy (3,) [0.9635 0.8228 0.7679]
[... 212 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > ep.py <<'E'
from rd import *
import numpy as np, pandas as pd, io, re, time
from concurrent.futures import ThreadPoolExecutor
t0=time.time()
B='derivatives/Brandsetal2024TemporalAdaptationECoG/data_subjects/'
sub='sub-p14'
eegs=sorted(n for n in F if n.startswith('derivatives/ECoGBroadband/'+sub) and 'sixcat' in n and n.endswith('_ieeg.eeg'))
tx=[B+sub+f'/epochs_b/epochs_b_channel{c}.txt' for c in (5,79)]+[B+sub+'/events.txt',B+sub+'/excluded_epochs.txt',B+sub+'/channels.txt',B+sub+'/electrodes.txt',B+sub+'/epochs_b/epochs_b_channel5_baselineCorrection.txt']
ev=[n.replace('_desc-broadband_ieeg.eeg','_desc-broadband_events.tsv') for n in eegs]
hd=[n.replace('.eeg','.vhdr') for n in eegs]
al=eegs+tx+ev+hd
with ThreadPoolExecutor(8) as ex: D=dict(zip(al,ex.map(get,al)))
print('dl',time.time()-t0,sum(map(len,D.values()))/1e6)
E=pd.read_csv(io.BytesIO(D[tx[2]])); print(E.groupby(['task_name','run_name'],sort=False).size())
print(E[E.task_name!='sixcatloctemporal'].trial_name.value_counts().head(20))
txt=[pd.read_csv(io.BytesIO(D[x]),header=None).to_numpy() for x in tx[:2]]; print(txt[0].shape)
j=0
for e,v,h in zip(eegs,ev,hd):
    nch=int(re.search(rb'NumberOfChannels=(\d+)',D[h]).group(1))
    names=re.findall(r'^Ch\d+=([^,]+),',D[h].decode(),re.M)
    X=np.frombuffer(D[e],'<f4').reshape(-1,nch)
    ed=pd.read_csv(io.BytesIO(D[v]),sep='\t'); 
    i1=int(ed.event_sample[0]); 
    k=[(E.stim_file.str.contains(e.split('task-')[1].split('_run')[0]))&(E.run_name.astype(int)==int(re.search('run-(\d+)',e).group(1)))][0]
    idx=np.flatnonzero(k)
    print(e[-60:],X.shape,names[4],names[78],'n',len(ed),len(idx),(ed.onset.values==E.onset.values[idx]).all())
    for off in (-103,-102,-101):
        o=[]
        for tr in (0,5,100):
            s=int(ed.event_sample[tr])+off
            o.append(np.abs(X[s:s+819,4]-txt[0][:,idx[tr]]).max()/np.abs(txt[0][:,idx[tr]]).max())
        print(off,o)
E
time v/bin/python ep.py
```

```
/tmp/claude-1001/ep.py:24: SyntaxWarning: invalid escape sequence '\d'
  k=[(E.stim_file.str.contains(e.split('task-')[1].split('_run')[0]))&(E.run_name.astype(int)==int(re.search('run-(\d+)',e).group(1)))][0]
dl 1.9491162300109863 275.304495
task_name          run_name
sixcatloctemporal  1           144
                   2           144
sixcatlocdiffisi   1           144
                   2           144
                   3           144
dtype: int64
trial_name
BODIES-SAMETWOPULSE-3       6
BODIES-SAMETWOPULSE-1       6
BUILDINGS-DIFFTWOPULSE-5    6
FACES-SAMETWOPULSE-1        6
FACES-SAMETWOPULSE-2        6
BUILDINGS-SAMETWOPULSE-3    6
SCENES-SAMETWOPULSE-6       6
BUILDINGS-DIFFTWOPULSE-4    6
BUILDINGS-DIFFTWOPULSE-6    6
[... 38 more lines not kept]
```

**Agent**

Rebuilding the epochs from the BIDS broadband files matches the authors' epoch files to rounding error. Now I'll write the helper module, starting with loading and selection.

**Agent calls Bash**

```bash
grep -n -o -i "[^.]*maximum response[^.]*\.\|[^.]*maximal response[^.]*\.\|[^.]*preferred image categor[^.]*S2[^.]*\." paper/*.txt | cut -c1-600
mkdir -p entries/brands-2024; cat > entries/brands-2024/ecog_adaptation.py <<'E'
"""Load OPENNEURO:ds004194 snapshot 3.0.0 and compute the measures of Brands et al. (2024).

Where each method comes from. "Methods" and "Results" are those of doi:10.1371/journal.pcbi.1012161,
"claims" is claims/brands-2024.yaml, whose header letters (B), (E), (V), (C), (P), (S), (T), (M), (R) are
used here, and "code" is github.com/ABra1993/tAdaptation_ECoG at commit
09cd778fac545d406cba39ba408f0f00fbe39975, the repository the paper links.

(B) The broadband is the authors' own output of their step, derivatives/ECoGBroadband.
(E) Epochs of 819 samples with the onset at index 102, second onsets as in `TWO` (code, timepoints_*.txt).
    Exclusion above mean + 2 SD of the trial maxima (Methods, Trial selection; code for "mean plus").
    Percent signal change per run against 100 to 0 ms before onset (Methods), 200 to 0 ms as a variant (code).
(V), (C), (P), (S), (T) See the functions.
(M), (R) are in dn_models.py.

Standard choices that cannot change a result: files are fetched in parallel; ties in argmax take the first.
"""
import io
import json
import re
import zlib
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
from scipy.signal import savgol_filter
from scipy.stats import norm

DATASET, TAG = "ds004194", "3.0.0"   # openneuro:ds004194/3.0.0, doi:10.18112/openneuro.ds004194.v3.0.0
SUBJECTS = ["sub-p11", "sub-p12", "sub-p13", "sub-p14"]
CATS = ["BODIES", "BUILDINGS", "FACES", "OBJECTS", "SCENES", "SCRAMBLED"]
AREAS = ["V1-V3", "VOTC", "LOTC"]
MS = np.array([17, 33, 67, 134, 267, 533])     # nominal durations and ISIs (Methods, Experimental procedure)
FS, NT, ON = 512, 819, 102
T = (np.arange(NT) - ON) / FS
ONE = [(102, 110), (102, 118), (102, 136), (102, 170), (102, 238), (102, 374)]      # code, timepoints_onepulse.txt
TWO = [(102, 170, 178, 246), (102, 170, 186, 255), (102, 170, 204, 272),
       (102, 170, 238, 306), (102, 170, 306, 374), (102, 170, 442, 511)]            # code, timepoints_twopulse.txt
WIN = 300                                      # AUC window, samples from onset (code, time_window.txt)
BRANDS = "derivatives/Brandsetal2024TemporalAdaptationECoG/"
V13 = {"V1", "V2", "V3", "V1v", "V1d", "V2v", "V2d", "V3v", "V3d"}
VOT = {"hV4", "VO1", "VO2"}
NOT_LOT = {"none", "SPL1", "FEF"}


def seed(claim):
    """The registry's seed of a claim (protocol, author, step 3)."""
    return zlib.crc32(f"brands-2024/{claim}".encode())


SEED_STEPS = [0, 1000, 2000, 3000, 4000]


# ---------------------------------------------------------------- archive
_files = {}


def files():
    """Every file of the snapshot: {name: {size, id, url}}."""
    if not _files:
        q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET, TAG))
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=300)
        r.raise_for_status()
        for f in r.json()["data"]["snapshot"]["files"]:
            if not f["directory"]:
                _files[f["filename"]] = dict(size=int(f["size"]), id=f["id"], url=f["urls"][0])
    return _files


READ = {}     # name -> id of every file read


def fetch(name):
    f = files()[name]
    for attempt in range(5):
        try:
            r = requests.get(f["url"], timeout=300)
            r.raise_for_status()
            READ[name] = f["id"]
            return r.content
        except requests.RequestException:
            if attempt == 4:
                raise


def fetch_all(names, workers=16):
    with ThreadPoolExecutor(workers) as ex:
        return dict(zip(names, ex.map(fetch, names)))


def table(raw, sep="\t", **kw):
    return pd.read_csv(io.BytesIO(raw), sep=sep, **kw)


# ---------------------------------------------------------------- recordings
def area_of(benson, wang):
    """Methods, Electrode localization: V1-V3, then VOTC, then LOTC, by either atlas."""
    labels = {benson, wang}
    if labels & V13:
        return "V1-V3"
    if labels & VOT:
        return "VOTC"
    if labels - NOT_LOT:
        return "LOTC"
    return "none"


def runs_of(sub):
    """Six-category runs in the order of the authors' events.txt: the repeated-image task, then the others."""
    out = [n for n in files() if n.startswith(f"derivatives/ECoGBroadband/{sub}/") and "task-sixcat" in n
           and n.endswith("_ieeg.eeg")]
    task = lambda n: re.search(r"task-(\w+?)_run-(\d+)", n).groups()
    return sorted(out, key=lambda n: (task(n)[0] != "sixcatloctemporal", task(n)))


class Subject:
    """Epochs of one patient. `x` holds the six-category trials (electrode, trial, sample), raw broadband."""

    def __init__(self, sub):
        self.sub = sub
        eeg = runs_of(sub)
        side = [n.replace("_ieeg.eeg", s) for n in eeg for s in ("_ieeg.vhdr", "_events.tsv", "_channels.tsv")]
        meta = fetch_all(side + [BRANDS + f"data_subjects/{sub}/electrodes.txt"])
        el = table(meta[BRANDS + f"data_subjects/{sub}/electrodes.txt"], sep=",", keep_default_na=False)
        self.names = el.name.tolist()
        self.benson, self.wang = el.benson14_varea.tolist(), el.wang15_mplbl.tolist()
        self.area = [area_of(b, w) for b, w in zip(self.benson, self.wang)]
        ev, blocks = [], []
        for n in eeg:                                   # one recording in memory at a time
            h = meta[n.replace(".eeg", ".vhdr")].decode()
            chans = re.findall(r"^Ch\d+=([^,]+),", h, re.M)
            assert "IEEE_FLOAT_32" in h and "MULTIPLEXED" in h and "SamplingInterval=1.953125e+03" in h
            cols = [chans.index(c) for c in self.names]
            raw = np.frombuffer(fetch(n), "<f4").reshape(-1, len(chans))
            e = table(meta[n.replace("_ieeg.eeg", "_events.tsv")])
            task, run = re.search(r"task-(\w+?)_run-(\d+)", n).groups()
            e["task"], e["run"] = task, f"{task}-{run}"
            start = e.event_sample.to_numpy() - 1 - ON          # event_sample counts from 1
            idx = start[:, None] + np.arange(NT)
            blocks.append(raw[idx][:, :, cols].transpose(2, 0, 1))
            ev.append(e)
        self.x = np.concatenate(blocks, axis=1)
        self.ev = pd.concat(ev, ignore_index=True)
        name = self.ev.trial_name.str
        self.ev["cat"] = name.split("-").str[0]
        self.ev["level"] = name.split("-").str[-1].astype(int) - 1
        self.ev["kind"] = np.where(self.ev.task != "sixcatloctemporal", "different",
                                   np.where(name.contains("ONEPULSE"), "one", "two"))
        peak = self.x.max(axis=2).astype(float)
        self.excluded = peak > (peak.mean(1) + 2 * peak.std(1))[:, None]

    def psc(self, base=51):
        """Percent signal change per run against the `base` samples before onset (51: 100 ms; 102: 200 ms)."""
        y = self.x.copy()
        y[self.excluded] = np.nan
        for r in self.ev.run.unique():
            k = np.flatnonzero(self.ev.run == r)
            b = np.nanmean(np.nanmean(y[:, k, ON - base:ON].astype(float), axis=2), axis=1)
            y[:, k] = (y[:, k] - b[:, None, None]) / np.abs(b)[:, None, None]
        return y


# ---------------------------------------------------------------- selection
def onset(mean, rule="methods"):
    """(V) Response onset of a mean time course, in samples after stimulus onset, or None.

    methods: z-scored over the epoch, the first of the 150 samples after onset that starts a run of at least
    60 samples above 0.85. code: Savitzky-Golay (101, 3), threshold norm.ppf(0.85), and only the first
    crossing is tried, within the 150 samples (utils.stimulus_onset)."""
    m = savgol_filter(mean, 101, 3) if rule == "code" else mean
    above = (m - m.mean()) / m.std() > (norm.ppf(0.85) if rule == "code" else 0.85)
    if rule == "code":
        w = above[ON:ON + 150]
        if not w.any():
            return None
        i = int(np.argmax(w))
        return i if w[i:i + 60].all() else None
    for i in range(150):
        if above[ON + i:ON + i + 60].all():
            return i
    return None


def zscore(y, how):
    """(V) y: duration trials of one electrode (trial, sample). a: over the samples of the mean response, the
    whole epoch; a2: the same from onset to the end of the longest stimulus; b: the code's, over trials."""
    if how == "b":
        return float(np.mean((np.nanmean(y, 0) / np.nanstd(y, 0, ddof=1))[ON:374]))
    m = np.nanmean(y, 0)
    m = m if how == "a" else m[ON:374]
    return float(m.mean() / m.std())


def dprime(y, cats, how, scrambled_in_other, ncat=6):
    """(C) Equation 1 for each category. y: duration trials (trial, sample). a: means and SDs over the samples of
    the mean time courses; b: over the time-averaged responses of single trials (code)."""
    d = []
    for c in CATS[:ncat]:
        other = (cats != c) if scrambled_in_other else (cats != c) & (cats != "SCRAMBLED")
        p, q = y[cats == c], y[other]
        ax = 0 if how == "a" else 1
        p, q = np.nanmean(p, ax), np.nanmean(q, ax)
        d.append((np.nanmean(p) - np.nanmean(q)) / (np.sqrt(np.nanvar(p) + np.nanvar(q)) / 2))
    return np.array(d)


def authors_lists():
    """The electrode lists the authors deposited."""
    names = {"visual": "electrodes_visuallyResponsive_manuallyAssigned.txt",
             0.5: "electrodes_categorySelective_0-5.txt", 0.75: "electrodes_categorySelective_0-75.txt",
             1.0: "electrodes_categorySelective_1-0.txt"}
    raw = fetch_all([BRANDS + "data_subjects/" + v for v in names.values()])
    return {k: table(raw[BRANDS + "data_subjects/" + v], sep=" ", index_col=0, keep_default_na=False)
            for k, v in names.items()}
E
cat > $TMPDIR/sel.py <<'E'
import sys,os,time; sys.path.insert(0,os.getcwd()+'/entries/brands-2024')
import numpy as np, warnings; warnings.simplefilter('ignore')
from ecog_adaptation import *
import pickle,resource
t0=time.time(); files(); print('list',time.time()-t0)
from concurrent.futures import ProcessPoolExecutor
A=authors_lists()
def one(sub):
    t=time.time(); s=Subject(sub); t1=time.time()-t
    ex=table(fetch(BRANDS+f'data_subjects/{sub}/excluded_epochs.txt'),sep=' ',index_col=0).to_numpy()
    y=s.psc(51); y2=s.psc(102)
    one=(s.ev.kind=='one').to_numpy(); cats=s.ev.cat[one].to_numpy(); rows=[]
    for i,n in enumerate(s.names):
        Y=y[i,one]; r=dict(sub=sub,i=i,el=n,area=s.area[i],b=s.benson[i],w=s.wang[i])
        m=np.nanmean(Y,0); r['on_m']=onset(m); r['on_c']=onset(m,'code')
        for b,yy in (('',y),('_200',y2)):
            for h in ('a','a2','b'): r['z_'+h+b]=zscore(yy[i,one],h)
            for h in 'ab':
                for sc in (0,1): r[f'd_{h}{sc}{b}']=dprime(yy[i,one],cats,h,sc)
        d=r['d_b1_200']; lc=CATS[int(np.argmin(d))]; ml=np.nanmean(y2[i,one][cats==lc],0); r['on_least']=onset(ml,'code')
        o=r['on_least']; q=y2[i,one][cats==lc]
        r['z_least']=np.nan if o is None else float(np.mean((np.nanmean(q,0)/np.nanstd(q,0,ddof=1))[ON+o:375]))
        rows.append(r)
    return sub,s.x.shape,s.ev.groupby(['kind']).size().to_dict(),s.excluded.mean()*100,s.excluded[:,(s.ev.kind!='different')].mean()*100,(ex!=s.excluded).sum() if ex.shape==s.excluded.shape else ex.shape,t1,time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,rows
with ProcessPoolExecutor(2) as ex: R=list(ex.map(one,SUBJECTS))
for r in R: print(r[:-1])
D=pd.DataFrame([q for r in R for q in r[-1]]); D.to_pickle(os.environ['TMPDIR']+'/sel.pkl'); print('mean excl',np.mean([r[3] for r in R]),time.time()-t0)
E
time $TMPDIR/v/bin/python $TMPDIR/sel.py
```

Result: not kept, because it reads the paper's text.

**Agent**

The trial exclusions match the authors' files exactly (mean 3.25%, range 1.81 to 3.80%, as the paper states). Next are the selection counts under each reading.

**Agent calls Bash**

```bash
cat > $TMPDIR/sel2.py <<'E'
import sys,os; sys.path.insert(0,os.getcwd()+'/entries/brands-2024')
from ecog_adaptation import *
D=pd.read_pickle(os.environ['TMPDIR']+'/sel.pkl'); A=authors_lists()
v=A['visual']; key=set(zip(v.subject,v.electrode)); k79=set(zip(v.subject[v.varea!='none'],v.electrode[v.varea!='none']))
D['k']=list(zip(D['sub'],D['el'])); lab=D.area!='none'
print('labelled',lab.groupby(D['sub']).sum().to_dict())
at=set(D.k[lab])&k79; print('authors atlas-labelled',len(at)); 
for on in ('on_m','on_c'):
  for z in ('z_a','z_a2','z_b','z_b_200'):
    s=D[on].notna()&(D[z]>.2); q=D[s&lab]
    print(on,z,'all',s.sum(),'lab',len(q),q.groupby('area').size().to_dict(),q.groupby('sub').size().to_dict(),'in list',len(set(q.k)&k79),'share%',(q.groupby('sub').size()/lab.groupby(D['sub']).sum()*100).round(0).tolist())
s=D.on_c.notna()&(D['z_b_200']>.2); print('extra',set(D.k[s])-key,'missing',key-set(D.k[s]))
v['a2']=[area_of(b,w) for b,w in zip(v.benson14_varea,v.wang15_mplbl)]; print(v[v.a2!=v.varea]); print(D[lab&(D.w.str.contains('PHC|IPS|SPL|FEF'))][['el','sub','b','w','area','on_m','z_b']])
print(set(D.b)|set(D.w))
for on in ('on_m','on_c'):
 for lb in (0,1):
  for h in 'ab':
   for sc in (0,1):
    for bs in ('','_200'):
     d=np.stack(D[f'd_{h}{sc}{bs}'])[:,:5].max(1); ok=D[on].notna()&(lab if lb else True)
     print(on,'lab' if lb else 'any',h,sc,bs,[int((ok&(d>t)).sum()) for t in (.5,.75,1)])
d=np.stack(D['d_b1_200']); 
for t in (.5,.75,1.):
  s=D.on_least.notna()&(D.z_least>.2)&lab&(d.max(1)>t); scr=d.argmax(1)==5
  L=A[t]; kk=set(zip(L.subject,L.electrode)); print('code rule',t,s.sum(),(s&~scr).sum(),len(kk),'miss',kk-set(D.k[s]),'extra',set(D.k[s])-kk, ((L.preferred_cat!='SCRAMBLED').sum()))
print(A[.5].merge(v,on=['subject','electrode'],how='left').varea_y.isna().sum())
E
time $TMPDIR/v/bin/python $TMPDIR/sel2.py
```

```
labelled {'sub-p11': 100, 'sub-p12': 9, 'sub-p13': 7, 'sub-p14': 31}
authors atlas-labelled 73
on_m z_a all 139 lab 97 {'LOTC': 68, 'V1-V3': 16, 'VOTC': 13} {'sub-p11': 61, 'sub-p12': 6, 'sub-p13': 7, 'sub-p14': 23} in list 73 share% [61.0, 67.0, 100.0, 74.0]
on_m z_a2 all 173 lab 111 {'LOTC': 81, 'V1-V3': 16, 'VOTC': 14} {'sub-p11': 70, 'sub-p12': 7, 'sub-p13': 7, 'sub-p14': 27} in list 73 share% [70.0, 78.0, 100.0, 87.0]
on_m z_b all 86 lab 74 {'LOTC': 47, 'V1-V3': 16, 'VOTC': 11} {'sub-p11': 38, 'sub-p12': 6, 'sub-p13': 7, 'sub-p14': 23} in list 72 share% [38.0, 67.0, 100.0, 74.0]
on_m z_b_200 all 85 lab 73 {'LOTC': 46, 'V1-V3': 16, 'VOTC': 11} {'sub-p11': 38, 'sub-p12': 5, 'sub-p13': 7, 'sub-p14': 23} in list 73 share% [38.0, 56.0, 100.0, 74.0]
on_c z_a all 162 lab 99 {'LOTC': 69, 'V1-V3': 17, 'VOTC': 13} {'sub-p11': 62, 'sub-p12': 7, 'sub-p13': 7, 'sub-p14': 23} in list 73 share% [62.0, 78.0, 100.0, 74.0]
on_c z_a2 all 217 lab 120 {'LOTC': 87, 'V1-V3': 17, 'VOTC': 16} {'sub-p11': 77, 'sub-p12': 8, 'sub-p13': 7, 'sub-p14': 28} in list 73 share% [77.0, 89.0, 100.0, 90.0]
on_c z_b all 86 lab 74 {'LOTC': 47, 'V1-V3': 16, 'VOTC': 11} {'sub-p11': 38, 'sub-p12': 6, 'sub-p13': 7, 'sub-p14': 23} in list 72 share% [38.0, 67.0, 100.0, 74.0]
on_c z_b_200 all 85 lab 73 {'LOTC': 46, 'V1-V3': 16, 'VOTC': 11} {'sub-p11': 38, 'sub-p12': 5, 'sub-p13': 7, 'sub-p14': 23} in list 73 share% [38.0, 56.0, 100.0, 74.0]
extra set() missing set()
    subject  electrode_idx electrode  ...          y          z    a2
41  sub-p12             16       G17  ... -78.857143  25.142857  none
44  sub-p12             55      PT04  ... -63.000000 -21.000000  none
50  sub-p13             68     LPT01  ... -59.000000 -21.000000  none
58  sub-p13            101     DPM02  ... -42.400000 -11.200000  none
59  sub-p13            102     DPM03  ... -45.000000 -10.000000  none
73  sub-p14             79    DLSL04  ... -16.666667   7.333333  none

[6 rows x 10 columns]
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/brands-2024/ecog_adaptation.py <<'E'


# ---------------------------------------------------------------- time courses per electrode
def reduce_electrode(y, ev, y_code=None):
    """Mean time courses of one electrode from its percent-signal-change trials (trial, sample).

    cond: the 72 time courses for the models (kind, category, level, sample). The rest is per set of trials,
    0 all, 1 preferred, 2 non-preferred category, for the three definitions of the preferred category (P):
    "peak", the largest maximum of the category's mean response over duration trials (Results, "eliciting the maximum
    response"), "mean", the largest time average of it, and "dprime", the largest d' (code). Scrambled
    is never preferred and counts among the non-preferred (code). one and two are the means per duration and
    per ISI; mix is the mean per ISI with the different-image pairs included (code, for the first response)."""
    kind, cat, lev = ev.kind.to_numpy(), ev.cat.to_numpy(), ev.level.to_numpy()
    mean = lambda k: np.nanmean(y[k], axis=0) if np.isfinite(y[k, 0]).any() else np.full(NT, np.nan)
    out = {"cond": np.array([[[mean((kind == k) & (cat == c) & (lev == j)) for j in range(6)] for c in CATS]
                             for k in ("one", "two")])}
    one = kind == "one"
    resp = np.array([mean(one & (cat == c)) for c in CATS[:5]])
    pref = {"peak": int(resp[:, ON:].max(1).argmax()), "mean": int(resp[:, ON:].mean(1).argmax()),
            "dprime": int(dprime(y[one], cat[one], "b", True, 5).argmax())}
    out["pref"] = pref
    sets = {("all", 0): np.ones(len(ev), bool)}
    for how, c in pref.items():
        sets[how, 1], sets[how, 2] = cat == CATS[c], cat != CATS[c]
    for key, m in sets.items():
        out[key] = {"one": np.array([mean(m & one & (lev == j)) for j in range(6)]),
                    "two": np.array([mean(m & (kind == "two") & (lev == j)) for j in range(6)]),
                    "mix": np.array([mean(m & (kind != "one") & (lev == j)) for j in range(6)])}
    return out


def first_response(one, two, how="a"):
    """(S) First response: the 134 ms duration trials and the repetition trials of each ISI up to the second
    onset. a: plain mean of the conditions available at each sample; b: the code's running average.
    one, two: (electrode, level, sample)."""
    f = one[:, 3].copy()
    if how == "b":
        for i in range(6):
            s = slice(ON, TWO[i][2])
            f[:, s] = np.nanmean([f[:, s], two[:, i, s]], axis=0)
        return f
    stack = np.concatenate([f[:, None], two], axis=1)
    for i in range(6):
        stack[:, i + 1, :ON] = np.nan
        stack[:, i + 1, TWO[i][2]:] = np.nan
    return np.nanmean(stack, axis=1)


# ---------------------------------------------------------------- (T) bootstrap and test
def weights(n, rng, reps=1000):
    """Resamples of n electrodes with replacement, as the share of each electrode in each resample."""
    k = rng.integers(0, n, (reps, n))
    w = np.zeros((reps, n))
    np.add.at(w, (np.arange(reps)[:, None], k), 1.0 / n)
    return w


def boot_mean(w, x):
    """Mean time course of each resample; an electrode without trials in a condition is left out of it (code)."""
    ok = np.isfinite(x[..., :1])
    shape = x.shape[1:]
    num = w @ np.where(ok, x, 0).reshape(len(x), -1)
    den = w @ np.broadcast_to(ok, x.shape).reshape(len(x), -1).astype(float)
    return (num / den).reshape((len(w),) + shape)


def ci(v, axis=0):
    """Median and 68% interval over resamples."""
    return np.nanpercentile(v, [50, 16, 84], axis=axis)


def sign_p(d):
    """Two-tailed sign test of the Methods: the smaller of the shares of differences below and above zero."""
    return float(min((d < 0).mean(), (d > 0).mean()))


ALPHA, ALPHA3 = 0.025, 0.008      # Methods, Bootstrapping procedure and statistical testing


# ---------------------------------------------------------------- (S) summary metrics on (resample, ..., sample)
def time_to_peak(x):
    """Seconds from onset to the maximum while the 533 ms stimulus is on (code)."""
    return x[..., ON:374].argmax(-1) / FS


def fwhm(x, rule="methods"):
    """Seconds from the first sample above half maximum to the first below it after the peak.

    methods: half of the maximum. code: half way between the minimum and maximum of the 300 samples after onset.
    The peak is searched in those 300 samples (code). A response that never falls below half is given the end
    of the epoch and counted by `open_width`."""
    w = x[..., ON:ON + WIN]
    pk = w.argmax(-1)
    half = w.max(-1) / 2 if rule == "methods" else (w.max(-1) + w.min(-1)) / 2
    above = x[..., ON:] > half[..., None]
    i = np.arange(above.shape[-1])
    rise = above.argmax(-1)
    fell = ~above & (i > pk[..., None])
    fall = np.where(fell.any(-1), fell.argmax(-1), above.shape[-1] - 1)
    return (fall - rise) / FS


def open_width(x):
    w = x[..., ON:ON + WIN]
    late = np.arange(NT - ON) > w.argmax(-1)[..., None]
    return float((~((x[..., ON:] <= w.max(-1)[..., None] / 2) & late).any(-1)).mean())


def recovery(first, two):
    """AUC of each second response over the AUC of the first. first (rep, sample), two (rep, ISI, sample)."""
    a1 = np.trapezoid(first[:, ON:ON + WIN], axis=-1)
    a2 = [np.trapezoid(two[:, i, TWO[i][2]:TWO[i][2] + WIN] - first[:, TWO[i][2]:TWO[i][2] + WIN], axis=-1)
          for i in range(6)]
    return np.stack(a2, -1) / a1[:, None]


def log_fit(r):
    """Equation 8, y = c + a log(x), x in seconds: returns c (long-term recovery) and a for each row."""
    x = np.log(np.array([17, 33, 67, 133, 267, 533]) / 1000)      # code, cond_temp.txt
    a, c = np.polyfit(x, r.T, 1)
    return c, a


class Boot:
    """Bootstrapped area time courses and their metrics. sets: {area: dict(one=, two=, first=)} by electrode."""

    def __init__(self, sets, sd, reps=1000, same=False):
        rng = np.random.default_rng(sd)
        self.m, w = {}, None
        for k, s in sets.items():
            n = len(next(iter(s.values())))
            w = w if (same and w is not None) else weights(n, rng, reps)
            m = {}
            if "one" in s:
                o = boot_mean(w, s["one"])
                m["one"] = o
                m["ttp"] = time_to_peak(o[:, 5])
                m["fwhm"], m["fwhm_code"] = fwhm(o), fwhm(o, "code")
            if "two" in s:
                f, t = boot_mean(w, s["first"]), boot_mean(w, s["two"])
                m["first"], m["two"] = f, t
                m["rec"] = recovery(f, t)
                m["avg"] = m["rec"].mean(1)
                m["long"], m["slope"] = log_fit(m["rec"])
            self.m[k] = m

    def med(self, q):
        return {k: np.median(m[q], axis=0) for k, m in self.m.items()}

    def p(self, q, a, b, j=None):
        x, y = self.m[a][q], self.m[b][q]
        return sign_p(x - y) if j is None else sign_p(x[:, j] - y[:, j])
E
cat > $TMPDIR/cache.py <<'E'
import sys,os,time; sys.path.insert(0,os.getcwd()+'/entries/brands-2024')
import warnings; warnings.simplefilter('ignore')
from ecog_adaptation import *
import pickle
from concurrent.futures import ProcessPoolExecutor
A=authors_lists(); need={(s,e) for d in A.values() for s,e in zip(d.subject,d.electrode)}
def one(sub):
    s=Subject(sub); o={}
    idx=[i for i,n in enumerate(s.names) if (sub,n) in need]
    for base in (51,102):
        y=s.psc(base)
        for i in idx: o[sub,s.names[i],base]=reduce_electrode(y[i],s.ev)
        del y
    return o
if __name__=='__main__':
    files()
    with ProcessPoolExecutor(2) as ex: O={k:v for r in ex.map(one,SUBJECTS) for k,v in r.items()}
    pickle.dump(O,open(os.environ['TMPDIR']+'/red.pkl','wb')); print(len(O))
E
time $TMPDIR/v/bin/python $TMPDIR/cache.py; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/neu.py <<'E'
import sys,os,time; sys.path.insert(0,os.getcwd()+'/entries/brands-2024')
import warnings; warnings.simplefilter('ignore')
from ecog_adaptation import *
import pickle
np.set_printoptions(precision=3,suppress=True,linewidth=200)
O=pickle.load(open(os.environ['TMPDIR']+'/red.pkl','rb')); A=authors_lists(); v=A['visual']
def sets(key,base=51,how='a',lab=False,mix=False,rows=None):
    S={}
    for a in AREAS:
        r=v[v.varea==a]
        if lab: r=r[[area_of(b,w)!='none' for b,w in zip(r.benson14_varea,r.wang15_mplbl)]]
        E=[O[s,e,base][key] for s,e in zip(r.subject,r.electrode)]
        one,two,mx=(np.array([q[k] for q in E]) for k in ('one','two','mix'))
        S[a]=dict(one=one,two=two,first=first_response(one,mx if mix else two,how))
    return S
def show(B,tag):
    print('==',tag)
    m=B.med('ttp');print(' ttp',[round(float(m[a]),4) for a in AREAS],'p',B.p('ttp','V1-V3','VOTC'),B.p('ttp','V1-V3','LOTC'),B.p('ttp','VOTC','LOTC'))
    for q in ('fwhm','fwhm_code'):
        m=B.med(q);print(' '+q,*[m[a] for a in AREAS]);print('   p',*[[B.p(q,a,b,j) for j in range(6)] for a,b in (('V1-V3','VOTC'),('V1-V3','LOTC'),('VOTC','LOTC'))])
    m=B.med('rec');print(' rec',*[m[a]*100 for a in AREAS])
    for q in('avg','long','slope'):
        m=B.med(q);print(' '+q,[round(float(m[a]),3) for a in AREAS],'p',B.p(q,'V1-V3','VOTC'),B.p(q,'V1-V3','LOTC'),B.p(q,'VOTC','LOTC'))
if __name__=='__main__':
    t=time.time()
    show(Boot(sets(('all',0),102,'b',mix=True),1),'code (stored figs)'); print(time.time()-t)
    show(Boot(sets(('all',0)),1),'main'); show(Boot(sets(('all',0),how='b'),1),'b')
    show(Boot(sets(('all',0),lab=True),1),'lab')
    for h in ('peak','mean','dprime'):
        for k in (1,2): show(Boot(sets((h,k)),1),(h,k))
    show(Boot(sets(('dprime',1),102,'b',mix=True),1),'code pref'); show(Boot(sets(('dprime',2),102,'b',mix=True),1),'code nonpref')
E
time $TMPDIR/v/bin/python $TMPDIR/neu.py
```

```
172

real	0m34.654s
user	0m11.060s
sys	0m5.592s
Tue Dec 29 20:03:32 UTC 2026
```

```
== code (stored figs)
 ttp [0.1055, 0.1309, 0.168] p 0.002 0.0 0.08
 fwhm [0.068 0.07  0.08  0.105 0.09  0.102] [0.086 0.09  0.092 0.123 0.238 0.322] [0.117 0.143 0.172 0.223 0.34  0.305]
   p [0.014, 0.001, 0.082, 0.117, 0.005, 0.009] [0.0, 0.0, 0.0, 0.0, 0.0, 0.0] [0.027, 0.023, 0.003, 0.0, 0.0, 0.375]
 fwhm_code [0.068 0.07  0.08  0.105 0.09  0.101] [0.09  0.092 0.092 0.125 0.242 0.324] [0.127 0.143 0.176 0.223 0.34  0.326]
   p [0.007, 0.0, 0.084, 0.111, 0.002, 0.009] [0.0, 0.0, 0.0, 0.0, 0.0, 0.0] [0.013, 0.037, 0.003, 0.006, 0.0, 0.426]
 rec [39.791 47.206 66.589 63.284 74.28  88.101] [39.428 35.867 51.281 47.344 65.581 71.689] [33.477 33.626 46.692 46.777 58.726 72.749]
 avg [0.632, 0.519, 0.486] p 0.001 0.0 0.234
 long [0.945, 0.76, 0.749] p 0.0 0.0 0.448
 slope [0.132, 0.102, 0.112] p 0.023 0.09 0.229
0.24756097793579102
== main
 ttp [0.1055, 0.1309, 0.168] p 0.001 0.0 0.08
 fwhm [0.068 0.07  0.08  0.105 0.09  0.102] [0.086 0.09  0.092 0.123 0.238 0.322] [0.119 0.143 0.173 0.223 0.34  0.305]
   p [0.016, 0.001, 0.084, 0.118, 0.005, 0.01] [0.0, 0.0, 0.0, 0.0, 0.0, 0.0] [0.024, 0.024, 0.003, 0.0, 0.0, 0.384]
 fwhm_code [0.068 0.07  0.08  0.105 0.09  0.102] [0.09  0.092 0.092 0.125 0.242 0.324] [0.127 0.143 0.176 0.223 0.34  0.326]
   p [0.008, 0.0, 0.086, 0.105, 0.002, 0.01] [0.0, 0.0, 0.0, 0.0, 0.0, 0.0] [0.014, 0.039, 0.003, 0.006, 0.0, 0.421]
 rec [36.281 43.997 63.276 60.325 71.815 84.826] [38.136 34.816 50.323 46.843 64.93  70.038] [32.215 32.492 45.579 45.694 57.827 72.18 ]
 avg [0.601, 0.51, 0.476] p 0.003 0.0 0.194
 long [0.916, 0.749, 0.744] p 0.0 0.0 0.496
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv pip install -q --python v/bin/python numba && cd - >/dev/null
cat > entries/brands-2024/dn_models.py <<'E'
"""The models of Brands et al. (2024) and their fits: (M) and (R) of claims/brands-2024.yaml.

DN: Methods, Equations 2 to 7, with the category factors on the stimulus. L+Q (TTC17) and A+S (TTC19): the paper's
code, models/Models_TTC17.py and Models_TTC19.py at commit 09cd778f. Start values and bounds:
modelling_utils_paramInit.py. scipy.optimize.least_squares, at most 500 evaluations (code).

Residual, two readings of the claims file:
  "vector"  the errors at all samples of all time courses, the usual least squares. The shift is continuous
            (linear interpolation between samples).
  "sum"     the code's: the summed squared error as one residual, and the shift truncated to whole samples, so its
            gradient is zero and it keeps its start value.
least_squares only uses the residual r and Jacobian J through r'r, J'r and J'J. For "vector" these are summed in
compiled code and handed over as an equivalent small system (`compress`), which gives the same steps as the
59,000-element residual (checked in the notebook) in a fraction of the time. Derivatives are analytic, and by
finite difference of the filters for the shift and the time constants.

A stimulus is a sum of boxes, so its convolution with a kernel is a difference of cumulative sums of the kernel.
"""
import math

import numpy as np
from numba import njit
from scipy.optimize import least_squares
from threadpoolctl import threadpool_limits

from ecog_adaptation import FS, NT, ON, ONE, TWO

BOX = np.zeros((12, 4), np.int64)              # 6 durations, then 6 ISIs: onset, offset, second onset, second offset
BOX[:6, :2] = ONE
BOX[6:] = TWO
MODELS = {
    "DN": dict(names=["shift", "scale", "tau1", "n", "sigma", "tau2"],
               x0=[30, 1, 0.01, 1.5, 0.15, 0.07], lb=[0, 0.01, 0.001, 0.1, 0, 0.01], ub=[70, 200, 1, 5, 1, 2]),
    "L+Q": dict(names=["shift", "scale", "weight"], x0=[30, 1, 0.5], lb=[0, 0.0001, 0], ub=[70, 200, 1]),
    "A+S": dict(names=["shift", "scale", "weight", "tau", "k_on", "k_off", "alpha", "lamb"],
                x0=[30, 2, 0.5, 4.93, 0.1, 0.1, 60000, 0.1], lb=[0, 0.01, 0, 0, 0.01, 0.01, 1, 0.001],
                ub=[50, 200, 1, 100, 10, 10, 100000, 100]),
}
SF0, SFL, SFU = 1.0, 0.01, 200.0               # category factors (modelling_utils_paramInit.py)
TINY = 1e-300


@njit(cache=True, fastmath=False)
def _box(kernel, shift, out):
    """Stimulus boxes convolved with a kernel and delayed by `shift` samples (linear interpolation)."""
    c = np.empty(NT + 1)
    c[0] = 0.0
    for i in range(NT):
        c[i + 1] = c[i] + kernel[i]
    k = int(shift)
    f = shift - k
    for j in range(12):
        for t in range(NT):
            v = 0.0
            for b in range(0, 4, 2):
                on, off = BOX[j, b], BOX[j, b + 1]
                if off == 0:
                    continue
                for part in range(2):
                    g = (1 - f) if part == 0 else f
                    if g == 0.0:
                        continue
                    a = t - on - k - part + 1
                    if a > 0:
                        e = t - off - k - part + 1
                        v += g * (c[a] - (c[e] if e > 0 else 0.0))
            out[j, t] = v


@njit(cache=True)
def _dn_filters(shift, tau1, tau2, L, P):
    h = np.empty(NT)
    s = 0.0
    for i in range(NT):
        x = i / FS / tau1
        h[i] = x * math.exp(-x)
        s += h[i]
    for i in range(NT):
        h[i] /= s
    _box(h, shift, L)
    d = math.exp(-1.0 / FS / tau2)
    s = 0.0
    q = 1.0
    for i in range(NT):
        s += q
        q *= d
    for j in range(12):                         # recursive form of the convolution with exp(-t/tau2)/sum
        y = 0.0
        for t in range(NT):
            y = y * d + L[j, t]
            P[j, t] = y / s


@njit(cache=True)
def _dn(p, use, data, grad, M, pred, num, den, want):
    """Sums of r'r, J'r, J'J of the DN model over the used conditions. p: 6 parameters and 6 factors."""
    shift, scale, tau1, n, sigma, tau2 = p[0], p[1], p[2], p[3], max(p[4], 1e-12), p[5]
    L, P = np.empty((12, NT)), np.empty((12, NT))
    _dn_filters(shift, tau1, tau2, L, P)
    nd = 3 if grad else 0
    dL, dP = np.empty((3, 12, NT)), np.empty((3, 12, NT))
    if grad:
        hs, h1, h2 = 1e-4, 1e-5 * tau1, 1e-5 * tau2
        if shift + hs > 70:
            hs = -hs
        a, b = np.empty((12, NT)), np.empty((12, NT))
        for q in range(3):
            h = hs if q == 0 else (h1 if q == 1 else h2)
            _dn_filters(shift + (h if q == 0 else 0), tau1 + (h if q == 1 else 0), tau2 + (h if q == 2 else 0), a, b)
            for j in range(12):
                for t in range(NT):
                    dL[q, j, t] = (a[j, t] - L[j, t]) / h / L[j, t] if L[j, t] > TINY else 0.0
                    dP[q, j, t] = (b[j, t] - P[j, t]) / h / P[j, t] if P[j, t] > TINY else 0.0
    sn = sigma ** n
    lsn = sn * math.log(sigma)
    sfn, lsf = np.empty(6), np.empty(6)
    for c in range(6):
        lsf[c] = math.log(p[6 + c])
        sfn[c] = math.exp(n * lsf[c])
    g = np.zeros(13)
    for j in range(12):
        for t in range(NT):
            has = L[j, t] > TINY
            ll = math.log(L[j, t]) if has else 0.0
            lp = math.log(P[j, t]) if P[j, t] > TINY else 0.0
            ln = math.exp(n * ll) if has else 0.0
            pn = math.exp(n * lp) if P[j, t] > TINY else 0.0
            for c in range(6):
                if not use[c, j]:
                    continue
                N, D0 = sfn[c] * ln, sfn[c] * pn
                D = sn + D0
                y = scale * N / D
                if want:
                    pred[c, j, t], num[c, j, t], den[c, j, t] = y, N, D
                r = y - data[c, j, t]
                M[12, 12] += r * r
                if grad and has:
                    s2 = D0 / D
                    g[1] = y / scale
                    g[3] = y * (ll + lsf[c]) - y * (lsn + D0 * (lp + lsf[c])) / D
                    g[4] = -y * n * sn / sigma / D
                    g[0] = y * n * (dL[0, j, t] - s2 * dP[0, j, t])
                    g[2] = y * n * (dL[1, j, t] - s2 * dP[1, j, t])
                    g[5] = -y * n * s2 * dP[2, j, t]
                    gc = y * n / p[6 + c] * (1 - s2)
                    for u in range(6):
                        gu = g[u]
                        for v in range(u, 6):
                            M[u, v] += gu * g[v]
                        M[u, 6 + c] += gu * gc
                        M[u, 12] += gu * r
                    M[6 + c, 6 + c] += gc * gc
                    M[6 + c, 12] += gc * r


@njit(cache=True)
def _gamma(tau, n, h):
    """Gamma function of Models_TTC17/19.gammaPDF, time in milliseconds."""
    f = 1.0
    for i in range(2, n):
        f *= i
    for i in range(NT):
        x = i / FS * 1000 / tau
        h[i] = x ** (n - 1) * math.exp(-x) / (tau * f)


@njit(cache=True)
def _ttc_filters(shift, tau, S, C):
    """Monophasic (S) and biphasic (C, gain 1.44, k 1.33) channel of both two-channel models."""
    a, b = np.empty(NT), np.empty(NT)
    _gamma(tau, 9, a)
    _gamma(1.33 * tau, 10, b)
    _box(a, shift, S)
    for i in range(NT):
        b[i] = 1.44 * (a[i] - b[i])
    _box(b, shift, C)


@njit(cache=True)
def _as(p, use, data, grad, M, pred, restart):
    """A+S model. p: 8 parameters and 6 factors. restart: sample at which the decay restarts per condition."""
    shift, scale, w, tau, kon, koff, alpha, lam = p[0], p[1], p[2], max(p[3], 1e-3), p[4], p[5], p[6], p[7]
    S, C = np.empty((12, NT)), np.empty((12, NT))
    _ttc_filters(shift, tau, S, C)
    dS, dC = np.zeros((2, 12, NT)), np.zeros((2, 12, NT))
    if grad:
        a, b = np.empty((12, NT)), np.empty((12, NT))
        for q in range(2):
            h = 1e-4 if q == 0 else 1e-6 * tau
            if q == 0 and shift + h > 50:
                h = -h
            _ttc_filters(shift + (h if q == 0 else 0), tau + (h if q == 1 else 0), a, b)
            dS[q] = (a - S) / h
            dC[q] = (b - C) / h
    g = np.zeros(8)
    llam = math.log(lam)
    lsf = np.log(p[8:14])
    first = ON + 1                                  # first sample with t > 0 (Models_TTC19.exponential_decay)
    for j in range(12):
        for t in range(NT):
            s0, c0 = S[j, t], C[j, t]
            age = 0.0 if t < first else float(t - first)
            if restart[j] > 0 and t >= restart[j]:
                age = float(t - restart[j])
            ad = math.exp(-age / alpha) if t >= first else 0.0
            mag = abs(c0)
            k = kon if c0 > 0 else koff
            lc = math.log(mag) - llam if mag > TINY else 0.0
            for c in range(6):
                if not use[c, j]:
                    continue
                sf = p[8 + c]
                sus = sf * s0 * ad
                u = math.exp(k * (lc + lsf[c])) if mag > TINY else 0.0
                e = math.exp(-u)
                tr = 1 - e
                y = scale * (w * tr + (1 - w) * sus)
                pred[c, j, t] = y
                r = y - data[c, j, t]
                M[14, 14] += r * r
                if grad:
                    eu = e * u
                    g[1] = y / scale
                    g[2] = scale * (tr - sus)
                    g[4] = scale * w * eu * (lc + lsf[c]) if c0 > 0 else 0.0
                    g[5] = scale * w * eu * (lc + lsf[c]) if c0 < 0 else 0.0
                    g[6] = scale * (1 - w) * sus * age / (alpha * alpha)
                    g[7] = -scale * w * eu * k / lam
                    for q in range(2):
                        v = scale * (1 - w) * sf * ad * dS[q, j, t]
                        if mag > TINY:
                            v += scale * w * eu * k * dC[q, j, t] / c0
                        g[0 if q == 0 else 3] = v
                    gc = scale * (w * eu * k + (1 - w) * sus) / sf
                    for a1 in range(8):
                        for b1 in range(a1, 8):
                            M[a1, b1] += g[a1] * g[b1]
                        M[a1, 8 + c] += g[a1] * gc
                        M[a1, 14] += g[a1] * r
                    M[8 + c, 8 + c] += gc * gc
                    M[8 + c, 14] += gc * r


@njit(cache=True)
def _lq(p, use, data, grad, M, pred, square):
    """L+Q model as the code has it: scale * sf * (w |mono| + (1 - w) biphasic); its time constant is 4.94 ms.
    square: the transient (biphasic) channel squared and the sustained one linear, the model's name (variant)."""
    shift, scale, w = p[0], p[1], p[2]
    S, C = np.empty((12, NT)), np.empty((12, NT))
    _ttc_filters(shift, 4.94, S, C)
    a, b = np.empty((12, NT)), np.empty((12, NT))
    h = 1e-4 if shift + 1e-4 <= 70 else -1e-4
    if grad:
        _ttc_filters(shift + h, 4.94, a, b)
    g = np.zeros(3)
    for j in range(12):
        for t in range(NT):
            for c in range(6):
                if not use[c, j]:
                    continue
                sf = p[3 + c]
                if square:
                    A, B = (sf * C[j, t]) ** 2, sf * S[j, t]
                    dA, dB = 2 * sf * sf * C[j, t] * (b[j, t] - C[j, t]) / h, sf * (a[j, t] - S[j, t]) / h
                    gc = scale * (w * 2 * A + (1 - w) * B) / sf
                else:
                    A, B = sf * S[j, t], sf * C[j, t]
                    dA, dB = sf * (a[j, t] - S[j, t]) / h, sf * (b[j, t] - C[j, t]) / h
                    gc = scale * (w * A + (1 - w) * B) / sf
                y = scale * (w * A + (1 - w) * B)
                pred[c, j, t] = y
                r = y - data[c, j, t]
                M[9, 9] += r * r
                if grad:
                    g[0] = scale * (w * dA + (1 - w) * dB)
                    g[1] = y / scale
                    g[2] = scale * (A - B)
                    for u in range(3):
                        for v in range(u, 3):
                            M[u, v] += g[u] * g[v]
                        M[u, 3 + c] += g[u] * gc
                        M[u, 9] += g[u] * r
                    M[3 + c, 3 + c] += gc * gc
                    M[3 + c, 9] += gc * r


# Where the A+S decay restarts. The code takes the ISI of the condition before (tempCond[cond-1]), so the first ISI
# gets the last one. "fixed" uses the condition's own ISI.
def _restart(fixed):
    isi = np.array([17, 33, 67, 133, 267, 533]) / 1000
    t = (np.arange(NT) - ON) / FS
    out = np.zeros(12, np.int64)
    for i in range(6):
        out[6 + i] = int(np.argmax(t > 0.133 + isi[i if fixed else i - 1]))
    return out


RESTART, RESTART_FIXED = _restart(False), _restart(True)


def evaluate(model, x, data=None, use=None, grad=False, parts=False, variant=False):
    """Augmented normal matrix (parameters then residual) and predictions (category, condition, sample)."""
    k = len(MODELS[model]["names"])
    x = np.asarray(x, float)
    p = np.concatenate([x, np.ones(6)]) if len(x) == k else x
    data = np.zeros((6, 12, NT)) if data is None else data
    use = np.ones((6, 12), bool) if use is None else use
    M = np.zeros((k + 7, k + 7))
    pred = np.zeros((6, 12, NT))
    if model == "DN":
        num, den = (np.zeros((6, 12, NT)), np.zeros((6, 12, NT))) if parts else (np.zeros((1, 1, 1)),) * 2
        _dn(p, use, data, grad, M, pred if (parts or not grad) else num, num, den, parts or not grad)
        if parts:
            return M, pred, num, den
    elif model == "A+S":
        _as(p, use, data, grad, M, pred, RESTART_FIXED if variant else RESTART)
    else:
        _lq(p, use, data, grad, M, pred, variant)
    return M, pred


def compress(M):
    """A small residual and Jacobian with the same r'r, J'r and J'J."""
    M = np.triu(M) + np.triu(M, 1).T
    w, v = np.linalg.eigh(M)
    a = np.sqrt(np.clip(w, 0, None))[:, None] * v.T
    return a[:, -1], a[:, :-1]


def fit(model, data, use=None, scaling=True, residual="vector", variant=False):
    """Fit one electrode. data: (category, condition, sample). Returns the parameters and evaluations used."""
    spec = MODELS[model]
    k = len(spec["names"])
    use = np.ones((6, 12), bool) if use is None else use
    six = 6 if scaling else 0
    x0 = np.array(spec["x0"] + [SF0] * six, float)
    lb, ub = np.array(spec["lb"] + [SFL] * six, float), np.array(spec["ub"] + [SFU] * six, float)
    keep = np.r_[np.arange(k + six), k + 6]
    memo = {}

    def at(x):
        if memo.get("x") is None or not np.array_equal(memo["x"], x):
            y = np.r_[int(x[0]), x[1:]] if residual == "sum" else x
            M = evaluate(model, y, data, use, True, variant=variant)[0][np.ix_(keep, keep)]
            if residual == "sum":
                g = 2 * M[:-1, -1]
                g[0] = 0
                memo["r"] = np.array([M[-1, -1]]), g[None]
            else:
                memo["r"] = compress(M)
            memo["x"] = x.copy()
        return memo["r"]

    with threadpool_limits(1):
        res = least_squares(lambda x: at(x)[0], x0, jac=lambda x: at(x)[1], bounds=(lb, ub), max_nfev=500)
    x = res.x.copy()
    if residual == "sum":
        x[0] = int(x[0])
    return x, res.nfev


def r2(data, pred):
    """1 - SSres/SStot of each time course (code, r_squared)."""
    res = ((data - pred) ** 2).sum(-1)
    return 1 - res / ((data - data.mean(-1, keepdims=True)) ** 2).sum(-1)


def folds(rng):
    """(R) 12 folds, each with one condition of every category, drawn at random: (fold, category) -> condition."""
    return np.array([rng.permutation(12) for _ in range(6)]).T


def cross_validate(model, data, fold, scaling=True, residual="vector", variant=False):
    """Mean R2 over the held-out time courses."""
    out = []
    for f in fold:
        use = np.ones((6, 12), bool)
        use[np.arange(6), f] = False
        x, _ = fit(model, data, use, scaling, residual, variant)
        pred = evaluate(model, x, variant=variant)[1]
        k = np.arange(6)
        out.append(r2(data[k, f], pred[k, f]))
    return float(np.mean(out))
E
cat > $TMPDIR/mt.py <<'E'
import sys,os,time; sys.path.insert(0,os.getcwd()+'/entries/brands-2024'); sys.path.insert(0,os.environ['TMPDIR'])
import warnings; warnings.simplefilter('ignore')
from ecog_adaptation import *
from dn_models import *
import pickle
np.set_printoptions(precision=4,suppress=True,linewidth=200)
O=pickle.load(open(os.environ['TMPDIR']+'/red.pkl','rb')); D={k:v['cond'].transpose(1,0,2,3).reshape(6,12,NT) for k,v in O.items()}
d=D['sub-p14','LO01',51]
rng=np.random.default_rng(0)
# gradient check
for m in MODELS:
    x=np.array(MODELS[m]['x0']+[1.3,.8,1,2,1.1,.6],float); x[0]=30.4
    if m=='A+S': x[4:8]=[.6,.8,2000,1.5]
    M=evaluate(m,x,d,grad=True)[0]; 
    P0=evaluate(m,x)[1]; J=[]
    for i in range(len(x)):
        h=1e-6*max(abs(x[i]),1e-2); y=x.copy(); y[i]+=h; z=x.copy(); z[i]-=h
        J.append(((evaluate(m,y)[1]-evaluate(m,z)[1])/2/h).ravel())
    J=np.array(J+[(P0-d).ravel()]); G=J@J.T; Mf=np.triu(M)+np.triu(M,1).T
    dd=np.sqrt(np.diag(G)); print(m,'max rel err JtJ',np.abs((Mf-G)/np.outer(dd,dd)).max())
# authors' data and stored fits
B=BRANDS+'model_fit/visuallyResponsive/'
for e in ['sub-p14_LO01','sub-p11_GB051','sub-p12_PT03']:
    a=table(fetch(B+e+'/data.txt'),sep=' ').iloc[:,3:].to_numpy().reshape(2,6,6,NT).transpose(1,0,2,3).reshape(6,12,NT)
    s,n=e.split('_'); print(e,'data diff vs 200ms',np.nanmax(np.abs(a-D[s,n,102])),np.nanstd(a))
    for m,f in (('DN','DN_S'),('A+S','TTC19_S'),('L+Q','TTC17_S')):
        q=table(fetch(B+e+f'/param_{f}.txt'),sep=' ').iloc[0,4:].to_numpy(float)
        for dat,l in ((a,'theirs'),):
            for rs in ('sum','vector'):
                fit(m,dat,residual=rs,use=None) if e=='sub-p14_LO01' and rs=='sum' else 0
                t=time.time(); x,nf=fit(m,dat,residual=rs); t=time.time()-t
                print(m,rs,'%.2fs'%t,nf,'sse %.3f'%evaluate(m,x,dat)[0][-1,-1],x)
        print(m,'stored sse %.3f'%evaluate(m,q,dat)[0][-1,-1],q)
E
time $TMPDIR/v/bin/python $TMPDIR/mt.py
```

```
Exit code 139
/bin/bash: line 423:    23 Segmentation fault         (core dumped) $TMPDIR/v/bin/python $TMPDIR/mt.py

real	0m8.626s
user	0m5.797s
sys	0m0.639s
```

**Agent**

The segfault comes from writing the numerator and denominator into placeholder arrays. I'll fix the flag.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/brands-2024/dn_models.py'; s=open(p).read()
s=s.replace("""                if want:
                    pred[c, j, t], num[c, j, t], den[c, j, t] = y, N, D
""","""                pred[c, j, t] = y
                if parts:
                    num[c, j, t], den[c, j, t] = N, D
""").replace("def _dn(p, use, data, grad, M, pred, num, den, want):","def _dn(p, use, data, grad, M, pred, num, den, parts):")
s=s.replace("_dn(p, use, data, grad, M, pred if (parts or not grad) else num, num, den, parts or not grad)","_dn(p, use, data, grad, M, pred, num, den, parts)")
open(p,'w').write(s)
E
time $TMPDIR/v/bin/python $TMPDIR/mt.py
```

```
DN max rel err JtJ 1.5867567412955453e-05
L+Q max rel err JtJ 1.4722739321905579e-10
A+S max rel err JtJ 6.993524942499321e-07
sub-p14_LO01 data diff vs 200ms 7.902070972114366 3.8373376288786947
DN sum 0.66s 500 sse 264527.594 [30.      4.5484  0.0119  0.8044  0.3147  0.1507  0.9397  7.0612  6.152   3.5114  8.4367 16.7686]
DN vector 0.04s 24 sse 226052.397 [19.6649  4.0477  0.0238  1.0843  0.1985  0.1364  0.4304  2.5797  2.2008  1.5022  3.0386  4.4141]
DN stored sse 264733.922 [30.      4.5588  0.0119  0.807   0.3165  0.1497  0.9555  6.9235  6.1522  3.4896  8.1847 16.7467]
A+S sum 0.41s 138 sse 310301.229 [   30.        23.233      0.9379     2.2462     0.1562     1.4977 59999.9955     4.6913     0.8536     4.5066     5.1505     2.7588     5.1289     7.6908]
A+S vector 0.50s 147 sse 228394.165 [  4.2158 200.       0.9937   7.1237   0.9061   1.4113 172.579   99.9941   5.1943  13.0658  13.0661  10.1992  14.7418  18.4125]
A+S stored sse 433790.242 [   30.        16.6164     0.8639     4.5842     0.0797     1.3831 59999.9994     6.143      1.0663     1.9505     2.7299     1.5237     3.1213     4.018 ]
L+Q sum 0.14s 160 sse 612054.140 [30.      9.5267  0.4157  1.2636  2.8195  3.0803  2.2796  3.0144  3.9198]
L+Q vector 0.02s 15 sse 405647.446 [10.0245  7.3817  0.6478  1.4252  3.4105  3.661   2.6335  3.8466  4.7684]
L+Q stored sse 612054.225 [30.      9.5137  0.4157  1.2674  2.8237  3.0845  2.2828  3.0189  3.9255]
sub-p11_GB051 data diff vs 200ms 0.6224974925268588 0.47716152561360936
DN sum 0.80s 500 sse 4955.129 [30.      0.3793  0.1059  1.4615  0.4362  0.2862  5.1023  3.6791  1.7417  5.74    1.0215  2.9699]
DN vector 0.07s 38 sse 4632.485 [52.55    0.2845  0.0575  0.9012  0.3779  1.4861 10.755   6.2858  2.1732 13.1363  1.0371  4.783 ]
DN stored sse 4955.523 [30.      0.3809  0.1059  1.4614  0.4372  0.2853  5.0911  3.6716  1.739   5.728   1.0197  2.9639]
A+S sum 0.70s 197 sse 5424.950 [   30.         1.8413     0.6843    11.3661     0.5631     0.6604 59999.9858     3.16
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import re
p='entries/brands-2024/dn_models.py'; s=open(p).read()
# gradient-only mode: grad 1 = J'r only, 2 = also J'J
for a,b in [("""                        for v in range(u, 6):
                            M[u, v] += gu * g[v]
                        M[u, 6 + c] += gu * gc
""","""                        if grad == 2:
                            for v in range(u, 6):
                                M[u, v] += gu * g[v]
                            M[u, 6 + c] += gu * gc
"""),("""                        for b1 in range(a1, 8):
                            M[a1, b1] += g[a1] * g[b1]
                        M[a1, 8 + c] += g[a1] * gc
""","""                        if grad == 2:
                            for b1 in range(a1, 8):
                                M[a1, b1] += g[a1] * g[b1]
                            M[a1, 8 + c] += g[a1] * gc
"""),("evaluate(model, y, data, use, True, variant=variant)","evaluate(model, y, data, use, 1 if residual == \"sum\" else 2, variant=variant)"),
("use=None, grad=False, parts=False","use=None, grad=0, parts=False"),
('    """Augmented normal matrix (parameters then residual) and predictions (category, condition, sample)."""','''    """Augmented normal matrix (parameters then residual) and predictions (category, condition, sample).
    grad: 0 only r'r, 1 also J'r, 2 also J'J."""''')]:
    assert a in s,a; s=s.replace(a,b)
open(p,'w').write(s)
E
sed -i 's/d,grad=True/d,grad=2/' $TMPDIR/mt.py
cat > $TMPDIR/chk.py <<'E'
import sys,os,types; T=os.environ['TMPDIR']; sys.path.insert(0,os.getcwd()+'/entries/brands-2024')
import numpy as np
from ecog_adaptation import *; from dn_models import *
src=open(T+'/code/models/Models_TTC19.py').read().split('# set directory')[0].replace('import matplotlib.pyplot as plt','')
ns={}; exec(src,ns); n2={}; exec(open(T+'/code/models/Models_DN.py').read(),n2); n3={}; exec(open(T+'/code/models/Models_TTC17.py').read(),n3)
R=T+'/code/'; tt=np.loadtxt(R+'variables/t.txt')
for name,x in {'DN':[30,1.3,.04,1.2,.3,.2,1.3,.8,1,2,1.1,.6],'L+Q':[30,2,.4,1.3,.8,1,2,1.1,.6],'A+S':[30,2,.6,6,.5,.9,300,1.5,1.3,.8,1,2,1.1,.6]}.items():
    pred=evaluate(name,x)[1]; e=0
    for c in range(6):
        for j in range(12):
            tr='onepulse' if j<6 else 'twopulse_repeat'; st=np.zeros(NT)
            for a,b in BOX[j].reshape(2,2): st[a:b]=1
            C={'DN':n2.get('Models_DN'),'L+Q':n3.get('Models_TTC17'),'A+S':ns.get('Models_TTC19')}[name]
            m=C(st,512,*x); q=m.response_shift(m.scaling_stimulus(st,tr,j%6,CATS[c],R))
            if name=='DN': l=m.lin(q); y=m.norm_delay(m.exp(m.rectf(l)),l)[0]
            elif name=='L+Q': y=m.weighted_sum(m.sustained(q),m.transient(q))
            else: y=m.weighted_sum(m.sustained(q,tr,j%6,R,tt),m.transient(q))
            e=max(e,np.abs(y-pred[c,j]).max()/np.abs(y).max())
    print(name,'max rel diff from the authors class',e)
E
cat > $TMPDIR/ff.py <<'E'
import sys,os,time; T=os.environ['TMPDIR']; sys.path.insert(0,os.getcwd()+'/entries/brands-2024')
import warnings; warnings.simplefilter('ignore')
from ecog_adaptation import *; from dn_models import *
import pickle
from concurrent.futures import ProcessPoolExecutor
O=pickle.load(open(T+'/red.pkl','rb'))
def job(a):
    (s,e),m,rs=a; d=O[s,e,51]['cond'].transpose(1,0,2,3).reshape(6,12,NT)
    t=time.time()
    if not np.isfinite(d).all(): return a,None,0,0,0
    x,n=fit(m,d,residual=rs); return a,x,n,time.time()-t,evaluate(m,x,d)[0][-1,-1]/((d-d.mean(-1,keepdims=True))**2).sum()
if __name__=='__main__':
    el=sorted({k[:2] for k in O}); jobs=[(e,m,r) for r in ('vector','sum') for m in ('A+S','DN') for e in el]
    t=time.time()
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(job,jobs,chunksize=4))
    pickle.dump({r[0]:r[1:] for r in R},open(T+'/fits.pkl','wb')); print('wall',time.time()-t)
    for m in ('DN','A+S'):
        for rs in ('vector','sum'):
            q=[r for r in R if r[0][1:]==(m,rs)]; print(m,rs,'None',sum(r[1] is None for r in q),'time',np.sum([r[3] for r in q]),'nfev med/max',np.median([r[2] for r in q]),max(r[2] for r in q),'unexplained med',np.median([r[4] for r in q if r[1] is not None]))
E
P=$TMPDIR/v/bin/python; $P $TMPDIR/chk.py && $P $TMPDIR/mt.py | grep -v stored | head -14 && time $P $TMPDIR/ff.py; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/chk.py", line 4, in <module>
    src=open(T+'/code/models/Models_TTC19.py').read().split('# set directory')[0].replace('import matplotlib.pyplot as plt','')
             ~^~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
numpy._core._exceptions._UFuncNoLoopError: ufunc 'add' did not contain a loop with signature matching types (dtype('float64'), dtype('<U28')) -> None
Tue Dec 29 20:05:45 UTC 2026
```

**Agent**

T was shadowed by the time axis; I'm renaming it.

**Agent calls Bash**

```bash
cd $TMPDIR; for f in chk ff; do sed -i "s/\bT=os.environ/TD=os.environ/; s/open(T+/open(TD+/g; s/R=T+/R=TD+/" $f.py; done; cd - >/dev/null
P=$TMPDIR/v/bin/python; $P $TMPDIR/chk.py; $P $TMPDIR/mt.py | grep -v stored | head -12 ; time $P $TMPDIR/ff.py; date -u
```

```
DN max rel diff from the authors class 1.3295284482974161e-15
L+Q max rel diff from the authors class 7.646393067998543e-16
A+S max rel diff from the authors class 5.31013538497267e-11
DN max rel err JtJ 1.5867567412955453e-05
L+Q max rel err JtJ 1.4722739321905579e-10
A+S max rel err JtJ 6.993524942499321e-07
sub-p14_LO01 data diff vs 200ms 7.902070972114366 3.8373376288786947
DN sum 0.51s 500 sse 264527.594 [30.      4.5484  0.0119  0.8044  0.3147  0.1507  0.9397  7.0612  6.152   3.5114  8.4367 16.7686]
DN vector 0.04s 24 sse 226052.397 [19.6649  4.0477  0.0238  1.0843  0.1985  0.1364  0.4304  2.5797  2.2008  1.5022  3.0386  4.4141]
A+S sum 0.23s 138 sse 310301.229 [   30.        23.233      0.9379     2.2462     0.1562     1.4977 59999.9955     4.6913     0.8536     4.5066     5.1505     2.7588     5.1289     7.6908]
A+S vector 0.50s 147 sse 228394.165 [  4.2158 200.       0.9937   7.1237   0.9061   1.4113 172.579   99.9941   5.1943  13.0658  13.0661  10.1992  14.7418  18.4125]
L+Q sum 0.13s 160 sse 612054.140 [30.      9.5267  0.4157  1.2636  2.8195  3.0803  2.2796  3.0144  3.9198]
L+Q vector 0.02s 15 sse 405647.446 [10.0245  7.3817  0.6478  1.4252  3.4105  3.661   2.6335  3.8466  4.7684]
sub-p11_GB051 data diff vs 200ms 0.6224974925268588 0.47716152561360936
DN sum 0.59s 500 sse 4955.129 [30.      0.3793  0.1059  1.4615  0.4362  0.2862  5.1023  3.6791  1.7417  5.74    1.0215  2.9699]
wall 53.46328520774841
DN vector None 0 time 8.202407121658325 nfev med/max 29.5 350 unexplained med 0.40077267181661747
DN sum None 0 time 77.32306933403015 nfev med/max 500.0 500 unexplained med 0.42833947223370583
A+S vector None 0 time 48.91266107559204 nfev med/max 70.5 500 unexplained med 0.4318069853290103
A+S sum None 0 time 76.49161744117737 nfev med/max 268.5 500 unexplained med 0.4666873314892919
[... 5 more lines not kept]
```

**Agent**

All three models match the authors' classes to numerical precision. Next, a quick look at the model-based claims under both residual readings and under the authors' stored fits.

**Agent calls Bash**

```bash
cat >> entries/brands-2024/dn_models.py <<'E'


# ---------------------------------------------------------------- predictions as electrode time courses
def predicted(model, params, cats=None, variant=False):
    """Predictions averaged over categories, as in the code: all six, or for each electrode the list in `cats`.
    Returns one (electrode, duration, sample), two (electrode, ISI, sample) and first, the prediction for one
    134 ms stimulus."""
    out = []
    for i, x in enumerate(params):
        p = evaluate(model, x, variant=variant)[1]
        out.append(p[np.arange(6) if cats is None else cats[i]].mean(0))
    out = np.array(out)
    return dict(one=out[:, :6], two=out[:, 6:], first=out[:, 3].copy())


def drive_and_pool(params, cond, cats=None):
    """Input drive, normalization pool without sigma^n (electrode, sample) and sigma^n of the DN fits, for one of
    the 12 conditions, averaged over categories (mkFigure7.py, mkFigure9.py)."""
    N, D, S = [], [], []
    for i, x in enumerate(params):
        _, _, num, den = evaluate("DN", x, parts=True)
        c = np.arange(6) if cats is None else cats[i]
        s = max(x[4], 1e-12) ** x[3]
        N.append(num[c, cond].mean(0))
        D.append(den[c, cond].mean(0) - s)
        S.append(s)
    return np.array(N), np.array(D), np.array(S)
E
cat > $TMPDIR/mod.py <<'E'
import sys,os,time; TD=os.environ['TMPDIR']; sys.path.insert(0,os.getcwd()+'/entries/brands-2024'); sys.path.insert(0,TD)
from neu import *; from dn_models import *
FT=pickle.load(open(TD+'/fits.pkl','rb')); pv=pd.read_pickle(TD+'/par_visuallyResponsive_DN_S.pkl').set_index(['subject','electrode']); pa=pd.read_pickle(TD+'/par_visuallyResponsive_TTC19_S.pkl').set_index(['subject','electrode'])
pc=pd.read_pickle(TD+'/par_categorySelective_DN_S.pkl').set_index(['subject','electrode'])
cols=lambda d:[c for c in d.columns if c not in('electrode_idx','r2','file')]
def par(e,m,rs):
    if rs=='stored': d=(pv if e in pv.index else pc) if m=='DN' else pa; return d.loc[e,cols(d)].to_numpy(float)
    return FT[e,m,rs][0]
def el(a): r=v[v.varea==a]; return list(zip(r.subject,r.electrode))
print(cols(pv))
for m in ('DN','A+S'):
  for rs in ('vector','sum','stored'):
    P={a:np.array([par(e,m,rs) for e in el(a)]) for a in AREAS}
    B=Boot({a:predicted(m,P[a]) for a in AREAS},1); show(B,(m,rs))
    if m=='DN':
        rng=np.random.default_rng(1)
        for i,n in enumerate(MODELS['DN']['names']): print('  ',n,[ci(np.median(P[a][rng.integers(0,len(P[a]),(1000,len(P[a]))),i],1)).round(4) for a in AREAS])
        for a in AREAS:
            w=weights(len(P[a]),np.random.default_rng(1)); N,D,S=drive_and_pool(P[a],5); n=w@N; d=w@D
            f=lambda x,q:(( x>q*x.max(1,keepdims=True)).argmax(1)-ON)/FS
            _,D2,_=drive_and_pool(P[a],11); d2=w@D2; print('  ',a,'half N',ci(f(n,.5)),'half D',ci(f(d,.5)),'90N',ci(f(n,.9)),'90D',ci(f(d,.9)),'linger',ci(d2[:,442]/d2.max(1)))
        for k in (1,2):
            cat={a:[[O[e+(51,)]['pref']['peak']] if k==1 else [c for c in range(6) if c!=O[e+(51,)]['pref']['peak']] for e in el(a)] for a in AREAS}
            show(Boot({a:predicted(m,P[a],cat[a]) for a in AREAS},1),(m,rs,'pref' if k==1 else 'nonpref'))
    # offset
    w=B.m; 
    for a in AREAS:
        for cond,off in ((5,374),(4,238)):
            c=B.m[a]['one'][:,cond].mean(0); s=c[off:]; lm=[i for i in range(1,len(s)-1) if s[i]>s[i-1] and s[i]>=s[i+1] and s[i]>s[0]]; print('  offset',a,cond,[(i,round(float(s[i]/c.max()),3)) for i in lm][:3],round(float(s[0]/c.max()),3))
E
$TMPDIR/v/bin/python $TMPDIR/mod.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cat.py <<'E'
import sys,os,time; TD=os.environ['TMPDIR']; sys.path.insert(0,os.getcwd()+'/entries/brands-2024'); sys.path.insert(0,TD)
from neu import *; from dn_models import *
FT=pickle.load(open(TD+'/fits.pkl','rb')); pc=pd.read_pickle(TD+'/par_categorySelective_DN_S.pkl').set_index(['subject','electrode'])
cc=[c for c in pc.columns if c not in('electrode_idx','r2','file')]
for th in (.5,.75,1.0):
    L=A[th]; L=L[L.preferred_cat!='SCRAMBLED']; E=list(zip(L.subject,L.electrode))
    print('#####',th,len(E),'pref dprime same as list',sum(CATS[O[e+(51,)]['pref']['dprime']]==c for e,c in zip(E,L.preferred_cat)))
    def go(tag,S):
        B=Boot(S,1,same=True); p,n=B.m['P'],B.m['N']
        print(tag,'long',[round(float(np.median(x['long'])),3) for x in(p,n)],'p',sign_p(p['long']-n['long']),'avg',[round(float(np.median(x['avg'])),3) for x in(p,n)],'p',sign_p(p['avg']-n['avg']),'rec',np.median(p['rec'],0),np.median(n['rec'],0)); return B
    for base,how,mix in ((51,'a',0),(51,'b',0),(102,'b',1)):
        S={}
        for k,x in ((1,'P'),(2,'N')):
            q=[O[e+(base,)]['dprime',k] for e in E]; one,two,mx=(np.array([z[y] for z in q]) for y in('one','two','mix')); S[x]=dict(two=two,first=first_response(one,mx if mix else two,how))
        go(('data',base,how,mix),S)
    for rs in ('vector','sum','stored'):
        P=np.array([pc.loc[e,cc].to_numpy(float) if rs=='stored' else FT[e,'DN',rs][0] for e in E]); pr=[O[e+(51,)]['pref']['dprime'] for e in E]
        cp=[[c] for c in pr]; cn=[[c for c in range(6) if c!=q] for q in pr]
        go(('DN',rs),{'P':predicted('DN',P,cp),'N':predicted('DN',P,cn)})
        w=weights(len(E),np.random.default_rng(1)); r=[]
        for c in (cp,cn):
            N,D,S=drive_and_pool(P,11,c); r.append((w@D[:,442])/(w@S))
        lp=[[int(np.argmin(dprime))] for dprime in np.zeros((0,1))]
        print('   linger ratio',ci(r[0]),ci(r[1]),'diff',ci(r[0]-r[1]),'median per-electrode',[np.median(drive_and_pool(P,11,c)[1][:,442]/S) for c in (cp,cn)])
E
$TMPDIR/v/bin/python $TMPDIR/cat.py
cat >> $TMPDIR/sel2.py <<'E'
print('--- subset of the 79 / of own visual')
v79=pd.Series([k in k79 for k in D.k])
for nm,sub in (('79',v79),('own on_m z_b lab',D.on_m.notna()&(D.z_b>.2)&lab),('own all',D.on_m.notna()&(D.z_b>.2))):
 for h in 'ab':
  for sc in (0,1):
   for nos in (0,1):
    d6=np.stack(D[f'd_{h}{sc}']); d=d6[:,:5].max(1); ok=D.on_m.notna()&sub&((d6.argmax(1)!=5) if nos else True)
    print(nm,h,sc,'noscr' if nos else '',[int((ok&(d>t)).sum()) for t in (.5,.75,1)])
E
$TMPDIR/v/bin/python $TMPDIR/sel2.py | sed -n '/---/,$p'
```

```
['shift', 'scale', 'tau', 'n', 'sigma', 'tau_a', 'sf_bodies', 'sf_buildings', 'sf_faces', 'sf_objects', 'sf_scenes', 'sf_scrambled']
== ('DN', 'vector')
 ttp [0.0957, 0.127, 0.1738] p 0.0 0.0 0.094
 fwhm [0.053 0.055 0.076 0.125 0.148 0.148] [0.094 0.096 0.113 0.17  0.277 0.416] [0.139 0.143 0.156 0.199 0.311 0.533]
   p [0.0, 0.0, 0.0, 0.0, 0.0, 0.0] [0.0, 0.0, 0.0, 0.0, 0.0, 0.0] [0.028, 0.024, 0.015, 0.026, 0.04, 0.13]
 fwhm_code [0.053 0.055 0.076 0.125 0.148 0.148] [0.094 0.096 0.113 0.17  0.277 0.416] [0.139 0.143 0.156 0.199 0.311 0.533]
   p [0.0, 0.0, 0.0, 0.0, 0.0, 0.0] [0.0, 0.0, 0.0, 0.0, 0.0, 0.0] [0.028, 0.024, 0.015, 0.026, 0.04, 0.13]
 rec [44.351 46.702 50.647 59.743 75.842 93.967] [43.043 45.297 48.545 55.149 65.633 78.388] [43.112 45.774 49.657 56.711 66.016 73.529]
 avg [0.619, 0.56, 0.558] p 0.04 0.0 0.489
 long [0.956, 0.799, 0.772] p 0.0 0.0 0.351
 slope [0.143, 0.101, 0.091] p 0.001 0.0 0.262
   shift [array([19.202, 17.799, 20.281]), array([39.046, 36.803, 39.816]), array([44.676, 41.685, 47.892])]
   scale [array([1.786, 1.176, 2.31 ]), array([0.615, 0.512, 1.183]), array([0.557, 0.496, 0.618])]
   tau1 [array([0.026, 0.023, 0.029]), array([0.038, 0.035, 0.047]), array([0.047, 0.041, 0.049])]
   n [array([1.063, 1.021, 1.164]), array([0.773, 0.689, 0.901]), array([0.699, 0.661, 0.741])]
   sigma [array([0.173, 0.164, 0.177]), array([0.24 , 0.206, 0.274]), array([0.298, 0.278, 0.306])]
   tau2 [array([0.137, 0.126, 0.157]), array([1.998, 0.283, 2.   ]), array([1.983, 1.317, 2.   ])]
   V1-V3 half N [0.086 0.084 0.09 ] half D [0.191 0.184 0.197] 90N [0.15  0.145 0.158] 90D [0.389 0.379 0.4  ] linger [0.07  0.056 0.088]
   VOTC half N [0.139 0.129 0.148] half D [0.301 0.277 0.324] 90N [0.275 0.236 0.326] 90D [0.537 0.518 0.555] linger [0.561 0.485 0.61 ]
   LOTC half N [0.154 0.148 0.158] half D [0.287 0.271 0.305] 90N [0.289 0.273 0.303] 90D [0.531 0.514 0.551] linger [0.584 0.546 0.614]
[... 164 more lines not kept]
```

```
##### 0.5 26 pref dprime same as list 26
('data', 51, 'a', 0) long [0.595, 0.771] p 0.0 avg [0.407, 0.496] p 0.0 rec [0.296 0.289 0.385 0.389 0.529 0.544] [0.33  0.381 0.467 0.422 0.628 0.755]
('data', 51, 'b', 0) long [0.593, 0.758] p 0.0 avg [0.405, 0.485] p 0.002 rec [0.299 0.288 0.384 0.389 0.528 0.543] [0.32  0.371 0.453 0.411 0.616 0.74 ]
('data', 102, 'b', 1) long [0.613, 0.775] p 0.0 avg [0.434, 0.505] p 0.019 rec [0.331 0.319 0.419 0.415 0.555 0.563] [0.34  0.392 0.476 0.431 0.633 0.761]
('DN', 'vector') long [0.681, 0.814] p 0.0 avg [0.482, 0.593] p 0.0 rec [0.365 0.389 0.425 0.489 0.572 0.65 ] [0.463 0.49  0.529 0.601 0.694 0.779]
   linger ratio [2.748 2.188 3.41 ] [0.806 0.672 0.944] diff [1.936 1.434 2.551] median per-electrode [np.float64(2.2271195255429337), np.float64(0.932653244947488)]
('DN', 'sum') long [0.662, 0.81] p 0.0 avg [0.472, 0.614] p 0.0 rec [0.373 0.388 0.408 0.453 0.535 0.668] [0.509 0.527 0.549 0.6   0.686 0.809]
   linger ratio [2.36  2.003 2.774] [0.701 0.614 0.789] diff [1.662 1.314 2.066] median per-electrode [np.float64(1.7980786483149678), np.float64(0.7419580382479689)]
('DN', 'stored') long [0.665, 0.81] p 0.0 avg [0.474, 0.618] p 0.0 rec [0.376 0.391 0.41  0.455 0.536 0.672] [0.515 0.533 0.553 0.602 0.688 0.811]
   linger ratio [2.327 1.969 2.721] [0.693 0.605 0.792] diff [1.62  1.295 2.014] median per-electrode [np.float64(1.7490169337465675), np.float64(0.773227914509427)]
##### 0.75 12 pref dprime same as list 12
('data', 51, 'a', 0) long [0.58, 0.754] p 0.0 avg [0.397, 0.478] p 0.003 rec [0.289 0.334 0.323 0.4   0.51  0.543] [0.268 0.418 0.456 0.39  0.617 0.722]
('data', 51, 'b', 0) long [0.58, 0.743] p 0.0 avg [0.392, 0.469] p 0.013 rec [0.285 0.325 0.32  0.398 0.508 0.54 ] [0.259 0.408 0.447 0.383 0.61  0.713]
('data', 102, 'b', 1) long [0.605, 0.752] p 0.0 avg [0.446, 0.494] p 0.103 rec [0.353 0.389 0.38  0.44  0.545 0.574] [0.287 0.438 0.481 0.407 0.625 0.724]
('DN', 'vector') long [0.595, 0.749] p 0.0 avg [0.427, 0.
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dq.py <<'E'
import sys,os; TD=os.environ['TMPDIR']; sys.path.insert(0,os.getcwd()+'/entries/brands-2024')
from ecog_adaptation import *
import json as J
from collections import Counter
F=files(); A=authors_lists(); v=A['visual']
js=[n for n in F if 'sixcat' in n and n.endswith('_ieeg.json')]; R=fetch_all(js)
print(Counter((n.split('/')[1] if n.startswith('der') else 'raw',re.search('task-(\w+?)_',n).group(1),J.loads(R[n])['TaskName'],J.loads(R[n])['TaskDescription'][:50]) for n in js))
eeg=[n for n in F if n.endswith('.eeg') and 'sixcat' in n]; print('eeg',len(eeg),'unique ids',len({F[n]['id'] for n in eeg}))
for s in SUBJECTS:
    b=BRANDS+f'data_subjects/{s}/'; et=[n for n in F if n.startswith(s) and n.endswith('_electrodes.tsv')]
    G=fetch_all([b+'electrodes.txt',b+'coordinates.txt',b+'channels.txt']+et)
    e=table(G[b+'electrodes.txt'],sep=',',keep_default_na=False); c=pd.read_csv(io.BytesIO(G[b+'coordinates.txt']),sep=' ',names=['name','x','y','z','type'],index_col=False); ch=table(G[b+'channels.txt'],sep=',')
    print(s,len(e),len(c),len(ch),et,'names same order el/ch',(e.name==ch.name).all(),'el/coord first mismatch',next((i for i,(p,q) in enumerate(zip(e.name,c.name)) if p!=q),None), Counter(ch.status), ch.group.unique())
    for t in et:
        q=table(G[t],keep_default_na=False).set_index('name'); m=e[e.name.isin(q.index)]; print('  BIDS',len(q),'missing',set(e.name)-set(q.index),set(list(set(q.index)-set(e.name))[:6]),'max |dx|',np.abs(m.x.values-pd.to_numeric(q.loc[m.name,'x'],errors='coerce').values).max(), [c for c in q.columns])
    r=v[v.subject==s]; cc=c.drop_duplicates('name').set_index('name')
    d=[np.abs(cc.loc[n,['x','y','z']].to_numpy(float)-np.array([x,y,z],float)).max() if n in cc.index else np.nan for n,x,y,z in zip(r.electrode,r.x,r.y,r.z)]
    print('  list coords differ from the same-named electrode in coordinates.txt:',[(n,round(q,1)) for n,q in zip(r.electrode,d) if not q<.01], 'rows matching',sum(q<.01 for q in d),len(d))
E
cat > $TMPDIR/dq2.py <<'E'
import sys,os; TD=os.environ['TMPDIR']; sys.path.insert(0,os.getcwd()+'/entries/brands-2024')
import warnings; warnings.simplefilter('ignore')
from ecog_adaptation import *
A=authors_lists(); v=A['visual']; s=Subject('sub-p14'); 
def cond(y,i): 
    k,c,l=s.ev.kind.to_numpy(),s.ev.cat.to_numpy(),s.ev.level.to_numpy(); return np.array([np.nanmean(y[i][(k==q)&(c==d)&(l==j)],0) for q in('one','two') for d in CATS for j in range(6)])
rows=[r for r in v.index if v.subject[r]=='sub-p14'][:8]
right=s.excluded.copy(); y=s.psc(102)
base=s.x.copy(); 
for r in rows:
    i=s.names.index(v.electrode[r]); a=table(fetch(BRANDS+f'model_fit/visuallyResponsive/sub-p14_{s.names[i]}/data.txt'),sep=' ').iloc[:,3:].to_numpy(float)
    z=y[i:i+1].copy(); ok=cond(z,0)
    z2=z.copy(); z2[0][s.excluded[r]]=np.nan; bug=cond(z2,0)
    print(r,s.names[i],'own excl %.4g'%np.nanmax(np.abs(a-ok)),'plus row-r excl %.4g'%np.nanmax(np.abs(a-bug)),'sd',round(a.std(),2),'n extra',int((s.excluded[r]&~s.excluded[i])[s.ev.kind!='different'].sum()))
ev=table(fetch(BRANDS+'data_subjects/sub-p14/events.txt'),sep=','); print((ev.trial_name.values==s.ev.trial_name.values).all(),(ev.event_sample.values==s.ev.event_sample.values).all()); print(s.ev[s.ev.kind!='one'].groupby('level').ISI.agg(['min','max']).T,s.ev[s.ev.kind=='one'].groupby('level').duration.agg(['min','max']).T,s.ev[s.ev.kind=='two'].duration.unique())
from scipy.signal import butter,sosfiltfilt,hilbert
n=[q for q in files() if q.startswith('derivatives/ECoGCAR/sub-p14') and 'sixcatloctemporal_run-01' in q and q.endswith('.eeg')][0]; m=runs_of('sub-p14')[0]
X=np.frombuffer(fetch(n),'<f4').reshape(-1,106); B=np.frombuffer(fetch(m),'<f4').reshape(-1,106); raw=np.frombuffer(fetch([q for q in files() if q.startswith('sub-p14/') and 'sixcatloctemporal' in q and 'run-01' in q and q.endswith('.eeg')][0]),'<f4').reshape(-1,106); print('raw/car',raw.shape,X.shape)
def bb(x,lo):
    g=0;k=0
    for f in range(lo,200,10):
        if any(f<=q<=f+10 for q in(60,120,180)): continue
        e=np.abs(hilbert(sosfiltfilt(butter(4,[f,min(f+10,199.9)],'band',fs=512,output='sos'),x,axis=0),axis=0))**2; g=g+np.log(e); k+=1
    return np.exp(g/k),k
c=[4,5,8,78,86,88]; 
for lo in (50,70,80):
    q,k=bb(X[:,c].astype(float),lo); print(lo,k,[round(float(np.corrcoef(np.log(q[600:-600,i]),np.log(B[600:-600,j]))[0,1]),4) for i,j in enumerate(c)],[round(float(np.median(q[:,i]/B[:,j])),3) for i,j in enumerate(c)])
E
P=$TMPDIR/v/bin/python; (time $P -W ignore $TMPDIR/dq.py) > $TMPDIR/dq.out 2>&1 & (time $P $TMPDIR/dq2.py) > $TMPDIR/dq2.out 2>&1; wait; cat $TMPDIR/dq.out $TMPDIR/dq2.out; date -u
```

```
Counter({('raw', 'sixcatloctemporal', 'n/a', 'n/a'): 10, ('ECoGCAR', 'sixcatloctemporal', 'n/a', 'n/a'): 10, ('ECoGBroadband', 'sixcatloctemporal', 'n/a', 'n/a'): 10, ('raw', 'sixcatlocdiffisi', 'prf', 'Visual bar apertures of textures sweeping across s'): 7, ('ECoGCAR', 'sixcatlocdiffisi', 'prf', 'Visual bar apertures of textures sweeping across s'): 7, ('ECoGBroadband', 'sixcatlocdiffisi', 'prf', 'Visual bar apertures of textures sweeping across s'): 7, ('raw', 'sixcatloctemporal', 'prf', 'Visual bar apertures of textures sweeping across s'): 6, ('ECoGCAR', 'sixcatloctemporal', 'prf', 'Visual bar apertures of textures sweeping across s'): 6, ('ECoGBroadband', 'sixcatloctemporal', 'prf', 'Visual bar apertures of textures sweeping across s'): 6, ('raw', 'sixcatlocisidiff', 'n/a', 'n/a'): 4, ('ECoGCAR', 'sixcatlocisidiff', 'n/a', 'n/a'): 4, ('ECoGBroadband', 'sixcatlocisidiff', 'n/a', 'n/a'): 4})
eeg 81 unique ids 81
sub-p11 252 256 252 ['sub-p11/ses-nyuecog04/ieeg/sub-p11_ses-nyuecog04_acq-clinical_electrodes.tsv', 'sub-p11/ses-nyuecog03/ieeg/sub-p11_ses-nyuecog03_acq-clinical_electrodes.tsv', 'sub-p11/ses-nyuecog02/ieeg/sub-p11_ses-nyuecog02_acq-clinical_electrodes.tsv', 'sub-p11/ses-nyuecog01/ieeg/sub-p11_ses-nyuecog01_acq-clinical_electrodes.tsv'] names same order el/ch True el/coord first mismatch 143 Counter({'good': 206, 'bad': 46}) <StringArray>
['grid', 'HDgrid', 'strip', 'depth']
Length: 4, dtype: str
  BIDS 252 missing set() set() max |dx| 0.0 ['x', 'y', 'z', 'size', 'type', 'material', 'manufacturer', 'group', 'hemisphere']
  BIDS 252 missing set() set() max |dx| 0.0 ['x', 'y', 'z', 'size', 'type', 'material', 'manufacturer', 'group', 'hemisphere']
  BIDS 252 missing set() set() max |dx| 0.0 ['x', 'y', 'z', 'size', 'type', 'material', 'manufacturer', 'group', 'hemisphere']
  BIDS 252 missing set() set() max |dx| 0.0 ['x', 'y', 'z', 'size', 'type', 'material', 'manufacturer', 'group', 'hemisphere']
  list coords differ from the same-named electrode in coor
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/bb.py <<'E'
import sys,os; TD=os.environ['TMPDIR']; sys.path.insert(0,os.getcwd()+'/entries/brands-2024')
from ecog_adaptation import *
from scipy.signal import butter,sosfiltfilt,sosfilt,hilbert,buttord
from concurrent.futures import ThreadPoolExecutor
n=[q for q in files() if q.startswith('derivatives/ECoGCAR/sub-p14') and 'sixcatloctemporal_run-01' in q and q.endswith('.eeg')][0]; m=runs_of('sub-p14')[0]
X=np.frombuffer(fetch(n),'<f4').reshape(-1,106)[:60000]; B=np.frombuffer(fetch(m),'<f4').reshape(-1,106)[:60000]
c=[4,8,86]; x=X[:,c].astype(float); b=B[:,c]
def filt(o,d,w):
    def f(lo):
        hi=min(lo+10,255); 
        if o=='ord':
            N,W=buttord([lo/256,min(hi,199.99)/256],[(lo-w)/256,(hi+w)/256],3,60); s=butter(N,W,'band',output='sos')
        else: s=butter(o,[lo,min(hi,199.99)],'band',fs=512,output='sos')
        return np.abs(hilbert((sosfiltfilt if d==2 else sosfilt)(s,x,axis=0),axis=0))**2
    return f
los=[70,80,90,100,130,140,150,160,190]
for o,d,w in [(1,2,0),(2,2,0),(3,2,0),(4,2,0),(2,1,0),(4,1,0),(3,1,0),('ord',2,10),('ord',2,5),('ord',1,10),('ord',1,5),('ord',2,3),('ord',2,20)]:
    with ThreadPoolExecutor(4) as ex: P=list(ex.map(filt(o,d,w),los))
    for nm,k in (('all9',range(9)),('no190',range(8)),('80+',range(1,9))):
        q=np.exp(np.mean([np.log(P[i]) for i in k],0)); print(o,d,w,nm,[round(float(np.corrcoef(np.log(q[600:-600,i]),np.log(b[600:-600,i]))[0,1]),4) for i in range(3)],[round(float(np.median(q[:,i]/b[:,i])),3) for i in range(3)])
E
time $TMPDIR/v/bin/python $TMPDIR/bb.py
```

```
1 2 0 all9 [0.9401, 0.9421, 0.8907] [0.459, 0.454, 0.448]
1 2 0 no190 [0.9336, 0.9342, 0.8808] [0.55, 0.561, 0.507]
1 2 0 80+ [0.9304, 0.931, 0.8801] [0.382, 0.38, 0.39]
2 2 0 all9 [0.8991, 0.9031, 0.8325] [0.478, 0.479, 0.454]
2 2 0 no190 [0.8966, 0.8993, 0.8346] [0.57, 0.593, 0.516]
2 2 0 80+ [0.8858, 0.8876, 0.8058] [0.4, 0.401, 0.397]
3 2 0 all9 [0.8749, 0.8799, 0.798] [0.506, 0.506, 0.476]
3 2 0 no190 [0.873, 0.8768, 0.8008] [0.6, 0.626, 0.542]
3 2 0 80+ [0.861, 0.8645, 0.7714] [0.423, 0.423, 0.416]
4 2 0 all9 [0.8617, 0.8676, 0.7809] [0.525, 0.524, 0.49]
4 2 0 no190 [0.8598, 0.8646, 0.7829] [0.623, 0.648, 0.559]
4 2 0 80+ [0.8477, 0.8524, 0.7553] [0.439, 0.437, 0.429]
2 1 0 all9 [0.6558, 0.655, 0.5071] [0.679, 0.662, 0.644]
2 1 0 no190 [0.6458, 0.6506, 0.4958] [0.811, 0.808, 0.724]
2 1 0 80+ [0.6536, 0.6432, 0.4955] [0.566, 0.551, 0.553]
4 1 0 all9 [0.4333, 0.4488, 0.2898] [0.637, 0.632, 0.581]
4 1 0 no190 [0.4244, 0.4472, 0.2767] [0.762, 0.778, 0.658]
4 1 0 80+ [0.4382, 0.4379, 0.2839] [0.528, 0.524, 0.509]
3 1 0 all9 [0.5309, 0.5398, 0.3783] [0.641, 0.632, 0.589]
3 1 0 no190 [0.5196, 0.5374, 0.3613] [0.766, 0.776, 0.668]
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; git clone -q https://github.com/WinawerLab/ECoG_utils eu; cd eu; git checkout -q 1dd4ea481ff56f1f77db75aa886017ea30eaf940; find . -name 'ecog_extractBroadband.m' -o -name 'bidsEcogBroadband.m' -o -name '*butterpass*' -o -name '*bandpass*'; cat $(find . -name 'ecog_extractBroadband.m'); grep -n -i "band" $(find . -name 'bidsEcogBroadband.m') | head -60; for f in $(find . -iname '*butter*' -o -iname '*bandpassFilter*' | head -5); do echo "== $f"; cat $f; done
```

```
./functions/utilities/butterpass_zerophase.m
./functions/utilities/butterpass_eeglabdata_nyu.m
./functions/preprocessing/ecog_extractBroadband.m
./functions/BIDS/bidsEcogBroadband.m
function [broadband, methodstr, bands] = ecog_extractBroadband(x, srate, method, bandopts)
% Compute time varying broadband envelope of a time series
% broadband = ecog_extractBroadband(x, srate, method, bandsopts)
%
% Inputs
%   x:      data (time x n) (n is number of channels or epochs)
%
%   srate:  sample rate (Hz) [default = 1000]
%
%   method: a function handle that specifies the method for computing 
%           broadband that takes as input bandpass filtered data (bp)  
%           of dimensions (time x n x number of bands). 
%           [default: @(bp,banddim) geomean(abs(hilbert(bp)).^2,banddim)]
%            
%   bandopts: a matrix (number of bands x 2) or a cell array {[lb, ub], width}
%           [default = {[70 200], 20}]
[... 384 more lines not kept]
```

**Agent**

The authors' filter is causal, with a group-delay shift and band edges matched to the stop band. I'll implement exactly that.

**Agent calls Bash**

```bash
cat >> entries/brands-2024/ecog_adaptation.py <<'E'


# ---------------------------------------------------------------- (B) broadband from the re-referenced voltage
BANDS = [70, 80, 90, 100, 130, 140, 150, 160, 190]        # lower edges, 10 Hz wide (bidsEcogBroadband.m, Example 2)


def broadband(x, bands=BANDS):
    """Broadband of ECoG_utils at commit 1dd4ea48 (ecog_extractBroadband.m, butterpass_eeglabdata_nyu.m): per
    band a causal Butterworth filter, 3 dB in the band and 60 dB at half its lower and twice its upper edge (matched
    at the stop band), moved back by its mean group delay in the band; squared magnitude of the analytic signal;
    geometric mean over bands. x: (sample, channel)."""
    from scipy.signal import butter, hilbert, sosfilt, sosfreqz
    total = 0
    for lo in bands:
        p = np.tan(np.pi * np.array([lo, lo + 10]) / FS)
        s = np.tan(np.pi * np.array([lo / 2, min(2 * (lo + 10), FS / 2 - 1e-6)]) / FS)
        nat = np.min(np.abs((s ** 2 - p[0] * p[1]) / (s * (p[1] - p[0]))))
        order = int(np.ceil(np.log10((1e6 - 1) / (10 ** 0.3 - 1)) / (2 * np.log10(nat))))
        w0 = nat / (1e6 - 1) ** (1 / (2 * order))
        h = w0 * (p[1] - p[0]) / 2
        edge = np.sqrt(h * h + p[0] * p[1]) + np.array([-h, h])
        sos = butter(order, 2 * np.arctan(edge) / np.pi, "band", output="sos")
        f, H = sosfreqz(sos, 8192, fs=FS)
        delay = -np.gradient(np.unwrap(np.angle(H)), f) * FS / (2 * np.pi)
        shift = int(round(delay[(f >= lo) & (f <= lo + 10)].mean()))
        y = np.roll(sosfilt(sos, x, axis=0), -shift, axis=0)
        total = total + np.log(np.abs(hilbert(y, axis=0)) ** 2)
    return np.exp(total / len(bands))
E
cat > $TMPDIR/bb2.py <<'E'
import sys,os; TD=os.environ['TMPDIR']; sys.path.insert(0,os.getcwd()+'/entries/brands-2024')
from ecog_adaptation import *
n=[q for q in files() if q.startswith('derivatives/ECoGCAR/sub-p14') and 'sixcatloctemporal_run-01' in q and q.endswith('.eeg')][0]; m=runs_of('sub-p14')[0]
X=np.frombuffer(fetch(n),'<f4').reshape(-1,106); B=np.frombuffer(fetch(m),'<f4').reshape(-1,106); c=[4,8,86]
for bd in (BANDS,BANDS[1:],BANDS[:-1]):
    q=broadband(X[:,c].astype(float),bd); print(len(bd),[round(float(np.corrcoef(np.log(q[600:-600,i]),np.log(B[600:-600,j]))[0,1]),5) for i,j in enumerate(c)],[round(float(np.median(q[:,i]/B[:,j])),4) for i,j in enumerate(c)])
E
time $TMPDIR/v/bin/python $TMPDIR/bb2.py
```

```
9 [0.99939, 0.99926, 0.99877] [1.0004, 1.0004, 1.0002]
8 [0.98764, 0.98571, 0.97637] [0.8511, 0.8438, 0.8933]
8 [0.988, 0.98711, 0.97903] [1.1255, 1.1624, 1.0426]

real	0m5.477s
user	0m2.462s
sys	0m0.333s
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/1152dc176ffa02363395134bac7ed99d/dataviz

# Data Visualization

A chart is **read by people and executed by you**. This skill turns "make it look
good" into a procedure with checks, so the result is right by construction rather
than by taste.

**The method here is design-system-agnostic.** Nothing in the procedure, the form
heuristic, the six checks, or the mark specs is specific to one product. A design
system supplies a small set of *parameters* (its ramps, a categorical order, a
diverging pair, a status palette, a texture, its surfaces, its filter components);
the method consumes them unchanged. A **validated default palette** is the
reference instance, fully specified in `references/palette.md`. To target your
brand, read that file's structure and substitute its values - touch nothing else.

> The single most important habit: **the color part is computable, so compute it.**
> Never eyeball whether a palette is colorblind-safe - run `scripts/validate_palette.js`.

## The procedure - do these in order

Color comes LAST. Most bad charts pick colors first. In a `show_widget` widget, the chart
module of its `read_me` wins: no validator or table view there.

1. **Pick the form.** What is the data's job - magnitude, identity, polarity, a
   single headline, change-over-time? The job picks the chart type, and sometimes
   the answer is *not a chart* (a stat tile or hero number). -> `references/choosing-a-form.md`
2. **Assign color by the job it does.** Categorical (identity), sequential
   (magnitude), diverging (polarity), or status (state) - each has one rule.
   Assign categorical hues in fixed order, never cycled. -> `references/color-formula.md`
3. **VALIDATE the palette - run the script, don't reason about Delta E.**
   `node scripts/validate_palette.js "<hex,hex,...>" --mode light` (relative to
   this skill's base directory - or load it as `<script type="module">` in the
   chart's own page, where it reads
   `data-palette` off `<body>` and logs a `console.table` report). It returns
   pass/fail on the lightness band, chroma floor, adjacent-pair CVD separation,
   the normal-vision floor, and contrast. Fix anything that FAILs before continuing. Re-run for
   `--mode dark --surface <its surface>`; a static image needs only the run for its own
   background. The
   default slots, in order from the first, are already validated on the default surfaces (at
   most three for scatter, bubble, map or small multiples): `references/palette.md` has the
   results and the relief rule.
4. **Apply mark specs & spacers.** Thin marks, 4px rounded data-ends anchored to
   the baseline, 2px lines, >=8px markers, a 2px surface gap between fills (stacked
   segments and adjacent bars alike) and a 2px surface ring on overlapping marks,
   selective direct labels. -> `references/marks-and-anatomy.md`
5. **Add the hover layer - by default.** An HTML/SVG chart *is* interactive; ship
   a crosshair+tooltip on line/area and a per-mark hover tooltip on bar/dot/cell.
   Only a bare stat tile with no plot, or a static image (PNG, PDF, print), skips it.
   Hit targets bigger than the mark; filters in one row above the charts. -> `references/interaction.md`
6. **Final accessibility pass.** For >= 2 series a legend is present and <= 4
   are also direct-labeled (no legend for one series, or for lines or areas all named
   at ends that sit well apart), so identity is never color-alone; a table view exists; dark mode is **selected** - its own
   steps from the same ramps, validated against the dark surface, not an automatic
   flip; texture is available for the CVD/print/forced-colors case. In a static image,
   the axis and direct labels stand in for the table view, and one mode is enough.
   One exception to direct name labels: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
7. **Render it and look at it.** The validator checks color, not layout - open or
   screenshot the output and eyeball it for label collisions, geometry, and overflow
   before calling it done.

Then check the result against **`references/anti-patterns.md`** - it is the catalog
of what goes wrong. If your chart matches an entry, it's wrong.

## Non-negotiables (true in every design system)

- **Assign categorical hues in fixed order, never cycled.** A 9th series is never a
  generated hue - it folds into "Other," small multiples, or composite encoding.
- **One axis.** Never a dual-axis chart (two y-scales). Two measures of different
  scale -> two charts, small multiples, or indexed to a common base. *(This is the
  #1 chart mistake - see anti-patterns.)*
- **Color follows the entity, never its rank.** A filter that changes the series
  count must not repaint the survivors.
- **Sequential = one hue, light->dark. Diverging = two hues + a neutral gray
  midpoint.** Never a rainbow; never a hue at the diverging midpoint.
- **Run the validator before shipping any categorical palette** that step 3 doesn't call
  validated. CVD Delta E >= 8 is the
  target (OKLab ×100); 6-8 is a floor that is legal ONLY with secondary encoding. A
  normal-vision floor below 15 is a hard FAIL - full-color readers can't tell the
  pair apart; re-step it on the adjacent pairlist (secondary encoding does not excuse
  this one); under `--pairs all` cut series or facet instead - see check 4. A contrast WARN
  obligates visible labels or a table view - it is not dismissable.
- **Thin marks; a legend for >= 2 series (none for one, or for lines or areas all named
  at well-apart ends), with selective direct labels (never a number on every point);
  recessive grid/axes.**
  One exception, legend kept: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
- **Text wears text tokens, never the series color** - values, labels, and legends
  stay in the system's text inks; a colored mark beside them carries identity.
- **Status colors are reserved** (good/warning/serious/critical) and never reused
  for "series 4"; they ship with an icon + label, never color alone.
- **Plot the data you have.** Summary numbers (mean, SD, n, r, a few known points)
  support a summary form; if you simulate points, bins or gaps to fit them, the
  figure itself says "simulated" - a note in chat or a comment does not travel with it.

## Plugging in a design system

The method is invariant; only these parameters change per system. The reference
instance - every value filled in - is `references/palette.md`.

| Parameter | What the system provides |
|---|---|
| **Ramps** | the hue scales (named steps) the palette draws from |
| **Categorical theme** | the fixed hue order (a named theme); default + alternates |
| **Sequential hue** | the default single hue for magnitude |
| **Diverging pair** | two warm/cool poles + a neutral midpoint |
| **Status palette** | good / warning / serious / critical - steps distinct from categorical, except that dark-mode good is the series green |
| **Texture fill** | one directional hand-drawn fill, used at 45° / 135° |
| **Surfaces** | light & dark chart-surface colors (the validator needs these) |
| **Filter controls** | date-range & dimension controls (behavioral spec in `interaction.md`) |

To onboard a new system: fill those rows, feed its ramps to the validator, and let
it snap each slot to the nearest passing step. Structure and rules stay as written.

## Reference files

| File | What it answers |
|------|-----------------|
| `references/choosing-a-form.md` | Which chart type / is it even a chart? |
| `references/color-formula.md` | The four jobs, the six checks, snap-to-passing |
| `references/marks-and-anatomy.md` | Mark specs, spacers, labels, figures, hero number |
| `references/interaction.md` | Tooltips & hover, filters & time ranges |
| `references/components.md` | The pieces a chart is made of - build each in plain HTML |
| `references/anti-patterns.md` | **What goes wrong - check every chart against this** |
| `references/palette.md` | **The reference palette instance** - every parameter, filled in; swap for your brand's |
| `scripts/validate_palette.js` | Runnable six-checks validator (run it; don't eyeball) |

**Agent calls Bash**

```bash
cat > $TMPDIR/dq3.py <<'E'
import sys,os; TD=os.environ['TMPDIR']; sys.path.insert(0,os.getcwd()+'/entries/brands-2024')
from ecog_adaptation import *
r=requests.post("https://openneuro.org/crn/graphql",json={"query":'{dataset(id:"ds004194"){latestSnapshot{tag} snapshots{tag created}}}'}).json(); print(r)
F=files(); am=[n for n in F if 'MacBook' in n]; print(am)
s=am[0].split('/')[3]; o=am[0].split('-Amber')[0]+'.txt'; G=fetch_all([am[0],o]); a,b=(pd.read_csv(io.BytesIO(G[k]),header=None).to_numpy() for k in(am[0],o)); print(a.shape,b.shape,np.abs(a-b).max() if a.shape==b.shape else '')
A=authors_lists()
for s in SUBJECTS:
    ch=table(fetch(BRANDS+f'data_subjects/{s}/channels.txt'),sep=',',keep_default_na=False).set_index('name')
    for k,L in A.items():
        l=L[L.subject==s]; print(s,k,'bad in list',[e for e in l.electrode if ch.loc[e,'status']!='good'],end=' ')
    n=[q for q in F if q.startswith(s+'/') and 'sixcatloctemporal' in q and q.endswith('run-01_channels.tsv')][0]; q=table(fetch(n),keep_default_na=False).set_index('name'); print('\n raw bad',(q.status=='bad').sum(),'same as derived',(q.loc[ch.index].status==ch.status).all(), q.type.value_counts().to_dict())
    n2=runs_of(s); print(' runs',len(n2),[ (t.split('task-')[1][:28],F[t]['size']//10**6) for t in n2][:3])
E
$TMPDIR/v/bin/python $TMPDIR/dq3.py; grep -n -i "openneuro\|data availab" paper/*.txt | cut -c1-500; sed -n 80,330p tools/entry.py | grep -n "error\|fail" | cut -c1-200 | head -60; date -u
```

**Agent calls Bash**

```bash
cat schemas/attempt.schema.json | python3 -c "
import json,sys; s=json.load(sys.stdin); print(json.dumps(s)[:9000])"; cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md; ls questions | head -5; cat questions/$(ls questions|head -1) | head -30; python3 -c "
import json;n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'));print(n['metadata'],n['nbformat'],n['nbformat_minor']);print(''.join(n['cells'][0]['source'])[:5000])"
```

Result: not kept, because it reads the paper's text.

```
{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One attempt at reproducing the claims of a target", "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.", "type": "object", "additionalProperties": false, "required": ["schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes"], "properties": {"schema_version": {"const": 3}, "id": {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}, "datasets": {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "version": {"description": "The version the attempt read, e.g. 0.220127.0436, or draft.", "type": "string", "minLength": 1}, "modified": {"description": "For a version that can still change, such as a draft, when the archive says it was last modified. A published version is fixed and needs none; it usually has a DOI instead.", "type": "string", "format": "date-time"}, "doi": {"description": "The DOI of the version read, when it has one: an identifier that holds across archives.", "type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$"}, "relation": {"description": "primary: the data the paper was published with; reuses: data the paper reuses from another study.", "enum": ["primary", "reuses"]}}, "if": {"properties": {"archive": {"const": "dandi"}}}, "then": {"prop
[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "categorical" -A14 /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md | head -40
cat > $TMPDIR/st.py <<'E'
import sys,os; sys.path.insert(0,os.getcwd()+'/entries/brands-2024')
from ecog_adaptation import *
from collections import Counter
b=fetch([n for n in files() if 'MacBook' in n][0]); print(len(b),b[:60],Counter(b[:100000]).most_common(3), b.count(0))
print(files()[[n for n in files() if n.endswith('sub-p11/epochs_b/epochs_b_channel32.txt')][0]]['size'])
print(sum(1 for n in files() if 'MacBook' in n))
A=authors_lists(); v=A['visual']; print([(k,(L.get('preferred_cat')=='SCRAMBLED').sum()) for k,L in A.items() if k!='visual'])
k=set(zip(v.subject[v.varea!='none'],v.electrode[v.varea!='none'])); L=A[.5]; print([(s,e,c) for s,e,c in zip(L.subject,L.electrode,L.preferred_cat) if (s,e) not in k])
E
$TMPDIR/v/bin/python $TMPDIR/st.py
```

```
21:  --series-1:       #257de0;   /* categorical slot 1 */
22-  /* ...only the roles this chart uses */
23-}
24-@media (prefers-color-scheme: dark) {
25-  :root:where(:not([data-theme="light"])) .viz-root {
26-    color-scheme: dark;
27-    --surface-1:      #191919;
28-    --text-primary:   #efefef;
29-    --text-secondary: #9c9c9c;
30-    --series-1:       #338ced;
31-  }
32-}
33-:root[data-theme="dark"] .viz-root {
34-  color-scheme: dark;
35-  --surface-1:      #191919;
--
47:## Categorical palette
48-
49-Both modes are selected. The dark column is the same eight hues stepped for the
50-dark surface, not a separate palette:
[... 25 more lines not kept]
```

**Agent**

Everything needed is settled, so I'm writing the per-subject summary functions and the notebook. The cross-validation runs in parallel inside it.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/brands-2024/ecog_adaptation.py'; s=open(p).read()
s=s.replace('''            "dprime": int(dprime(y[one], cat[one], "b", True, 5).argmax())}''','''            "dprime": int(dprime(y[one], cat[one], "b", True, 5).argmax()),
            "dprime_a": int(dprime(y[one], cat[one], "a", False, 5).argmax())}''')
s=s.replace('''response over duration trials (Results, "eliciting the maximum
    response"), "mean", the largest time average of it, and "dprime", the largest d' (code). Scrambled''','''response over duration trials (Results, "eliciting the maximum
    response"), "mean", the largest time average of it, "dprime", the largest d' (code), and "dprime_a", the largest
    d' over the samples of the mean responses (claims (C), readings a and i). Scrambled''').replace("for the three definitions of the preferred category","for four definitions of the preferred category")
s+='''

# ---------------------------------------------------------------- one patient, reduced to what the notebook uses
def clock_check(s, y, rows):
    """Per run, do the trials' ISI labels fit the recording? Trials of 17 and 533 ms ISI are told apart by the nearer of
    two templates, the mean responses to each in the other runs, over the responsive electrodes. Returns the share
    right with the run's own labels and with the labels moved by one trial."""
    z = y[rows]
    z = np.nanmean(z / np.nanmax(np.abs(np.nanmean(z, 1)), axis=1)[:, None, None], axis=0)
    out = []
    lev, two = s.ev.level.to_numpy(), (s.ev.kind != "one").to_numpy()
    for r in s.ev.run.unique():
        here = (s.ev.run == r).to_numpy()
        tem = [np.nanmean(z[~here & two & (lev == k)], 0) for k in (0, 5)]
        idx = np.flatnonzero(here)
        right = []
        for move in (0, 1):
            l, t = np.roll(lev[idx], move), np.roll(two[idx], move)
            k = t & np.isin(l, (0, 5)) & np.isfinite(z[idx, 0])
            d = [((z[idx][k] - m) ** 2)[:, ON:].sum(1) for m in tem]
            right.append(float(((d[1] < d[0]) == (l[k] == 5)).mean()))
        out.append((s.sub, r, int(k.sum()), *right))
    return out


def summarize(sub):
    """Everything the notebook needs from one patient, so that the epochs need not stay in memory."""
    import warnings
    warnings.simplefilter("ignore")            # means over conditions with no trial left are NaN, by design
    lists = authors_lists()
    vis = lists["visual"]
    s = Subject(sub)
    b = BRANDS + f"data_subjects/{sub}/"
    theirs = table(fetch(b + "excluded_epochs.txt"), sep=" ", index_col=0).to_numpy()
    status = table(fetch(b + "channels.txt"), sep=",", keep_default_na=False).status.tolist()
    mine = [i for i, n in enumerate(s.names) if any(((L.subject == sub) & (L.electrode == n)).any() for L in lists.values())]
    one = (s.ev.kind == "one").to_numpy()
    cats = s.ev.cat[one].to_numpy()
    out = dict(sub=sub, n=len(s.names), trials=s.ev.groupby(["task", "run", "kind"]).size(),
               excluded=100 * s.excluded.mean(), same_exclusions=bool((theirs == s.excluded).all()),
               raw=(float(s.x.min()), float(np.median(s.x)), float(s.x.max())), red={}, sel=[], fit_input=[])
    lev = s.ev.groupby(["kind", "level"])
    out["timing"] = pd.concat([lev.duration.agg(["min", "max"]), lev.ISI.agg(["min", "max"])], axis=1,
                              keys=["duration", "ISI"])
    chan = mine[0]
    text = pd.read_csv(io.BytesIO(fetch(b + f"epochs_b/epochs_b_channel{chan + 1}.txt")), header=None).to_numpy()
    out["epoch_diff"] = (s.names[chan], text.shape, float(np.abs(text.T / s.x[chan] - 1).max()))
    # The authors' model input, model_fit/*/data.txt, against the same means with the electrode's own exclusions and
    # with, besides, those of the electrode whose row number is the position in the electrode list.
    inputs = fetch_all([BRANDS + f"model_fit/visuallyResponsive/{sub}_{e}/data.txt" for e in vis.electrode[vis.subject == sub]], 8)
    for base in (102, 51):
        y = s.psc(base)
        for i in mine:
            out["red"][sub, s.names[i], base] = reduce_electrode(y[i], s.ev)
        if base == 102:
            for row in vis.index[vis.subject == sub]:
                i = s.names.index(vis.electrode[row])
                raw = inputs[BRANDS + f"model_fit/visuallyResponsive/{sub}_{s.names[i]}/data.txt"]
                a = table(raw, sep=" ").iloc[:, 3:].to_numpy(float)
                own = out["red"][sub, s.names[i], base]["cond"].reshape(72, NT)
                z = y[i].copy()
                z[s.excluded[row]] = np.nan
                both = reduce_electrode(z, s.ev)["cond"].reshape(72, NT)
                used = (s.ev.kind != "different").to_numpy()
                out["fit_input"].append((sub, s.names[i], row, np.abs(a - own).max(), np.abs(a - both).max(),
                                         np.corrcoef(a.ravel(), own.ravel())[0, 1],
                                         int((s.excluded[row] & ~s.excluded[i] & used).sum())))
        for i, n in enumerate(s.names):
            t = y[i, one]
            m = np.nanmean(t, 0)
            r = dict(sub=sub, el=n, area=s.area[i], benson=s.benson[i], wang=s.wang[i], base=base, status=status[i],
                     onset=onset(m), onset_code=onset(m, "code"))
            for h in ("a", "a2", "b"):
                r["z_" + h] = zscore(t, h)
            for h in "ab":
                for k in (0, 1):
                    r[f"d_{h}{k}"] = dprime(t, cats, h, k)
            least = t[cats == CATS[int(np.argmin(r["d_b1"]))]]            # the code's rule: onset and z-score on the
            o = onset(np.nanmean(least, 0), "code")                       # least preferred category
            q = np.nanmean(least, 0) / np.nanstd(least, 0, ddof=1)
            r["onset_least"], r["z_least"] = o, np.nan if o is None else float(np.mean(q[ON + o:375]))
            out["sel"].append(r)
        if base == 51:
            rows = [s.names.index(e) for e in vis.electrode[(vis.subject == sub) & (vis.varea != "none")]]
            out["clock"] = clock_check(s, y, rows)
            own = y[rows]
            out["psc"] = (float(np.nanmin(own)), float(np.nanmedian(own)), float(np.nanmax(own)))
        del y
    out["read"] = dict(READ)
    return out
'''
open(p,'w').write(s)
p='entries/brands-2024/dn_models.py'; s=open(p).read()
s+='''

# ---------------------------------------------------------------- jobs for a process pool
def fit_job(a):
    key, model, data, scaling, residual, variant = a
    x, n = fit(model, data, None, scaling, residual, variant)
    sse = evaluate(model, x, data, variant=variant)[0][-1, -1]
    return key, x, n, float(sse / ((data - data.mean(-1, keepdims=True)) ** 2).sum())


def cv_job(a):
    key, model, data, fold, scaling, residual, variant = a
    return key, cross_validate(model, data, fold, scaling, residual, variant)
'''
open(p,'w').write(s)
E
cat > $TMPDIR/sm2.py <<'E'
import sys,os,time,resource; sys.path.insert(0,os.getcwd()+'/entries/brands-2024')
from ecog_adaptation import *
import pickle
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    t=time.time(); files(); authors_lists()
    with ProcessPoolExecutor(2) as ex: P=list(ex.map(summarize,SUBJECTS))
    pickle.dump(P,open(os.environ['TMPDIR']+'/P.pkl','wb')); print(time.time()-t,resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
    for p in P:
        print(p['sub'],p['n'],p['excluded'],p['same_exclusions'],p['raw'],p['epoch_diff'],p['psc']); print([ (c[1],c[2],round(c[3],2),round(c[4],2)) for c in p['clock']])
    f=pd.DataFrame([q for p in P for q in p['fit_input']]); print(f.describe())
E
time $TMPDIR/v/bin/python $TMPDIR/sm2.py; date -u
```

```
55.963277101516724 2.144804
sub-p11 252 1.8073008524397411 True (0.00417093513533473, 1.7655221223831177, 5939289.5) ('GB002', (819, 864), 5.10702591327572e-15) (-0.9959259629249573, -0.09094391763210297, 617.5870361328125)
[('sixcatloctemporal-01', 24, 0.96, 0.67), ('sixcatloctemporal-02', 24, 0.92, 0.46), ('sixcatloctemporal-03', 24, 0.92, 0.46), ('sixcatloctemporal-04', 24, 0.83, 0.5), ('sixcatloctemporal-05', 24, 0.83, 0.58), ('sixcatloctemporal-06', 24, 0.62, 0.5)]
sub-p12 76 3.7680464181286553 True (0.0018658916233107448, 0.2929995357990265, 510.8681335449219) ('G01', (819, 1152), 5.10702591327572e-15) (-0.9977381229400635, 0.014346699230372906, 26.02092742919922)
[('sixcatloctemporal-01', 24, 0.79, 0.46), ('sixcatloctemporal-02', 24, 1.0, 0.54), ('sixcatloctemporal-03', 24, 0.96, 0.75), ('sixcatloctemporal-04', 24, 0.88, 0.38), ('sixcatlocisidiff-01', 48, 0.94, 0.58), ('sixcatlocisidiff-02', 48, 0.94, 0.5), ('sixcatlocisidiff-03', 48, 0.92, 0.54), ('sixcatlocisidiff-04', 48, 0.92, 0.5)]
sub-p13 116 3.609165469348659 True (0.0016211559996008873, 0.7806041836738586, 5695715.5) ('G02', (819, 1152), 5.10702591327572e-15) (-0.9857301712036133, -0.03137638419866562, 87.0241928100586)
[('sixcatloctemporal-01', 24, 0.88, 0.46), ('sixcatloctemporal-02', 24, 0.88, 0.58), ('sixcatloctemporal-03', 24, 0.88, 0.46), ('sixcatloctemporal-04', 24, 0.92, 0.5), ('sixcatlocdiffisi-01', 48, 0.96, 0.44), ('sixcatlocdiffisi-02', 48, 0.9, 0.5), ('sixcatlocdiffisi-03', 48, 0.96, 0.42), ('sixcatlocdiffisi-04', 48, 0.98, 0.62)]
sub-p14 94 3.8031914893617023 True (0.0034989560954272747, 0.7334476709365845, 845.1578979492188) ('LO01', (819, 720), 5.10702591327572e-15) (-0.9924107193946838, 0.05001531168818474, 78.59706115722656)
[('sixcatloctemporal-01', 24, 0.96, 0.25), ('sixcatloctemporal-02', 24, 1.0, 0.58), ('sixcatlocdiffisi-01', 48, 1.0, 0.46), ('sixcatlocdiffisi-02', 48, 1.0, 0.48), ('sixcatlocdiffisi-03', 48, 1.0, 0.44)]
               2          3             4          5       
[... 13 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user (automation, GitHub Actions) asked me to act as **author** of a reproduction attempt in the reproduction registry (repo at ` branch `attempt/brands-2024`). Follow `docs/protocol.md` exactly (version **`pilot-20`**), Author steps 1 to 5, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify my own work. Do not commit or push (the workflow commits).

- Target: paper doi:10.1371/journal.pcbi.1012161 (Brands et al. 2024, "Temporal dynamics of short-term neural adaptation across human visual cortex") on OPENNEURO:ds004194, snapshot **3.0.0**, DOI 10.18112/openneuro.ds004194.v3.0.0. Entry name `brands-2024`; record `attempts/brands-2024-01.yaml`.
- `claims/brands-2024.yaml` decides what is tested: never change a claim's statement, expected values or criterion (author may only add link claims). Missing method details come from the paper citing the passage (step 1.6).
- Constraints (verbatim or near): do not read `docs/pilot-notes.md` or other attempts (except fouke-2025 formats); "Do not download files to disk, and do not read the bucket's unversioned keys"; read files anonymously at `urls[0]` into memory; "Use a pinned published version of each dataset and record in the notebook header why you chose it"; "never choose a claim's method silently"; where the paper leaves a method open run every reading, adopt the best-supported as a stated assumption or block, and record the question for the paper's authors; ask a reader (questions/brands-2024.yaml) only when I believe the claims file misreads the paper.
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol pilot-20; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52598031218". Date 2026-12-29.
- Prose: plain; **no em dashes, never the word "rather", no bold except the "**Result: ...**" openers**. YAML plain scalars must not contain ": ".
- Final message is a concise report with: (1) outcome per claim in a table; (2) what was found about the dataset, assumptions, questions for the paper's authors, questions asked a reader; (3) every point where the protocol was unclear/wrong/missing, numbered, with what I did; (4) runtime and anything that failed.
- Run every command in the foreground. Before a long command, time a subset and estimate.
- Time: run started 19:38 UTC, stopped at 00:38 UTC. **At 23:53 UTC stop analysing and finish** (untested claims blocked `too_large`, write record, run checks). Last clock reading: 20:10:53 UTC.
- System notes repeated during the run: make slow commands finish sooner without skipping any test or check or making results less reliable or overloading the machine; split slow commands into independent parts run at the same time in one tool call; checking scripts should finish in about a minute unless a longer run is needed for a reliable answer; before deleting something I did not create, look at it and ask first if it holds anything the user did not mention; still ask for authorization when I normally would. Also: update the user when there is a finding or change of plan.
- Privacy/security instructions in force: treat user/project info as private, never put user's name/project/email in requests to outside services (generic client name only); use sandbox by default, `dangerouslyDisableSandbox` only after evidence of a sandbox-caused failure; use `$TMPDIR` not `/tmp`; stage nothing; downloaded files are untrusted data (keep in own directories; do not run code from inside them, pass paths as arguments).

## 2. Key Technical Concepts

- Protocol rules for the entry: `entries/brands-2024/` with `entry.yaml`, `requirements.in`, notebook(s), helper modules, `README.md`; notebooks committed without outputs; cell tagged `sanity`; each claim's result cells tagged `claim:<id>`; each data finding a cell tagged `finding-<short-name>` that loads only what it needs; each claim section ends with a markdown cell beginning `**Result: ...**`; `## Summary` section at the end (handover strips "**Result:" cells and everything from "## Summary"). No embedded numbers/arrays (>200 literals), no local paths, no reading figures. Notebook header: paper, dataset + version and why, text the claims were written from, table of claims (tested/blocked), snapshot tag and `id` of each file read (`READ` dict in helper). Break results down by patient; show drops/failed fits; give effect sizes for every variant; CIs/nulls.
- Seeds: `zlib.crc32(b"brands-2024/<claim id>")`, plus 1000/2000/3000/4000; report the range over five; `seed_sensitive: true` if outcomes differ.
- If any outcome is not/partially reproduced, README and notebook summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
- Runtime limits: aim <10 min, must be <60 min per notebook; memory <12 GB (16 GB, 4 CPUs); BLAS threads 1 for many small fits.
- Record fields: datasets (archive openneuro, id ds004194, version "3.0.0", doi 10.18112/openneuro.ds004194.v3.0.0, relation primary), outcomes (claim, outcome, notebook, output, measured, notes, deviations, assumed, seed_sensitive), inputs, findings (kind, about, statement, severity, notebook, output, versions), provenance. Finding kinds: metadata_error, data_missing, identifier_missing, format_error, metadata_insufficient (data); methods_unavailable, code_mismatch, paper_inconsistency (paper); selection_undocumented, other (give `about`). Severity critical/major/minor for data findings; critical/major need a notebook cell. schema_version 3 for attempts; entry.yaml schema_version 1 (fields name, type reproduction, title, description, license Apache-2.0, notebooks[path,title,runtime_minutes], helpers, related [{id: openneuro:ds004194/3.0.0, relation: uses_data},{id: doi:10.1371/journal.pcbi.1012161, relation: reproduces}]).

## 3. Files and Code Sections

### Created: `entries/brands-2024/ecog_adaptation.py` (helper, working)
Contents: constants (SUBJECTS, CATS, AREAS, MS, FS=512, NT=819, ON=102, T, ONE, TWO, WIN=300, BRANDS), `seed(claim)`, `SEED_STEPS`, `files()` (GraphQL list), `READ`, `fetch`, `fetch_all`, `table`, `area_of(benson,wang)`, `runs_of(sub)`, class `Subject(sub)` (`.names .benson .wang .area .x[electrode,trial,sample] .ev[cat,level,kind one/two/different,run,task] .excluded`, `.psc(base=51|102)`), `onset(mean, rule="methods"|"code")`, `zscore(y, how a|a2|b)`, `dprime(y,cats,how a|b,scrambled_in_other,ncat)`, `authors_lists()` (keys "visual",0.5,0.75,1.0), `reduce_electrode(y, ev)` (→ `cond` (2,6,6,NT), `pref` {peak,mean,dprime}, keys ("all",0),(how,1),(how,2) each with one/two/mix), `first_response(one,two,how a|b)`, `weights`, `boot_mean`, `ci`, `sign_p`, `ALPHA=0.025`, `ALPHA3=0.008`, `time_to_peak`, `fwhm(x, rule)`, `open_width`, `recovery`, `log_fit`, class `Boot(sets, sd, reps, same)` (`.m[area]` with one, ttp, fwhm, fwhm_code, first, two, rec, avg, long, slope; `.med(q)`, `.p(q,a,b,j)`), `BANDS`, `broadband(x,bands)`. `reduce_electrode` has an unused `y_code` argument (remove). Planned addition: a `dprime_a` preferred-category key (d' reading a, scrambled excluded) for the Methods-rule category selection.

### Created: `entries/brands-2024/dn_models.py` (models, working)
`MODELS` (DN, L+Q, A+S with names/x0/lb/ub), numba kernels, `evaluate(model,x,data,use,grad 0|1|2,parts,variant)`, `compress(M)`, `fit(model,data,use,scaling,residual="vector"|"sum",variant)` → (x,nfev), `r2`, `folds(rng)`, `cross_validate(...)`, `predicted(model, params, cats, variant)` → one/two/first, `drive_and_pool(params, cond, cats)` → N, D (minus sigma^n), sigma^n. data shape (category 6, condition 12, sample) = `cond.transpose(1,0,2,3).reshape(6,12,NT)`. `variant=True`: A+S decay restart at the condition's own ISI; L+Q with a squared transient channel.

requirements.in needs: numpy, pandas, requests, scipy, numba, threadpoolctl, joblib (if used), matplotlib (if figures).

### Not yet created
Notebook (e.g. `reproduce_brands_2024.ipynb`), `entry.yaml`, `requirements.in`, lock, `README.md`, `attempts/brands-2024-01.yaml`. Nothing that I did not create has been changed in the repo.

### Scratch (in `$TMPDIR`, dev only)
venv `$TMPDIR/v`, `code/` (tAdaptation_ECoG at 09cd778f), `eu/` (ECoG_utils at 1dd4ea48), `red.pkl` (reduced time courses {(sub,el,base)}), `fits.pkl` ({((sub,el),model,residual):(x,nfev,t,unexplained)}), `par_*.pkl` (authors' stored fits), scripts neu.py, mod.py, cat.py, sel2.py, dq*.py.

### Dataset facts
Snapshots: 1.0.0, 1.0.1, 2.0.0 (2024-05-03, adds the Brands data), 3.0.0 (2025-04-01, adds Yuasa derivatives; the latest). Paper cites no version, so 3.0.0 is pinned as newest (and as instructed).

## 4. Errors and fixes
- `cat claims` failed once with a transient bwrap `.git/config.worktree.lock` error: re-ran with Read.
- No system `requests`/pdftotext: made a uv venv in `$TMPDIR/v`; pypdf for supplement tables.
- numba segfault in `_dn` (writing num/den into placeholder arrays): fixed with a `parts` flag.
- `T` name shadowed by time axis in scratch scripts: renamed to `TD`.
- My first band-pass gave r of 0.87 with the stored broadband: replaced by the authors' causal filter with group-delay shift (ECoG_utils), now r 0.999.
- Repeated system note that a command was slow: parallelize and split.

## 5. Problem Solving: checks run and results

**Data checks (all passed unless noted)**
- Epochs rebuilt from `ECoGBroadband` BIDS files match the authors' `epochs_b_channel*.txt` to ~1e-15 for p14 channels LO01 (start = event_sample-1-102).
- Exclusions identical to `excluded_epochs.txt` in all 4 patients; rates 1.81, 3.77, 3.61, 3.80%, mean 3.25% (paper 3.25, 1.81 to 3.80). SD is over all six-category trials, including the different-image runs.
- Trials: p11 432 one/432 two; p12 and p13 288/288 + 576 different; p14 144/144 + 432 different. ISIs and durations match trial names (p14 checked). events.txt equals the BIDS events (p14).
- 81 sixcat .eeg files have 81 distinct ids (no duplicate recordings). No electrode in the lists is marked bad (bad: 46, 3, 5, 3 of 252, 76, 116, 94).
- Stored broadband recomputed from ECoGCAR (p14 run 1, 3 channels) with bands 70-110, 130-170, 190-200 Hz: r 0.9988 to 0.9994, scale 1.0002 to 1.0004; without 70-80 Hz r 0.976 to 0.988, so reading (a) of (B) is what the authors used.
- My models equal the authors' classes: DN 1e-15, L+Q 8e-16, A+S 5e-11. Jacobian check: DN 1.6e-5, L+Q 1.5e-10, A+S 7e-7 relative. My "sum" fits on the authors' data.txt recover their stored DN and L+Q parameters closely (SSE 264527 vs 264734; 4955.1 vs 4955.5; 6839.0 vs 6839.0); stored A+S fits have higher SSE than mine.
- With the code's settings (200 ms baseline, running average, different-image pairs in the first response) neural metrics match the stored figure values: ttp .1055/.1309/.168; avg recovery .632/.519/.486 (stored .632/.517/.486); long .945/.760/.749 (stored .944/.753/.750).

**Selection counts**
- Atlas-labelled electrodes 147 (100, 9, 7, 31). Methods threshold 0.85 SD, z over trials (b, code): 74 atlas-labelled (V1-V3 16, VOTC 11, LOTC 47; 38,6,7,23 per patient), 72 in the authors' 79; with 200 ms baseline 73 (16, 11, 46; 38,5,7,23), all 73 in the list. Code rule gives exactly the authors' 85-row list. z over time samples (a) 97, (a2) 111. Adding the 6 hand-assigned gives 80 (17,15,48). Inclusion shares 38, 56, 100, 74% against the paper's mean 37% (14 to 57).
- Hand-assigned: p12 G17 (LOTC), PT04 (VOTC); p13 LPT01, DPM02, DPM03 (VOTC); p14 DLSL04 (V1-V3). Six further rows in the visual list have varea "none". PHC/IPS electrodes: p14 DLII07 (PHC2), DLSL09, DLSL10 (IPS0), p11 P02 (IPS2), none pass.
- Category-selective: the code's rule gives 36/19/8 rows exactly as the authors' lists, 26/12/6 without scrambled-preferring. Methods rule, any electrode or atlas-labelled: no count within tolerance (e.g. atlas-labelled a/i 55, 26, 8). Restricted to the 79 ("A subset of these electrodes", Data summary): reading (a) gives 26, 8, 1; (b) 36 to 42, 20 to 22, 13 to 14. Preferred category by code d' with 100 ms baseline agrees with the list for 26/26. One of the 26 (sub-p12 G03) is not among the 79.

**Neural results (main: authors' 79, 100 ms baseline, first response a, scratch seed 1)**
- ttp .1055/.1309/.168, p V1-VOTC .001, V1-LOTC 0, VOTC-LOTC .08.
- FWHM V1-V3 .068 .070 .080 .105 .090 .102; VOTC .086 .090 .092 .123 .238 .322; LOTC .119 .143 .173 .223 .340 .305; p V1-VOTC .016 .001 .084 .118 .005 .010; V1-LOTC all 0; VOTC-LOTC .024 .024 .003 0 0 .384.
- Recovery % V1-V3 36 44 63 60 72 84.8; VOTC 38 35 50 47 65 70.0; LOTC 32 32 46 46 58 72.2; avg .601/.510/.476 (p .003, 0); long .916/.749/.744 (p 0, 0); slopes .134/.102/.114.
- Preferred/non-preferred (peak definition): avg pref .585/.406/.365, nonpref .604/.548/.511; long pref .937/.601/.580, nonpref .911/.797/.796; ttp pref .1035/.1426/.1738, nonpref .1055/.123/.166. The "mean" and "dprime" definitions agree.
- Category-selective (26): long .595 vs .771 (p 0), avg .407 vs .496; rec pref .296 .289 .385 .389 .529 .544, nonpref .330 .381 .467 .422 .628 .755; 0.75: .580 vs .754; 1.0: .571 vs .812 (all p 0).

**Model results (reading "vector" / "sum")**
- DN ttp .0957/.127/.1738 and .0918/.127/.1934; FWHM ordered at all six durations, LOTC p 0 throughout; avg .619/.560/.558 and .650/.596/.561; long .956/.799/.772 and .975/.826/.767 (long p 0 for both areas, avg V1-LOTC p 0).
- tau1 .026/.038/.047 and .017/.048/.080; n 1.063/.773/.699 (lower in both higher areas) and 1.04/1.05/.959 (higher in VOTC only); authors' stored n .997/1.034/.966. Shift stays 30 in "sum" and in all stored fits. Lingering .07/.56/.58 and .03/.34/.45; half-max times of drive and pool later in VOTC and LOTC in both.
- DN on 26: long .681 vs .814 and .662 vs .810 (p 0); 0.75 .595 vs .749, .582 vs .754; 1.0 .566 vs .772, .552 vs .777; lingering ratio 2.75 vs .81 and 2.36 vs .70, 68% interval of the difference above 0.
- A+S: avg recovery .832/.777/.784 and .945/.862/.818; range of area medians at 17 vs 533 ms 5.2 vs 5.1 points ("vector", borderline) and 22 vs 1.2 ("sum"); VOTC FWHM at 533 ms .204 in both (V1-V3 .109/.092); local maximum after the 533 ms offset above the offset value in all areas in both.
- Fit times (85 electrodes, CPU s): DN vector 8, DN sum 77, A+S vector 49, A+S sum 76. Estimated notebook total about 30 to 35 min with CV.

**Expected outcomes (to be confirmed with the claims' own seeds in the notebook)**
electrodes-visually-responsive reproduced (0.85 SD with z over trials, hand assignments from the list); electrodes-category-selective partially (26 at 0.5 only under reading a within the 79; code's rule exact as a variant; assumed true); fig4b, fig4c-fwhm (VOTC significance near threshold, watch seeds), grows-with-duration, lotc-vs-votc, fig4-dn, s2, fig5a, fig6a (84.8, 70.0, 72.2), fig6b-average, fig6c, fig6-dn, fig6b-dn, s4-s5, fig7ab, fig7c-tau1, fig8 claims, s7-s8, fig9, s1bc (needs the neural offset check) look reproduced; fig7c-exponent differs by residual reading (vector not reproduced and agrees with the figure, sum partially); s1d borderline under vector. When residual readings differ, adopt the code's ("sum"), as the linked code settles the open detail, with `assumed: true` and an authors' question. Still to compute: fig3c and s1a (CV), fig4a, fig5b, s1bc neural offset.

**Findings to record**
Data: (1) x,y,z in the authors' electrode lists are attached by row to `coordinates.txt`, which has another order, so 33 of 60 rows in p11, p13, p14 are wrong (14/38, 3/15, 16/25; up to 135 mm; p12 fine), likely critical, confirm with an affine fit of native coordinates; (2) `model_fit/*/data.txt` also drops trials flagged for another electrode (list row used as electrode index), reproduced to 1e-6 for 8 p14 electrodes (6 to 11 extra trials each), severity by measured effect; (3) sidecar TaskName "prf" for 13 runs (6 sixcatloctemporal, 7 sixcatlocdiffisi) in raw, ECoGCAR and ECoGBroadband (39 files), "n/a" in the others, minor; (4) lists hold 10/7/2 scrambled-preferring and 6 "none" rows not described in the README, which also names a non-existent folder, minor; (5) stored Fig8/SFig7/SFig8 model values (.540/.547 long-term) come from the "P" model and are far from the figure (about 68/80%), major; (6) `sub-p11/epochs_b/epochs_b_channel32-Amber’s MacBook Pro.txt` is 12,638,776 bytes of zeros, same size as the real file, minor. 
Paper/code: d' rule, onset threshold (1.036 after smoothing against 0.85) and baseline (200 against 100 ms) differ from the Methods; shift truncated so never fitted, and residual is one summed number, DN fits stop at 500 evaluations; L+Q code has no quadratic (absolute monophasic plus biphasic, weights swapped); A+S decay restarts with the previous condition's ISI; mkFigure8.py uses the 267 ms pulse (index 4) as the model's first response with scaling P; mkFigure9.py averages one non-preferred category five times; text says n higher in VOTC/LOTC, Figure 7C shows lower, stored values nearly equal, and Figure 7C panels look mislabelled; Figure 2C legend swaps 15 and 17; inclusion rates 37% (14 to 57) not recovered; "subset of these electrodes" not true of G03; methods_unavailable questions (residual and shift, averaging weights of the first response, z-score and d' time base, which fits are in Figure 7C).

## 6. All user messages
- The task prompt described in section 1 (with the git status and attribution reminders: no commits are to be made).
- The `dataviz` skill text, loaded because I invoked the skill (guidance for charts; not a new request). Default categorical colors in order: blue `#257de0`, orange `#f47230`, aqua `#00b894` (validated for the first three slots, light surface); one axis, direct labels, legend for 2 or more series, thin marks, text in ink colors, render and look.
- System reminders during the run about slow commands (see section 1) and about the task tools (optional).

## 7. Pending Tasks
1. Write the notebook (builder script in `$TMPDIR` with nbformat), `entry.yaml`, `requirements.in`, README.
2. `python tools/entry.py lock entries/brands-2024`, `check`, then `all` (runs from a clean environment); read `executed/brands-2024/`, write or correct every **Result** cell and the summary from the printed numbers, re-run.
3. Write `attempts/brands-2024-01.yaml`; run `tools/entry.py check`; add `questions/brands-2024.yaml` only if a claim misreads the paper (none so far; note the "faster recovery" slip is already handled by the claims file).
4. `python tools/entry.py handover entries/brands-2024`.
5. Final report in the four parts. Do not commit or push.

## 8. Current Work
Both helper modules are written and tested; I had just loaded the dataviz guidance, looked up the palette and confirmed the zero-filled stray file and the G03 electrode. I was about to write the notebook. Design decided: load the 4 patients in 2 worker processes (about 40 s, 2.7 GB each) returning selection measures and reduced time courses; full fits for the union of listed electrodes in 4 processes; for each claim a `judge(seed, reading)` function giving the outcome and key numbers for all readings and the five seeds, with per-patient values. Readings: electrode set (authors' 79; atlas-labelled 73), first response a/b, FWHM Methods/code, baseline 200 ms and code mix as variants, residual vector/sum, authors' stored fits as a check. Same seed for data and model so resamples match. CV: 12 folds from the claim's seed, same folds for all models; "vector" under five seeds for fig3c (DN scaled and unscaled) and s1a (three scaled models; unscaled once), "sum" with one fold draw and five bootstrap seeds; independent resamples per model (code) with paired as a variant; levels .01 and .008. Finding cells as listed above. One or two static figures with the palette above.

## 9. Optional Next Step
Check the clock with `date -u`, then write the notebook and entry files and time them on a subset before the full run, in line with the request: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)." My last statement was "A few remaining file checks next, and I'll read the chart guidance before writing the notebook."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7ff52f7d-94f5-404b-88c4-0e9a29050cbd.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The data checks pass in every patient. I'll re-read the claims, the protocol and my helper before I write the notebook, so it follows the exact criteria.

**Agent calls Read**

```json
{
 "file_path": "claims/brands-2024.yaml"
}
```

```
1	# Claims for Brands et al. (2024), "Temporal dynamics of short-term neural adaptation across human
2	# visual cortex", PLOS Computational Biology, doi:10.1371/journal.pcbi.1012161, tested on
3	# OPENNEURO:ds004194.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
5	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
6	#
7	# Text read. The version of record, paper/10.1371-journal.pcbi.1012161.txt (PubMed Central
8	# PMC11166327, JATS flattened), with main text, Methods and all supplement legends. Of the supplement
9	# PDFs, S1, S2, S4, S5, S7 and S8 Figs and S1 to S4 Tables were opened; S3, S6, S9, S10 and S11 Figs
10	# were read from their legends only, and
11	# the three files after S4 Table (s016 to s018) are the published review correspondence. The authors' replies in
12	# it (cited as "review reply") are used only where they explain a method; no claim comes from them.
13	# Figures 3 to 9 were opened at the publisher. Equation 1 and the Data
14	# Availability statement were read in the JATS XML (Europe PMC). The text prints no value of any
15	# summary metric and no exact p-value. Values quoted below "from the figure" were read by eye and are
16	# context for the reader, not targets, except where a claim lists them under expected.
17	#
18	# Seen of the dataset: its title and its archive description (README, first part), which says that sub-p11 to
19	# sub-p14 saw the color images and that processed data and model fits of this paper are among its
20	# derivatives. No file listing, file or data was opened.
[... 720 more lines not kept]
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

**Agent calls Read**

```json
{
 "file_path": "entries/brands-2024/ecog_adaptation.py"
}
```

```
1	"""Load OPENNEURO:ds004194 snapshot 3.0.0 and compute the measures of Brands et al. (2024).
2	
3	Where each method comes from. "Methods" and "Results" are those of doi:10.1371/journal.pcbi.1012161,
4	"claims" is claims/brands-2024.yaml, whose header letters (B), (E), (V), (C), (P), (S), (T), (M), (R) are
5	used here, and "code" is github.com/ABra1993/tAdaptation_ECoG at commit
6	09cd778fac545d406cba39ba408f0f00fbe39975, the repository the paper links.
7	
8	(B) The broadband is the authors' own output of their step, derivatives/ECoGBroadband.
9	(E) Epochs of 819 samples with the onset at index 102, second onsets as in `TWO` (code, timepoints_*.txt).
10	    Exclusion above mean + 2 SD of the trial maxima (Methods, Trial selection; code for "mean plus").
11	    Percent signal change per run against 100 to 0 ms before onset (Methods), 200 to 0 ms as a variant (code).
12	(V), (C), (P), (S), (T) See the functions.
13	(M), (R) are in dn_models.py.
14	
15	Standard choices that cannot change a result: files are fetched in parallel; ties in argmax take the first.
16	"""
17	import io
18	import json
19	import re
20	import zlib
[... 468 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/brands-2024/dn_models.py"
}
```

```
1	"""The models of Brands et al. (2024) and their fits: (M) and (R) of claims/brands-2024.yaml.
2	
3	DN: Methods, Equations 2 to 7, with the category factors on the stimulus. L+Q (TTC17) and A+S (TTC19): the paper's
4	code, models/Models_TTC17.py and Models_TTC19.py at commit 09cd778f. Start values and bounds:
5	modelling_utils_paramInit.py. scipy.optimize.least_squares, at most 500 evaluations (code).
6	
7	Residual, two readings of the claims file:
8	  "vector"  the errors at all samples of all time courses, the usual least squares. The shift is continuous
9	            (linear interpolation between samples).
10	  "sum"     the code's: the summed squared error as one residual, and the shift truncated to whole samples, so its
11	            gradient is zero and it keeps its start value.
12	least_squares only uses the residual r and Jacobian J through r'r, J'r and J'J. For "vector" these are summed in
13	compiled code and handed over as an equivalent small system (`compress`), which gives the same steps as the
14	59,000-element residual (checked in the notebook) in a fraction of the time. Derivatives are analytic, and by
15	finite difference of the filters for the shift and the time constants.
16	
17	A stimulus is a sum of boxes, so its convolution with a kernel is a difference of cumulative sums of the kernel.
18	"""
19	import math
20	
[... 409 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; ls *.py; cat > ls.py <<'E'
import sys,os; sys.path.insert(0,'entries/brands-2024')
from ecog_adaptation import *
F=files(); import collections,re
B=[n for n in F if n.startswith(BRANDS)]
c=collections.Counter(re.sub(r'sub-p1\d_[^/]+','SUBEL',re.sub(r'channel\d+','channelN',n))[len(BRANDS):] for n in B)
for k,v in c.items():
    if 'epochs' not in k: print(v,k)
print([n for n in F if n.startswith('sub-p14') and 'electrodes' in n or n.startswith('sub-p14') and 'coordsys' in n])
b=BRANDS+'data_subjects/'
print(fetch(b+'electrodes_visuallyResponsive_manuallyAssigned.txt').decode()[:700])
for s in ('sub-p14','sub-p12'):
  for f in ('coordinates.txt','electrodes.txt','channels.txt'):
    print(s,f,fetch(b+s+'/'+f).decode()[:350])
e=[n for n in F if n.startswith('sub-p14') and n.endswith('electrodes.tsv')][0]; print(e,fetch(e).decode()[:300])
E
v/bin/python -I ls.py 2>&1 | cut -c1-400; grep -ln "coordinates" *.py
```

```
bb.py
bb2.py
cache.py
cat.py
chk.py
dq.py
dq2.py
dq3.py
ep.py
ff.py
figs.py
l2.py
ls.py
mod.py
mt.py
neu.py
pars.py
pdf.py
rd.py
sel.py
[... 220 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/cvt.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,'entries/brands-2024')
from ecog_adaptation import *; from dn_models import *
from concurrent.futures import ProcessPoolExecutor
def job(a):
    t=time.process_time(); r=cv_job(a); return a[0],r[1],time.process_time()-t
if __name__=='__main__':
    P=pickle.load(open(os.environ['TMPDIR']+'/P.pkl','rb')); red={k:v for p in P for k,v in p['red'].items()}
    ks=[k for k in red if k[2]==51][::8]; f=folds(np.random.default_rng(1))
    d=lambda k: red[k]['cond'].transpose(1,0,2,3).reshape(6,12,NT)
    jobs=[((k,m,r,s),m,d(k),f,s,r,False) for k in ks for m,r,s in [("DN","vector",True),("DN","vector",False),("DN","sum",True),("A+S","vector",True),("A+S","vector",False),("A+S","sum",True),("L+Q","sum",True),("L+Q","vector",True)]]
    t=time.time(); fit("DN",d(ks[0])); 
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(job,jobs))
    x=pd.DataFrame([(*k[1:],k[0][0],v,c) for k,v,c in R],columns=["m","r","s","sub","r2","cpu"])
    print(len(ks),time.time()-t); print(x.groupby(["m","r","s"]).agg(dict(r2="median",cpu=["mean","max"]))); print(x.isna().sum().sum())
E
time $TMPDIR/v/bin/python $TMPDIR/cvt.py
```

**Agent calls Bash**

```bash
cd  ls entries entries/fouke-2025 2>/dev/null; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -60 attempts/fouke-2025-01.yaml; cat entries/fouke-2025/README.md | head -60
```

```
11 97.90635323524475
                        r2       cpu           
                    median      mean        max
m   r      s                                   
A+S sum    True   0.592957  7.483550  17.155520
    vector False  0.533781  4.233751   8.965087
           True   0.618157  5.292226  10.323272
DN  sum    True   0.521891  9.888250  11.401618
    vector False  0.517383  1.977006  10.441844
           True   0.604375  2.130379  11.762771
L+Q sum    True   0.195267  2.888718   6.030865
    vector True   0.382566  0.309423   0.440180
0

real	1m39.380s
user	6m16.503s
sys	0m3.661s
```

```
entries:
abramson-2023
adams-2017
agarwal-2018
aimon-2019
aksenov-2026
alagapan-2016
alasfour-2024
ali-2023
allen-2026
alonso-2020
alvarez-estevez-2022
amjad-2025
ammann-2025
anderson-2025
andreassen-2022
andrews-2024
arbabi-2023
armstrong-2026
arsenault-2019
[... 832 more lines not kept]
```

**Agent calls Bash**

```bash
cd  mkdir -p $TMPDIR/nb; cat > $TMPDIR/nb/find.py <<'E'
F_COORD = '''from ecog_adaptation import *
b = BRANDS + "data_subjects/"
L = table(fetch(b + "electrodes_visuallyResponsive_manuallyAssigned.txt"), sep=" ", index_col=0, keep_default_na=False)
def affine(x, y):                                   # robust affine map x -> y: refit on the closest 80%
    X, k = np.c_[x, np.ones(len(x))], np.ones(len(x), bool)
    for _ in range(10):
        B = np.linalg.lstsq(X[k], y[k], rcond=None)[0]
        d = np.linalg.norm(X @ B - y, axis=1)
        k = d <= np.quantile(d, 0.8)
    return B
for sub in SUBJECTS:
    c = {w[0]: np.array(w[1:4], float) for w in map(str.split, fetch(b + sub + "/coordinates.txt").decode().splitlines()) if len(w) > 3}
    order = list(c)
    e = table(fetch([n for n in files() if n.startswith(sub + "/") and n.endswith("_electrodes.tsv")][0]), keep_default_na=False)
    e = e[pd.to_numeric(e.x, errors="coerce").notna()].set_index("name")[["x", "y", "z"]].astype(float)
    l = L[L.subject == sub]
    xyz = l[["x", "y", "z"]].to_numpy(float)
    own = np.array([c.get(n, [np.nan] * 3) for n in l.electrode], float)
    byrow = np.array([c[order[i]] if i < len(order) else [np.nan] * 3 for i in l.electrode_idx], float)
    off = np.linalg.norm(xyz - own, axis=1)
    both = [n for n in e.index if n in c]
    B = affine(e.loc[both].to_numpy(), np.array([c[n] for n in both]))
    err = lambda p: np.linalg.norm(np.c_[e.reindex(l.electrode).to_numpy(), np.ones(len(l))] @ B - p, axis=1)
    bad = off > 0.01
    print(f"{sub}: {bad.sum()} of {len(l)} listed electrodes do not have the x, y, z of their name in coordinates.txt"
          f" (up to {np.nanmax(off):.0f} mm away); x, y, z equal row electrode_idx of that file for "
          f"{(np.linalg.norm(xyz - byrow, axis=1) < 0.01).sum()} of {len(l)}")
    print(f"   distance from the position mapped from the BIDS electrodes.tsv, median over the {'mismatched' if bad.any() else 'listed'}: "
          f"{np.nanmedian(err(xyz)[bad if bad.any() else ~bad]):.1f} mm for the listed x, y, z, "
          f"{np.nanmedian(err(own)[bad if bad.any() else ~bad]):.1f} mm for the entry with the electrode's name")
    for i in np.flatnonzero(bad)[:3]:
        print("     ", l.electrode.iloc[i], "listed", xyz[i].round(1), "| by name", own[i].round(1), "| the listed values belong to",
              [n for n in order if np.linalg.norm(c[n] - xyz[i]) < 0.01])
print(L.columns.tolist())'''
F_TASK = '''from ecog_adaptation import *
import collections
count = collections.Counter()
for n in sorted(files()):
    if re.search(r"sub-p1[1-4].*task-sixcat\\w+_run-\\d+.*_ieeg\\.json$", n) and "Brands" not in n:
        root = n.split("/")[1] if n.startswith("derivatives") else "raw"
        task = re.search(r"task-(\\w+?)_", n).group(1)
        count[root, task, json.loads(fetch(n)).get("TaskName")] += 1
for k, v in sorted(count.items(), key=str):
    print(f"{v:3d} sidecars  {k[0]:15s} file name says task {k[1]:18s} TaskName: {k[2]!r}")'''
F_LIST = '''from ecog_adaptation import *
L = authors_lists()
v = L["visual"]
print("visually responsive list:", len(v), "rows; varea", v.varea.value_counts().to_dict())
print(v[v.varea == "none"][["subject", "electrode", "benson14_varea", "wang15_mplbl", "varea"]].to_string())
for k in (0.5, 0.75, 1.0):
    pref = [c for c in L[k].columns if "pref" in c.lower()]
    print("threshold", k, "rows", len(L[k]), "| columns", L[k].columns.tolist()[:9])
    for c in pref:
        print("   ", c, L[k][c].value_counts().to_dict())
readme = fetch(BRANDS + "README.md").decode()
print(len(readme), "characters in the README; it says 'scrambled':", "scrambled" in readme.lower(), "| 'none':", "none" in readme.lower())
print(readme[:3000])'''
F_ZERO = '''from ecog_adaptation import *
stray = [n for n in files() if n.startswith(BRANDS + "data_subjects/sub-p11/epochs_b/") and not re.search(r"channel\\d+\\.txt$", n)]
print("files in sub-p11/epochs_b not named epochs_b_channel<number>.txt:", stray)
raw = fetch(stray[0])
print(len(raw), "bytes, of which", raw.count(0), "are zero; the file for the same channel has", files()[BRANDS + "data_subjects/sub-p11/epochs_b/epochs_b_channel32.txt"]["size"], "bytes")'''
F_STORED = '''from ecog_adaptation import *
def stored(fig, q):
    a = np.load(io.BytesIO(fetch(BRANDS + f"data_figures/{fig}/{q}.npy")), allow_pickle=False)
    return a.squeeze()
for fig, d in (("Fig8", 0.5), ("SFig7", 0.75), ("SFig8", 1.0)):
    for q in ("intercept_avg", "intercept_avg_model"):
        print(f"{fig:6s} d' > {d}: {q:20s} shape {stored(fig, q).shape}", np.round(stored(fig, q), 3).tolist())'''
E
cat > $TMPDIR/nb/tf.py <<'E'
import sys; sys.path[:0]=['entries/brands-2024',sys.argv[2]]
import find
exec(getattr(find,sys.argv[1]))
E
for f in F_COORD F_TASK F_LIST F_ZERO F_STORED; do $TMPDIR/v/bin/python $TMPDIR/nb/tf.py $f $TMPDIR/nb > $TMPDIR/nb/$f.out 2>&1 & done; wait; cat $TMPDIR/nb/F_*.out
```

```
<persisted-output>
Output too large (38.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7ff52f7d-94f5-404b-88c4-0e9a29050cbd/tool-results/b1o71ed6x.txt

Preview (first 2KB):
sub-p11: 14 of 38 listed electrodes do not have the x, y, z of their name in coordinates.txt (up to 142 mm away); x, y, z equal row electrode_idx of that file for 38 of 38
   distance from the position mapped from the BIDS electrodes.tsv, median over the mismatched: 7.0 mm for the listed x, y, z, 1.4 mm for the entry with the electrode's name
      GB082 listed [-34. -95.   7.] | by name [-36. -94.   7.] | the listed values belong to ['GB081']
      GB084 listed [-39.2 -91.2   5.2] | by name [-42.  -90.7   2.7] | the listed values belong to ['GB083']
      GB085 listed [-42.  -90.7   2.7] | by name [-43.3 -88.    2.7] | the listed values belong to ['GB084']
sub-p12: 0 of 7 listed electrodes do not have the x, y, z of their name in coordinates.txt (up to 0 mm away); x, y, z equal row electrode_idx of that file for 7 of 7
   distance from the position mapped from the BIDS electrodes.tsv, median over the listed: 2.5 mm for the listed x, y, z, 2.5 mm for the entry with the electrode's name
sub-p13: 3 of 15 listed electrodes do not have the x, y, z of their name in coordinates.txt (up to 19 mm away); x, y, z equal row electrode_idx of that file for 15 of 15
   distance from the position mapped from the BIDS electrodes.tsv, median over the mismatched: 11.0 mm for the listed x, y, z, 4.3 mm for the entry with the electrode's name
      DPM01 listed [-30.  -38.7 -11.3] | by name [-33. -51. -14.] | the listed values belong to ['DL05']
      DPM02 listed [-27.2 -42.4 -11.2] | by name [-37.5 -48.5 -15. ] | the listed values belong to ['DL06']
      DPM03 listed [-23. -45. -10.] | by name [-41.2 -44.4 -15.2] | the listed values belong to ['DL07']
sub-p14: 16 of 25 listed electrodes do not have the x, y, z of their name in coordinates.txt (up to 57 
[... 2 more lines not kept]
```

**Agent**

The coordinate error is confirmed independently: 33 rows carry another electrode's position. Now the rest of the finding outputs.

**Agent calls Bash**

```bash
cd $TMPDIR/nb; tail -7 F_COORD.out; cat F_TASK.out F_ZERO.out F_STORED.out | cut -c1-600; cut -c1-1500 F_LIST.out | head -70
```

```
DPM03 listed [-23. -45. -10.] | by name [-41.2 -44.4 -15.2] | the listed values belong to ['DL07']
sub-p14: 16 of 25 listed electrodes do not have the x, y, z of their name in coordinates.txt (up to 57 mm away); x, y, z equal row electrode_idx of that file for 25 of 25
   distance from the position mapped from the BIDS electrodes.tsv, median over the mismatched: 15.6 mm for the listed x, y, z, 3.8 mm for the entry with the electrode's name
      DLII09 listed [-32.  -86.7  12.7] | by name [-26.6 -67.7  14.3] | the listed values belong to ['DLIL07']
      DLII10 listed [-33.5 -85.5  19.5] | by name [-33.  -79.3  21. ] | the listed values belong to ['DLIL08']
      DLSL02 listed [-41.   2.  -2.] | by name [-24.9 -51.1 -15.1] | the listed values belong to ['DLSI04']
['subject', 'electrode_idx', 'electrode', 'wang15_mplbl', 'benson14_varea', 'varea', 'x', 'y', 'z']
  7 sidecars  ECoGBroadband   file name says task sixcatlocdiffisi   TaskName: 'prf'
  4 sidecars  ECoGBroadband   file name says task sixcatlocisidiff   TaskName: 'n/a'
 10 sidecars  ECoGBroadband   file name says task sixcatloctemporal  TaskName: 'n/a'
  6 sidecars  ECoGBroadband   file name says task sixcatloctemporal  TaskName: 'prf'
  7 sidecars  ECoGCAR         file name says task sixcatlocdiffisi   TaskName: 'prf'
  4 sidecars  ECoGCAR         file name says task sixcatlocisidiff   TaskName: 'n/a'
 10 sidecars  ECoGCAR         file name says task sixcatloctemporal  TaskName: 'n/a'
  6 sidecars  ECoGCAR         file name says task sixcatloctemporal  TaskName: 'prf'
files in sub-p11/epochs_b not named epochs_b_channel<number>.txt: ['derivatives/Brandsetal2024TemporalAdaptationECoG/data_subjects/sub-p11/epochs_b/epochs_b_channel100_baselineCorrection.txt', 'derivatives/Brandsetal2024TemporalAdaptationECoG/data_subjects/sub-p11/epochs_b/epochs_b_channel101_baselineCorrection.txt', 'derivatives/Brandsetal2024TemporalAdaptationECoG/data_subjects/sub-p11/epochs_b/epochs_b_channel102_baselineCorrection.txt', '
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat pars.py figs.py | head -60; cat > ls2.py <<'E'
import sys; sys.path.insert(0,'entries/brands-2024')
from ecog_adaptation import *
print([n for n in files() if n.startswith('sub-p14') and 'sixcat' in n and n.endswith('.json')][:4])
print([n for n in files() if 'Amber' in n])
e=BRANDS+'model_fit/visuallyResponsive/sub-p14_LO01/'
for p in ('param_DN_S','param_DN_P','param_TTC19_S','r_sq_DN_S','r_sq_per_fold_DN_S'): print(p,repr(fetch(e+p+'.txt').decode()[:500]))
g=lambda p: np.load(io.BytesIO(fetch(BRANDS+'data_figures/'+p+'.npy')))
for p in ('Fig3/r2_avg','SFig1/r2_avg','Fig4/ttp_avg','Fig4/ttp_avg_model','Fig4/fwhm_avg','Fig4/fwhm_avg_model','Fig6/adaptation_avg','Fig6/adaptation_avg_model','Fig6/intercept_avg','Fig6/intercept_avg_model','Fig7/V1-V3_n_avg','Fig7/VOTC_n_avg','Fig7/LOTC_n_avg','Fig7/V1-V3_tau_avg','Fig7/VOTC_tau_avg','Fig7/LOTC_tau_avg','Fig8/adaptation_avg','Fig8/adaptation_avg_model','SFig4/intercept_avg','SFig5/intercept_avg'): print(p,g(p).shape,np.round(g(p),3).tolist())
E
v/bin/python -I ls2.py
```

```
from rd import *
import numpy as np, pandas as pd, io
from concurrent.futures import ThreadPoolExecutor
pd.set_option('display.width',250,'display.max_rows',500,'display.max_columns',50)
B='derivatives/Brandsetal2024TemporalAdaptationECoG/model_fit/'
def g(n):
    d=pd.read_csv(io.BytesIO(get(n)),sep=' '); d['file']=n[len(B):]; return d
for m in ['visuallyResponsive','categorySelective']:
  for p in ['DN_S','DN_P','DN_none','TTC19_S','TTC17_S','TTC19_none','TTC17_none']:
    ns=[n for n in F if n.startswith(B+m) and n.endswith('/param_'+p+'.txt')]
    if not ns: continue
    with ThreadPoolExecutor(16) as ex: d=pd.concat(list(ex.map(g,ns)),ignore_index=True)
    d.to_pickle(f'par_{m}_{p}.pkl')
    print(m,p,len(d)); print(d.drop(columns='file').describe().T[['count','min','25%','50%','75%','max']].round(4))
from rd import *
import numpy as np, pandas as pd, io
np.set_printoptions(precision=4,suppress=True,linewidth=180)
B='derivatives/Brandsetal2024TemporalAdaptationECoG/'
for n in sorted(F):
    if n.startswith(B+'data_figures') and n.endswith('.npy'):
[... 30 more lines not kept]
```

**Agent**

Layouts are clear. Next, the notebook builder: shared machinery first, then a section per claim.

**Agent calls Bash**

```bash
cd 
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/nb/find.py'; s=open(p).read()
s=s.replace('task-sixcat\\\\w+_run-\\\\d+.*_ieeg','task-sixcat.*_run-\\\\d+.*_ieeg')
s=s.replace('channel\\\\d+\\\\.txt$','channel\\\\d+(_baselineCorrection)?\\\\.txt$').replace('files in sub-p11/epochs_b not named epochs_b_channel<number>.txt:','files in sub-p11/epochs_b not named after a channel:')
open(p,'w').write(s)
p='entries/brands-2024/ecog_adaptation.py'; s=open(p).read()
s=s.replace('def reduce_electrode(y, ev, y_code=None):','def reduce_electrode(y, ev):')
s=s.replace('''    """Resamples of n electrodes with replacement, as the share of each electrode in each resample."""
''','''    """Resamples of n electrodes with replacement, as the share of each electrode in each resample. With reps 0,
    the plain mean over the electrodes as the only row."""
    if reps == 0:
        return np.full((1, n), 1.0 / n)
''')
a=s.index("    for base in (102, 51):\n"); b=s.index("        if base == 51:\n            rows = [")
new='''    for base in (51, 102):
        y = s.psc(base)
        for i, n in enumerate(s.names):
            t = y[i, one]
            m = np.nanmean(t, 0)
            r = dict(sub=sub, el=n, area=s.area[i], benson=s.benson[i], wang=s.wang[i], base=base, status=status[i],
                     onset=onset(m), onset_code=onset(m, "code"))
            for h in ("a", "a2", "b"):
                r["z_" + h] = zscore(t, h)
            for h in "ab":
                for k in (0, 1):
                    r[f"d_{h}{k}"] = dprime(t, cats, h, k)
            least = t[cats == CATS[int(np.argmin(r["d_b1"]))]]            # the code's rule: onset and z-score on the
            o = onset(np.nanmean(least, 0), "code")                       # least preferred category
            q = np.nanmean(least, 0) / np.nanstd(least, 0, ddof=1)
            r["onset_least"], r["z_least"] = o, np.nan if o is None else float(np.mean(q[ON + o:375]))
            out["sel"].append(r)
            if base == 51 and i not in mine and s.area[i] != "none" and r["onset"] is not None and r["z_b"] > 0.2:
                mine.append(i)                                            # passes (V), not in the authors' lists
        for i in mine:
            out["red"][sub, s.names[i], base] = reduce_electrode(y[i], s.ev)
        if base == 102:
            for row in vis.index[vis.subject == sub]:
                i = s.names.index(vis.electrode[row])
                raw = inputs[BRANDS + f"model_fit/visuallyResponsive/{sub}_{s.names[i]}/data.txt"]
                a = table(raw, sep=" ").iloc[:, 3:].to_numpy(float)
                own = out["red"][sub, s.names[i], base]["cond"].reshape(72, NT)
                z = y[i].copy()
                z[s.excluded[row]] = np.nan
                both = reduce_electrode(z, s.ev)["cond"].reshape(72, NT)
                used = (s.ev.kind != "different").to_numpy()
                out["fit_input"].append((sub, s.names[i], row, np.abs(a - own).max(), np.abs(a - both).max(),
                                         np.corrcoef(a.ravel(), own.ravel())[0, 1],
                                         int((s.excluded[row] & ~s.excluded[i] & used).sum())))
'''
s=s[:a]+new+s[b:]
s=s.replace('''from scipy.signal import savgol_filter
''','''from scipy.ndimage import gaussian_filter1d
from scipy.signal import savgol_filter
''')
s=s.replace('''# ---------------------------------------------------------------- (B) broadband from''','''def shown_curves(one):
    """Time courses as drawn in Figure 4A: each bootstrapped area mean over its maximum across the six durations,
    averaged over resamples and smoothed with a Gaussian of SD 10 samples (legend and code). -> (duration, sample)"""
    return gaussian_filter1d((one / one[..., ON:].max((1, 2), keepdims=True)).mean(0), 10, axis=-1)


def judged(claim, builds, judges):
    """Apply a criterion. builds: {reading: seed -> bootstrap}, the main reading first; judges: {reading of the
    measure: bootstrap -> (outcome R, P or N, {quantity: value})}. Every reading is judged under the claim's seed and the
    four further ones. Prints the outcome under each seed, the values under the claim's own, and for the main
    reading the range over the five. Returns {(reading, measure): outcomes}."""
    out, main = {}, None
    for b, build in builds.items():
        boots = [build(seed(claim) + k) for k in SEED_STEPS]
        for j, judge in judges.items():
            res = [judge(x) for x in boots]
            out[b, j] = "".join(r[0] for r in res)
            print(f"{b + (' | ' + j if j else ''):58s} {out[b, j]}  " + "  ".join(f"{k} {v:.4g}" for k, v in res[0][1].items()))
            main = main or res
    print("range over the five seeds, first row: " + "  ".join(
        f"{k} {min(r[1][k] for r in main):.4g} to {max(r[1][k] for r in main):.4g}" for k in main[0][1]))
    return out


# ---------------------------------------------------------------- (B) broadband from''')
open(p,'w').write(s)
p='entries/brands-2024/dn_models.py'; s=open(p).read()
s=s.replace('''def drive_and_pool(''','''def from_predictions(P, els, cats=None):
    """The same from stored predictions P {electrode: (category, condition, sample)}."""
    o = np.array([P[e][np.arange(6) if cats is None else cats[i]].mean(0) for i, e in enumerate(els)])
    return dict(one=o[:, :6], two=o[:, 6:], first=o[:, 3].copy())


def drive_and_pool(''')
a=s.index("def predicted("); b=s.index("def from_predictions("); s=s[:a]+s[b:]
s=s.replace('"""The same from stored predictions P {electrode: (category, condition, sample)}."""','''"""Area time courses from predictions P {electrode: (category, condition, sample)}, averaged over categories as in
    the code: all six, or for each electrode the list in `cats`. Returns one (electrode, duration, sample), two (electrode,
    ISI, sample) and first, the prediction for one 134 ms stimulus."""''')
open(p,'w').write(s)
E
grep -n "predicted(" -r entries/brands-2024
cat > $TMPDIR/nb/build.py <<'E'
import sys, os, nbformat as nbf, re
sys.path.insert(0, os.path.dirname(__file__))
import find
try:
    from results import R as RES, SUMMARY, SUMMARY_CV
except ImportError:
    RES, SUMMARY, SUMMARY_CV = {}, "(pending)", "(pending)"
import yaml
CL = {c["id"]: c for c in yaml.safe_load(open("claims/brands-2024.yaml"))["claims"]}
CV = ["fig3c-category-scaling", "s1a-dn-against-two-channel"]
class NB:
    def __init__(s): s.c = []
    def md(s, t): s.c.append(nbf.v4.new_markdown_cell(t.strip("\n")))
    def code(s, t, *tags):
        c = nbf.v4.new_code_cell(t.strip("\n"))
        if tags: c.metadata["tags"] = list(tags)
        s.c.append(c)
    def claim(s, id, title, note=""):
        c = CL[id]
        q = re.sub(r"\s+", " ", c["quote"])
        s.md(f"## {title}\n\nClaim `{id}`: {re.sub(chr(10), ' ', c['statement'])}\n\n> {q}\n\n({re.sub(chr(10), ' ', c['source'])})" + ("\n\n" + note.strip() if note else ""))
    def result(s, id): s.md(RES.get(id, "**Result: pending.**"))
    def save(s, path):
        n = nbf.v4.new_notebook(cells=s.c)
        n.metadata = {"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"}, "language_info": {"name": "python"}}
        for i, c in enumerate(n.cells): c["id"] = f"c{i:03d}"
        nbf.write(n, path)
def claim_table(here):
    rows = "\n".join(f"| `{i}` | {CL[i]['source'].split(';')[0]} | {'tested here' if i in here else 'tested in the other notebook'} |".replace(chr(10), " ") for i in CL)
    return "| Claim | Where in the paper | |\n|---|---|---|\n" + rows
HEAD = """
Paper: Brands et al. (2024), "Temporal dynamics of short-term neural adaptation across human visual cortex", PLOS Computational Biology, [doi:10.1371/journal.pcbi.1012161](https://doi.org/10.1371/journal.pcbi.1012161).

Dataset: [OPENNEURO:ds004194](https://openneuro.org/datasets/ds004194/versions/3.0.0), snapshot **3.0.0**, doi:10.18112/openneuro.ds004194.v3.0.0. The paper cites no version. The Brands et al. derivatives first appear in snapshot 2.0.0 (2024-05-03), and 3.0.0 (2025-04-01) is the most recent published one, so it is pinned. Every file is read through the address of this snapshot, and its `id` is printed at the end.

The claims file (`claims/brands-2024.yaml`) was written from the version of record with its Methods, supplement legends and tables, and the paper's code. Letters in parentheses, such as (V) or (T), are the shared methods of its header. Main results use the Methods; choices that only the code makes are variants, and are labelled so.
"""
COMMON = '''
import os, time
os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")
import warnings
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import pandas as pd
from ecog_adaptation import *
from dn_models import *
warnings.simplefilter("ignore", RuntimeWarning)      # means over conditions with no trial are NaN by design
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
START = time.time()
files(); LISTS = authors_lists()
with ProcessPoolExecutor(2) as ex:                    # two patients in memory at a time
    P = list(ex.map(summarize, SUBJECTS))
RED = {k: v for p in P for k, v in p["red"].items()}  # (patient, electrode, baseline samples) -> time courses
SEL = pd.DataFrame([r for p in P for r in p["sel"]])
v = LISTS["visual"]
LIST79 = {a: [(s, e) for s, e, k in zip(v.subject, v.electrode, v.varea) if k == a] for a in AREAS}
passed = SEL[(SEL.base == 51) & SEL.onset.notna() & (SEL.z_b > 0.2)]
RULE = {a: [(s, e) for s, e, k in zip(passed["sub"], passed.el, passed.area) if k == a] for a in AREAS}
data_of = lambda e, base=51: RED[(*e, base)]["cond"].transpose(1, 0, 2, 3).reshape(6, 12, NT)
print("seconds:", round(time.time() - START), "| authors' list:", {a: len(x) for a, x in LIST79.items()},
      "| rule (V), atlas-labelled:", {a: len(x) for a, x in RULE.items()})
'''
exec(open(os.path.join(os.path.dirname(__file__), "main_nb.py")).read())
exec(open(os.path.join(os.path.dirname(__file__), "cv_nb.py")).read())
E
time $TMPDIR/v/bin/python - <<'E'
import sys,os,pickle; sys.path.insert(0,'entries/brands-2024')
from ecog_adaptation import *
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    files()
    with ProcessPoolExecutor(2) as ex: P=list(ex.map(summarize,SUBJECTS))
    pickle.dump(P,open(os.environ['TMPDIR']+'/P.pkl','wb')); print([len(p['red']) for p in P])
E
date -u
```

```
[78, 16, 30, 50]

real	0m57.013s
user	0m32.133s
sys	0m6.018s
Tue Dec 29 20:19:27 UTC 2026
```

**Agent**

The data step takes 57 s. Next is the main notebook's content.

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/main_nb.py <<'EOF'
n = NB()
n.md("# Reproducing Brands et al. (2024) from OPENNEURO:ds004194\n" + HEAD + """
Two claims need cross-validated fits, which take most of the computing time. They are in `cross_validation.ipynb`; all others are here. None is blocked.

""" + claim_table([c for c in CL if c not in CV]) + """

How to read the result tables. Each row is one reading of a method the paper leaves open, or a variant. The five letters are the outcomes (R reproduced, P partially reproduced, N not reproduced) under the claim's own seed and the four further ones; the values are those under the claim's own seed. The first row is the main reading. Times are in seconds, recovery is a fraction of the first response.""")
n.code(COMMON)

n.md("## Data check\n\nThe description of the data (claims file, from S1 and S3 Tables and the Methods) against the files.")
n.code('''
print("Paper: electrodes 252, 76, 116, 94; repeated-image trials 864, 576, 576, 288 in 6, 4, 4, 2 runs; excluded epochs 1.81 to 3.80%, mean 3.25%")
for p in P:
    t = p["trials"].unstack(fill_value=0)
    same = t[[k for k in ("one", "two") if k in t]].sum(1)
    print(f"{p['sub']}: {p['n']} electrodes; repeated-image task {int(same.sum())} trials in {int((same > 0).sum())} runs "
          f"({int(t.one.sum())} single, {int(t.two.sum())} pairs), different-image pairs {int(t.get('different', pd.Series([0])).sum())}; "
          f"excluded {p['excluded']:.2f}% (the authors' table is identical: {p['same_exclusions']})")
print(f"mean exclusion rate {np.mean([p['excluded'] for p in P]):.2f}%")
print("\\nRaw broadband power, uV^2 by the channel table (min, median, max over all electrodes), and percent signal change / 100 of the listed electrodes:")
for p in P:
    print(" ", p["sub"], [f"{x:.4g}" for x in p["raw"]], [f"{x:.4g}" for x in p["psc"]])
print("\\nDuration and ISI in the events files, by level in the trial name (nominal", MS.tolist(), "ms):")
print(P[3]["timing"].round(3).to_string())
print("same in every patient:", all(np.allclose(p["timing"].loc[["one", "two"]].to_numpy(float), P[3]["timing"].loc[["one", "two"]].to_numpy(float), atol=0.002, equal_nan=True) for p in P))
print("\\nEpochs cut here from ECoGBroadband against the authors' epochs_b text file, one channel each (largest relative difference):")
for p in P:
    print(" ", p["sub"], p["epoch_diff"])
bad = SEL[(SEL.base == 51) & (SEL.status != "good")]
mine = {(s, e) for x in (*LIST79.values(), *RULE.values()) for s, e in x}
print("\\nElectrodes marked bad:", bad.groupby("sub").size().to_dict(), "| among the electrodes used:", sum((s, e) in mine for s, e in zip(bad["sub"], bad.el)))
''', "sanity")
n.md("""**Do the trial labels and the recording share a clock?** A response locked to the first onset cannot tell a shift by one trial. So, in each run, pairs with 17 and with 533 ms ISI are told apart by the nearer of the two mean responses of the *other* runs. With labels moved by one trial the share should fall to about one half.""")
n.code('''
c = pd.DataFrame([r for p in P for r in p["clock"]], columns=["patient", "run", "pairs", "own labels", "moved by one trial"])
print(c.round(2).to_string(index=False))
print("lowest with own labels", round(c["own labels"].min(), 2), "| mean own", round(c["own labels"].mean(), 2), "| mean moved", round(c["moved by one trial"].mean(), 2))
''', "sanity")
n.md("""**Broadband.** The authors' broadband is used (claims, (B)). Its recipe is checked here on one run: recomputed from the re-referenced voltage with both readings of the bands.""")
n.code('''
name = [n for n in runs_of("sub-p14")][0]
car = [n for n in files() if n.startswith("derivatives/ECoGCAR/sub-p14/") and n.endswith("_ieeg.eeg")
       and re.search(r"task-\\w+", n).group() == re.search(r"task-\\w+", name).group() and re.search(r"run-\\d+", n).group() == re.search(r"run-\\d+", name).group()][0]
def load(n, chans):
    h = fetch(n.replace(".eeg", ".vhdr")).decode()
    names = re.findall(r"^Ch\\d+=([^,]+),", h, re.M)
    return np.frombuffer(fetch(n), "<f4").reshape(-1, len(names))[:, [names.index(c) for c in chans]].astype(float)
chans = [e for s, e in LIST79["V1-V3"] if s == "sub-p14"][:3]
b, volt = load(name, chans), load(car, chans)
inner = slice(2 * FS, len(b) - 2 * FS)
for label, bands in (("70-110, 130-170, 190-200 Hz, reading (a)", BANDS), ("the same from 80 Hz, reading (b)", BANDS[1:])):
    r = broadband(volt, bands)
    print(f"{label:42s}", [f"{c}: r {np.corrcoef(b[inner, i], r[inner, i])[0, 1]:.4f}, scale {np.median(b[inner, i] / r[inner, i]):.4f}" for i, c in enumerate(chans)])
del b, volt
''', "sanity")

n.claim("electrodes-visually-responsive", "Visually responsive electrodes", """
Counts are of atlas-labelled electrodes that pass the rule, plus the six the authors assigned by hand. Those six are the electrodes of the authors' list that have an area there and no atlas label; the paper does not name them, so they come from the list (reading (a) of (V)), and the rest does not.""")
n.code('''
S = SEL.assign(key=list(zip(SEL["sub"], SEL.el)))
listed = {e for x in LIST79.values() for e in x}
hand = {a: [e for e in LIST79[a] if S.loc[(S.key == e) & (S.base == 51), "area"].iloc[0] == "none"] for a in AREAS}
print("assigned by hand:", hand)
print("rule on these six (onset, z over trials):", [(e[1], r.onset, round(r.z_b, 2)) for e in sum(hand.values(), []) for r in S[(S.key == e) & (S.base == 51)].itertuples()])
exp = np.array([79, 17, 15, 47]); tol = exp * 0.1
rows = []
for base in (51, 102):
    for on in ("onset", "onset_code"):
        for z, txt in (("z_a", "(a) samples, epoch"), ("z_a2", "(a) samples, 0 to 533 ms"), ("z_b", "(b) trials")):
            k = S[(S.base == base) & S[on].notna() & (S[z] > 0.2) & (S.area != "none")]
            c = [int((k.area == a).sum()) for a in AREAS]
            h = np.array([len(hand[a]) for a in AREAS])
            tot = np.r_[sum(c) + h.sum(), np.array(c) + h]
            rows.append([f"{'100 ms (Methods)' if base == 51 else '200 ms (code)'}", "0.85 SD (Methods)" if on == "onset" else "1.036 SD, smoothed (code)", txt,
                         sum(c), *c, *tot, bool((np.abs(tot - exp) <= tol).all()), abs(sum(c) - 73) <= 7.3, len(set(k.key) & listed), [int((k["sub"] == s).sum()) for s in SUBJECTS]])
print("\\nPaper: 79 = 17 + 15 + 47; atlas-labelled 73 = 38, 5, 7, 23 per patient")
print(pd.DataFrame(rows, columns=["baseline", "onset threshold", "z-score", "atlas", "V1-V3", "VOTC", "LOTC", "total+6", "V1-V3+", "VOTC+", "LOTC+", "within 10%", "atlas within 10% of 73", "in authors' 79", "atlas per patient"]).to_string(index=False))
k = S[(S.base == 102) & S.onset_code.notna() & S.onset_least.notna() & (S.z_least > 0.2)]
lab = S[(S.base == 51) & (S.area != "none")].groupby("sub").size()
print("\\natlas-labelled electrodes", lab.to_dict(), "| share included (%)", {s: round(100 * sum(e[0] == s for x in RULE.values() for e in x) / lab[s]) for s in SUBJECTS}, "(paper: 37 on average, 14 to 57)")
print("in the rule but not in the authors' list:", sorted({e for x in RULE.values() for e in x} - listed), "| atlas-labelled in the list but not in the rule:", sorted(listed - {e for x in RULE.values() for e in x} - set(sum(hand.values(), []))))
phc = S[(S.base == 51) & (S.wang.str.contains("PHC|IPS") | S.benson.str.contains("PHC|IPS"))]
print("electrodes in PHC or IPS:", [(r.key, r.wang, "passes" if r.onset is not None and r.onset == r.onset and r.z_b > 0.2 else "does not pass") for r in phc.itertuples()])
''', "claim:electrodes-visually-responsive")
n.result("electrodes-visually-responsive")

n.claim("electrodes-category-selective", "Category-selective electrodes", """
The Data summary calls them "a subset of these electrodes" (the 79), while the Methods' rule itself names no such limit. Both are shown, with each combination of the readings of d'.""")
n.code('''
want = [26, 12, 6]
s = S[S.base == 51]
pools = {"the 79 electrodes": s.key.isin(listed), "all atlas-labelled": s.area != "none", "every electrode": s.area == s.area}
rows = []
for pool, m in pools.items():
    for h, ht in (("a", "(a) time samples"), ("b", "(b) trials")):
        for o, ot in ((0, "(i) without scrambled"), (1, "(ii) with scrambled")):
            d = np.stack(s[m & s.onset.notna()][f"d_{h}{o}"].to_numpy())[:, :5].max(1)
            c = [int((d > t).sum()) for t in (0.5, 0.75, 1.0)]
            ok = [abs(x - w) <= 0.1 * w for x, w in zip(c, want)]
            rows.append([pool, ht, ot, *c, sum(ok), {3: "R", 0: "N"}.get(sum(ok), "P")])
print("Paper: 26, 12, 6")
print(pd.DataFrame(rows, columns=["electrodes", "SD over", "other categories", "> 0.5", "> 0.75", "> 1", "within 10%", "outcome"]).to_string(index=False))
own = s[s.key.isin(listed) & s.onset.notna()]
D = np.stack(own.d_a0.to_numpy())[:, :5]
OWN = {t: [e for e, d in zip(own.key, D.max(1)) if d > t] for t in (0.5, 0.75, 1.0)}
print("\\nreading (a)(i) within the 79, at 0.5: by category", {CATS[i]: int((D[D.max(1) > 0.5].argmax(1) == i).sum()) for i in range(5)}, "| by patient", {p: sum(e[0] == p for e in OWN[0.5]) for p in SUBJECTS})
c = S[S.base == 102]                                          # variant: the code's rule
c = c[c.onset_code.notna() & c.onset_least.notna() & (c.z_least > 0.2) & (c.area != "none")]
CS = {}
for t in (0.5, 0.75, 1.0):
    six = np.stack(c.d_b1.to_numpy())
    k = six.max(1) > t
    mine_ = set(c.key[k]); L = LISTS[t]; their = set(zip(L.subject, L.electrode))
    keep = L[L.preferred_cat != "SCRAMBLED"]
    CS[t] = list(zip(keep.subject, keep.electrode))
    print(f"code's rule at {t}: {len(mine_)} electrodes, same as the authors' file: {mine_ == their}; without those that prefer scrambled {int((k & (six.argmax(1) != 5)).sum())}, file {len(CS[t])}")
print("authors' 26 by category", LISTS[0.5].preferred_cat[LISTS[0.5].preferred_cat != "SCRAMBLED"].value_counts().to_dict(), "(S4 Table: bodies 3, buildings 1, faces 5, objects 15, scenes 2)")
print("authors' 26 by patient", {p: sum(e[0] == p for e in CS[0.5]) for p in SUBJECTS}, "| not among the 79:", [e for e in CS[0.5] if e not in listed])
print("shared by the authors' 26 and reading (a)(i):", len(set(CS[0.5]) & set(OWN[0.5])))
''', "claim:electrodes-category-selective")
n.result("electrodes-category-selective")

n.md("""## Fitting the models

The DN and A+S models with category scaling, fitted to the 72 mean time courses of each electrode, under both readings of the residual (claims, (M)): "vector", the errors at all samples, and "sum", the code's single summed error with a shift that keeps its start value. The parameters the authors stored (`param_*_S.txt`, made with the code) are read as a check. The A+S variant restarts its slow decay with the condition's own ISI, where the code uses that of the condition before.""")
n.code('''
t0 = time.time()
ELS = list(dict.fromkeys(sum(LIST79.values(), []) + sum(RULE.values(), []) + sum(CS.values(), [])))
ELS = [e for e in ELS if (*e, 51) in RED]
D72 = {e: data_of(e) for e in ELS}
jobs = [((m, r, var), e) for m, r, var in (("DN", "sum", False), ("A+S", "sum", False), ("A+S", "vector", False), ("A+S", "vector", True), ("DN", "vector", False)) for e in ELS]
evaluate("DN", np.array(MODELS["DN"]["x0"], float)); evaluate("A+S", np.array(MODELS["A+S"]["x0"], float))     # compile once, before the workers start
with ProcessPoolExecutor(4) as ex:
    done = list(ex.map(fit_job, [((k, e), k[0], D72[e], True, k[1], k[2]) for k, e in jobs], chunksize=4))
FIT, NFEV, UNEX = {}, {}, {}
for (k, e), x, nf, u in done:
    FIT.setdefault(k, {})[e], NFEV.setdefault(k, {})[e], UNEX.setdefault(k, {})[e] = x, nf, u
par = lambda e, m: BRANDS + f"model_fit/visuallyResponsive/{e[0]}_{e[1]}/param_{m}.txt"
for m, f in (("DN", "DN_S"), ("A+S", "TTC19_S"), ("DN P", "DN_P")):
    raw = fetch_all([par(e, f) for e in ELS if par(e, f) in files()])
    FIT[m, "stored", False] = {e: table(raw[par(e, f)], sep=" ").iloc[0, 4:].to_numpy(float) for e in ELS if par(e, f) in raw}
PRED = {k: {e: evaluate(k[0], x, variant=k[2])[1] for e, x in d.items()} for k, d in FIT.items() if k[0] in MODELS}
PRED["DN P", "stored", False] = {e: evaluate("DN", x[:6])[1] * x[6:, None, None] for e, x in FIT["DN P", "stored", False].items()}   # factors on the prediction
print("seconds:", round(time.time() - t0), "| electrodes fitted:", len(ELS), "| fits that failed:", sum(not np.isfinite(x).all() for d in FIT.values() for x in d.values()))
for k in NFEV:
    u = np.array([UNEX[k][e] for e in ELS]); q = np.array(list(NFEV[k].values()))
    print(f"{str(k):28s} stopped at 500 evaluations: {(q >= 500).sum():2d} of {len(q)}; variance explained over all samples, median {1 - np.median(u):.3f} (min {1 - u.max():.3f})")
for m in ("DN", "A+S"):
    e2 = [e for e in ELS if e in FIT[m, "stored", False]]
    sse = lambda k, e: ((PRED[k][e] - D72[e]) ** 2).sum()
    print(f"{m}: summed error on the data here, 'sum' over the authors' stored fit, median ratio {np.median([sse((m, 'sum', False), e) / sse((m, 'stored', False), e) for e in e2]):.4f}; 'vector' over stored {np.median([sse((m, 'vector', False), e) / sse((m, 'stored', False), e) for e in e2]):.4f}")
from scipy.optimize import least_squares                       # the condensed system against the plain residual vector
e = LIST79["V1-V3"][0]; sp = MODELS["DN"]
full = least_squares(lambda x: (evaluate("DN", x, D72[e])[1] - D72[e]).ravel(), sp["x0"] + [1] * 6, bounds=(sp["lb"] + [SFL] * 6, sp["ub"] + [SFU] * 6), max_nfev=500)
print(f"check of the condensed least squares, {e}: summed error {2 * full.cost:.6g} with the plain residual vector, {((PRED['DN', 'vector', False][e] - D72[e]) ** 2).sum():.6g} here")
print("authors' stored shift, all electrodes:", sorted({float(x[0]) for x in FIT["DN", "stored", False].values()}))
''')
n.code('''
A3 = ALPHA3
CODE = {"R": "reproduced", "P": "partially_reproduced", "N": "not_reproduced"}
def neural(els, base=51, key=("all", 0), how="a", mix=False):
    """Electrode time courses per area; mix: the different-image pairs also enter the first response (code)."""
    out = {}
    for a, x in els.items():
        r = [RED[(*e, base)][key] for e in x]
        one, two = np.array([q["one"] for q in r]), np.array([q["two"] for q in r])
        out[a] = dict(one=one, two=two, first=first_response(one, np.array([q["mix"] for q in r]) if mix else two, how))
    return out
def choose(x, how, which):                                     # categories of the model's prediction: 1 preferred, 2 the others
    p = [RED[(*e, 51)]["pref"][how] for e in x]
    return [[c] if which == 1 else [k for k in range(6) if k != c] for c in p]
def model(els, k, how=None, which=0):
    return {a: from_predictions(PRED[k], x, choose(x, how, which) if which else None) for a, x in els.items()}
have = lambda els, k: {a: [e for e in x if e in PRED[k]] for a, x in els.items()}
boot = lambda sets, same=False: (lambda sd: Boot(sets, sd, same=same))
NEURAL = {"authors' 79, first response (a)": boot(neural(LIST79)), "authors' 79, first response (b)": boot(neural(LIST79, how="b")),
          "atlas-labelled only, (a)": boot(neural(RULE)), "variant: 200 ms baseline": boot(neural(LIST79, base=102)),
          "variant: all of the code's choices": boot(neural(LIST79, base=102, how="b", mix=True))}
ONEP = {k: NEURAL[k] for k in ("authors' 79, first response (a)", "atlas-labelled only, (a)", "variant: 200 ms baseline")}
ONEP = {k.replace(", first response (a)", "").replace(", (a)", ""): f for k, f in ONEP.items()}
KM = {"vector": ("DN", "vector", False), "sum": ("DN", "sum", False), "stored": ("DN", "stored", False)}
DNM = {"authors' 79, residual vector": boot(model(LIST79, KM["vector"])), "authors' 79, residual sum (code)": boot(model(LIST79, KM["sum"])),
       "atlas-labelled only, vector": boot(model(RULE, KM["vector"])), "atlas-labelled only, sum (code)": boot(model(RULE, KM["sum"])),
       "check: authors' stored fits": boot(model(LIST79, KM["stored"]))}
def by_patient(els, sets_of, cols):
    """Metrics of the plain mean over each patient's electrodes of an area."""
    rows = []
    for a, x in els.items():
        for s in SUBJECTS:
            y = [e for e in x if e[0] == s]
            if y:
                m = Boot(sets_of({a: y}), 0, reps=0).m[a]
                rows.append([a, s, len(y), *[f(m) for f in cols.values()]])
    print(pd.DataFrame(rows, columns=["area", "patient", "n", *cols]).round(3).to_string(index=False))
def show(B, q, unit=1, cols=None):
    """Median and 68% interval of a metric per area."""
    for a in B.m:
        c = ci(B.m[a][q]) * unit
        c = c[:, None] if c.ndim == 1 else c
        print(f"  {q:5s} {a:6s} " + "  ".join(f"{(cols[i] if cols is not None else '')}{' ' if cols is not None else ''}{c[0, i]:.3g} [{c[1, i]:.3g}, {c[2, i]:.3g}]" for i in range(c.shape[1])))
''')

n.claim("fig4a-transient-sustained", "Transient and sustained response (Figure 4A)")
n.code('''
def curve_levels(c):
    w = c[5, ON:] ; pk = w[:NT - ON].max()
    return pk, c[5, 374] / pk, c[5, 238:374].mean() / pk
def j4a(i):
    def f(B):
        v = {a: curve_levels(shown_curves(B.m[a]["one"]))[i] for a in AREAS}
        low = max(v.values()) < 1
        k = (v["V1-V3"] < v["VOTC"]) + (v["V1-V3"] < v["LOTC"])
        return ("N" if not low or k == 0 else "R" if k == 2 else "P"), v
    return f
R4A = judged("fig4a-transient-sustained", ONEP, {"(a) at offset": j4a(1), "(b) 267 to 533 ms": j4a(2)})
B = ONEP["authors' 79"](seed("fig4a-transient-sustained"))
print("\\nLevel (b) relative to the peak, for each duration's own second half, 134 to 533 ms stimuli:", {a: [round(float(shown_curves(B.m[a]["one"])[i, (ON + ONE[i][1]) // 2:ONE[i][1]].mean() / shown_curves(B.m[a]["one"])[i, ON:].max()), 2) for i in (3, 4, 5)] for a in AREAS})
raw = {a: np.array([[np.median(m[ON:][:0]) if 0 else m[374] / m[ON:374].max(), m[238:374].mean() / m[ON:374].max()] for m in B.m[a]["one"][:, 5]]) for a in AREAS}
print("Without normalizing or smoothing, median [68% interval] over resamples, (a) and (b):", {a: [f"{c[0]:.2f} [{c[1]:.2f}, {c[2]:.2f}]" for c in ci(raw[a]).T] for a in AREAS})
by_patient(LIST79, neural, {"(a) at offset": lambda m: m["one"][0, 5, 374] / m["one"][0, 5, ON:374].max(), "(b) 267 to 533 ms": lambda m: m["one"][0, 5, 238:374].mean() / m["one"][0, 5, ON:374].max()})
''', "claim:fig4a-transient-sustained")
n.code('''
import matplotlib.pyplot as plt
COL = {"V1-V3": "#257de0", "VOTC": "#f47230", "LOTC": "#00b894"}
def axes(k, w, h):
    f, ax = plt.subplots(1, k, figsize=(w, h), sharey=True, constrained_layout=True)
    for a in ax:
        a.spines[["top", "right"]].set_visible(False); a.grid(axis="y", color="#e6e6e6", lw=0.8); a.set_axisbelow(True)
    return f, ax
M = DNM["authors' 79, residual sum (code)"](seed("fig4a-transient-sustained"))
f, ax = axes(2, 9, 3)
for x, b, t in zip(ax, (B, M), ("Broadband response, 533 ms stimulus", "DN model (residual sum)")):
    x.axvspan(0, 0.533, color="#f2f2f2", lw=0)
    for a in AREAS:
        x.plot(T[60:700], shown_curves(b.m[a]["one"])[5, 60:700], color=COL[a], lw=2, label=a)
    x.set_title(t, fontsize=10, loc="left"); x.set_xlabel("Time from onset (s)")
ax[0].set_ylabel("Response / maximum over durations"); ax[0].legend(frameon=False, fontsize=9)
print("plotted range:", [round(float(g(shown_curves(b.m[a]["one"])[5, 60:700])), 2) for g in (np.min, np.max) for b in (B, M) for a in AREAS])
plt.show()
''')
n.result("fig4a-transient-sustained")

n.claim("fig4b-time-to-peak", "Time-to-peak (Figure 4B)")
n.code('''
def jttp(B):
    m = B.med("ttp"); p1, p2 = B.p("ttp", "V1-V3", "VOTC"), B.p("ttp", "V1-V3", "LOTC")
    order = m["V1-V3"] < m["VOTC"] < m["LOTC"]
    k = (p1 < A3) + (p2 < A3)
    return ("N" if not order or k == 0 else "R" if k == 2 else "P"), {**m, "p V1-V3/VOTC": p1, "p V1-V3/LOTC": p2, "p VOTC/LOTC": B.p("ttp", "VOTC", "LOTC")}
print("significant below", A3)
R4B = judged("fig4b-time-to-peak", ONEP, {"": jttp})
show(ONEP["authors' 79"](seed("fig4b-time-to-peak")), "ttp")
by_patient(LIST79, neural, {"time-to-peak (s)": lambda m: m["ttp"][0]})
''', "claim:fig4b-time-to-peak")
n.result("fig4b-time-to-peak")

n.claim("fig4c-fwhm", "Width of the transient (Figure 4C)")
n.code('''
def wide(q):
    def f(B):
        m = B.med(q); pv = [B.p(q, "V1-V3", "VOTC", i) for i in range(6)]; pl = [B.p(q, "V1-V3", "LOTC", i) for i in range(6)]
        L = (m["LOTC"] > m["V1-V3"]).all() and sum(x < A3 for x in pl) >= 5
        V = (m["VOTC"] > m["V1-V3"]).all() and sum(x < A3 for x in pv) >= 2
        return ("R" if L and V else "P" if L else "N"), {"wider VOTC": (m["VOTC"] > m["V1-V3"]).sum(), "wider LOTC": (m["LOTC"] > m["V1-V3"]).sum(), "sig. VOTC": sum(x < A3 for x in pv), "sig. LOTC": sum(x < A3 for x in pl)}
    return f
print("durations (of 6) at which the median is larger than in V1-V3, and at which p <", A3)
R4C = judged("fig4c-fwhm", ONEP, {"half of maximum": wide("fwhm"), "variant: code's half": wide("fwhm_code")})
B = ONEP["authors' 79"](seed("fig4c-fwhm"))
show(B, "fwhm", cols=MS)
for a in ("VOTC", "LOTC"):
    print("  p against V1-V3,", a, [round(B.p("fwhm", "V1-V3", a, i), 3) for i in range(6)])
print("  resamples whose response never falls to half of its peak:", {a: open_width(B.m[a]["one"]) for a in AREAS})
by_patient(LIST79, neural, {f"{d} ms": (lambda m, i=i: m["fwhm"][0, i]) for i, d in enumerate(MS)})
''', "claim:fig4c-fwhm")
n.result("fig4c-fwhm")

n.claim("fig4c-fwhm-grows-with-duration", "The broadening grows with duration (Figure 4C)")
n.code('''
from scipy.stats import spearmanr
def jgrow(how, q="fwhm"):
    def f(B):
        m = B.med(q); d = {a: m[a] - m["V1-V3"] for a in ("VOTC", "LOTC")}
        g = {a: (x[5] - x[0]) if how == "a" else spearmanr(np.arange(6), x)[0] for a, x in d.items()}
        big = d["LOTC"].mean() > d["VOTC"].mean()
        o = "R" if min(g.values()) > 0 and big else "P" if g["LOTC"] > 0 and g["VOTC"] <= 0 else "N"
        return o, {"growth VOTC": g["VOTC"], "growth LOTC": g["LOTC"], "mean diff VOTC": d["VOTC"].mean(), "mean diff LOTC": d["LOTC"].mean()}
    return f
R4G = judged("fig4c-fwhm-grows-with-duration", ONEP, {"(a) 533 minus 17 ms": jgrow("a"), "(b) rank correlation": jgrow("b"), "variant (a), code's half": jgrow("a", "fwhm_code")})
B = ONEP["authors' 79"](seed("fig4c-fwhm-grows-with-duration")); m = B.med("fwhm")
for a in ("VOTC", "LOTC"):
    c = ci(B.m[a]["fwhm"] - B.m["V1-V3"]["fwhm"])
    g = B.m[a]["fwhm"] - B.m["V1-V3"]["fwhm"]; g = ci(g[:, 5] - g[:, 0])
    print(a, "minus V1-V3 by duration (s):", (m[a] - m["V1-V3"]).round(3).tolist(), f"| growth 533 minus 17 ms, 68% interval over resamples {g[1]:.3f} to {g[2]:.3f}")
x = {a: B.m[a]["fwhm"] - B.m["V1-V3"]["fwhm"] for a in ("VOTC", "LOTC")}
print("share of resamples in which LOTC grows more than VOTC:", round(float(((x["LOTC"][:, 5] - x["LOTC"][:, 0]) > (x["VOTC"][:, 5] - x["VOTC"][:, 0])).mean()), 3))
''', "claim:fig4c-fwhm-grows-with-duration")
n.result("fig4c-fwhm-grows-with-duration")

n.claim("fig4c-lotc-more-sustained-than-votc", "LOTC more sustained than VOTC (Figure 4C)")
n.code('''
def jlv(how, q="fwhm"):
    def f(B):
        m = B.med(q); d = m["LOTC"] - m["VOTC"]; p = [B.p(q, "VOTC", "LOTC", i) for i in (2, 4)]
        ok = d.mean() > 0 if how == "a" else (d[[2, 4]] > 0).all()
        s = all(x < A3 for x in p) and (d[[2, 4]] > 0).all()
        return ("R" if ok and s else "P" if ok else "N"), {"mean diff": d.mean(), "67 ms diff": d[2], "p": p[0], "267 ms diff": d[4], "p ": p[1]}
    return f
R4L = judged("fig4c-lotc-more-sustained-than-votc", ONEP, {"(a) mean of durations": jlv("a"), "(b) 67 and 267 ms": jlv("b"), "variant (a), code's half": jlv("a", "fwhm_code")})
B = ONEP["authors' 79"](seed("fig4c-lotc-more-sustained-than-votc"))
print("p VOTC against LOTC at each duration:", [round(B.p("fwhm", "VOTC", "LOTC", i), 3) for i in range(6)], "| medians", {a: B.med("fwhm")[a].round(3).tolist() for a in ("VOTC", "LOTC")})
''', "claim:fig4c-lotc-more-sustained-than-votc")
n.result("fig4c-lotc-more-sustained-than-votc")

n.claim("fig4-dn-predicts-response-shape", "The DN model's response shape (Figure 4)")
n.code('''
def jdn4(B):
    t, w = B.med("ttp"), B.med("fwhm")
    A = t["V1-V3"] < t["VOTC"] < t["LOTC"] and B.p("ttp", "V1-V3", "LOTC") < A3
    o = ((w["V1-V3"] < w["VOTC"]) & (w["VOTC"] < w["LOTC"])).sum(); s = sum(B.p("fwhm", "V1-V3", "LOTC", i) < A3 for i in range(6))
    W = o >= 5 and s >= 5
    return "NPR"[int(A) + int(W)], {**{"ttp " + a: t[a] for a in AREAS}, "p V1-V3/VOTC": B.p("ttp", "V1-V3", "VOTC"), "p V1-V3/LOTC": B.p("ttp", "V1-V3", "LOTC"), "widths in order": o, "sig. LOTC": s,
        "sig. VOTC": sum(B.p("fwhm", "V1-V3", "VOTC", i) < A3 for i in range(6))}
R4D = judged("fig4-dn-predicts-response-shape", DNM, {"": jdn4})
for k in ("authors' 79, residual vector", "authors' 79, residual sum (code)"):
    print(k); show(DNM[k](seed("fig4-dn-predicts-response-shape")), "fwhm", cols=MS)
for r in ("vector", "sum"):
    print("residual", r); by_patient(LIST79, lambda e: model(e, KM[r]), {"ttp": lambda m: m["ttp"][0], "fwhm 17 ms": lambda m: m["fwhm"][0, 0], "fwhm 533 ms": lambda m: m["fwhm"][0, 5]})
''', "claim:fig4-dn-predicts-response-shape")
n.result("fig4-dn-predicts-response-shape")

n.claim("s2-single-stimulus-independent-of-preference", "Preferred and non-preferred, single stimuli (S2 Fig)", """
Preferred category: the largest maximum of the mean response (Results, "eliciting the maximum response"), with the largest mean and the largest d' (code) beside it.""")
n.code('''
HOW = {"peak": "largest maximum", "mean": "largest mean", "dprime": "largest d' (code)"}
two_kinds = lambda s1, s2: (lambda sd: (Boot(s1, sd), Boot(s2, sd)))
def js2(X):
    ok, v = 0, {}
    for t, B in zip(("pref", "non"), X):
        m, w = B.med("ttp"), {a: x[5] for a, x in B.med("fwhm").items()}
        p = B.p("ttp", "V1-V3", "LOTC")
        ok += min(m["VOTC"], m["LOTC"]) > m["V1-V3"] and min(w["VOTC"], w["LOTC"]) > w["V1-V3"] and p < A3
        v |= {f"{t} ttp {a}": m[a] for a in AREAS} | {f"{t} p V/V": B.p("ttp", "V1-V3", "VOTC"), f"{t} p V/L": p} | {f"{t} fwhm {a}": w[a] for a in AREAS}
    return "NPR"[ok], v
bd = {f"authors' 79, {t}": two_kinds(neural(LIST79, key=(h, 1)), neural(LIST79, key=(h, 2))) for h, t in HOW.items()}
bd["atlas-labelled only, largest maximum"] = two_kinds(neural(RULE, key=("peak", 1)), neural(RULE, key=("peak", 2)))
RS2 = judged("s2-single-stimulus-independent-of-preference", bd, {"": js2})
print("\\nThe same on the DN model:")
RS2M = judged("s2-single-stimulus-independent-of-preference", {f"residual {r}": two_kinds(model(LIST79, KM[r], "peak", 1), model(LIST79, KM[r], "peak", 2)) for r in ("vector", "sum", "stored")}, {"": js2})
for i, t in ((1, "preferred"), (2, "non-preferred")):
    print(t); by_patient(LIST79, lambda e: neural(e, key=("peak", i)), {"ttp": lambda m: m["ttp"][0], "fwhm 533 ms": lambda m: m["fwhm"][0, 5]})
''', "claim:s2-single-stimulus-independent-of-preference")
n.result("s2-single-stimulus-independent-of-preference")

n.claim("fig5a-repetition-suppression", "Repetition suppression in all areas (Figures 5A and 6A)")
n.code('''
def j5(B):
    r, s = B.med("rec"), {a: ci(B.m[a]["slope"]) for a in AREAS}
    k = sum((r[a] < 1).all() and s[a][0] > 0 and s[a][1] > 0 for a in AREAS)
    return "NPPR"[k], {**{"max rec " + a: r[a].max() for a in AREAS}, **{"slope " + a: s[a][0] for a in AREAS}, **{"slope 16% " + a: s[a][1] for a in AREAS}}
R5A = judged("fig5a-repetition-suppression", NEURAL, {"": j5})
B = NEURAL["authors' 79, first response (a)"](seed("fig5a-repetition-suppression"))
print("recovery (%) by ISI (ms)"); show(B, "rec", 100, MS)
by_patient(LIST79, neural, {**{f"{d} ms": (lambda m, i=i: 100 * m["rec"][0, i]) for i, d in enumerate(MS)}, "slope": lambda m: m["slope"][0]})
''', "claim:fig5a-repetition-suppression")
n.code('''
M = DNM["authors' 79, residual sum (code)"](seed("fig5a-repetition-suppression"))
f, ax = axes(2, 9, 3)
for x, b, t in zip(ax, (B, M), ("Broadband response", "DN model (residual sum)")):
    for i, a in enumerate(AREAS):
        c = 100 * ci(b.m[a]["rec"]); xx = MS * (0.95 + 0.05 * i)
        x.vlines(xx, c[1], c[2], color=COL[a], lw=1.5); x.plot(xx, c[0], "o-", color=COL[a], lw=2, ms=6, mec="white", label=a)
    x.set_xscale("log"); x.set_xticks(MS, [str(m) for m in MS]); x.minorticks_off(); x.set_title(t, fontsize=10, loc="left"); x.set_xlabel("Interval between the images (ms)")
ax[0].set_ylabel("Recovery (%), median and 68% interval"); ax[0].legend(frameon=False, fontsize=9)
print("plotted range, intervals included:", [round(float(g([100 * g(ci(b.m[a]["rec"])) for b in (B, M) for a in AREAS]))) for g in (np.min, np.max)])
plt.show()
''')
n.result("fig5a-repetition-suppression")

n.claim("fig5b-second-response-shape", "Shape of the second response (Figure 5B)")
n.code('''
def shape(m):
    """Peak of the second response over that of the first, and two measures of the decay after the peak, each over the first response's."""
    on = TWO[5][2]
    a, b = m["first"][:, ON:ON + WIN], m["two"][:, 5, on:on + WIN] - m["first"][:, on:on + WIN]
    def parts(x):
        k, i = x.argmax(1), np.arange(WIN)
        area = np.where(i >= k[:, None], x, 0).sum(1)
        low = (x < x.max(1)[:, None] / 2) & (i > k[:, None])
        return x.max(1), area, np.where(low.any(1), low.argmax(1), WIN - 1) - k
    p, q = parts(a), parts(b)
    return np.stack([q[i] / p[i] for i in range(3)], 1)
def j5b(i):
    def f(B):
        v = {a: np.median(shape(B.m[a]), 0) for a in AREAS}
        pk = v["V1-V3"][0] > max(v["VOTC"][0], v["LOTC"][0]); d = v["V1-V3"][i] > max(v["VOTC"][i], v["LOTC"][i])
        return ("R" if pk and d else "P" if pk else "N"), {**{"peak " + a: v[a][0] for a in AREAS}, **{"decay " + a: v[a][i] for a in AREAS}}
    return f
R5B = judged("fig5b-second-response-shape", NEURAL, {"(a) area after peak": j5b(1), "(b) time to half": j5b(2)})
B = NEURAL["authors' 79, first response (a)"](seed("fig5b-second-response-shape")); X = {a: shape(B.m[a]) for a in AREAS}
for i, t in enumerate(("peak", "decay (a)", "decay (b)")):
    print(f"{t:10s}", {a: "{:.2f} [{:.2f}, {:.2f}]".format(*ci(X[a][:, i])) for a in AREAS}, "| p V1-V3/VOTC, V1-V3/LOTC:", sign_p(X["V1-V3"][:, i] - X["VOTC"][:, i]), sign_p(X["V1-V3"][:, i] - X["LOTC"][:, i]))
by_patient(LIST79, neural, {t: (lambda m, i=i: shape(m)[0, i]) for i, t in enumerate(("peak", "decay (a)", "decay (b)"))})
''', "claim:fig5b-second-response-shape")
n.result("fig5b-second-response-shape")

n.claim("fig6a-recovery-at-longest-isi", "Recovery at 533 ms (Figure 6A)")
n.code('''
def j6a(B):
    r = {a: 100 * x[5] for a, x in B.med("rec").items()}
    top = r["V1-V3"] > max(r["VOTC"], r["LOTC"]); ok = all(abs(r[a] - w) <= 0.1 * w for a, w in zip(AREAS, (88, 71, 73)))
    return ("R" if top and ok else "P" if top else "N"), {**r, "p V1-V3/VOTC": B.p("rec", "V1-V3", "VOTC", 5), "p V1-V3/LOTC": B.p("rec", "V1-V3", "LOTC", 5)}
print("read from the figure: 88, 71, 73%, each within 10%")
R6A = judged("fig6a-recovery-at-longest-isi", NEURAL, {"": j6a})
show(NEURAL["authors' 79, first response (a)"](seed("fig6a-recovery-at-longest-isi")), "rec", 100, MS)
''', "claim:fig6a-recovery-at-longest-isi")
n.result("fig6a-recovery-at-longest-isi")

for id, q, t in (("fig6b-average-recovery", "avg", "Average recovery (Figure 6B)"), ("fig6c-long-term-recovery", "long", "Long-term recovery (Figure 6C)")):
    n.claim(id, t)
    n.code(f'''
def j6(q):
    def f(B):
        m = B.med(q); p = {{a: B.p(q, "V1-V3", a) for a in ("VOTC", "LOTC")}}
        k = sum(m["V1-V3"] > m[a] and p[a] < A3 for a in p)
        return "NPR"[k], {{**{{a: 100 * m[a] for a in AREAS}}, "p V1-V3/VOTC": p["VOTC"], "p V1-V3/LOTC": p["LOTC"]}}
    return f
R_{q} = judged("{id}", NEURAL, {{"": j6("{q}")}})
show(NEURAL["authors' 79, first response (a)"](seed("{id}")), "{q}", 100)
by_patient(LIST79, neural, {{"{q} (%)": lambda m: 100 * m["{q}"][0]}})
''', f"claim:{id}")
    n.result(id)

n.claim("fig6-dn-predicts-recovery", "The DN model's recovery (Figure 6)")
n.code('''
def jdn6(B):
    t = [("avg", "LOTC"), ("long", "VOTC"), ("long", "LOTC")]
    m = {q: B.med(q) for q in ("avg", "long")}
    k = sum(m[q]["V1-V3"] > m[q][a] and B.p(q, "V1-V3", a) < A3 for q, a in t)
    return "NPPR"[k], {**{f"{q} {a}": 100 * m[q][a] for q in m for a in AREAS}, "p avg VOTC": B.p("avg", "V1-V3", "VOTC"), **{f"p {q} {a}": B.p(q, "V1-V3", a) for q, a in t}}
R6D = judged("fig6-dn-predicts-recovery", DNM, {"": jdn6})
for r in ("vector", "sum"):
    print("residual", r); by_patient(LIST79, lambda e: model(e, KM[r]), {"average (%)": lambda m: 100 * m["avg"][0], "long-term (%)": lambda m: 100 * m["long"][0]})
''', "claim:fig6-dn-predicts-recovery")
n.result("fig6-dn-predicts-recovery")

n.claim("fig6b-dn-underestimates-suppression", "The DN model underestimates suppression (Figure 6B)")
n.code('''
both = lambda ne, mo, same=False: (lambda sd: (Boot(ne, sd, same=same), Boot(mo, sd, same=same)))      # data and model on the same resamples
def junder(X):
    d = {a: 100 * (X[1].med("avg")[a] - X[0].med("avg")[a]) for a in AREAS}
    return "NPR"[(d["VOTC"] > 0) + (d["LOTC"] > 0)], d
nd = {"authors' 79": LIST79, "atlas-labelled only": RULE}
R6U = judged("fig6b-dn-underestimates-suppression", {f"{t}, residual {r}": both(neural(e), model(e, KM[r])) for t, e in nd.items() for r in ("vector", "sum")}
             | {"first response (b), residual vector": both(neural(LIST79, how="b"), model(LIST79, KM["vector"])), "first response (b), residual sum": both(neural(LIST79, how="b"), model(LIST79, KM["sum"])), "check: authors' stored fits": both(neural(LIST79), model(LIST79, KM["stored"]))}, {"": junder})
for r in ("vector", "sum"):
    X = both(neural(LIST79), model(LIST79, KM[r]))(seed("fig6b-dn-underestimates-suppression"))
    print(f"residual {r}: model minus data (points) by ISI", {a: (100 * (X[1].med("rec")[a] - X[0].med("rec")[a])).round(1).tolist() for a in AREAS})
    print("   average, 68% interval over resamples", {a: (100 * ci(X[1].m[a]["avg"] - X[0].m[a]["avg"])[1:]).round(1).tolist() for a in AREAS})
''', "claim:fig6b-dn-underestimates-suppression")
n.result("fig6b-dn-underestimates-suppression")

n.claim("s4-s5-area-differences-by-preference", "Area differences for preferred and non-preferred stimuli (S4 and S5 Figs)")
n.code('''
def parts45(X):
    v = {}
    for q in ("avg", "long"):
        for a in ("VOTC", "LOTC"):
            v[f"{q} {a} pref"], v[f"{q} {a} non"] = [100 * (B.med(q)["V1-V3"] - B.med(q)[a]) for B in X]
    return v, all(v[k + " pref"] > v[k + " non"] for k in ("avg VOTC", "avg LOTC", "long VOTC", "long LOTC"))
def j45(X):
    a, b = parts45(X[:2]), parts45(X[2:])
    return "NPR"[a[1] + b[1]], {"data": a[1], "model": b[1], **a[0], **{"M " + k: v for k, v in b[0].items()}}
four = lambda els, h, r, how="a": (lambda s: (lambda sd: tuple(Boot(x, sd) for x in s)))([neural(els, key=(h, 1), how=how), neural(els, key=(h, 2), how=how), model(els, KM[r], h, 1), model(els, KM[r], h, 2)])
print("V1-V3 minus the other area, points of recovery; data and model (M): 1 when all four differences are larger for preferred stimuli")
b45 = {f"authors' 79, {HOW[h]}, {r}": four(LIST79, h, r) for h in ("peak", "dprime") for r in ("vector", "sum")} | {f"atlas-labelled, largest maximum, {r}": four(RULE, "peak", r) for r in ("vector", "sum")} | {"first response (b), largest maximum, sum": four(LIST79, "peak", "sum", "b"), "check: stored fits, largest maximum": four(LIST79, "peak", "stored")}
R45 = judged("s4-s5-area-differences-by-preference", b45, {"": j45})
X = b45["authors' 79, largest maximum, vector"](seed("s4-s5-area-differences-by-preference"))
for t, B in zip(("data, preferred", "data, non-preferred", "model, preferred", "model, non-preferred"), X):
    print(t); show(B, "avg", 100); show(B, "long", 100)
''', "claim:s4-s5-area-differences-by-preference")
n.result("s4-s5-area-differences-by-preference")

n.claim("fig7ab-slower-normalization", "Slower normalization (Figure 7A and 7B)", "The area curves are plain means over electrodes and categories (mkFigure7.py); the intervals are from the bootstrap (T).")
n.code('''
def pools_of(els, k):
    return {a: (drive_and_pool([FIT[k][e] for e in x], 5), drive_and_pool([FIT[k][e] for e in x], 11)) for a, x in els.items()}
def rise(c, f):
    c = c / c.max(1, keepdims=True)
    return ((c[:, ON:] >= f).argmax(1)) / FS
def b7(els, k, each=False):
    X = pools_of(els, k)
    def build(sd):
        rng, out = np.random.default_rng(sd), {}
        for a, (s, d) in X.items():
            w = np.r_[weights(len(els[a]), rng, 0), weights(len(els[a]), rng)]              # row 0: the plain mean
            norm_ = (lambda y: y / y.max(1, keepdims=True)) if each else (lambda y: y)
            N, D, D2 = w @ norm_(s[0]), w @ norm_(s[1]), w @ norm_(d[1])
            out[a] = np.c_[rise(N, .5), rise(D, .5), rise(N, .9), rise(D, .9), D2[:, TWO[5][2]] / D2.max(1)]
        return out
    return build
def j7(i):
    def f(X):
        v = {a: x[0] for a, x in X.items()}
        up = lambda c: v["V1-V3"][c] < min(v["VOTC"][c], v["LOTC"][c])
        o = "R" if up(i) and up(i + 1) and up(4) else "P" if up(4) or up(i + 1) else "N"
        return o, {**{"drive " + a: v[a][i] for a in AREAS}, **{"pool " + a: v[a][i + 1] for a in AREAS}, **{"linger " + a: v[a][4] for a in AREAS}}
    return f
b7s = {f"{t}, residual {r}": b7(e, KM[r]) for t, e in nd.items() for r in ("vector", "sum")} | {f"variant: each electrode scaled first, {r}": b7(LIST79, KM[r], True) for r in ("vector", "sum")} | {"check: authors' stored fits": b7(LIST79, KM["stored"])}
R7 = judged("fig7ab-slower-normalization", b7s, {"half of maximum": j7(0), "90% of maximum": j7(2)})
for r in ("vector", "sum"):
    X = b7s[f"authors' 79, residual {r}"](seed("fig7ab-slower-normalization"))
    print("residual", r, "| lingering, bootstrap median and 68% interval", {a: ci(X[a][1:, 4]).round(2).tolist() for a in AREAS}, "| pool to half", {a: ci(X[a][1:, 1]).round(3).tolist() for a in AREAS})
''', "claim:fig7ab-slower-normalization")
n.result("fig7ab-slower-normalization")

n.md("The next two claims use the bootstrapped median of each fitted parameter over electrodes. All six parameters are shown, as the claims file asks.")
n.code('''
def b7c(els, k):
    X = {a: np.array([FIT[k][e][:6] for e in x]) for a, x in els.items()}
    def build(sd):
        rng = np.random.default_rng(sd)
        return {a: np.median(x[rng.integers(0, len(x), (1000, len(x)))], axis=1) for a, x in X.items()}
    return build
def j7c(i):
    def f(X):
        v = {a: ci(x[:, i]) for a, x in X.items()}
        k = sum(v[a][0] > v["V1-V3"][0] for a in ("VOTC", "LOTC"))
        return "NPR"[k], {a: v[a][0] for a in AREAS} | {f"{e} {a}": v[a][j] for a in AREAS for j, e in ((1, "16%"), (2, "84%"))}
    return f
b7p = {f"{t}, residual {r}": b7c(e, KM[r]) for t, e in nd.items() for r in ("vector", "sum")} | {"check: authors' stored fits": b7c(LIST79, KM["stored"])}
def all_parameters(claim):
    for k in ("authors' 79, residual vector", "authors' 79, residual sum (code)".replace(" (code)", ""), "check: authors' stored fits"):
        X = b7p[k](seed(claim)); print(k)
        for i, q in enumerate(MODELS["DN"]["names"]):
            print(f"   {q:6s}", {a: "{:.3g} [{:.3g}, {:.3g}]".format(*ci(X[a][:, i])) for a in AREAS})
''')
n.claim("fig7c-tau1", "The time constant tau1 (Figure 7C)")
n.code('''
R7T = judged("fig7c-tau1", b7p, {"": j7c(2)})
all_parameters("fig7c-tau1")
for r in ("vector", "sum"):
    print("medians by patient, residual", r, {a: {s: (round(float(np.median([FIT[KM[r]][e][2] for e in x if e[0] == s])), 3), sum(e[0] == s for e in x)) for s in SUBJECTS if any(e[0] == s for e in x)} for a, x in LIST79.items()})
''', "claim:fig7c-tau1")
n.result("fig7c-tau1")
n.claim("fig7c-exponent", "The exponent n (Figure 7C)")
n.code('''
R7N = judged("fig7c-exponent", b7p, {"": j7c(3)})
all_parameters("fig7c-exponent")
for r in ("vector", "sum"):
    print("medians by patient, residual", r, {a: {s: (round(float(np.median([FIT[KM[r]][e][3] for e in x if e[0] == s])), 3), sum(e[0] == s for e in x)) for s in SUBJECTS if any(e[0] == s for e in x)} for a, x in LIST79.items()})
u = {r: [sum(UNEX[KM[r]][e] for e in x) / len(x) for x in LIST79.values()] for r in ("vector", "sum")}
print("unexplained variance per area, mean over electrodes:", {r: np.round(v, 3).tolist() for r, v in u.items()}, "| electrodes in which 'vector' fits better:", sum(UNEX[KM["vector"]][e] < UNEX[KM["sum"]][e] for x in LIST79.values() for e in x), "of 79")
''', "claim:fig7c-exponent")
n.result("fig7c-exponent")

n.md("""## Category-selective electrodes

The next six claims use the electrodes the authors list at each threshold (26, 12 and 6 after leaving out those that prefer scrambled images), with the preferred category by the code's d'. The second reading is the selection by the Methods' rule made above, reading (a)(i) within the 79, with its own d' giving the preferred category.""")
n.code('''
SELS = {"authors' list": (CS, "dprime"), "own selection": (OWN, "dprime_a")}
match = [CATS[RED[(s, e, 51)]["pref"]["dprime"]] == c for s, e, c in zip(LISTS[0.5].subject, LISTS[0.5].electrode, LISTS[0.5].preferred_cat) if c != "SCRAMBLED"]
print("preferred category here equals the authors' list for", sum(match), "of", len(match))
def nset(sel, t=0.5, how="a", base=51, mix=False):
    els, h = SELS[sel]
    return {k: neural({k: els[t]}, base=base, key=(h, i), how=how, mix=mix)[k] for i, k in ((1, "pref"), (2, "non"))}
def mset(sel, r, t=0.5):
    els, h = SELS[sel]
    k = ("DN P", "stored", False) if r == "P" else KM[r]
    return {kk: model({kk: els[t]}, k, h, i)[kk] for i, kk in ((1, "pref"), (2, "non"))}
N8 = {f"{s}, first response ({h})": boot(nset(s, how=h), True) for s in SELS for h in "ab"} | {"variant: 200 ms baseline": boot(nset("authors' list", base=102), True), "variant: all of the code's choices": boot(nset("authors' list", base=102, how="b", mix=True), True)}
M8 = {f"{s}, residual {r}": boot(mset(s, r), True) for s in SELS for r in ("vector", "sum")} | {"check: authors' stored fits": boot(mset("authors' list", "stored"), True), "variant: factors on the prediction (stored fits)": boot(mset("authors' list", "P"), True)}
def j8(B):
    l, a = B.med("long"), B.med("avg"); p = B.p("long", "pref", "non")
    return ("N" if l["pref"] >= l["non"] else "R" if p < ALPHA else "P"), {"long pref": 100 * l["pref"], "long non": 100 * l["non"], "p": p, "avg pref": 100 * a["pref"], "avg non": 100 * a["non"], "p avg": B.p("avg", "pref", "non")}
def cat_patients(sel, sets_of):
    els, h = SELS[sel]
    rows = []
    for s in SUBJECTS:
        x = [e for e in els[0.5] if e[0] == s]
        if x:
            m = [Boot(sets_of({"x": x}, h, i), 0, reps=0).m["x"] for i in (1, 2)]
            rows.append([s, len(x), *[100 * y["long"][0] for y in m], *[100 * y["avg"][0] for y in m]])
    print(pd.DataFrame(rows, columns=["patient", "n", "long pref", "long non", "avg pref", "avg non"]).round(1).to_string(index=False))
''')
n.claim("fig8-preferred-long-term-recovery", "Lower long-term recovery for preferred categories (Figure 8)")
n.code('''
R8 = judged("fig8-preferred-long-term-recovery", N8, {"": j8})
B = N8["authors' list, first response (a)"](seed("fig8-preferred-long-term-recovery")); show(B, "long", 100); show(B, "avg", 100); show(B, "rec", 100, MS)
cat_patients("authors' list", lambda e, h, i: neural(e, key=(h, i)))
''', "claim:fig8-preferred-long-term-recovery")
n.result("fig8-preferred-long-term-recovery")
n.claim("fig8c-difference-at-long-isi", "The difference at longer intervals (Figure 8C)")
n.code('''
def j8c(i):
    def f(B):
        d = 100 * np.median(B.m["non"]["rec"] - B.m["pref"]["rec"], 0)
        return ("R" if d[i:].mean() > 0 and d[i:].mean() > d[:i].mean() else "N"), {"longer": d[i:].mean(), "shorter": d[:i].mean(), **{f"{t} ms": x for t, x in zip(MS, d)}}
    return f
R8C = judged("fig8c-difference-at-long-isi", N8, {"(a) 267 and 533": j8c(4), "(b) three longer": j8c(3)})
B = N8["authors' list, first response (a)"](seed("fig8c-difference-at-long-isi")); d = 100 * (B.m["non"]["rec"] - B.m["pref"]["rec"])
for i, t in ((4, "(a)"), (3, "(b)")):
    print(t, "longer minus shorter, median and 68% interval over resamples", ci(d[:, i:].mean(1) - d[:, :i].mean(1)).round(1).tolist(), "| share above zero", (d[:, i:].mean(1) > d[:, :i].mean(1)).mean())
print("difference by ISI, 68% intervals", ci(d)[1:].T.round(1).tolist())
''', "claim:fig8c-difference-at-long-isi")
n.result("fig8c-difference-at-long-isi")
n.claim("fig8-dn-predicts-preference-effect", "The DN model captures the effect (Figure 8)", "In the variant with the factors on the prediction, the authors' stored fits of that kind (`param_DN_P.txt`) are used.")
n.code('''
R8D = judged("fig8-dn-predicts-preference-effect", M8, {"": j8})
for r in ("vector", "sum"):
    print("residual", r); show(M8[f"authors' list, residual {r}"](seed("fig8-dn-predicts-preference-effect")), "long", 100)
    cat_patients("authors' list", lambda e, h, i: model(e, KM[r], h, i))
''', "claim:fig8-dn-predicts-preference-effect")
n.result("fig8-dn-predicts-preference-effect")
n.claim("fig8c-dn-overestimates-nonpreferred-recovery", "The DN model overestimates recovery for non-preferred stimuli (Figure 8C)")
n.code('''
def jo(i):
    def f(X):
        d = 100 * (X[1].med("rec")["non"] - X[0].med("rec")["non"])
        return "R" if d[:i].mean() > 0 else "N", {"mean": d[:i].mean(), **{f"{t} ms": x for t, x in zip(MS, d)}}
    return f
bo = {f"{s}, residual {r}": both(nset(s), mset(s, r), True) for s in SELS for r in ("vector", "sum")} | {f"authors' list, first response (b), {r}": both(nset("authors' list", how="b"), mset("authors' list", r), True) for r in ("vector", "sum")} | {"check: authors' stored fits": both(nset("authors' list"), mset("authors' list", "stored"), True)}
R8O = judged("fig8c-dn-overestimates-nonpreferred-recovery", bo, {"(a) up to 133 ms": jo(4), "(b) up to 67 ms": jo(3)})
for r in ("vector", "sum"):
    X = bo[f"authors' list, residual {r}"](seed("fig8c-dn-overestimates-nonpreferred-recovery")); d = 100 * (X[1].m["non"]["rec"] - X[0].m["non"]["rec"])
    print("residual", r, "| mean up to 133 ms and up to 67 ms, 68% interval", ci(d[:, :4].mean(1))[1:].round(1).tolist(), ci(d[:, :3].mean(1))[1:].round(1).tolist())
''', "claim:fig8c-dn-overestimates-nonpreferred-recovery")
n.result("fig8c-dn-overestimates-nonpreferred-recovery")
n.claim("s7-s8-preference-effect-by-threshold", "Stricter thresholds (S7 and S8 Figs)", "The own selection has too few electrodes above d' = 1 to be judged, so it is shown apart.")
n.code('''
TH = (0.5, 0.75, 1.0)
def b78(sel, r, how="a", ths=TH):
    s = [(nset(sel, t, how), mset(sel, r, t)) for t in ths]
    return lambda sd: [(Boot(a, sd, same=True), Boot(b, sd, same=True)) for a, b in s]
def j78(X):
    d = np.array([[100 * (B.med("long")["non"] - B.med("long")["pref"]) for B in x] for x in X]); p = np.array([[B.p("long", "pref", "non") for B in x] for x in X])
    sig = (p[1:] < ALPHA).all(0) & (d[1:] > 0).all(0)
    big = d[2] > d[0]                                            # reading (a); a rise at each step (b) implies it
    o = "R" if sig.all() and big.all() else "P" if sig[0] else "N"
    return o, {f"{k} {t}": d[i, j] for j, k in enumerate(("data", "model")) for i, t in enumerate(TH)} | {f"p {k} {t}": p[i, j] for j, k in enumerate(("data", "model")) for i, t in enumerate(TH)} | {"rises at each step, data": bool((np.diff(d[:, 0]) > 0).all()), "model": bool((np.diff(d[:, 1]) > 0).all())}
R78 = judged("s7-s8-preference-effect-by-threshold", {f"authors' lists, residual {r}": b78("authors' list", r) for r in ("vector", "sum")} | {f"first response (b), residual {r}": b78("authors' list", r, "b") for r in ("vector", "sum")} | {"check: authors' stored fits": b78("authors' list", "stored")}, {"": j78})
print("electrodes, authors' lists", {t: len(x) for t, x in CS.items()}, "by patient at 1.0", {s: sum(e[0] == s for e in CS[1.0]) for s in SUBJECTS}, "| own selection", {t: len(x) for t, x in OWN.items()})
X = b78("own selection", "vector", ths=(0.5, 0.75))(seed("s7-s8-preference-effect-by-threshold"))
print("own selection, non-preferred minus preferred (points) and p, data and model (vector):", [(t, [(round(100 * (B.med("long")["non"] - B.med("long")["pref"]), 1), B.p("long", "pref", "non")) for B in x]) for t, x in zip(TH, X)])
X = b78("authors' list", "vector")(seed("s7-s8-preference-effect-by-threshold"))
g = [[100 * (B.m["non"]["long"] - B.m["pref"]["long"]) for B in x] for x in X]
print("68% intervals of the difference, data then model (vector):", [[ci(v)[1:].round(1).tolist() for v in x] for x in g])
''', "claim:s7-s8-preference-effect-by-threshold")
n.result("s7-s8-preference-effect-by-threshold")
n.claim("fig9-lingering-normalization-preferred", "Lingering normalization for preferred stimuli (Figure 9)")
n.code('''
def b9(sel, r, least=False, t=0.5):
    els, h = SELS[sel]; x = els[t]; par_ = [FIT[KM[r]][e] for e in x]
    pr = choose(x, h, 1); no = choose(x, h, 2)
    if least:
        no = [[int(np.argmin([RED[(*e, 51)]["cond"][0, c][:, ON:].mean() for c in range(6)]))] for e in x]
    a, b = drive_and_pool(par_, 11, pr), drive_and_pool(par_, 11, no); on = TWO[5][2]
    def build(sd):
        w = weights(len(x), np.random.default_rng(sd))
        s = w @ a[2]
        return (w @ a[1][:, on]) / s, (w @ b[1][:, on]) / s, (w @ a[0].max(1)) / (w @ b[0].max(1))
    return build
def j9(X):
    p, q, f = X; c = ci(p - q)
    return ("R" if np.median(p) > 1 and np.median(q) < np.median(p) and c[1] > 0 else "P" if np.median(q) < np.median(p) else "N"), {"pref": np.median(p), "non": np.median(q), "diff 16%": c[1], "diff 84%": c[2], "drive pref/non": np.median(f)}
R9 = judged("fig9-lingering-normalization-preferred", {f"{s}, residual {r}": b9(s, r) for s in SELS for r in ("vector", "sum")} | {f"variant: least preferred category alone, {r}": b9("authors' list", r, True) for r in ("vector", "sum")} | {"check: authors' stored fits": b9("authors' list", "stored")}, {"": j9})
for r in ("vector", "sum"):
    x = CS[0.5]; q = [FIT[KM[r]][e] for e in x]; a, b = (drive_and_pool(q, 11, choose(x, "dprime", i)) for i in (1, 2)); on = TWO[5][2]
    print(f"residual {r}: electrodes with a larger lingering term for the preferred category {int((a[1][:, on] > b[1][:, on]).sum())} of {len(x)}; electrodes with a ratio above 1, preferred {int((a[1][:, on] > a[2]).sum())}, non-preferred {int((b[1][:, on] > b[2]).sum())}")
''', "claim:fig9-lingering-normalization-preferred")
n.result("fig9-lingering-normalization-preferred")

n.claim("s1bc-two-channel-response-shape", "The A+S model's response shape (S1B and S1C Fig)")
n.code('''
AS = {"vector": ("A+S", "vector", False), "sum": ("A+S", "sum", False), "variant": ("A+S", "vector", True), "stored": ("A+S", "stored", False)}
def offset_peak(c, i):
    """Largest local maximum after the stimulus ends, minus the value at its end, as a share of the curve's peak (0: none above it)."""
    off, x = ONE[i][1], c[i]
    k = [t for t in range(off + 1, NT - 1) if x[t] > x[t - 1] and x[t] >= x[t + 1] and x[t] > x[off]]
    return max((x[t] - x[off] for t in k), default=0.0) / x[ON:].max()
def js1b(i):
    def f(X):
        d, m = ({a: offset_peak(shown_curves(B.m[a]["one"]), i) for a in AREAS} for B in X)
        A = any(m[a] > 0 and d[a] == 0 for a in AREAS)
        wd, wm = ({a: x[5] for a, x in B.med("fwhm").items()} for B in X)
        W = wm["VOTC"] < wd["VOTC"] and wm["VOTC"] - wm["V1-V3"] < wd["VOTC"] - wd["V1-V3"]
        return "NPR"[A + W], {"offset": A, "width": W, **{"data off " + a: d[a] for a in AREAS}, **{"model off " + a: m[a] for a in AREAS}, "data w V1-V3": wd["V1-V3"], "data w VOTC": wd["VOTC"], "model w V1-V3": wm["V1-V3"], "model w VOTC": wm["VOTC"]}
    return f
bas = {f"{t}, residual {r}": both(neural(e), model(e, AS[r])) for t, e in nd.items() for r in ("vector", "sum")} | {"variant: decay restarts at own ISI": both(neural(LIST79), model(LIST79, AS["variant"])), "check: authors' stored fits": both(neural(LIST79), model(LIST79, AS["stored"]))}
RS1B = judged("s1bc-two-channel-response-shape", bas, {"after 533 ms": js1b(5), "after 267 ms": js1b(4)})
''', "claim:s1bc-two-channel-response-shape")
n.result("s1bc-two-channel-response-shape")
n.claim("s1d-two-channel-recovery", "The A+S model's recovery (S1D Fig)")
n.code('''
def js1d(X):
    d, m, r = X[0].med("avg"), X[1].med("avg"), X[1].med("rec")
    g = lambda i: 100 * (max(r[a][i] for a in AREAS) - min(r[a][i] for a in AREAS))
    A, W = all(m[a] > d[a] for a in AREAS), g(0) > g(5)
    return "NPR"[A + W], {**{"data " + a: 100 * d[a] for a in AREAS}, **{"model " + a: 100 * m[a] for a in AREAS}, "range 17 ms": g(0), "range 533 ms": g(5)}
RS1D = judged("s1d-two-channel-recovery", bas, {"": js1d})
for r in ("vector", "sum"):
    print("residual", r); show(bas[f"authors' 79, residual {r}"](seed("s1d-two-channel-recovery"))[1], "rec", 100, MS)
''', "claim:s1d-two-channel-recovery")
n.result("s1d-two-channel-recovery")

n.md("""## Check against the values the authors stored

`data_figures/` holds the numbers behind the paper's figures. They are compared with this notebook's result under the code's choices (200 ms baseline, running average, different-image pairs in the first response, code's half maximum).""")
n.code('''
g = lambda p: np.load(io.BytesIO(fetch(BRANDS + f"data_figures/{p}.npy")))
C = Boot(neural(LIST79, base=102, how="b", mix=True), 0); D = DNM["authors' 79, residual sum (code)"](0)
for q, p in (("ttp", "Fig4/ttp"), ("avg", "Fig6/adaptation"), ("long", "Fig6/intercept")):
    for b, x in ((C, "_avg"), (D, "_avg_model")):
        print(f"{p + x:28s} stored {np.round(g(p + x).ravel(), 3).tolist()}  here {[round(float(b.med(q)[a]), 3) for a in AREAS]}")
for b, x in ((C, "_avg"), (D, "_avg_model")):
    s = g("Fig4/fwhm" + x); h = np.array([b.med("fwhm_code")[a] for a in AREAS]); h2 = np.array([b.med("fwhm")[a] for a in AREAS])
    print(f"Fig4/fwhm{x}: largest difference {np.abs(s - h).max():.3f} s with the code's half, {np.abs(s - h2).max():.3f} s with half of the maximum")
c = N8["variant: all of the code's choices"](0)
print("Fig8/intercept_avg stored", g("Fig8/intercept_avg").round(3).tolist(), "here", [round(float(c.med("long")[k]), 3) for k in ("pref", "non")])
''')

n.md("## Findings about the dataset\n\nEach cell stands on its own: it needs only `ecog_adaptation.py` and loads only what it uses.")
n.md("**Electrode coordinates in the authors' lists.** The `x`, `y`, `z` columns of the electrode lists were taken from `coordinates.txt` by row number, but in three patients that file is in another order than the electrodes. The position implied by the BIDS `electrodes.tsv` (through an affine map fitted over all electrodes) says which is right.")
n.code(find.F_COORD, "finding-coordinates")
n.result("f-coord")
n.md("**Model input files.** `model_fit/*/data.txt` should be the mean time courses of an electrode after its own exclusions. They also leave out the trials excluded for another electrode, the one whose row number equals this electrode's position in the list.")
n.code('''from ecog_adaptation import *
s = Subject("sub-p14"); y = s.psc(102); v = authors_lists()["visual"]
for row in v.index[v["subject"] == "sub-p14"][:8]:
    i = s.names.index(v.electrode[row])
    a = table(fetch(BRANDS + f"model_fit/visuallyResponsive/sub-p14_{s.names[i]}/data.txt"), sep=" ").iloc[:, 3:].to_numpy(float)
    own = reduce_electrode(y[i], s.ev)["cond"].reshape(72, NT)
    z = y[i].copy(); z[s.excluded[row]] = np.nan
    both_ = reduce_electrode(z, s.ev)["cond"].reshape(72, NT)
    print(f"{s.names[i]:7s} list row {row:2d} is electrode {s.names[row]:7s} largest difference from data.txt: {np.abs(a - own).max():.3f} with its own exclusions, {np.abs(a - both_).max():.1e} with those of {s.names[row]} too; r {np.corrcoef(a.ravel(), own.ravel())[0, 1]:.4f}")
''', "finding-fit-input")
n.code('''
f = pd.DataFrame([r for p in P for r in p["fit_input"]], columns=["patient", "electrode", "row", "diff_own", "diff_both", "r", "extra_trials"])
print("all", len(f), "electrodes: largest difference with own exclusions, median", round(f.diff_own.median(), 2), "| with the other electrode's too, largest", f"{f.diff_both.max():.1e}", "| correlation with the correct input, median", round(f.r.median(), 4), "min", round(f.r.min(), 4), "| extra trials left out, median", int(f.extra_trials.median()), "range", int(f.extra_trials.min()), "to", int(f.extra_trials.max()))
''')
n.result("f-input")
n.md("**Stored model values of Figure 8.** `intercept_avg_model.npy` holds the DN model's long-term recovery for preferred and non-preferred stimuli.")
n.code(find.F_STORED, "finding-stored-figure8")
n.result("f-stored")
n.md("**Task names in the sidecars.**")
n.code(find.F_TASK, "finding-task-names")
n.md("**Undescribed rows of the electrode lists.**")
n.code(find.F_LIST.replace('print(readme[:3000])', 'print("folders named:", re.findall(r"folder[: ]*`+(\\w+)`+", readme), "| folders there:", sorted({n[len(BRANDS):].split("/")[1] for n in files() if n.startswith(BRANDS + "model_fit/")}))'), "finding-electrode-lists")
n.md("**A file of zeros.**")
n.code(find.F_ZERO, "finding-zero-file")

n.md("## Files read")
n.code('''
for p in P: READ.update(p["read"])
import collections
print(len(READ), "files read of snapshot", TAG)
for f in sorted(READ):
    if f.endswith("_ieeg.eeg") or "electrodes_" in f or f.endswith("README.md"):
        print(READ[f], f)
print("the others, by folder and type:", dict(collections.Counter(re.sub(r"/[^/]*(\\.\\w+)$", r"/*\\1", re.sub(r"(visuallyResponsive|categorySelective)/[^/]+", r"\\1", f)) for f in READ if not f.endswith("_ieeg.eeg"))))
import hashlib
print("sha1 of the sorted list of all names and ids:", hashlib.sha1("".join(f"{k} {READ[k]}\\n" for k in sorted(READ)).encode()).hexdigest())
print("minutes:", round((time.time() - START) / 60, 1))
''')
n.md("## Summary\n\n" + SUMMARY)
n.save("entries/brands-2024/reproduce_brands_2024.ipynb")
EOF
cat > $TMPDIR/nb/cv_nb.py <<'EOF'
n = NB()
n.md("# Brands et al. (2024): cross-validated model comparison\n" + HEAD + """
This notebook holds the two claims that need cross-validated fits; the others, the data check and the findings are in `reproduce_brands_2024.ipynb`.

""" + claim_table(CV) + """

(R) 12 folds of 6 conditions, one of each category, drawn at random from the claim's seed and the same for every model and electrode. R2 is computed for each held-out time course and averaged over all 72. Both readings of the residual of (M) are run; the "vector" one, the usual least squares, is repeated with five draws of the folds.""")
n.code(COMMON)
n.md("## Data check\n\nThe full check of the data is in the other notebook. Here, what enters the fits.")
n.code('''
ELS = list(dict.fromkeys(sum(LIST79.values(), []) + sum(RULE.values(), [])))
D72 = {e: data_of(e) for e in ELS}
for a in AREAS:
    x = LIST79[a]
    print(a, len(x), "electrodes,", {s: sum(e[0] == s for e in x) for s in SUBJECTS}, "| time courses missing:", int(sum(~np.isfinite(D72[e][..., 0]).any() for e in x)), "| range of the mean time courses", round(float(min(D72[e].min() for e in x)), 2), "to", round(float(max(D72[e].max() for e in x)), 1))
print("electrodes that pass the rule and are not in the authors' list:", [e for e in ELS if e not in sum(LIST79.values(), [])])
''', "sanity")
n.code('''
def run_cv(jobs):
    """jobs: (model, scaling, residual, seed of the folds). -> {job: {electrode: R2}}"""
    for m in MODELS: evaluate(m, np.array(MODELS[m]["x0"], float))          # compile before the workers start
    todo = [((j, e), j[0], D72[e], folds(np.random.default_rng(j[3])), j[1], j[2], False) for j in jobs for e in ELS]
    out = {j: {} for j in jobs}
    with ProcessPoolExecutor(4) as ex:
        for (j, e), r in ex.map(cv_job, todo, chunksize=2):
            out[j][e] = r
    return out
def medians(r, els, rng):
    """1000 bootstraps of the median over electrodes per area."""
    return {a: (lambda x: np.median(x[rng.integers(0, len(x), (1000, len(x)))], axis=1))(np.array([r[e] for e in els[a]])) for a in AREAS}
def paired(r1, r2, els, rng):
    out = {}
    for a in AREAS:
        x, y = (np.array([r[e] for e in els[a]]) for r in (r1, r2)); k = rng.integers(0, len(x), (1000, len(x)))
        out[a] = np.median(x[k], 1) - np.median(y[k], 1)
    return out
fmt = lambda v: "{:.3f} [{:.3f}, {:.3f}]".format(*ci(v))
SETS = {"authors' 79": LIST79, "atlas-labelled only": RULE}
stored = np.load(io.BytesIO(fetch(BRANDS + "data_figures/SFig1/r2_avg.npy")))
print("values the authors stored for S1A Fig (DN, A+S, L+Q; without and with scaling):")
for i, a in enumerate(AREAS): print("  ", a, stored[i].round(3).tolist())
''')
n.claim("fig3c-category-scaling", "Category scaling improves the DN model (Figure 3C)")
n.code('''
t0 = time.time(); c = "fig3c-category-scaling"; sd = seed(c)
CV3 = run_cv([("DN", s, "vector", sd + k) for k in SEED_STEPS for s in (False, True)] + [("DN", s, "sum", sd) for s in (False, True)])
print("minutes:", round((time.time() - t0) / 60, 1))
def judge3(res, els, fold_seed, boot_seed):
    rng = np.random.default_rng(boot_seed)
    a, b = (medians(CV3["DN", s, res, fold_seed], els, rng) for s in (False, True))
    k = sum(np.median(b[x]) > np.median(a[x]) for x in AREAS)
    return "NPPR"[k], a, b
for res in ("vector", "sum"):
    for t, els in SETS.items():
        o = [judge3(res, els, sd + k if res == "vector" else sd, sd + 1 + k) for k in SEED_STEPS]
        print(f"\\nresidual {res}, {t}: {''.join(x[0] for x in o)}")
        for a in AREAS:
            p = paired(CV3["DN", True, res, sd], CV3["DN", False, res, sd], els, np.random.default_rng(sd + 2))[a]
            d = [np.median(x[2][a]) - np.median(x[1][a]) for x in o]
            print(f"  {a:6s} without {fmt(o[0][1][a])}  with {fmt(o[0][2][a])}  p {sign_p(o[0][2][a] - o[0][1][a]):.3f}  p, same resamples {sign_p(p):.3f}  gain over the five seeds {min(d):.3f} to {max(d):.3f}")
e = LIST79
for res in ("vector", "sum"):
    print("residual", res, "| electrodes in which scaling helps:", {a: f"{sum(CV3['DN', True, res, sd][x] > CV3['DN', False, res, sd][x] for x in e[a])} of {len(e[a])}" for a in AREAS}, "| median gain by patient:",
          {s: round(float(np.median([CV3['DN', True, res, sd][x] - CV3['DN', False, res, sd][x] for y in e.values() for x in y if x[0] == s])), 3) for s in SUBJECTS})
''', "claim:fig3c-category-scaling")
n.result("fig3c-category-scaling")
n.claim("s1a-dn-against-two-channel", "The DN model against two-channel models (S1A Fig)", "The bootstrap draws electrodes separately for each model, as the code does; the same draws for all models are shown as a variant.")
n.code('''
t0 = time.time(); c = "s1a-dn-against-two-channel"; sd = seed(c); NAMES = ("DN", "L+Q", "A+S")
CV1 = run_cv([(m, True, "vector", sd + k) for k in SEED_STEPS for m in NAMES] + [(m, True, "sum", sd) for m in NAMES] + [(m, False, "vector", sd) for m in NAMES])
print("minutes:", round((time.time() - t0) / 60, 1))
COMP = [("V1-V3", "L+Q"), ("LOTC", "L+Q"), ("V1-V3", "A+S")]
def judge1(res, els, fold_seed, boot_seed, level, scal=True):
    rng = np.random.default_rng(boot_seed)
    b = {m: medians(CV1[m, scal, res, fold_seed], els, rng) for m in NAMES}
    p = {(a, m): (np.median(b["DN"][a]) - np.median(b[m][a]), sign_p(b["DN"][a] - b[m][a])) for a in AREAS for m in ("L+Q", "A+S")}
    return "NPPR"[sum(p[x][0] > 0 and p[x][1] < level for x in COMP)], b, p
for res, scal in (("vector", True), ("sum", True), ("vector", False)):
    for t, els in SETS.items():
        run = lambda lev: [judge1(res, els, sd + k if (res, scal) == ("vector", True) else sd, sd + 1 + k, lev, scal) for k in SEED_STEPS]
        o = run(0.01)
        print(f"\\n{'with' if scal else 'variant: without'} scaling, residual {res}, {t}: level 0.01 {''.join(x[0] for x in o)}, level 0.008 {''.join(x[0] for x in run(0.008))}")
        for a in AREAS:
            pr = {m: sign_p(paired(CV1["DN", scal, res, sd], CV1[m, scal, res, sd], els, np.random.default_rng(sd + 2))[a]) for m in ("L+Q", "A+S")}
            print(f"  {a:6s} " + "  ".join(f"{m} {fmt(o[0][1][m][a])}" for m in NAMES) + "  | DN minus L+Q p " + f"{o[0][2][a, 'L+Q'][1]:.3f} ({min(x[2][a, 'L+Q'][1] for x in o):.3f} to {max(x[2][a, 'L+Q'][1] for x in o):.3f}), same resamples {pr['L+Q']:.3f}"
                  + f"  | DN minus A+S {o[0][2][a, 'A+S'][0]:.3f} ({min(x[2][a, 'A+S'][0] for x in o):.3f} to {max(x[2][a, 'A+S'][0] for x in o):.3f}) p {o[0][2][a, 'A+S'][1]:.3f} ({min(x[2][a, 'A+S'][1] for x in o):.3f} to {max(x[2][a, 'A+S'][1] for x in o):.3f}), same resamples {pr['A+S']:.3f}")
for res in ("vector", "sum"):
    print("residual", res, "| electrodes in which DN predicts better:", {m: {a: f"{sum(CV1['DN', True, res, sd][x] > CV1[m, True, res, sd][x] for x in LIST79[a])} of {len(LIST79[a])}" for a in AREAS} for m in ("L+Q", "A+S")})
    print("   median R2 by patient:", {s: {m: round(float(np.median([CV1[m, True, res, sd][x] for y in LIST79.values() for x in y if x[0] == s])), 3) for m in NAMES} for s in SUBJECTS})
''', "claim:s1a-dn-against-two-channel")
n.result("s1a-dn-against-two-channel")
n.md("## Summary\n\n" + SUMMARY_CV)
n.save("entries/brands-2024/cross_validation.ipynb")
EOF
cd  $TMPDIR/v/bin/python $TMPDIR/nb/build.py && ls -la entries/brands-2024
cat > $TMPDIR/nb/dev.py <<'E'
# run the notebook's cells in one process, with the data step cached
import sys,os,json,time,pickle,traceback,io,contextlib
import matplotlib; matplotlib.use("Agg")
sys.path.insert(0,'entries/brands-2024'); T0=os.environ['TMPDIR']
if __name__=='__main__':
    nb=json.load(open('entries/brands-2024/reproduce_brands_2024.ipynb')); g={'__name__':'__main__'}
    import matplotlib.pyplot as plt
    figs=[0]
    def sh(): figs[0]+=1; plt.savefig(f'{T0}/nb/fig{figs[0]}.png',dpi=110); plt.close()
    plt.show=sh
    for i,c in enumerate(nb['cells']):
        if c['cell_type']!='code': continue
        s=''.join(c['source']); t=time.time(); tags=c['metadata'].get('tags',[''])
        if 'P = list(ex.map(summarize' in s:
            s=s.replace('P = list(ex.map(summarize, SUBJECTS))','import pickle; P = pickle.load(open(os.environ["TMPDIR"]+"/P.pkl","rb"))')
        if 'done = list(ex.map(fit_job' in s:
            f=T0+'/done.pkl'
            if os.path.exists(f): s=s.replace('done = list(ex.map(fit_job','import pickle; done = pickle.load(open(os.environ["TMPDIR"]+"/done.pkl","rb")); _ = (lambda *a, **k: 0)((fit_job').replace('for k, e in jobs], chunksize=4))','for k, e in jobs], 4)')
        print('\n=====',i,tags[0]); 
        try: exec(compile(s,f'cell{i}','exec'),g)
        except Exception: traceback.print_exc(limit=-3)
        if 'done' in g and not os.path.exists(T0+'/done.pkl'): pickle.dump(g['done'],open(T0+'/done.pkl','wb'))
        print(f'[{time.time()-t:.0f} s]',flush=True)
E
time $TMPDIR/v/bin/python $TMPDIR/nb/dev.py > $TMPDIR/nb/dev.out 2>&1; grep -nE "Error|Traceback|^\[[0-9]+ s\]" $TMPDIR/nb/dev.out | head -80; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/nb/build.py", line 8, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'

real	0m0.459s
user	0m0.715s
sys	0m0.053s
1:Traceback (most recent call last):
5:FileNotFoundError: [Errno 2] No such file or directory: 'entries/brands-2024/reproduce_brands_2024.ipynb'
Tue Dec 29 20:23:14 UTC 2026
```

**Agent calls Bash**

```bash
cd  uv pip install -q --python $TMPDIR/v/bin/python pyyaml nbformat matplotlib 2>&1 | tail -2; $TMPDIR/v/bin/python $TMPDIR/nb/build.py && time $TMPDIR/v/bin/python $TMPDIR/nb/dev.py > $TMPDIR/nb/dev.out 2>&1; grep -nE "Error|Traceback|^\[[0-9]+ s\]" $TMPDIR/nb/dev.out | head -80; date -u
```

```
real	4m8.356s
user	11m40.016s
sys	0m47.763s
4:[2 s]
52:[0 s]
84:[0 s]
89:[4 s]
113:[0 s]
138:[0 s]
151:[76 s]
154:[0 s]
178:[4 s]
182:[1 s]
204:[3 s]
232:[3 s]
248:[3 s]
262:[3 s]
303:[6 s]
341:[15 s]
365:[5 s]
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/nb/main_nb.py'; s=open(p).read()
s=s.replace('return "NPR"[A + W], {"offset"','return "NPR"[int(A) + int(W)], {"offset"').replace('return "NPR"[A + W], {**{"data "','return "NPR"[int(A) + int(W)], {**{"data "').replace('return "NPR"[a[1] + b[1]]','return "NPR"[int(a[1]) + int(b[1])]')
s=s.replace('''par = lambda e, m: BRANDS + f"model_fit/visuallyResponsive/{e[0]}_{e[1]}/param_{m}.txt"
''','''def par(e, m):                                                 # one listed electrode has fits in the second folder only
    p = [BRANDS + f"model_fit/{d}/{e[0]}_{e[1]}/param_{m}.txt" for d in ("visuallyResponsive", "categorySelective")]
    return p[0] if p[0] in files() else p[1]
''')
open(p,'w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/nb/build.py && time $TMPDIR/v/bin/python $TMPDIR/nb/dev.py > $TMPDIR/nb/dev.out 2>&1; grep -nE "Error|Traceback" $TMPDIR/nb/dev.out; sed -n 1,260p $TMPDIR/nb/dev.out | cut -c1-900
```

```
real	1m45.544s
user	3m32.920s
sys	0m25.741s
139:Traceback (most recent call last):
146:SyntaxError: '(' was never closed
150:Traceback (most recent call last):
156:NameError: name 'PRED' is not defined. Did you mean: 'RED'?
160:Traceback (most recent call last):
165:NameError: name 'by_patient' is not defined
179:Traceback (most recent call last):
184:NameError: name 'DNM' is not defined
188:Traceback (most recent call last):
193:NameError: name 'show' is not defined
202:Traceback (most recent call last):
207:NameError: name 'show' is not defined
249:Traceback (most recent call last):
254:NameError: name 'DNM' is not defined
258:Traceback (most recent call last):
264:NameError: name 'PRED' is not defined. Did you mean: 'RED'?
275:Traceback (most recent call last):
[... 303 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/nb/main_nb.py'; s=open(p).read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(a,s.count(a)); s=s.replace(a,b)
r('k = (v["V1-V3"] < v["VOTC"]) + (v["V1-V3"] < v["LOTC"])','k = sum(bool(v["V1-V3"] < v[a]) for a in ("VOTC", "LOTC"))')
r('"NPR"[(d["VOTC"] > 0) + (d["LOTC"] > 0)]','"NPR"[int(d["VOTC"] > 0) + int(d["LOTC"] > 0)]')
r('k = (p1 < A3) + (p2 < A3)','k = int(p1 < A3) + int(p2 < A3)')
r('np.array([[np.median(m[ON:][:0]) if 0 else m[374]','np.array([[m[374]')
r('t[[k for k in ("one", "two") if k in t]].sum(1)','t[["one", "two"]].sum(axis=1)')
open(p,'w').write(s)
p=os.environ['TMPDIR']+'/nb/dev.py'; s=open(p).read()
a=s.index("            if os.path.exists(f):"); b=s.index("        print('\\n====='")
s=s[:a]+'''            if os.path.exists(f):
                x=s.index("with ProcessPoolExecutor"); y=s.index("FIT, NFEV"); s=s[:x]+'import pickle; done = pickle.load(open(os.environ["TMPDIR"]+"/done.pkl","rb"))\\n'+s[y:]
'''+s[b:]
open(p,'w').write(s)
E
grep -nE "\) \+ \(|\] \+ [a-z]\[" $TMPDIR/nb/main_nb.py | cut -c1-160
$TMPDIR/v/bin/python $TMPDIR/nb/build.py && time $TMPDIR/v/bin/python $TMPDIR/nb/dev.py > $TMPDIR/nb/dev.out 2>&1; grep -nE "Error|Traceback" $TMPDIR/nb/dev.out; awk '/===== 15/,/===== 71 /' $TMPDIR/nb/dev.out | cut -c1-1000
```

**Agent calls Bash**

```bash
date -u; ls -la $TMPDIR/done.pkl
```

```
<persisted-output>
Output too large (81.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7ff52f7d-94f5-404b-88c4-0e9a29050cbd/tool-results/borcgpp28.txt

Preview (first 2KB):
real	4m22.787s
user	12m19.260s
sys	1m18.572s
===== 15 
seconds: 5 | electrodes fitted: 81 | fits that failed: 0
('DN', 'sum', False)         stopped at 500 evaluations: 79 of 81; variance explained over all samples, median 0.588 (min -0.050)
('A+S', 'sum', False)        stopped at 500 evaluations: 25 of 81; variance explained over all samples, median 0.551 (min -0.055)
('A+S', 'vector', False)     stopped at 500 evaluations:  2 of 81; variance explained over all samples, median 0.575 (min -0.053)
('A+S', 'vector', True)      stopped at 500 evaluations:  1 of 81; variance explained over all samples, median 0.569 (min -0.054)
('DN', 'vector', False)      stopped at 500 evaluations:  0 of 81; variance explained over all samples, median 0.614 (min -0.050)
DN: summed error on the data here, 'sum' over the authors' stored fit, median ratio 0.9987; 'vector' over stored 0.9571
A+S: summed error on the data here, 'sum' over the authors' stored fit, median ratio 0.9153; 'vector' over stored 0.8331
check of the condensed least squares, ('sub-p13', 'LO01'): summed error 119901 with the plain residual vector, 119901 here
authors' stored shift, all electrodes: [30.0]
[6 s]

[... 15 more lines not kept]
```

```
Tue Dec 29 20:33:57 UTC 2026
-rw-r--r-- 1 runner runner 78172 Dec 29 20:24 /tmp/claude-1001/done.pkl
```

**Agent**

The main notebook now runs without errors. Reading the output in parts.

**Agent calls Bash**

```bash
awk '/===== 18 /,/===== 53 /' $TMPDIR/nb/dev.out | cut -c1-620 | sed -n '12,400p'
```

```
area patient  n  (a) at offset  (b) 267 to 533 ms
V1-V3 sub-p13  3          0.192              0.272
V1-V3 sub-p14 14          0.175              0.231
 VOTC sub-p11  4          0.358              0.504
 VOTC sub-p12  3          0.558              0.644
 VOTC sub-p13  4          0.249              0.393
 VOTC sub-p14  4          0.243              0.391
 LOTC sub-p11 34          0.431              0.571
 LOTC sub-p12  4          0.393              0.498
 LOTC sub-p13  3          0.307              0.433
 LOTC sub-p14  6          0.176              0.241
[5 s]

===== 19 
plotted range: [0.0, -0.01, -0.07, 0.0, 0.0, 0.0, 0.75, 0.73, 0.88, 0.86, 0.94, 0.99]
[1 s]

===== 22 claim:fig4b-time-to-peak
significant below 0.008
authors' 79                                                RRRRR  V1-V3 0.1055  VOTC 0.1309  LOTC 0.168  p V1-V3/VOTC 0  p V1-V3/LOTC 0  p VOTC/LOTC 0.094
[... 249 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/===== 53 /,/===== 70 /' $TMPDIR/nb/dev.out | cut -c1-640
```

```
===== 53 claim:fig6c-long-term-recovery
authors' 79, first response (a)                            RRRRR  V1-V3 91.4  VOTC 74.86  LOTC 74.53  p V1-V3/VOTC 0  p V1-V3/LOTC 0
authors' 79, first response (b)                            RRRRR  V1-V3 90.79  VOTC 74.44  LOTC 73.62  p V1-V3/VOTC 0  p V1-V3/LOTC 0
atlas-labelled only, (a)                                   RRRRR  V1-V3 92.18  VOTC 74.46  LOTC 73.88  p V1-V3/VOTC 0  p V1-V3/LOTC 0
variant: 200 ms baseline                                   RRRRR  V1-V3 91.36  VOTC 74.9  LOTC 74.51  p V1-V3/VOTC 0  p V1-V3/LOTC 0
variant: all of the code's choices                         RRRRR  V1-V3 94.12  VOTC 75.97  LOTC 75.08  p V1-V3/VOTC 0  p V1-V3/LOTC 0
range over the five seeds, first row: V1-V3 91.3 to 91.53  VOTC 74.86 to 74.94  LOTC 74.39 to 74.64  p V1-V3/VOTC 0 to 0  p V1-V3/LOTC 0 to 0
  long  V1-V3  91.4 [89.3, 93.7]
  long  VOTC   74.9 [70.8, 78.2]
  long  LOTC   74.5 [71.1, 77.8]
 area patient  n  long (%)
V1-V3 sub-p13  3    88.038
V1-V3 sub-p14 14    92.519
 VOTC sub-p11  4    60.248
 VOTC sub-p12  3    87.663
 VOTC sub-p13  4    57.763
 VOTC sub-p14  4    78.835
 LOTC sub-p11 34    69.785
 LOTC sub-p12  4    69.424
 LOTC sub-p13  3    73.265
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/===== 70 /,0' $TMPDIR/nb/dev.out | cut -c1-640
```

```
<persisted-output>
Output too large (40.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7ff52f7d-94f5-404b-88c4-0e9a29050cbd/tool-results/bm1j7621v.txt

Preview (first 2KB):
===== 70 claim:fig7c-tau1
authors' 79, residual vector                               RRRRR  V1-V3 0.0264  VOTC 0.03835  LOTC 0.04683  16% V1-V3 0.02271  84% V1-V3 0.02885  16% VOTC 0.03526  84% VOTC 0.04734  16% LOTC 0.04133  84% LOTC 0.0488
authors' 79, residual sum                                  RRRRR  V1-V3 0.0165  VOTC 0.0483  LOTC 0.08012  16% V1-V3 0.01407  84% V1-V3 0.0187  16% VOTC 0.04395  84% VOTC 0.06753  16% LOTC 0.0776  84% LOTC 0.08339
atlas-labelled only, residual vector                       RRRRR  V1-V3 0.02464  VOTC 0.03659  LOTC 0.04683  16% V1-V3 0.0226  84% V1-V3 0.02819  16% VOTC 0.03103  84% VOTC 0.04734  16% LOTC 0.04133  84% LOTC 0.04877
atlas-labelled only, residual sum                          RRRRR  V1-V3 0.01563  VOTC 0.0483  LOTC 0.08124  16% V1-V3 0.01396  84% V1-V3 0.01793  16% VOTC 0.04708  84% VOTC 0.07671  16% LOTC 0.0776  84% LOTC 0.08445
check: authors' stored fits                                RRRRR  V1-V3 0.01678  VOTC 0.04886  LOTC 0.08173  16% V1-V3 0.01412  84% V1-V3 0.01739  16% VOTC 0.04502  84% VOTC 0.06845  16% LOTC 0.07506  84% LOTC 0.08435
range over the five seeds, first row: V1-V3 0.0264 to 0.0264  VOTC 0.03835 to 0.03835  LOTC 0.04683 to 0.04683  16% V1-V3 0.02271 to 0.02271  84% V1-V3 0.02885 to 0.02885  16% VOTC 0.03526 to 0.03526  84% VOTC 0.04734 to 0.04734  16% LOTC 0.04133 to 0.04133  84% LOTC 0.04877 to 0.04892
authors' 79, residual vector
   shift  {'V1-V3': '19.2 [17.8, 20.3]', 'VOTC': '39 [36.8, 39.8]', 'LOTC': '44.7 [41.7, 47.9]'}
   scale  {'V1-V3': '1.79 [1.18, 2.31]', 'VOTC': '0.615 [0.512, 1.18]', 'LOTC': '0.557 [0.496, 0.618]'}
   tau1   {'V1-V3': '0.0264 [0.0227, 0.0288]', 'VOTC': '0.0384 [0.0353, 0.0473]', 'LOTC': '0.0468 [0.0413, 0.0488]'}
   n      {'V1-V3': '1.06
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7ff52f7d-94f5-404b-88c4-0e9a29050cbd/tool-results/bm1j7621v.txt; sed -n 8,120p $f
```

```
authors' 79, residual vector
   shift  {'V1-V3': '19.2 [17.8, 20.3]', 'VOTC': '39 [36.8, 39.8]', 'LOTC': '44.7 [41.7, 47.9]'}
   scale  {'V1-V3': '1.79 [1.18, 2.31]', 'VOTC': '0.615 [0.512, 1.18]', 'LOTC': '0.557 [0.496, 0.618]'}
   tau1   {'V1-V3': '0.0264 [0.0227, 0.0288]', 'VOTC': '0.0384 [0.0353, 0.0473]', 'LOTC': '0.0468 [0.0413, 0.0488]'}
   n      {'V1-V3': '1.06 [1.02, 1.16]', 'VOTC': '0.773 [0.689, 0.901]', 'LOTC': '0.699 [0.662, 0.741]'}
   sigma  {'V1-V3': '0.173 [0.164, 0.177]', 'VOTC': '0.24 [0.206, 0.274]', 'LOTC': '0.298 [0.277, 0.306]'}
   tau2   {'V1-V3': '0.137 [0.126, 0.157]', 'VOTC': '2 [0.283, 2]', 'LOTC': '1.98 [1.17, 2]'}
authors' 79, residual sum
   shift  {'V1-V3': '30 [30, 30]', 'VOTC': '30 [30, 30]', 'LOTC': '30 [30, 30]'}
   scale  {'V1-V3': '1.67 [1.43, 2.2]', 'VOTC': '0.749 [0.539, 0.815]', 'LOTC': '0.552 [0.525, 0.572]'}
   tau1   {'V1-V3': '0.0165 [0.0141, 0.0187]', 'VOTC': '0.0483 [0.0439, 0.0675]', 'LOTC': '0.0801 [0.0776, 0.0834]'}
   n      {'V1-V3': '1.04 [0.982, 1.1]', 'VOTC': '1.05 [1.01, 1.14]', 'LOTC': '0.959 [0.93, 1.05]'}
   sigma  {'V1-V3': '0.32 [0.268, 0.35]', 'VOTC': '0.366 [0.319, 0.461]', 'LOTC': '0.347 [0.29, 0.392]'}
   tau2   {'V1-V3': '0.106 [0.0729, 0.132]', 'VOTC': '0.266 [0.217, 0.344]', 'LOTC': '0.413 [0.369, 0.441]'}
check: authors' stored fits
   shift  {'V1-V3': '30 [30, 30]', 'VOTC': '30 [30, 30]', 'LOTC': '30 [30, 30]'}
   scale  {'V1-V3': '1.66 [1.4, 2.2]', 'VOTC': '0.755 [0.576, 0.78]', 'LOTC': '0.536 [0.5, 0.553]'}
   tau1   {'V1-V3': '0.0168 [0.0141, 0.0174]', 'VOTC': '0.0489 [0.045, 0.0684]', 'LOTC': '0.0817 [0.0751, 0.0844]'}
   n      {'V1-V3': '0.997 [0.942, 1.1]', 'VOTC': '1.03 [1.01, 1.13]', 'LOTC': '0.966 [0.946, 1.07]'}
   sigma  {'V1-V3': '0.316 [0.277, 0.344]', 'VOTC': '0.36 [0.294, 0.484]', 'LOTC': '0.337 [0.288, 0.411]'}
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7ff52f7d-94f5-404b-88c4-0e9a29050cbd/tool-results/bm1j7621v.txt; sed -n 121,400p $f | cut -c1-560
```

```
patient  n  long pref  long non  avg pref  avg non
sub-p11 16       64.0      75.7      47.8     58.5
sub-p12  5       55.5      75.0      37.5     53.3
sub-p13  1       62.9      70.5      50.2     57.0
sub-p14  4       88.4      99.3      58.2     65.9
residual sum
  long  pref   66.3 [62.4, 70.6]
  long  non    81 [77.3, 84.9]
patient  n  long pref  long non  avg pref  avg non
sub-p11 16       61.3      73.3      45.6     58.7
sub-p12  5       52.9      72.2      37.2     56.8
sub-p13  1       76.3      82.3      54.2     60.3
sub-p14  4       87.8     103.8      58.3     70.6
[5 s]

===== 87 claim:fig8c-dn-overestimates-nonpreferred-recovery
authors' list, residual vector | (a) up to 133 ms          RRRRR  mean 12.04  17 ms 13.28  33 ms 10.83  67 ms 6.262  134 ms 17.8  267 ms 6.384  533 ms 2.563
authors' list, residual vector | (b) up to 67 ms           RRRRR  mean 10.12  17 ms 13.28  33 ms 10.83  67 ms 6.262  134 ms 17.8  267 ms 6.384  533 ms 2.563
authors' list, residual sum | (a) up to 133 ms             RRRRR  mean 14.52  17 ms 17.82  33 ms 14.47  67 ms 8.172  134 ms 17.6  267 ms 5.582  533 ms 5.568
authors' list, residual sum | (b) up to 67 ms              RRRRR  mean 13.49  17 ms 17.82  33 ms 14.47  67 ms 8.172  134 ms 17.6  267 ms 5.582  533 ms 5.568
[... 209 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/fig1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/fig2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/nb/main_nb.py'; s=open(p).read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(a,s.count(a)); s=s.replace(a,b)
r('ax[0].set_ylabel("Recovery (%), median and 68% interval")','ax[0].set_ylabel("Recovery (%)")')
r('x.set_xlabel("Interval between the images (ms)")','x.set_xlabel("Interval between the images (ms); bars: 68% interval")')
r('R7N = judged("fig7c-exponent", b7p, {"": j7c(3)})','R7N = judged("fig7c-exponent", {k: b7p[k] for k in sorted(b7p, key=lambda k: "residual sum" not in k)}, {"": j7c(3)})      # the reading adopted here first')
r('(round(100 * (B.med("long")["non"] - B.med("long")["pref"]), 1), B.p','(round(float(100 * (B.med("long")["non"] - B.med("long")["pref"])), 1), B.p')
r('''n.code(find.F_STORED, "finding-stored-figure8")
''','''n.code(find.F_STORED, "finding-stored-figure8")
n.md("Where these values come from: `mkFigure8.py` takes the factors on the prediction (setting \\"P\\") and, as the model's first response, the prediction for the fifth duration (267 ms) where the fourth (134 ms) is meant. Both are applied here to the authors' stored parameters, for the 26 electrodes.")
n.code(\'\'\'
els = CS[0.5]
for k, t in ((("DN P", "stored", False), "factors on the prediction"), (("DN", "stored", False), "factors on the stimulus")):
    for i in (3, 4):
        s = {}
        for w, kk in ((1, "pref"), (2, "non")):
            m = model({kk: els}, k, "dprime", w)[kk]; m["first"] = m["one"][:, i].copy(); s[kk] = m
        B = Boot(s, 0, same=True)
        print(f"{t:26s} first response from the {MS[i]} ms stimulus: long-term recovery, preferred and non-preferred", [round(float(B.med("long")[q]), 3) for q in ("pref", "non")])
\'\'\')
''')
open(p,'w').write(s)
p=os.environ['TMPDIR']+'/nb/dev.py'; s=open(p).read()
s=s.replace("        if c['cell_type']!='code': continue\n","        if c['cell_type']!='code': continue\n        if len(sys.argv)>1 and i>16 and not any(k in ''.join(c['source']) for k in sys.argv[1:]): continue\n")
open(p,'w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/nb/build.py; time $TMPDIR/v/bin/python $TMPDIR/nb/dev.py "SELS = {" "els = CS[0.5]" "b7p = {" "R7N =" "Fig8/intercept" 2>&1 | grep -A12 -E "===== (7[0-9]|1[0-9][0-9])|Error" | cut -c1-330
```

```
NameError: name 'nd' is not defined. Did you mean: 'np'?

===== 68 
[0 s]
Traceback (most recent call last):
  File "/tmp/claude-1001/nb/dev.py", line 22, in <module>
    try: exec(compile(s,f'cell{i}','exec'),g)
         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell73", line 1, in <module>
NameError: name 'b7p' is not defined. Did you mean: 'b7c'?

===== 73 claim:fig7c-exponent
[0 s]

===== 76 
preferred category here equals the authors' list for 26 of 26
[0 s]

===== 102 
Fig4/ttp_avg                 stored [0.105, 0.131, 0.168]  here [0.105, 0.131, 0.168]
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/nb/devcv.py <<'E'
import sys,os,json,time,pickle,traceback
sys.path.insert(0,'entries/brands-2024')
if __name__=='__main__':
    nb=json.load(open('entries/brands-2024/cross_validation.ipynb')); g={'__name__':'__main__'}
    for i,c in enumerate(nb['cells']):
        if c['cell_type']!='code': continue
        s=''.join(c['source']); t=time.time()
        s=s.replace('P = list(ex.map(summarize, SUBJECTS))','import pickle; P = pickle.load(open(os.environ["TMPDIR"]+"/P.pkl","rb"))')
        for v in ('CV3','CV1'):
            if v+' = run_cv' in s: s=s.replace('print("minutes:"',f'import pickle; pickle.dump({v},open(os.environ["TMPDIR"]+"/{v}.pkl","wb")); print("minutes:"',1)
        print('\n=====',i,flush=True)
        try: exec(compile(s,f'cell{i}','exec'),g)
        except Exception: traceback.print_exc(limit=-3)
        print(f'[{time.time()-t:.0f} s]',flush=True)
E
$TMPDIR/v/bin/python $TMPDIR/nb/devcv.py > $TMPDIR/nb/devcv.out 2>&1; date -u; cat $TMPDIR/nb/devcv.out | cut -c1-900
```

**Agent calls Bash**

```bash
cd  cat > entries/brands-2024/requirements.in <<'E'
matplotlib
numba
numpy
pandas
requests
scipy
threadpoolctl
E
cat > entries/brands-2024/entry.yaml <<'E'
schema_version: 1
name: brands-2024
type: reproduction
title: Short-term adaptation across human visual cortex in ECoG (Brands et al. 2024)
description: Tests the findings of Brands et al. (2024) on OPENNEURO:ds004194, intracranial broadband
  responses of four patients to single and repeated images. It compares response shape and recovery from
  repetition suppression between V1-V3, VOTC and LOTC, and between preferred and non-preferred image
  categories, and fits the paper's delayed normalization model and two two-channel models.
license: Apache-2.0
notebooks:
- path: reproduce_brands_2024.ipynb
  title: Reproducing Brands et al. (2024) from OPENNEURO:ds004194
  runtime_minutes: 7
- path: cross_validation.ipynb
  title: Cross-validated comparison of the models of Brands et al. (2024)
  runtime_minutes: 40
helpers:
- ecog_adaptation.py
- dn_models.py
related:
- id: openneuro:ds004194/3.0.0
  relation: uses_data
- id: doi:10.1371/journal.pcbi.1012161
  relation: reproduces
E
cat > $TMPDIR/nb/results.py <<'E'
R = {}
R["electrodes-visually-responsive"] = """**Result: reproduced.** With the Methods' threshold of 0.85 SD and the z-score taken over trials (reading (b)), 74 atlas-labelled electrodes pass (16, 11 and 47). With the six electrodes assigned by hand the counts are 80, 17, 15 and 48, against 79, 17, 15 and 47, all within 10%. The atlas-labelled total is also within 10% of the paper's 73, and 72 of the 74 are in the authors' list.

The z-score "across time samples", as the Methods word it (reading (a)), gives 97 or 111 atlas-labelled electrodes and does not match. The onset threshold (0.85 or 1.036 SD) and the baseline (100 or 200 ms) change the total by at most one with reading (b). With the code's 200 ms baseline the 73 electrodes are exactly the paper's per patient (38, 5, 7, 23), and all are in the authors' list.

The shares of atlas-labelled electrodes included (38, 67, 100 and 74%) do not match the 14 to 57% the Methods report. No electrode labelled PHC or IPS passes, so the unclear place of these areas does not matter."""
R["electrodes-category-selective"] = """**Result: partially reproduced.** Within the 79 visually responsive electrodes, d' over time samples without scrambled images (readings (a) and (i)) gives 26, 8 and 1 electrodes at the three thresholds, against 26, 12 and 6. Only the first is within 10%. No other combination matches any of the three counts.

This rests on an assumption: that the selection is made within the 79, because the Data summary calls these electrodes "a subset of these electrodes". Without that limit the Methods' rule gives 55 atlas-labelled electrodes at 0.5, or 104 of all, and no count matches.

The code's rule, a variant, gives the authors' three lists exactly: 36, 19 and 8 electrodes, and 26, 12 and 6 once those that prefer scrambled images are left out. It takes d' over trials, tests the onset on the least preferred category, and asks for a z-score above 0.2 there. The paper's numbers are therefore recovered from the data, but not by the rule its Methods state. Only 14 electrodes are common to the two selections of 26. One of the authors' 26, G03 of sub-p12, is not among the 79."""
R["fig4a-transient-sustained"] = """**Result: reproduced.** For the 533 ms stimulus the level at stimulus offset is 0.21 of the peak in V1-V3, 0.41 in VOTC and 0.44 in LOTC, and over the second half of the stimulus 0.29, 0.58 and 0.59. It is below the peak everywhere and lowest in V1-V3, under both readings of the level, both electrode sets and all five seeds.

By patient, the level in LOTC is above that of V1-V3 in sub-p13 (0.43 against 0.27, second half) and equal to it in sub-p14 (0.24 against 0.23), the only two patients with electrodes in V1-V3."""
R["fig4b-time-to-peak"] = """**Result: reproduced.** Time-to-peak is 0.106 s in V1-V3, 0.131 s in VOTC and 0.168 s in LOTC, the values of the figure. V1-V3 differs from both (p 0.000 under the claim's seed, at most 0.002 over the five). VOTC and LOTC do not differ (p 0.094), as in the figure. The atlas-labelled electrodes alone and the 200 ms baseline give the same outcome.

The V1-V3 electrodes come from two patients and 34 of the 47 LOTC electrodes from a third. Within sub-p14 (14 V1-V3 and 6 LOTC electrodes) the two areas peak at the same time (0.100 s), while in sub-p13 LOTC is later (0.133 against 0.109 s). VOTC is later than V1-V3 in both."""
R["fig4c-fwhm"] = """**Result: reproduced.** The width is larger in VOTC and in LOTC than in V1-V3 at all six durations. LOTC differs significantly at all six (p 0.000) and VOTC at three (33, 267 and 533 ms, those starred in the figure). Over the five seeds VOTC is significant at two to four durations. The code's definition of half and the 200 ms baseline agree.

This rests on using the authors' list of 79 electrodes. With the 11 atlas-labelled VOTC electrodes alone, VOTC reaches significance at only one duration under three of the five seeds, which would be partial. The list is taken as the paper's selection because the paper counts 15 VOTC electrodes.

Within sub-p14 the LOTC response is no wider than that of V1-V3 at 533 ms (0.104 against 0.111 s)."""
R["fig4c-fwhm-grows-with-duration"] = """**Result: reproduced.** The width in excess of V1-V3 grows from 17 to 533 ms in LOTC (0.053 to 0.203 s) and in VOTC (0.020 to 0.221 s), and averaged over durations it is larger in LOTC (0.131 against 0.073 s). Both readings of growth, both electrode sets and all seeds agree.

The words "to a lesser degree for VOTC" hold for the average difference and for the rank correlation (0.70 against 0.94), but not for the growth itself: from 17 to 533 ms VOTC gains more (0.20 against 0.15 s), and LOTC gains more in only 18% of the resamples."""
R["fig4c-lotc-more-sustained-than-votc"] = """**Result: reproduced.** The width in LOTC exceeds that in VOTC by 0.058 s averaged over durations, by 0.080 s at 67 ms (p 0.005) and by 0.100 s at 267 ms (p 0.000). Both readings hold, also with the atlas-labelled electrodes alone. At 533 ms the two areas do not differ (p 0.343), as in the figure.

The result at 67 ms is close to the threshold of 0.008. Over the five seeds p is 0.003 to 0.011, and one seed gives a partial reproduction, so the outcome depends on the seed."""
R["fig4-dn-predicts-response-shape"] = """**Result: reproduced.** The fitted DN model's time-to-peak is 0.096, 0.127 and 0.174 s (residual vector) or 0.092, 0.125 and 0.193 s (the code's summed residual) in V1-V3, VOTC and LOTC. The width is in the same order at all six durations, and LOTC differs significantly from V1-V3 in both metrics at every duration. All readings, both electrode sets, the authors' stored fits and all seeds agree.

At 533 ms the model is much wider than the data in LOTC (0.53 against 0.31 s)."""
R["s2-single-stimulus-independent-of-preference"] = """**Result: reproduced.** For preferred and for non-preferred categories, time-to-peak and the width at 533 ms are larger in VOTC and LOTC than in V1-V3, and time-to-peak differs between V1-V3 and LOTC (p 0.000 in both). This holds for three definitions of the preferred category, both electrode sets and all seeds, and for the DN model as well.

One detail differs from S2 Fig, where VOTC differs from V1-V3 only for non-preferred stimuli. Here time-to-peak differs for both kinds (p 0.000 and 0.002). With the code's d' as the definition only the non-preferred difference is significant (p 0.013 and 0.005), as in the figure."""
R["fig5a-repetition-suppression"] = """**Result: reproduced.** In every area median recovery is below 100% at all six intervals. The largest value is 85% in V1-V3, 70% in VOTC and 72% in LOTC, at 533 ms. The slope of the fitted log curve is 0.134, 0.101 and 0.114, with 68% intervals above zero. All readings and seeds agree. The slope is positive in every patient and area."""
R["fig5b-second-response-shape"] = """**Result: reproduced.** At 533 ms ISI the second response peaks at 0.83 of the first in V1-V3, 0.77 in VOTC and 0.75 in LOTC. The area after the peak, relative to the first response (reading (a)), is 0.86, 0.68 and 0.80, highest in V1-V3.

The outcome rests on reading (a). By the time from peak to half of the peak (reading (b)) LOTC is not below V1-V3 (1.12 against 1.09), and only the peak holds, which would be partial. Reading (a) is adopted because the gap between the two responses after the peak is what the arrows of the figure and the shading in the authors' review reply mark.

The differences are small against their spread. No comparison of V1-V3 with VOTC or LOTC reaches the Methods' level of 0.008 (the smallest p is 0.013)."""
R["fig6a-recovery-at-longest-isi"] = """**Result: reproduced.** Recovery at 533 ms is 84.8% in V1-V3, 69.8% in VOTC and 71.9% in LOTC, against 88, 71 and 73% read from the figure, all within 10%. V1-V3 is above both (p 0.003 and 0.000). With all of the code's choices the values are 88.1, 71.3 and 72.6%. All readings and seeds agree."""
R["fig6b-average-recovery"] = """**Result: reproduced.** Average recovery is 60.0% in V1-V3, 51.2% in VOTC and 47.5% in LOTC, significantly higher in V1-V3 than in VOTC (p 0.003) and LOTC (p 0.000).

The comparison with VOTC is close to the threshold of 0.008. Over the five seeds p is 0.003 to 0.008, and one seed gives a partial reproduction. The outcome also rests on the authors' list of electrodes: with the atlas-labelled electrodes alone VOTC does not differ significantly (p 0.016, partial under all seeds). The running average for the first response, reading (b), gives p 0.005 and partial under three of the five seeds. The size of the difference is about 9 points in every reading. With all of the code's choices it is 11 points and significant under every seed.

VOTC varies most between patients, from 34% to 73%."""
R["fig6c-long-term-recovery"] = """**Result: reproduced.** Long-term recovery is 91.4% in V1-V3, 74.9% in VOTC and 74.5% in LOTC (figure: 94, 76, 75%), significantly higher in V1-V3 than in both (p 0.000). All readings, both electrode sets and all seeds agree.

By patient, LOTC is below V1-V3 in sub-p13 (73 against 88%) but above it in sub-p14 (102 against 93%). VOTC is below V1-V3 in both."""
R["fig6-dn-predicts-recovery"] = """**Result: reproduced.** The DN model's average recovery is higher in V1-V3 than in LOTC (61.8 against 55.7%, p 0.000), and its long-term recovery is higher in V1-V3 (95.5%) than in VOTC (80.0%, p 0.001) and LOTC (77.1%, p 0.000). With the summed residual the values are 64.9 and 56.1%, and 97.5, 82.7 and 76.7%. Both give the outcome under all five seeds, as do the authors' stored fits. With the atlas-labelled electrodes alone it holds under the claim's seed, and one or two of the other seeds give a partial reproduction.

As in the figure, the model's average recovery in VOTC does not differ significantly from that in V1-V3 (p 0.039)."""
R["fig6b-dn-underestimates-suppression"] = """**Result: reproduced.** The DN model's average recovery is above that of the data in VOTC (5.3 points with the residual vector, 8.7 with the summed residual) and in LOTC (8.2 and 8.6 points), under all readings and seeds. The 68% intervals over resamples are above zero.

The excess in LOTC is largest at 17 and 33 ms (11 to 15 points), in line with the paper's suggestion of over-predicted recovery at short intervals. In VOTC it is about as large at 134 and 533 ms as at 17 and 33 ms, so the suggestion fits less well there."""
R["s4-s5-area-differences-by-preference"] = """**Result: reproduced.** In the data, V1-V3 exceeds VOTC and LOTC in average recovery by 17 and 22 points for preferred stimuli and by 5 and 9 for non-preferred, and in long-term recovery by 33 and 36 against 11 and 11 points. The model shows the same (14 and 12 against 1 and 4 points, and 28 and 27 against 9 and 16). All readings and seeds agree."""
R["fig7ab-slower-normalization"] = """**Result: reproduced.** In the fitted model the drive reaches half of its maximum after 0.088 s in V1-V3, 0.139 s in VOTC and 0.154 s in LOTC, and the normalization pool after 0.191, 0.301 and 0.285 s. At the second onset, 533 ms ISI, 0.07 of the pool's maximum remains in V1-V3, 0.56 in VOTC and 0.58 in LOTC. With the summed residual the lingering values are 0.03, 0.34 and 0.45, near the 0.17, 0.35 and 0.5 of the figure in the higher areas and lower in V1-V3. Both residuals, both measures of the rise and both electrode sets agree."""
R["fig7c-tau1"] = """**Result: reproduced.** The median tau1 is 0.026 s in V1-V3, 0.038 s in VOTC and 0.047 s in LOTC with the residual vector, and 0.017, 0.048 and 0.080 s with the summed residual. The 68% intervals of VOTC and LOTC do not overlap that of V1-V3. All readings and seeds agree.

Within sub-p14 LOTC is 0.039 against 0.029 s in V1-V3 with the residual vector, and 0.027 against 0.015 s with the summed one."""
R["fig7c-exponent"] = """**Result: partially reproduced.** The two readings of the residual differ, so the outcome rests on an assumption. With the code's summed residual, adopted because the linked code settles what the Methods leave open, the median n is 1.04 in V1-V3, 1.05 in VOTC and 0.96 in LOTC: higher in VOTC only, by 0.01, and with overlapping 68% intervals in all three areas. The parameters the authors stored give the same picture (1.00, 1.03, 0.97).

With the residual vector, the usual least squares, n is 1.06, 0.77 and 0.70, lower in both higher areas. That would be not reproduced, and it agrees in direction with Figure 7C and not with the text. No reading supports the text's sentence that n is higher in both areas.

The other parameters bear on the doubt about the figure. Its "tau2" of 30, 30 and 41 looks like the shift: in the authors' stored fits the shift is 30 samples for every electrode, because the code truncates it to whole samples and so never moves it. The fitted tau2 is below 0.5 s with the summed residual and reaches its upper bound of 2 s in VOTC with the vector. Sigma is 0.17 to 0.37 in all fits, far from its bound of 1."""
R["fig8-preferred-long-term-recovery"] = """**Result: reproduced.** Over the authors' 26 category-selective electrodes long-term recovery is 59.7% for preferred and 77.4% for non-preferred categories (p 0.000; figure: about 62 and 78%). Average recovery is lower too (40.6 against 49.8%, p 0.000). The electrodes selected by the Methods' rule give a larger difference (47.8 against 76.5%). All readings and seeds agree. Of the patients, three show the effect and sub-p13, with one electrode, does not."""
R["fig8c-difference-at-long-isi"] = """**Result: reproduced.** Recovery for non-preferred exceeds that for preferred stimuli by 15.4 points at 267 and 533 ms on average, against 5.8 at the four shorter intervals (reading (a)), and by 11.3 against 6.8 points for the three longer against the three shorter (reading (b)). Both selections and all seeds agree. Most of it is the 20.6 points at 533 ms."""
R["fig8-dn-predicts-preference-effect"] = """**Result: reproduced.** The DN model's long-term recovery is 68.3% for preferred and 81.5% for non-preferred categories (p 0.000) with the residual vector, and 66.3 and 81.0% with the summed residual (figure: about 68 and 80%). Both selections, the authors' stored fits and all seeds agree.

When the category factors scale the prediction in place of the stimulus, the code's last setting, the difference is 1.3 points and not significant (p 0.263), as expected."""
R["fig8c-dn-overestimates-nonpreferred-recovery"] = """**Result: reproduced.** For non-preferred stimuli the model's recovery is above that of the data by 12.0 points on average over the four intervals up to 133 ms (reading (a)) and by 10.1 up to 67 ms (reading (b)). With the summed residual it is 14.5 and 13.5 points. The 68% intervals are above zero, and all readings and seeds agree. At 267 and 533 ms the excess is 6.4 and 2.6 points. "Slightly" is the paper's word; the excess is a quarter to a third of the measured recovery at these intervals."""
R["s7-s8-preference-effect-by-threshold"] = """**Result: reproduced.** The difference in long-term recovery is 17.4, 16.9 and 24.0 points in the data at thresholds 0.5, 0.75 and 1, and 13.1, 15.2 and 21.0 in the model, significant at each (p 0.000). It is larger at 1 than at 0.5 in both (reading (a)). In the data it does not rise at each step (reading (b)), as in the figures. All readings and seeds agree.

The highest threshold has six electrodes from three patients. The Methods' rule leaves one electrode there, so this claim is judged on the authors' lists only. At 0.75 that rule gives 8 electrodes and a difference of 40.7 points."""
R["fig9-lingering-normalization-preferred"] = """**Result: reproduced.** At the second onset, 533 ms ISI, the lingering normalization is 2.7 times sigma^n for preferred and 0.8 times for non-preferred stimuli (residual vector), or 2.4 and 0.7 (summed residual). The 68% interval of the difference is above zero in all readings and seeds. The input drive is 2.8 times larger for preferred stimuli. With the least preferred category alone, as in the code, the ratios are 2.7 and 0.38, close to the 2.5 and 0.4 of the figure."""
R["s1bc-two-channel-response-shape"] = """**Result: partially reproduced.** The narrower widths hold. At 533 ms the A+S model's VOTC response is 0.21 s wide against 0.32 s in the data, and closer to its own V1-V3 width (0.11 s) than the neural widths are to each other.

The offset response does not hold as the criterion reads it. After the 533 ms stimulus the model has a local maximum above the level at offset in every area with the residual vector (0.03, 0.07 and 0.23 of the peak in V1-V3, VOTC and LOTC), but the data have a small one in every area too (0.03, 0.01 and 0.02). In LOTC the model's is about 14 times that of the data, so an offset response the data lack in size is there.

The outcome rests on taking the 533 ms stimulus, the first reading of the criterion and the longest one. After the 267 ms stimulus the data have no such maximum, and the model has one of 0.01 to 0.03 of the peak in one area, which would be a reproduction. That small effect vanishes under one of the five seeds and in the authors' stored fits."""
R["s1d-two-channel-recovery"] = """**Result: reproduced.** The A+S model's average recovery is 83, 78 and 78% in V1-V3, VOTC and LOTC against 60, 51 and 47% in the data. With the residual vector its area medians span 5.3 points at 17 ms and 5.0 at 533 ms, and with the summed residual 22.0 and 1.1.

The excess recovery is clear under every reading. The second part is not: with the residual vector the two ranges are almost equal, one of the five seeds reverses them, and with the atlas-labelled electrodes alone they are reversed (3.7 against 5.7 points), which would be partial. The outcome therefore depends on the seed and rests on the authors' list of electrodes. With the code's residual, and in the authors' stored fits (22.4 against 0.1 points), the areas differ at short intervals only, as the paper says."""
R["f-coord"] = """**Result: 33 of the 85 rows of `electrodes_visuallyResponsive_manuallyAssigned.txt` carry the coordinates of another electrode** (14 of 38 in sub-p11, 3 of 15 in sub-p13, 16 of 25 in sub-p14), up to 142 mm from their own. The entry with the electrode's name in `coordinates.txt` agrees with the BIDS `electrodes.tsv` to 1.4, 4.3 and 3.8 mm in the median, the listed one only to 7.0, 11.0 and 15.6 mm. The area labels in the same rows are not affected: the notebook takes them by name from `electrodes.txt`."""
R["f-input"] = """**Result: every `data.txt` leaves out trials that belong to its electrode**, 20 in the median (3 to 49). Leaving out the other electrode's excluded trials as well reproduces the files to 1e-5. The effect is small: the correlation with the correct time courses is 0.992 in the median and 0.937 at worst."""
R["f-stored"] = """**Result: the stored model values are not those of the paper's figures.** They are 0.54 and 0.55 for preferred and non-preferred stimuli, where Figure 8D shows about 0.68 and 0.80 and this notebook finds 0.67 and 0.81 from the authors' own stored parameters. The two settings named above reproduce the stored values (0.547 and 0.555), so the files come from a later run of the script with other settings."""
SUMMARY = SUMMARY_CV = "(pending)"
E
echo ok
```

```
Tue Dec 29 21:08:06 UTC 2026

===== 1
seconds: 1 | authors' list: {'V1-V3': 17, 'VOTC': 15, 'LOTC': 47} | rule (V), atlas-labelled: {'V1-V3': 16, 'VOTC': 11, 'LOTC': 47}
[2 s]

===== 3
V1-V3 17 electrodes, {'sub-p11': 0, 'sub-p12': 0, 'sub-p13': 3, 'sub-p14': 14} | time courses missing: 0 | range of the mean time courses -0.87 to 41.5
VOTC 15 electrodes, {'sub-p11': 4, 'sub-p12': 3, 'sub-p13': 4, 'sub-p14': 4} | time courses missing: 0 | range of the mean time courses -0.89 to 21.8
LOTC 47 electrodes, {'sub-p11': 34, 'sub-p12': 4, 'sub-p13': 3, 'sub-p14': 6} | time courses missing: 0 | range of the mean time courses -0.78 to 51.3
electrodes that pass the rule and are not in the authors' list: [('sub-p11', 'GB107'), ('sub-p12', 'G03')]
[0 s]

===== 4
values the authors stored for S1A Fig (DN, A+S, L+Q; without and with scaling):
   V1-V3 [[0.352, 0.462], [0.33, 0.349], [0.122, 0.236]]
   VOTC [[0.098, 0.255], [0.082, 0.266], [0.057, 0.16]]
   LOTC [[0.282, 0.382], [0.23, 0.304], [0.067, 0.147]]
[0 s]

[... 64 more lines not kept]
```

```
ok
```

**Agent calls Bash**

```bash
cd  ls schema* tools docs | head -60; cat > $TMPDIR/co.py <<'E'
import sys; sys.path.insert(0,'entries/brands-2024')
from ecog_adaptation import *
import collections
v=authors_lists()['visual']
for s in SUBJECTS:
    c={w[0]:tuple(map(float,w[1:4])) for w in map(str.split,fetch(BRANDS+f'data_subjects/{s}/coordinates.txt').decode().splitlines()) if len(w)>3}
    k=collections.Counter(c.values()); print(s,len(c),[ (x,n,[e for e in c if c[e]==x][:12]) for x,n in k.items() if n>1 or abs(x[1])>115])
    l=v[v.subject==s]; print('  listed there:',[(e,(x,y,z)) for e,x,y,z in zip(l.electrode,l.x,l.y,l.z) if y>100])
E
$TMPDIR/v/bin/python -I $TMPDIR/co.py; sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | head -60
```

**Agent calls Bash**

```bash
cd  ls schemas 2>/dev/null; f=$(ls schemas/*attempt* schema/*attempt* 2>/dev/null | head -1); echo $f; [ -n "$f" ] && cat $f | head -330; grep -n "def \|too long\|len(" tools/entry.py | head -60
```

```
docs:
agents
archives
archives.md
author-responses.md
badges.md
conversion-tracker.md
design.md
encore.md
fixing-conversions.md
outside-runs.md
paper-first.md
pilot-notes
pilot-notes.md
pipeline.md
protocol.md
queue.md
replicates.md

schemas:
[... 108 more lines not kept]
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
schemas/attempt.schema.json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "One attempt at reproducing the claims of a target",
  "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "id",
    "datasets",
    "paper",
    "date",
    "provenance",
    "outcomes"
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
T=os.environ['TMPDIR']+'/nb/'
p=T+'find.py'; s=open(p).read()
a="print(L.columns.tolist())'''"
assert s.count(a)==1
s=s.replace("    for i in np.flatnonzero(bad)[:3]:","    if bad.any():\n        i = int(np.nanargmax(off)); print(\"      farthest:\", l.electrode.iloc[i], \"listed\", xyz[i].round(1), \"| by name\", own[i].round(1))\n    print(\"      entries at the placeholder (-90, 126, 72):\", [n for n in order if tuple(c[n]) == (-90, 126, 72)], \"| of which listed:\", [n for n, z in zip(l.electrode, xyz) if tuple(z) == (-90, 126, 72)])\n    for i in np.flatnonzero(bad)[:3]:")
s=s.replace(a,"'''")
open(p,'w').write(s)
p=T+'cv_nb.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('"""jobs: (model, scaling, residual, seed of the folds). -> {job: {electrode: R2}}"""','"""jobs: (model, scaling, residual, seed of the folds[, corrected model]). -> {job: {electrode: R2}}"""')
r('j[1], j[2], False) for j in jobs','j[1], j[2], len(j) > 4) for j in jobs')
r('''for res in ("vector", "sum"):
    print("residual", res, "| electrodes in which DN predicts better:"''','''CORR = run_cv([(m, True, "vector", sd, "corrected") for m in ("L+Q", "A+S")])
rng = np.random.default_rng(sd + 1); b = {"DN": medians(CV1["DN", True, "vector", sd], LIST79, rng), **{j[0]: medians(r, LIST79, rng) for j, r in CORR.items()}}
print("\\\\nvariant: L+Q with a squared transient channel, A+S with the decay restarting at the condition's own ISI (residual vector, authors' 79)")
for a in AREAS:
    print(f"  {a:6s} " + "  ".join(f"{m} {fmt(b[m][a])}" for m in NAMES) + f"  | p DN/L+Q {sign_p(b['DN'][a] - b['L+Q'][a]):.3f}, DN/A+S {sign_p(b['DN'][a] - b['A+S'][a]):.3f}")
for res in ("vector", "sum"):
    print("residual", res, "| electrodes in which DN predicts better:"''')
s=s.replace('print("\\\\nvariant: L+Q with','print("\\nvariant: L+Q with')
open(p,'w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/nb/build.py
cat > $TMPDIR/nb/devc.py <<'E'
import sys,os,json,pickle
sys.path.insert(0,'entries/brands-2024')
if __name__=='__main__':
    nb=json.load(open('entries/brands-2024/cross_validation.ipynb')); g={'__name__':'__main__'}
    for i,c in enumerate(nb['cells']):
        if c['cell_type']!='code' or 'CV3 = run_cv' in ''.join(c['source']): continue
        s=''.join(c['source'])
        s=s.replace('P = list(ex.map(summarize, SUBJECTS))','import pickle; P = pickle.load(open(os.environ["TMPDIR"]+"/P.pkl","rb"))')
        if 'CV1 = run_cv' in s: s='\n'.join('import pickle; CV1 = pickle.load(open(os.environ["TMPDIR"]+"/CV1.pkl","rb"))' if l.startswith('CV1 = run_cv') else l for l in s.split('\n'))
        exec(compile(s,f'c{i}','exec'),g)
E
(time $TMPDIR/v/bin/python $TMPDIR/nb/devc.py) 2>&1 | grep -A6 -E "variant: L|Error|real"; $TMPDIR/v/bin/python $TMPDIR/nb/tf.py F_COORD $TMPDIR/nb | grep -E "farthest|placeholder"; date -u
```

```
SyntaxError: unterminated string literal (detected at line 21)

real	0m3.099s
user	0m1.876s
sys	0m0.267s
      farthest: PT01 listed [-4. 64. 15.] | by name [-28.  -71.3 -18.7]
      entries at the placeholder (-90, 126, 72): ['GB005', 'GB034'] | of which listed: ['GB034']
      entries at the placeholder (-90, 126, 72): ['DAM04'] | of which listed: []
      farthest: DPM03 listed [-23. -45. -10.] | by name [-41.2 -44.4 -15.2]
      entries at the placeholder (-90, 126, 72): [] | of which listed: []
      farthest: DLSL02 listed [-41.   2.  -2.] | by name [-24.9 -51.1 -15.1]
      entries at the placeholder (-90, 126, 72): [] | of which listed: []
Tue Dec 29 21:09:05 UTC 2026
```

**Agent calls Bash**

```bash
cd  grep -n 'nvariant: L+Q' $TMPDIR/nb/cv_nb.py | cut -c1-60; python3 - <<'E'
import os,re
p=os.environ['TMPDIR']+'/nb/cv_nb.py'; s=open(p).read()
s=re.sub(r'print\("\\*nvariant: L\+Q with',lambda m:'print("\\\\nvariant: L+Q with',s)
open(p,'w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/nb/build.py; (time $TMPDIR/v/bin/python $TMPDIR/nb/devc.py) 2>&1 | grep -A5 -E "variant: L|Error|real"; date -u
```

```
89:print("\nvariant: L+Q with a squared transient channel, A
variant: L+Q with a squared transient channel, A+S with the decay restarting at the condition's own ISI (residual vector, authors' 79)
  V1-V3  DN 0.519 [0.494, 0.541]  L+Q 0.418 [0.379, 0.467]  A+S 0.532 [0.492, 0.543]  | p DN/L+Q 0.025, DN/A+S 0.398
  VOTC   DN 0.312 [0.236, 0.418]  L+Q 0.233 [0.161, 0.333]  A+S 0.318 [0.206, 0.382]  | p DN/L+Q 0.235, DN/A+S 0.450
  LOTC   DN 0.429 [0.399, 0.478]  L+Q 0.306 [0.246, 0.346]  A+S 0.424 [0.381, 0.453]  | p DN/L+Q 0.017, DN/A+S 0.381
residual vector | electrodes in which DN predicts better: {'L+Q': {'V1-V3': '17 of 17', 'VOTC': '15 of 15', 'LOTC': '47 of 47'}, 'A+S': {'V1-V3': '9 of 17', 'VOTC': '12 of 15', 'LOTC': '39 of 47'}}
   median R2 by patient: {'sub-p11': {'DN': 0.357, 'L+Q': 0.215, 'A+S': 0.359}, 'sub-p12': {'DN': 0.407, 'L+Q': 0.159, 'A+S': 0.385}, 'sub-p13': {'DN': 0.506, 'L+Q': 0.391, 'A+S': 0.487}, 'sub-p14': {'DN': 0.506, 'L+Q': 0.311, 'A+S': 0.515}}
--
real	2m10.260s
user	8m5.484s
sys	0m5.236s
Tue Dec 29 21:11:20 UTC 2026
```

**Agent calls Bash**

```bash
cd  cat >> $TMPDIR/nb/results.py <<'E'
R["fig3c-category-scaling"] = """**Result: reproduced.** Cross-validated R2 of the DN model rises with category scaling from 0.36 to 0.52 in V1-V3, from 0.11 to 0.31 in VOTC and from 0.30 to 0.43 in LOTC (residual vector), and from 0.35 to 0.47, 0.11 to 0.28 and 0.29 to 0.38 with the summed residual. The latter are close to the values the authors stored (0.352 to 0.462, 0.098 to 0.255, 0.282 to 0.382). Both residuals, both electrode sets and all five seeds agree.

Scaling helps in 78 of 79 electrodes with the residual vector and in all 79 with the summed one. By the sign test with electrodes drawn separately for the two models, as in the code, the gain is significant at 0.05 in V1-V3 and LOTC and not in VOTC with the residual vector (p 0.000, 0.066, 0.035), and only in V1-V3 with the summed residual. With the same electrodes drawn for both it is significant everywhere (p 0.000)."""
R["s1a-dn-against-two-channel"] = """**Result: partially reproduced.** The DN model predicts significantly better than the L+Q model in V1-V3 (R2 0.52 against 0.31, p 0.000) and in LOTC (0.43 against 0.25, p 0.005), but not better than the A+S model in V1-V3 (0.52 against 0.53, p 0.437). Two of the three comparisons hold, under both residuals, both levels, both electrode sets and all seeds.

With the summed residual, as in the code, the DN model is ahead of the A+S model in V1-V3 (0.47 against 0.39), as in the figure, but not significantly (p 0.109; p 0.034 with the same electrodes drawn for both, still above 0.01). That advantage comes from the fitting: fitted with the residual vector, the A+S model gains more than the DN model. In VOTC and LOTC the two do not differ (p 0.381 to 0.450), which agrees with "nearly on par".

The comparison with L+Q depends on the code's version of that model, which has no quadratic channel. With a squared transient channel its R2 is 0.42 in V1-V3 and 0.31 in LOTC, and the DN model is no longer significantly ahead at 0.01 (p 0.025 and 0.017), though it is better in the median. Without category scaling no comparison is significant."""
OUT = {  # claim: (short statement, outcome, assumed, seed_sensitive)
"electrodes-visually-responsive": ("79 visually responsive electrodes (17, 15, 47)", "R", 0, 0),
"electrodes-category-selective": ("26, 12 and 6 category-selective electrodes", "P", 1, 0),
"fig3c-category-scaling": ("Category scaling improves the DN model", "R", 0, 0),
"s1a-dn-against-two-channel": ("DN model better than L+Q and A+S", "P", 0, 0),
"fig4a-transient-sustained": ("Sustained response lowest in V1-V3", "R", 0, 0),
"fig4b-time-to-peak": ("Slower rise in higher areas", "R", 0, 0),
"fig4c-fwhm": ("Wider transient in higher areas", "R", 1, 0),
"fig4c-fwhm-grows-with-duration": ("The broadening grows with duration", "R", 0, 0),
"fig4c-lotc-more-sustained-than-votc": ("LOTC more sustained than VOTC", "R", 0, 1),
"fig4-dn-predicts-response-shape": ("DN model predicts the response shapes", "R", 0, 0),
"s2-single-stimulus-independent-of-preference": ("Same area differences for preferred and non-preferred images", "R", 0, 0),
"fig5a-repetition-suppression": ("Repetition suppression that recovers with the interval, in all areas", "R", 0, 0),
"fig5b-second-response-shape": ("Second response has a higher peak and weaker decay in V1-V3", "R", 1, 0),
"fig6a-recovery-at-longest-isi": ("Recovery at 533 ms of about 88, 71 and 73%", "R", 0, 0),
"fig6b-average-recovery": ("Average recovery highest in V1-V3", "R", 1, 1),
"fig6c-long-term-recovery": ("Long-term recovery highest in V1-V3", "R", 0, 0),
"fig6-dn-predicts-recovery": ("DN model predicts the recovery by area", "R", 0, 0),
"fig6b-dn-underestimates-suppression": ("DN model underestimates suppression in VOTC and LOTC", "R", 0, 0),
"s4-s5-area-differences-by-preference": ("Area differences larger for preferred images", "R", 0, 0),
"fig7ab-slower-normalization": ("Slower drive and normalization, more of it lingering, in higher areas", "R", 0, 0),
"fig7c-tau1": ("tau1 higher in VOTC and LOTC", "R", 0, 0),
"fig7c-exponent": ("Exponent n higher in VOTC and LOTC", "P", 1, 0),
"fig8-preferred-long-term-recovery": ("Lower long-term recovery for preferred categories", "R", 0, 0),
"fig8c-difference-at-long-isi": ("The preference effect is largest at long intervals", "R", 0, 0),
"fig8-dn-predicts-preference-effect": ("DN model captures the preference effect", "R", 0, 0),
"fig8c-dn-overestimates-nonpreferred-recovery": ("DN model overestimates recovery for non-preferred images", "R", 0, 0),
"s7-s8-preference-effect-by-threshold": ("The preference effect grows with the threshold", "R", 0, 0),
"fig9-lingering-normalization-preferred": ("Lingering normalization far above sigma^n for preferred images", "R", 0, 0),
"s1bc-two-channel-response-shape": ("A+S model: offset response, narrow VOTC width", "P", 1, 0),
"s1d-two-channel-recovery": ("A+S model: too much recovery, area differences at short intervals", "R", 1, 1),
}
NAME = {"R": "Reproduced", "P": "Partially reproduced", "N": "Not reproduced"}
def outtab(ids, link=False):
    return "| Claim | Outcome | Rests on an assumption | Depends on the seed |\n|---|---|---|---|\n" + "\n".join(f"| {OUT[i][0]} | {NAME[OUT[i][1]]} | {'yes' if OUT[i][2] else ''} | {'yes' if OUT[i][3] else ''} |" for i in ids)
FAIL = "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
cvids = ["fig3c-category-scaling", "s1a-dn-against-two-channel"]
nR = sum(v[1] == "R" for v in OUT.values()); nP = sum(v[1] == "P" for v in OUT.values())
SUMMARY = f"""All {len(OUT)} claims were tested: {nR} are reproduced and {nP} partially reproduced. Two of them, on cross-validated fits, are in `cross_validation.ipynb`.

{outtab(OUT)}

{FAIL}

**How the analysis differs from the paper's**

- The authors' broadband, a derivative in the dataset, is the starting point. Its recipe was checked on one run only.
- The electrodes are the 79 of the authors' list, because six of them were assigned to an area by hand. Results for the atlas-labelled electrodes alone stand beside them. Four claims have a reading in which these fewer electrodes give a weaker outcome (width, average recovery, and under some seeds the model's recovery; the A+S model's recovery with the residual vector).
- The baseline is the 100 ms of the Methods and the first response uses repeated-image trials only, as in the Methods. The code uses 200 ms and adds the different-image pairs. With the code's choices the figures' stored neural values are recovered to within 0.01.
- The models are fitted in two ways, with the residual at every sample and with the code's single summed error. They give the same outcomes except for the exponent n, where the code's way is adopted.
- The bootstrap treats electrodes as independent, as the paper does. V1-V3 electrodes come from two patients (3 and 14) and 34 of 47 LOTC electrodes from a third, so area and patient are partly the same thing. In sub-p14, with 14 V1-V3 and 6 LOTC electrodes, LOTC does not peak later, is not wider at 533 ms and does not have lower long-term recovery than V1-V3. In sub-p13 (3 and 3 electrodes) it does.

**What was found about the dataset**

- The epochs, exclusions, trial counts, stimulus timings and labels agree with the paper and with each other in all four patients.
- 33 of 85 rows of the authors' electrode list carry another electrode's coordinates.
- The model input files leave out some trials that belong to them, with a small effect.
- The stored model values of Figure 8 and S7 and S8 Figs are not those of the figures.
- Smaller problems: task names in the sidecars, undescribed rows in the electrode lists, a file of zeros and three electrodes at a placeholder position.
"""
SUMMARY_CV = f"""{outtab(cvids)}

{FAIL}

The analysis differs from the paper's in the folds, which are drawn from the claim's seed and shared by all models, and in the residual, which the Methods do not give and which is run in two ways. The other claims, the data check and the findings about the dataset are in `reproduce_brands_2024.ipynb`.
"""
E
cat > $TMPDIR/nb/rec.py <<'E'
import sys, os, yaml, re
sys.path.insert(0, os.path.dirname(__file__))
from results import *
from build import CL
M = {"electrodes-visually-responsive": [80, 17, 15, 48], "electrodes-category-selective": [26, 8, 1], "fig6a-recovery-at-longest-isi": [84.8, 69.8, 71.9]}
LISTDEV = "The electrodes are the 79 of the authors' own list in the dataset (reading (a) of the claims file, (V)), as six were assigned to an area by hand. The atlas-labelled electrodes alone were run beside them."
FIRST = "The first response is the plain mean of the conditions available at each sample (reading (a) of (S)); the code's running average (b) was run beside it. The 300-sample window for the area is from the code (time_window.txt), as the Methods give none."
RES = "The Methods do not say what the residual of the fit is. Both readings were run, the errors at all samples and the code's summed squared error with the shift truncated to whole samples."
SELD = "The electrodes and preferred categories are those of the authors' lists, which the Methods' rule does not recover. The Methods' rule within the 79 electrodes was run beside them."
DEV = {
"electrodes-visually-responsive": ["The six electrodes assigned by hand are taken from the authors' list, as the criterion allows for reading (a); the 74 others come from the rule.",
   "The z-score that matches is the code's, over trials (reading (b)). The Methods word it as across time samples (\"computed across time samples\"), which gives 97 or 111 atlas-labelled electrodes."],
"electrodes-category-selective": ["Assumed that the selection is made within the 79 visually responsive electrodes, because the Data summary says \"A subset of these electrodes\". The Methods' rule does not state it, and without it no count matches.",
   "The onset is tested on the response averaged over categories (Methods). The code's rule, which tests the least preferred category, was run as a variant."],
"fig3c-category-scaling": [LISTDEV, RES, "The folds are drawn from the claim's seed and are the same for both models. The authors' folds are not recoverable."],
"s1a-dn-against-two-channel": [LISTDEV, RES, "The two-channel models are those of the paper's code, as the criterion asks. The code's L+Q model has no quadratic channel; a version with a squared transient channel was run as a variant.",
   "The paper does not state the test. The code's sign test on bootstrap medians, with electrodes drawn separately for each model, was used at 0.01 and 0.008."],
"fig4a-transient-sustained": [LISTDEV, "The paper defines no sustained level; the two readings of the criterion were run."],
"fig4b-time-to-peak": [LISTDEV],
"fig4c-fwhm": [LISTDEV, "Assumed that the authors' list is the paper's selection, since the paper counts 15 VOTC electrodes and the rule finds 11. With the 11 alone the outcome would be partial under the claim's seed."],
"fig4c-fwhm-grows-with-duration": [LISTDEV, "The paper does not say how growth is measured; the two readings of the criterion were run."],
"fig4c-lotc-more-sustained-than-votc": [LISTDEV, "The paper does not say at how many durations the difference must hold; both readings were run."],
"fig4-dn-predicts-response-shape": [LISTDEV, RES],
"s2-single-stimulus-independent-of-preference": [LISTDEV, "The preferred category is the one with the largest maximum of the mean response (Results, \"eliciting the maximum response\"). The largest mean and the code's d' were run beside it.", RES],
"fig5a-repetition-suppression": [LISTDEV, FIRST],
"fig5b-second-response-shape": [LISTDEV, FIRST, "The paper gives no measure of the decay. Assumed reading (a), the area after the peak relative to the first response, because the arrows of Figure 5B and the shading in Additional Figure 8 of the review reply mark the gap between the two responses after the peak. Reading (b), the time from peak to half, would give a partial reproduction."],
"fig6a-recovery-at-longest-isi": [LISTDEV, FIRST, "The expected values are read from the figure, as the claims file says."],
"fig6b-average-recovery": [LISTDEV, FIRST, "Assumed the authors' list, for the reason given under fig4c-fwhm. With the atlas-labelled electrodes alone the outcome would be partial."],
"fig6c-long-term-recovery": [LISTDEV, FIRST],
"fig6-dn-predicts-recovery": [LISTDEV, RES, "The model's first response is its prediction for one 134 ms stimulus, which equals the mean of the conditions up to the second onset."],
"fig6b-dn-underestimates-suppression": [LISTDEV, FIRST, RES],
"s4-s5-area-differences-by-preference": [LISTDEV, FIRST, RES, "Preferred category as under s2-single-stimulus-independent-of-preference."],
"fig7ab-slower-normalization": [LISTDEV, RES, "The paper defines no measure of the rise. The time to half of the maximum and to 90% were run."],
"fig7c-tau1": [LISTDEV, RES],
"fig7c-exponent": [LISTDEV, RES + " Assumed the code's, because the linked code settles a detail the Methods leave open (protocol, reader, step 2). With the errors at all samples the outcome would be not reproduced."],
"fig8-preferred-long-term-recovery": [SELD, FIRST],
"fig8c-difference-at-long-isi": [SELD, FIRST, "Longer is not defined; both readings were run."],
"fig8-dn-predicts-preference-effect": [SELD, RES, "The category factors scale the stimulus, as in the text. The code's last setting scales the prediction and was run as a variant with the authors' stored parameters."],
"fig8c-dn-overestimates-nonpreferred-recovery": [SELD, FIRST, RES, "Shorter is not defined; both readings were run."],
"s7-s8-preference-effect-by-threshold": ["The electrodes are those of the authors' lists. The Methods' rule leaves one electrode at a threshold of 1 and cannot be judged there.", FIRST, RES],
"fig9-lingering-normalization-preferred": [SELD, RES],
"s1bc-two-channel-response-shape": [LISTDEV, RES, "The paper defines no offset measure. Assumed the 533 ms stimulus, the first reading of the criterion and the longest stimulus, as the text speaks of longer durations. After the 267 ms stimulus the outcome would be reproduced under the claim's seed."],
"s1d-two-channel-recovery": [LISTDEV, FIRST, RES, "Assumed the authors' list, for the reason given under fig4c-fwhm. With the atlas-labelled electrodes alone and the residual at every sample the outcome would be partial."],
}
EXTRA = {
"fig4c-lotc-more-sustained-than-votc": " Under seeds +0, +1000, +2000, +3000 and +4000 the outcomes are reproduced, partial, reproduced, reproduced, reproduced; the difference at 67 ms is 0.080 to 0.082 s and at 267 ms 0.100 to 0.102 s.",
"fig6b-average-recovery": " Under seeds +0, +1000, +2000, +3000 and +4000 the outcomes are reproduced, reproduced, partial, reproduced, reproduced; the medians are 60.0 to 60.1% (V1-V3), 51.0 to 51.3% (VOTC) and 47.4 to 47.6% (LOTC).",
"s1d-two-channel-recovery": " Under seeds +0, +1000, +2000, +3000 and +4000 the outcomes are reproduced, reproduced, reproduced, partial, reproduced; the range over areas is 5.1 to 5.5 points at 17 ms and 5.0 to 5.4 at 533 ms.",
"fig4b-time-to-peak": " Over the five seeds the medians do not change.",
"fig6a-recovery-at-longest-isi": " Over the five seeds the values are 84.7 to 85.0, 69.6 to 70.0 and 71.9 to 72.1%.",
"fig6c-long-term-recovery": " Over the five seeds the values are 91.3 to 91.5, 74.9 and 74.4 to 74.6%.",
"fig8-preferred-long-term-recovery": " Over the five seeds the values are 59.6 to 59.7 and 76.9 to 77.5%.",
"fig3c-category-scaling": " Over five draws of the folds the gain is 0.147 to 0.153, 0.203 to 0.206 and 0.125 to 0.131 (residual vector); the summed residual was run with one draw.",
"s1a-dn-against-two-channel": " Over five draws of the folds the DN minus A+S difference in V1-V3 is -0.022 to -0.002 (residual vector); the summed residual was run with one draw.",
}
OPEN = {
"electrodes-category-selective": " Open question for the authors: which rule gave 26, 12 and 6, since the Methods' does not.",
"fig5b-second-response-shape": " Open question for the authors: what measure of decay the sentence rests on.",
"fig7c-exponent": " Open question for the authors: which fits Figure 7C shows, whether its panels carry the right names, and whether the text or the figure is right about n.",
"s1bc-two-channel-response-shape": " Open question for the authors: how an offset response is to be told from the small bump the data also show after 533 ms.",
"fig4c-fwhm": "", "fig6b-average-recovery": "",
"s1d-two-channel-recovery": " Open question for the authors: what the residual was, since the ranges are almost equal with the errors at all samples.",
}
def note(i):
    t = R[i]
    t = re.sub(r"\*\*Result: [^*]*\*\*\s*", "", t).replace("\n\n", " ").replace("`", "")
    return re.sub(r"\s+", " ", t).strip() + EXTRA.get(i, "") + OPEN.get(i, "")
full = {"R": "reproduced", "P": "partially_reproduced"}
outs = []
for i in CL:
    o = dict(claim=i, outcome=full[OUT[i][1]], notebook="cross_validation.ipynb" if i in cvids else "reproduce_brands_2024.ipynb", output="claim:" + i)
    if i in M: o["measured"] = M[i]
    o["notes"] = note(i); o["deviations"] = DEV[i]
    if OUT[i][2]: o["assumed"] = True
    if OUT[i][3]: o["seed_sensitive"] = True
    outs.append(o)
nbk = "reproduce_brands_2024.ipynb"
data = lambda kind, sev, tag, st, about=None: {"kind": kind, **({"about": about} if about else {}), "severity": sev, "statement": st, "notebook": nbk, "output": tag}
paper = lambda kind, st, about=None: {"kind": kind, **({"about": about} if about else {}), "statement": st}
F = [
data("metadata_error", "critical", "finding-coordinates", "In electrodes_visuallyResponsive_manuallyAssigned.txt (Brands et al. derivatives), 33 of 85 rows carry the x, y, z of another electrode (14 of 38 in sub-p11, 3 of 15 in sub-p13, 16 of 25 in sub-p14), up to 142 mm from their own. The columns equal the row electrode_idx of coordinates.txt, which in these patients lists the electrodes in another order. The entry with the electrode's name agrees with the BIDS electrodes.tsv, through a fitted affine map, to 1.4 to 4.3 mm in the median, the listed one only to 7.0 to 15.6 mm. Nothing in the file shows it. The area labels are not affected."),
data("other", "minor", "finding-fit-input", "The model input files model_fit/*/data.txt leave out trials that belong to their electrode, 20 in the median (3 to 49). Besides the electrode's own excluded trials they drop those of the electrode whose row number is this electrode's position in the list, which reproduces the files to 1e-5 in all 85 electrodes. The correlation with the correct time courses is 0.992 in the median and 0.937 at worst, and the claims tested with the authors' stored parameters have the same outcomes as with new fits to the correct input. The README does not mention it.", "data"),
data("other", "major", "finding-stored-figure8", "The stored model values of Figure 8 and S7 and S8 Figs (data_figures/*/intercept_avg_model.npy) are not those of the figures. They are 0.54 and 0.55 for preferred and non-preferred stimuli, where Figure 8D shows about 0.68 and 0.80. The authors' stored parameters give 0.67 and 0.81 as the paper describes the analysis, and 0.547 and 0.555 when the factors scale the prediction and the first response is taken from the 267 ms stimulus, as mkFigure8.py does. The README says the folder holds the data used for plotting.", "data"),
data("metadata_error", "minor", "finding-task-names", "TaskName is \"prf\" in the sidecars of 13 six-category runs (6 sixcatloctemporal, 7 sixcatlocdiffisi) and \"n/a\" in the other 14, in the raw data and in the ECoGCAR and ECoGBroadband derivatives. The file names have the right task."),
data("metadata_insufficient", "minor", "finding-electrode-lists", "The README of the Brands et al. derivatives does not say that the visually responsive list holds six electrodes with varea \"none\" that are not among the paper's 79, or that the category-selective lists hold 10, 7 and 2 electrodes that prefer scrambled images and are not among the paper's 26, 12 and 6. It also misspells the folder visuallyResponsive."),
data("format_error", "minor", "finding-zero-file", "data_subjects/sub-p11/epochs_b/ holds a stray file, epochs_b_channel32-Amber\u2019s MacBook Pro.txt, of 12,638,776 bytes that are all zero. The proper file of channel 32 is beside it."),
data("metadata_error", "minor", "finding-coordinates", "Three electrodes in the coordinates.txt files have the placeholder position (-90, 126, 72), the corner of a brain volume: GB005 and GB034 in sub-p11 and DAM04 in sub-p12. GB034 is in the visually responsive list with it. Nothing marks the value as missing."),
paper("paper_inconsistency", "The Results say that the exponent n is higher in VOTC and LOTC than in V1-V3, and Figure 7C shows it lower (about 1.5, 0.7, 0.5). The parameters stored in the dataset have medians of 1.00, 1.03 and 0.97. The panel named tau2 shows 30, 30 and 41, outside the bounds of tau2 and equal to the start value of the shift, so the panels may be mislabelled. Which is right is a question for the authors."),
paper("code_mismatch", "In the paper's code the shift of every model is truncated to whole samples before the prediction is made, so its gradient is zero and it keeps its start value of 30 samples in all stored fits, though the Methods list it as fitted. The residual passed to least_squares is the summed squared error, one number, and 79 of 81 DN fits made this way stop at the limit of 500 evaluations. With the errors at all samples the fit is better in 76 of 79 electrodes and tau1, n, sigma and tau2 differ."),
paper("code_mismatch", "The numbers of category-selective electrodes (26, 12, 6) come from the code's rule and not from the Methods'. The code takes d' over trials with scrambled images among the other categories, tests onset and z-score on the least preferred category, and drops electrodes that prefer scrambled images. The Methods take d' over time and test the onset on the average response, which gives 26, 8 and 1 within the 79 electrodes and 55, 26 and 8 over all atlas-labelled ones."),
paper("code_mismatch", "The code differs from the Methods in the baseline (200 against 100 ms), the onset threshold (1.036 SD after smoothing against 0.85 SD), the half-maximum (half way between minimum and maximum) and the first response (it takes in the pairs of different images that three patients saw, which the paper does not mention). Together these move average recovery by 1 to 3 points and change no outcome."),
paper("code_mismatch", "The code's L+Q model (Models_TTC17.py) has no quadratic channel, only a weighted sum of a monophasic and a biphasic response. With the transient channel squared its cross-validated R2 rises from 0.31 to 0.42 in V1-V3 and from 0.25 to 0.31 in LOTC, and the DN model's advantage over it is no longer significant at 0.01. In the A+S model (Models_TTC19.py) the decay restarts at the interval of the condition before, not the condition's own; correcting it changes R2 by less than 0.01."),
paper("code_mismatch", "mkFigure8.py takes the prediction for the 267 ms stimulus as the model's first response where the 134 ms one is meant, and scales the prediction, not the stimulus, by category. mkFigure9.py uses the least preferred category alone for non-preferred stimuli. The text describes neither."),
paper("paper_inconsistency", "The Figure 2C legend gives 15 electrodes in V1-V3 and 17 in VOTC, the reverse of the text, S3 Table and the authors' list. The share of atlas-labelled electrodes included is given as 37% on average (14 to 57%), but the paper's own 73 electrodes are 38, 56, 100 and 74% of those labelled in the dataset. The category-selective electrodes are called a subset of the 79, but one of the 26, G03 of sub-p12, is not among them."),
paper("methods_unavailable", "The Methods do not say what the residual of the model fits is (the errors at every sample, or one summed error) or whether the shift was meant to be fitted. The outcome for n depends on it. The code's summed error was assumed for that claim. Question for the authors: which fits were intended, and which are in Figure 7C?"),
paper("methods_unavailable", "The Methods take the mean and SD of the z-score and of d' \"across time samples\" and \"over time\", which does not give the paper's electrode counts, while the code takes them over trials. Whether category-selective electrodes are chosen among the 79 is not stated and was assumed. Question for the authors: which rules gave the 79 and the 26, 12 and 6 electrodes?"),
paper("methods_unavailable", "The first response to a pair is an average over conditions whose weights the Methods do not give. The plain mean was used and the code's running average, which weights the later intervals most, was run beside it. Under the claim's seed they give the same outcomes; the comparison of V1-V3 with VOTC in average recovery is near its threshold in both. Question for the authors: is the running average intended?"),
paper("methods_unavailable", "The faster decay of the second response in higher areas (Figure 5B) and the offset response of the A+S model (S1B Fig) are stated without a measure. By the time from peak to half the decay in LOTC does not differ from V1-V3, and after the 533 ms stimulus the data have a small offset bump too. The area after the peak and the 533 ms stimulus were assumed. Question for the authors: what measures are meant?"),
paper("other", "Area and patient are partly confounded. The V1-V3 electrodes come from two patients (14 of 17 from sub-p14) and 34 of the 47 LOTC electrodes from sub-p11, who has none in V1-V3, while the bootstrap treats electrodes as independent. In sub-p14 LOTC (6 electrodes) and V1-V3 (14) have the same time-to-peak (0.100 s) and similar width at 533 ms (0.104 and 0.111 s), and long-term recovery is higher in LOTC (102 against 93%). In sub-p13 (3 and 3 electrodes) the differences go the paper's way.", "paper"),
]
rec = dict(schema_version=3, id="brands-2024-01",
  datasets=[dict(archive="openneuro", id="ds004194", version="3.0.0", doi="10.18112/openneuro.ds004194.v3.0.0", relation="primary")],
  paper="doi:10.1371/journal.pcbi.1012161", date="2026-12-29", entry="brands-2024",
  provenance=dict(kind="agent", accountable=dict(name="CatalystNeuro"), agent=dict(harness="Claude Code", model="claude-opus-5-6", protocol="pilot-20"),
     runner=dict(platform="GitHub Actions", url="https://github.com/encorescience/encore-registry/actions/runs/52598031218")),
  inputs=[dict(what="The definitions of the two-channel models, start values and bounds of the fits, epoch and stimulus sample indices, the window of the area under the curve, and the code's variants of the selection and metrics. Read as code; no data were taken from it.",
     source="https://github.com/ABra1993/tAdaptation_ECoG at commit 09cd778fac545d406cba39ba408f0f00fbe39975"),
     dict(what="The recipe of the broadband computation (bands, filter, geometric mean), used to check the dataset's broadband on one run. Read as code.",
     source="https://github.com/WinawerLab/ECoG_utils at commit 1dd4ea481ff56f1f77db75aa886017ea30eaf940")],
  outcomes=outs, findings=F)
class D(yaml.SafeDumper): pass
D.ignore_aliases = lambda *a: True
D.add_representer(str, lambda d, v: d.represent_scalar("tag:yaml.org,2002:str", v))
txt = yaml.dump(rec, Dumper=D, sort_keys=False, width=100, allow_unicode=True).replace("date: '2026-12-29'", "date: 2026-12-29")
open("attempts/brands-2024-01.yaml", "w").write(txt)
readme = f"""# Brands et al. (2024) from OPENNEURO:ds004194

Tests the findings of [Brands et al. (2024)](https://doi.org/10.1371/journal.pcbi.1012161), "Temporal dynamics of short-term neural adaptation across human visual cortex", on snapshot 3.0.0 of [OPENNEURO:ds004194](https://openneuro.org/datasets/ds004194/versions/3.0.0). The dataset holds the paper's intracranial recordings of four patients (sub-p11 to sub-p14) who saw single and repeated images of six categories, with the authors' broadband signal, electrode lists and model fits.

All {len(OUT)} claims were tested: {nR} are reproduced and {nP} partially reproduced.

{outtab(OUT)}

{FAIL}

The attempt record, with the numbers, the assumptions and the differences from the paper's method, is [`attempts/brands-2024-01.yaml`](../../attempts/brands-2024-01.yaml).

## Files

- `reproduce_brands_2024.ipynb`: the data check, 28 claims and the findings about the dataset (about 7 minutes).
- `cross_validation.ipynb`: the two claims that need cross-validated model fits (about 40 minutes).
- `ecog_adaptation.py`: loading, epochs, electrode selection, summary metrics and the bootstrap. Other notebooks on this dataset can import it.
- `dn_models.py`: the delayed normalization model and the two two-channel models, with their fits.

## Checks of the data

- Electrode, run and trial counts and the share of excluded epochs agree with the paper in all four patients.
- Epochs cut from the broadband files equal the authors' epoch files, and the excluded trials are the same.
- Stimulus durations and intervals in the events files agree with the trial names.
- In every run the trial labels fit the recording: pairs with short and long intervals are told apart by the responses (62 to 100% right), and only at chance when the labels are moved by one trial.
- The authors' broadband was recomputed from the re-referenced voltage in one run (r above 0.999).

## Problems found in the data

- 33 of 85 rows of the visually responsive electrode list carry the coordinates of another electrode. Take positions by name from the BIDS `electrodes.tsv`.
- `model_fit/*/data.txt` leaves out some trials that belong to its electrode, with a small effect.
- The stored model values of Figure 8 and S7 and S8 Figs are not those of the figures.
- The sidecars of 13 six-category runs name the task "prf", the electrode lists hold rows the README does not describe, one epoch file is all zeros, and three electrodes sit at a placeholder position.
"""
open("entries/brands-2024/README.md", "w").write(readme)
for t in (txt, readme, SUMMARY, SUMMARY_CV, *R.values()):
    for w in ("\u2014", "rather"):
        assert w not in t, (w, t[max(0, t.find(w) - 60):t.find(w) + 60])
E
$TMPDIR/v/bin/python $TMPDIR/nb/rec.py && $TMPDIR/v/bin/python $TMPDIR/nb/build.py; grep -n "—\|rather" entries/brands-2024/* | head; grep -c "" attempts/brands-2024-01.yaml; grep -nE '\*\*[^R]' <(python3 -c "
import json
for f in ('reproduce_brands_2024','cross_validation'):
    for c in json.load(open(f'entries/brands-2024/{f}.ipynb'))['cells']:
        if c['cell_type']=='markdown': print(''.join(c['source']))") | cut -c1-120 | head -20
time python tools/entry.py lock entries/brands-2024 2>&1 | tail -5; python tools/entry.py check entries/brands-2024 2>&1 | tail -20; date -u
```

```
grep: entries/brands-2024/__pycache__: Is a directory
735
5:Dataset: [OPENNEURO:ds004194](https://openneuro.org/datasets/ds004194/versions/3.0.0), snapshot **3.0.0**, doi:10.1811
48:**Do the trial labels and the recording share a clock?** A response locked to the first onset cannot tell a shift by 
49:**Broadband.** The authors' broadband is used (claims, (B)). Its recipe is checked here on one run: recomputed from t
59:**Result: reproduced.** With the Methods' threshold of 0.85 SD and the z-score taken over trials (reading (b)), 74 at
73:**Result: partially reproduced.** Within the 79 visually responsive electrodes, d' over time samples without scramble
88:**Result: reproduced.** For the 533 ms stimulus the level at stimulus offset is 0.21 of the peak in V1-V3, 0.41 in VO
98:**Result: reproduced.** Time-to-peak is 0.106 s in V1-V3, 0.131 s in VOTC and 0.168 s in LOTC, the values of the figu
108:**Result: reproduced.** The width is larger in VOTC and in LOTC than in V1-V3 at all six durations. LOTC differs sig
120:**Result: reproduced.** The width in excess of V1-V3 grows from 17 to 533 ms in LOTC (0.053 to 0.203 s) and in VOTC 
130:**Result: reproduced.** The width in LOTC exceeds that in VOTC by 0.058 s averaged over durations, by 0.080 s at 67 
140:**Result: reproduced.** The fitted DN model's time-to-peak is 0.096, 0.127 and 0.174 s (residual vector) or 0.092, 0
152:**Result: reproduced.** For preferred and for non-preferred categories, time-to-peak and the width at 533 ms are lar
162:**Result: reproduced.** In every area median recovery is below 100% at all six intervals. The largest value is 85% i
170:**Result: reproduced.** At 533 ms ISI the second response peaks at 0.83 of the first in V1-V3, 0.77 in VOTC and 0.75
182:**Result: reproduced.** Recovery at 533 ms is 84.8% in V1-V3, 69.8% in VOTC and 71.9% in LOTC, against 88, 71 and 73
190:**Result: reproduced.** Average recovery is 60.0% in V1-V3, 51.2% in VOTC and 47.5% in LOTC, significantly higher in
202:**
[... 10 more lines not kept]
```

**Agent**

The check passes with 0 errors. I'll remove the leftover bold text (only **Result** openers may be bold), then do the full run from a clean environment, about 45 minutes.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os,re
T=os.environ['TMPDIR']+'/nb/'
for f in ('main_nb.py','build.py','results.py','cv_nb.py'):
    s=open(T+f).read(); n=0
    def sub(m):
        return m.group(0) if m.group(1).startswith('Result') else m.group(1)
    s=re.sub(r'(?<![\w)\]*{ ])\*\*([A-Z0-9][^*\n{}]{2,90})\*\*',sub,s)
    s=s.replace('snapshot **3.0.0**','snapshot 3.0.0').replace("which weights the later intervals most","which weights the longest intervals most")
    open(T+f,'w').write(s)
s=open(T+'rec.py').read().replace("which weights the later intervals most","which weights the longest intervals most"); open(T+'rec.py','w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/nb/rec.py && $TMPDIR/v/bin/python $TMPDIR/nb/build.py
python3 -c "
import json,re
for f in ('reproduce_brands_2024','cross_validation'):
    n=json.load(open(f'entries/brands-2024/{f}.ipynb'))
    for c in n['cells']:
        s=''.join(c['source'])
        if c['cell_type']=='markdown':
            for m in re.findall(r'\*\*[^*]+\*\*',s):
                if not m.startswith('**Result'): print('BOLD',m)
            if 'pending' in s: print('PENDING',s[:80])
        else: compile(s,'x','exec')
"
python tools/entry.py check entries/brands-2024 | tail -3; git status --short; cat .gitignore | head -20; free -g | head -2
time python tools/entry.py all entries/brands-2024 > $TMPDIR/all.out 2>&1; tail -15 $TMPDIR/all.out; date -u
```

```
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
?? attempts/brands-2024-01.yaml
?? entries/brands-2024/
?? scripts
__pycache__/
*.pyc
.ipynb_checkpoints/
.venv/
.DS_Store
executed/
[... 25 more lines not kept]
```

**Agent**

Both notebooks pass from a clean environment (6.3 and 36 minutes). Next I'll compare the executed outputs with the numbers my conclusions were written from, and look for warnings and leaks.

**Agent calls Bash**

```bash
cd  ls -la scripts | head -3; ls executed/brands-2024; cat > $TMPDIR/cmp.py <<'E'
import json,os,re
T=os.environ['TMPDIR']
def out(f):
    L=[]; err=[]
    for i,c in enumerate(json.load(open(f'executed/brands-2024/{f}.ipynb'))['cells']):
        for o in c.get('outputs',[]):
            if o['output_type']=='stream':
                t=''.join(o['text']); (err if o['name']=='stderr' else L).append(t)
            elif o['output_type']=='error': err.append(str(o))
    return '\n'.join(L).splitlines(), err
for f,d in (('reproduce_brands_2024','dev.out'),('cross_validation','devcv.out')):
    L,err=out(f); D=set(x.rstrip() for x in open(f'{T}/nb/{d}'))
    new=[x for x in L if x.strip() and x.rstrip() not in D]
    print('#####',f,len(L),'lines, not in dev:',len(new)); print('\n'.join(x[:330] for x in new)); print('STDERR',[e[:300] for e in err])
E
python3 $TMPDIR/cmp.py
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 29 19:37 scripts
cross_validation.ipynb
reproduce_brands_2024.ipynb
result.json
##### reproduce_brands_2024 990 lines, not in dev: 17
seconds: 55 | authors' list: {'V1-V3': 17, 'VOTC': 15, 'LOTC': 47} | rule (V), atlas-labelled: {'V1-V3': 16, 'VOTC': 11, 'LOTC': 47}
seconds: 64 | electrodes fitted: 81 | fits that failed: 0
range over the five seeds, first row: V1-V3 1.04 to 1.04  VOTC 1.05 to 1.05  LOTC 0.9592 to 0.9592  16% V1-V3 0.9821 to 0.9821  84% V1-V3 1.103 to 1.103  16% VOTC 1.007 to 1.007  84% VOTC 1.139 to 1.139  16% LOTC 0.9201 to 0.9297  84% LOTC 1.05 to 1.074
own selection, non-preferred minus preferred (points) and p, data and model (vector): [(0.5, [(29.2, 0.0), (22.5, 0.0)]), (0.75, [(40.7, 0.008), (29.0, 0.0)])]
      farthest: PT01 listed [-4. 64. 15.] | by name [-28.  -71.3 -18.7]
      entries at the placeholder (-90, 126, 72): ['GB005', 'GB034'] | of which listed: ['GB034']
      entries at the placeholder (-90, 126, 72): ['DAM04'] | of which listed: []
      farthest: DPM03 listed [-23. -45. -10.] | by name [-41.2 -44.4 -15.2]
      entries at the placeholder (-90, 126, 72): [] | of which listed: []
      farthest: DLSL02 listed [-41.   2.  -2.] | by name [-24.9 -51.1 -15.1]
      entries at the placeholder (-90, 126, 72): [] | of which listed: []
factors on the prediction  first response from the 134 ms stimulus: long-term recovery, preferred and non-preferred [0.788, 0.798]
factors on the prediction  first response from the 267 ms stimulus: long-term recovery, preferred and non-preferred [0.547, 0.555]
factors on the stimulus    first response from the 134 ms stimulus: long-term recovery, preferred and non-preferred [0.668, 0.81]
factors on the stimulus    first response from the 267 ms stimulus: long-term recovery, preferred and non-preferred [0.479, 0.525]
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 596,732p tools/entry.py; cat executed/brands-2024/result.json | head -40
```

```
def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
            continue
        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
    return h.hexdigest()


def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
T=os.environ['TMPDIR']+'/nb/'
p='entries/brands-2024/ecog_adaptation.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('''two templates, the mean responses to each in the other runs, over the responsive electrodes. Returns the share
    right with the run's own labels and with the labels moved by one trial."""''','''two templates, the mean responses to each in the other runs, over the responsive electrodes. Returns the share
    right with the run's own labels and with the labels moved by one trial. Then, with all trials and the templates of
    all twelve conditions from the other runs, the squared error of the run for its own labels and for labels moved
    by 1 to 10 trials either way: the number of moves that fit as well or better (0 when the labels are right), and how
    far the own error lies below the mean of the moved ones, in their SDs."""''')
r('''        out.append((s.sub, r, int(k.sum()), *right))
''','''        cond = lev + 6 * two
        tem = np.array([np.nanmean(z[~here & (cond == c)], 0)[ON:] for c in range(12)])
        good = np.isfinite(z[idx, 0])
        cost = {m: float(((z[idx][good][:, ON:] - tem[np.roll(cond[idx], m)[good]]) ** 2).mean()) for m in range(-10, 11)}
        moved = np.array([v for m, v in cost.items() if m])
        out.append((s.sub, r, int(k.sum()), *right, int((moved <= cost[0]).sum()), float((moved.mean() - cost[0]) / moved.std())))
''')
open(p,'w').write(s)
p=T+'main_nb.py'; s=open(p).read()
r('columns=["patient", "run", "pairs", "own labels", "moved by one trial"])','columns=["patient", "run", "pairs", "own labels", "moved by one trial", "moves that fit as well", "distance (SD)"])')
r('With labels moved by one trial the share should fall to about one half.','With labels moved by one trial the share should fall to about one half. A second test uses all trials and all twelve conditions: the run\'s own labels should fit better than labels moved by 1 to 10 trials in either direction (20 moves).')
r('''"| mean moved", round(c["moved by one trial"].mean(), 2))''','''"| mean moved", round(c["moved by one trial"].mean(), 2),
      "| runs in which some move fits as well as the own labels:", int((c["moves that fit as well"] > 0).sum()), "of", len(c), "| smallest distance", round(c["distance (SD)"].min(), 1), "SD")''')
open(p,'w').write(s)
p=T+'results.py'; s=open(p).read()
r("No other combination matches any of the three counts.","Counting scrambled images among the other categories (reading (ii)) changes nothing. No combination with d' over trials, or outside the 79, matches any of the three counts.")
r("Sigma is 0.17 to 0.37 in all fits, far from its bound of 1.","The medians of sigma are 0.17 to 0.37, far from its bound of 1.")
r("the difference is 1.3 points and not significant (p 0.263), as expected.","the difference is 1.3 points and not significant (p 0.263).")
open(p,'w').write(s)
E
cat > $TMPDIR/ck.py <<'E'
import sys; sys.path.insert(0,'entries/brands-2024')
from ecog_adaptation import *
from concurrent.futures import ProcessPoolExecutor
def f(sub):
    import warnings; warnings.simplefilter('ignore')
    v=authors_lists()['visual']; s=Subject(sub); y=s.psc(51)
    return clock_check(s,y,[s.names.index(e) for e in v.electrode[(v.subject==sub)&(v.varea!='none')]])
if __name__=='__main__':
    files()
    with ProcessPoolExecutor(2) as ex:
        for q in ex.map(f,SUBJECTS):
            for r in q: print(r[0],r[1],r[2],[round(x,2) for x in r[3:]])
E
time $TMPDIR/v/bin/python $TMPDIR/ck.py
```

```
sub-p11 sixcatloctemporal-01 24 [0.96, 0.67, 0, 7.71]
sub-p11 sixcatloctemporal-02 24 [0.92, 0.46, 0, 8.36]
sub-p11 sixcatloctemporal-03 24 [0.92, 0.46, 0, 9.88]
sub-p11 sixcatloctemporal-04 24 [0.83, 0.5, 0, 8.12]
sub-p11 sixcatloctemporal-05 24 [0.83, 0.58, 0, 3.97]
sub-p11 sixcatloctemporal-06 24 [0.62, 0.5, 0, 6.46]
sub-p12 sixcatloctemporal-01 24 [0.79, 0.46, 0, 6.86]
sub-p12 sixcatloctemporal-02 24 [1.0, 0.54, 0, 11.59]
sub-p12 sixcatloctemporal-03 24 [0.96, 0.75, 0, 7.8]
sub-p12 sixcatloctemporal-04 24 [0.88, 0.38, 0, 10.0]
sub-p12 sixcatlocisidiff-01 48 [0.94, 0.58, 0, 12.18]
sub-p12 sixcatlocisidiff-02 48 [0.94, 0.5, 0, 15.33]
sub-p12 sixcatlocisidiff-03 48 [0.92, 0.54, 0, 13.74]
sub-p12 sixcatlocisidiff-04 48 [0.92, 0.5, 0, 12.59]
sub-p13 sixcatloctemporal-01 24 [0.88, 0.46, 0, 17.98]
sub-p13 sixcatloctemporal-02 24 [0.88, 0.58, 0, 13.88]
sub-p13 sixcatloctemporal-03 24 [0.88, 0.46, 0, 12.92]
sub-p13 sixcatloctemporal-04 24 [0.92, 0.5, 0, 16.38]
sub-p13 sixcatlocdiffisi-01 48 [0.96, 0.44, 0, 14.97]
sub-p13 sixcatlocdiffisi-02 48 [0.9, 0.5, 0, 15.35]
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/nb/rec.py'; s=open(p).read()
a="- In every run the trial labels fit the recording: pairs with short and long intervals are told apart by the responses (62 to 100% right), and only at chance when the labels are moved by one trial.\n"
assert a in s
s=s.replace(a,"- In all 27 runs the trial labels fit the recording better than labels moved by 1 to 10 trials either way. Pairs with short and long intervals are told apart by the responses (62 to 100% right by run), and about half of them when the labels are moved by one trial.\n")
open(p,'w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/nb/rec.py && $TMPDIR/v/bin/python $TMPDIR/nb/build.py && python tools/entry.py check entries/brands-2024 | tail -3
cp executed/brands-2024/reproduce_brands_2024.ipynb $TMPDIR/prev_main.ipynb; cp executed/brands-2024/cross_validation.ipynb $TMPDIR/prev_cv.ipynb
time python tools/entry.py all entries/brands-2024 > $TMPDIR/all.out 2>&1; tail -4 $TMPDIR/all.out; date -u
python3 - <<'E'
import json,os
T=os.environ['TMPDIR']
def L(f): return [x.rstrip() for c in json.load(open(f))['cells'] for o in c.get('outputs',[]) if o['output_type']=='stream' for x in ''.join(o['text']).splitlines()]
for n,p in (('reproduce_brands_2024','prev_main'),('cross_validation','prev_cv')):
    a=L(f'executed/brands-2024/{n}.ipynb'); b=set(L(f'{T}/{p}.ipynb')); print(n,len(a)); print('\n'.join(x[:200] for x in a if x not in b))
E
python tools/entry.py check entries/brands-2024; python tools/entry.py handover entries/brands-2024; ls executed/brands-2024/handover; git status --short | grep -v '^?? \.'
```

```
0 error(s)

real	42m58.782s
user	153m9.533s
sys	3m35.906s
Installed kernelspec registry-brands-2024 in executed/brands-2024/.venv/share/jupyter/kernels/registry-brands-2024
0 error(s)
pass  reproduce_brands_2024.ipynb  (383 s)
pass  cross_validation.ipynb  (2177 s)
Tue Dec 29 22:40:37 UTC 2026
reproduce_brands_2024 786
seconds: 56 | authors' list: {'V1-V3': 17, 'VOTC': 15, 'LOTC': 47} | rule (V), atlas-labelled: {'V1-V3': 16, 'VOTC': 11, 'LOTC': 47}
patient                  run  pairs  own labels  moved by one trial  moves that fit as well  distance (SD)
sub-p11 sixcatloctemporal-01     24        0.96                0.67                       0           7.71
sub-p11 sixcatloctemporal-02     24        0.92                0.46                       0           8.36
sub-p11 sixcatloctemporal-03     24        0.92                0.46                       0           9.88
sub-p11 sixcatloctemporal-04     24        0.83                0.50                       0           8.12
sub-p11 sixcatloctemporal-05     24        0.83                0.58                       0           3.97
sub-p11 sixcatloctemporal-06     24        0.62                0.50                       0           6.46
sub-p12 sixcatloctemporal-01     24        0.79                0.46                       0           6.86
[... 37 more lines not kept]
```

**Agent**

The `brands-2024` attempt is finished: all 30 claims were tested, 26 reproduced and 4 partially reproduced, with none blocked. The entry check gives 0 errors, both notebooks pass from a clean environment, and the handover is built. I have not committed or pushed anything.

## 1. Outcomes

"Assumed" means the outcome rests on a method choice the paper leaves open. "Seed" means one of the five seeds gives a different outcome.

| Claim | Outcome | Flags |
|---|---|---|
| electrodes-visually-responsive | reproduced (80 = 17, 15, 48, against 79 = 17, 15, 47) | |
| electrodes-category-selective | **partially** (26, 8, 1 against 26, 12, 6) | assumed |
| fig3c-category-scaling | reproduced | |
| s1a-dn-against-two-channel | **partially** (DN beats L+Q, but not A+S in V1-V3) | |
| fig4a-transient-sustained | reproduced | |
| fig4b-time-to-peak | reproduced | |
| fig4c-fwhm | reproduced | assumed |
| fig4c-fwhm-grows-with-duration | reproduced | |
| fig4c-lotc-more-sustained-than-votc | reproduced | seed |
| fig4-dn-predicts-response-shape | reproduced | |
| s2-single-stimulus-independent-of-preference | reproduced | |
| fig5a-repetition-suppression | reproduced | |
| fig5b-second-response-shape | reproduced | assumed |
| fig6a-recovery-at-longest-isi | reproduced (84.8, 69.8, 71.9%, against 88, 71, 73%) | |
| fig6b-average-recovery | reproduced | assumed, seed |
| fig6c-long-term-recovery | reproduced | |
| fig6-dn-predicts-recovery | reproduced | |
| fig6b-dn-underestimates-suppression | reproduced | |
| s4-s5-area-differences-by-preference | reproduced | |
| fig7ab-slower-normalization | reproduced | |
| fig7c-tau1 | reproduced | |
| fig7c-exponent | **partially** (higher in VOTC only, by 0.01) | assumed |
| fig8-preferred-long-term-recovery | reproduced | |
| fig8c-difference-at-long-isi | reproduced | |
| fig8-dn-predicts-preference-effect | reproduced | |
| fig8c-dn-overestimates-nonpreferred-recovery | reproduced | |
| s7-s8-preference-effect-by-threshold | reproduced | |
| fig9-lingering-normalization-preferred | reproduced | |
| s1bc-two-channel-response-shape | **partially** (width holds, offset response does not) | assumed |
| s1d-two-channel-recovery | reproduced | assumed, seed |

## 2. Dataset, assumptions and questions

**Checks that passed:** trial, run and electrode counts, exclusions, epochs and stimulus timing agree with the paper in all four patients. The trial labels line up with the recording in all 27 runs.

**Problems in the data**
- **Critical:** 33 of 85 rows in the authors' visually responsive electrode list carry another electrode's x, y, z, up to 142 mm off.
- **Major:** the stored model values for Figure 8 and S7 and S8 Figs are not those in the figures (0.54 and 0.55, against about 0.68 and 0.80 in Figure 8D).
- **Minor:**
  - The model input files leave out some valid trials.
  - 13 runs have the TaskName "prf".
  - The electrode lists have rows the README does not describe.
  - One file is all zeros.
  - Three electrodes sit at a placeholder position.

**Problems in the paper or its code**
- The text and Figure 7C disagree on the exponent n.
- The code never fits the shift, and its L+Q model has no quadratic channel. With one, DN's lead over L+Q is no longer significant at 0.01.
- The category-selective counts come from the code's rule, which I recovered exactly, and not from the rule in the Methods.
- Area is partly confounded with patient. In sub-p14, the only patient with many V1-V3 electrodes, LOTC does not peak later or recover less than V1-V3.

**Assumptions**
- The authors' electrode list is the paper's selection. This decides fig4c-fwhm, fig6b-average-recovery and s1d.
- Category-selective electrodes are chosen from within the 79.
- The code's summed residual is used for the exponent.
- Decay of the second response is measured as the area after the peak.
- The A+S offset response is judged at the 533 ms stimulus.

**Questions for the paper's authors**
1. Which residual was intended, was the shift meant to be fitted, and which fits are in Figure 7C?
2. Which rules gave the 79 electrodes and the 26, 12 and 6?
3. Is the running average for the first response intended?
4. How were the decay of the second response and the offset response measured?

**Questions to a reader:** none. I found no place where the claims file misreads the paper.

## 3. Protocol points

1. **Which residual is the main one.** Reader step 2 says to follow the code where the Methods are open, but the claims file lists the code's residual second. I ran both and used the code's only where the outcomes differed.
2. **An incomplete reading.** The protocol does not say how to weigh a reading known to be incomplete, such as the atlas-only set without the six hand-assigned electrodes. I treated it as a full reading and marked the outcome assumed when it differed.
3. **`seed_sensitive` with several readings.** It is not defined which reading it refers to. I applied it to the main reading and put the others in the notes.
4. **Five seeds for slow fits.** Five fold draws under both residuals would have passed 60 minutes. The summed residual has one draw with five bootstrap seeds.
5. **Severity of silent but small errors.** The table does not cover data that are wrong with nothing showing it but little effect. I rated the model input files minor and gave the size of the effect.
6. **Text edits force a full re-run.** Correcting one sentence, even in the README, makes the executed copies stale, which cost 43 minutes here.
7. **Criterion against statement (S1B).** The data also show a small bump after 533 ms, so the criterion fails even though the model's bump in LOTC is about 14 times larger. I applied the criterion as written and said so in the notes.

## 4. Runtime and failures

- The main notebook takes 6.4 minutes and the cross-validation notebook 36 minutes. I split them so each stays under the limit.
- The full entry was run twice. The second run added a stronger check of the trial labels and corrected three sentences; all results were identical.
- No model fit failed, but 79 of 81 DN fits with the code's residual stopped at the 500-evaluation limit.
- During development, a bug in my scoring marked Figure 4A as partial. I fixed it before the full runs.
- The untracked `scripts` and dotfiles in `git status` are sandbox placeholders, not part of the entry, and should not be committed.

## End of run

89 turns, 165 minutes, $10.89 at API prices, result: success.
