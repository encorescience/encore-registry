# aksenov-2026 · author · run 48453564366

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper
```

```
<persisted-output>
Output too large (70.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/995fd46d-401d-4197-a9b7-dfa29432ea5c/tool-results/bjthbx42p.txt

Preview (first 2KB):
Thu Dec 10 02:16:08 UTC 2026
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
cat README.md | head -80; wc -l docs/design.md; ls paper claims/aksenov* entries/fouke-2025; cat claims/aksenov-2026.yaml; cat papers/datasets/aksenov-2026.yaml 2>/dev/null; ls papers/author-notes | grep aks
```

```
<persisted-output>
Output too large (44.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/995fd46d-401d-4197-a9b7-dfa29432ea5c/tool-results/bkcl3awqx.txt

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
ls paper claims/aksenov* entries/fouke-2025; cat papers/datasets/aksenov-2026.yaml 2>/dev/null; ls papers/author-notes | grep aks; ls questions | grep aks
```

```
claims/aksenov-2026.yaml

entries/fouke-2025:
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt

paper:
10.1016-j.neuroimage.2025.121676.supp-NIHMS2136823-supplement-1.docx
10.1016-j.neuroimage.2025.121676.txt
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1016/j.neuroimage.2025.121676
title: Assessing chance in neuro-vascular interactions
datasets:
- archive: dandi
  id: 001689
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/aksenov-2026.yaml"
}
```

```
1	# Claims for Aksenov, Doubovikov, Serdyukova, Gascoigne, Miller, Drobyshevsky & Linsenmeier,
2	# "Assessing chance in neuro-vascular interactions", NeuroImage (2026), 121676, on DANDI:001689.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
4	# 2026-12-08, protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access, as served by Europe PMC (PMC12863138, JATS
7	# flattened to paper/10.1016-j.neuroimage.2025.121676.txt). Main text, Methods, Table 1 and
8	# the legends of Figures 1 to 5. No PDF was supplied, so the figures were not seen. The
9	# supplement (Figures S1 to S4, and the "Supplement" the Results cite for the Lasso
10	# regression) is not under paper/ and was not read. Only one finding rests on it (Figure
11	# S4, claim figs4-no-total-synchronization), and the main text states that finding; its
12	# statistics are not in the main text.
13	#
14	# Code read: github.com/eddoubov/AssessingChanceinNeuroVascularInteractions, commit
15	# cb6269caf76e87c9f0467ba35426e028364d6bb4 (2025-09-18), linked in the Data and code
16	# availability statement. It holds PaperCode/NeuronVasomotionFunc.py (lag matrix, rolling
17	# windows, AAFT surrogates through pyunicorn, the surrogate p-value, the CMA synchronization
18	# index and participation index), "Bootstrap Testing Final.ipynb" (the rolling window
19	# correlation and Lasso analysis for recorded and surrogate experiments, single units and
20	# LFP bands) and "Output_Bootstrap_Data_fin.ipynb" (counts of Bonferroni-correlated
[... 575 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/dandi.md; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; head -c 3000 entries/fouke-2025/omr.py
```

```
# DANDI

- **Datasets.** A dandiset, identified by six digits (`000003`). Targets are the
  public dandisets whose metadata names a paper (`targets/dandisets.json`, built
  by `tools/build_targets.py` and refreshed daily by the Track DANDI workflow).
- **Versions.** A published version (`0.220126.1855`) is fixed and has a DOI,
  `10.48324/dandi.<id>/<version>`. The draft can change. Pin the version the
  paper cites, or the latest published one. For a draft, record its
  modification time under `dataset: modified` in the attempt.
- **Reading.** List the assets and read metadata with the DANDI REST API
  (`https://api.dandiarchive.org/api/dandisets/<id>/versions/<version>/` and its
  `assets/` endpoint). Read NWB files by streaming them: open each asset's S3
  URL with `remfile` and `h5py`, and read it with `pynwb`. Do not download files
  to disk.
- **In an entry.** The entry names the dataset as `dandi:<id>/<version>` under
  `related`. The helper module keeps the version in one constant.
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -200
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
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 200,400p attempts/fouke-2025-01.yaml; ls tools; ls docs
```

```
blocked_by: metadata_insufficient
  notes: The numbers come from single representative fish and trials. Fig1-S1.ipynb selects them
    by the index of a data folder and a trial number (for example DC folder 29, trial 79), and the
    dandiset gives no mapping from those folders to its subjects, nor the original file names.
- claim: fig2d-shared-architecture
  outcome: blocked
  blocked_by: data_missing
  notes: The two-photon imaging data are not in the dandiset, which holds only freely swimming
    tracking. The GitLab repository the paper names for "all behavioral and imaging data" holds
    notebooks only, and no other dandiset of this lab or paper was found on the archive.
- claim: fig2g-dsi-similar
  outcome: blocked
  blocked_by: data_missing
  notes: Imaging data not in the dandiset, nor found elsewhere (see fig2d-shared-architecture).
- claim: fig2h-fewer-motion-responsive
  outcome: blocked
  blocked_by: data_missing
  notes: Imaging data not in the dandiset, nor found elsewhere (see fig2d-shared-architecture).
- claim: fig2k-more-monocular
  outcome: blocked
[... 252 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/001689/ | python -m json.tool | head -40; curl -s "https://api.dandiarchive.org/api/dandisets/001689/versions/" | python -m json.tool | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
V=0.251225.2239; curl -s "https://api.dandiarchive.org/api/dandisets/001689/versions/$V/" | python -c "import json,sys; d=json.load(sys.stdin); [print(k, ':', json.dumps(d[k])[:800]) for k in d]"; curl -s "https://api.dandiarchive.org/api/dandisets/001689/versions/$V/assets/?page_size=200" | python -c "
import json,sys; d=json.load(sys.stdin)
for a in d['results']: print(a['path'], a['size'], a['asset_id'])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q env && . env/bin/activate && uv pip install -q pynwb remfile h5py numpy scipy pandas scikit-learn dandi matplotlib nbformat 2>&1 | tail -3; python -c "import pynwb; print(pynwb.__version__)"
```

```
4.2.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cat > $TMPDIR/peek.py <<'EOF'
import h5py, remfile, requests, sys
from pynwb import NWBHDF5IO
V="0.251225.2239"
for aid in sys.argv[1:]:
    url=f"https://api.dandiarchive.org/api/assets/{aid}/download/"
    f=remfile.File(requests.head(url,allow_redirects=True).url)
    h=h5py.File(f,'r')
    def p(n,o):
        if isinstance(o,h5py.Dataset): print(n,o.shape,o.dtype, dict(o.attrs) if o.size<0 else {k:(v if not hasattr(v,'shape') or v.size<5 else v.shape) for k,v in o.attrs.items()})
        else: print(n, {k:v for k,v in o.attrs.items() if k not in ('namespace','object_id')})
    h.visititems(p)
    io=NWBHDF5IO(file=h,load_namespaces=True); nwb=io.read(); print(nwb)
    print(nwb.subject, nwb.session_description, nwb.experiment_description)
EOF
python $TMPDIR/peek.py 456fff3e-1324-4e9b-b3dc-b89ed28051c0 2>&1 | head -150
```

```
acquisition {}
acquisition/lfp_band_1 {'comments': 'no comments', 'description': 'LFP band feature column 1 (arbitrary units).', 'neurodata_type': 'TimeSeries'}
acquisition/lfp_band_1/data (1191,) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'a.u.'}
acquisition/lfp_band_1/starting_time () float64 {'rate': np.float64(2.0), 'unit': 'seconds'}
acquisition/lfp_band_2 {'comments': 'no comments', 'description': 'LFP band feature column 2 (arbitrary units).', 'neurodata_type': 'TimeSeries'}
acquisition/lfp_band_2/data (1191,) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'a.u.'}
acquisition/lfp_band_2/starting_time () float64 {'rate': np.float64(2.0), 'unit': 'seconds'}
acquisition/lfp_band_3 {'comments': 'no comments', 'description': 'LFP band feature column 3 (arbitrary units).', 'neurodata_type': 'TimeSeries'}
acquisition/lfp_band_3/data (1191,) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'a.u.'}
acquisition/lfp_band_3/starting_time () float64 {'rate': np.float64(2.0), 'unit': 'seconds'}
acquisition/lfp_band_4 {'comments': 'no comments', 'description': 'LFP band feature column 4 (arbitrary units).', 'neurodata_type': 'TimeSeries'}
acquisition/lfp_band_4/data (1191,) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'a.u.'}
acquisition/lfp_band_4/starting_time () float64 {'rate': np.float64(2.0), 'unit': 'seconds'}
acquisition/lfp_band_5 {'comments': 'no comments', 'description': 'LFP band feature column 5 (arbitrary units).', 'neurodata_type': 'TimeSeries'}
acquisition/lfp_band_5/data (1191,) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'a.u.'}
acquisition/lfp_band_5/starting_time () float64 {'rate': np.float64(2.0), 'unit': 'seconds'}
acquisition/lfp_band_6 {'comments':
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; python $TMPDIR/peek.py 0f6aff8d-0431-4ec3-b4d6-51adf50a5303 2>&1 | grep -v specifications | head -80
```

```
acquisition {}
acquisition/single_unit_1 {'comments': 'no comments', 'description': 'Single-unit-derived column 1 (arbitrary units).', 'neurodata_type': 'TimeSeries'}
acquisition/single_unit_1/data (1200,) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'a.u.'}
acquisition/single_unit_1/starting_time () float64 {'rate': np.float64(2.0), 'unit': 'seconds'}
acquisition/single_unit_10 {'comments': 'no comments', 'description': 'Single-unit-derived column 10 (arbitrary units).', 'neurodata_type': 'TimeSeries'}
acquisition/single_unit_10/data (1200,) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'a.u.'}
acquisition/single_unit_10/starting_time () float64 {'rate': np.float64(2.0), 'unit': 'seconds'}
acquisition/single_unit_11 {'comments': 'no comments', 'description': 'Single-unit-derived column 11 (arbitrary units).', 'neurodata_type': 'TimeSeries'}
acquisition/single_unit_11/data (1200,) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'a.u.'}
acquisition/single_unit_11/starting_time () float64 {'rate': np.float64(2.0), 'unit': 'seconds'}
acquisition/single_unit_12 {'comments': 'no comments', 'description': 'Single-unit-derived column 12 (arbitrary units).', 'neurodata_type': 'TimeSeries'}
acquisition/single_unit_12/data (1200,) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'a.u.'}
acquisition/single_unit_12/starting_time () float64 {'rate': np.float64(2.0), 'unit': 'seconds'}
acquisition/single_unit_13 {'comments': 'no comments', 'description': 'Single-unit-derived column 13 (arbitrary units).', 'neurodata_type': 'TimeSeries'}
acquisition/single_unit_13/data (1200,) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'a.u.'}
acquisition/single_unit_13/starting_time () float64 {'ra
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c paper/*.txt; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuroimage.2025.121676.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuroimage.2025.121676.txt",
 "offset": 181,
 "limit": 160
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/eddoubov/AssessingChanceinNeuroVascularInteractions code && cd code && git checkout -q cb6269caf76e87c9f0467ba35426e028364d6bb4 && git log -1 --format='%H %ci' && find . -type f -not -path './.git/*' | head -50 && wc -l PaperCode/*.py; date -u
```

```
cb6269caf76e87c9f0467ba35426e028364d6bb4 2025-09-18 13:54:39 -0500
./PO2_LFP_Data/rs_exp16.csv
./PO2_LFP_Data/rs_exp18.csv
./PO2_LFP_Data/rs_exp12.csv
./PO2_LFP_Data/rs_exp32.csv
./PO2_LFP_Data/rs_exp2.csv
./PO2_LFP_Data/rs_exp11.csv
./PO2_LFP_Data/rs_exp13.csv
./PO2_LFP_Data/rs_exp7.csv
./PO2_LFP_Data/rs_exp6.csv
./PO2_LFP_Data/rs_exp1.csv
./PO2_LFP_Data/rs_exp30.csv
./PO2_LFP_Data/rs_exp43.csv
./PO2_LFP_Data/rs_exp28.csv
./PO2_LFP_Data/rs_exp24.csv
./PO2_LFP_Data/rs_exp21.csv
./PO2_LFP_Data/rs_exp19.csv
./PO2_LFP_Data/rs_exp27.csv
./PO2_LFP_Data/rs_exp4.csv
./PO2_LFP_Data/rs_exp25.csv
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat PO2_LFP_Data/README PO2_SU_Data/README 2>/dev/null; cat README* 2>/dev/null | head -50; cat PaperCode/NeuronVasomotionFunc.py; head -c 600 PO2_LFP_Data/rs_exp1.csv; echo; head -c 400 PO2_SU_Data/rs_exp1.csv; ls PaperCode
```

```
Description: PO2 and LFP band data for all 43 resting state experiments. The LFP data is smoothed and normalized in accordance with the Methodology descriped in manuscript. Data has been detrended to remove any potential slow drift.

File names: Filenames consist of "[experiment type]_exp[experiment number].csv". Experiment type is either "rs" (resting state) or "opto" (optogenetics). Experiment number denotes the unique number identifier for each distinct experiment per each experiment type. Note that all LFP data is from resting state.

Data Format: The columns denote the time (in seconds), PO2 channel (A.u.), LFP band data (A.u.) for the first column, second column, and third column to the last column, respectively. LFP band data, in order, consists of the delta, theta, alpha, beta, gamma1, gamma2, and gamma3 bands, respectively. See Methods in paper for details on frequency binning for each band.
Description: This is the repository for experiments used in the paper. Folders "PO2_SU_Data" and "PO2_LFP_Data" contain the PO2/Single Unit and PO2/LFP data for all of the 43 experiments (the single unit folder contains an additional optogenetics experiments). The folder "PaperCode" contains all the code used for analysis and generation of figures. The folder "PTX_data" contains both PO2 and LFP data pertaining to the PTX experiments (LFP data was not needed for control experiments). Each folder has a seperate README file explaining the files in more detail. Surrogate data is available at the link: https://www.dropbox.com/scl/fo/4y7m8hesbbp41qr0s1an2/AOLfZx2d770P-YOidGFmT2c?rlkey=phzrhe2xuzecalxna0vfvynr7&st=gs2p3mvt&dl=0
# Standard data science libraries
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import math
import copy as cp
import time

plt.close('all')
sns.set(color_codes=True)

from sklearn import linear_model
from sklearn.metrics import mean_squared_error
[... 252 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/PaperCode; python3 -c "
import json
nb=json.load(open('Bootstrap Testing Final.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code':
        print('#### cell',i); print(''.join(c['source']))
    else: print('#### md',i, ''.join(c['source'])[:300])
" > $TMPDIR/boot.txt; wc -l $TMPDIR/boot.txt
```

```
735 /tmp/claude-1001/boot.txt
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/boot.txt"
}
```

```
1	#### cell 0
2	# Standard data science libraries
3	import matplotlib.pyplot as plt
4	import numpy as np
5	import pandas as pd
6	import seaborn as sns
7	import math
8	import copy as cp
9	import time
10	
11	plt.close('all')
12	sns.set(color_codes=True)
13	
14	from sklearn import linear_model
15	from sklearn.metrics import mean_squared_error
16	from scipy.optimize import minimize, least_squares
17	
18	from sklearn.linear_model import Lasso, LinearRegression
19	
20	import scipy.stats as st
[... 716 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "with_labels\|kind: link\|data:" claims/fouke-2025.yaml | head; grep -rn "with_labels" docs/design.md tools/entry.py | head; ls tools/api_schemas; date -u
```

```
33:  kind: link
38:  data: with_labels
71:  data: with_labels
97:  data: with_labels
114:  data: with_labels
137:  data: with_labels
150:  data: with_labels
169:  data: with_labels
188:  data: with_labels
tools/entry.py:265:            c.get("data") == "with_labels" for c in data.get("claims", []))
tools/entry.py:311:                report.error(where, "claims take names for the dataset's codes from elsewhere (`with_labels`), so "
attempt.schema.json
author.schema.json
common.schema.json
dataset.schema.json
index.schema.json
paper.schema.json
Thu Dec 10 02:18:01 UTC 2026
```

**Agent calls Bash**

```bash
sed -n 25,75p claims/fouke-2025.yaml; sed -n 250,330p tools/entry.py
```

```
# pmc.ncbi.nlm.nih.gov).
schema_version: 2
dataset:
  archive: dandi
  id: "001453"
paper: doi:10.1016/j.cub.2025.04.027
claims:
- id: stimulus-code-link
  kind: link
  statement: The dandiset's stimulus codes can be linked to the stimuli the paper names, using
    the paper's analysis code and the protocol file of its stimulus software, and the values
    computed through that link agree with those the paper's code printed.
  source: Data and Code Availability; the paper's Fig1-S1.ipynb at GitLab commit 33a5c29
  data: with_labels
  criterion: Records are matched by the integer stimulus code. The link holds (reproduced) when
    every code the analysis uses (0 to 7, 9, 10, 11, 13 and 20) occurs in the dandiset, and the
    species' median speeds for the nine whole-field stimuli computed here are within 10% of the
    values printed in Fig1-S1.ipynb for at least 14 of the 18 species and stimulus pairs. It is
    partially reproduced for 9 to 13 pairs and not reproduced below 9. The fish cannot be
    matched one to one, as no identifier links the dandiset's subjects to the code's folders;
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; python -c "import pyunicorn" 2>&1; uv pip install -q pyunicorn 2>&1 | tail -2; python -c "
import pyunicorn, inspect
from pyunicorn.timeseries.surrogates import Surrogates
print(pyunicorn.__version__)
print(inspect.getsource(Surrogates.AAFT_surrogates)); print(inspect.getsource(Surrogates.correlated_noise_surrogates))"
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pyunicorn
ModuleNotFoundError: No module named 'pyunicorn'
1.0.0
    def AAFT_surrogates(self):
        """
        Return surrogates using the amplitude adjusted Fourier transform
        method.

        Reference: [Schreiber2000]_

        :rtype: 2D array [index, time]
        :return: The surrogate time series.
        """
        #  Create sorted Gaussian reference series
        gaussian = random.randn(self.N, self.n_time)
        gaussian.sort(axis=1)

        #  Rescale data to Gaussian distribution
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/aksenov-2026; cat entries/fouke-2025/omr.py | sed -n 60,140p
```

```
"lateral_right", "x_forward", "backward", "forward_x", "backward_right",
                   "forward_left", "lateral_left", "backward_x", "diverging", "forward_right",
                   "medial_left", "backward_left", "left", "backward_forward", "forward", "blank"]
_CODE_ORDER = [10, 3, 16, 19, 12, 11, 15, 1, 14, 4, 6, 9, 18, 8, 5, 13, 7, 2, 17, 0, 20]
STIMULUS_NAMES = dict(zip(_CODE_ORDER, _PROTOCOL_NAMES))
STIMULUS_NAMES[20] = "static"    # the protocol's "blank": 4 h without motion after the trials
LATERAL_FROM_FIGURE_CODE = {9: "lateral_right", 11: "lateral_left"}

WHOLE_FIELD = [20, 0, 5, 3, 4, 1, 7, 2, 6]     # Fig1-S1.ipynb's order for Figure 1D, G and H
RIGHTWARD, LEFTWARD = [3, 5, 4], [2, 6, 7]


def asset_urls() -> list[tuple[str, str]]:
    """(path, streaming URL) of every NWB file at the pinned version."""
    with DandiAPIClient() as client:
        dandiset = client.get_dandiset(DANDISET_ID, DANDISET_VERSION)
        return sorted((a.path, a.get_content_url(follow_redirects=1, strip_query=True))
                      for a in dandiset.get_assets() if a.path.endswith(".nwb"))


[... 62 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/aksenov-2026/neurovasc.py",
 "content": "\"\"\"Loading and the surrogate-calibrated measures of Aksenov et al. (2026) for dandiset 001689.\n\nAksenov, Doubovikov, Serdyukova, Gascoigne, Miller, Drobyshevsky & Linsenmeier, \"Assessing\nchance in neuro-vascular interactions\", NeuroImage 121676, doi:10.1016/j.neuroimage.2025.121676.\n\nThe dandiset holds, for each of 43 resting-state experiments, two NWB files of processed 2 Hz\nseries: `PO2_SU_NWB/sub-exp-N/..._ses-su.nwb` (tissue PO2 and the experiment's single units,\n1200 samples) and `PO2_LFP_NWB/sub-exp-N/..._ses-lfp.nwb` (tissue PO2 and seven LFP band\nenvelopes, `lfp_band_1` to `lfp_band_7`, 1191 samples). Files are streamed at the pinned version;\nnothing is written to disk.\n\nWhere the parameters come from (claims file `claims/aksenov-2026.yaml`, whose criteria cite the\nMethods and the code at github.com/eddoubov/AssessingChanceinNeuroVascularInteractions, commit\ncb6269c, \"Bootstrap Testing Final.ipynb\" and PaperCode/NeuronVasomotionFunc.py):\n\n- `WINDOW` 240 samples stepped by 1 (Methods, Rolling window correlation analysis, \"240 time\n  points (two minutes), with an overlapping window of 239 time points\"); windows start at 0 to\n  n - 241, as the code's createTimeWindows does (960 windows for single units).\n- `MAX_LAG` 10 samples, the unit leading PO2 (Methods, \"time lags in the positive direction, up\n  to a maximum of 5 s\"; code max_tau = 10 and detCorrSigTimeLags). Each window is z-scored, PO2\n  is taken from sample 10 of the window and the unit at lag k from sample 10 - k; the kept\n  correlation is the signed maximum over lags (code, np.argmax).\n- `LFP_SAMPLES` 1190: the code analyses LFP samples 0 to 1190 (end_ind = 1190), 950 windows.\n- Lasso: the objective of sklearn's Lasso, (1/2N)||y - Xb||^2 + alpha ||b||_1, with an\n  intercept, fitted here by coordinate descent on all windows at once (`lasso_batch`).\n  `ALPHA_METHODS` 0.05 is the Methods' objective (1/N)||y - Xb||^2 + lambda ||b||_1 with\n  lambda 0.1 (reading L-a); `ALPHA_CODE` 0.1 is the code's Lasso(alpha=0.1) (reading L-b).\n  R is the square root of R-squared (Methods, Rolling window regression analysis).\n- p-values (`surrogate_pvalues`): `N_SURR` 1000 pairs of AAFT surrogates of the window's\n  z-scored series, one PO2 surrogate per pair shared by the units, the signed maximum over the\n  same lags, and a two-sided p from the z-score of the observed value against the null's mean\n  and SD (Methods, Surrogate testing for p-values; code det_pvalue).\n- AAFT (`aaft`): Schreiber and Schmitz (2000) as implemented by pyunicorn's AAFT_surrogates,\n  which the code calls, written here in numpy so that it can be seeded and batched.\n- Synchronization index (`sync_index`): Li et al. (2007) CMA, Eq. 2 of the Methods. Reading\n  K-a (Methods): 1000 surrogates, K from 0.05/M two-sided. Reading K-b (code CMA_Sync): 100\n  surrogates smoothed by a 6-point moving average, K from 0.05/M^2 two-sided.\n- Participation index PI_i = lambda_1 v_i1^2 (Eq. 3) of the units' covariance in the window.\n- Cholesky synchronization of surrogate units (`cholesky_sync`): the Methods' Eq. 5 and 6 and\n  the code's Coincidence_Distr_Cholesky. In each window the z-scored surrogate units are\n  whitened with the Cholesky factor of their own covariance and coloured with that of the\n  recorded units in the same window (z-scored over the whole recording, as the code's X_strd).\n\"\"\"\n\nfrom __future__ import annotations\n\nimport re\nfrom concurrent.futures import ThreadPoolExecutor\n\nimport h5py\nimport numpy as np\nimport remfile\nfrom dandi.dandiapi import DandiAPIClient\nfrom scipy import stats\n\nDANDISET_ID = \"001689\"\nDANDISET_VERSION = \"0.251225.2239\"\n\nFS = 2.0                 # Hz, the files' rate\nWINDOW = 240             # samples, 2 min\nMAX_LAG = 10             # samples, 5 s\nLAGS = np.arange(MAX_LAG + 1)\nLFP_SAMPLES = 1190\nALPHA_METHODS = 0.05     # reading L-a\nALPHA_CODE = 0.1         # reading L-b\nN_SURR = 1000\nBONFERRONI = 0.05\nN_BANDS = 7\nSU_SURROGATE_MAX = 15    # Methods, \"at most 15 surrogate single units\"\n# Band order of lfp_band_1..7: the code repository's PO2_LFP_Data/README (an outside label,\n# see the link claim lfp-band-order-link).\nBANDS = [\"delta\", \"theta\", \"alpha\", \"beta\", \"gamma1\", \"gamma2\", \"gamma3\"]\n\n\n# --------------------------------------------------------------------------- loading\n\ndef asset_urls() -> dict[str, str]:\n    \"\"\"{path: streaming URL} of every NWB file at the pinned version.\"\"\"\n    with DandiAPIClient() as client:\n        dandiset = client.get_dandiset(DANDISET_ID, DANDISET_VERSION)\n        return {a.path: a.get_content_url(follow_redirects=1, strip_query=True)\n                for a in dandiset.get_assets() if a.path.endswith(\".nwb\")}\n\n\ndef _text(value) -> str:\n    value = value[()]\n    return value.decode() if isinstance(value, bytes) else str(value)\n\n\ndef load_file(path: str, url: str) -> dict:\n    \"\"\"Every TimeSeries of one file, with its metadata.\"\"\"\n    with h5py.File(remfile.File(url), \"r\") as f:\n        acq = f[\"acquisition\"]\n        names = sorted(acq, key=lambda k: (re.sub(r\"_\\d+$\", \"\", k), int(re.search(r\"(\\d+)$\", k).group(1))\n                                            if re.search(r\"\\d+$\", k) else 0))\n        out = {\n            \"path\": path,\n            \"subject_id\": _text(f[\"general/subject/subject_id\"]),\n            \"sex\": _text(f[\"general/subject/sex\"]),\n            \"age\": _text(f[\"general/subject/age\"]),\n            \"strain\": _text(f[\"general/subject/strain\"]),\n            \"species\": _text(f[\"general/subject/species\"]),\n            \"identifier\": _text(f[\"identifier\"]),\n            \"session_description\": _text(f[\"session_description\"]),\n            \"session_start\": _text(f[\"session_start_time\"]),\n            \"series\": {},\n            \"meta\": {},\n        }\n        for k in names:\n            ts = acq[k]\n            out[\"series\"][k] = ts[\"data\"][:]\n            out[\"meta\"][k] = {\n                \"unit\": ts[\"data\"].attrs.get(\"unit\"),\n                \"description\": ts.attrs.get(\"description\"),\n                \"rate\": float(ts[\"starting_time\"].attrs.get(\"rate\")) if \"starting_time\" in ts else None,\n                \"starting_time\": float(ts[\"starting_time\"][()]) if \"starting_time\" in ts else None,\n                \"has_timestamps\": \"timestamps\" in ts,\n            }\n    return out\n\n\ndef experiment_number(path: str) -> int:\n    return int(re.search(r\"sub-exp-(\\d+)\", path).group(1))\n\n\ndef load_all(workers: int = 8) -> dict:\n    \"\"\"{\"su\": {exp: file}, \"lfp\": {exp: file}} for every file in the dandiset.\"\"\"\n    urls = asset_urls()\n    with ThreadPoolExecutor(workers) as pool:\n        files = list(pool.map(lambda kv: load_file(*kv), sorted(urls.items())))\n    data = {\"su\": {}, \"lfp\": {}}\n    for f in files:\n        kind = \"su\" if f[\"path\"].startswith(\"PO2_SU_NWB\") else \"lfp\"\n        data[kind][experiment_number(f[\"path\"])] = f\n    return data\n\n\ndef su_arrays(f: dict) -> tuple[np.ndarray, np.ndarray]:\n    \"\"\"(units, n_samples x M) and PO2 (n_samples) of a single-unit file.\"\"\"\n    keys = [k for k in f[\"series\"] if k.startswith(\"single_unit_\")]\n    keys.sort(key=lambda k: int(k.rsplit(\"_\", 1)[1]))\n    return np.column_stack([f[\"series\"][k] for k in keys]), np.asarray(f[\"series\"][\"tissue_po2\"])\n\n\ndef lfp_arrays(f: dict) -> tuple[np.ndarray, np.ndarray]:\n    \"\"\"(bands, n_samples x 7 in the order lfp_band_1..7) and PO2 of an LFP file, cut to LFP_SAMPLES.\"\"\"\n    bands = np.column_stack([f[\"series\"][f\"lfp_band_{i}\"] for i in range(1, N_BANDS + 1)])\n    return bands[:LFP_SAMPLES], np.asarray(f[\"series\"][\"tissue_po2\"])[:LFP_SAMPLES]\n\n\n# --------------------------------------------------------------------------- surrogates\n\ndef aaft(x: np.ndarray, n: int, rng: np.random.Generator) -> np.ndarray:\n    \"\"\"n AAFT surrogates of each series in x (..., time) -> (n, ..., time).\n\n    pyunicorn's AAFT_surrogates: rank-map to sorted Gaussian noise, randomize Fourier phases\n    (each series its own phases), rank-map back to the sorted original values.\n    \"\"\"\n    x = np.asarray(x, dtype=float)\n    shape = (n,) + x.shape\n    t = x.shape[-1]\n    gauss = np.sort(rng.standard_normal(shape), axis=-1)\n    ranks = np.argsort(np.argsort(np.broadcast_to(x, shape), axis=-1), axis=-1)\n    rescaled = np.take_along_axis(gauss, ranks, axis=-1)\n    spec = np.fft.rfft(rescaled, axis=-1)\n    spec *= np.exp(1j * rng.uniform(0, 2 * np.pi, spec.shape))\n    pr = np.fft.irfft(spec, n=t, axis=-1)\n    ranks = np.argsort(np.argsort(pr, axis=-1), axis=-1)\n    return np.take_along_axis(np.broadcast_to(np.sort(x, axis=-1), shape), ranks, axis=-1)\n\n\n# --------------------------------------------------------------------------- windows\n\ndef zscore(a: np.ndarray, axis: int = 0) -> np.ndarray:\n    return (a - a.mean(axis=axis, keepdims=True)) / a.std(axis=axis, keepdims=True)\n\n\ndef window_starts(n: int) -> np.ndarray:\n    return np.arange(n - WINDOW)\n\n\ndef windows(a: np.ndarray, starts: np.ndarray) -> np.ndarray:\n    \"\"\"(n_samples, ...) -> (n_windows, WINDOW, ...).\"\"\"\n    idx = starts[:, None] + np.arange(WINDOW)[None, :]\n    return a[idx]\n\n\ndef lagged_corr(xw: np.ndarray, yw: np.ndarray) -> np.ndarray:\n    \"\"\"Pearson correlation of PO2 (from sample MAX_LAG) with each unit at lags 0..MAX_LAG.\n\n    xw (..., WINDOW, M) z-scored units, yw (..., WINDOW) z-scored PO2 -> (..., M, n_lags).\n    \"\"\"\n    n = WINDOW - MAX_LAG\n    y = yw[..., MAX_LAG:]\n    y = y - y.mean(axis=-1, keepdims=True)\n    y = y / np.sqrt((y ** 2).sum(axis=-1, keepdims=True))\n    out = []\n    for k in LAGS:\n        x = xw[..., MAX_LAG - k:MAX_LAG - k + n, :]\n        x = x - x.mean(axis=-2, keepdims=True)\n        x = x / np.sqrt((x ** 2).sum(axis=-2, keepdims=True))\n        out.append(np.einsum(\"...tm,...t->...m\", x, y))\n    return np.stack(out, axis=-1)\n\n\ndef best_lag(corr: np.ndarray) -> tuple[np.ndarray, np.ndarray]:\n    \"\"\"Signed maximum over lags and its lag index (code: np.argmax, not the absolute value).\"\"\"\n    k = corr.argmax(axis=-1)\n    return np.take_along_axis(corr, k[..., None], axis=-1)[..., 0], k\n\n\ndef shifted_design(xw: np.ndarray, lag: np.ndarray) -> np.ndarray:\n    \"\"\"Units at their best lag: xw (W, WINDOW, M), lag (W, M) -> (W, WINDOW - MAX_LAG, M).\"\"\"\n    n = WINDOW - MAX_LAG\n    idx = (MAX_LAG - lag)[:, None, :] + np.arange(n)[None, :, None]\n    return np.take_along_axis(xw, idx, axis=1)\n\n\ndef lasso_batch(X: np.ndarray, y: np.ndarray, alpha: float, max_iter: int = 2000,\n                tol: float = 1e-10) -> tuple[np.ndarray, np.ndarray]:\n    \"\"\"Lasso with intercept, as sklearn's, for a batch: X (B, n, M), y (B, n) -> (coef (B, M), R^2 (B,)).\"\"\"\n    Xc = X - X.mean(axis=1, keepdims=True)\n    yc = y - y.mean(axis=1, keepdims=True)\n    n = X.shape[1]\n    G = np.einsum(\"bti,btj->bij\", Xc, Xc) / n\n    c = np.einsum(\"bti,bt->bi\", Xc, yc) / n\n    B, M = c.shape\n    b = np.zeros((B, M))\n    diag = np.einsum(\"bii->bi\", G)\n    for _ in range(max_iter):\n        delta = 0.0\n        for j in range(M):\n            rho = c[:, j] - np.einsum(\"bk,bk->b\", G[:, j, :], b) + diag[:, j] * b[:, j]\n            new = np.sign(rho) * np.maximum(np.abs(rho) - alpha, 0.0) / np.where(diag[:, j] > 0, diag[:, j], 1.0)\n            delta = max(delta, float(np.max(np.abs(new - b[:, j]))))\n            b[:, j] = new\n        if delta < tol:\n            break\n    syy = (yc ** 2).sum(axis=1) / n\n    r2 = (2 * np.einsum(\"bi,bi->b\", b, c) - np.einsum(\"bi,bij,bj->b\", b, G, b)) / syy\n    return b, np.clip(r2, 0.0, None)\n\n\ndef rolling_analysis(x: np.ndarray, y: np.ndarray, alphas=(ALPHA_METHODS, ALPHA_CODE),\n                     sync: np.ndarray | None = None) -> dict:\n    \"\"\"Rolling-window max-lag correlations and Lasso R for one experiment.\n\n    x (n, M) units or bands, y (n,) PO2. With `sync` (n, M), the recorded units of the same\n    experiment, the surrogate units of each window are Cholesky-synchronized to them first.\n    Returns the window starts, the z-scored windows used, the signed max correlations (W, M),\n    their lags, and for each alpha the Lasso R (W,).\n    \"\"\"\n    starts = window_starts(len(y))\n    xw = zscore(windows(x, starts), axis=1)\n    yw = zscore(windows(y, starts), axis=1)\n    if sync is not None:\n        xw = cholesky_sync(xw, windows(zscore(sync), starts))\n    corr = lagged_corr(xw, yw)\n    r, lag = best_lag(corr)\n    design = shifted_design(xw, lag)\n    target = yw[:, MAX_LAG:]\n    out = {\"starts\": starts, \"xw\": xw, \"yw\": yw, \"r\": r, \"lag\": lag, \"R\": {}}\n    for a in alphas:\n        _, r2 = lasso_batch(design, target, a)\n        out[\"R\"][a] = np.sqrt(r2)\n    return out\n\n\ndef cholesky_sync(xw: np.ndarray, actual_w: np.ndarray) -> np.ndarray:\n    \"\"\"Whiten each window's units with their own Cholesky factor and colour them with the recorded ones'.\n\n    xw (W, WINDOW, M) z-scored surrogate units; actual_w (W, WINDOW, M) recorded units. Columns\n    with zero variance are left as zeros, as the code does.\n    \"\"\"\n    out = np.zeros_like(xw)\n    for w in range(xw.shape[0]):\n        a = actual_w[w]\n        s = xw[w]\n        ok = (s.var(axis=0) > 0) & (a.var(axis=0) > 0)\n        s, a = s[:, ok], a[:, ok]\n        Ls = np.linalg.cholesky(np.cov(s.T))\n        La = np.linalg.cholesky(np.cov(a.T))\n        white = np.linalg.solve(Ls, s.T)\n        out[w][:, ok] = (La @ white).T\n    return out\n\n\ndef surrogate_pvalues(xw: np.ndarray, yw: np.ndarray, observed: np.ndarray, rng: np.random.Generator,\n                      n: int = N_SURR) -> np.ndarray:\n    \"\"\"Two-sided p of each unit's signed max-lag correlation in one window (code det_pvalue).\n\n    xw (WINDOW, M), yw (WINDOW,), observed (M,). The null comes from n AAFT surrogate pairs.\n    \"\"\"\n    sx = aaft(xw.T, n, rng)                 # (n, M, WINDOW)\n    sy = aaft(yw, n, rng)                   # (n, WINDOW)\n    null, _ = best_lag(lagged_corr(np.swapaxes(sx, 1, 2), sy))   # (n, M)\n    z = (observed - null.mean(axis=0)) / null.std(axis=0)\n    return 2 * (1 - stats.norm.cdf(np.abs(z)))\n\n\ndef best_window_test(res: dict, alpha: float, rng: np.random.Generator) -> dict:\n    \"\"\"The W-a test: p of every unit at the window of largest Lasso R.\"\"\"\n    w = int(np.argmax(res[\"R\"][alpha]))\n    p = surrogate_pvalues(res[\"xw\"][w], res[\"yw\"][w], res[\"r\"][w], rng)\n    return {\"window\": w, \"p\": p, \"r\": res[\"r\"][w], \"R\": float(res[\"R\"][alpha][w])}\n\n\n# --------------------------------------------------------------------------- binomial and MAP\n\ndef map_estimate(counts, n_exp: int = 43) -> float:\n    \"\"\"MAP of p_null after sequential Beta updating from a uniform prior (Methods, Eq. 4).\"\"\"\n    counts = np.asarray(counts)\n    return float(counts.sum() / (n_exp * len(counts)))\n\n\ndef credible_interval(counts, n_exp: int = 43) -> tuple[float, float]:\n    counts = np.asarray(counts)\n    a, b = 1 + counts.sum(), 1 + n_exp * len(counts) - counts.sum()\n    return float(stats.beta.ppf(0.025, a, b)), float(stats.beta.ppf(0.975, a, b))\n\n\ndef binomial_p(z_obs: int, p_null: float, n_exp: int = 43) -> float:\n    \"\"\"One-sided P(Z_null >= z_obs), Z_null ~ B(n_exp, p_null).\"\"\"\n    return float(stats.binom.sf(z_obs - 1, n_exp, p_null))\n\n\n# --------------------------------------------------------------------------- synchronization\n\ndef _eig_desc(cov: np.ndarray) -> tuple[np.ndarray, np.ndarray]:\n    vals, vecs = np.linalg.eigh(cov)\n    return vals[..., ::-1], vecs[..., ::-1]\n\n\ndef moving_average(a: np.ndarray, w: int = 6, axis: int = -1) -> np.ndarray:\n    \"\"\"Trailing 6-point moving average, 'valid' part (code smooth_mat).\"\"\"\n    c = np.cumsum(np.moveaxis(a, axis, -1), axis=-1)\n    c = np.concatenate([np.zeros(c.shape[:-1] + (1,)), c], axis=-1)\n    return np.moveaxis((c[..., w:] - c[..., :-w]) / w, -1, axis)\n\n\ndef sync_index(xw: np.ndarray, rng: np.random.Generator, reading: str = \"K-a\") -> dict:\n    \"\"\"SI (Eq. 2) and PI (Eq. 3) of one window of z-scored units xw (WINDOW, M).\n\n    K-a: 1000 surrogates, K = z(1 - 0.05/M/2). K-b: 100 surrogates smoothed by a 6-point moving\n    average, K = z(1 - 0.05/M^2/2) (code CMA_Sync with alpha 0.05/M passed in).\n    \"\"\"\n    M = xw.shape[1]\n    vals, vecs = _eig_desc(np.cov(xw.T))\n    n, a = (1000, BONFERRONI / M) if reading == \"K-a\" else (100, BONFERRONI / M ** 2)\n    s = aaft(xw.T, n, rng)                          # (n, M, WINDOW)\n    if reading == \"K-b\":\n        s = moving_average(s, 6, axis=-1)\n    sc = s - s.mean(axis=-1, keepdims=True)\n    cov = np.einsum(\"nit,njt->nij\", sc, sc) / (s.shape[-1] - 1)\n    lam = np.linalg.eigvalsh(cov)[:, -1]\n    mean, sd = lam.mean(), lam.std()\n    K = stats.norm.ppf(1 - a / 2)\n    si = (vals[0] - mean) / (M - mean) if vals[0] > mean + K * sd else 0.0\n    return {\"SI\": float(si), \"lambda1\": float(vals[0]), \"null_mean\": float(mean), \"null_sd\": float(sd),\n            \"PI\": vals[0] * vecs[:, 0] ** 2}\n\n\n# --------------------------------------------------------------------------- MUA model\n\ndef mua_model(unit_windows: np.ndarray, rng: np.random.Generator, sizes: np.ndarray, rho: float = 0.5,\n              negative_share: float = 0.0, q: int = 90, n_iter: int = 1000, batch: int = 100) -> np.ndarray:\n    \"\"\"Mean correlation of a reference unit with model MUA for each synchronized sample size.\n\n    Methods, MUA analysis: Q = 90 AAFT surrogates of units drawn uniformly from the window's units\n    (unit_windows (WINDOW, M)), MUA the sum weighted by U[0, 1] draws, a sample of the first s\n    surrogates (the reference unit is the first) synchronized by Cholesky to pairwise rho; with\n    negative_share > 0 the last share of the sample is negatively correlated (-rho) with the rest\n    and +rho within itself. The same surrogate matrix and weights are used for every size within an\n    iteration (a reading; the Methods say only that sizes are increased).\n    \"\"\"\n    M = unit_windows.shape[1]\n    out = np.zeros((len(sizes),))\n    done = 0\n    while done < n_iter:\n        nb = min(batch, n_iter - done)\n        pick = rng.integers(0, M, size=(nb, q))\n        base = unit_windows.T[pick]                               # (nb, q, WINDOW)\n        surr = aaft(base, 1, rng)[0]\n        surr = zscore(surr, axis=-1)\n        weights = rng.uniform(0, 1, size=(nb, q))\n        for i, s in enumerate(sizes):\n            x = surr.copy()\n            if s >= 2:\n                n_neg = int(round(negative_share * s))\n                sign = np.ones(s)\n                if n_neg:\n                    sign[s - n_neg:] = -1\n                target = rho * np.outer(sign, sign)\n                np.fill_diagonal(target, 1.0)\n                La = np.linalg.cholesky(target)\n                sub = x[:, :s, :]\n                subc = sub - sub.mean(axis=-1, keepdims=True)\n                cov = np.einsum(\"bit,bjt->bij\", subc, subc) / (WINDOW - 1)\n                Ls = np.linalg.cholesky(cov)\n                white = np.linalg.solve(Ls, subc)\n                x[:, :s, :] = np.einsum(\"ij,bjt->bit\", La, white)\n            mua = np.einsum(\"bq,bqt->bt\", weights, x)\n            ref = x[:, 0, :]\n            rc = ref - ref.mean(axis=-1, keepdims=True)\n            mc = mua - mua.mean(axis=-1, keepdims=True)\n            corr = (rc * mc).sum(-1) / np.sqrt((rc ** 2).sum(-1) * (mc ** 2).sum(-1))\n            out[i] += corr.sum()\n        done += nb\n    return out / n_iter\n"
}
```

```
File created successfully at: entries/aksenov-2026/neurovasc.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cd entries/aksenov-2026 && cat > $TMPDIR/load.py <<'EOF'
import time, pickle, sys
sys.path.insert(0,'.')
import neurovasc as nv
t=time.time(); d=nv.load_all(); print(time.time()-t)
pickle.dump(d, open(sys.argv[1],'wb'))
import numpy as np
su=d['su']; lf=d['lfp']
print(len(su), len(lf), sorted(su)==sorted(lf))
M=[nv.su_arrays(su[e])[0].shape[1] for e in sorted(su)]
print('units', sum(M), M)
print({(f['sex'],f['age'],f['strain']) for f in list(su.values())+list(lf.values())})
print({f['subject_id'] for f in su.values()}=={f'exp-{e}' for e in su})
print(set(len(f['series']['tissue_po2']) for f in su.values()), set(len(f['series']['tissue_po2']) for f in lf.values()))
print({ (m['rate'], m['starting_time'], m['unit']) for f in list(su.values())+list(lf.values()) for m in f['meta'].values()})
print({f['session_start'] for f in su.values()}, {f['session_start'] for f in lf.values()})
EOF
python $TMPDIR/load.py $TMPDIR/data.pkl
```

```
66.06321954727173
43 43 True
units 638 [16, 9, 12, 7, 10, 13, 15, 12, 14, 14, 10, 10, 13, 15, 10, 8, 22, 13, 19, 14, 15, 15, 14, 16, 11, 13, 18, 19, 12, 15, 16, 13, 13, 20, 19, 23, 25, 11, 22, 16, 22, 18, 16]
{('F', 'P6M/P8M', 'Dutch Belted')}
True
{1200} {1191}
{(2.0, 0.0, 'a.u.'), (2.0, 1.0, 'a.u.'), (None, None, 'a.u.')}
{'2020-01-01T00:39:00+00:00', '2020-01-01T00:41:00+00:00', '2020-01-01T00:37:00+00:00', '2020-01-01T00:08:00+00:00', '2020-01-01T00:35:00+00:00', '2020-01-01T00:34:00+00:00', '2020-01-01T00:33:00+00:00', '2020-01-01T00:07:00+00:00', '2020-01-01T00:27:00+00:00', '2020-01-01T00:13:00+00:00', '2020-01-01T00:11:00+00:00', '2020-01-01T00:03:00+00:00', '2020-01-01T00:06:00+00:00', '2020-01-01T00:04:00+00:00', '2020-01-01T00:36:00+00:00', '2020-01-01T00:42:00+00:00', '2020-01-01T00:43:00+00:00', '2020-01-01T00:22:00+00:00', '2020-01-01T00:01:00+00:00', '2020-01-01T00:17:00+00:00', '2020-01-01T00:24:00+00:00', '2020-01-01T00:28:00+00:00', '2020-01-01T00:18:00+00:00', '2020-01-01T00:21:00+00:00', '2020-01-01T00:31:00+00:00', '2020-01-01T00:10:00+00:00', '2020-01-01T00:15:00+00:00', '2020-01-01T00:20:00+00:00', '2020-01-01T00:38:00+00:00', '2020-01-01T00:40:00+00:00', '2020-01-01T00:16:00+00:00', '2020-01-01T00:26:00+00:00', '2020-01-01T00:32:00+00:00', '2020-01-01T00:09:00+00:00', '2020-01-01T00:14:00+00:00', '2020-01-01T00:02:00+00:00', '2020-01-01T00:29:00+00:00', '2020-01-01T00:19:00+00:00', '2020-01-01T00:25:00+00:00', '2020-01-01T00:12:00+00:00', '2020-01-01T00:30:00+00:00', '2020-01-01T00:05:00+00:00', '2020-01-01T00:23:00+00:00'} {'2020-01-01T00:39:00+00:00', '2020-01-01T00:41:00+00:00', '2020-01-01T00:37:00+00:00', '2020-01-01T00:08:00+00:00', '2020-01-01T00:35:00+00:00', '2020-01-01T00:34:00+00:00', '2020-01-01T00:33:00+00:00', '2020-01-01T00:07:00+00:00', '2020-01-01T00:27:00+00:00', '2020-01-01T00:13:00+00:00', '2020-01-01T00:11:00+00:00', '2020-01-01T00:03:00+00:00', '2020-01-01T00:06:00+00:00', '2020-01-01T00:04:00+00:00', '2020-01-01T00:36:0
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cat > $TMPDIR/chk.py <<'EOF'
import pickle, sys, numpy as np
sys.path.insert(0,'.')
import neurovasc as nv
d=pickle.load(open(sys.argv[1],'rb'))
for f in list(d['su'].values())[:1]+list(d['lfp'].values())[:1]:
    print({k:v for k,v in f['meta'].items() if v['rate'] is None})
# PO2 alignment
offs=[]
for e in sorted(d['su']):
    a=np.asarray(d['su'][e]['series']['tissue_po2']); b=np.asarray(d['lfp'][e]['series']['tissue_po2'])
    best=None
    for o in range(-20,21):
        if o>=0: x=a[o:o+1100]; y=b[:1100]
        else: x=a[:1100]; y=b[-o:-o+1100]
        c=np.corrcoef(x,y)[0,1]
        if best is None or c>best[1]: best=(o,c)
    offs.append((e,best[0],round(best[1],4), round(np.corrcoef(a[:1191],b)[0,1],3)))
print(offs)
# ranges
for e in [1,2]:
    X,y=nv.su_arrays(d['su'][e]); B,yl=nv.lfp_arrays(d['lfp'][e])
    print(e, y.min(),y.max(),y.mean(),y.std(), X.min(0)[:4], X.max(0)[:4], X.mean(0)[:4], X.std(0)[:4], B.mean(0), B.std(0), yl.mean(), yl.std())
EOF
python $TMPDIR/chk.py $TMPDIR/data.pkl
```

```
{}
{}
[(1, 2, np.float64(1.0), np.float64(0.609)), (2, -20, np.float64(0.0749), np.float64(0.012)), (3, -10, np.float64(0.0631), np.float64(-0.031)), (4, -9, np.float64(0.0922), np.float64(0.072)), (5, -4, np.float64(-0.0027), np.float64(-0.013)), (6, -20, np.float64(0.0739), np.float64(-0.035)), (7, -20, np.float64(-0.0429), np.float64(-0.122)), (8, 18, np.float64(0.1806), np.float64(0.059)), (9, -19, np.float64(0.0758), np.float64(-0.08)), (10, 10, np.float64(-0.0888), np.float64(-0.124)), (11, 18, np.float64(0.1047), np.float64(0.053)), (12, 20, np.float64(-0.0229), np.float64(-0.028)), (13, -1, np.float64(-0.0528), np.float64(0.037)), (14, 20, np.float64(0.1131), np.float64(0.049)), (15, 10, np.float64(0.2318), np.float64(0.167)), (16, -17, np.float64(0.0704), np.float64(0.148)), (17, -20, np.float64(-0.0044), np.float64(-0.127)), (18, -20, np.float64(-0.1238), np.float64(-0.175)), (19, -20, np.float64(0.0829), np.float64(0.003)), (20, 16, np.float64(0.0895), np.float64(0.028)), (21, 7, np.float64(-0.0316), np.float64(-0.034)), (22, -20, np.float64(0.2186), np.float64(0.166)), (23, -2, np.float64(0.001), np.float64(-0.072)), (24, -20, np.float64(0.0768), np.float64(-0.064)), (25, 20, np.float64(0.0514), np.float64(-0.128)), (26, -15, np.float64(-0.2354), np.float64(-0.252)), (27, 20, np.float64(-0.0843), np.float64(-0.135)), (28, 12, np.float64(0.0735), np.float64(0.091)), (29, 6, np.float64(0.3438), np.float64(0.297)), (30, 20, np.float64(0.1951), np.float64(0.11)), (31, 3, np.float64(0.1607), np.float64(0.154)), (32, -20, np.float64(0.368), np.float64(0.24)), (33, -14, np.float64(0.0125), np.float64(-0.056)), (34, -20, np.float64(-0.0029), np.float64(-0.049)), (35, 20, np.float64(-0.0352), np.float64(-0.125)), (36, 12, np.float64(0.213), np.float64(0.177)), (37, -18, np.float64(0.1212), np.float64(0.046)), (38, 6, np.float64(0.2033), np.float64(0.205)), (39, 1, np.float64(0.1991), np.float64(0.149)), (40, 18, np.float64(-0.0161), np.float64(-0.087)), (41, 20, 
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cat > $TMPDIR/chk2.py <<'EOF'
import pickle, sys, numpy as np
d=pickle.load(open(sys.argv[1],'rb'))
S={e:np.asarray(d['su'][e]['series']['tissue_po2']) for e in d['su']}
L={e:np.asarray(d['lfp'][e]['series']['tissue_po2']) for e in d['lfp']}
def best(a,b):
    r=(-1,None)
    for o in range(0,12):
        x=a[o:o+1150]; y=b[:1150]
        c=np.corrcoef(x,y)[0,1]
        if c>r[0]: r=(c,o)
    return r
res=[]
for el in sorted(L):
    cs=[(best(S[es],L[el]),es) for es in S]
    (c,o),es=max(cs)
    res.append((el,es,o,round(c,5), round(np.abs(S[es][o:o+1150]-L[el][:1150]).max(),6)))
for r in res: print(r)
# duplicates within SU
import itertools
for a,b in itertools.combinations(sorted(S),2):
    if np.corrcoef(S[a],S[b])[0,1]>0.99: print('dupSU',a,b)
for a,b in itertools.combinations(sorted(L),2):
    if np.corrcoef(L[a],L[b])[0,1]>0.99: print('dupLFP',a,b)
EOF
python $TMPDIR/chk2.py $TMPDIR/data.pkl
```

```
(1, 1, 2, np.float64(1.0), np.float64(0.0))
(2, 10, 2, np.float64(1.0), np.float64(0.0))
(3, 11, 2, np.float64(1.0), np.float64(0.0))
(4, 12, 2, np.float64(1.0), np.float64(0.0))
(5, 13, 2, np.float64(1.0), np.float64(0.0))
(6, 14, 2, np.float64(1.0), np.float64(0.0))
(7, 15, 2, np.float64(1.0), np.float64(0.0))
(8, 16, 2, np.float64(0.99984), np.float64(0.0005))
(9, 17, 2, np.float64(1.0), np.float64(0.0))
(10, 18, 2, np.float64(1.0), np.float64(0.0))
(11, 19, 2, np.float64(1.0), np.float64(0.0))
(12, 2, 2, np.float64(1.0), np.float64(0.0))
(13, 20, 2, np.float64(1.0), np.float64(0.0))
(14, 21, 2, np.float64(1.0), np.float64(0.0))
(15, 22, 2, np.float64(1.0), np.float64(0.0))
(16, 23, 2, np.float64(1.0), np.float64(0.0))
(17, 24, 2, np.float64(1.0), np.float64(0.0))
(18, 25, 2, np.float64(1.0), np.float64(0.0))
(19, 26, 2, np.float64(1.0), np.float64(0.0))
(20, 27, 2, np.float64(1.0), np.float64(0.0))
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cat > $TMPDIR/chk3.py <<'EOF'
import pickle, sys, numpy as np
sys.path.insert(0,'.')
import neurovasc as nv
d=pickle.load(open(sys.argv[1],'rb'))
C='/tmp/claude-1001/code/'
for kind,folder in [('su','PO2_SU_Data'),('lfp','PO2_LFP_Data')]:
    bad=[]
    for e in sorted(d[kind]):
        c=np.genfromtxt(f'{C}{folder}/rs_exp{e}.csv',delimiter=',')
        f=d[kind][e]
        if kind=='su': X,y=nv.su_arrays(f)
        else:
            X=np.column_stack([f['series'][f'lfp_band_{i}'] for i in range(1,8)]); y=np.asarray(f['series']['tissue_po2'])
        same = c.shape==(len(y),X.shape[1]+2) and np.allclose(c[:,1],y) and np.allclose(c[:,2:],X)
        if not same: bad.append((e,c.shape,(len(y),X.shape[1]+2)))
    print(kind, 'mismatch', bad)
import os; print(sorted(os.listdir(C+'PO2_SU_Data'))[:5], len(os.listdir(C+'PO2_SU_Data')))
EOF
python $TMPDIR/chk3.py $TMPDIR/data.pkl; date -u
```

```
su mismatch []
lfp mismatch []
['README_PO2_SU', 'rs_exp1.csv', 'rs_exp10.csv', 'rs_exp11.csv', 'rs_exp12.csv'] 44
Thu Dec 10 02:22:09 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cat > $TMPDIR/t1.py <<'EOF'
import pickle, sys, time, numpy as np, resource
sys.path.insert(0,'.')
import neurovasc as nv
from sklearn.linear_model import Lasso
d=pickle.load(open(sys.argv[1],'rb'))
X,y=nv.su_arrays(d['su'][1])
t=time.time(); res=nv.rolling_analysis(X,y); print('rolling',time.time()-t)
# compare with sklearn on some windows
for w in [0,100,500,959]:
    xw=res['xw'][w]; yw=res['yw'][w]
    des=nv.shifted_design(xw[None],res['lag'][w][None])[0]
    for a in (0.05,0.1):
        m=Lasso(alpha=a).fit(np.column_stack([np.ones(len(des)),des]), yw[10:])
        print(w,a, np.sqrt(m.score(np.column_stack([np.ones(len(des)),des]), yw[10:])), res['R'][a][w])
# compare correlation with code
import importlib.util
sys.path.insert(0,'/tmp/claude-1001/code/PaperCode')
w=500; xw=res['xw'][w]; yw=res['yw'][w]
def det(Xs,L,tau):
    L_strd=(L-L.mean())/L.std(); n=len(Xs)-10
    return [np.corrcoef(L_strd[10:], Xs[10-k:len(Xs)-k])[0,1] for k in tau]
print(np.allclose(det(xw[:,3],yw,range(11)), nv.lagged_corr(xw[None],yw[None])[0,3]))
rng=np.random.default_rng(0)
t=time.time(); bt=nv.best_window_test(res,0.1,rng); print('pval',time.time()-t, bt['window'], bt['p'].min(), bt['r'])
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
EOF
python $TMPDIR/t1.py $TMPDIR/data.pkl
```

```
rolling 0.42391276359558105
0 0.05 0.3962392625037389 0.396241450315809
0 0.1 0.28264420012081753 0.2826419274443187
100 0.05 0.3785220711451052 0.37852186201779603
100 0.1 0.31086472425663125 0.31086475131889296
500 0.05 0.3641521847491642 0.3641520542499098
500 0.1 0.2972609896523717 0.29726101545931577
959 0.05 0.4322810112593195 0.4322819827565822
959 0.1 0.34032879407418903 0.34032875668446394
True
pval 0.4272634983062744 365 0.00349694823422686 [ 0.35164389  0.06635108 -0.03306791  0.06634253 -0.01068226  0.0755386
  0.43007982  0.27595961 -0.25270137  0.27638497 -0.20119518  0.27522613
  0.24145318 -0.00605254 -0.06913357 -0.14240208]
0.427908 GB
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/aksenov-2026/neurovasc.py",
 "old_string": "    x = np.asarray(x, dtype=float)\n    shape = (n,) + x.shape\n    t = x.shape[-1]\n    gauss = np.sort(rng.standard_normal(shape), axis=-1)\n    ranks = np.argsort(np.argsort(np.broadcast_to(x, shape), axis=-1), axis=-1)\n    rescaled = np.take_along_axis(gauss, ranks, axis=-1)\n    spec = np.fft.rfft(rescaled, axis=-1)\n    spec *= np.exp(1j * rng.uniform(0, 2 * np.pi, spec.shape))\n    pr = np.fft.irfft(spec, n=t, axis=-1)\n    ranks = np.argsort(np.argsort(pr, axis=-1), axis=-1)\n    return np.take_along_axis(np.broadcast_to(np.sort(x, axis=-1), shape), ranks, axis=-1)",
 "new_string": "    x = np.asarray(x, dtype=float)\n    shape = (n,) + x.shape\n    t = x.shape[-1]\n    gauss = np.sort(rng.standard_normal(shape), axis=-1)\n    ranks = np.broadcast_to(np.argsort(np.argsort(x, axis=-1), axis=-1), shape)\n    rescaled = np.take_along_axis(gauss, ranks, axis=-1)\n    spec = np.fft.rfft(rescaled, axis=-1)\n    spec *= np.exp(1j * rng.uniform(0, 2 * np.pi, spec.shape))\n    order = np.argsort(np.fft.irfft(spec, n=t, axis=-1), axis=-1)\n    out = np.empty(shape)\n    np.put_along_axis(out, order, np.broadcast_to(np.sort(x, axis=-1), shape), axis=-1)\n    return out"
}
```

```
The file entries/aksenov-2026/neurovasc.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/aksenov-2026/neurovasc.py",
 "old_string": "# --------------------------------------------------------------------------- binomial and MAP",
 "new_string": "# --------------------------------------------------------------------------- surrogate experiments\n\ndef su_surrogate_experiment(x: np.ndarray, y: np.ndarray, seed, alphas=(ALPHA_METHODS, ALPHA_CODE)) -> dict:\n    \"\"\"One surrogate single-unit experiment (Methods, Surrogate testing for Bonferroni correlated\n    experiments, and Simulation of neuronal synchronization; code Coincidence_Distr_Cholesky).\n\n    x (n, M) the drawn experiment's units, y (n,) its PO2. At most SU_SURROGATE_MAX units are drawn\n    uniformly without replacement; AAFT surrogates of the whole PO2 (z-scored, as the code) and of\n    each unit; in each window the surrogate units are Cholesky-synchronized to the recorded units;\n    W-a test at the best-fit window for each alpha. The null of the p-value is built from the\n    synchronized window that gave the correlation (Methods; the code builds it from the window\n    before synchronization). Returns per alpha the smallest p and whether any unit passes 0.05/M.\n    \"\"\"\n    rng = np.random.default_rng(seed)\n    M = x.shape[1]\n    if M > SU_SURROGATE_MAX:\n        x = x[:, np.sort(rng.choice(M, SU_SURROGATE_MAX, replace=False))]\n    m = x.shape[1]\n    sy = aaft(zscore(y), 1, rng)[0]\n    sx = aaft(x.T, 1, rng)[0].T\n    res = rolling_analysis(sx, sy, alphas, sync=x)\n    out = {\"n_units\": M, \"m\": m, \"sig\": {}, \"p_min\": {}}\n    done = {}\n    for a in alphas:\n        w = int(np.argmax(res[\"R\"][a]))\n        if w not in done:\n            done[w] = surrogate_pvalues(res[\"xw\"][w], res[\"yw\"][w], res[\"r\"][w], rng)\n        p = done[w]\n        out[\"sig\"][a] = bool((p < BONFERRONI / m).any())\n        out[\"p_min\"][a] = float(p.min())\n    return out\n\n\ndef lfp_surrogate_experiment(band: np.ndarray, y: np.ndarray, seed, alphas=(ALPHA_METHODS, ALPHA_CODE)) -> dict:\n    \"\"\"One surrogate LFP experiment for one band (Methods, LFP band data analysis; code\n    Coincidence_Distr with create_simulation): AAFT of the whole PO2 (z-scored) and band series,\n    best window by Lasso R, then the surrogate p-value there, Bonferroni over the seven bands.\"\"\"\n    rng = np.random.default_rng(seed)\n    sy = aaft(zscore(y), 1, rng)[0]\n    sb = aaft(band, 1, rng)[0]\n    res = rolling_analysis(sb[:, None], sy, alphas)\n    out = {\"sig\": {}, \"p\": {}}\n    done = {}\n    for a in alphas:\n        w = int(np.argmax(res[\"R\"][a]))\n        if w not in done:\n            done[w] = float(surrogate_pvalues(res[\"xw\"][w], res[\"yw\"][w], res[\"r\"][w], rng)[0])\n        out[\"p\"][a] = done[w]\n        out[\"sig\"][a] = bool(done[w] < BONFERRONI / N_BANDS)\n    return out\n\n\ndef run_parallel(func, jobs: list, workers: int = 4) -> list:\n    \"\"\"Run func(*job) for every job in worker processes, one BLAS thread each, in order.\"\"\"\n    import os\n    from concurrent.futures import ProcessPoolExecutor\n    for k in (\"OMP_NUM_THREADS\", \"OPENBLAS_NUM_THREADS\", \"MKL_NUM_THREADS\"):\n        os.environ[k] = \"1\"\n    with ProcessPoolExecutor(workers) as pool:\n        return list(pool.map(func, *zip(*jobs), chunksize=max(1, len(jobs) // (workers * 8))))\n\n\n# --------------------------------------------------------------------------- binomial and MAP"
}
```

```
The file entries/aksenov-2026/neurovasc.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cat > $TMPDIR/t2.py <<'EOF'
import pickle, sys, time, numpy as np, os
sys.path.insert(0,'.')
import neurovasc as nv
d=pickle.load(open(sys.argv[1],'rb'))
X,y=nv.su_arrays(d['su'][37])
t=time.time(); r=nv.su_surrogate_experiment(X,y,1); print('su surr',time.time()-t, r)
B,yl=nv.lfp_arrays(d['lfp'][1])
t=time.time(); r=nv.lfp_surrogate_experiment(B[:,0],yl,1); print('lfp surr',time.time()-t, r)
rng=np.random.default_rng(0)
t=time.time(); s=nv.sync_index(X[:240],rng,'K-a'); print('SI Ka',time.time()-t,s['SI'])
t=time.time(); s=nv.sync_index(X[:240],rng,'K-b'); print('SI Kb',time.time()-t,s['SI'])
EOF
OMP_NUM_THREADS=1 python $TMPDIR/t2.py $TMPDIR/data.pkl
```

```
su surr 0.9023761749267578 {'n_units': 25, 'm': 15, 'sig': {0.05: False, 0.1: False}, 'p_min': {0.05: 0.029798531437927434, 0.1: 0.029798531437927434}}
lfp surr 0.04034280776977539 {'sig': {0.05: False, 0.1: False}, 'p': {0.05: 0.07797710003373015, 0.1: 0.07797710003373015}}
SI Ka 0.38287806510925293 0.021323764032785533
SI Kb 0.04004645347595215 0.02596440241768027
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cat > $TMPDIR/t3.py <<'EOF'
import pickle, sys, numpy as np, cProfile, pstats
sys.path.insert(0,'.')
import neurovasc as nv
d=pickle.load(open(sys.argv[1],'rb'))
X,y=nv.su_arrays(d['su'][37])
cProfile.run('nv.su_surrogate_experiment(X,y,1)', '/tmp/claude-1001/prof')
pstats.Stats('/tmp/claude-1001/prof').sort_stats('cumtime').print_stats(12)
EOF
OMP_NUM_THREADS=1 python $TMPDIR/t3.py $TMPDIR/data.pkl 2>&1 | tail -25
```

```
Thu Dec 10 02:23:25 2026    /tmp/claude-1001/prof

         188482 function calls in 0.993 seconds

   Ordered by: cumulative time
   List reduced from 160 to 12 due to restriction <12>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.000    0.000    0.993    0.993 {built-in method builtins.exec}
        1    0.001    0.001    0.993    0.993 <string>:1(<module>)
        1    0.000    0.000    0.992    0.992 entries/aksenov-2026/neurovasc.py:311(su_surrogate_experiment)
        1    0.000    0.000    0.667    0.667 entries/aksenov-2026/neurovasc.py:245(rolling_analysis)
        2    0.181    0.090    0.332    0.166 entries/aksenov-2026/neurovasc.py:189(lagged_corr)
        1    0.001    0.001    0.321    0.321 entries/aksenov-2026/neurovasc.py:289(surrogate_pvalues)
        1    0.026    0.026    0.225    0.225 entries/aksenov-2026/neurovasc.py:270(cholesky_sync)
        4    0.106    0.026    0.202    0.051 entries/aksenov-2026/neurovasc.py:153(aaft)
     6721    0.174    0.000    0.174    0.000 {method 'reduce' of 'numpy.ufunc' objects}
        2    0.032    0.016    0.173    0.087 entries/aksenov-2026/neurovasc.py:220(lasso_batch)
      917    0.000    0.000    0.155    0.000 /tmp/claude-1001/env/lib/python3.13/site-packages/numpy/_core/einsumfunc.py:1242(einsum)
      917    0.155    0.000    0.155    0.000 {built-in method numpy._core._multiarray_umath.c_einsum}
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/aksenov-2026/neurovasc.py",
 "old_string": "    out = np.zeros_like(xw)\n    for w in range(xw.shape[0]):",
 "new_string": "    out = np.zeros_like(xw)\n    full = (xw.var(axis=1) > 0).all(axis=1) & (actual_w.var(axis=1) > 0).all(axis=1)\n    if full.any():\n        def chol(a):\n            ac = a - a.mean(axis=1, keepdims=True)\n            return np.linalg.cholesky(np.einsum(\"wti,wtj->wij\", ac, ac) / (WINDOW - 1))\n        white = np.linalg.solve(chol(xw[full]), np.swapaxes(xw[full], 1, 2))\n        out[full] = np.swapaxes(chol(actual_w[full]) @ white, 1, 2)\n    for w in np.flatnonzero(~full):"
}
```

```
The file entries/aksenov-2026/neurovasc.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cat > $TMPDIR/t4.py <<'EOF'
import pickle, sys, numpy as np, time
sys.path.insert(0,'.')
import neurovasc as nv
d=pickle.load(open(sys.argv[1],'rb'))
X,y=nv.su_arrays(d['su'][37])
x=X[:, :15]
rng=np.random.default_rng(3)
starts=nv.window_starts(1200)
xw=nv.zscore(nv.windows(nv.aaft(x.T,1,rng)[0].T,starts),axis=1); aw=nv.windows(nv.zscore(x),starts)
a=nv.cholesky_sync(xw,aw)
# reference loop
w=37; s=xw[w]; Ls=np.linalg.cholesky(np.cov(s.T)); La=np.linalg.cholesky(np.cov(aw[w].T))
print(np.allclose(a[w], (La@np.linalg.solve(Ls,s.T)).T), np.allclose(np.cov(a[w].T), np.cov(aw[w].T)))
t=time.time(); print(nv.su_surrogate_experiment(X,y,1)); print(time.time()-t)
EOF
OMP_NUM_THREADS=1 python $TMPDIR/t4.py $TMPDIR/data.pkl
```

```
True True
{'n_units': 25, 'm': 15, 'sig': {0.05: False, 0.1: False}, 'p_min': {0.05: 0.029798531437927434, 0.1: 0.029798531437927434}}
0.9308362007141113
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cat > $TMPDIR/t5.py <<'EOF'
import pickle, sys, numpy as np, time, zlib
sys.path.insert(0,'.')
import neurovasc as nv
d=pickle.load(open(sys.argv[1],'rb'))
t=time.time()
rng=np.random.default_rng(zlib.crc32(b"aksenov-2026/su-bonferroni-experiments"))
rec={}
for e in sorted(d['su']):
    X,y=nv.su_arrays(d['su'][e]); res=nv.rolling_analysis(X,y)
    rec[e]={a:nv.best_window_test(res,a,rng) for a in (0.05,0.1)}
    rec[e]['res']={k:res[k] for k in ('r','lag','R')}
print(time.time()-t)
for a in (0.05,0.1):
    sig=[e for e in rec if (rec[e][a]['p']<0.05/len(rec[e][a]['p'])).any()]
    nsig=sum(int((rec[e][a]['p']<0.05/len(rec[e][a]['p'])).sum()) for e in rec)
    print(a, len(sig), nsig, sig)
    for e in sig:
        p=rec[e][a]['p']; m=p<0.05/len(p); print('  ',e,len(p), np.round(rec[e][a]['r'][m],3), rec[e][a]['window'])
pickle.dump(rec, open('/tmp/claude-1001/rec.pkl','wb'))
t=time.time()
rng=np.random.default_rng(1)
for b in range(7):
    out=[]
    for e in sorted(d['lfp']):
        B,y=nv.lfp_arrays(d['lfp'][e]); res=nv.rolling_analysis(B[:,b:b+1],y)
        out.append([nv.best_window_test(res,a,rng)['p'][0] for a in (0.05,0.1)])
    out=np.array(out); print(nv.BANDS[b], (out<0.05/7).sum(0))
print(time.time()-t)
EOF
OMP_NUM_THREADS=1 python $TMPDIR/t5.py $TMPDIR/data.pkl
```

```
entries/aksenov-2026/neurovasc.py:202: RuntimeWarning: invalid value encountered in divide
  x = x / np.sqrt((x ** 2).sum(axis=-2, keepdims=True))
46.4947464466095
0.05 14 21 [1, 4, 7, 8, 13, 14, 15, 17, 18, 19, 24, 27, 40, 42]
   1 16 [0.409] 346
   4 7 [0.534] 602
   7 15 [0.527 0.376 0.645] 242
   8 12 [-0.298 -0.453] 121
   13 13 [0.553] 359
   14 15 [-0.393] 151
   15 10 [0.51] 844
   17 22 [0.481 0.635 0.522] 724
   18 13 [0.517] 636
   19 19 [0.462] 959
   24 16 [0.463 0.379] 96
   27 18 [0.454 0.513] 243
   40 16 [0.577] 883
   42 18 [0.326] 595
0.1 17 23 [1, 4, 6, 7, 8, 10, 12, 13, 15, 17, 19, 20, 24, 27, 36, 39, 40]
   1 16 [-0.201] 365
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cat > $TMPDIR/t6.py <<'EOF'
import pickle, sys, numpy as np
sys.path.insert(0,'.')
import neurovasc as nv
d=pickle.load(open(sys.argv[1],'rb'))
for e in sorted(d['su']):
    X,y=nv.su_arrays(d['su'][e]); st=nv.window_starts(1200)
    xw=nv.windows(X,st); v=xw.std(axis=1)
    bad=(v==0)
    if bad.any(): print('su',e, X.shape[1], 'units with zero-var windows', np.flatnonzero(bad.any(0)), 'first bad window', np.flatnonzero(bad.any(1))[0], 'n bad windows', bad.any(1).sum())
    # lag-shifted subsets: zero var in sub-window
for e in sorted(d['lfp']):
    B,y=nv.lfp_arrays(d['lfp'][e]); st=nv.window_starts(len(y))
    v=nv.windows(B,st).std(axis=1); 
    if (v==0).any(): print('lfp',e,(v==0).sum(0))
    if (nv.windows(y,st).std(axis=1)==0).any(): print('po2 const', e)
EOF
python $TMPDIR/t6.py $TMPDIR/data.pkl
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cat > $TMPDIR/t7.py <<'EOF'
import pickle, sys, numpy as np
sys.path.insert(0,'.')
import neurovasc as nv
d=pickle.load(open(sys.argv[1],'rb'))
rec=pickle.load(open('/tmp/claude-1001/rec.pkl','rb'))
for e in rec:
    r=rec[e]['res']['r']
    if np.isnan(r).any(): print(e, np.isnan(r).sum(), np.argwhere(np.isnan(r))[:3], [np.isnan(rec[e]['res']['R'][a]).sum() for a in (0.05,0.1)], [np.isnan(rec[e][a]['p']).sum() for a in (0.05,0.1)])
X,y=nv.su_arrays(d['su'][e])
EOF
python $TMPDIR/t7.py $TMPDIR/data.pkl
```

```
27 218 [[0 2]
 [1 2]
 [2 2]] [np.int64(0), np.int64(0)] [np.int64(0), np.int64(0)]
28 10 [[425   9]
 [426   9]
 [427   9]] [np.int64(0), np.int64(0)] [np.int64(0), np.int64(0)]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/aksenov-2026/neurovasc.py",
 "old_string": "def best_window_test(res: dict, alpha: float, rng: np.random.Generator) -> dict:",
 "new_string": "def all_window_pvalues(x: np.ndarray, y: np.ndarray, seed, screen: int = 100, factor: float = 10.0,\n                       chunk: int = 40) -> dict:\n    \"\"\"The W-b test: the p of every unit in every window, for one experiment.\n\n    Every window is first tested with `screen` surrogate pairs; the windows where a unit's p falls\n    below `factor` times its Bonferroni level 0.05/M are tested again with the full N_SURR, and\n    their p replaces the screen's. A window whose screened p is ten times the level would need its\n    null's SD misjudged by far more than 100 surrogates allow to pass, so this only saves time (an\n    assumption of this attempt, shown in the notebook by the margin of the screened windows).\n    \"\"\"\n    rng = np.random.default_rng(seed)\n    starts = window_starts(len(y))\n    xw = zscore(windows(x, starts), axis=1)\n    yw = zscore(windows(y, starts), axis=1)\n    with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n        r, _ = best_lag(lagged_corr(xw, yw))\n        M = x.shape[1]\n        p = np.ones_like(r)\n        for s in range(0, len(starts), chunk):\n            sl = slice(s, s + chunk)\n            sx = aaft(np.swapaxes(xw[sl], 1, 2), screen, rng)      # (n, W, M, T)\n            sy = aaft(yw[sl], screen, rng)                         # (n, W, T)\n            null, _ = best_lag(lagged_corr(np.swapaxes(sx, 2, 3), sy))   # (n, W, M)\n            z = (r[sl] - null.mean(axis=0)) / null.std(axis=0)\n            p[sl] = 2 * stats.norm.sf(np.abs(z))\n        level = BONFERRONI / M\n        redo = np.flatnonzero((p < factor * level).any(axis=1))\n        screened = p.copy()\n        for w in redo:\n            p[w] = surrogate_pvalues(xw[w], yw[w], r[w], rng)\n    p = np.where(np.isnan(p), 1.0, p)\n    return {\"r\": r, \"p\": p, \"screened\": screened, \"redone\": redo, \"level\": level}\n\n\ndef best_window_test(res: dict, alpha: float, rng: np.random.Generator) -> dict:"
}
```

```
The file entries/aksenov-2026/neurovasc.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cat > $TMPDIR/t8.py <<'EOF'
import pickle, sys, numpy as np, time, resource
sys.path.insert(0,'.')
import neurovasc as nv
d=pickle.load(open(sys.argv[1],'rb'))
X,y=nv.su_arrays(d['su'][7])
t=time.time(); o=nv.all_window_pvalues(X,y,1); print('wb',time.time()-t, len(o['redone']), (o['p']<o['level']).any(1).sum(), (o['p']<o['level']).any(0).sum())
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
res=nv.rolling_analysis(X,y); w=int(np.argmax(res['R'][0.05]))
rng=np.random.default_rng(2)
t=time.time(); c=nv.mua_model(res['xw'][w], rng, np.arange(1,91), n_iter=100); print('mua100',time.time()-t); print(np.round(c,2))
t=time.time(); c=nv.mua_model(res['xw'][w], rng, np.arange(1,91), negative_share=0.25, n_iter=100); print('mua100',time.time()-t); print(np.round(c,2))
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
EOF
OMP_NUM_THREADS=1 python $TMPDIR/t8.py $TMPDIR/data.pkl
```

```
wb 197.22653126716614 511 152 6
0.925684
mua100 5.000837802886963
[0.09 0.13 0.18 0.21 0.26 0.29 0.33 0.36 0.39 0.42 0.44 0.47 0.49 0.51
 0.52 0.54 0.55 0.57 0.58 0.59 0.6  0.61 0.61 0.62 0.63 0.64 0.64 0.65
 0.65 0.66 0.66 0.66 0.67 0.67 0.67 0.67 0.68 0.68 0.68 0.68 0.68 0.69
 0.69 0.69 0.69 0.69 0.69 0.69 0.69 0.69 0.7  0.7  0.7  0.7  0.7  0.7
 0.7  0.7  0.7  0.7  0.7  0.7  0.7  0.7  0.7  0.7  0.71 0.71 0.71 0.71
 0.71 0.71 0.71 0.71 0.71 0.71 0.71 0.71 0.71 0.71 0.71 0.71 0.71 0.71
 0.71 0.71 0.71 0.71 0.71 0.71]
mua100 5.0214550495147705
[0.1  0.15 0.1  0.15 0.18 0.13 0.19 0.24 0.27 0.31 0.28 0.32 0.35 0.32
 0.35 0.38 0.41 0.43 0.4  0.44 0.46 0.44 0.46 0.49 0.51 0.53 0.51 0.53
 0.55 0.54 0.55 0.57 0.58 0.59 0.58 0.59 0.6  0.59 0.6  0.61 0.62 0.63
 0.62 0.63 0.64 0.64 0.64 0.65 0.66 0.66 0.65 0.66 0.66 0.66 0.66 0.67
 0.67 0.67 0.67 0.67 0.68 0.67 0.68 0.68 0.68 0.69 0.68 0.69 0.69 0.69
 0.69 0.69 0.69 0.69 0.69 0.69 0.69 0.69 0.7  0.7  0.7  0.7  0.7  0.7
 0.7  0.7  0.7  0.7  0.7  0.7 ]
0.925684
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/aksenov-2026/neurovasc.py",
 "old_string": "        level = BONFERRONI / M\n        redo = np.flatnonzero((p < factor * level).any(axis=1))\n        screened = p.copy()\n        for w in redo:\n            p[w] = surrogate_pvalues(xw[w], yw[w], r[w], rng)",
 "new_string": "        level = BONFERRONI / M\n        near = p < factor * level\n        redo = np.flatnonzero(near.any(axis=1))\n        screened = p.copy()\n        for w in redo:\n            u = np.flatnonzero(near[w])\n            p[w, u] = surrogate_pvalues(xw[w][:, u], yw[w], r[w, u], rng)"
}
```

```
The file entries/aksenov-2026/neurovasc.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; sed -i 's/screen: int = 100, factor: float = 10.0/screen: int = 100, factor: float = 5.0/; s/A window whose screened p is ten times the level/A unit whose screened p is five times the level/; s/whose p falls\n    below `factor`/&/' neurovasc.py; cat > $TMPDIR/t9.py <<'EOF'
import pickle, sys, numpy as np, time
sys.path.insert(0,'.')
import neurovasc as nv
d=pickle.load(open(sys.argv[1],'rb'))
X,y=nv.su_arrays(d['su'][7])
t=time.time(); o=nv.all_window_pvalues(X,y,1); print('wb',time.time()-t, len(o['redone']), (o['p']<o['level']).any(1).sum(), (o['p']<o['level']).any(0).sum())
s=o['screened']; p=o['p']; lv=o['level']
print('screen sig', (s<lv).sum(), 'final sig', (p<lv).sum(), 'screen sig but final not', ((s<lv)&(p>=lv)).sum(), 'final sig but screen >= lv', ((p<lv)&(s>=lv)).sum(), 'max screen ratio among final sig', (s[p<lv]/lv).max())
EOF
OMP_NUM_THREADS=1 python $TMPDIR/t9.py $TMPDIR/data.pkl; date -u
```

```
wb 52.465317726135254 376 149 6
screen sig 225 final sig 172 screen sig but final not 90 final sig but screen >= lv 37 max screen ratio among final sig 4.863749398477708
Thu Dec 10 02:30:27 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/aksenov-2026; sed -i 's/screen: int = 100, factor: float = 5.0/screen: int = 100, factor: float = 10.0/; s/A unit whose screened p is five times the level/A unit whose screened p is ten times the level/' neurovasc.py; grep -n "factor\|ten times\|five times" neurovasc.py
```

```
41:  whitened with the Cholesky factor of their own covariance and coloured with that of the
271:    """Whiten each window's units with their own Cholesky factor and colour them with the recorded ones'.
309:def all_window_pvalues(x: np.ndarray, y: np.ndarray, seed, screen: int = 100, factor: float = 10.0,
314:    below `factor` times its Bonferroni level 0.05/M are tested again with the full N_SURR, and
315:    their p replaces the screen's. A unit whose screened p is ten times the level would need its
335:        near = p < factor * level
```

**Agent**

Now the dataset-level runners in the helper.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/aksenov-2026/neurovasc.py",
 "old_string": "def run_parallel(func, jobs: list, workers: int = 4) -> list:",
 "new_string": "def recorded_su_experiment(x: np.ndarray, y: np.ndarray, seed, alphas=(ALPHA_METHODS, ALPHA_CODE)) -> dict:\n    \"\"\"The recorded single units of one experiment: rolling analysis and the W-a test per alpha.\n\n    Returns the per-window correlations, lags and Lasso R, and per alpha the best window, the\n    units' correlations and p there, and the significant units (p < 0.05/M).\"\"\"\n    rng = np.random.default_rng(seed)\n    with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n        res = rolling_analysis(x, y, alphas)\n        out = {\"M\": x.shape[1], \"r\": res[\"r\"], \"lag\": res[\"lag\"], \"R\": res[\"R\"], \"test\": {}}\n        done = {}\n        for a in alphas:\n            w = int(np.argmax(res[\"R\"][a]))\n            if w not in done:\n                done[w] = surrogate_pvalues(res[\"xw\"][w], res[\"yw\"][w], res[\"r\"][w], rng)\n            p = np.where(np.isnan(done[w]), 1.0, done[w])\n            out[\"test\"][a] = {\"window\": w, \"p\": p, \"r\": res[\"r\"][w], \"R\": float(res[\"R\"][a][w]),\n                              \"sig\": p < BONFERRONI / x.shape[1]}\n    return out\n\n\ndef recorded_lfp_experiment(bands: np.ndarray, y: np.ndarray, seed, alphas=(ALPHA_METHODS, ALPHA_CODE)) -> dict:\n    \"\"\"The seven recorded bands of one experiment, each on its own: best window by Lasso R and\n    the surrogate p of the band's correlation there, per alpha.\"\"\"\n    rng = np.random.default_rng(seed)\n    out = {}\n    for b in range(bands.shape[1]):\n        res = rolling_analysis(bands[:, b:b + 1], y, alphas)\n        out[b] = {}\n        for a in alphas:\n            w = int(np.argmax(res[\"R\"][a]))\n            p = float(surrogate_pvalues(res[\"xw\"][w], res[\"yw\"][w], res[\"r\"][w], rng)[0])\n            out[b][a] = {\"window\": w, \"r\": float(res[\"r\"][w, 0]), \"lag\": int(res[\"lag\"][w, 0]),\n                         \"R\": float(res[\"R\"][a][w]), \"p\": p, \"sig\": p < BONFERRONI / N_BANDS}\n    return out\n\n\ndef surrogate_draws(n_exp: int, n_iter: int, seed) -> np.ndarray:\n    \"\"\"(n_iter, n_exp) experiment indices drawn uniformly with replacement (Methods).\"\"\"\n    return np.random.default_rng(seed).integers(0, n_exp, size=(n_iter, n_exp))\n\n\ndef run_parallel(func, jobs: list, workers: int = 4) -> list:"
}
```

```
The file entries/aksenov-2026/neurovasc.py has been updated successfully. (note: the file had been modified on disk since you last read it — the edit applied cleanly, but the file contains other changes not in your context. Read it before edits that depend on surrounding content.)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nbb.py <<'EOF'
"""Tiny notebook builder: cells separated by lines '# %% [markdown]' or '# %% tags=a,b'."""
import sys, nbformat, re
src = open(sys.argv[1]).read()
nb = nbformat.v4.new_notebook()
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
parts = re.split(r"^# %%(.*)$", src, flags=re.M)
for head, body in zip(parts[1::2], parts[2::2]):
    body = body.strip("\n")
    head = head.strip()
    if head.startswith("[markdown]"):
        body = "\n".join(l[2:] if l.startswith("# ") else l.lstrip("#") for l in body.splitlines())
        c = nbformat.v4.new_markdown_cell(body)
        tags = head[len("[markdown]"):].strip()
    else:
        c = nbformat.v4.new_code_cell(body)
        tags = head
    if tags.startswith("tags="):
        c.metadata["tags"] = tags[5:].split(",")
    nb.cells.append(c)
nbformat.write(nb, sys.argv[2])
EOF
echo ok
```

```
ok
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/aksenov-2026/neurovasc.py",
 "old_string": "# --------------------------------------------------------------------------- MUA model",
 "new_string": "def participation(xw: np.ndarray) -> np.ndarray:\n    \"\"\"PI_i = lambda_1 v_i1^2 (Eq. 3) from the covariance of the window's z-scored units.\"\"\"\n    vals, vecs = _eig_desc(np.cov(xw.T))\n    return vals[0] * vecs[:, 0] ** 2\n\n\ndef cluster_fits(xw: np.ndarray, yw: np.ndarray, lag: np.ndarray, alpha: float, threshold: float) -> dict:\n    \"\"\"Lasso R of PO2 on the participating (PI > threshold) and the non-participating units.\n\n    Methods, Statistical test for limited synchronization: each cluster's units at the lag of\n    their maximum correlation in the window, as in the rolling regression. An empty cluster has\n    R None.\"\"\"\n    pi = participation(xw)\n    part = pi > threshold\n    out = {\"PI\": pi, \"n_part\": int(part.sum()), \"n_non\": int((~part).sum())}\n    for name, sel in ((\"part\", part), (\"non\", ~part)):\n        if not sel.any():\n            out[name] = None\n            continue\n        design = shifted_design(xw[None][:, :, sel], lag[None][:, sel])\n        _, r2 = lasso_batch(design, yw[None, MAX_LAG:], alpha)\n        out[name] = float(np.sqrt(r2[0]))\n    return out\n\n\ndef window_data(x: np.ndarray, y: np.ndarray, start: int) -> tuple[np.ndarray, np.ndarray]:\n    \"\"\"The z-scored units and PO2 of the window starting at `start`.\"\"\"\n    return zscore(x[start:start + WINDOW]), zscore(y[start:start + WINDOW])\n\n\n# --------------------------------------------------------------------------- MUA model"
}
```

```
The file entries/aksenov-2026/neurovasc.py has been updated successfully.
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/main.py",
 "content": "# %% [markdown]\n# # Aksenov et al. (2026), single units and PO2, from dandiset 001689\n#\n# Paper: D. P. Aksenov, E. D. Doubovikov, N. A. Serdyukova, D. A. Gascoigne, M. J. Miller,\n# A. Drobyshevsky, R. A. Linsenmeier, \"Assessing chance in neuro-vascular interactions\",\n# NeuroImage 121676, [doi:10.1016/j.neuroimage.2025.121676](https://doi.org/10.1016/j.neuroimage.2025.121676).\n#\n# Dataset: [DANDI:001689 version 0.251225.2239](https://dandiarchive.org/dandiset/001689/0.251225.2239)\n# (doi:10.48324/dandi.001689/0.251225.2239). This is the version the paper's Data and code\n# availability statement cites, and the only published version; the draft has the same 86\n# assets. It is streamed; nothing is written to disk.\n#\n# Claims: `claims/aksenov-2026.yaml`, written from the version of record (Europe PMC,\n# PMC12863138) and its supplement, and checked by a second reader. Method details the claims\n# file lacks are taken from the paper's Methods and from its code\n# (github.com/eddoubov/AssessingChanceinNeuroVascularInteractions at commit cb6269c); each is\n# cited in `neurovasc.py` or below.\n#\n# The entry has four notebooks: this one (data checks and the single-unit claims tested at\n# the best-fit window, reading W-a), `lfp_aksenov_2026.ipynb` (the LFP band claims and the link\n# claim for the band names), `wb_aksenov_2026.ipynb` (single units tested in every window,\n# reading W-b, with su-significant-neurons and fig2ab-example-correlations) and\n# `mua_aksenov_2026.ipynb` (the MUA model of Figure 4).\n#\n# | Claim | Where | Tested |\n# |---|---|---|\n# | su-neuron-count | this notebook | yes |\n# | su-bonferroni-experiments | this notebook (W-a); W-b recorded count in `wb_aksenov_2026.ipynb` | yes |\n# | figs4-no-total-synchronization | this notebook | yes |\n# | fig3-bulk-activity-does-not-track-po2 | this notebook | yes, mean single-unit activity only (no MUA in the dandiset) |\n# | fig5i-participating-clusters-predict-po2 | this notebook | yes |\n# | fig5-example-clusters-fit-better | this notebook | yes |\n# | su-significant-neurons, fig2ab-example-correlations | `wb_aksenov_2026.ipynb` | yes |\n# | lfp-band-order-link, LFP band claims, fig1b, fig1c | `lfp_aksenov_2026.ipynb` | yes |\n# | fig4-mua-model-synchrony-needed | `mua_aksenov_2026.ipynb` | yes |\n\n# %%\nimport os\nfor _k in (\"OMP_NUM_THREADS\", \"OPENBLAS_NUM_THREADS\", \"MKL_NUM_THREADS\"):\n    os.environ[_k] = \"1\"\nimport resource\nimport time\nimport zlib\n\nimport matplotlib.pyplot as plt\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\n\nimport neurovasc as nv\n\nKEY = \"aksenov-2026\"\n\n\ndef seed_of(claim: str) -> int:\n    \"\"\"The claim's seed (protocol, author step 3).\"\"\"\n    return zlib.crc32(f\"{KEY}/{claim}\".encode())\n\n\nN_ITER = 100            # surrogate iterations of 43 experiments (Methods)\nEXTRA_SEED_ITER = 10    # iterations for each of the four extra seeds (a reduction, see the notes)\nA_LA, A_LB = nv.ALPHA_METHODS, nv.ALPHA_CODE\nLREAD = {A_LA: \"L-a\", A_LB: \"L-b\"}\nT0 = time.time()\ndata = nv.load_all()\nEXPS = sorted(data[\"su\"])\nSU = {e: nv.su_arrays(data[\"su\"][e]) for e in EXPS}\nprint(f\"loaded {len(data['su'])} single-unit and {len(data['lfp'])} LFP files in {time.time() - T0:.0f} s\")\n\n# %% [markdown]\n# ## Data check\n\n# %% tags=sanity\nrows = []\nfor e in EXPS:\n    x, y = SU[e]\n    f = data[\"su\"][e]\n    rows.append({\"exp\": e, \"subject_id\": f[\"subject_id\"], \"units\": x.shape[1], \"samples\": len(y),\n                 \"rate_hz\": {m[\"rate\"] for m in f[\"meta\"].values()}.pop(),\n                 \"start_s\": {m[\"starting_time\"] for m in f[\"meta\"].values()}.pop(),\n                 \"po2_min\": y.min(), \"po2_max\": y.max(), \"unit_mean_abs_max\": np.abs(x.mean(0)).max(),\n                 \"unit_sd_min\": x.std(0).min(), \"unit_sd_max\": x.std(0).max()})\nsu_table = pd.DataFrame(rows).set_index(\"exp\")\nprint(\"single-unit files:\", len(su_table), \"experiments;\", su_table.units.sum(), \"units;\",\n      \"units per experiment\", su_table.units.min(), \"to\", su_table.units.max())\nprint(\"samples per file:\", sorted(set(su_table.samples)), \"at\", sorted(set(su_table.rate_hz)), \"Hz, starting at\",\n      sorted(set(su_table.start_s)), \"s ->\", su_table.samples.iloc[0] / su_table.rate_hz.iloc[0] / 60, \"min\")\nprint(\"PO2 (a.u.) range over files:\", round(su_table.po2_min.min(), 3), \"to\", round(su_table.po2_max.max(), 3))\nprint(\"unit series: largest |mean|\", round(su_table.unit_mean_abs_max.max(), 4), \"; SD from\",\n      round(su_table.unit_sd_min.min(), 3), \"to\", round(su_table.unit_sd_max.max(), 3),\n      \"(normalized and smoothed, as the Methods describe)\")\nlf = {e: data[\"lfp\"][e] for e in EXPS}\nprint(\"LFP files:\", len(lf), \"; samples\", sorted({len(f[\"series\"][\"tissue_po2\"]) for f in lf.values()}),\n      \"; series\", sorted({len(f[\"series\"]) for f in lf.values()}),\n      \"; start\", sorted({m[\"starting_time\"] for f in lf.values() for m in f[\"meta\"].values()}), \"s\")\nmeta = {(f[\"sex\"], f[\"age\"], f[\"strain\"], f[\"species\"]) for f in list(data[\"su\"].values()) + list(lf.values())}\nprint(\"subject metadata over all files:\", meta)\nprint(\"units of every series:\", {m[\"unit\"] for f in list(data[\"su\"].values()) + list(lf.values()) for m in f[\"meta\"].values()})\nprint(\"window: 240 samples at 2 Hz =\", nv.WINDOW / nv.FS / 60, \"min; lags 0 to\", nv.MAX_LAG / nv.FS, \"s;\",\n      \"windows per single-unit experiment\", len(nv.window_starts(1200)))\n\n# %% [markdown]\n# The files hold the processed series of the Methods (Data processing): 2 Hz, 600 s, units\n# normalized and smoothed, PO2 detrended. The single-unit and LFP files carry their own copy of\n# PO2. Below, each LFP file's PO2 is matched against every single-unit file's PO2 at shifts of\n# 0 to 11 samples: the LFP files start at 1 s and the single-unit files at 0 s, so the same\n# recording should match at a shift of 2 samples.\n\n# %% tags=finding-file-numbering\npo2_su = {e: SU[e][1] for e in EXPS}\npo2_lfp = {e: np.asarray(lf[e][\"series\"][\"tissue_po2\"]) for e in EXPS}\n\n\ndef best_match(a, b, n=1150):\n    best = (-2.0, None)\n    for s in range(12):\n        c = np.corrcoef(a[s:s + n], b[:n])[0, 1]\n        if c > best[0]:\n            best = (c, s)\n    return best\n\n\npairs = []\nfor el in EXPS:\n    c, s, es = max((*best_match(po2_su[es], po2_lfp[el]), es) for es in EXPS)\n    pairs.append({\"lfp_exp\": el, \"su_exp_with_same_po2\": es, \"shift\": s, \"r\": round(c, 5),\n                  \"max_abs_diff\": float(np.abs(po2_su[es][s:s + 1150] - po2_lfp[el][:1150]).max())})\npairs = pd.DataFrame(pairs)\nsame = (pairs.lfp_exp == pairs.su_exp_with_same_po2).sum()\nprint(f\"LFP files whose PO2 is that of the single-unit file with the same number: {same} of {len(pairs)}\")\nprint(\"every LFP file matches one single-unit file:\", pairs.su_exp_with_same_po2.nunique() == 43,\n      \"; shifts\", sorted(set(pairs[\"shift\"])), \"; r from\", pairs.r.min(), \"to\", pairs.r.max())\nprint(\"same-number pair correlation, median\", round(float(np.median([np.corrcoef(po2_su[e][2:1152], po2_lfp[e][:1150])[0, 1] for e in EXPS])), 3))\nalpha_order = sorted(EXPS, key=str)\nprint(\"LFP number k holds single-unit experiment number\", dict(zip(pairs.lfp_exp, pairs.su_exp_with_same_po2)))\nprint(\"which is the k-th single-unit number in text order:\", [str(e) for e in alpha_order] == [str(v) for v in pairs.su_exp_with_same_po2])\n\n# %% [markdown]\n# Both copies of PO2 agree once the 2-sample offset of the files' starting times is applied,\n# which is consistent with one 2 Hz clock for PO2, units and bands within a file. The files'\n# numbering does not agree between the two folders: `sub-exp-k` in `PO2_LFP_NWB` holds the\n# recording that `PO2_SU_NWB` files under the k-th experiment number in text order\n# (1, 10, 11, ..., 19, 2, 20, ...). Only experiment 1 is filed under the same number in both.\n# None of the claims pairs a band with the units of the same experiment, so the outcomes do not\n# depend on this, but a user who joins the two folders by subject would pair different recordings.\n\n# %% tags=finding-subjects\nids = sorted({f[\"subject_id\"] for f in data[\"su\"].values()}, key=lambda s: int(s.split(\"-\")[1]))\nprint(\"distinct subject_id in the single-unit files:\", len(ids), ids[:3], \"...\", ids[-1])\nprint(\"session_start_time of the single-unit files:\", sorted({data[\"su\"][e][\"session_start\"] for e in EXPS})[:3], \"...\")\nprint(\"start minute equals experiment number:\", all(int(data[\"su\"][e][\"session_start\"][14:16]) == e for e in EXPS))\nprint(\"the paper: 11 rabbits (Methods, Animal preparation); no field gives the animal of an experiment\")\n\n# %% tags=finding-band-names\nprint({k: v[\"description\"] for k, v in lf[1][\"meta\"].items()})\n\n# %% [markdown]\n# ## su-neuron-count\n#\n# > 638 single neurons were recorded across the 43 resting state experiments.\n\n# %% tags=claim:su-neuron-count\nprint(\"experiments with single units:\", len(EXPS), \"; units:\", int(su_table.units.sum()))\nprint(\"units per experiment: median\", su_table.units.median(), \", range\", su_table.units.min(), \"to\", su_table.units.max())\n\n# %% [markdown]\n# **Result: reproduced.** The dandiset holds 43 experiments of 10 min with 638 single units,\n# the paper's numbers exactly.\n#\n# ## Recorded single units at the best-fit window (reading W-a)\n#\n# For each experiment the rolling analysis gives, per window, each unit's signed maximum\n# correlation over lags of 0 to 5 s and the Lasso R of PO2 on the lag-shifted units. At the\n# window of largest R, each unit's correlation is tested against 1000 AAFT surrogate pairs and\n# counted at 0.05/M (code, Bootstrap Testing Final.ipynb, Coincidence_Distr with\n# create_simulation = 0). Both penalties are run: L-a (the Methods' objective) and L-b (the\n# code's alpha). The seed is that of su-bonferroni-experiments; experiment e uses [seed, e].\n\n# %%\nSEED_BONF = seed_of(\"su-bonferroni-experiments\")\n\n\ndef recorded(seed):\n    jobs = [(SU[e][0], SU[e][1], [seed, e]) for e in EXPS]\n    return dict(zip(EXPS, nv.run_parallel(nv.recorded_su_experiment, jobs)))\n\n\nt = time.time()\nREC = recorded(SEED_BONF)\nprint(f\"recorded analysis {time.time() - t:.0f} s\")\ntab = []\nfor e in EXPS:\n    row = {\"exp\": e, \"M\": REC[e][\"M\"]}\n    for a in (A_LA, A_LB):\n        tt = REC[e][\"test\"][a]\n        row[f\"window_{LREAD[a]}\"] = tt[\"window\"]\n        row[f\"R_{LREAD[a]}\"] = round(tt[\"R\"], 3)\n        row[f\"n_sig_{LREAD[a]}\"] = int(tt[\"sig\"].sum())\n        row[f\"sig_r_{LREAD[a]}\"] = list(np.round(tt[\"r\"][tt[\"sig\"]], 3))\n    tab.append(row)\nrec_table = pd.DataFrame(tab).set_index(\"exp\")\npd.set_option(\"display.width\", 200)\nprint(rec_table.to_string())\nprint(\"units with NaN correlation at some lag in some window (a constant 230-sample stretch):\",\n      {e: int(np.isnan(REC[e][\"r\"]).any(axis=0).sum()) for e in EXPS if np.isnan(REC[e][\"r\"]).any()})\n\n# %% [markdown]\n# ## su-bonferroni-experiments\n#\n# > 15 of the 43 recorded experiments are Bonferroni-correlated (at least one single unit\n# > correlated with PO2 beyond the surrogate null after Bonferroni correction); surrogate\n# > experiments give about 5 by chance, p_null is estimated at 0.124, and 15 is very unlikely\n# > under the binomial null.\n#\n# Surrogate experiments (Methods, Surrogate testing for Bonferroni correlated experiments, and\n# Simulation of neuronal synchronization): 100 iterations of 43 experiments drawn with\n# replacement, AAFT surrogates of the whole PO2 and unit series, units Cholesky-synchronized to\n# the recorded units window by window, the same best-window test. S-a (Methods) uses all units\n# of a drawn experiment with 15 or fewer; S-b (code) counts such a draw as not significant.\n# Draws with more than 15 units use 15 drawn without replacement in both. The draws use\n# [seed + 1, 0] and surrogate experiment j of iteration i uses [seed + 1, i, j].\n\n# %%\ndef surrogates(seed, n_iter):\n    draws = nv.surrogate_draws(len(EXPS), n_iter, [seed, 0])\n    jobs = [(SU[EXPS[k]][0], SU[EXPS[k]][1], [seed, i, j]) for i in range(n_iter) for j, k in enumerate(draws[i])]\n    res = nv.run_parallel(nv.su_surrogate_experiment, jobs)\n    counts = {}\n    for a in (A_LA, A_LB):\n        sig = np.array([r[\"sig\"][a] for r in res]).reshape(n_iter, len(EXPS))\n        small = np.array([r[\"n_units\"] < nv.SU_SURROGATE_MAX for r in res]).reshape(n_iter, len(EXPS))\n        counts[(a, \"S-a\")] = sig.sum(axis=1)\n        counts[(a, \"S-b\")] = (sig & ~small).sum(axis=1)\n    return counts, res\n\n\nt = time.time()\nCOUNTS, SURR = surrogates(SEED_BONF + 1, N_ITER)\nprint(f\"{N_ITER} x 43 surrogate experiments in {time.time() - t:.0f} s;\",\n      f\"peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB (this process)\")\nprint(\"draws with fewer than 15 units:\", sum(r[\"n_units\"] < 15 for r in SURR), \"of\", len(SURR))\n\n# %% tags=claim:su-bonferroni-experiments\nz_obs = {a: int(rec_table[f\"n_sig_{LREAD[a]}\"].gt(0).sum()) for a in (A_LA, A_LB)}\nrows = []\nfor a in (A_LA, A_LB):\n    for s in (\"S-a\", \"S-b\"):\n        c = COUNTS[(a, s)]\n        p_null = nv.map_estimate(c)\n        lo, hi = nv.credible_interval(c)\n        rows.append({\"reading\": f\"W-a, {LREAD[a]}, {s}\", \"z_obs\": z_obs[a], \"surrogate_mean\": c.mean(),\n                     \"surrogate_sd\": c.std(), \"MAP_p_null\": round(p_null, 4), \"CI95\": (round(lo, 4), round(hi, 4)),\n                     \"binomial_p\": nv.binomial_p(z_obs[a], p_null),\n                     \"z_obs_ok (15+-1.5)\": abs(z_obs[a] - 15) <= 1.5, \"mean_ok (5+-0.5)\": abs(c.mean() - 5) <= 0.5,\n                     \"MAP_ok (0.124+-0.0124)\": abs(p_null - 0.124) <= 0.0124})\nbonf = pd.DataFrame(rows)\nprint(bonf.to_string())\nprint(\"Bonferroni-correlated experiments, L-a:\", [e for e in EXPS if rec_table.loc[e, \"n_sig_L-a\"] > 0])\nprint(\"Bonferroni-correlated experiments, L-b:\", [e for e in EXPS if rec_table.loc[e, \"n_sig_L-b\"] > 0])\nprint(\"the paper's numbers: P(B(43, 0.124) >= 15) =\", f\"{nv.binomial_p(15, 0.124):.3g};\",\n      \"P(B(43, 0.124) >= 17) =\", f\"{nv.binomial_p(17, 0.124):.3g}; printed 6.53e-6\")\n\n# %%\nfig, ax = plt.subplots(1, 2, figsize=(10, 3.2))\nfor a, axx in zip((A_LA, A_LB), ax):\n    c = COUNTS[(a, \"S-a\")]\n    k = np.arange(0, 20)\n    axx.hist(c, bins=np.arange(-0.5, 20.5), density=True, alpha=0.6, label=\"surrogate iterations (S-a)\")\n    axx.plot(k, stats.binom.pmf(k, 43, nv.map_estimate(c)), \"r-\", label=\"B(43, MAP)\")\n    axx.axvline(z_obs[a], color=\"k\", ls=\"--\", label=\"recorded\")\n    axx.set_title(f\"single units, {LREAD[a]}\")\n    axx.set_xlabel(\"Bonferroni-correlated experiments of 43\")\nax[0].legend(fontsize=7)\nplt.tight_layout()\nprint(\"surrogate counts range\", {f\"{LREAD[a]}, {s}\": (int(COUNTS[(a, s)].min()), int(COUNTS[(a, s)].max())) for a, s in COUNTS},\n      \"; all within the 0 to 19 axis:\", all(COUNTS[k].max() < 20 for k in COUNTS))\n\n# %% [markdown]\n# Seed sensitivity. The recorded test is repeated under the claim's seed plus 1000, 2000, 3000\n# and 4000, and the surrogate experiments under the same four seeds with 10 iterations of 43\n# each (a reduction from 100, for time; the MAP from 430 surrogate experiments has a posterior\n# SD near 0.016).\n\n# %% tags=claim:su-bonferroni-experiments\nseed_rows = []\nfor k in range(5):\n    s = SEED_BONF + 1000 * k\n    rec_k = REC if k == 0 else recorded(s)\n    cnt_k = COUNTS if k == 0 else surrogates(s + 1, EXTRA_SEED_ITER)[0]\n    for a in (A_LA, A_LB):\n        z = sum(int(rec_k[e][\"test\"][a][\"sig\"].any()) for e in EXPS)\n        for sname in (\"S-a\", \"S-b\"):\n            c = cnt_k[(a, sname)]\n            pn = nv.map_estimate(c)\n            seed_rows.append({\"seed\": f\"+{1000 * k}\", \"reading\": f\"{LREAD[a]}, {sname}\", \"iterations\": len(c),\n                              \"z_obs\": z, \"surrogate_mean\": round(c.mean(), 2), \"MAP\": round(pn, 4),\n                              \"binomial_p\": nv.binomial_p(z, pn)})\nseed_table = pd.DataFrame(seed_rows)\nprint(seed_table.to_string())\nprint(seed_table.groupby(\"reading\")[[\"z_obs\", \"surrogate_mean\", \"MAP\", \"binomial_p\"]].agg([\"min\", \"max\"]).to_string())\n\n# %% [markdown]\n# **Result: (written after the run)**\n#\n# ## figs4-no-total-synchronization\n#\n# > In the Bonferroni-correlated experiments, the synchronization index of single units does not\n# > differ between the window of best Lasso fit to PO2 and the window of weakest fit.\n#\n# For each Bonferroni-correlated experiment (W-a set, per penalty), the windows of largest and\n# smallest Lasso R, and the SI of all units there (Eq. 2) under K-a (Methods) and K-b (code).\n# Paired t-test over the experiments. Experiment e uses [seed, e] (and seed plus 1000 to 4000).\n\n# %% tags=claim:figs4-no-total-synchronization\nSEED_S4 = seed_of(\"figs4-no-total-synchronization\")\n\n\ndef figs4(seed, verbose=False):\n    rows = []\n    for a in (A_LA, A_LB):\n        sel = [e for e in EXPS if REC[e][\"test\"][a][\"sig\"].any()]\n        for K in (\"K-a\", \"K-b\"):\n            si_max, si_min = [], []\n            for e in sel:\n                rng = np.random.default_rng([seed, e, 0 if K == \"K-a\" else 1, 0 if a == A_LA else 1])\n                R = REC[e][\"R\"][a]\n                x, y = SU[e]\n                hi = nv.sync_index(nv.window_data(x, y, int(np.argmax(R)))[0], rng, K)[\"SI\"]\n                lo = nv.sync_index(nv.window_data(x, y, int(np.argmin(R)))[0], rng, K)[\"SI\"]\n                si_max.append(hi)\n                si_min.append(lo)\n                if verbose:\n                    print(f\"  {LREAD[a]} {K} exp {e}: R max {R.max():.3f} (window {np.argmax(R)}), SI {hi:.3f};\"\n                          f\" R min {R.min():.3f} (window {np.argmin(R)}), SI {lo:.3f}\")\n            t_stat, p = stats.ttest_rel(si_max, si_min)\n            rows.append({\"reading\": f\"W-a, {LREAD[a]}, {K}\", \"n\": len(sel), \"SI_bestfit_mean\": np.mean(si_max),\n                         \"SI_weakfit_mean\": np.mean(si_min), \"t\": t_stat, \"p\": p,\n                         \"SI_bestfit_zero\": int(np.sum(np.array(si_max) == 0)),\n                         \"SI_weakfit_zero\": int(np.sum(np.array(si_min) == 0))})\n    return pd.DataFrame(rows)\n\n\ns4 = figs4(SEED_S4, verbose=True)\nprint(s4.to_string())\ns4_seeds = pd.concat([figs4(SEED_S4 + 1000 * k).assign(seed=f\"+{1000 * k}\") for k in range(1, 5)])\nprint(\"p under the four other seeds:\")\nprint(s4_seeds.pivot(index=\"reading\", columns=\"seed\", values=\"p\").to_string())\n\n# %% [markdown]\n# **Result: (written after the run)**\n#\n# ## fig3-bulk-activity-does-not-track-po2\n#\n# > In example experiments where single neurons are correlated with PO2, the averaged\n# > single-unit activity and the multi-unit activity are not correlated with PO2.\n#\n# The dandiset holds no multi-unit activity, so only the mean single-unit activity is tested:\n# the mean of the experiment's z-scored units at the best-fit window, its signed maximum\n# correlation with PO2 over lags of 0 to 5 s, and its p from 1000 AAFT surrogate pairs, at\n# p < 0.05. Reading (a): the Figure 3A candidates (Bonferroni-correlated, 15 units, a positively\n# correlated significant neuron) and the Figure 3G candidates (exactly one significant neuron,\n# negatively correlated). Reading (b): every Bonferroni-correlated experiment.\n\n# %% tags=claim:fig3-bulk-activity-does-not-track-po2\nSEED_F3 = seed_of(\"fig3-bulk-activity-does-not-track-po2\")\n\n\ndef mean_test(e, a, rng):\n    x, y = SU[e]\n    w = REC[e][\"test\"][a][\"window\"]\n    xw, yw = nv.window_data(x, y, w)\n    m = nv.zscore(xw.mean(axis=1))\n    with np.errstate(invalid=\"ignore\"):\n        r, lag = nv.best_lag(nv.lagged_corr(m[None, :, None], yw[None]))\n    p = nv.surrogate_pvalues(m[:, None], yw, r[0], rng)\n    return float(r[0, 0]), int(lag[0, 0]) / nv.FS, float(p[0])\n\n\ndef candidates(a):\n    fig3a = [e for e in EXPS if REC[e][\"M\"] == 15 and (REC[e][\"test\"][a][\"r\"][REC[e][\"test\"][a][\"sig\"]] > 0).any()]\n    fig3g = [e for e in EXPS if REC[e][\"test\"][a][\"sig\"].sum() == 1 and (REC[e][\"test\"][a][\"r\"][REC[e][\"test\"][a][\"sig\"]] < 0).all()]\n    return fig3a, fig3g\n\n\ndef fig3(seed, verbose=False):\n    out = {}\n    for a in (A_LA, A_LB):\n        sel = [e for e in EXPS if REC[e][\"test\"][a][\"sig\"].any()]\n        rows = []\n        for e in sel:\n            rng = np.random.default_rng([seed, e, 0 if a == A_LA else 1])\n            r, lag_s, p = mean_test(e, a, rng)\n            tt = REC[e][\"test\"][a]\n            rows.append({\"exp\": e, \"M\": REC[e][\"M\"], \"sig_neuron_r\": list(np.round(tt[\"r\"][tt[\"sig\"]], 3)),\n                         \"sig_neuron_p_max\": float(tt[\"p\"][tt[\"sig\"]].max()), \"mean_SU_r\": round(r, 3),\n                         \"mean_SU_lag_s\": lag_s, \"mean_SU_p\": p, \"mean_SU_significant\": p < 0.05})\n        df = pd.DataFrame(rows).set_index(\"exp\")\n        out[a] = df\n        if verbose:\n            fa, fg = candidates(a)\n            print(f\"--- {LREAD[a]}: Figure 3A candidates {fa}, Figure 3G candidates {fg}\")\n            print(df.to_string())\n            ex = fa + fg\n            print(f\"reading (a): mean SU not significant in {int((~df.loc[ex, 'mean_SU_significant']).sum())} of {len(ex)} candidates\")\n            print(f\"reading (b): mean SU not significant in {int((~df.mean_SU_significant).sum())} of {len(df)} experiments\")\n    return out\n\n\nF3 = fig3(SEED_F3, verbose=True)\nfor k in range(1, 5):\n    o = fig3(SEED_F3 + 1000 * k)\n    print(f\"seed +{1000 * k}:\", {LREAD[a]: (int((~o[a].mean_SU_significant).sum()), len(o[a]),\n                                          {e: round(o[a].loc[e, 'mean_SU_p'], 4) for e in sum(candidates(a), [])}) for a in o})\n\n# %% [markdown]\n# **Result: (written after the run)**\n#\n# ## fig5i-participating-clusters-predict-po2\n#\n# > Across the Bonferroni-correlated experiments, Lasso regression of PO2 on the neurons of the\n# > participating cluster (participation index above 0.15) explains PO2 significantly better\n# > than regression on the non-participating neurons.\n#\n# At each experiment's best-fit window: PI from the units' covariance, the participating cluster\n# PI > 0.15 (P-a) or 0.3 (P-b), Lasso R of each cluster, Fisher's Z, paired t-test. Empty\n# clusters: (i) left out, (ii) R = 0.\n\n# %% tags=claim:fig5i-participating-clusters-predict-po2\ndef fig5_rows(a, thr):\n    rows = []\n    for e in EXPS:\n        if not REC[e][\"test\"][a][\"sig\"].any():\n            continue\n        x, y = SU[e]\n        w = REC[e][\"test\"][a][\"window\"]\n        xw, yw = nv.window_data(x, y, w)\n        cf = nv.cluster_fits(xw, yw, REC[e][\"lag\"][w], a, thr)\n        rows.append({\"exp\": e, \"M\": REC[e][\"M\"], \"n_part\": cf[\"n_part\"], \"n_non\": cf[\"n_non\"],\n                     \"R_part\": cf[\"part\"], \"R_non\": cf[\"non\"], \"R_all\": REC[e][\"test\"][a][\"R\"],\n                     \"PI_max\": round(float(cf[\"PI\"].max()), 3), \"lambda1\": round(float(cf[\"PI\"].sum()), 3)})\n    return pd.DataFrame(rows).set_index(\"exp\")\n\n\nf5 = []\nfor a in (A_LA, A_LB):\n    for thr, pname in ((0.15, \"P-a\"), (0.3, \"P-b\")):\n        df = fig5_rows(a, thr)\n        print(f\"--- {LREAD[a]}, {pname} (PI > {thr})\")\n        print(df.to_string())\n        for empty in (\"(i) left out\", \"(ii) R = 0\"):\n            d2 = df.dropna() if empty.startswith(\"(i)\") else df.fillna(0.0)\n            zp, zn = np.arctanh(d2.R_part.astype(float)), np.arctanh(d2.R_non.astype(float))\n            t_stat, p = stats.ttest_rel(zp, zn) if len(d2) > 1 else (np.nan, np.nan)\n            f5.append({\"reading\": f\"W-a, {LREAD[a]}, {pname}, {empty}\", \"n\": len(d2),\n                       \"mean_Z_part\": zp.mean(), \"mean_Z_non\": zn.mean(), \"part_higher\": int((zp > zn).sum()),\n                       \"t\": t_stat, \"p_two_sided\": p})\nf5 = pd.DataFrame(f5)\nprint(f5.to_string())\n\n# %% [markdown]\n# **Result: (written after the run)**\n#\n# ## fig5-example-clusters-fit-better\n#\n# > In the two Figure 3 experiments, Lasso regression on the neurons of the participating\n# > cluster fits PO2 better, during periods of high synchronization.\n#\n# The Figure 3 candidates of reading (a) above. Readings: (a) the participating cluster's R\n# exceeds the absolute correlation of the best Bonferroni-correlated neuron at the best-fit\n# window; (b) it exceeds the non-participating cluster's R; (c) it exceeds the absolute\n# correlation of the mean single-unit activity at that window. The SI there (K-a) is reported.\n\n# %% tags=claim:fig5-example-clusters-fit-better\nSEED_F5 = seed_of(\"fig5-example-clusters-fit-better\")\nfor a in (A_LA, A_LB):\n    fa, fg = candidates(a)\n    for thr, pname in ((0.15, \"P-a\"), (0.3, \"P-b\")):\n        df = fig5_rows(a, thr)\n        print(f\"--- {LREAD[a]}, {pname}: Figure 3A candidates {fa}, Figure 3G candidates {fg}\")\n        for e in fa + fg:\n            tt = REC[e][\"test\"][a]\n            best_neuron = float(np.abs(tt[\"r\"][tt[\"sig\"]]).max())\n            mean_r = abs(F3[a].loc[e, \"mean_SU_r\"])\n            rp, rn = df.loc[e, \"R_part\"], df.loc[e, \"R_non\"]\n            x, y = SU[e]\n            si = nv.sync_index(nv.window_data(x, y, tt[\"window\"])[0], np.random.default_rng([SEED_F5, e]), \"K-a\")[\"SI\"]\n            print(f\"exp {e}: R_part {rp}, R_non {rn}, |r| best neuron {best_neuron:.3f}, |r| mean SU {mean_r:.3f}, SI {si:.3f};\"\n                  f\" (a) {rp is not None and rp > best_neuron}, (b) {rp is not None and (rn is None or rp > rn)},\"\n                  f\" (c) {rp is not None and rp > mean_r}\")\n\n# %% [markdown]\n# **Result: (written after the run)**\n\n# %%\nprint(f\"notebook run time {(time.time() - T0) / 60:.1f} min; peak memory of this process \"\n      f\"{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB\")\n\n# %% [markdown]\n# ## Summary\n#\n# (written after the run)\n"
}
```

```
File created successfully at: /tmp/claude-1001/main.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cd entries/aksenov-2026; sed 's/^N_ITER = 100 /N_ITER = 2 /; s/^EXTRA_SEED_ITER = 10 /EXTRA_SEED_ITER = 1 /; s/^data = nv.load_all()/import pickle; data = pickle.load(open("\/tmp\/claude-1001\/data.pkl","rb"))/' $TMPDIR/main.py | grep -v "^# %%" > $TMPDIR/main_dev.py; sed -i 's/^plt.tight_layout()/plt.tight_layout(); plt.close("all")/' $TMPDIR/main_dev.py; time python $TMPDIR/main_dev.py 2>&1 | tail -150
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/main_dev.py", line 48, in <module>
    import neurovasc as nv
ModuleNotFoundError: No module named 'neurovasc'

real	0m1.275s
user	0m1.147s
sys	0m0.130s
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cd entries/aksenov-2026; time PYTHONPATH=. python $TMPDIR/main_dev.py 2>&1 | tail -150
```

```
L-b K-b exp 27: R max 0.729 (window 243), SI 0.267; R min 0.357 (window 554), SI 0.042
  L-b K-b exp 36: R max 0.707 (window 85), SI 0.201; R min 0.355 (window 346), SI 0.276
  L-b K-b exp 40: R max 0.669 (window 876), SI 0.094; R min 0.234 (window 89), SI 0.134
         reading   n  SI_bestfit_mean  SI_weakfit_mean         t         p  SI_bestfit_zero  SI_weakfit_zero
0  W-a, L-a, K-a  13         0.133412         0.091812  1.575776  0.141061                1                3
1  W-a, L-a, K-b  13         0.167967         0.128488  1.794369  0.097967                0                0
2  W-a, L-b, K-a  16         0.126329         0.101768  0.968968  0.347927                1                4
3  W-a, L-b, K-b  16         0.158040         0.139249  0.801113  0.435573                0                0
p under the four other seeds:
seed              +1000     +2000     +3000     +4000
reading                                              
W-a, L-a, K-a  0.140641  0.142215  0.140659  0.088859
W-a, L-a, K-b  0.099794  0.098099  0.100671  0.105635
W-a, L-b, K-a  0.350850  0.437920  0.435974  0.350252
W-a, L-b, K-b  0.427342  0.416560  0.430963  0.439532
--- L-a: Figure 3A candidates [7], Figure 3G candidates []
      M           sig_neuron_r  sig_neuron_p_max  mean_SU_r  mean_SU_lag_s  mean_SU_p  mean_SU_significant
exp                                                                                                       
4     7                [0.534]          0.000478      0.178            4.5   0.592623                False
7    15         [0.527, 0.376]          0.003256      0.374            3.0   0.115035                False
[... 134 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cd entries/aksenov-2026; PYTHONPATH=. timeout 1 true; date -u
```

```
Thu Dec 10 02:37:44 UTC 2026
```

**Agent calls Bash**

```bash
curl -s -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/eddoubov/AssessingChanceinNeuroVascularInteractions/cb6269caf76e87c9f0467ba35426e028364d6bb4/PO2_LFP_Data/README; curl -s https://raw.githubusercontent.com/eddoubov/AssessingChanceinNeuroVascularInteractions/cb6269caf76e87c9f0467ba35426e028364d6bb4/PO2_LFP_Data/README | head -3
```

Result: the fetched text is not kept.

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/lfp.py",
 "content": "# %% [markdown]\n# # Aksenov et al. (2026), LFP bands and PO2, from dandiset 001689\n#\n# Paper: Aksenov et al., \"Assessing chance in neuro-vascular interactions\", NeuroImage 121676,\n# [doi:10.1016/j.neuroimage.2025.121676](https://doi.org/10.1016/j.neuroimage.2025.121676).\n# Dataset: [DANDI:001689 version 0.251225.2239](https://dandiarchive.org/dandiset/001689/0.251225.2239),\n# the version the paper cites and the only published one (see `reproduce_aksenov_2026.ipynb`).\n# Claims: `claims/aksenov-2026.yaml`.\n#\n# This notebook tests the LFP claims: lfp-band-order-link (added by this attempt),\n# lfp-delta-exceeds-chance, the six lfp-*-not-above-chance claims,\n# fig1b-surrogates-correlate-every-band and fig1c-delta-surrogate-histogram.\n#\n# The files name their band series `lfp_band_1` to `lfp_band_7`, \"LFP band feature column k\",\n# without the band. The names come from the README of the paper's code repository\n# (`PO2_LFP_Data/README` at commit cb6269c): \"LFP band data, in order, consists of the delta,\n# theta, alpha, beta, gamma1, gamma2, and gamma3 bands\". The link claim checks that the files\n# are the repository's CSVs, column for column, so that the README's order applies.\n\n# %%\nimport os\nfor _k in (\"OMP_NUM_THREADS\", \"OPENBLAS_NUM_THREADS\", \"MKL_NUM_THREADS\"):\n    os.environ[_k] = \"1\"\nimport io\nimport resource\nimport time\nimport urllib.request\nimport zlib\n\nimport matplotlib.pyplot as plt\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\n\nimport neurovasc as nv\n\nKEY = \"aksenov-2026\"\n\n\ndef seed_of(claim: str) -> int:\n    return zlib.crc32(f\"{KEY}/{claim}\".encode())\n\n\nN_ITER = 100\nEXTRA_SEED_ITER = 25\nA_LA, A_LB = nv.ALPHA_METHODS, nv.ALPHA_CODE\nLREAD = {A_LA: \"L-a\", A_LB: \"L-b\"}\nREPO = \"https://raw.githubusercontent.com/eddoubov/AssessingChanceinNeuroVascularInteractions/cb6269caf76e87c9f0467ba35426e028364d6bb4\"\nT0 = time.time()\ndata = nv.load_all()\nEXPS = sorted(data[\"lfp\"])\nLFP = {e: nv.lfp_arrays(data[\"lfp\"][e]) for e in EXPS}\nprint(f\"loaded {len(EXPS)} LFP files in {time.time() - T0:.0f} s\")\n\n# %% tags=sanity\nprint(\"files:\", len(EXPS), \"; series per file:\", sorted({len(data['lfp'][e]['series']) for e in EXPS}),\n      \"; samples:\", sorted({len(data['lfp'][e]['series']['tissue_po2']) for e in EXPS}), \"(the code uses the first 1190)\")\nprint(\"band descriptions:\", sorted({m[\"description\"] for e in EXPS for k, m in data[\"lfp\"][e][\"meta\"].items() if k.startswith(\"lfp_band\")})[:3], \"...\")\nb_all = np.stack([LFP[e][0] for e in EXPS])\nprint(\"band series SD (a.u.), median over experiments:\", np.round(np.median(b_all.std(axis=1), axis=0), 4))\nprint(\"band series range:\", round(float(b_all.min()), 3), \"to\", round(float(b_all.max()), 3))\nprint(\"PO2 range:\", round(min(LFP[e][1].min() for e in EXPS), 3), \"to\", round(max(LFP[e][1].max() for e in EXPS), 3))\nprint(\"windows per experiment:\", len(nv.window_starts(nv.LFP_SAMPLES)))\n\n# %% [markdown]\n# The bands are not z-scored in the files (the Methods say they were); every window is z-scored\n# before the correlation and the Lasso, so this changes nothing below.\n#\n# ## lfp-band-order-link\n#\n# Records are matched by experiment number (`rs_expN.csv` and `sub-exp-N`) and column order.\n# The link holds when every file's PO2 and seven band series equal the CSV's columns 2 to 9.\n\n# %% tags=claim:lfp-band-order-link\nreadme = urllib.request.urlopen(f\"{REPO}/PO2_LFP_Data/README\").read().decode()\nprint([s.strip() for s in readme.split(\".\") if \"delta\" in s])\nmatch, worst = [], 0.0\nfor e in EXPS:\n    csv = np.loadtxt(io.StringIO(urllib.request.urlopen(f\"{REPO}/PO2_LFP_Data/rs_exp{e}.csv\").read().decode()), delimiter=\",\")\n    f = data[\"lfp\"][e][\"series\"]\n    mine = np.column_stack([f[\"tissue_po2\"]] + [f[f\"lfp_band_{i}\"] for i in range(1, 8)])\n    ok = csv.shape == (mine.shape[0], 9) and np.allclose(csv[:, 1:], mine, rtol=0, atol=1e-12)\n    worst = max(worst, float(np.abs(csv[:, 1:] - mine).max())) if csv.shape[0] == mine.shape[0] else np.inf\n    match.append(ok)\nprint(f\"files equal to the repository's CSVs: {sum(match)} of {len(EXPS)}; largest difference {worst:.2e}\")\nprint(\"CSV time column starts at\", csv[0, 0], \"s, step\", csv[1, 0] - csv[0, 0], \"s\")\n\n# %% [markdown]\n# **Result: (written after the run)**\n#\n# ## Recorded experiments, per band\n#\n# For each band and experiment, the window of largest Lasso R of PO2 on the lag-shifted band\n# (L-a and L-b), then the band's signed maximum correlation there against 1000 AAFT surrogate\n# pairs, Bonferroni-correlated at p < 0.05/7 (Methods, LFP band data analysis; code\n# Coincidence_Distr). Each band claim has its own seed: experiment e of band b uses\n# [seed of the band's claim, e].\n\n# %%\nCLAIMS = {\"delta\": \"lfp-delta-exceeds-chance\", \"theta\": \"lfp-theta-not-above-chance\",\n          \"alpha\": \"lfp-alpha-not-above-chance\", \"beta\": \"lfp-beta-not-above-chance\",\n          \"gamma1\": \"lfp-gamma1-not-above-chance\", \"gamma2\": \"lfp-gamma2-not-above-chance\",\n          \"gamma3\": \"lfp-gamma3-not-above-chance\"}\nPAPER = pd.DataFrame({\"recorded\": [16, 8, 7, 4, 6, 4, 7], \"surr_mean\": [5.95, 4.25, 4.25, 4.39, 4.63, 3.25, 4.70],\n                      \"surr_sd\": [2.46, 1.75, 1.75, 1.95, 2.24, 1.67, 2.09],\n                      \"MAP\": [0.1384, 0.110, 0.0988, 0.102, 0.108, 0.0756, 0.109],\n                      \"p\": [1.14e-4, 0.0935, 0.127, 0.652, 0.316, 0.411, 0.185]}, index=nv.BANDS)\n\n\ndef band_job(band, e, seed):\n    x, y = LFP[e]\n    return nv.recorded_lfp_experiment(x[:, band:band + 1], y, seed)[0]\n\n\ndef recorded(offset=0):\n    jobs = [(b, e, [seed_of(CLAIMS[nv.BANDS[b]]) + offset, e]) for b in range(7) for e in EXPS]\n    res = nv.run_parallel(band_job, jobs)\n    return {(b, e): r for (b, e, _), r in zip(jobs, res)}\n\n\nt = time.time()\nREC = recorded()\nprint(f\"recorded analysis {time.time() - t:.0f} s\")\nz_obs = {(b, a): sum(REC[(b, e)][a][\"sig\"] for e in EXPS) for b in range(7) for a in (A_LA, A_LB)}\nprint(pd.DataFrame({LREAD[a]: [z_obs[(b, a)] for b in range(7)] for a in (A_LA, A_LB)}, index=nv.BANDS).assign(paper=PAPER.recorded).to_string())\nfor b in range(7):\n    sig = [e for e in EXPS if REC[(b, e)][A_LA][\"sig\"]]\n    print(nv.BANDS[b], \"L-a Bonferroni-correlated:\", {e: round(REC[(b, e)][A_LA][\"r\"], 3) for e in sig})\n\n# %% [markdown]\n# Surrogate experiments: for each band, 100 iterations of 43 experiments drawn with replacement\n# (draws from [seed + 1, 0]); AAFT surrogates of the whole PO2 and band series, the same\n# best-window selection and test (surrogate experiment j of iteration i uses [seed + 1, i, j]).\n\n# %%\ndef surr_job(band, e, seed):\n    x, y = LFP[e]\n    return nv.lfp_surrogate_experiment(x[:, band], y, seed)\n\n\ndef surrogates(band, seed, n_iter):\n    draws = nv.surrogate_draws(len(EXPS), n_iter, [seed, 0])\n    jobs = [(band, EXPS[k], [seed, i, j]) for i in range(n_iter) for j, k in enumerate(draws[i])]\n    res = nv.run_parallel(surr_job, jobs)\n    return {a: np.array([r[\"sig\"][a] for r in res]).reshape(n_iter, len(EXPS)).sum(axis=1) for a in (A_LA, A_LB)}\n\n\nt = time.time()\nCOUNTS = {b: surrogates(b, seed_of(CLAIMS[nv.BANDS[b]]) + 1, N_ITER) for b in range(7)}\nprint(f\"7 x {N_ITER} x 43 surrogate experiments in {time.time() - t:.0f} s; peak memory \"\n      f\"{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB (this process)\")\n\n\ndef table(b):\n    rows = []\n    for a in (A_LA, A_LB):\n        c = COUNTS[b][a]\n        pn = nv.map_estimate(c)\n        rows.append({\"band\": nv.BANDS[b], \"reading\": LREAD[a], \"z_obs\": z_obs[(b, a)], \"surr_mean\": c.mean(),\n                     \"surr_sd\": round(c.std(), 2), \"MAP\": round(pn, 4), \"CI95\": tuple(round(v, 4) for v in nv.credible_interval(c)),\n                     \"binomial_p\": nv.binomial_p(z_obs[(b, a)], pn), \"below_0.05/7\": nv.binomial_p(z_obs[(b, a)], pn) < 0.05 / 7,\n                     \"paper\": f\"{PAPER.recorded.iloc[b]}, {PAPER.surr_mean.iloc[b]} +- {PAPER.surr_sd.iloc[b]}, MAP {PAPER.MAP.iloc[b]}, p {PAPER.p.iloc[b]}\"})\n    return pd.DataFrame(rows)\n\n\ndef check(b):\n    tb = table(b)\n    tb[\"z_ok\"] = (tb.z_obs - PAPER.recorded.iloc[b]).abs() <= 0.1 * PAPER.recorded.iloc[b]\n    tb[\"mean_ok\"] = (tb.surr_mean - PAPER.surr_mean.iloc[b]).abs() <= PAPER.surr_sd.iloc[b]\n    tb[\"MAP_ok\"] = (tb.MAP - PAPER.MAP.iloc[b]).abs() <= PAPER.surr_sd.iloc[b] / 43\n    return tb\n\n\nALL = pd.concat([check(b) for b in range(7)], ignore_index=True)\n\n# %% [markdown]\n# Seed sensitivity: the recorded test under the claims' seeds plus 1000 to 4000, and the\n# surrogate experiments under the same seeds with 25 iterations of 43 each (a reduction from\n# 100, for time).\n\n# %%\nSEEDS = []\nfor k in range(1, 5):\n    rec_k = recorded(1000 * k)\n    for b in range(7):\n        cnt = surrogates(b, seed_of(CLAIMS[nv.BANDS[b]]) + 1000 * k + 1, EXTRA_SEED_ITER)\n        for a in (A_LA, A_LB):\n            z = sum(rec_k[(b, e)][a][\"sig\"] for e in EXPS)\n            pn = nv.map_estimate(cnt[a])\n            SEEDS.append({\"band\": nv.BANDS[b], \"reading\": LREAD[a], \"seed\": f\"+{1000 * k}\", \"z_obs\": z,\n                          \"surr_mean\": cnt[a].mean(), \"MAP\": round(pn, 4), \"binomial_p\": nv.binomial_p(z, pn)})\nSEEDS = pd.DataFrame(SEEDS)\nSEED_RANGE = SEEDS.groupby([\"band\", \"reading\"])[[\"z_obs\", \"surr_mean\", \"MAP\", \"binomial_p\"]].agg([\"min\", \"max\"])\nprint(f\"done at {(time.time() - T0) / 60:.1f} min\")\n\n\ndef show(band):\n    b = nv.BANDS.index(band)\n    print(ALL[ALL.band == band].drop(columns=\"band\").to_string())\n    print(\"other four seeds:\")\n    print(SEED_RANGE.loc[band].to_string())\n\n\n# %% [markdown]\n# ## lfp-delta-exceeds-chance\n#\n# > For the delta band (0 to 4 Hz), 16 of 43 recorded experiments are Bonferroni-correlated\n# > with PO2 against 5.95 +/- 2.46 in surrogate experiments; the MAP estimate of p_null is\n# > 0.1384 and p = 1.14e-4, significant at the Bonferroni level. Delta is the only band above\n# > chance.\n\n# %% tags=claim:lfp-delta-exceeds-chance\nshow(\"delta\")\nprint(\"bands with binomial p < 0.05/7:\", {r: list(ALL[(ALL.reading == r) & ALL[\"below_0.05/7\"]].band) for r in (\"L-a\", \"L-b\")})\n\n# %% [markdown]\n# **Result: (written after the run)**\n#\n# ## lfp-theta-not-above-chance\n\n# %% tags=claim:lfp-theta-not-above-chance\nshow(\"theta\")\n\n# %% [markdown]\n# **Result: (written after the run)**\n#\n# ## lfp-alpha-not-above-chance\n\n# %% tags=claim:lfp-alpha-not-above-chance\nshow(\"alpha\")\n\n# %% [markdown]\n# **Result: (written after the run)**\n#\n# ## lfp-beta-not-above-chance\n\n# %% tags=claim:lfp-beta-not-above-chance\nshow(\"beta\")\n\n# %% [markdown]\n# **Result: (written after the run)**\n#\n# ## lfp-gamma1-not-above-chance\n\n# %% tags=claim:lfp-gamma1-not-above-chance\nshow(\"gamma1\")\n\n# %% [markdown]\n# **Result: (written after the run)**\n#\n# ## lfp-gamma2-not-above-chance\n\n# %% tags=claim:lfp-gamma2-not-above-chance\nshow(\"gamma2\")\n\n# %% [markdown]\n# **Result: (written after the run)**\n#\n# ## lfp-gamma3-not-above-chance\n\n# %% tags=claim:lfp-gamma3-not-above-chance\nshow(\"gamma3\")\n\n# %% [markdown]\n# **Result: (written after the run)**\n#\n# ## fig1b-surrogates-correlate-every-band\n#\n# > Independently generated surrogate LFP and PO2 series, analysed like the recorded data, give\n# > Bonferroni-significant correlations in every LFP band.\n\n# %% tags=claim:fig1b-surrogates-correlate-every-band\nfor a in (A_LA, A_LB):\n    tot = {nv.BANDS[b]: int(COUNTS[b][a].sum()) for b in range(7)}\n    print(LREAD[a], \"Bonferroni-correlated surrogate experiments over 100 x 43:\", tot)\n    print(\"   mean per 43:\", {k: round(v / N_ITER, 2) for k, v in tot.items()}, \"; paper\", dict(zip(nv.BANDS, PAPER.surr_mean)))\n    print(\"   every band more than one:\", all(v > 1 for v in tot.values()))\n\n# %% [markdown]\n# **Result: (written after the run)**\n#\n# ## fig1c-delta-surrogate-histogram\n#\n# > In the delta band, about 22% of the 100 surrogate iterations contain exactly 5\n# > Bonferroni-correlated surrogate experiments, and the histogram follows the binomial with the\n# > MAP p_null.\n\n# %% tags=claim:fig1c-delta-surrogate-histogram\nb = 0\nfig, ax = plt.subplots(1, 2, figsize=(10, 3.2))\nfor a, axx in zip((A_LA, A_LB), ax):\n    c = COUNTS[b][a]\n    pn = nv.map_estimate(c)\n    k = np.arange(0, 20)\n    freq = np.bincount(c, minlength=20)[:20] / len(c)\n    print(f\"{LREAD[a]}: fraction of iterations with exactly 5: {np.mean(c == 5):.2f}; B(43, {pn:.4f}) pmf at 5: \"\n          f\"{stats.binom.pmf(5, 43, pn):.3f}; counts range {c.min()} to {c.max()}\")\n    print(\"   histogram 0..12:\", np.round(freq[:13], 2))\n    print(\"   binomial  0..12:\", np.round(stats.binom.pmf(k[:13], 43, pn), 2))\n    chi = stats.chisquare(np.bincount(c, minlength=44)[:44] + 0.0, stats.binom.pmf(np.arange(44), 43, pn) * len(c) + 1e-12)\n    axx.bar(k, freq, alpha=0.6, label=\"surrogate iterations\")\n    axx.plot(k, stats.binom.pmf(k, 43, pn), \"r-\", label=\"B(43, MAP)\")\n    axx.axvline(z_obs[(b, a)], color=\"k\", ls=\"--\", label=\"recorded\")\n    axx.set_title(f\"delta, {LREAD[a]}\")\n    axx.set_xlabel(\"Bonferroni-correlated experiments of 43\")\nax[0].legend(fontsize=7)\nplt.tight_layout()\nfor k in range(1, 5):\n    s = SEEDS[(SEEDS.band == \"delta\") & (SEEDS.seed == f\"+{1000 * k}\")]\nprint(\"fraction with exactly 5 under the other seeds (25 iterations each) is shown below\")\nfor k in range(1, 5):\n    cnt = surrogates(0, seed_of(CLAIMS[\"delta\"]) + 1000 * k + 1, EXTRA_SEED_ITER)\n    print(f\"seed +{1000 * k}:\", {LREAD[a]: round(float(np.mean(cnt[a] == 5)), 2) for a in (A_LA, A_LB)})\n\n# %% [markdown]\n# **Result: (written after the run)**\n\n# %%\nprint(f\"notebook run time {(time.time() - T0) / 60:.1f} min; peak memory of this process \"\n      f\"{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB\")\n\n# %% [markdown]\n# ## Summary\n#\n# (written after the run)\n"
}
```

```
File created successfully at: /tmp/claude-1001/lfp.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
s=open('lfp.py').read()
s=s.replace('''def band_job(band, e, seed):
    x, y = LFP[e]
    return nv.recorded_lfp_experiment(x[:, band:band + 1], y, seed)[0]


def recorded(offset=0):
    jobs = [(b, e, [seed_of(CLAIMS[nv.BANDS[b]]) + offset, e]) for b in range(7) for e in EXPS]
    res = nv.run_parallel(band_job, jobs)
    return {(b, e): r for (b, e, _), r in zip(jobs, res)}''','''def recorded(offset=0):
    keys = [(b, e) for b in range(7) for e in EXPS]
    jobs = [(LFP[e][0][:, b:b + 1], LFP[e][1], [seed_of(CLAIMS[nv.BANDS[b]]) + offset, e]) for b, e in keys]
    res = nv.run_parallel(nv.recorded_lfp_experiment, jobs)
    return {k: r[0] for k, r in zip(keys, res)}''')
s=s.replace('''def surr_job(band, e, seed):
    x, y = LFP[e]
    return nv.lfp_surrogate_experiment(x[:, band], y, seed)


def surrogates(band, seed, n_iter):
    draws = nv.surrogate_draws(len(EXPS), n_iter, [seed, 0])
    jobs = [(band, EXPS[k], [seed, i, j]) for i in range(n_iter) for j, k in enumerate(draws[i])]
    res = nv.run_parallel(surr_job, jobs)''','''def surrogates(band, seed, n_iter):
    draws = nv.surrogate_draws(len(EXPS), n_iter, [seed, 0])
    jobs = [(LFP[EXPS[k]][0][:, band], LFP[EXPS[k]][1], [seed, i, j]) for i in range(n_iter) for j, k in enumerate(draws[i])]
    res = nv.run_parallel(nv.lfp_surrogate_experiment, jobs)''')
s=s.replace('''SEEDS = []
for k in range(1, 5):
    rec_k = recorded(1000 * k)
    for b in range(7):
        cnt = surrogates(b, seed_of(CLAIMS[nv.BANDS[b]]) + 1000 * k + 1, EXTRA_SEED_ITER)''','''SEEDS, EXTRA = [], {}
for k in range(1, 5):
    rec_k = recorded(1000 * k)
    for b in range(7):
        cnt = EXTRA[(k, b)] = surrogates(b, seed_of(CLAIMS[nv.BANDS[b]]) + 1000 * k + 1, EXTRA_SEED_ITER)''')
s=s.replace('''for k in range(1, 5):
    s = SEEDS[(SEEDS.band == "delta") & (SEEDS.seed == f"+{1000 * k}")]
print("fraction with exactly 5 under the other seeds (25 iterations each) is shown below")
for k in range(1, 5):
    cnt = surrogates(0, seed_of(CLAIMS["delta"]) + 1000 * k + 1, EXTRA_SEED_ITER)
    print''','''print("fraction of iterations with exactly 5 under the other seeds (25 iterations each):")
for k in range(1, 5):
    cnt = EXTRA[(k, 0)]
    print''')
s=s.replace('''    chi = stats.chisquare(np.bincount(c, minlength=44)[:44] + 0.0, stats.binom.pmf(np.arange(44), 43, pn) * len(c) + 1e-12)
''','')
open('lfp.py','w').write(s)
EOF
grep -n "band_job\|surr_job\|chisquare" $TMPDIR/lfp.py; cd entries/aksenov-2026 && python3 - <<'EOF'
s=open('neurovasc.py').read()
s=s.replace('''    with ProcessPoolExecutor(workers) as pool:''','''    import multiprocessing
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("fork")) as pool:''')
open('neurovasc.py','w').write(s)
EOF
grep -n "get_context" neurovasc.py
```

```
452:    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("fork")) as pool:
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cd entries/aksenov-2026; sed 's/^N_ITER = 100$/N_ITER = 4/; s/^EXTRA_SEED_ITER = 25$/EXTRA_SEED_ITER = 1/; s/^data = nv.load_all()/import pickle; data = pickle.load(open("\/tmp\/claude-1001\/data.pkl","rb"))/' $TMPDIR/lfp.py | grep -v "^# %%" > $TMPDIR/lfp_dev.py; grep -n "^N_ITER\|^EXTRA" $TMPDIR/lfp_dev.py; time PYTHONPATH=. python $TMPDIR/lfp_dev.py 2>&1 | tail -80
```

```
42:N_ITER = 4
43:EXTRA_SEED_ITER = 1
1     L-b     10       6.00     1.22  0.1395  (0.0958, 0.1994)    0.068467         False  16, 5.95 +- 2.46, MAP 0.1384, p 0.000114  False     True    True
other four seeds:
        z_obs     surr_mean          MAP         binomial_p          
          min max       min  max     min     max        min       max
reading                                                              
L-a         9   9       3.0  8.0  0.0698  0.1860   0.002505  0.406959
L-b         8   9       3.0  9.0  0.0698  0.2093   0.002505  0.560081
bands with binomial p < 0.05/7: {'L-a': [], 'L-b': []}
  reading  z_obs  surr_mean  surr_sd     MAP              CI95  binomial_p  below_0.05/7                                paper   z_ok  mean_ok  MAP_ok
2     L-a      4       6.75     1.92  0.1570  (0.1103, 0.2189)    0.922328         False  8, 4.25 +- 1.75, MAP 0.11, p 0.0935  False    False   False
3     L-b      6       7.00     2.12  0.1628  (0.1152, 0.2254)    0.722064         False  8, 4.25 +- 1.75, MAP 0.11, p 0.0935  False    False   False
other four seeds:
        z_obs     surr_mean          MAP         binomial_p          
          min max       min  max     min     max        min       max
reading                                                              
L-a         4   5       3.0  7.0  0.0698  0.1628   0.352670  0.935477
L-b         4   7       3.0  7.0  0.0698  0.1628   0.076574  0.850677
  reading  z_obs  surr_mean  surr_sd     MAP              CI95  binomial_p  below_0.05/7                                 paper   z_ok  mean_ok  MAP_ok
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> neurovasc.py <<'EOF'


MUA_SIZES = np.arange(1, 64)    # synchronized sample sizes 1 to 63 of 90 (to 70%), for time


def mua_curves(unit_window: np.ndarray, seed, n_iter: int = 1000) -> dict:
    """Mean reference-unit to MUA correlation by synchronized sample size, rho 0.5, for all
    units positive and for 25% of the sample negative (Figure 4A and 4B); the generator for the
    second case is [seed, 1]."""
    pos = mua_model(unit_window, np.random.default_rng([seed, 0]), MUA_SIZES, n_iter=n_iter)
    mixed = mua_model(unit_window, np.random.default_rng([seed, 1]), MUA_SIZES, negative_share=0.25, n_iter=n_iter)
    return {"sizes": MUA_SIZES, "positive": pos, "mixed": mixed}


def threshold_fraction(sizes: np.ndarray, curve: np.ndarray, level: float = 0.6, q: int = 90) -> float:
    """Smallest synchronized fraction of the Q units whose mean correlation reaches `level` (NaN if none)."""
    hit = np.flatnonzero(curve >= level)
    return float(sizes[hit[0]] / q) if len(hit) else float("nan")
EOF
echo done
```

```
done
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/wb.py",
 "content": "# %% [markdown]\n# # Aksenov et al. (2026), single units tested in every window (reading W-b), dandiset 001689\n#\n# Paper: Aksenov et al., \"Assessing chance in neuro-vascular interactions\", NeuroImage 121676,\n# [doi:10.1016/j.neuroimage.2025.121676](https://doi.org/10.1016/j.neuroimage.2025.121676).\n# Dataset: [DANDI:001689 version 0.251225.2239](https://dandiarchive.org/dandiset/001689/0.251225.2239),\n# the version the paper cites and the only published one. Claims: `claims/aksenov-2026.yaml`.\n#\n# The claims file names two readings of which window defines a Bonferroni-correlated\n# experiment: W-a, the best-fit window only (the code, and the Methods' paragraph on limited\n# synchronization), and W-b, any window of the rolling matrix with its own surrogate p-value\n# (the Methods' definition of z_obs). This notebook runs W-b on the recorded experiments and\n# tests su-significant-neurons and fig2ab-example-correlations under both readings. It also\n# gives the W-b variants of su-bonferroni-experiments (recorded count only),\n# figs4-no-total-synchronization and fig5i-participating-clusters-predict-po2.\n#\n# Testing every window with 1000 surrogate pairs would take about 400 s per experiment. Each\n# window is first tested with 100 pairs, and the units whose p is below ten times their\n# Bonferroni level are tested again with 1000 (`neurovasc.all_window_pvalues`); the margin is\n# printed below. The W-b surrogate experiments (100 x 43, each as costly as a recorded one) were\n# estimated at over 12 hours on 4 CPUs and are not run.\n\n# %%\nimport os\nfor _k in (\"OMP_NUM_THREADS\", \"OPENBLAS_NUM_THREADS\", \"MKL_NUM_THREADS\"):\n    os.environ[_k] = \"1\"\nimport resource\nimport time\nimport zlib\n\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\n\nimport neurovasc as nv\n\nKEY = \"aksenov-2026\"\n\n\ndef seed_of(claim: str) -> int:\n    return zlib.crc32(f\"{KEY}/{claim}\".encode())\n\n\nA_LA, A_LB = nv.ALPHA_METHODS, nv.ALPHA_CODE\nLREAD = {A_LA: \"L-a\", A_LB: \"L-b\"}\nT0 = time.time()\ndata = nv.load_all()\nEXPS = sorted(data[\"su\"])\nSU = {e: nv.su_arrays(data[\"su\"][e]) for e in EXPS}\nprint(f\"loaded in {time.time() - T0:.0f} s\")\n\n# %% tags=sanity\nprint(\"experiments\", len(EXPS), \"; units\", sum(SU[e][0].shape[1] for e in EXPS), \"; samples\",\n      sorted({len(SU[e][1]) for e in EXPS}), \"; windows per experiment\", len(nv.window_starts(1200)),\n      \"; recorded minutes\", len(EXPS) * 1200 / nv.FS / 60)\n\n# %% [markdown]\n# The W-a test, as in `reproduce_aksenov_2026.ipynb` (same seeds, so the same numbers).\n\n# %%\nSEED_BONF = seed_of(\"su-bonferroni-experiments\")\nREC = dict(zip(EXPS, nv.run_parallel(nv.recorded_su_experiment, [(SU[e][0], SU[e][1], [SEED_BONF, e]) for e in EXPS])))\nfor a in (A_LA, A_LB):\n    print(LREAD[a], \"Bonferroni-correlated experiments:\", sum(REC[e][\"test\"][a][\"sig\"].any() for e in EXPS),\n          \"; significant neurons:\", sum(int(REC[e][\"test\"][a][\"sig\"].sum()) for e in EXPS))\n\n# %% [markdown]\n# The W-b test: every unit in every window. Experiment e uses [seed of su-significant-neurons, e].\n\n# %%\nSEED_SIG = seed_of(\"su-significant-neurons\")\nt = time.time()\nWB = dict(zip(EXPS, nv.run_parallel(nv.all_window_pvalues, [(SU[e][0], SU[e][1], [SEED_SIG, e]) for e in EXPS])))\nprint(f\"W-b test in {time.time() - t:.0f} s; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB (this process)\")\nredone = sum(len(WB[e][\"redone\"]) for e in EXPS)\nprint(f\"windows with a unit retested with 1000 pairs: {redone} of {43 * 960}\")\nratio = np.concatenate([(WB[e][\"screened\"] / WB[e][\"level\"])[WB[e][\"p\"] < WB[e][\"level\"]] for e in EXPS])\nprint(f\"significant (unit, window) pairs: {len(ratio)}; their screened p over the level: median {np.median(ratio):.2f}, max {ratio.max():.2f} (the retest threshold is 10)\")\n\n# %%\nrows = []\nfor e in EXPS:\n    sig = WB[e][\"p\"] < WB[e][\"level\"]\n    rows.append({\"exp\": e, \"M\": SU[e][0].shape[1], \"windows_with_sig\": int(sig.any(axis=1).sum()),\n                 \"units_sig_any_window\": int(sig.any(axis=0).sum()),\n                 \"WA_sig_L-a\": int(REC[e][\"test\"][A_LA][\"sig\"].sum()), \"WA_sig_L-b\": int(REC[e][\"test\"][A_LB][\"sig\"].sum())})\nwb_table = pd.DataFrame(rows).set_index(\"exp\")\nprint(wb_table.to_string())\nprint(\"W-b Bonferroni-correlated experiments:\", int((wb_table.windows_with_sig > 0).sum()), \"of 43\")\n\n# %% [markdown]\n# ## su-significant-neurons\n#\n# > 20 of the 638 neurons were significantly correlated with PO2 after correction for multiple\n# > comparisons, and these periods of correlation took about 10% of the recording time.\n\n# %% tags=claim:su-significant-neurons\ntotal_min = len(EXPS) * 1200 / nv.FS / 60\nunion_min = 0.0\nfor e in EXPS:\n    sig_w = np.flatnonzero((WB[e][\"p\"] < WB[e][\"level\"]).any(axis=1))\n    covered = np.zeros(1200, bool)\n    for s in sig_w:\n        covered[s:s + nv.WINDOW] = True\n    union_min += covered.sum() / nv.FS / 60\nn_windows = 43 * len(nv.window_starts(1200))\nfrac_b = sum((WB[e][\"p\"] < WB[e][\"level\"]).any(axis=1).sum() for e in EXPS) / n_windows\nrows = []\nn_wb = int(wb_table.units_sig_any_window.sum())\nrows.append({\"reading\": \"W-b, time (a): union of significant windows / 430 min\", \"neurons\": n_wb, \"time_fraction\": union_min / total_min})\nrows.append({\"reading\": \"W-b, time (b): significant windows / all windows\", \"neurons\": n_wb, \"time_fraction\": frac_b})\nfor a in (A_LA, A_LB):\n    n_exp = sum(REC[e][\"test\"][a][\"sig\"].any() for e in EXPS)\n    rows.append({\"reading\": f\"W-a {LREAD[a]}, time (c): 2 min per Bonferroni-correlated experiment / 430 min\",\n                 \"neurons\": sum(int(REC[e][\"test\"][a][\"sig\"].sum()) for e in EXPS), \"time_fraction\": n_exp * 2 / total_min})\nsn = pd.DataFrame(rows)\nsn[\"neurons_ok (20+-2)\"] = (sn.neurons - 20).abs() <= 2\nsn[\"time_ok (0.10+-0.01)\"] = (sn.time_fraction - 0.10).abs() <= 0.01\nprint(sn.to_string())\n\n# %% [markdown]\n# **Result: (written after the run)**\n#\n# ## fig2ab-example-correlations\n#\n# > Example recorded neurons reach correlations with PO2 of r = 0.53 (an irregular neuron) and\n# > r = 0.42 (a relatively regular neuron, rare in the data).\n\n# %% tags=claim:fig2ab-example-correlations\nfor a in (A_LA, A_LB):\n    rs = np.concatenate([REC[e][\"test\"][a][\"r\"][REC[e][\"test\"][a][\"sig\"]] for e in EXPS])\n    print(f\"W-a {LREAD[a]}: {len(rs)} significant neurons, r = {np.round(np.sort(rs), 3)}\")\n    print(f\"   within 0.53 +- 0.053: {int(np.sum(np.abs(rs - 0.53) <= 0.053))}; within 0.42 +- 0.042: {int(np.sum(np.abs(rs - 0.42) <= 0.042))}\")\nbest = []\nfor e in EXPS:\n    sig = WB[e][\"p\"] < WB[e][\"level\"]\n    for u in np.flatnonzero(sig.any(axis=0)):\n        r = WB[e][\"r\"][sig[:, u], u]\n        best.append(r[np.argmax(np.abs(r))])\nbest = np.array(best)\nprint(f\"W-b: {len(best)} neurons significant in some window; their strongest significant r ranges {best.min():.3f} to {best.max():.3f}\")\nprint(f\"   within 0.53 +- 0.053: {int(np.sum(np.abs(best - 0.53) <= 0.053))}; within 0.42 +- 0.042: {int(np.sum(np.abs(best - 0.42) <= 0.042))}\")\n\n# %% [markdown]\n# **Result: (written after the run)**\n#\n# ## su-bonferroni-experiments, W-b recorded count\n\n# %% tags=claim:su-bonferroni-experiments\nz_wb = int((wb_table.windows_with_sig > 0).sum())\nprint(f\"W-b: {z_wb} of 43 recorded experiments are Bonferroni-correlated (paper 15).\")\nfor pn in (0.124, 0.5, 0.9):\n    print(f\"   P(B(43, {pn}) >= {z_wb}) = {nv.binomial_p(z_wb, pn):.3g}\")\n\n# %% [markdown]\n# ## figs4 and fig5i on the W-b set (variants)\n\n# %% tags=claim:figs4-no-total-synchronization\nSEED_S4 = seed_of(\"figs4-no-total-synchronization\")\nsel = [e for e in EXPS if wb_table.loc[e, \"windows_with_sig\"] > 0]\nrows = []\nfor a in (A_LA, A_LB):\n    for K in (\"K-a\", \"K-b\"):\n        hi, lo = [], []\n        for e in sel:\n            rng = np.random.default_rng([SEED_S4, e, 0 if K == \"K-a\" else 1, 0 if a == A_LA else 1, 2])\n            R = REC[e][\"R\"][a]\n            x, y = SU[e]\n            hi.append(nv.sync_index(nv.window_data(x, y, int(np.argmax(R)))[0], rng, K)[\"SI\"])\n            lo.append(nv.sync_index(nv.window_data(x, y, int(np.argmin(R)))[0], rng, K)[\"SI\"])\n        t_stat, p = stats.ttest_rel(hi, lo)\n        rows.append({\"reading\": f\"W-b, {LREAD[a]}, {K}\", \"n\": len(sel), \"SI_bestfit_mean\": np.mean(hi),\n                     \"SI_weakfit_mean\": np.mean(lo), \"t\": t_stat, \"p\": p})\nprint(pd.DataFrame(rows).to_string())\n\n# %% tags=claim:fig5i-participating-clusters-predict-po2\nrows = []\nfor a in (A_LA, A_LB):\n    for thr, pname in ((0.15, \"P-a\"), (0.3, \"P-b\")):\n        zp, zn, n_empty = [], [], 0\n        for e in sel:\n            x, y = SU[e]\n            w = REC[e][\"test\"][a][\"window\"]\n            xw, yw = nv.window_data(x, y, w)\n            cf = nv.cluster_fits(xw, yw, REC[e][\"lag\"][w], a, thr)\n            if cf[\"part\"] is None or cf[\"non\"] is None:\n                n_empty += 1\n            zp.append(np.arctanh(cf[\"part\"] or 0.0))\n            zn.append(np.arctanh(cf[\"non\"] or 0.0))\n        zp, zn = np.array(zp), np.array(zn)\n        t_stat, p = stats.ttest_rel(zp, zn)\n        rows.append({\"reading\": f\"W-b, {LREAD[a]}, {pname}, (ii) empty R = 0\", \"n\": len(sel), \"empty\": n_empty,\n                     \"mean_Z_part\": zp.mean(), \"mean_Z_non\": zn.mean(), \"part_higher\": int((zp > zn).sum()), \"t\": t_stat, \"p\": p})\nprint(pd.DataFrame(rows).to_string())\n\n# %%\nprint(f\"notebook run time {(time.time() - T0) / 60:.1f} min; peak memory of this process \"\n      f\"{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB\")\n\n# %% [markdown]\n# ## Summary\n#\n# (written after the run)\n"
}
```

```
File created successfully at: /tmp/claude-1001/wb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/mua.py",
 "content": "# %% [markdown]\n# # Aksenov et al. (2026), the MUA model of Figure 4, dandiset 001689\n#\n# Paper: Aksenov et al., \"Assessing chance in neuro-vascular interactions\", NeuroImage 121676,\n# [doi:10.1016/j.neuroimage.2025.121676](https://doi.org/10.1016/j.neuroimage.2025.121676).\n# Dataset: [DANDI:001689 version 0.251225.2239](https://dandiarchive.org/dandiset/001689/0.251225.2239),\n# the version the paper cites and the only published one. Claims: `claims/aksenov-2026.yaml`.\n#\n# fig4-mua-model-synchrony-needed, built as the claim's criterion says (Methods, MUA analysis):\n# Q = 90 AAFT surrogates of units drawn from the experiment's window, MUA their sum weighted by\n# U[0, 1] draws, a sample of increasing size synchronized by Cholesky to pairwise rho = 0.5\n# (all positive; or 25% of the sample at -0.5 with the rest and +0.5 within itself), 1000\n# iterations per size, the mean correlation of the reference unit with MUA. Sizes 1 to 63 (to\n# 70% of 90) are run, for time; a threshold not reached by 70% is reported as such. In each\n# iteration the same 90 surrogates and weights serve every size (the Methods do not say).\n\n# %%\nimport os\nfor _k in (\"OMP_NUM_THREADS\", \"OPENBLAS_NUM_THREADS\", \"MKL_NUM_THREADS\"):\n    os.environ[_k] = \"1\"\nimport resource\nimport time\nimport zlib\n\nimport matplotlib.pyplot as plt\nimport numpy as np\nimport pandas as pd\n\nimport neurovasc as nv\n\nKEY = \"aksenov-2026\"\n\n\ndef seed_of(claim: str) -> int:\n    return zlib.crc32(f\"{KEY}/{claim}\".encode())\n\n\nA_LA, A_LB = nv.ALPHA_METHODS, nv.ALPHA_CODE\nLREAD = {A_LA: \"L-a\", A_LB: \"L-b\"}\nT0 = time.time()\ndata = nv.load_all()\nEXPS = sorted(data[\"su\"])\nSU = {e: nv.su_arrays(data[\"su\"][e]) for e in EXPS}\nSEED_BONF = seed_of(\"su-bonferroni-experiments\")\nREC = dict(zip(EXPS, nv.run_parallel(nv.recorded_su_experiment, [(SU[e][0], SU[e][1], [SEED_BONF, e]) for e in EXPS])))\nprint(f\"loaded and W-a test (as in reproduce_aksenov_2026.ipynb) in {time.time() - T0:.0f} s\")\n\n# %% tags=sanity\nfor a in (A_LA, A_LB):\n    sel = [e for e in EXPS if REC[e][\"test\"][a][\"sig\"].any()]\n    fig3a = [e for e in sel if REC[e][\"M\"] == 15 and (REC[e][\"test\"][a][\"r\"][REC[e][\"test\"][a][\"sig\"]] > 0).any()]\n    print(LREAD[a], \"Bonferroni-correlated:\", sel, \"; Figure 3A candidates (15 units, positive neuron):\", fig3a,\n          \"; their best-fit windows\", {e: REC[e][\"test\"][a][\"window\"] for e in fig3a})\n\n# %% [markdown]\n# ## fig4-mua-model-synchrony-needed\n#\n# > In a model MUA built from 90 surrogate units with random weights, a reference unit reaches a\n# > correlation of 0.6 with MUA only when at least 30% of neurons are partially synchronized\n# > (rho = 0.5); when 25% of the synchronized neurons are negatively correlated with the other\n# > 75%, at least 50% must be synchronized.\n#\n# Reading (a): the best-fit window of the Figure 3A experiment, under the claim's seed and four\n# more. Reading (b): the best-fit window of every Bonferroni-correlated experiment, the median\n# threshold, under the claim's seed.\n\n# %% tags=claim:fig4-mua-model-synchrony-needed\nSEED = seed_of(\"fig4-mua-model-synchrony-needed\")\njobs, keys = [], []\nfor a in (A_LA, A_LB):\n    sel = [e for e in EXPS if REC[e][\"test\"][a][\"sig\"].any()]\n    for e in sel:\n        w = REC[e][\"test\"][a][\"window\"]\n        if (e, w) in keys:\n            continue\n        keys.append((e, w))\n        jobs.append((nv.window_data(SU[e][0], SU[e][1], w)[0], [SEED, e, w]))\nfig3a = [k for k in keys if REC[k[0]][\"M\"] == 15 and any(\n    (REC[k[0]][\"test\"][a][\"r\"][REC[k[0]][\"test\"][a][\"sig\"]] > 0).any() and REC[k[0]][\"test\"][a][\"window\"] == k[1]\n    for a in (A_LA, A_LB))]\nfor k in fig3a:\n    for s in range(1, 5):\n        keys.append((k[0], k[1], s))\n        jobs.append((nv.window_data(SU[k[0]][0], SU[k[0]][1], k[1])[0], [SEED + 1000 * s, k[0], k[1]]))\nt = time.time()\nCURVES = dict(zip(keys, nv.run_parallel(nv.mua_curves, jobs)))\nprint(f\"{len(jobs)} model runs in {time.time() - t:.0f} s\")\nrows = []\nfor k, c in CURVES.items():\n    rows.append({\"exp\": k[0], \"window\": k[1], \"seed\": f\"+{1000 * k[2]}\" if len(k) == 3 else \"+0\",\n                 \"threshold_positive\": nv.threshold_fraction(c[\"sizes\"], c[\"positive\"]),\n                 \"threshold_mixed\": nv.threshold_fraction(c[\"sizes\"], c[\"mixed\"]),\n                 \"corr_at_70pct_positive\": round(float(c[\"positive\"][-1]), 3), \"corr_at_70pct_mixed\": round(float(c[\"mixed\"][-1]), 3)})\nth = pd.DataFrame(rows)\nprint(th.to_string())\nprint(\"reading (a), Figure 3A experiment:\")\nprint(th[th.exp.isin([k[0] for k in fig3a])].to_string())\nfor a in (A_LA, A_LB):\n    sel = [(e, REC[e][\"test\"][a][\"window\"]) for e in EXPS if REC[e][\"test\"][a][\"sig\"].any()]\n    sub = th[(th.seed == \"+0\") & th.apply(lambda r: (r.exp, r.window) in sel, axis=1)]\n    print(f\"reading (b), {LREAD[a]} set ({len(sub)} experiments): median threshold positive \"\n          f\"{sub.threshold_positive.median():.3f} (range {sub.threshold_positive.min():.3f} to {sub.threshold_positive.max():.3f}),\"\n          f\" mixed {sub.threshold_mixed.median():.3f} (range {sub.threshold_mixed.min():.3f} to {sub.threshold_mixed.max():.3f});\"\n          f\" not reached by 70%: {int(sub.threshold_mixed.isna().sum())}\")\nc = CURVES[fig3a[0]]\nplt.figure(figsize=(5, 3))\nplt.plot(c[\"sizes\"] / 90, c[\"positive\"], label=\"rho 0.5, all positive\")\nplt.plot(c[\"sizes\"] / 90, c[\"mixed\"], label=\"rho 0.5, 25% negative\")\nplt.axhline(0.6, color=\"k\", ls=\":\")\nplt.xlabel(\"synchronized fraction of 90 units\")\nplt.ylabel(\"mean corr(reference, MUA)\")\nplt.legend(fontsize=7)\nprint(\"plotted curve ranges:\", round(float(c[\"positive\"].min()), 3), \"to\", round(float(c[\"positive\"].max()), 3), \"and\",\n      round(float(c[\"mixed\"].min()), 3), \"to\", round(float(c[\"mixed\"].max()), 3))\n\n# %% [markdown]\n# **Result: (written after the run)**\n\n# %%\nprint(f\"notebook run time {(time.time() - T0) / 60:.1f} min; peak memory of this process \"\n      f\"{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/mua.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cd entries/aksenov-2026; for n in wb mua; do sed 's/^data = nv.load_all()/import pickle; data = pickle.load(open("\/tmp\/claude-1001\/data.pkl","rb"))/; s/^EXPS = sorted(data\["su"\])/EXPS = [4, 7, 13, 14]/' $TMPDIR/$n.py | grep -v "^# %%" > $TMPDIR/${n}_dev.py; done; sed -i 's/^MUA_SIZES = np.arange(1, 64)/MUA_SIZES = np.arange(1, 64)/' neurovasc.py; sed -i 's/nv.run_parallel(nv.mua_curves, jobs)/nv.run_parallel(nv.mua_curves, [j + (50,) for j in jobs])/' $TMPDIR/mua_dev.py; (time PYTHONPATH=. python $TMPDIR/mua_dev.py) 2>&1 | tail -30
```

```
TypeError: SeedSequence does not accept nested sequences.
"""

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/tmp/claude-1001/mua_dev.py", line 81, in <module>
    CURVES = dict(zip(keys, nv.run_parallel(nv.mua_curves, [j + (50,) for j in jobs])))
                            ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/aksenov-2026/neurovasc.py", line 453, in run_parallel
    return list(pool.map(func, *zip(*jobs), chunksize=max(1, len(jobs) // (workers * 8))))
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 621, in _chain_from_iterable_of_lists
    for element in iterable:
                   ^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 625, in result_iterator
    yield _result_or_cancel(fs.pop())
          ~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 318, in _result_or_cancel
    return fut.result(timeout)
           ~~~~~~~~~~^^^^^^^^^
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cd entries/aksenov-2026; python3 - <<'EOF'
s=open('neurovasc.py').read()
s=s.replace('''    pos = mua_model(unit_window, np.random.default_rng([seed, 0]), MUA_SIZES, n_iter=n_iter)
    mixed = mua_model(unit_window, np.random.default_rng([seed, 1]), MUA_SIZES, negative_share=0.25, n_iter=n_iter)''','''    base = list(seed) if isinstance(seed, (list, tuple)) else [seed]
    pos = mua_model(unit_window, np.random.default_rng(base + [0]), MUA_SIZES, n_iter=n_iter)
    mixed = mua_model(unit_window, np.random.default_rng(base + [1]), MUA_SIZES, negative_share=0.25, n_iter=n_iter)''')
s=s.replace('''second case is [seed, 1]."""''','''second case is [seed, 1] (seed a list is extended)."""''')
open('neurovasc.py','w').write(s)
EOF
(time PYTHONPATH=. python $TMPDIR/mua_dev.py) 2>&1 | tail -30
```

```
loaded and W-a test (as in reproduce_aksenov_2026.ipynb) in 1 s
L-a Bonferroni-correlated: [4, 7, 13] ; Figure 3A candidates (15 units, positive neuron): [7] ; their best-fit windows {7: 242}
L-b Bonferroni-correlated: [4, 7, 13] ; Figure 3A candidates (15 units, positive neuron): [7] ; their best-fit windows {7: 242}
8 model runs in 7 s
   exp  window   seed  threshold_positive  threshold_mixed  corr_at_70pct_positive  corr_at_70pct_mixed
0    4     602     +0            0.255556         0.377778                   0.701                0.678
1    7     242     +0            0.233333         0.377778                   0.702                0.680
2   13     359     +0            0.233333         0.377778                   0.706                0.683
3   13     366     +0            0.244444         0.444444                   0.702                0.673
4    7     242  +1000            0.244444         0.444444                   0.701                0.681
5    7     242  +2000            0.233333         0.444444                   0.705                0.668
6    7     242  +3000            0.222222         0.444444                   0.706                0.675
7    7     242  +4000            0.233333         0.411111                   0.705                0.670
reading (a), Figure 3A experiment:
   exp  window   seed  threshold_positive  threshold_mixed  corr_at_70pct_positive  corr_at_70pct_mixed
1    7     242     +0            0.233333         0.377778                   0.702                0.680
4    7     242  +1000            0.244444         0.444444                   0.701                0.681
5    7     242  +2000            0.233333         0.444444                   0.705                0.668
6    7     242  +3000            0.222222         0.444444                   0.706                0.675
7    7     242  +4000            0.233333         0.411111                   0.705                0.670
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cd entries/aksenov-2026; (time PYTHONPATH=. python $TMPDIR/wb_dev.py) 2>&1 | tail -40; date -u
```

```
W-b test in 108 s; peak memory 0.20 GB (this process)
windows with a unit retested with 1000 pairs: 2073 of 41280
significant (unit, window) pairs: 438; their screened p over the level: median 0.57, max 3.54 (the retest threshold is 10)
      M  windows_with_sig  units_sig_any_window  WA_sig_L-a  WA_sig_L-b
exp                                                                    
4     7               112                     4           1           1
7    15               146                     6           2           2
13   13                19                     4           2           1
14   15               118                    10           0           0
W-b Bonferroni-correlated experiments: 4 of 43
                                                                   reading  neurons  time_fraction  neurons_ok (20+-2)  time_ok (0.10+-0.01)
0                    W-b, time (a): union of significant windows / 430 min       24       0.522917               False                 False
1                         W-b, time (b): significant windows / all windows       24       0.009569               False                 False
2  W-a L-a, time (c): 2 min per Bonferroni-correlated experiment / 430 min        5       0.150000               False                 False
3  W-a L-b, time (c): 2 min per Bonferroni-correlated experiment / 430 min        4       0.150000               False                 False
W-a L-a: 5 significant neurons, r = [0.376 0.491 0.527 0.534 0.553]
   within 0.53 +- 0.053: 4; within 0.42 +- 0.042: 0
W-a L-b: 4 significant neurons, r = [0.376 0.527 0.534 0.534]
   within 0.53 +- 0.053: 3; within 0.42 +- 0.042: 0
W-b: 24 neurons significant in some window; their strongest significant r ranges -0.437 to 0.652
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && python3 - <<'EOF'
p='claims/aksenov-2026.yaml'
s=open(p).read()
link='''- id: lfp-band-order-link
  kind: link
  statement: The dandiset's seven LFP band series, which the files name only lfp_band_1 to
    lfp_band_7, can be linked to the paper's bands (delta, theta, alpha, beta, gamma 1, gamma 2,
    gamma 3) through the README of the paper's code repository.
  source: Data and code availability; PO2_LFP_Data/README in
    github.com/eddoubov/AssessingChanceinNeuroVascularInteractions at commit cb6269c
  data: with_labels
  criterion: Added by the author of attempt aksenov-2026-01. The README gives the band order of
    the repository's CSV columns (time, PO2, then delta, theta, alpha, beta, gamma1, gamma2 and
    gamma3). Records are matched by experiment number (rs_expN.csv and sub-exp-N) and by column
    order. The link holds (reproduced) when the PO2 and the seven band series of every one of
    the 43 LFP files equal the CSV's columns 2 to 9; partially reproduced when at least 30 files
    do; not reproduced otherwise.
'''
anchor='- id: lfp-delta-exceeds-chance\n'
assert anchor in s
s=s.replace(anchor, link+anchor)
import re
for cid in ['lfp-delta-exceeds-chance','lfp-theta-not-above-chance','lfp-alpha-not-above-chance','lfp-beta-not-above-chance','lfp-gamma1-not-above-chance','lfp-gamma2-not-above-chance','lfp-gamma3-not-above-chance','fig1b-surrogates-correlate-every-band']:
    i=s.index(f'- id: {cid}\n'); j=s.index('\n  quote:', i)
    s=s[:j]+'\n  data: with_labels\n  depends_on:\n  - lfp-band-order-link'+s[j:]
i=s.index('- id: fig1c-delta-surrogate-histogram\n'); j=s.index('  depends_on:\n  - lfp-delta-exceeds-chance\n', i)
s=s[:j]+'  data: with_labels\n  depends_on:\n  - lfp-band-order-link\n  - lfp-delta-exceeds-chance\n'+s[j+len('  depends_on:\n  - lfp-delta-exceeds-chance\n'):]
open(p,'w').write(s)
EOF
git diff --stat; sed -n 215,250p claims/aksenov-2026.yaml; grep -n -A4 "id: fig1c" claims/aksenov-2026.yaml; grep -n -B2 -A6 "id: fig1b" claims/aksenov-2026.yaml | head -20
```

```
claims/aksenov-2026.yaml | 40 ++++++++++++++++++++++++++++++++++++++++
 1 file changed, 40 insertions(+)
- id: lfp-band-order-link
  kind: link
  statement: The dandiset's seven LFP band series, which the files name only lfp_band_1 to
    lfp_band_7, can be linked to the paper's bands (delta, theta, alpha, beta, gamma 1, gamma 2,
    gamma 3) through the README of the paper's code repository.
  source: Data and code availability; PO2_LFP_Data/README in
    github.com/eddoubov/AssessingChanceinNeuroVascularInteractions at commit cb6269c
  data: with_labels
  criterion: Added by the author of attempt aksenov-2026-01. The README gives the band order of
    the repository's CSV columns (time, PO2, then delta, theta, alpha, beta, gamma1, gamma2 and
    gamma3). Records are matched by experiment number (rs_expN.csv and sub-exp-N) and by column
    order. The link holds (reproduced) when the PO2 and the seven band series of every one of
    the 43 LFP files equal the CSV's columns 2 to 9; partially reproduced when at least 30 files
    do; not reproduced otherwise.
- id: lfp-delta-exceeds-chance
  statement: For the delta band (0 to 4 Hz), 16 of 43 recorded experiments are
    Bonferroni-correlated with PO2 against 5.95 +/- 2.46 in surrogate experiments; the MAP
    estimate of p_null is 0.1384 and p = 1.14e-4, significant at the Bonferroni level. Delta
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cd entries/aksenov-2026; python $TMPDIR/nbb.py $TMPDIR/main.py reproduce_aksenov_2026.ipynb && python $TMPDIR/nbb.py $TMPDIR/lfp.py lfp_aksenov_2026.ipynb && python $TMPDIR/nbb.py $TMPDIR/wb.py wb_aksenov_2026.ipynb && python $TMPDIR/nbb.py $TMPDIR/mua.py mua_aksenov_2026.ipynb; printf "dandi\nh5py\nmatplotlib\nnumpy\npandas\nremfile\nscipy\n" > requirements.in
cat > entry.yaml <<'EOF'
schema_version: 1
name: aksenov-2026
type: reproduction
title: Chance in neuro-vascular interactions (Aksenov et al. 2026)
description: Tests the findings of Aksenov, Doubovikov, Serdyukova, Gascoigne, Miller, Drobyshevsky and
  Linsenmeier (2026) on dandiset 001689, which holds the processed 2 Hz tissue PO2, single-unit and LFP
  band series of 43 resting-state experiments in awake rabbits. It repeats the surrogate-calibrated
  rolling-window correlation test, the count of Bonferroni-correlated experiments against surrogate
  experiments, the synchronization and participating-cluster analyses, and the MUA model.
license: Apache-2.0
notebooks:
- path: reproduce_aksenov_2026.ipynb
  title: Data checks and single-unit claims at the best-fit window
  runtime_minutes: 30
- path: lfp_aksenov_2026.ipynb
  title: LFP band claims
  runtime_minutes: 12
- path: wb_aksenov_2026.ipynb
  title: Single units tested in every window
  runtime_minutes: 20
- path: mua_aksenov_2026.ipynb
  title: The MUA model of Figure 4
  runtime_minutes: 8
helpers:
- neurovasc.py
related:
- id: dandi:001689/0.251225.2239
  relation: uses_data
- id: doi:10.1016/j.neuroimage.2025.121676
  relation: reproduces
EOF
cd ../..; python tools/entry.py lock entries/aksenov-2026 2>&1 | tail -5; python tools/entry.py check entries/aksenov-2026 2>&1 | tail -20
```

```
wrote aksenov-2026/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/aksenov-2026 2>&1 | tail -30; date -u
```

```
Thu Dec 10 02:44:53 UTC 2026
Installed kernelspec registry-aksenov-2026 in executed/aksenov-2026/.venv/share/jupyter/kernels/registry-aksenov-2026
0 error(s)
pass  reproduce_aksenov_2026.ipynb  (2637 s)
pass  lfp_aksenov_2026.ipynb  (1264 s)
pass  wb_aksenov_2026.ipynb  (1104 s)
pass  mua_aksenov_2026.ipynb  (553 s)
Thu Dec 10 04:17:44 UTC 2026
```

**Agent calls Bash**

```bash
ls executed/aksenov-2026/; cat > $TMPDIR/dump.py <<'EOF'
import nbformat, sys
nb=nbformat.read(sys.argv[1],as_version=4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    print(f'==== cell {i} {tags}')
    for o in c.get('outputs',[]):
        if o.output_type=='stream': print(o.text[-6000:])
        elif o.output_type in('execute_result','display_data'):
            t=o.get('data',{}).get('text/plain'); 
            if t: print(t[:3000])
        elif o.output_type=='error': print('ERROR', o.ename, o.evalue)
EOF
python3 $TMPDIR/dump.py executed/aksenov-2026/reproduce_aksenov_2026.ipynb | head -250
```

```
lfp_aksenov_2026.ipynb
mua_aksenov_2026.ipynb
reproduce_aksenov_2026.ipynb
result.json
wb_aksenov_2026.ipynb
==== cell 1 []
loaded 43 single-unit and 43 LFP files in 66 s

==== cell 3 ['sanity']
single-unit files: 43 experiments; 638 units; units per experiment 7 to 25
samples per file: [1200] at [2.0, nan] Hz, starting at [0.0, nan] s -> 10.0 min
PO2 (a.u.) range over files: -0.678 to 0.867
unit series: largest |mean| 1.4072 ; SD from 0.278 to 1.193 (normalized and smoothed, as the Methods describe)
LFP files: 43 ; samples [1191] ; series [8] ; start [1.0] s
subject metadata over all files: {('F', 'P6M/P8M', 'Dutch Belted', 'http://purl.obolibrary.org/obo/NCBITaxon_9986')}
units of every series: {'a.u.'}
window: 240 samples at 2 Hz = 2.0 min; lags 0 to 5.0 s; windows per single-unit experiment 960

==== cell 5 ['finding-file-numbering']
LFP files whose PO2 is that of the single-unit file with the same number: 1 of 43
[... 235 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/aksenov-2026/reproduce_aksenov_2026.ipynb | grep -v "RuntimeWarning\|x = x / np.sqrt" | sed -n '/==== cell 20/,$p' | grep -v "^  L-. K-. exp" | grep -v "^$" | head -150
```

```
==== cell 20 ['claim:figs4-no-total-synchronization']
         reading   n  SI_bestfit_mean  SI_weakfit_mean         t         p  SI_bestfit_zero  SI_weakfit_zero
0  W-a, L-a, K-a  13         0.133412         0.091812  1.575776  0.141061                1                3
1  W-a, L-a, K-b  13         0.167967         0.128488  1.794369  0.097967                0                0
2  W-a, L-b, K-a  16         0.126329         0.101768  0.968968  0.347927                1                4
3  W-a, L-b, K-b  16         0.158040         0.139249  0.801113  0.435573                0                0
p under the four other seeds:
seed              +1000     +2000     +3000     +4000
reading                                              
W-a, L-a, K-a  0.140641  0.142215  0.140659  0.088859
W-a, L-a, K-b  0.099794  0.098099  0.100671  0.105635
W-a, L-b, K-a  0.350850  0.437920  0.435974  0.350252
W-a, L-b, K-b  0.427342  0.416560  0.430963  0.439532
==== cell 22 ['claim:fig3-bulk-activity-does-not-track-po2']
--- L-a: Figure 3A candidates [7], Figure 3G candidates []
      M           sig_neuron_r  sig_neuron_p_max  mean_SU_r  mean_SU_lag_s  mean_SU_p  mean_SU_significant
exp                                                                                                       
4     7                [0.534]          0.000478      0.178            4.5   0.592623                False
7    15         [0.527, 0.376]          0.003256      0.374            3.0   0.115035                False
8    12       [-0.298, -0.453]          0.002767     -0.422            2.5   0.018697                 True
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/aksenov-2026/lfp_aksenov_2026.ipynb | grep -v "RuntimeWarning\|x = x / np.sqrt" | grep -v "^$"
```

```
==== cell 1 []
loaded 43 LFP files in 63 s
==== cell 2 ['sanity']
files: 43 ; series per file: [8] ; samples: [1191] (the code uses the first 1190)
band descriptions: ['LFP band feature column 1 (arbitrary units).', 'LFP band feature column 2 (arbitrary units).', 'LFP band feature column 3 (arbitrary units).'] ...
band series SD (a.u.), median over experiments: [0.0901 0.0974 0.0289 0.0082 0.0047 0.0029 0.0024]
band series range: -2.053 to 3.502
PO2 range: -0.678 to 0.867
windows per experiment: 950
==== cell 4 ['claim:lfp-band-order-link']
['LFP band data, in order, consists of the delta, theta, alpha, beta, gamma1, gamma2, and gamma3 bands, respectively']
files equal to the repository's CSVs: 43 of 43; largest difference 4.44e-16
CSV time column starts at 1.0 s, step 0.5 s
==== cell 6 []
recorded analysis 9 s
        L-a  L-b  paper
delta     9   10     16
theta     4    6      8
alpha     4    4      7
beta      5    5      4
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/aksenov-2026/wb_aksenov_2026.ipynb | grep -v "RuntimeWarning\|x = x / np.sqrt" | grep -v "^$" | grep -v "^[0-9]* *[0-9]* *[0-9]* *[0-9]* *[0-9]* *[0-9]*$" ; python3 $TMPDIR/dump.py executed/aksenov-2026/mua_aksenov_2026.ipynb | grep -v "^$"; date -u
```

```
==== cell 1 []
loaded in 75 s
==== cell 2 ['sanity']
experiments 43 ; units 638 ; samples [1200] ; windows per experiment 960 ; recorded minutes 430.0
==== cell 4 []
L-a Bonferroni-correlated experiments: 13 ; significant neurons: 20
L-b Bonferroni-correlated experiments: 16 ; significant neurons: 21
==== cell 6 []
W-b test in 967 s; peak memory 0.27 GB (this process)
windows with a unit retested with 1000 pairs: 21705 of 41280
significant (unit, window) pairs: 4529; their screened p over the level: median 0.38, max 5.55 (the retest threshold is 10)
==== cell 7 []
      M  windows_with_sig  units_sig_any_window  WA_sig_L-a  WA_sig_L-b
exp                                                                    
W-b Bonferroni-correlated experiments: 42 of 43
==== cell 9 ['claim:su-significant-neurons']
                                                                   reading  neurons  time_fraction  neurons_ok (20+-2)  time_ok (0.10+-0.01)
0                    W-b, time (a): union of significant windows / 430 min      181       0.535950               False                 False
1                         W-b, time (b): significant windows / all windows      181       0.082873               False                 False
2  W-a L-a, time (c): 2 min per Bonferroni-correlated experiment / 430 min       20       0.060465                True                 False
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "stamp\|fresh" tools/entry.py | head -40
```

```
25:`run` builds a fresh virtual environment from the lock file and executes each
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
33:so, without executing anything; --fresh executes all the same.
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
616:    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
619:        stamp = json.loads((output_dir / STAMP).read_text())
621:        if stamp["hash"] != entry_hash(entry_dir) or time.time() - stamp["finished"] > REUSE_DAYS * 86400:
623:        if [n["path"] for n in entry["notebooks"]] != [r["notebook"] for r in stamp["results"]]:
625:        for r in stamp["results"]:
628:        return stamp
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
636:    if stamp:
637:        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
638:        for r in stamp["results"]:
641:              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
742:    parser.add_argument("--fresh", action="store_true",
791:    return run(entry_dir, output_dir, args.timeout, args.max_minutes, args.fresh)
```

**Agent calls Bash**

```bash
sed -n 20,40p tools/entry.py; grep -n "def entry_hash" -A25 tools/entry.py
```

```
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
- each notebook has a cell tagged `sanity` that prints what was loaded;
- no notebook or helper embeds a large literal array or an encoded image, or
  reads a figure from somewhere else.

`run` builds a fresh virtual environment from the lock file and executes each
notebook through a Jupyter kernel installed in that environment, in the entry
directory. The executed copies
go to --output-dir (default: executed/<name>/, which git ignores). A notebook
that takes longer than --max-minutes fails, even if it ran without error.
A run that passes leaves a stamp beside the executed copies (.clean-run.json):
a hash of everything the run read (`hash` prints it) and of each executed
copy. `run` asked again with nothing changed since reuses those copies and says
so, without executing anything; --fresh executes all the same.

`handover` builds what a verifier is given in its first round
(docs/protocol.md): the executed notebooks with the conclusions removed (every
markdown cell that begins "**Result:" and everything from the "## Summary"
heading on), the helper modules and the claims files, in
executed/<name>/handover/. Run the entry first.
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "def handover" -A40 tools/entry.py | head -60
```

```
705:def handover(entry_dir: Path, output_dir: Path) -> int:
706-    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
707-    target = output_dir / "handover"
708-    target.mkdir(parents=True, exist_ok=True)
709-    for notebook in entry["notebooks"]:
710-        executed = output_dir / notebook["path"]
711-        if not executed.is_file():
712-            print(f"error: no executed copy of {notebook['path']} in {output_dir}; run the entry first",
713-                  file=sys.stderr)
714-            return 1
715-        nb = strip_conclusions(nbformat.read(executed, as_version=4))
716-        nbformat.write(nb, target / notebook["path"])
717-    for helper in entry.get("helpers", []):
718-        shutil.copy(entry_dir / helper, target / helper)
719-    papers = {r["id"] for r in entry.get("related", []) if r["relation"] == "reproduces"}
720-    dandisets = {r["id"].split(":", 1)[1].split("/")[0]
721-                 for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))}
722-    # The paper's own claims file when it has one; before the cutover, the per-dataset file of this entry's dataset.
723-    found = [(path, yaml.safe_load(path.read_text()) or {}) for path in claims_paths()]
724-    found = [(path, c) for path, c in found if c.get("paper") in papers]
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
date -u
```

```
Thu Dec 10 04:19:16 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
def fill(fn, results, summary):
    s=open(fn).read()
    for r in results:
        assert '# **Result: (written after the run)**' in s, (fn, r[:30])
        s=s.replace('# **Result: (written after the run)**', '# '+r.replace('\n','\n# '), 1)
    assert '# **Result: (written after the run)**' not in s, fn
    if summary is not None:
        s=s.replace('# (written after the run)', '# '+summary.replace('\n','\n# '), 1)
    open(fn,'w').write(s)

FAIL="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."

main_results=[
"""**Result: partially reproduced.** Under the claim's seed, 13 (L-a) or 16 (L-b) of 43 recorded
experiments are Bonferroni-correlated at the best-fit window (paper 15). With the Methods'
surrogate rule S-a, the surrogate experiments give a mean of 5.13 (L-a) or 5.92 (L-b) per 43
and a MAP of 0.1193 or 0.1377 (paper about 5 and 0.124). No reading puts all three values
within tolerance: under L-a the recorded count, 13, is below 13.5; under L-b the surrogate mean
and the MAP are above theirs. The binomial p is below 0.05 under every reading (1.1e-3 for L-a
and 1.1e-4 for L-b, with S-a), so more experiments are correlated than chance gives. With the
code's rule S-b, which counts the 2182 of 4300 draws with fewer than 15 units as not
significant, the mean falls to 2.11 to 2.38 and the MAP to 0.049 to 0.055. Under the four other
seeds (10 iterations each) the recorded count is 12 to 14 (L-a) and 13 to 17 (L-b), and no seed
puts all three values within tolerance under one reading. Tested in every window (W-b,
`wb_aksenov_2026.ipynb`), 42 of 43 recorded experiments are Bonferroni-correlated.""",
"""**Result: reproduced.** Over the 13 (L-a) or 16 (L-b) Bonferroni-correlated experiments, the
mean SI at the best-fit window (0.126 to 0.168) is above that at the weakest-fit window (0.092
to 0.139), but the paired t-test gives p = 0.098 to 0.436 over the four readings, and 0.089 to
0.440 under the four other seeds, all above 0.05.""",
"""**Result: reproduced, for the mean single-unit activity only.** The dandiset holds no MUA,
so that part of the claim is not tested. Under L-a there is one Figure 3 candidate, experiment 7
(15 units, two positively correlated significant neurons), and no experiment with exactly one
negatively correlated significant neuron; the mean of its units is not significant (p = 0.115).
Under L-b the candidates are experiment 7 (p = 0.101) and experiments 1 and 12 (p = 0.442 and
0.276); in all three the significant neuron has p at most 0.0038. Under reading (b) the mean is
not significant in 8 of 13 (L-a) and 11 of 16 (L-b) Bonferroni-correlated experiments. The four
other seeds give the same counts and candidate p of 0.0855 to 0.508.""",
"""**Result: reproduced.** With the Methods' threshold (P-a, PI > 0.15) the participating
cluster's Fisher Z exceeds the non-participating cluster's in 11 of 13 experiments (L-a; mean Z
0.716 against 0.505, paired t = 2.83, p = 0.015) and in 12 of 16 (L-b; 0.654 against 0.464,
p = 0.048). No cluster was empty, so readings (i) and (ii) agree. The p does not reach the
paper's p < 0.0009. With the code's threshold (P-b, 0.3) the direction reverses: the
participating cluster is higher in 3 of 13 and 4 of 16 (p = 0.050 and 0.121).""",
"""**Result: reproduced, under readings (a) and (c).** Under L-b with P-a, in the Figure 3A
experiment (7) the participating cluster's R is 0.720, above the best neuron's |r| (0.527), the
mean activity's (0.374) and the non-participating cluster's R (0.501). In the two Figure 3G
candidates (1 and 12) it is 0.431 and 0.376, above their best neuron (0.201, 0.183) and their
mean activity (0.034, 0.256), but below the non-participating cluster (0.550, 0.496), so reading
(b) fails there. P-b gives the same for (a) and (c). Under L-a there is no Figure 3G candidate.
The SI at the three best-fit windows is 0.070, 0.000 and 0.173, so the legend's "high values of
synchronization index" is not seen here.""",
]
main_summary="""| Claim | Outcome |
|---|---|
| su-neuron-count | reproduced (638 units, 43 experiments) |
| su-bonferroni-experiments | partially reproduced (13 or 16 of 43; surrogate mean 5.13 or 5.92; MAP 0.119 or 0.138; p 1.1e-3 or 1.1e-4) |
| figs4-no-total-synchronization | reproduced (p 0.098 to 0.436) |
| fig3-bulk-activity-does-not-track-po2 | reproduced for mean single-unit activity; MUA not in the dandiset |
| fig5i-participating-clusters-predict-po2 | reproduced with PI > 0.15 (p 0.015, 0.048); reversed with the code's 0.3 |
| fig5-example-clusters-fit-better | reproduced under readings (a) and (c) |
| su-significant-neurons, fig2ab-example-correlations | see `wb_aksenov_2026.ipynb` |
| LFP claims | see `lfp_aksenov_2026.ipynb` |
| fig4-mua-model-synchrony-needed | see `mua_aksenov_2026.ipynb` |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

How the analysis differs from the paper's: the p-value null of a surrogate experiment is built
from the Cholesky-synchronized window that gave the correlation (the Methods), where the code
builds it from the window before synchronization; AAFT is a seeded numpy version of pyunicorn's;
the four extra seeds use 10 iterations of 43 in place of 100. Two readings of the Lasso penalty
are run throughout, as the claims file names them.

What was found about the dataset: the LFP files and the single-unit files are numbered
differently (`sub-exp-k` in `PO2_LFP_NWB` holds the PO2 of the k-th single-unit experiment in
text order; only experiment 1 agrees); `subject_id` names an experiment, not one of the 11
rabbits, and no field gives the animal; the band series carry no band names; session start times
are placeholders (2020-01-01, the minute equal to the experiment number). The checks that passed:
43 experiments, 638 units, 1200 samples at 2 Hz (LFP 1191 from 1 s), both copies of PO2 equal
after the 1 s offset, one unit (a.u.) throughout, all files equal to the paper's repository CSVs."""

fill('main.py', main_results, main_summary)

lfp_results=[
"""**Result: reproduced.** All 43 LFP files equal the repository's CSVs column for column
(largest difference 4.4e-16), so the README's band order applies to `lfp_band_1` to
`lfp_band_7`. The files themselves do not name the bands.""",
"""**Result: not reproduced.** 9 (L-a) or 10 (L-b) of 43 recorded experiments are
Bonferroni-correlated in the delta band, against 16 in the paper. The surrogate mean (5.5 and
5.4) and the MAP (0.128 and 0.126) are within the paper's tolerances. The binomial p is 0.091
(L-a) and 0.037 (L-b), not below 0.05/7; under the four other seeds it is 0.038 to 0.19. No band
has p below 0.05/7 under either penalty, so delta is not found above chance here.""",
"""**Result: reproduced.** The test does not find theta above chance: 4 (L-a) or 6 (L-b)
recorded experiments against a surrogate mean of 4.22 or 4.15 (MAP 0.098 and 0.097), p = 0.62
and 0.23 (0.16 to 0.67 under the other seeds). The recorded count is below the paper's 8.""",
"""**Result: reproduced.** Alpha is not above chance: 4 recorded experiments under both penalties
against a surrogate mean of 4.06 and 4.03 (MAP 0.094), p = 0.59 and 0.58 (0.52 to 0.89 under the
other seeds). The recorded count is below the paper's 7.""",
"""**Result: reproduced.** Beta is not above chance: 5 recorded experiments under both penalties
(paper 4) against a surrogate mean of 3.81 and 3.76 (MAP 0.089 and 0.087), p = 0.33 and 0.32
(0.40 to 0.74 under the other seeds).""",
"""**Result: reproduced.** Gamma 1 is not above chance: 3 (L-a) or 2 (L-b) recorded experiments
(paper 6) against a surrogate mean of 4.00 and 4.04 (MAP 0.093 and 0.094), p = 0.78 and 0.92
(0.80 to 0.95 under the other seeds).""",
"""**Result: reproduced.** Gamma 2 is not above chance: 4 recorded experiments under both
penalties (paper 4) against a surrogate mean of 3.22 and 3.17 (MAP 0.075 and 0.074), p = 0.40
and 0.39 (0.065 to 0.44 under the other seeds). All three of the paper's values are matched.""",
"""**Result: reproduced.** Gamma 3 is not above chance: 2 (L-a) or 1 (L-b) recorded experiments
(paper 7) against a surrogate mean of 4.39 and 4.37 (MAP 0.102), p = 0.94 and 0.99 (0.79 to 0.99
under the other seeds).""",
"""**Result: reproduced.** Every band has many Bonferroni-correlated surrogate experiments: under
L-a from 322 (gamma 2) to 550 (delta) of 4300, a mean of 3.22 to 5.5 per 43 against the paper's
3.25 to 5.95.""",
"""**Result: reproduced, seed sensitive.** 18 of the 100 delta surrogate iterations have exactly
5 Bonferroni-correlated experiments under both penalties (0.18, inside 0.22 +/- 0.041), and
B(43, MAP) gives 0.182 and 0.183 at 5; the histogram follows the binomial (0.20 and 0.18 at 4
and 5, against 0.16 and 0.18). Under the four other seeds, with 25 iterations each, the fraction
is 0.04 to 0.24.""",
]
lfp_summary="""| Claim | Outcome |
|---|---|
| lfp-band-order-link | reproduced (43 of 43 files equal the repository's CSVs) |
| lfp-delta-exceeds-chance | not reproduced (9 or 10 of 43, p 0.091 or 0.037, not below 0.05/7) |
| lfp-theta, alpha, beta, gamma1, gamma2, gamma3 not above chance | reproduced (p 0.23 to 0.99) |
| fig1b-surrogates-correlate-every-band | reproduced |
| fig1c-delta-surrogate-histogram | reproduced, seed sensitive (0.18) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The recorded counts differ from Table 1 for most bands (delta 9 against 16, gamma 3 2 against
7), while the surrogate means and MAPs match the table. The surrogate side of the method is
therefore reproduced and the recorded side is not; the paper's analysis read its LFP files from
a folder (`PyFormat_Band_Data_v2` in the code) that may not be the one deposited. The extra seeds
use 25 iterations of 43 in place of 100. The band names come from the code repository's README;
the files do not carry them."""
fill('lfp.py', lfp_results, lfp_summary)

wb_results=[
"""**Result: partially reproduced.** At the best-fit window (W-a) 20 (L-a) or 21 (L-b) neurons
are Bonferroni-significant, within 20 +/- 2, but their 2 min windows cover 6.0% or 7.4% of the
430 min (reading (c)), not about 10%. Tested in every window (W-b), 181 neurons are significant
in some window, and the significant windows cover 54% of the recording (reading (a)) or are 8.3%
of all windows (reading (b)). The neuron count holds under W-a; the time fraction holds under no
reading.""",
"""**Result: reproduced.** Among the 20 neurons significant at the best-fit window (W-a, L-a), 10
have r within 0.53 +/- 0.053 and 2 within 0.42 +/- 0.042 (L-b: 8 and 3 of 21). Under W-b, 34 and
42 of 181 neurons do. Whether a neuron is regular cannot be checked from the text.""",
]
wb_summary="""| Claim | Outcome |
|---|---|
| su-significant-neurons | partially reproduced (20 or 21 neurons under W-a; time fraction 6.0% to 7.4%, not 10%) |
| fig2ab-example-correlations | reproduced |
| su-bonferroni-experiments, W-b variant | 42 of 43 recorded experiments; surrogate experiments not run (too large) |
| figs4, W-b variant | p 0.073 to 0.919, no difference |
| fig5i, W-b variant | P-a p 0.00014 and 0.0023; reversed with P-b |

Under W-b nearly every experiment (42 of 43) and 181 neurons pass the Bonferroni level, far from
the paper's 15 and 20, which fits W-a, the best-fit window, as the paper's procedure. Each window
was screened with 100 surrogate pairs and retested with 1000 where a unit's p was below ten
times its level; the significant pairs had screened p at most 5.55 times the level."""
fill('wb.py', wb_results, wb_summary)

mua_results=[
"""**Result: not reproduced.** In the Figure 3A experiment (7, best-fit window from sample 242)
the reference unit's mean correlation with model MUA first reaches 0.6 at 21 of 90 synchronized
units (0.233) when all are positive, and at 40 of 90 (0.444) when 25% are negative, under all
five seeds. The paper's thresholds are 0.30 +/- 0.03 and 0.50 +/- 0.05. Over the
Bonferroni-correlated experiments (reading (b)) the median thresholds are also 0.233 and 0.444.
The first is below its tolerance by 0.037, the second by 0.006 (less than one unit of 90). The
model rests on details the paper leaves open: the correlation matrix of the mixed case and the
reuse of one surrogate set for every size.""",
]
fill('mua.py', mua_results, None)
EOF
cd $TMPDIR && cat >> mua.py <<'EOF'

# %% [markdown]
# ## Summary
#
# | Claim | Outcome |
# |---|---|
# | fig4-mua-model-synchrony-needed | not reproduced (thresholds 0.233 and 0.444, paper 0.30 and 0.50) |
#
# A failure to reproduce here may be a failure of this attempt, not of the paper: see the
# reasoning and the differences from the paper's method.
#
# The model follows the claim's reading of the Methods. Sizes stop at 63 of 90; both thresholds
# were reached well before.
EOF
grep -c "written after" main.py lfp.py wb.py mua.py
```

```
Exit code 1
main.py:0
lfp.py:0
wb.py:0
mua.py:0
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cd entries/aksenov-2026; for n in main:reproduce lfp:lfp wb:wb mua:mua; do s=${n%%:*}; t=${n##*:}_aksenov_2026.ipynb; python $TMPDIR/nbb.py $TMPDIR/$s.py $t; done; python3 - <<'EOF'
import nbformat
for n in ['reproduce','lfp','wb','mua']:
    a=nbformat.read(f'{n}_aksenov_2026.ipynb',4); b=nbformat.read(f'../../executed/aksenov-2026/{n}_aksenov_2026.ipynb',4)
    ca=[c.source for c in a.cells if c.cell_type=='code']; cb=[c.source for c in b.cells if c.cell_type=='code']
    print(n, ca==cb, len(a.cells), len(b.cells))
EOF
cd ../..; python tools/entry.py check entries/aksenov-2026 2>&1 | tail -5
```

```
reproduce True 30 30
lfp True 32 32
wb True 19 19
mua True 8 7
0 error(s)
```

**Agent calls Bash**

```bash
python tools/entry.py handover entries/aksenov-2026 2>&1 | tail -2; python3 -c "
import json;s=json.load(open('tools/api_schemas/attempt.schema.json'))
print(s.get('required')); p=s['properties']; print(list(p))
print(json.dumps(p['outcomes']['items'].get('properties',{}).keys().__repr__()))
f=p['findings']['items']; print(f.get('required'), list(f.get('properties',{})))
print(json.dumps(p['provenance'])[:1500])
print(json.dumps(p.get('inputs'))[:600])
"
```

```
Exit code 1
wrote executed/aksenov-2026/handover
Traceback (most recent call last):
  File "<string>", line 4, in <module>
    print(json.dumps(p['outcomes']['items'].get('properties',{}).keys().__repr__()))
                     ~^^^^^^^^^^^^
KeyError: 'outcomes'
['id', 'url', 'page', 'generated', 'caution', 'paper_key', 'paper_url', 'current', 'by_dataset', 'transcripts']
['id', 'url', 'page', 'generated', 'caution', 'paper_key', 'paper_url', 'current', 'by_dataset', 'transcripts']
```

**Agent calls Bash**

```bash
grep -n "def validate" -A12 tools/entry.py | head -20; ls schemas 2>/dev/null | head
```

```
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
156-    data = load(report, path)
157-    if data is None:
158-        return None
159-    for message in _schema_errors(path.read_text(), schema_name):
160-        report.error(path.relative_to(ROOT), message)
161-    return data if isinstance(data, dict) else None
162-
163-
164-def _plain(value):
165-    """YAML dates as strings, so JSON Schema's string formats apply."""
166-    if isinstance(value, dict):
167-        return {k: _plain(v) for k, v in value.items()}
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
print(s.get('required')); p=s['properties']; print(list(p))
d=s.get('\$defs',s.get('definitions',{})); print(list(d))
for k in ['outcome','finding','provenance','input']:
    for name,v in d.items():
        if k in name.lower(): print(name, v.get('required'), list(v.get('properties',{})))
" ; grep -n "seed_sensitive\|assumed" schemas/attempt.schema.json | head
```

```
['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes']
['schema_version', 'id', 'datasets', 'missing_datasets', 'paper', 'date', 'entry', 'deprecated', 'provenance', 'outcomes', 'verifications', 'findings', 'reconciliation', 'inputs', 'findings_review']
[]
309:          "assumed": {
310:            "description": "True when the outcome rests on an assumption about a method the paper leaves open: a choice the paper best supports, stated in a deviation that says what was assumed and why (docs/protocol.md, Author, step 1.6).",
313:          "seed_sensitive": {
373:                "assumed": {
378:                "assumed"
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
p=s['properties']
for k in ['provenance','outcomes','findings','inputs']:
    v=p[k]; it=v.get('items',v)
    print(k, it.get('required'), list(it.get('properties',{})))
    if k=='provenance':
        for kk,vv in it['properties'].items(): print('  ',kk, vv.get('required'), list(vv.get('properties',{})) if isinstance(vv,dict) else '')
print(p['findings']['items']['properties']['severity'])
print(p['findings']['items']['properties'].get('versions'))
"
```

```
provenance ['kind', 'accountable'] ['kind', 'accountable', 'agent', 'runner', 'author_notes']
   kind None []
   accountable ['name'] ['name', 'orcid', 'ror']
   agent ['harness', 'model', 'protocol'] ['harness', 'model', 'protocol']
   runner ['platform'] ['platform', 'url']
   author_notes None []
outcomes ['claim', 'outcome'] ['claim', 'outcome', 'blocked_by', 'notes', 'notebook', 'output', 'measured', 'deviations', 'assumed', 'seed_sensitive', 'proposed']
findings ['kind', 'statement'] ['kind', 'statement', 'found', 'about', 'severity', 'datasets', 'versions', 'fixed_in', 'notebook', 'output']
inputs ['what', 'source'] ['what', 'source']
{'description': 'For a finding about the data: how much it harms someone who uses the dataset (docs/protocol.md, the attempt record). `critical`: the data are wrong and nothing shows it, so an analysis gives a wrong result. `major`: a main analysis is blocked or changed, and the user would notice. `minor`: evident from the values or easy to work around, a wrong unit label included. `none`: no problem, a check that passed, which attempts before pilot-20 could record and later ones may not (a check that passed is not a finding). Required from protocol pilot-18.', 'enum': ['critical', 'major', 'minor', 'none']}
{'description': 'For a finding about the data: the versions of the dataset the finding was seen in, as the archive names them (0.240503.0152). Unset: the version the attempt read. Give it when the finding was seen in another version, such as the one the paper cites, and list the version the attempt read too if the finding is there as well. With several `datasets`, the versions are of the one dataset the finding names.', 'type': 'array', 'minItems': 1, 'uniqueItems': True, 'items': {'type': 'string', 'minLength': 1}}
```

**Agent calls Write**

```json
{
 "file_path": "entries/aksenov-2026/README.md",
 "content": "# Aksenov et al. (2026) from dandiset 001689\n\nTests the findings of [Aksenov et al. (2026)](https://doi.org/10.1016/j.neuroimage.2025.121676),\n\"Assessing chance in neuro-vascular interactions\", on\n[DANDI:001689](https://dandiarchive.org/dandiset/001689/0.251225.2239), which holds the processed\n2 Hz tissue PO2, single-unit and LFP band series of the paper's 43 resting-state experiments in\nawake rabbits.\n\n| Claim | Outcome |\n|---|---|\n| 638 single units in 43 experiments | Reproduced |\n| 15 of 43 experiments Bonferroni-correlated, against about 5 by chance (p_null 0.124) | Partially reproduced |\n| 20 significant neurons, about 10% of recording time | Partially reproduced |\n| Example neurons at r = 0.53 and 0.42 | Reproduced |\n| The LFP band series can be named through the paper's code repository (link) | Reproduced |\n| Delta band above chance (16 of 43) | Not reproduced |\n| Theta, alpha, beta, gamma 1, gamma 2 and gamma 3 not above chance (six claims) | Reproduced |\n| Surrogates give Bonferroni-significant correlations in every band | Reproduced |\n| About 22% of delta surrogate iterations have 5 correlated experiments | Reproduced (seed sensitive) |\n| SI does not differ between best and weakest fit (Figure S4) | Reproduced |\n| Mean single-unit activity does not track PO2 (Figure 3; MUA not in the dandiset) | Reproduced |\n| MUA model needs 30% (50% with negative neurons) synchronized (Figure 4) | Not reproduced |\n| Participating clusters predict PO2 better (Figure 5I) | Reproduced |\n| The two Figure 3 examples fit better on the participating cluster | Reproduced |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe LFP files and the single-unit files are numbered differently: `sub-exp-k` in `PO2_LFP_NWB`\nholds the recording of the k-th single-unit experiment in text order, so only experiment 1 is\nfiled under the same number in both folders. The band series carry no band names, and\n`subject_id` names an experiment, not one of the 11 rabbits. The attempt record, with the\nreasons and the differences from the paper's method, is\n[`attempts/aksenov-2026-01.yaml`](../../attempts/aksenov-2026-01.yaml).\n\nChecks made on the data (shown in the `sanity` cells): 43 experiments and 638 units; 1200 samples\nat 2 Hz in the single-unit files and 1191 from 1 s in the LFP files; one unit (a.u.) for every\nseries; the two copies of PO2 equal after the 1 s offset of their starting times; every file\nequal to the CSVs in the paper's code repository.\n\n- `reproduce_aksenov_2026.ipynb`: data checks and the single-unit claims at the best-fit window\n  (about 45 minutes, most of it the 4300 surrogate experiments).\n- `lfp_aksenov_2026.ipynb`: the LFP band claims and the link claim (about 20 minutes).\n- `wb_aksenov_2026.ipynb`: single units tested in every window (about 20 minutes).\n- `mua_aksenov_2026.ipynb`: the MUA model of Figure 4 (about 10 minutes).\n- `neurovasc.py`: loading, AAFT surrogates, the rolling correlation and Lasso, the surrogate\n  p-values, the synchronization and participation indices and the MUA model, each parameter with\n  its source. Other notebooks on this dandiset can import it.\n"
}
```

```
File created successfully at: entries/aksenov-2026/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/aksenov-2026 && python3 - <<'EOF'
import yaml
e=yaml.safe_load(open('entry.yaml'))
for n,m in zip(e['notebooks'],[45,22,20,10]): n['runtime_minutes']=m
yaml.safe_dump(e,open('entry.yaml','w'),sort_keys=False,width=100)
EOF
cat entry.yaml | head -30; date -u
```

```
schema_version: 1
name: aksenov-2026
type: reproduction
title: Chance in neuro-vascular interactions (Aksenov et al. 2026)
description: Tests the findings of Aksenov, Doubovikov, Serdyukova, Gascoigne, Miller, Drobyshevsky and
  Linsenmeier (2026) on dandiset 001689, which holds the processed 2 Hz tissue PO2, single-unit and LFP
  band series of 43 resting-state experiments in awake rabbits. It repeats the surrogate-calibrated rolling-window
  correlation test, the count of Bonferroni-correlated experiments against surrogate experiments, the
  synchronization and participating-cluster analyses, and the MUA model.
license: Apache-2.0
python: '3.13'
notebooks:
- path: reproduce_aksenov_2026.ipynb
  title: Data checks and single-unit claims at the best-fit window
  runtime_minutes: 45
- path: lfp_aksenov_2026.ipynb
  title: LFP band claims
  runtime_minutes: 22
- path: wb_aksenov_2026.ipynb
  title: Single units tested in every window
[... 11 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "attempts/aksenov-2026-01.yaml",
 "content": "schema_version: 3\nid: aksenov-2026-01\ndatasets:\n- archive: dandi\n  id: \"001689\"\n  version: 0.251225.2239\n  doi: 10.48324/dandi.001689/0.251225.2239\n  relation: primary\npaper: doi:10.1016/j.neuroimage.2025.121676\ndate: 2026-12-10\nentry: aksenov-2026\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/48453564366\ninputs:\n- what: Names of the seven LFP band series (the band order of the CSV columns) from PO2_LFP_Data/README,\n    and the CSVs themselves (PO2_LFP_Data/rs_expN.csv), used only to show that the dandiset's LFP files\n    are those CSVs column for column. Read for the link claim lfp-band-order-link.\n  source: https://github.com/eddoubov/AssessingChanceinNeuroVascularInteractions at commit\n    cb6269caf76e87c9f0467ba35426e028364d6bb4\noutcomes:\n- claim: su-neuron-count\n  outcome: reproduced\n  notebook: reproduce_aksenov_2026.ipynb\n  output: claim:su-neuron-count\n  measured:\n  - 638\n  - 43\n  notes: The dandiset holds 43 single-unit files with 638 units in total (7 to 25 per experiment,\n    median 14), each 1200 samples at 2 Hz (10 min).\n- claim: su-bonferroni-experiments\n  outcome: partially_reproduced\n  notebook: reproduce_aksenov_2026.ipynb\n  output: claim:su-bonferroni-experiments\n  measured:\n  - 13\n  - 5.13\n  - 0.1193\n  notes: Measured under W-a, L-a, S-a, the first reading the criterion lists that was run in full.\n    At the best-fit window 13 (L-a) or 16 (L-b) of 43 recorded experiments are Bonferroni-correlated.\n    With S-a the surrogate experiments give a mean of 5.13 (L-a) or 5.92 (L-b) per 43, MAP 0.1193 or\n    0.1377, binomial p 1.1e-3 or 1.1e-4. Under L-a the recorded count is out of tolerance (13 against\n    15 +/- 1.5); under L-b the mean and the MAP are (5.92 against 5 +/- 0.5, 0.1377 against 0.124 +/-\n    0.0124). With S-b (2182 of 4300 draws had fewer than 15 units and count as not significant) the\n    mean is 2.11 or 2.38 and the MAP 0.049 or 0.055. p is below 0.05 under every reading, so the\n    effect is present, and no reading has all three values in tolerance. Under the claim's seed plus\n    1000 to 4000 (10 iterations of 43 each) the recorded count is 12 to 14 (L-a) and 13 to 17 (L-b),\n    the S-a MAP 0.095 to 0.142, p 8.4e-7 to 2.9e-3, and no seed has all three values in tolerance\n    under one reading, so the outcome is the same under all five. Under W-b 42 of 43 recorded\n    experiments are Bonferroni-correlated (wb_aksenov_2026.ipynb); the W-b surrogate experiments were\n    not run (each costs as much as a recorded W-b experiment, about 90 s on one CPU, so 4300 of them\n    would take over 12 hours on 4 CPUs). The printed p = 6.53e-6 is P(B(43, 0.124) >= 17); from 15 and\n    0.124 it is 1.2e-4.\n  deviations:\n  - The null of each surrogate p-value is built from the window that gave the correlation, after\n    Cholesky synchronization, as the Methods describe (Surrogate testing for p-values, \"creating an\n    AAFT surrogate for neuron j, along with its corresponding PO2 time series, for time window i\");\n    the code's Coincidence_Distr_Cholesky builds it from the window before synchronization.\n  - AAFT is pyunicorn's algorithm rewritten in numpy so that it can be seeded; the claim's seed is\n    used for the recorded test and the seed plus 1 for the surrogate experiments.\n  - The four extra seeds use 10 iterations of 43 surrogate experiments in place of 100, for time.\n  - The W-b reading is run for the recorded experiments only.\n- claim: su-significant-neurons\n  outcome: partially_reproduced\n  notebook: wb_aksenov_2026.ipynb\n  output: claim:su-significant-neurons\n  measured:\n  - 20\n  - 0.0605\n  notes: Measured under W-a (L-a) with time reading (c). At the best-fit window 20 (L-a) or 21 (L-b)\n    neurons are Bonferroni-significant, within 20 +/- 2; their 2 min windows cover 6.0% or 7.4% of\n    the 430 min, not about 10%. Tested in every window (W-b) 181 neurons are significant in some\n    window; the significant windows cover 54% of the recording (reading a) or are 8.3% of all\n    windows (reading b). No reading has both values in tolerance; the neuron count holds under\n    W-a. The W-b test was run under the claim's seed only (about 16 minutes on 4 CPUs).\n  deviations:\n  - Under W-b each window was tested with 100 surrogate pairs and retested with 1000 where a unit's\n    p was below ten times its Bonferroni level; the significant pairs had screened p at most 5.55\n    times the level, so the shortcut is unlikely to have dropped any.\n- claim: fig2ab-example-correlations\n  outcome: reproduced\n  notebook: wb_aksenov_2026.ipynb\n  output: claim:fig2ab-example-correlations\n  measured:\n  - 0.527\n  - 0.454\n  notes: Of the 20 neurons significant at the best-fit window (W-a, L-a), 10 have r within 0.53 +/-\n    0.053 and 2 within 0.42 +/- 0.042 (L-b, 8 and 3 of 21); the closest are 0.527 and 0.454. Under\n    W-b, 34 and 42 of 181 neurons do. Which neuron is regular cannot be checked. The significant set\n    depends on the surrogate draws, and was not recomputed under the four other seeds; with 10\n    neurons in the first tolerance and 2 in the second, the outcome is unlikely to change.\n- claim: lfp-band-order-link\n  outcome: reproduced\n  notebook: lfp_aksenov_2026.ipynb\n  output: claim:lfp-band-order-link\n  notes: Matched by experiment number and column order. All 43 LFP files equal the repository's CSVs\n    column for column (largest difference 4.4e-16), so the README's band order (delta, theta, alpha,\n    beta, gamma1, gamma2, gamma3) applies to lfp_band_1 to lfp_band_7. The data themselves cannot\n    confirm the order, as the files carry no band names.\n- claim: lfp-delta-exceeds-chance\n  outcome: not_reproduced\n  notebook: lfp_aksenov_2026.ipynb\n  output: claim:lfp-delta-exceeds-chance\n  measured:\n  - 9\n  - 5.5\n  - 0.1279\n  notes: 9 (L-a) or 10 (L-b) of 43 recorded experiments are Bonferroni-correlated in the delta band\n    (paper 16). The surrogate mean (5.5 and 5.4) and MAP (0.128 and 0.126) are within tolerance.\n    The binomial p is 0.091 (L-a) and 0.037 (L-b), not below 0.05/7; under the four other seeds\n    (recorded test in full, 25 surrogate iterations each) the recorded count is 8 to 9 and p 0.038\n    to 0.19. No band has p below 0.05/7 under either penalty. The surrogate side matches Table 1\n    for every band and the recorded counts do not (see the findings).\n  deviations:\n  - The four extra seeds use 25 iterations of 43 surrogate experiments in place of 100, for time.\n- claim: lfp-theta-not-above-chance\n  outcome: reproduced\n  notebook: lfp_aksenov_2026.ipynb\n  output: claim:lfp-theta-not-above-chance\n  measured:\n  - 4\n  - 4.22\n  notes: The paper's test does not find theta above chance. 4 (L-a) or 6 (L-b) recorded experiments\n    (paper 8) against a surrogate mean of 4.22 or 4.15 (MAP 0.098, 0.097); p = 0.62 and 0.23, and\n    0.16 to 0.67 under the other seeds.\n- claim: lfp-alpha-not-above-chance\n  outcome: reproduced\n  notebook: lfp_aksenov_2026.ipynb\n  output: claim:lfp-alpha-not-above-chance\n  measured:\n  - 4\n  - 4.06\n  - 0.0944\n  notes: 4 recorded experiments under both penalties (paper 7) against a surrogate mean of 4.06 and\n    4.03 (MAP 0.094); p = 0.59 and 0.58, and 0.52 to 0.89 under the other seeds.\n- claim: lfp-beta-not-above-chance\n  outcome: reproduced\n  notebook: lfp_aksenov_2026.ipynb\n  output: claim:lfp-beta-not-above-chance\n  measured:\n  - 5\n  - 3.81\n  - 0.0886\n  notes: 5 recorded experiments under both penalties (paper 4) against a surrogate mean of 3.81 and\n    3.76 (MAP 0.089, 0.087); p = 0.33 and 0.32, and 0.40 to 0.74 under the other seeds.\n- claim: lfp-gamma1-not-above-chance\n  outcome: reproduced\n  notebook: lfp_aksenov_2026.ipynb\n  output: claim:lfp-gamma1-not-above-chance\n  measured:\n  - 3\n  - 4.0\n  - 0.093\n  notes: 3 (L-a) or 2 (L-b) recorded experiments (paper 6) against a surrogate mean of 4.00 and\n    4.04 (MAP 0.093, 0.094); p = 0.78 and 0.92, and 0.80 to 0.95 under the other seeds.\n- claim: lfp-gamma2-not-above-chance\n  outcome: reproduced\n  notebook: lfp_aksenov_2026.ipynb\n  output: claim:lfp-gamma2-not-above-chance\n  measured:\n  - 4\n  - 3.22\n  - 0.0749\n  notes: 4 recorded experiments under both penalties (paper 4) against a surrogate mean of 3.22 and\n    3.17 (MAP 0.075, 0.074); p = 0.40 and 0.39, and 0.065 to 0.44 under the other seeds. All three\n    of the paper's values are matched.\n- claim: lfp-gamma3-not-above-chance\n  outcome: reproduced\n  notebook: lfp_aksenov_2026.ipynb\n  output: claim:lfp-gamma3-not-above-chance\n  measured:\n  - 2\n  - 4.39\n  - 0.1021\n  notes: 2 (L-a) or 1 (L-b) recorded experiments (paper 7) against a surrogate mean of 4.39 and 4.37\n    (MAP 0.102); p = 0.94 and 0.99, and 0.79 to 0.99 under the other seeds.\n- claim: fig1b-surrogates-correlate-every-band\n  outcome: reproduced\n  notebook: lfp_aksenov_2026.ipynb\n  output: claim:fig1b-surrogates-correlate-every-band\n  notes: Under L-a every band has from 322 (gamma 2) to 550 (delta) Bonferroni-correlated surrogate\n    experiments of 4300, a mean of 3.22 to 5.5 per 43 against the paper's 3.25 to 5.95; L-b is the\n    same within 10 per band.\n- claim: fig1c-delta-surrogate-histogram\n  outcome: reproduced\n  seed_sensitive: true\n  notebook: lfp_aksenov_2026.ipynb\n  output: claim:fig1c-delta-surrogate-histogram\n  measured:\n  - 0.18\n  notes: 18 of the 100 delta surrogate iterations have exactly 5 Bonferroni-correlated experiments\n    under both penalties (inside 0.22 +/- 0.041), and B(43, MAP) gives 0.182 and 0.183 at 5. The\n    histogram follows the binomial (0.20 and 0.18 at 4 and 5, against 0.16 and 0.18). Under the\n    claim's seed plus 1000 to 4000, with 25 iterations each, the fraction is 0.08, 0.16, 0.24 and\n    0.08 (L-a), so the match depends on the draw.\n  deviations:\n  - The four extra seeds use 25 iterations in place of 100, for time, which widens their spread.\n- claim: figs4-no-total-synchronization\n  outcome: reproduced\n  notebook: reproduce_aksenov_2026.ipynb\n  output: claim:figs4-no-total-synchronization\n  notes: Over the 13 (L-a) or 16 (L-b) Bonferroni-correlated experiments, the mean SI at the best-fit\n    window (0.126 to 0.168) is above that at the weakest-fit window (0.092 to 0.139), and the paired\n    t-test gives p = 0.098 to 0.436 over the readings L-a/L-b and K-a/K-b; under the four other seeds\n    p is 0.089 to 0.440. On the W-b set (42 experiments) p is 0.073 to 0.919. The supplement's\n    statistics are not in the text.\n- claim: fig3-bulk-activity-does-not-track-po2\n  outcome: reproduced\n  notebook: reproduce_aksenov_2026.ipynb\n  output: claim:fig3-bulk-activity-does-not-track-po2\n  notes: Tested for the mean single-unit activity only; the dandiset holds no MUA. Under L-a the only\n    Figure 3 candidate is experiment 7 (15 units, positive significant neurons); no experiment has\n    exactly one negatively correlated significant neuron. Its mean activity has p = 0.115. Under L-b\n    the candidates are experiments 7, 1 and 12, with mean-activity p = 0.101, 0.442 and 0.276 while\n    their significant neuron has p at most 0.0038. Under reading (b) the mean is not significant in 8\n    of 13 (L-a) and 11 of 16 (L-b) experiments. The four other seeds give the same counts and\n    candidate p of 0.0855 to 0.508.\n  deviations:\n  - The MUA of Figure 3C and 3I is not in the dandiset, so that part of the claim is not tested.\n- claim: fig4-mua-model-synchrony-needed\n  outcome: not_reproduced\n  assumed: true\n  notebook: mua_aksenov_2026.ipynb\n  output: claim:fig4-mua-model-synchrony-needed\n  measured:\n  - 0.233\n  - 0.444\n  notes: In the Figure 3A experiment (7, best-fit window from sample 242) the reference unit's mean\n    correlation with model MUA first reaches 0.6 at 21 of 90 synchronized units (0.233) with all\n    units positive, and at 40 of 90 (0.444) with 25% negative, under all five seeds. Paper 0.30 +/-\n    0.03 and 0.50 +/- 0.05. Over the Bonferroni-correlated experiments (reading b) the median\n    thresholds are the same (0.233, 0.444; ranges 0.222 to 0.233 and 0.411 to 0.444). The first is\n    0.037 below its tolerance, the second 0.006 below (less than one unit of 90).\n  deviations:\n  - Assumed, as the Methods do not say, that within an iteration the same 90 surrogates and weights\n    serve every sample size; the Methods (\"We iterated this process 1000 times ... for increasing\n    sizes of the synchronized sample\") allow either this or new surrogates per size, which would\n    change the spread but not the mean correlation at each size.\n  - Sizes run from 1 to 63 of 90 (70%), for time; both thresholds are reached below that.\n  - The mixed case uses the claims file's reading of the correlation matrix (+0.5 within each part,\n    -0.5 between them, the reference unit in the positive part).\n- claim: fig5i-participating-clusters-predict-po2\n  outcome: reproduced\n  notebook: reproduce_aksenov_2026.ipynb\n  output: claim:fig5i-participating-clusters-predict-po2\n  notes: With PI > 0.15 (P-a) the participating cluster's Fisher Z exceeds the non-participating\n    cluster's in 11 of 13 experiments (L-a, mean Z 0.716 against 0.505, t = 2.83, p = 0.015) and 12\n    of 16 (L-b, 0.654 against 0.464, p = 0.048); no cluster was empty, so readings (i) and (ii)\n    agree. The paper's p < 0.0009 is not reached on the W-a set; on the W-b set (42 experiments) P-a\n    gives p = 0.00014 (L-a) and 0.0023 (L-b). With the code's threshold 0.3 (P-b) the direction\n    reverses (participating higher in 3 of 13 and 4 of 16; on the W-b set p = 0.0019 and 0.0088 in\n    the reverse direction). The analysis has no random draws.\n- claim: fig5-example-clusters-fit-better\n  outcome: reproduced\n  notebook: reproduce_aksenov_2026.ipynb\n  output: claim:fig5-example-clusters-fit-better\n  notes: Reproduced under readings (a) and (c), not (b). Under L-b with P-a, in experiment 7 (Figure\n    3A) the participating cluster's R is 0.720, above the best neuron's |r| 0.527, the mean\n    activity's 0.374 and the non-participating cluster's 0.501. In the Figure 3G candidates 1 and 12\n    it is 0.431 and 0.376, above the best neuron (0.201, 0.183) and the mean activity (0.034, 0.256)\n    but below the non-participating cluster (0.550, 0.496). P-b gives the same for (a) and (c).\n    Under L-a there is no Figure 3G candidate. The SI at the three best-fit windows is 0.070, 0.000\n    and 0.173, so the legend's \"high values of synchronization index\" is not seen.\nfindings:\n- kind: metadata_error\n  about: data\n  severity: critical\n  notebook: reproduce_aksenov_2026.ipynb\n  output: finding-file-numbering\n  statement: The LFP and single-unit files are numbered differently. The PO2 in PO2_LFP_NWB/sub-exp-k\n    is the PO2 of the k-th single-unit experiment in text order (1, 10, 11, ..., 19, 2, 20, ...), at a\n    shift of 2 samples (r 0.99984 to 1.0), so only experiment 1 is filed under the same subject and\n    number in both folders; the same-number pairs correlate at a median of 0.012. A user who joins\n    an experiment's bands and units by subject_id pairs different recordings. The paper's code\n    repository has the same numbering. None of the claims tested pairs bands with units, so no\n    outcome depends on it.\n- kind: metadata_insufficient\n  about: data\n  severity: major\n  notebook: reproduce_aksenov_2026.ipynb\n  output: finding-band-names\n  statement: The seven LFP band series are named lfp_band_1 to lfp_band_7 and described as \"LFP band\n    feature column k\", without their frequency band. The names come only from the README of the\n    paper's code repository.\n- kind: metadata_error\n  about: data\n  severity: major\n  notebook: reproduce_aksenov_2026.ipynb\n  output: finding-subjects\n  statement: Each experiment is filed as its own subject (subject_id exp-1 to exp-43; the archive\n    counts 43 subjects), while the paper reports 11 rabbits. No field gives the animal of an\n    experiment, so experiments cannot be grouped by animal.\n- kind: metadata_error\n  about: data\n  severity: minor\n  notebook: reproduce_aksenov_2026.ipynb\n  output: finding-subjects\n  statement: session_start_time is a placeholder, 2020-01-01 at a minute equal to the experiment\n    number, so the files carry no recording date or order.\n- kind: data_missing\n  about: data\n  severity: major\n  notebook: reproduce_aksenov_2026.ipynb\n  output: sanity\n  statement: The dandiset holds only the processed 2 Hz series (PO2, smoothed unit rates, band\n    envelopes). The spike times, raw PO2 and LFP, and the multi-unit activity of Figure 3 are not in\n    it, so the preprocessing cannot be checked and the MUA part of Figure 3 cannot be tested. The\n    band envelopes are not z-scored as the Methods say (median SD 0.0024 to 0.097 a.u.).\n- kind: other\n  about: data\n  severity: major\n  notebook: lfp_aksenov_2026.ipynb\n  output: claim:lfp-delta-exceeds-chance\n  statement: The paper's LFP test, applied to the deposited band series, gives recorded counts far\n    from Table 1 for most bands (delta 9 or 10 against 16, gamma 3 2 or 1 against 7, gamma 1 3 or 2\n    against 6), while the surrogate means and MAPs, computed from the same files, match the table.\n    The code reads its LFP files from a folder named PyFormat_Band_Data_v2, which may not be the one\n    deposited; the data could not settle whether the deposited series are those analysed.\n- kind: code_mismatch\n  about: paper\n  statement: The code departs from the Methods in four places. The Lasso penalty (Methods lambda 0.1 on\n    (1/N)||y - Xb||^2, code sklearn alpha 0.1 on (1/2N)||y - Xb||^2); the participation threshold\n    (Methods and Results 0.15, output notebook 0.3, which reverses the Figure 5I comparison here);\n    the SI threshold (Methods 0.05/M with 1000 surrogates, code 0.05/M^2 with 100); and the\n    surrogate experiments (Methods use all units of an experiment with 15 or fewer, the code skips\n    it, which halves the surrogate mean here).\n- kind: paper_inconsistency\n  about: paper\n  statement: The single-unit p = 6.53e-6 equals P(B(43, 0.124) >= 17), not >= 15 (1.2e-4). Table 1\n    gives theta the same surrogate mean as alpha (4.25 +/- 1.75) with a MAP of 0.110, which is not\n    4.25/43 (0.0988, alpha's MAP).\n- kind: methods_unavailable\n  about: paper\n  statement: Questions for the authors. (1) Is a Bonferroni-correlated single-unit experiment one with a\n    significant unit at the Lasso best-fit window (the code) or in any window (the Methods' z_obs)?\n    Here the first gives 13 to 16 of 43, the second 42. (2) How is \"about 10% of the total recording\n    time\" measured? The best-fit windows give 6.0% to 7.4%. (3) In the MUA model, are new surrogates\n    drawn for each sample size, and what correlation matrix is used when 25% of the sample is\n    negative? This attempt reused one surrogate set and used +0.5 within and -0.5 between the parts.\n    (4) Were the LFP series analysed for Table 1 those deposited?\n"
}
```

```
File created successfully at: attempts/aksenov-2026-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  && python tools/entry.py check entries/aksenov-2026 2>&1 | tail -15; date -u
```

```
0 error(s)
Thu Dec 10 04:22:33 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/env/bin/activate; cd $TMPDIR && python3 - <<'EOF'
s=open('wb.py').read()
old="# Under W-b nearly every experiment"
assert old in s
s=s.replace(old,"# A failure to reproduce here may be a failure of this attempt, not of the paper: see the\n# reasoning and the differences from the paper's method.\n#\n"+old,1)
open('wb.py','w').write(s)
EOF
cd entries/aksenov-2026 && python $TMPDIR/nbb.py $TMPDIR/wb.py wb_aksenov_2026.ipynb && cd ../.. && date -u && python tools/entry.py all entries/aksenov-2026 2>&1 | tail -8; date -u
```

```
Thu Dec 10 04:22:44 UTC 2026
Installed kernelspec registry-aksenov-2026 in executed/aksenov-2026/.venv/share/jupyter/kernels/registry-aksenov-2026
0 error(s)
pass  reproduce_aksenov_2026.ipynb  (2674 s)
pass  lfp_aksenov_2026.ipynb  (1295 s)
pass  wb_aksenov_2026.ipynb  (1084 s)
pass  mua_aksenov_2026.ipynb  (545 s)
Thu Dec 10 05:56:17 UTC 2026
```

**Agent calls Bash**

```bash
for n in reproduce lfp wb mua; do python3 $TMPDIR/dump.py executed/aksenov-2026/${n}_aksenov_2026.ipynb | grep -v "RuntimeWarning\|x = x / np.sqrt\| in [0-9]* s\|run time\|peak memory\|done at" > $TMPDIR/new_$n.txt; done; python3 $TMPDIR/dump.py executed/aksenov-2026/handover/reproduce_aksenov_2026.ipynb >/dev/null 2>&1; python tools/entry.py handover entries/aksenov-2026 | tail -1; grep -c "Result:" executed/aksenov-2026/reproduce_aksenov_2026.ipynb executed/aksenov-2026/handover/*.ipynb; grep -A3 "W-a, L-a, S-a" $TMPDIR/new_reproduce.txt | head -3; grep -A2 "L-a      9" $TMPDIR/new_lfp.txt | head -2; grep "reading (a), Fig" -A2 $TMPDIR/new_mua.txt; grep "W-a L-a, time" $TMPDIR/new_wb.txt; date -u
```

```
wrote executed/aksenov-2026/handover
executed/aksenov-2026/reproduce_aksenov_2026.ipynb:6
executed/aksenov-2026/handover/lfp_aksenov_2026.ipynb:0
executed/aksenov-2026/handover/mua_aksenov_2026.ipynb:0
executed/aksenov-2026/handover/reproduce_aksenov_2026.ipynb:0
executed/aksenov-2026/handover/wb_aksenov_2026.ipynb:0
0  W-a, L-a, S-a     13            5.13      2.238995      0.1193    (0.11, 0.1293)  1.114776e-03               False              True                    True
1  W-a, L-a, S-b     13            2.11      1.295338      0.0491   (0.043, 0.0559)  8.679770e-08               False             False                   False
2  W-a, L-b, S-a     16            5.92      2.152580      0.1377  (0.1277, 0.1483)  1.074602e-04                True             False                   False
0     L-a      9        5.5     2.20  0.1279  (0.1183, 0.1382)    0.090959         False  16, 5.95 +- 2.46, MAP 0.1384, p 0.000114  False     True    True
1     L-b     10        5.4     2.13  0.1256   (0.116, 0.1358)    0.037411         False  16, 5.95 +- 2.46, MAP 0.1384, p 0.000114  False     True    True
reading (a), Figure 3A experiment:
    exp  window   seed  threshold_positive  threshold_mixed  corr_at_70pct_positive  corr_at_70pct_mixed
1     7     242     +0            0.233333         0.444444                   0.705                0.675
2  W-a L-a, time (c): 2 min per Bonferroni-correlated experiment / 430 min       20       0.060465                True                 False
Thu Dec 10 05:56:43 UTC 2026
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/aksenov-2026 2>&1 | tail -2; git status --short; date -u
```

```
0 error(s)
 M claims/aksenov-2026.yaml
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
?? attempts/aksenov-2026-01.yaml
?? entries/aksenov-2026/
?? scripts
Thu Dec 10 05:56:53 UTC 2026
```

**Agent**

All four notebooks ran with `python tools/entry.py all` (checks pass, 0 errors), and the handover is built in `executed/aksenov-2026/handover/`. I did not commit or push. Of the 20 claims, 15 were reproduced, 3 partially reproduced and 2 not reproduced; none was blocked.

## 1. Outcomes

L-a and L-b below are the claims file's two readings of the Lasso penalty (the Methods' value and the code's value).

| Claim | Outcome | Key numbers (paper) |
|---|---|---|
| su-neuron-count | reproduced | 638 units, 43 experiments (638, 43) |
| su-bonferroni-experiments | partially reproduced | 13 (L-a) or 16 (L-b) of 43 experiments (15); surrogate mean 5.13 or 5.92 (about 5); p_null estimate 0.119 or 0.138 (0.124); binomial p 1e-3 or 1e-4 |
| su-significant-neurons | partially reproduced | 20 or 21 neurons (20); share of recording time 6.0 to 7.4% (10%) |
| fig2ab-example-correlations | reproduced | correlations of 0.527 and 0.454 found among the significant neurons |
| lfp-band-order-link (link claim I added) | reproduced | all 43 LFP files equal the code repository's CSVs |
| lfp-delta-exceeds-chance | not reproduced | 9 or 10 of 43 (16); p 0.091 or 0.037, not below 0.05/7 |
| theta, alpha, beta, gamma 1, gamma 2, gamma 3 not above chance (6 claims) | reproduced | p 0.23 to 0.99 |
| fig1b-surrogates-correlate-every-band | reproduced | 3.2 to 5.5 per 43 in every band |
| fig1c-delta-surrogate-histogram | reproduced, seed sensitive | 0.18 (0.22 ± 0.041) |
| figs4-no-total-synchronization | reproduced | p 0.098 to 0.436 |
| fig3-bulk-activity-does-not-track-po2 | reproduced | mean single-unit activity only; the dandiset has no MUA |
| fig4-mua-model-synchrony-needed | not reproduced (rests on an assumption) | thresholds 0.233 and 0.444 (0.30 and 0.50) |
| fig5i-participating-clusters-predict-po2 | reproduced | p 0.015 and 0.048 with the Methods' threshold 0.15 (paper p < 0.0009); the code's 0.3 reverses the direction |
| fig5-example-clusters-fit-better | reproduced under readings (a) and (c), not (b) | |

## 2. Dataset, assumptions, questions

- **Pinned version:** 0.251225.2239. It is the version the paper cites and the only published one.
- **What the files hold:** processed 2 Hz series only. These are identical to the CSVs in the paper's code repository.
- **Findings about the data:**
  - Critical: the LFP and single-unit files are numbered differently. LFP `sub-exp-k` holds the recording of the k-th single-unit experiment in text order (1, 10, 11, …), so only experiment 1 matches in both folders.
  - Major: the band series carry no band names.
  - Major: `subject_id` is an experiment (43 subjects); the paper reports 11 rabbits, and nothing maps experiments to animals.
  - Major: spike times, raw signals and MUA are not in the dandiset.
  - Major: the recorded LFP counts are far from Table 1, while the surrogate side matches the table.
  - Minor: session start times are placeholders.
- **Findings about the paper:**
  - The code differs from the Methods in four places: the Lasso penalty, the participation threshold (0.15 vs 0.3), the synchronization-index threshold, and the rule for surrogate experiments with 15 or fewer units.
  - The printed p of 6.53e-6 equals P(≥17), not P(≥15).
  - Table 1's theta row duplicates alpha's surrogate mean.
- **Assumption:** in the MUA model, one surrogate set serves every sample size within an iteration (fig4 is marked `assumed`).
- **Questions for the paper's authors** (recorded as a `methods_unavailable` finding):
  - Does a correlated experiment need a significant unit at the best-fit window, or in any window? The two give 13 to 16 and 42 of 43 here.
  - How was the 10% of recording time measured?
  - Which correlation matrix and surrogates does the mixed MUA model use?
  - Were the deposited LFP series the ones analysed for Table 1?
- **Questions to a reader:** none.

## 3. Protocol gaps

1. The rule for testing several seeds was too costly here: five full surrogate runs would take over an hour per notebook. I ran the four extra seeds with 10 (single units) or 25 (LFP) iterations instead of 100 and recorded this as a deviation. fig2ab and the every-window test ran under one seed only.
2. Any edit to an entry, including markdown or the README, invalidates the stamp and forces a full re-run (about 93 min here). The protocol wants conclusions written from the executed numbers, which costs a second full run. I did it, and the numbers came out identical.
3. A claims-file reading can be too costly to run in full. The every-window reading needs 4300 surrogate experiments, estimated at over 12 hours. There is no rule for recording a reading that was only half run. I ran the recorded side and gave the estimate in the notes.
4. Neither "with_labels" nor "kind: link" says who sets `data:` on existing claims. I added the link claim and set `data: with_labels` and `depends_on` on the 9 LFP claims, without touching any statement, expected value or criterion.
5. A data finding that affects no claim (the file numbering) has no stated way to be rated. I rated it critical by the "filed under the wrong subject" example, and the statement says no outcome depends on it.

## 4. Runtime and failures

- **Full runs:** the first full run took 93 min (main 44, LFP 21, every-window 18, MUA 9). The second, after the conclusions were written, gave identical numbers.
- **Memory:** under 1 GB.
- **Failures:** nothing failed.
- **Files I did not make:** `git status` shows untracked dotfiles (`.bashrc`, `.gitconfig`, `.mcp.json`, and others) and a `scripts/` folder. I left them alone.

## End of run

86 turns, 221 minutes, $11.95 at API prices, result: success.
