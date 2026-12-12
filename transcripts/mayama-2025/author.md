# mayama-2025 · author · run 49003918749

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper
```

```
<persisted-output>
Output too large (71.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/10805ca9-1137-4a19-9e15-d2c24ebd0bcf/tool-results/bmas2zppq.txt

Preview (first 2KB):
Sat Dec 12 17:36:53 UTC 2026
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/10805ca9-1137-4a19-9e15-d2c24ebd0bcf/tool-results/bmas2zppq.txt"
}
```

```
1	Sat Dec 12 17:36:53 UTC 2026
2	# Protocol for an attempt
3	
4	Version: `pilot-20`. Record this version in the attempt's provenance.
5	
6	This is what agents, or people, do to attempt a target and deposit the
7	result. A target is a dataset in a public archive and a paper it names. How
8	each archive's datasets are named, versioned and read is in
9	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
10	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
11	
12	An attempt has three roles, each a separate run with a separate context:
13	
14	- The **reader** reads the paper and writes the claims file: every finding,
15	  and how each is to be tested, taken from the paper. A second reader checks
16	  it against the paper. Readers never see the dataset's data.
17	- The **author** tests the claims on the dataset. It reads the paper to
18	  understand the claims, but the claims file binds it: it cannot change a
19	  claim's statement, expected values or criterion. A method detail the file
20	  lacks it takes from the paper, citing the passage, and it asks a reader
[... 1027 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper; cat claims/mayama-2025.yaml; cat papers/datasets/mayama-2025.yaml; ls questions | grep mayama; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in
```

```
<persisted-output>
Output too large (49.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/10805ca9-1137-4a19-9e15-d2c24ebd0bcf/tool-results/bck3u77aa.txt

Preview (first 2KB):
10.48550-arxiv.2510.04084.pdf
10.48550-arxiv.2510.04084.txt
# Claims for Mayama, Akita, Shimizu, Takano & Takahashi, "Bridging integrated information theory
# and the free-energy principle in living neuronal networks", arXiv preprint,
# doi:10.48550/arxiv.2510.04084, on dandiset 001611.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-12,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The arXiv preprint, from its PDF as extracted text (paper/10.48550-arxiv.2510.04084.txt).
# The file header says "arXiv v1", but the page stamp of the text reads "arXiv:2510.04084v2
# [q-bio.NC] 29 Jul 2026", so the text is version 2. It holds the main text, the Methods (sections
# 5.1 to 5.12), the Data and Code availability statements and the Supporting Information (Table S1,
# Figures S1 to S4 with their legends, and the Supplementary Note on the Ising neural Bayesian
# model). No figure page was opened; no number below is read from a figure.
#
# Code read. (1) The paper's analysis code, github.com/yunipoke/Bridging_integrated_information_
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/10805ca9-1137-4a19-9e15-d2c24ebd0bcf/tool-results/bck3u77aa.txt"
}
```

```
1	10.48550-arxiv.2510.04084.pdf
2	10.48550-arxiv.2510.04084.txt
3	# Claims for Mayama, Akita, Shimizu, Takano & Takahashi, "Bridging integrated information theory
4	# and the free-energy principle in living neuronal networks", arXiv preprint,
5	# doi:10.48550/arxiv.2510.04084, on dandiset 001611.
6	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-12,
7	# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
8	#
9	# Text read. The arXiv preprint, from its PDF as extracted text (paper/10.48550-arxiv.2510.04084.txt).
10	# The file header says "arXiv v1", but the page stamp of the text reads "arXiv:2510.04084v2
11	# [q-bio.NC] 29 Jul 2026", so the text is version 2. It holds the main text, the Methods (sections
12	# 5.1 to 5.12), the Data and Code availability statements and the Supporting Information (Table S1,
13	# Figures S1 to S4 with their legends, and the Supplementary Note on the Ising neural Bayesian
14	# model). No figure page was opened; no number below is read from a figure.
15	#
16	# Code read. (1) The paper's analysis code, github.com/yunipoke/Bridging_integrated_information_
17	# theory_and_the_free_energy_principle_in_living_neuronal_networks, commit 17fdaeeb (2026-06-10;
18	# archived as Zenodo doi:10.5281/zenodo.20625936, v1.3). Python scripts Fig2b.py (PSTH plot),
19	# Fig2c-d.py (response KLD, preferring electrodes, s(1)-on/off responses), Fig3.py (reverse
20	# engineering of VFE, Bayesian surprise and accuracy; response IQR; Fig. 3 statistics), Fig4.py
[... 879 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/dandi.md; cat attempts/fouke-2025-01.yaml | head -150; cat entries/fouke-2025/README.md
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
schema_version: 3
id: fouke-2025-01
datasets:
- archive: dandi
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 150,400p attempts/fouke-2025-01.yaml; ls schemas;
```

```
outcome: not_reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1h-zf-higher-angular-acceleration
  notes: With angular acceleration as the Methods define it, DC are higher than ZF for all nine
    stimuli (medians 143 to 191 against 55.4 to 66.4 deg/s2, Kruskal-Wallis p below 0.05/9 for
    each), the reverse of the claim. Per-fish medians, and the files at 128 to 171 Hz alone
    (ZF 84.9, DC 178.6 deg/s2, p = 6.3e-05), give the same. The quantity Fig1-S1.ipynb computes
    gives ZF higher with p below 0.05/9 for 7 of 9 stimuli; it divides the heading change per
    frame by the file's mean frame interval, which in DC files is a median 8.73 times the frame
    interval (ZF 1.37), as DC files hold only trial frames. Part of the DC values may be tracking
    noise. In the 3 s stationary phase the DC median is 205 deg/s2, higher than the 171 during
    motion (per fish median ratio 1.24, p = 0.016), but ZF are also higher at rest (66.9 and 60.8,
    ratio 1.07, p = 0.00012), so this does not separate the species. In frames where the fish is
    still (below 1 mm/s) DC are higher than ZF (per-fish medians 72.4 and 34.9 deg/s2, Mann-Whitney
    p = 0.00014), and DC are higher in every speed band (at 5 mm/s or more, 207 and 85.8). The
    outputs cannot say whether the higher values in moving DC are noise or turning during
    continuous swimming. With the heading from the unwrapped `f0_theta` DC are higher still (218
    to 278 against ZF 61.8 to 77.3 deg/s2, 0 of 9). The reversal should not be read as evidence
    against the paper.
  deviations:
[... 236 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/001611/ | python -m json.tool | head -40; curl -s "https://api.dandiarchive.org/api/dandisets/001611/versions/" | python -m json.tool | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python - <<'EOF'
import requests, json
url="https://api.dandiarchive.org/api/dandisets/001611/versions/0.260611.0634/assets/?page_size=1000"
assets=[]
while url:
    r=requests.get(url).json(); assets+=r['results']; url=r['next']
print(len(assets))
json.dump(assets,open('assets.json','w'))
for a in assets[:5]+assets[-3:]: print(a['path'],a['size'],a['asset_id'])
import collections
subs=collections.Counter(a['path'].split('/')[0] for a in assets)
print(len(subs), subs.most_common(30))
sz=[a['size'] for a in assets]; print(min(sz),max(sz),sum(sz)/len(sz))
EOF
python -c "import pynwb,remfile,h5py,dandi;print('ok')"
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'requests'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pynwb,remfile,h5py,dandi;print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'pynwb'
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev && source dev/bin/activate && uv pip install -q requests pynwb remfile h5py numpy scipy pandas statsmodels matplotlib networkx jupyter nbconvert ipykernel 2>&1 | tail -3; python -c "import pynwb;print(pynwb.__version__)"
```

```
4.2.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && python - <<'EOF'
import requests, json
url="https://api.dandiarchive.org/api/dandisets/001611/versions/0.260611.0634/assets/?page_size=1000"
assets=[]
while url:
    r=requests.get(url).json(); assets+=r['results']; url=r['next']
print(len(assets))
json.dump(assets,open('assets.json','w'))
for a in assets[:5]+assets[-3:]: print(a['path'],a['size'],a['asset_id'])
import collections
subs=collections.Counter(a['path'].split('/')[0] for a in assets)
print(len(subs), subs.most_common(30))
sz=[a['size'] for a in assets]; print(min(sz),max(sz),sum(sz)/len(sz))
EOF
```

```
2700
sub-24846/sub-24846_ses-20241120T123023_ecephys.nwb 9926320 719ec0ad-f598-4d0f-a43f-1b21d2a79d13
sub-24846/sub-24846_ses-20241120T121307_ecephys.nwb 9967720 73c3f55e-60a1-4627-8935-90f10fad28f6
sub-24846/sub-24846_ses-20241120T120429_ecephys.nwb 9999200 0bb4ddb0-1192-4811-ba78-10cfdc3b3f2a
sub-24846/sub-24846_ses-20241120T123901_ecephys.nwb 9887968 fd88c70f-aae7-4d9f-bfc3-7bdb3b961695
sub-24846/sub-24846_ses-20241120T122145_ecephys.nwb 9854216 3cf4a0cd-86d5-4c01-93ce-556cbdad4cfb
sub-29713/sub-29713_ses-20250426T031919_ecephys.nwb 9328876 37cb9813-0610-4f44-accd-bc86499c63a0
sub-29713/sub-29713_ses-20250426T032757_ecephys.nwb 9297188 3a10e490-c68e-4d9d-a95e-2e053e1d28e5
sub-29713/sub-29713_ses-20250426T033635_ecephys.nwb 9275020 499a8f58-2fcc-467d-8368-140b38cc6e93
12 [('sub-25897', 600), ('sub-29641', 400), ('sub-24846', 300), ('sub-25876', 200), ('sub-26265', 200), ('sub-26296', 200), ('sub-26303', 200), ('sub-26342', 200), ('sub-25273', 100), ('sub-26271', 100), ('sub-26349', 100), ('sub-29713', 100)]
8316320 31681368 14788615.235555556
Shell cwd was reset to
```

**Agent**

Dataset: 2,700 files, 12 subjects (cultures), 40 GB. Opening one file to see its contents.

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && python - <<'EOF'
import requests, json, remfile, h5py, time
assets=json.load(open('assets.json'))
a=assets[0]
t=time.time()
r=requests.get(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/",allow_redirects=False)
url=r.headers['Location']; print(url[:100])
f=h5py.File(remfile.File(url),'r')
def walk(g,ind=0):
    for k,v in g.items():
        if isinstance(v,h5py.Dataset):
            print(' '*ind+k,v.shape,v.dtype,dict((kk,str(vv)[:80]) for kk,vv in v.attrs.items() if kk not in('namespace','object_id')))
        else:
            print(' '*ind+k+'/',dict((kk,str(vv)[:80]) for kk,vv in v.attrs.items() if kk not in('namespace','object_id')))
            walk(v,ind+2)
walk(f)
print(time.time()-t)
EOF
```

```
https://dandiarchive.s3.amazonaws.com/blobs/b46/f31/b46f316c-7575-443b-a23b-0e5cc8baba27?response-co
acquisition/ {}
analysis/ {}
file_create_date (1,) object {}
general/ {}
  devices/ {}
    HD-MEA/ {'neurodata_type': 'Device'}
  experimenter (1,) object {}
  extracellular_ephys/ {}
    electrodes/ {'colnames': "['location' 'group' 'group_name' 'x' 'y' 'z' 'imp' 'filtering']", 'description': 'metadata about extracellular electrodes', 'neurodata_type': 'DynamicTable'}
      filtering (982,) object {'description': 'description of hardware filtering, including the filter name and frequency cutof', 'neurodata_type': 'VectorData'}
      group (982,) object {'description': 'a reference to the ElectrodeGroup this electrode is a part of', 'neurodata_type': 'VectorData'}
      group_name (982,) object {'description': 'the name of the ElectrodeGroup this electrode is a part of', 'neurodata_type': 'VectorData'}
      id (982,) int64 {'neurodata_type': 'ElementIdentifiers'}
      imp (982,) float64 {'description': 'the impedance of the electrode, in ohms', 'neurodata_type': 'VectorData'}
      location (982,) object {'description': 'the location of channel within the subject e.g. brain region', 'neurodata_type': 'VectorData'}
      x (982,) float64 {'description': 'the x coordinate of the position (+x is posterior)', 'neurodata_type': 'VectorData'}
      y (982,) float64 {'description': 'the y coordinate of the position (+y is inferior)', 'neurodata_type': 'VectorData'}
      z (982,) float64 {'description': 'the z coordinate of the position (+z is right)', 'neurodata_type': 'VectorData'}
    rec_array/ {'description': 'recorded electrodes', 'location': 'dissociated cortical culture', 'neurodata_type': 'ElectrodeGroup'}
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l paper/*.txt; grep -n "^5\.\|Methods\|5\.[0-9]* " paper/10.48550-arxiv.2510.04084.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.48550-arxiv.2510.04084.txt",
 "offset": 838,
 "limit": 420
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/yunipoke/Bridging_integrated_information_theory_and_the_free_energy_principle_in_living_neuronal_networks code 2>&1|tail -2; cd code && git checkout -q 17fdaeeb && git log -1 --format='%H %ci' && ls -la
```

```
17fdaeeba34f6f99c6a1f9848aa61aef6d812d1c 2026-06-10 20:10:27 +0900
total 1444
drwxr-xr-x 3 runner runner    4096 Dec 12 17:37 .
drwx------ 7 runner runner    4096 Dec 12 17:37 ..
drwxr-xr-x 7 runner runner    4096 Dec 12 17:37 .git
-rw-r--r-- 1 runner runner    1915 Dec 12 17:37 Fig2b.py
-rw-r--r-- 1 runner runner    6905 Dec 12 17:37 Fig2c-d.py
-rw-r--r-- 1 runner runner    8776 Dec 12 17:37 Fig3.py
-rw-r--r-- 1 runner runner   11302 Dec 12 17:37 Fig4.py
-rw-r--r-- 1 runner runner   16592 Dec 12 17:37 Fig5.py
-rw-r--r-- 1 runner runner   35149 Dec 12 17:37 LICENSE
-rw-r--r-- 1 runner runner     246 Dec 12 17:37 README.md
-rw-r--r-- 1 runner runner 1352385 Dec 12 17:37 SourceData.xlsx
-rw-r--r-- 1 runner runner   11404 Dec 12 17:37 utils.py
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat Fig2c-d.py Fig3.py
```

```
import numpy as np
import pandas as pd
import os
import glob
import matplotlib.pyplot as plt
import scipy.stats as st
from utils import pvalue_asterisk, data_to_axes, formatted_ax

ROOT = os.getcwd()
EXP_GLOB = os.path.join(ROOT, 'derivatives/experiment_*')
output_path = os.path.join(ROOT, 'fig')

n_sources = 2
n_sessions = 100
n_trials = 256

exp_dirs = sorted(glob.glob(EXP_GLOB))
n_exps = len(exp_dirs)
response_KLD_all = []
s1mean_responses_on_all = []
[... 268 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat utils.py Fig2b.py; grep -n "IQR\|iqr\|def \|mc\|coreness\|inside" Fig4.py | head -60
```

```
import numpy as np
import scipy.stats as st
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from mpl_toolkits.axes_grid1 import Divider, Size 
from mpl_toolkits.axes_grid1.mpl_axes import Axes
import pandas as pd
import seaborn as sns

plt.rcParams['text.usetex'] = False
plt.rcParams['mathtext.fontset'] = 'cm' 
plt.rcParams['mathtext.fontset'] = 'cm' 
sns.set_context("paper", 1, {"lines.linewidth": 4})
ax_w_px = 300 
ax_h_px = 250 
fig_dpi = 100
ax_w_inch = ax_w_px / fig_dpi
ax_h_inch = ax_h_px / fig_dpi
margin_inch = 200 / fig_dpi
ax_margin_inch = (margin_inch, margin_inch, margin_inch, margin_inch)
[... 428 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && sed -n 1,135p Fig4.py; sed -n 145,175p Fig4.py
```

```
import numpy as np
import pandas as pd
import os
import glob
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as st
from utils import formatted_ax, forest_plot, plot_session_transitions, iqr, mutual_information
from multiprocessing import Pool

ROOT = os.getcwd()
EXP_GLOB = os.path.join(ROOT, 'derivatives/experiment_*')
output_path = os.path.join(ROOT, 'fig')

n_sources = 2
n_sessions = 100
n_trials = 256
Phi_R_color = 'mediumpurple'

exp_dirs = sorted(glob.glob(EXP_GLOB))
[... 147 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && python - <<'EOF'
import requests, json, remfile, h5py, time, numpy as np
assets=json.load(open('assets.json'))
a=[x for x in assets if x['path'].startswith('sub-25273')][0]
print(a['path'])
t=time.time()
url=requests.get(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/",allow_redirects=False).headers['Location']
f=h5py.File(remfile.File(url),'r')
for k in ['session_description','identifier','session_start_time','timestamps_reference_time','general/institution','general/lab','general/experimenter','general/subject/age','general/subject/subject_id','general/subject/description','general/subject/strain','general/subject/species','general/subject/sex']:
    print(k, f[k][()])
tr=f['intervals/trials']
st=tr['start_time'][:]; sp=tr['stop_time'][:]; s=tr['s'][:]; o=tr['o'][:]
print(st[:5], sp[:5], np.diff(st)[:5], st[-1], np.unique(np.diff(st).round(4)))
print(s[:8], o[:3])
e=f['general/extracellular_ephys/electrodes']
for c in ['location','group_name','x','y','z','imp','filtering']:
    print(c, e[c][:3], e[c].shape)
print(np.unique(e['group_name'][:],return_counts=True))
gn=e['group_name'][:].astype(str); 
print('stim xy', e['x'][:][gn=='stim_array'][:5])
print(e['id'][:10])
u=f['units']; ch=u['channel_id'][:]; idx=u['spike_times_index'][:]
print(ch[:10], len(np.unique(ch)), ch.max(), idx[:5])
t1=time.time(); stt=u['spike_times'][:]; print('read', time.time()-t1, stt.min(), stt.max(), stt[:5])
print(f['general/devices/HD-MEA'].attrs.items())
print(dict(f['units'].attrs))
print(np.all(np.diff(stt[:idx[0]])>=0))
print(time.time()-t)
EOF
```

```
sub-25273/sub-25273_ses-20250428T134414_ecephys.nwb
session_description b'Detected spikes in session 1'
identifier b'EXP27_SESSION001'
session_start_time b'2025-04-28T13:44:14.179000+00:00'
timestamps_reference_time b'2025-04-28T13:44:14.179000+00:00'
general/institution b'The University of Tokyo'
general/lab b'Biointelligent Systems Lab.'
general/experimenter [b'Teruki Mayama']
general/subject/age b'P0D'
general/subject/subject_id b'25273'
general/subject/description b'Embryonic day 18 (E18) dissociated cortical culture of days in vitro (DIV) 20'
general/subject/strain b'Wistar'
general/subject/species b'Rattus norvegicus'
general/subject/sex b'U'
[2751.4  3751.45 4751.4  5751.45 6751.4 ] [3751.45 4751.4  5751.45 6751.4  7751.45] [1000.05  999.95 1000.05  999.95 1000.05] 257751.45 [ 999.95 1000.   1000.05]
[[0. 0.]
 [1. 1.]
 [0. 1.]
 [1. 0.]
 [0. 1.]
[... 26 more lines not kept]
```

**Agent**

Key early finding: trial and spike times are in milliseconds although the files say seconds. Writing the helper module now.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/JunKitazono/BidirectionallyConnectedCores bcc 2>&1|tail -1; cd bcc && git checkout -q 133c7edb && ls -R | head -30; date -u
```

```
.:
ComplexDiagram.m
HPC.m
Readme.md
Schematic.png
SetupGuide.pdf
coreness.m
demos
plotComplexes.m
sortIndicesAccordingToHierarchicalStructure.m
tools

./demos:
MouseConnectome.m
MouseConnectome.mat
ToyNetwork.m
ToyNetworkData.mat

./tools:
Violinplot
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bcc && cat HPC.m coreness.m | grep -v "^\s*%" | head -200
```

```
function [complexes, w_mc_complexes, main_complexes, w_mc_main_complexes, Res] = HPC( W )



if issymmetric( W )
    minCutAlgo = 'NagamochiIbaraki';
else
    minCutAlgo = 'HaoOrlin';
end


Res = Complex_RecursiveFunction( W, minCutAlgo );
[complexes, w_mc_complexes, isComplex, ...
    main_complexes, w_mc_main_complexes, isMainComplex] = find_Complexes_fromRes(Res);
Res.isComplex = isComplex;
Res.isMainComplex = isMainComplex;

end

function Res = Complex_RecursiveFunction( W, minCutAlgo )
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/mayama-2025 && cat > entries/mayama-2025/mayama.py <<'EOF'
"""Loading and measures for Mayama et al. (arXiv 2510.04084) on dandiset 001611.

Each NWB file holds one session (256 trials) of one experiment: the detected
spikes of every recorded electrode (a `units` row per electrode), the trial
table with the hidden source states `s` (256 x 2) and observations `o`
(256 x 32), and the electrode table. The experiment and session are named in
the file's `identifier` (`EXP27_SESSION001`).

Where each parameter comes from:

- Times. The trial table and the spike times are in milliseconds, although
  the files label them as seconds (checked in the notebook's data-check
  section); this module works in milliseconds.
- Evoked response: spike count from 10 to 300 ms after the trial's start time
  (claims file, M1; Methods 5.3). The window is taken as 10 <= t < 300 ms, a
  standard choice for a half-open bin that can move at most a spike that falls
  exactly on a bound (spike times are on a 0.05 ms grid).
- The stimulation time is taken to be the trial `start_time`; the notebook
  checks this against the evoked response.
- PSTH: 1 ms bins from 0 to 1000 ms after the trial start, per state, averaged
  over trials, sessions and electrodes (claims file, fig2b-psth-peak, after
  Fig2b.py of the paper's code, which plots bins 10 to 979).
- Preferring electrodes: reading (a) the Methods 5.3 rule (mean response over
  all (1,0) trials minus all (0,1) trials, > 0 or < 0); reading (b) the code's
  rule in Fig2c-d.py (also drop electrodes whose session mean over all trials
  is 0 in any session). Claims file, M2.
- FEP quantities: a transcription of Fig3.py of the paper's code at commit
  17fdaeeb (claims file, M3): lambda = 3000, eps = 1e-6, phi from sessions 1
  to 10 then the previous session.
- IQR: numpy percentiles 25 and 75 with linear interpolation, as utils.iqr of
  the paper's code (claims file, M4).
- Meta-analysis: a transcription of utils.forest_plot (claims file, M8).
"""
from __future__ import annotations

import json
import re
import urllib.request
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np
import remfile
import scipy.stats as st

DANDISET = "001611"
VERSION = "0.260611.0634"
API = "https://api.dandiarchive.org/api"

N_SESSIONS = 100
N_TRIALS = 256
N_OBS = 32
WIN = (10.0, 300.0)      # ms, evoked-response window (M1)
PSTH_MS = 1000           # 1 ms bins, 0 to 1000 ms (Fig2b.py)


def _get_json(url):
    with urllib.request.urlopen(url, timeout=120) as r:
        return json.loads(r.read())


def list_assets():
    """All assets of the pinned version, with experiment and session parsed
    from the path's subject and later from each file's identifier."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    out = []
    while url:
        page = _get_json(url)
        out += page["results"]
        url = page["next"]
    return out


def version_info():
    return _get_json(f"{API}/dandisets/{DANDISET}/versions/{VERSION}/info/")


def asset_s3_url(asset_id):
    """The S3 URL the archive redirects an asset's download to."""
    meta = _get_json(f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/{asset_id}/")
    for u in meta["contentUrl"]:
        if "s3" in u and "amazonaws" in u:
            return u
    return meta["contentUrl"][0]


def open_nwb(asset_id):
    return h5py.File(remfile.File(asset_s3_url(asset_id)), "r")


def _str(x):
    return x.decode() if isinstance(x, bytes) else str(x)


def read_header(asset_id):
    """Identifier, metadata and array shapes, without reading the spikes."""
    with open_nwb(asset_id) as f:
        e = f["general/extracellular_ephys/electrodes"]
        u = f["units"]
        tr = f["intervals/trials"]
        return dict(
            identifier=_str(f["identifier"][()]),
            session_description=_str(f["session_description"][()]),
            session_start_time=_str(f["session_start_time"][()]),
            subject_id=_str(f["general/subject/subject_id"][()]),
            subject_description=_str(f["general/subject/description"][()]),
            n_electrodes=int(e["id"].shape[0]),
            n_stim_electrodes=int(np.sum(e["group_name"][:].astype(str) == "stim_array")),
            n_units=int(u["id"].shape[0]),
            n_spikes=int(u["spike_times"].shape[0]),
            n_trials=int(tr["id"].shape[0]),
            spike_times_unit_label=_str(u["spike_times"].attrs.get("description", "")),
            start_time_label=_str(tr["start_time"].attrs.get("description", "")),
        )


def parse_identifier(ident):
    m = re.match(r"EXP(\d+)_SESSION(\d+)", ident)
    return int(m.group(1)), int(m.group(2))


def read_session(asset_id, psth=True):
    """Reduce one session to what the analysis uses.

    Returns per-electrode evoked counts (n_units x 256), the per-electrode
    PSTH summed over the trials of each state (n_units x 4 x 1000) when asked,
    the trial table, the unit channel ids and electrode positions, and a few
    checks (sortedness, spike-time range, a hash of the spike times)."""
    with open_nwb(asset_id) as f:
        ident = _str(f["identifier"][()])
        tr = f["intervals/trials"]
        start = tr["start_time"][:]
        stop = tr["stop_time"][:]
        s = tr["s"][:].astype(np.int8)
        o = tr["o"][:].astype(np.int8)
        u = f["units"]
        ch = u["channel_id"][:]
        idx = u["spike_times_index"][:].astype(np.int64)
        spk = u["spike_times"][:]
        e = f["general/extracellular_ephys/electrodes"]
        eid = e["id"][:]
        ex, ey = e["x"][:], e["y"][:]
        egroup = e["group_name"][:].astype(str)
        sst = _str(f["session_start_time"][()])
    n = len(ch)
    bounds = np.concatenate([[0], idx])
    unit_of_spike = np.repeat(np.arange(n), np.diff(bounds))
    # trial of each spike: the last trial start at or before it
    k = np.searchsorted(start, spk, side="right") - 1
    ok = k >= 0
    dt = np.full(spk.shape, np.nan)
    dt[ok] = spk[ok] - start[k[ok]]
    state = s[:, 0] * 1 + s[:, 1] * 2
    inwin = ok & (dt >= WIN[0]) & (dt < WIN[1])
    counts = np.zeros((n, N_TRIALS), dtype=np.int32)
    np.add.at(counts, (unit_of_spike[inwin], k[inwin]), 1)
    out = dict(
        identifier=ident, session_start_time=sst, start=start, stop=stop, s=s, o=o,
        channel_id=ch, counts=counts.astype(np.uint16),
        n_spikes=len(spk), spk_min=float(spk.min()), spk_max=float(spk.max()),
        unsorted_units=int(sum(np.any(np.diff(spk[bounds[i]:bounds[i + 1]]) < 0) for i in range(n))),
        spike_hash=hash(spk[::97].tobytes()),
        counts_hash=hash(counts.tobytes()),
        elec_xy=np.stack([ex[np.searchsorted(eid, ch)], ey[np.searchsorted(eid, ch)]], 1),
        unit_group=egroup[np.searchsorted(eid, ch)],
        stim_xy=np.stack([ex[egroup == "stim_array"], ey[egroup == "stim_array"]], 1),
        # spikes before the first trial and after the last trial's 1 s
        n_pre=int(np.sum(~ok)),
        # spikes 0 to 10 ms after the start (stimulation artefact period)
    )
    if psth:
        inp = ok & (dt >= 0) & (dt < PSTH_MS)
        b = np.floor(dt[inp]).astype(np.int64)
        h = np.zeros((n, 4, PSTH_MS), dtype=np.float32)
        np.add.at(h, (unit_of_spike[inp], state[k[inp]], b), 1)
        out["psth_sum"] = h
        # spikes in shifted windows, for the timing check: counts in
        # [10, 300) ms after start + shift for shifts of -500..+500 ms, summed
        # over electrodes, per trial
        shifts = np.arange(-400, 401, 50)
        sh = np.zeros((len(shifts), N_TRIALS), dtype=np.int64)
        allspk = np.sort(spk)
        for j, d in enumerate(shifts):
            lo = np.searchsorted(allspk, start + d + WIN[0])
            hi = np.searchsorted(allspk, start + d + WIN[1])
            sh[j] = hi - lo
        out["shift_counts"] = sh
        out["shifts"] = shifts
    return out


def read_experiment(asset_ids, psth=True):
    """Read the 100 sessions of one experiment in order of their identifier and
    stack them. Per-electrode PSTHs are summed over sessions."""
    sessions = [read_session(a, psth=psth) for a in asset_ids]
    sessions.sort(key=lambda d: parse_identifier(d["identifier"])[1])
    chs = [tuple(d["channel_id"]) for d in sessions]
    same_channels = all(c == chs[0] for c in chs)
    ch0 = np.array(chs[0])
    # align every session to the first session's channels (identical when same_channels)
    counts = np.zeros((len(sessions), N_TRIALS, len(ch0)), dtype=np.uint16)
    for i, d in enumerate(sessions):
        pos = {c: j for j, c in enumerate(d["channel_id"])}
        cols = [pos.get(c, -1) for c in ch0]
        for j, c in enumerate(cols):
            if c >= 0:
                counts[i, :, j] = d["counts"][c]
    ex = dict(
        identifiers=[d["identifier"] for d in sessions],
        session_start_times=[d["session_start_time"] for d in sessions],
        channel_id=ch0, same_channels=same_channels,
        same_xy=all(np.array_equal(d["elec_xy"], sessions[0]["elec_xy"]) for d in sessions if len(d["elec_xy"]) == len(ch0)),
        n_units=[len(d["channel_id"]) for d in sessions],
        unit_groups=sorted(set(np.concatenate([d["unit_group"] for d in sessions]))),
        elec_xy=sessions[0]["elec_xy"], stim_xy=sessions[0]["stim_xy"],
        counts=counts,
        s=np.stack([d["s"] for d in sessions]), o=np.stack([d["o"] for d in sessions]),
        start=np.stack([d["start"] for d in sessions]), stop=np.stack([d["stop"] for d in sessions]),
        n_spikes=np.array([d["n_spikes"] for d in sessions]),
        spk_range=np.array([[d["spk_min"], d["spk_max"]] for d in sessions]),
        unsorted_units=np.array([d["unsorted_units"] for d in sessions]),
        spike_hash=[d["spike_hash"] for d in sessions],
        counts_hash=[d["counts_hash"] for d in sessions],
        n_pre=np.array([d["n_pre"] for d in sessions]),
    )
    if psth:
        ex["psth_sum"] = np.sum([d["psth_sum"] for d in sessions], axis=0) if same_channels else None
        ex["psth_trials"] = np.array([[np.sum(d["s"][:, 0] + 2 * d["s"][:, 1] == k) for k in range(4)] for d in sessions]).sum(0)
        ex["shift_counts"] = np.stack([d["shift_counts"] for d in sessions])
        ex["shifts"] = sessions[0]["shifts"]
    return ex


def read_all(groups, workers=6, psth=True):
    """Read every experiment; `groups` maps an experiment key to its asset ids."""
    keys = list(groups)
    with ProcessPoolExecutor(workers) as pool:
        res = list(pool.map(read_experiment, [groups[k] for k in keys], [psth] * len(keys)))
    return dict(zip(keys, res))


# ---------------------------------------------------------------- measures

def states_of(s):
    """State code 0..3 = s1 + 2 s2, as in the paper's code: 0=(0,0), 1=(1,0), 2=(0,1), 3=(1,1)."""
    return s[..., 0].astype(int) + 2 * s[..., 1].astype(int)


def preferring(counts, state, reading="a"):
    """s(1)- and s(2)-preferring electrodes (M2). counts: sessions x trials x
    electrodes; state: sessions x trials. Reading (a) Methods 5.3; (b) the
    rule of Fig2c-d.py, which also needs every session mean > 0."""
    r = counts.astype(np.float64)
    m10 = r[state == 1].mean(0)
    m01 = r[state == 2].mean(0)
    diff = m10 - m01
    keep = np.ones(r.shape[2], bool)
    if reading == "b":
        sess_mean = r.mean(1)
        keep = (sess_mean.min(0) > 0) & (sess_mean.mean(0) > 0)
    s1 = np.where((diff > 0) & keep)[0]
    s2 = np.where((diff < 0) & keep)[0]
    return s1, s2


def kld(counts, state):
    """Per session and electrode Poisson KLD of (1,0) against (0,1) (Methods
    5.4, Fig2c-d.py). Electrodes with a zero lambda in any session are dropped
    (Fig2c-d.py). Returns sessions x kept electrodes, and the kept indices."""
    r = counts.astype(np.float64)
    nses = r.shape[0]
    l10 = np.stack([r[i, state[i] == 1].mean(0) for i in range(nses)])
    l01 = np.stack([r[i, state[i] == 2].mean(0) for i in range(nses)])
    bad = (l10 == 0) | (l01 == 0)
    with np.errstate(divide="ignore", invalid="ignore"):
        k = l10 * np.log(l10 / l01) - l10 + l01
    valid = np.where(~bad.any(0))[0]
    return k[:, valid], valid


def logit(x):
    return np.log(x / (1 - x))


def sig(x):
    return 1 / (1 + np.exp(-x))


def iqr(X, axis=0):
    return np.percentile(X, 75, axis=axis) - np.percentile(X, 25, axis=axis)


def fep(counts, state, obs, s1, s2, lambda_value=3000, eps=1e-6):
    """Bayesian surprise, accuracy and VFE per session, trial and source, as in
    Fig3.py of the paper's code (claims file, M3). `state` and `obs` are those
    of one session (the code uses a single sequence for all sessions; the
    notebook checks that every session of an experiment has the same one)."""
    nses, ntr, _ = counts.shape
    r = counts.astype(np.float64)
    ens = np.zeros((nses, ntr, 2))
    ens[:, :, 0] = r[:, :, s1].mean(2)
    ens[:, :, 1] = r[:, :, s2].mean(2)
    x = ens.copy()
    for k in range(4):
        x_init = x[0, state == k, :].mean(0)
        x[:, state == k, :] -= x_init
    trend = x.mean(1)
    trend -= trend[0, :]
    x -= trend[:, None, :]
    x -= x.mean((0, 1))
    x /= x.std((0, 1))
    x = np.clip(x / 2 + 0.5, 0, 1)
    phi1 = np.zeros((nses, 2))
    phi0 = np.zeros((nses, 2))
    init = 10
    phi1[:init] = np.log(x[:init].mean((0, 1)))
    phi1[init:] = np.log(x[init - 1:-1].mean(1))
    phi0[:init] = np.log(1 - x[:init].mean((0, 1)))
    phi0[init:] = np.log(1 - x[init - 1:-1].mean(1))
    o = obs.astype(np.float64)
    hebb1 = np.ones((2, N_OBS)) * lambda_value / 2
    hebb0 = np.ones((2, N_OBS)) * lambda_value / 2
    home1 = np.ones((2, N_OBS)) * lambda_value
    home0 = np.ones((2, N_OBS)) * lambda_value
    BS = np.zeros((nses, ntr, 2))
    ACC = np.zeros((nses, ntr, 2))
    for i in range(nses):
        w1 = logit(hebb1 / home1)
        w0 = logit(hebb0 / home0)
        hebb1 = hebb1 + x[i].T @ o
        hebb0 = hebb0 + (1 - x[i]).T @ o
        home1 = home1 + x[i].T @ np.ones((ntr, N_OBS))
        home0 = home0 + (1 - x[i]).T @ np.ones((ntr, N_OBS))
        xs = np.vstack((x[i].T, (1 - x[i]).T))
        os_ = np.vstack((o.T, (1 - o).T))
        ws = np.hstack((np.vstack((sig(w1), sig(w0))), np.vstack((1 - sig(w1), 1 - sig(w0)))))
        bsm = xs * (np.log(xs + eps) - np.stack((phi1[i], phi0[i])).reshape((4, 1)))
        BS[i, :, 0] = bsm[0] + bsm[2]
        BS[i, :, 1] = bsm[1] + bsm[3]
        am = xs * (np.log(ws + eps) @ os_)
        ACC[i, :, 0] = am[0] + am[2]
        ACC[i, :, 1] = am[1] + am[3]
    return dict(BS=BS, ACC=ACC, VFE=BS - ACC, ens=ens, x=x)


def network_iqr(ens, state):
    """Session network IQR (M4, Fig3.py): IQR of each source's ensemble mean
    count over each state's trials, averaged over the 4 states and 2 sources."""
    v = np.stack([iqr(ens[:, state == k, :], axis=1) for k in range(4)], 1)
    return v.mean((1, 2))


def meta_rho(rho, n=100):
    """Random-effects meta-analysis of Spearman correlations, as
    utils.forest_plot of the paper's code (Methods 5.10)."""
    rho = np.asarray(rho, float)
    K = len(rho)
    z = 0.5 * np.log((1 + rho) / (1 - rho))
    var = (1 + rho ** 2 / 2) / (n - 3)
    return _dl(z, var, back=np.tanh)


def meta_beta(beta, se):
    """Random-effects pooling of coefficients, as utils.forest_plot_beta."""
    return _dl(np.asarray(beta, float), np.asarray(se, float) ** 2, back=lambda v: v)


def _dl(z, var, back):
    K = len(z)
    w = 1 / var
    zfe = np.sum(w * z) / np.sum(w)
    Q = np.sum(w * (z - zfe) ** 2)
    I2 = max(0.0, (Q - (K - 1)) / Q) * 100
    tau2 = max(0.0, (Q - (K - 1)) / (np.sum(w) - np.sum(w ** 2) / np.sum(w)))
    wr = 1 / (var + tau2)
    zre = np.sum(wr * z) / np.sum(wr)
    se = np.sqrt(1 / np.sum(wr))
    p = 2 * st.norm.sf(abs(zre / se))
    return dict(est=float(back(zre)), lo=float(back(zre - 1.96 * se)), hi=float(back(zre + 1.96 * se)),
                p=float(p), Q=float(Q), I2=float(I2), tau2=float(tau2), K=K)
EOF
date -u
```

```
Sat Dec 12 17:40:02 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && cd entries/mayama-2025 && python - <<'EOF'
import time, resource, numpy as np, collections
import mayama as M
t=time.time()
assets=M.list_assets(); print(len(assets), time.time()-t)
a=[x for x in assets if x['path'].startswith('sub-25273')]
t=time.time(); d=M.read_session(a[0]['asset_id']); print('one session', time.time()-t)
print(d['identifier'], d['counts'].shape, d['counts'].sum(), d['n_pre'], d['unsorted_units'], set(d['unit_group']))
print(d['shift_counts'].sum(1))
ps=d['psth_sum'].sum((0))
print(ps[:,:20].sum(0)); print(ps.sum(0)[[5,10,20,50,100,150,200,300,500,900]])
t=time.time(); ids=[x['asset_id'] for x in a[:8]]; ex=M.read_experiment(ids); print('8 sessions', time.time()-t)
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
EOF
```

```
2700 1.336186170578003
one session 1.282555103302002
EXP27_SESSION001 (960, 256) 825355 78 0 {np.str_('rec_array')}
[   2304    2151  698749 1362457 1584340 1776307 1907146 1978969  825354
  631417  422970  247169  130834   67802   33872   17450    8628]
[210896. 138694.  50563.  17008.  35444.  32456.   2601.   2564.   3334.
   3043.   2388.   3041.   3261.   3308.   3611.   3947.   4129.   4131.
   4254.   4307.]
[3.2456e+04 2.3880e+03 4.1500e+03 4.5460e+03 4.4040e+03 3.3600e+03
 2.0170e+03 5.1600e+02 3.3000e+01 3.0000e+00]
8 sessions 10.055954217910767
0.521372 GB
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && cd entries/mayama-2025 && python - <<'EOF'
import numpy as np, mayama as M
assets=M.list_assets()
a=[x for x in assets if x['path'].startswith('sub-25273')]
with M.open_nwb(a[0]['asset_id']) as f:
    spk=np.sort(f['units/spike_times'][:]); tr=f['intervals/trials']; start=tr['start_time'][:]; s=tr['s'][:]
state=s[:,0]+2*s[:,1]
for k in range(4):
    st_=start[state==k]
    h=np.zeros(1000)
    for t0 in st_:
        lo,hi=np.searchsorted(spk,[t0-500,t0+500]); d=spk[lo:hi]-t0
        h+=np.histogram(d,bins=np.arange(-500,501))[0]
    h/=len(st_)
    print(k,len(st_),'pre -500..-60 mean',h[:440].mean().round(1),'-60..-0',h[440:500].round(0).astype(int).tolist())
    print('   0..40',h[500:540].round(0).astype(int).tolist(),' 40-300 mean',h[540:800].mean().round(1),'300-500',h[800:].mean().round(1))
EOF
```

```
0 67 pre -500..-60 mean 0.0 -60..-0 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
   0..40 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]  40-300 mean 0.0 300-500 0.0
1 53 pre -500..-60 mean 0.0 -60..-0 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 8, 0, 54, 80, 1, 1197, 1930]
   0..40 [1486, 546, 312, 104, 77, 45, 11, 11, 7, 9, 6, 8, 7, 8, 10, 10, 11, 13, 13, 13, 14, 12, 15, 16, 15, 15, 16, 15, 14, 16, 15, 17, 17, 18, 18, 17, 16, 17, 16, 17]  40-300 mean 16.4 300-500 2.1
2 80 pre -500..-60 mean 0.1 -60..-0 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 9, 0, 56, 114, 1, 1182, 1857]
   0..40 [1539, 628, 335, 113, 94, 54, 13, 8, 6, 8, 5, 6, 7, 7, 8, 9, 9, 9, 10, 10, 10, 9, 9, 10, 11, 10, 11, 11, 11, 11, 11, 10, 10, 11, 11, 10, 11, 12, 11, 13]  40-300 mean 9.8 300-500 0.7
3 56 pre -500..-60 mean 0.0 -60..-0 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 33, 0, 38, 1003, 14, 921, 2736]
   0..40 [161, 1062, 128, 45, 426, 460, 18, 24, 44, 35, 30, 37, 41, 41, 44, 49, 51, 48, 49, 50, 47, 45, 44, 43, 44, 45, 47, 47, 49, 47, 46, 50, 47, 45, 47, 45, 45, 45, 48, 46]  40-300 mean 18.8 300-500 0.3
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && uv pip install -q openpyxl && python - <<'EOF'
import pandas as pd, numpy as np
x=pd.ExcelFile('code/SourceData.xlsx'); print(x.sheet_names)
d=x.parse('Fig2b'); print(d.columns.tolist())
for c in ['spike_mean00','spike_mean10','spike_mean01','spike_mean11']:
    v=d[c].values; print(c, v[[0,5,9,10,20,50,100,150,200,300,500,900,990]].round(4), v[10:980].max())
f=x.parse('Fig3f'); print(f.head()); print(f.groupby('experiment #')['resp_iqr'].agg(['min','max']).head(30))
EOF
```

```
<stdin>:3: Pandas4Warning: ExcelFile.parse is deprecated. Use pd.read_excel instead.
<stdin>:6: Pandas4Warning: ExcelFile.parse is deprecated. Use pd.read_excel instead.
['Fig2b', 'Fig2c', 'Fig2d', 'Fig3b', 'Fig3c', 'Fig3d', 'Fig3e', 'Fig3f', 'Fig3g', 'Fig4b', 'Fig4c', 'Fig4d', 'Fig4e', 'Fig4f', 'Fig4g', 'Fig4h', 'Fig4i', 'Fig5a', 'Fig5b', 'Fig5c', 'Fig5d', 'Fig5e', 'Fig5f', 'Fig5g', 'Fig5h', 'FigS1a', 'FigS1b', 'FigS2a', 'FigS2b', 'FigS2c', 'FigS2d', 'FigS3a', 'FigS3b', 'FigS3c', 'FigS3d', 'FigS4']
['post_stim', 'spike_mean00', 'spike_se00', 'spike_mean10', 'spike_se10', 'spike_mean01', 'spike_se01', 'spike_mean11', 'spike_se11']
spike_mean00 [0.0003 0.0003 0.0003 0.0003 0.0003 0.0003 0.0003 0.0003 0.0003 0.0003
 0.0003 0.0004 0.0046] 0.0003991471832777742
spike_mean10 [8.138e-01 5.550e-02 1.240e-02 1.170e-02 6.600e-03 3.900e-03 4.600e-03
 4.200e-03 3.300e-03 1.700e-03 6.000e-04 3.000e-04 6.700e-03] 0.01165878844460107
spike_mean01 [8.727e-01 5.460e-02 1.330e-02 1.260e-02 7.300e-03 4.100e-03 4.500e-03
 4.300e-03 3.300e-03 1.700e-03 6.000e-04 3.000e-04 6.100e-03] 0.01262430478902037
spike_mean11 [7.219e-01 7.670e-02 3.010e-02 3.010e-02 1.980e-02 1.940e-02 1.830e-02
 1.630e-02 1.190e-02 5.700e-03 1.400e-03 2.000e-04 8.300e-03] 0.03014125077139846
   experiment #  session #  resp_iqr        bs
0             1          1  0.110567  4.685509
1             1          2  0.157001  4.952429
2             1          3  0.147491  5.449387
3             1          4  0.096228  3.566586
4             1          5  0.127170  2.756817
                   min       max
experiment #                    
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/mayama-2025 && python - <<'EOF'
p='mayama.py'; s=open(p).read()
old_start=s.index('def read_experiment'); old_end=s.index('def read_all')
new='''def read_experiment(asset_ids, psth=True):
    """Read the 100 sessions of one experiment and stack them in order of the
    session number in their identifier. Per-electrode PSTHs are summed over
    sessions as they are read, to keep memory low."""
    sessions = []
    psth_sum = None
    for a in asset_ids:
        d = read_session(a, psth=psth)
        if psth:
            h = d.pop("psth_sum")
            if psth_sum is None:
                psth_sum, ch_psth = h.astype(np.float64), tuple(d["channel_id"])
            elif tuple(d["channel_id"]) == ch_psth:
                psth_sum += h
            else:
                psth_sum = np.nan * psth_sum
        sessions.append(d)
    sessions.sort(key=lambda d: parse_identifier(d["identifier"])[1])
    chs = [tuple(d["channel_id"]) for d in sessions]
    same_channels = all(c == chs[0] for c in chs)
    ch0 = np.array(chs[0])
    # align every session to the first session's channels (identical when same_channels)
    counts = np.zeros((len(sessions), N_TRIALS, len(ch0)), dtype=np.uint16)
    for i, d in enumerate(sessions):
        pos = {c: j for j, c in enumerate(d["channel_id"])}
        for j, c in enumerate(ch0):
            if c in pos:
                counts[i, :, j] = d["counts"][pos[c]]
    ex = dict(
        identifiers=[d["identifier"] for d in sessions],
        session_start_times=[d["session_start_time"] for d in sessions],
        channel_id=ch0, same_channels=same_channels,
        same_xy=all(np.array_equal(d["elec_xy"], sessions[0]["elec_xy"]) for d in sessions),
        same_stim_xy=all(np.array_equal(d["stim_xy"], sessions[0]["stim_xy"]) for d in sessions),
        n_units=[len(d["channel_id"]) for d in sessions],
        unit_groups=sorted(set(np.concatenate([d["unit_group"] for d in sessions]))),
        elec_xy=sessions[0]["elec_xy"], stim_xy=sessions[0]["stim_xy"],
        counts=counts,
        s=np.stack([d["s"] for d in sessions]), o=np.stack([d["o"] for d in sessions]),
        start=np.stack([d["start"] for d in sessions]), stop=np.stack([d["stop"] for d in sessions]),
        n_spikes=np.array([d["n_spikes"] for d in sessions]),
        spk_range=np.array([[d["spk_min"], d["spk_max"]] for d in sessions]),
        unsorted_units=np.array([d["unsorted_units"] for d in sessions]),
        spike_hash=[d["spike_hash"] for d in sessions],
        counts_hash=[d["counts_hash"] for d in sessions],
        n_pre=np.array([d["n_pre"] for d in sessions]),
    )
    if psth:
        ex["psth_sum"] = psth_sum.astype(np.float32)
        ex["psth_trials"] = np.array([[np.sum(d["s"][:, 0] + 2 * d["s"][:, 1] == k) for k in range(4)] for d in sessions]).sum(0)
        ex["shift_counts"] = np.stack([d["shift_counts"] for d in sessions])
        ex["shifts"] = sessions[0]["shifts"]
    return ex


'''
s=s[:old_start]+new+s[old_end:]
open(p,'w').write(s)
EOF
grep -n "hash(" mayama.py
```

```
162:        spike_hash=hash(spk[::97].tobytes()),
163:        counts_hash=hash(counts.tobytes()),
```

**Agent calls Bash**

```bash
sed -i 's/spike_hash=hash(spk\[::97\].tobytes()),/spike_hash=hashlib.md5(spk.tobytes()).hexdigest(),/; s/counts_hash=hash(counts.tobytes()),/counts_hash=hashlib.md5(counts.tobytes()).hexdigest(),/; s/^import json$/import hashlib\nimport json/' mayama.py && grep -n "hashlib" mayama.py
```

```
36:import hashlib
163:        spike_hash=hashlib.md5(spk.tobytes()).hexdigest(),
164:        counts_hash=hashlib.md5(counts.tobytes()).hexdigest(),
```

**Agent calls Bash**

```bash
cat >> mayama.py <<'EOF'


def group_assets(assets, gap_hours=1.0):
    """Group the assets into experiments: per subject, sessions in order of the
    start time in the file name, split where two sessions start more than
    `gap_hours` apart (a session lasts 256 s, plus 244 s of rest). The notebook
    checks the groups against the EXP number in each file's identifier."""
    from datetime import datetime
    rows = []
    for a in assets:
        m = re.match(r"sub-(\d+)/sub-\d+_ses-(\d{8}T\d{6})_ecephys\.nwb", a["path"])
        rows.append((m.group(1), datetime.strptime(m.group(2), "%Y%m%dT%H%M%S"), a["asset_id"], a["path"]))
    rows.sort()
    groups, cur, prev = {}, None, None
    for sub, t, aid, path in rows:
        if prev is None or sub != prev[0] or (t - prev[1]).total_seconds() > gap_hours * 3600:
            cur = f"sub-{sub}_{t:%Y%m%dT%H%M}"
            groups[cur] = []
        groups[cur].append(aid)
        prev = (sub, t)
    return groups
EOF
cd $TMPDIR && source dev/bin/activate && cd - >/dev/null && python -c "
import mayama as M
g=M.group_assets(M.list_assets()); print(len(g)); print({k:len(v) for k,v in g.items()})"
```

```
27
{'sub-24846_20241120T1204': 100, 'sub-24846_20241125T0929': 100, 'sub-24846_20241127T1253': 100, 'sub-25273_20250428T1344': 100, 'sub-25876_20241108T1314': 100, 'sub-25876_20241111T0936': 100, 'sub-25897_20241024T1044': 100, 'sub-25897_20241107T0740': 100, 'sub-25897_20241108T1314': 100, 'sub-25897_20241111T0936': 100, 'sub-25897_20241113T1136': 100, 'sub-25897_20241119T1244': 100, 'sub-26265_20241222T2245': 100, 'sub-26265_20241224T1151': 100, 'sub-26271_20250401T1605': 100, 'sub-26296_20250226T1110': 100, 'sub-26296_20250305T0938': 100, 'sub-26303_20250319T1627': 100, 'sub-26303_20250327T0959': 100, 'sub-26342_20241120T1204': 100, 'sub-26342_20241127T1253': 100, 'sub-26349_20250321T1648': 100, 'sub-29641_20250319T1627': 100, 'sub-29641_20250321T1648': 100, 'sub-29641_20250326T1528': 100, 'sub-29641_20250331T0941': 100, 'sub-29713_20250425T1322': 100}
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && cd - >/dev/null && date -u && /usr/bin/time -v python - <<'EOF' 2>&1 | egrep "Maximum resident|Elapsed|^[^\t]"
import mayama as M, pickle, time
t=time.time()
g=M.group_assets(M.list_assets())
data=M.read_all(g, workers=6)
print('read', time.time()-t)
import os
pickle.dump(data, open(os.environ['TMPDIR']+'/pass1.pkl','wb'))
EOF
date -u
```

```
Sat Dec 12 17:41:23 UTC 2026
read 590.1741609573364
	Command being timed: "python -"
	User time (seconds): 822.22
	System time (seconds): 71.33
	Percent of CPU this job got: 150%
	Elapsed (wall clock) time (h:mm:ss or m:ss): 9:52.70
	Average shared text size (kbytes): 0
	Average unshared data size (kbytes): 0
	Average stack size (kbytes): 0
	Average total size (kbytes): 0
	Maximum resident set size (kbytes): 3784512
	Average resident set size (kbytes): 0
	Major (requiring I/O) page faults: 1
	Minor (reclaiming a frame) page faults: 8860480
	Voluntary context switches: 778686
	Involuntary context switches: 60345
	Swaps: 0
	File system inputs: 416
	File system outputs: 3658320
[... 6 more lines not kept]
```

**Agent**

Full pass over all 2,700 sessions took 10 minutes. Now checking structure, duplicates and identifiers.

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && cd - >/dev/null && python - <<'EOF'
import pickle, os, numpy as np, collections
import mayama as M
data=pickle.load(open(os.environ['TMPDIR']+'/pass1.pkl','rb'))
hashes=collections.defaultdict(list)
for k,ex in data.items():
    exps=set(M.parse_identifier(i)[0] for i in ex['identifiers']); sess=[M.parse_identifier(i)[1] for i in ex['identifiers']]
    st=M.states_of(ex['s'])
    same_seq=all(np.array_equal(ex['s'][i],ex['s'][0]) and np.array_equal(ex['o'][i],ex['o'][0]) for i in range(100))
    c=ex['counts']
    z00=c[st==0].sum()
    print(k, exps, sess[0],sess[-1], len(set(sess)), 'chs',len(ex['channel_id']), ex['same_channels'], ex['same_xy'], ex['same_stim_xy'], min(ex['n_units']),max(ex['n_units']),
          'seq same',same_seq, 'n states',np.bincount(st[0],minlength=4), 'c00',z00, 'unsorted',ex['unsorted_units'].sum(), 'pre',ex['n_pre'].sum(), ex['unit_groups'])
    for i,h in enumerate(ex['spike_hash']): hashes[h].append((k,i))
d=[v for v in hashes.values() if len(v)>1]
print('duplicate spike arrays', len(d), d[:5])
EOF
```

```
sub-24846_20241120T1204 {9} 1 100 100 chs 950 True True True 950 950 seq same True n states [69 68 54 65] c00 342299 unsorted 0 pre 469706 [np.str_('rec_array')]
sub-24846_20241125T0929 {11} 1 100 100 chs 959 True True True 959 959 seq same True n states [58 65 65 68] c00 490816 unsorted 0 pre 1354559 [np.str_('rec_array')]
sub-24846_20241127T1253 {12} 1 100 100 chs 969 True True True 969 969 seq same True n states [51 67 70 68] c00 757769 unsorted 0 pre 538028 [np.str_('rec_array')]
sub-25273_20250428T1344 {27} 1 100 100 chs 960 True True True 960 960 seq same True n states [67 53 80 56] c00 668451 unsorted 0 pre 107770 [np.str_('rec_array')]
sub-25876_20241108T1314 {3} 1 100 100 chs 951 True True True 951 951 seq same True n states [61 57 80 58] c00 60319 unsorted 0 pre 616977 [np.str_('rec_array')]
sub-25876_20241111T0936 {5} 1 100 100 chs 955 True True True 955 955 seq same True n states [66 58 54 78] c00 42511 unsorted 0 pre 7051 [np.str_('rec_array')]
sub-25897_20241024T1044 {1} 1 100 100 chs 974 True True True 974 974 seq same True n states [69 63 54 70] c00 546438 unsorted 0 pre 1285015 [np.str_('rec_array')]
sub-25897_20241107T0740 {2} 1 100 100 chs 955 True True True 955 955 seq same True n states [58 59 67 72] c00 449509 unsorted 0 pre 1478187 [np.str_('rec_array')]
sub-25897_20241108T1314 {4} 1 100 100 chs 974 True True True 974 974 seq same True n states [64 63 61 68] c00 1134378 unsorted 0 pre 783737 [np.str_('rec_array')]
sub-25897_20241111T0936 {6} 1 100 100 chs 951 True True True 951 951 seq same True n states [63 63 69 61] c00 200906 unsorted 0 pre 42916 [np.str_('rec_array')]
sub-25897_20241113T1136 {7} 1 100 100 chs 967 True True True 967 967 seq same True n states [62 60 67 67] c00 91712 unsorted 0 pre 380581 [np.str_('rec_array')]
sub-25897_20241119T1244 {8} 1 100 100 chs 972 True True True 972 972 seq same True n states [70 62 68 56] c00 124064 unsorted 0 pre 432448 [np.str_('rec_array')]
sub-26265_20241222T2245 {14} 1 100 100 chs 957 True Tru
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && cd - >/dev/null && python - <<'EOF'
import pickle, os, numpy as np, scipy.stats as st
import mayama as M
data=pickle.load(open(os.environ['TMPDIR']+'/pass1.pkl','rb'))
keys=list(data)
pairs=[('sub-25876_20241108T1314','sub-25897_20241108T1314'),('sub-25876_20241111T0936','sub-25897_20241111T0936'),('sub-24846_20241120T1204','sub-26342_20241120T1204'),('sub-24846_20241127T1253','sub-26342_20241127T1253'),('sub-26303_20250319T1627','sub-29641_20250319T1627'),('sub-26349_20250321T1648','sub-29641_20250321T1648')]
for a,b in pairs:
    A,B=data[a],data[b]
    pa=A['counts'].sum(2).ravel().astype(float); pb=B['counts'].sum(2).ravel().astype(float)
    print(a,b,'same s',np.array_equal(A['s'][0],B['s'][0]),'same o',np.array_equal(A['o'][0],B['o'][0]),'r pop',np.corrcoef(pa,pb)[0,1].round(3), 'start diff', (A['start'][0,0]-B['start'][0,0]), A['session_start_times'][0],B['session_start_times'][0], 'xy same', np.array_equal(A['elec_xy'],B['elec_xy']))
# check simultaneous unrelated: corr with others
a='sub-25876_20241108T1314'; pa=data[a]['counts'].sum(2).ravel().astype(float)
for k in keys[:6]:
    pb=data[k]['counts'].sum(2).ravel().astype(float); print(k, np.corrcoef(pa,pb)[0,1].round(3))
EOF
```

```
sub-25876_20241108T1314 sub-25897_20241108T1314 same s False same o False r pop -0.021 start diff 35.30000000000018 2024-11-08T13:14:11.380000+00:00 2024-11-08T13:14:11.822000+00:00 xy same False
sub-25876_20241111T0936 sub-25897_20241111T0936 same s False same o False r pop -0.02 start diff -4.299999999999727 2024-11-11T09:36:15.134000+00:00 2024-11-11T09:36:14.715000+00:00 xy same False
sub-24846_20241120T1204 sub-26342_20241120T1204 same s False same o False r pop 0.047 start diff 120.09999999999991 2024-11-20T12:04:29.861000+00:00 2024-11-20T12:04:30.409000+00:00 xy same False
sub-24846_20241127T1253 sub-26342_20241127T1253 same s False same o False r pop -0.011 start diff -70.19999999999982 2024-11-27T12:53:41.493000+00:00 2024-11-27T12:53:35.972000+00:00 xy same False
sub-26303_20250319T1627 sub-29641_20250319T1627 same s False same o False r pop 0.005 start diff 157.94999999999982 2025-03-19T16:27:18.182000+00:00 2025-03-19T16:27:18.493000+00:00 xy same False
sub-26349_20250321T1648 sub-29641_20250321T1648 same s False same o False r pop 0.014 start diff -311.2999999999997 2025-03-21T16:48:17.245000+00:00 2025-03-21T16:48:15.920000+00:00 xy same False
sub-24846_20241120T1204 0.016
sub-24846_20241125T0929 0.017
sub-24846_20241127T1253 0.034
sub-25273_20250428T1344 0.031
sub-25876_20241108T1314 1.0
sub-25876_20241111T0936 -0.041
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && cd - >/dev/null && python - <<'EOF'
import pickle, os, numpy as np, scipy.stats as st
import mayama as M
data=pickle.load(open(os.environ['TMPDIR']+'/pass1.pkl','rb'))
keys=sorted(data, key=lambda k: M.parse_identifier(data[k]['identifiers'][0])[0])
for rd in 'ab':
    n1=[];n2=[];n0=[]
    for k in keys:
        ex=data[k]; st_=M.states_of(ex['s'])
        s1,s2=M.preferring(ex['counts'],st_,rd); n=ex['counts'].shape[2]
        n1.append(len(s1));n2.append(len(s2));n0.append(n-len(s1)-len(s2))
    print(rd, np.mean(n1).round(1),np.std(n1,ddof=1).round(1), np.mean(n2).round(1),np.std(n2,ddof=1).round(1), np.mean(n0).round(1), np.std(n0,ddof=1).round(1))
    print(n1); print(n2)
# KLD
ks=[]
for k in keys:
    ex=data[k]; st_=M.states_of(ex['s'])
    K,v=M.kld(ex['counts'],st_); ks.append(K)
K=np.concatenate(ks,1); ch=K[-1]-K[0]
print('KLD n', K.shape, 'median change', np.median(ch), st.wilcoxon(ch))
EOF
```

```
a 470.7 370.2 489.9 372.6 0.3 1.0
[168, 440, 814, 1, 838, 262, 190, 961, 157, 952, 284, 50, 66, 772, 273, 341, 924, 829, 303, 63, 954, 13, 4, 334, 915, 843, 958]
[806, 515, 137, 973, 117, 689, 777, 11, 793, 5, 670, 918, 894, 185, 689, 614, 20, 139, 663, 903, 12, 959, 945, 637, 24, 130, 2]
b 352.0 366.1 353.1 354.1 255.7 317.0
[106, 430, 727, 1, 691, 79, 158, 946, 11, 180, 90, 6, 61, 679, 209, 49, 922, 829, 276, 1, 828, 13, 3, 317, 914, 22, 957]
[652, 424, 102, 971, 75, 183, 745, 3, 70, 3, 144, 657, 885, 162, 497, 59, 16, 138, 434, 750, 10, 957, 936, 629, 23, 8, 2]
KLD n (100, 7613) median change 0.06047130481619056 WilcoxonResult(statistic=np.float64(9586135.0), pvalue=np.float64(2.6601340290528e-144))
```

**Agent**

Reading (b) of the preferring rule gives exactly the paper's 352.0 and 353.1, and the KLD test gives n = 7,613 with p = 2.7e-144, as in the paper. Now the FEP quantities and the Source Data link.

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && cd - >/dev/null && python - <<'EOF'
import pickle, os, numpy as np, scipy.stats as st, pandas as pd
import mayama as M
data=pickle.load(open(os.environ['TMPDIR']+'/pass1.pkl','rb'))
keys=sorted(data, key=lambda k: M.parse_identifier(data[k]['identifiers'][0])[0])
sd=pd.read_excel(os.environ['TMPDIR']+'/code/SourceData.xlsx',sheet_name=None)
f3f=sd['Fig3f']; P_iqr=f3f.pivot(index='experiment #',columns='session #',values='resp_iqr').values; P_bs=f3f.pivot(index='experiment #',columns='session #',values='bs').values
res={}
for rd in 'ab':
    IQR=[];BS=[];ACC=[];VFE=[]
    for k in keys:
        ex=data[k]; st_=M.states_of(ex['s'][0]); 
        s1,s2=M.preferring(ex['counts'],M.states_of(ex['s']),rd)
        F=M.fep(ex['counts'],st_,ex['o'][0],s1,s2)
        IQR.append(M.network_iqr(F['ens'],st_)); BS.append(F['BS'].sum((1,2))); ACC.append(F['ACC'].sum((1,2))); VFE.append(F['VFE'].sum((1,2)))
    IQR=np.array(IQR);BS=np.array(BS)
    res[rd]=(IQR,BS,np.array(ACC),np.array(VFE))
    # match
    for i,k in enumerate(keys):
        rel=np.abs(P_iqr-IQR[i])/np.abs(P_iqr)
        good=(rel<0.01).sum(1); j=good.argmax()
        relb=np.abs(P_bs[j]-BS[i])/np.abs(P_bs[j])
        print(rd,i+1,k,'best',j+1,good[j],'bs ok',(relb<0.01).sum(), 'max rel iqr', rel[j].max().round(4))
EOF
```

```
a 1 sub-25897_20241024T1044 best 13 3 bs ok 0 max rel iqr 1.3514
a 2 sub-25897_20241107T0740 best 19 4 bs ok 0 max rel iqr 6.537
a 3 sub-25876_20241108T1314 best 13 3 bs ok 0 max rel iqr 19.5643
a 4 sub-25897_20241108T1314 best 4 100 bs ok 100 max rel iqr 0.0021
a 5 sub-25876_20241111T0936 best 1 0 bs ok 0 max rel iqr 10.8671
a 6 sub-25897_20241111T0936 best 11 3 bs ok 1 max rel iqr 0.9142
a 7 sub-25897_20241113T1136 best 17 5 bs ok 1 max rel iqr 3.0938
a 8 sub-25897_20241119T1244 best 27 3 bs ok 0 max rel iqr 0.9734
a 9 sub-24846_20241120T1204 best 5 1 bs ok 0 max rel iqr 0.9833
a 10 sub-26342_20241120T1204 best 15 4 bs ok 0 max rel iqr 0.9649
a 11 sub-24846_20241125T0929 best 3 1 bs ok 0 max rel iqr 0.9935
a 12 sub-24846_20241127T1253 best 16 2 bs ok 0 max rel iqr 0.5192
a 13 sub-26342_20241127T1253 best 25 3 bs ok 0 max rel iqr 22.1032
a 14 sub-26265_20241222T2245 best 1 4 bs ok 1 max rel iqr 1.9936
a 15 sub-26265_20241224T1151 best 3 5 bs ok 1 max rel iqr 0.9743
a 16 sub-26296_20250226T1110 best 5 1 bs ok 0 max rel iqr 0.9937
a 17 sub-26296_20250305T0938 best 7 5 bs ok 0 max rel iqr 1.4011
a 18 sub-26303_20250319T1627 best 18 100 bs ok 100 max rel iqr 0.0054
a 19 sub-29641_20250319T1627 best 7 2 bs ok 0 max rel iqr 0.912
a 20 sub-26349_20250321T1648 best 21 5 bs ok 1 max rel iqr 2.1169
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && source dev/bin/activate && uv pip install -q igraph 2>&1|tail -1; cd - >/dev/null; python - <<'EOF'
import pickle, os, numpy as np, mayama as M
data=pickle.load(open(os.environ['TMPDIR']+'/pass1.pkl','rb'))
keys=sorted(data, key=lambda k: M.parse_identifier(data[k]['identifiers'][0])[0])
ns=[]
for k in keys:
    ex=data[k]; s1,s2=M.preferring(ex['counts'],M.states_of(ex['s']),'b'); ns.append(len(s1)+len(s2))
ns=np.array(ns); print(ns.tolist(), (ns**2).sum(), ns.max())
EOF
```

```
Sat Dec 12 17:52:47 UTC 2026
[758, 854, 829, 972, 766, 262, 903, 949, 81, 183, 234, 663, 946, 841, 706, 108, 938, 967, 710, 751, 838, 970, 939, 946, 937, 30, 959] 16055352 972
```

**Agent calls Bash**

```bash
cat >> mayama.py <<'EOF'


# ---------------------------------------------------------------- PhiR (timing only)

TAUS = [1, 2, 4, 8, 16, 32, 64]   # ms, Methods 5.8


def spike_series(asset_id, electrodes_channel_ids, n_bins=290):
    """1 ms spike counts from 10 to 300 ms after each trial start for the given
    electrodes (by channel id): electrodes x 256 x 290 (Methods 5.7)."""
    with open_nwb(asset_id) as f:
        start = f["intervals/trials/start_time"][:]
        s = f["intervals/trials/s"][:]
        ch = f["units/channel_id"][:]
        idx = f["units/spike_times_index"][:].astype(np.int64)
        spk = f["units/spike_times"][:]
    bounds = np.concatenate([[0], idx])
    pos = {c: j for j, c in enumerate(ch)}
    out = np.zeros((len(electrodes_channel_ids), N_TRIALS, n_bins), dtype=np.int16)
    for i, c in enumerate(electrodes_channel_ids):
        t = spk[bounds[pos[c]]:bounds[pos[c] + 1]]
        k = np.searchsorted(start, t, side="right") - 1
        ok = k >= 0
        d = t[ok] - start[k[ok]] - WIN[0]
        m = (d >= 0) & (d < n_bins)
        np.add.at(out[i], (k[ok][m], np.floor(d[m]).astype(int)), 1)
    return out, states_of(s)


def _mi(p):
    """Mutual information of joint tables p[..., a, b] (natural log), as
    utils.mutual_information."""
    px = p.sum(-1, keepdims=True)
    py = p.sum(-2, keepdims=True)
    with np.errstate(divide="ignore", invalid="ignore"):
        r = p / (px * py)
        t = np.where(p > 0, p * np.log(np.where(p > 0, r, 1)), 0.0)
    return t.sum((-1, -2))


def phi_r_matrix(series, tau):
    """Pairwise PhiR at scale tau, as calculate_pairwise_Phi_R in Fig4.py of
    the paper's code, vectorised: the 16 joint counts of (from_x, from_y,
    to_x, to_y) of every pair come from one Gram matrix of the binary
    indicators. series: electrodes x stimulated trials x 290."""
    n = series.shape[0]
    cs = np.zeros(series.shape[:2] + (series.shape[2] + 1,), dtype=np.float64)
    cs[:, :, 1:] = np.cumsum(series, 2)
    values = cs[:, :, tau:] - cs[:, :, :-tau]
    med = np.median(values, axis=(1, 2), keepdims=True)
    fr = ((cs[:, :, tau:-tau] - cs[:, :, :-2 * tau]) > med).reshape(n, -1).astype(np.float32)
    to = ((cs[:, :, 2 * tau:] - cs[:, :, tau:-tau]) > med).reshape(n, -1).astype(np.float32)
    N = fr.shape[1]
    A = np.vstack([fr, to, fr * to])
    G = (A @ A.T).astype(np.float64)
    F, T, B = slice(0, n), slice(n, 2 * n), slice(2 * n, 3 * n)
    sF, sT, sB = fr.sum(1).astype(np.float64), to.sum(1).astype(np.float64), (fr * to).sum(1).astype(np.float64)
    # single-electrode joint of (from, to): p[a, c]
    one = np.ones(n)
    # E[1{fx=a, tx=c} 1{fy=b, ty=d}] from inclusion-exclusion on the moments
    # indicators: I(f=1,t=1)=ft, I(1,0)=f-ft, I(0,1)=t-ft, I(0,0)=1-f-t+ft
    coef = {(1, 1): (0, 0, 0, 1), (1, 0): (0, 1, 0, -1), (0, 1): (0, 0, 1, -1), (0, 0): (1, -1, -1, 1)}
    # moment matrix M[u][v] for u, v in (1, f, t, ft)
    S = [N * np.ones((n, n)), None, None, None]
    sums = [None, sF, sT, sB]
    blocks = [None, F, T, B]
    M = [[None] * 4 for _ in range(4)]
    for u in range(4):
        for v in range(4):
            if u == 0 and v == 0:
                M[u][v] = N * np.ones((n, n))
            elif u == 0:
                M[u][v] = np.broadcast_to(sums[v][None, :], (n, n))
            elif v == 0:
                M[u][v] = np.broadcast_to(sums[u][:, None], (n, n))
            else:
                M[u][v] = G[blocks[u], blocks[v]]
    cnt = np.zeros((n, n, 2, 2, 2, 2))   # [x, y, fx, fy, tx, ty]
    for (fx, tx), cx in coef.items():
        for (fy, ty), cy in coef.items():
            acc = np.zeros((n, n))
            for u in range(4):
                if cx[u] == 0:
                    continue
                for v in range(4):
                    if cy[v] == 0:
                        continue
                    acc += cx[u] * cy[v] * M[u][v]
            cnt[:, :, fx, fy, tx, ty] = acc
    # code's state coding: from_bin = from_x + 2 from_y, rows = from, cols = to
    tpm = cnt.transpose(0, 1, 3, 2, 5, 4).reshape(n, n, 4, 4)  # [fy, fx] -> index fx + 2 fy
    row = tpm.sum(-1)
    from_prob = row / row.sum(-1, keepdims=True)
    with np.errstate(divide="ignore", invalid="ignore"):
        tp = np.where(row[..., None] > 0, tpm / row[..., None], 0.25)
    p = from_prob[..., None] * tp
    whole = _mi(p)
    p4 = p.reshape(n, n, 2, 2, 2, 2)  # [fy, fx, ty, tx]
    mi_x = _mi(p4.sum((2, 4)))   # from_x vs to_x
    mi_y = _mi(p4.sum((3, 5)))   # from_y vs to_y
    mi_xy = _mi(p4.sum((2, 5)))  # from_x vs to_y
    mi_yx = _mi(p4.sum((3, 4)))  # from_y vs to_x
    phi = whole - mi_x - mi_y + np.minimum(np.minimum(mi_x, mi_y), np.minimum(mi_xy, mi_yx))
    np.fill_diagonal(phi, 0)
    return phi


def phi_r_pair_loop(series, tau, i, j):
    """The paper's per-pair computation (Fig4.py), for checking phi_r_matrix."""
    n_obs = series.shape[2]
    cs = np.zeros(series.shape[:2] + (n_obs + 1,))
    cs[:, :, 1:] = np.cumsum(series, 2)
    values = cs[:, :, tau:] - cs[:, :, :-tau]
    med = np.median(values, axis=(1, 2), keepdims=True)
    fr = ((cs[:, :, tau:-tau] - cs[:, :, :-2 * tau]) > med) * 1
    to = ((cs[:, :, 2 * tau:] - cs[:, :, tau:-tau]) > med) * 1
    fb = fr[i] + fr[j] * 2
    tb = to[i] + to[j] * 2
    h = np.bincount((fb * 4 + tb).ravel(), minlength=16)
    tpm = h.reshape(4, 4).astype(float)
    rs = tpm.sum(1)
    fp = rs / rs.sum()
    tpm[rs != 0] /= rs[rs != 0, None]
    tpm[rs == 0] += 0.25
    p = fp.reshape(4, 1) * tpm
    whole = _mi(p)
    p4 = p.reshape(2, 2, 2, 2)
    a = _mi(p4.sum((1, 3))); b = _mi(p4.sum((0, 2))); c = _mi(p4.sum((1, 2))); d = _mi(p4.sum((0, 3)))
    return whole - a - b + min(a, b, c, d)
EOF
date -u
```

```
Sat Dec 12 17:53:16 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && cd - >/dev/null && OMP_NUM_THREADS=4 python - <<'EOF'
import pickle, os, numpy as np, time, resource, mayama as M
data=pickle.load(open(os.environ['TMPDIR']+'/pass1.pkl','rb'))
keys=sorted(data, key=lambda k: M.parse_identifier(data[k]['identifiers'][0])[0])
g=M.group_assets(M.list_assets())
for e in [26, 4]:
    k=keys[e-1]; ex=data[k]; s1,s2=M.preferring(ex['counts'],M.states_of(ex['s']),'b')
    pref=ex['channel_id'][np.concatenate([s1,s2])]
    # asset of session 1
    aid=[a for a in g[k]]
    hdr=[M.read_header(a)['identifier'] for a in aid[:3]]; 
    a1=aid[[h.endswith('SESSION001') for h in hdr].index(True)] if any(h.endswith('SESSION001') for h in hdr) else aid[0]
    t=time.time(); ser,state=M.spike_series(a1, pref); print('series',time.time()-t, ser.shape)
    ser=ser[:, state!=0]
    # check counts consistent with counts from pass1
    t=time.time()
    for tau in M.TAUS:
        t1=time.time(); P=M.phi_r_matrix(ser,tau); dt=time.time()-t1
        if e==26:
            errs=[abs(P[i,j]-M.phi_r_pair_loop(ser,tau,i,j)) for i,j in [(0,1),(3,7),(10,20),(29,5)]]
            print(tau, 'max err', max(errs), 'neg frac', (P[np.triu_indices(len(P),1)]<0).mean().round(3))
        else: print(tau, round(dt,2), 'neg frac', (P[np.triu_indices(len(P),1)]<0).mean().round(3))
    print('all taus', time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
    if e==4:
        import igraph as ig
        W=np.clip(P,0,None); iu=np.triu_indices(len(W),1)
        G=ig.Graph(n=len(W),edges=list(zip(*iu)),edge_attrs={'weight':W[iu]})
        t=time.time(); c=G.mincut(capacity='weight'); print('one mincut n=%d'%len(W), time.time()-t, len(c.partition[0]), len(c.partition[1]), c.value)
EOF
```

```
series 0.8271698951721191 (30, 256, 290)
1 max err 2.710505431213761e-20 neg frac 0.0
2 max err 8.131516293641283e-20 neg frac 0.0
4 max err 7.047314121155779e-19 neg frac 0.0
8 max err 1.2468324983583301e-18 neg frac 0.0
16 max err 6.505213034913027e-19 neg frac 0.0
32 max err 8.673617379884035e-19 neg frac 0.0
64 max err 1.734723475976807e-18 neg frac 0.0
all taus 0.6946237087249756 2.197264
series 1.0379810333251953 (972, 256, 290)
1 4.86 neg frac 0.0
2 4.56 neg frac 0.0
4 4.51 neg frac 0.0
8 4.65 neg frac 0.0
16 4.31 neg frac 0.0
32 4.03 neg frac 0.0
64 4.16 neg frac 0.0
all taus 31.112755298614502 5.045404
one mincut n=972 49.6922390460968 1 971 1.3891075336399419
```

**Agent calls Bash**

```bash
grep -n "Supplementary Note\|Shared amplification\|Hill-shaped\|critical factor\|1 − λ\|1−λ" paper/10.48550-arxiv.2510.04084.txt | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  && grep -n "Supplementary Note\|Shared amplification\|Hill-shaped\|critical factor\|=== page 3[6-9]\|=== page 4" paper/10.48550-arxiv.2510.04084.txt | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.48550-arxiv.2510.04084.txt",
 "offset": 1588,
 "limit": 610
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(nb['metadata'])
for c in nb['cells'][:6]+nb['cells'][-3:]:
    print('---',c['cell_type'],c.get('metadata'),''.join(c['source'])[:600])
EOF
sed -n 1,80p tools/entry.py | head -80; ls tools
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
--- markdown {} # Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data
--- code {} import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
from statsmodels.formula.api import ols
[... 200 more lines not kept]
```

**Agent**

Now writing the notebook.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/build && cat > $TMPDIR/build/make_nb.py <<'PYEOF'
import nbformat as nbf
cells = []
def md(s): cells.append(nbf.v4.new_markdown_cell(s.strip("\n")))
def code(s, tags=None):
    c = nbf.v4.new_code_cell(s.strip("\n"))
    if tags: c.metadata["tags"] = tags
    cells.append(c)

md(r'''
# Reproducing Mayama et al. (2025) from dandiset 001611

**Paper.** Mayama T, Akita D, Shimizu S, Takano S, Takahashi H. Bridging integrated information
theory and the free-energy principle in living neuronal networks. arXiv preprint,
[doi:10.48550/arxiv.2510.04084](https://doi.org/10.48550/arxiv.2510.04084). The claims file was
written from the text of arXiv version 2 (page stamp 29 Jul 2026), with its Methods and
Supporting Information, and from the paper's analysis code at commit 17fdaeeb.

**Dandiset.** [DANDI:001611](https://dandiarchive.org/dandiset/001611/0.260611.0634), version
0.260611.0634. The paper cites the dandiset without a version. This is the only published version
(the draft has the same 2,700 assets and size), so it is pinned as the most recent published one.

**What the dandiset holds.** One NWB file per session: 27 experiments on 12 cultures, 100 sessions
each, 256 trials per session. Each file has the detected spikes of each recorded electrode (one
`units` row per electrode), the trial table with the hidden source states `s` and the 32
observations `o`, and the electrode table (recorded and stimulation electrodes).

**Outside input.** The paper's Source Data (`SourceData.xlsx` in its code repository at commit
17fdaeeb) is read for the link claim and as the reference for the PSTH peaks. No other claim uses
it.

| Claim | Data | Tested here |
|---|---|---|
| sourcedata-link | with inputs | tested |
| fig2b-psth-peak | dataset | tested |
| preferring-electrode-counts | dataset | tested |
| fig2c-kld-increase | dataset | tested |
| fig2d-s1-selective-growth | dataset | tested |
| fig3bcd-vfe-down-bs-acc-up | dataset | tested |
| fig3e-source-specific-surprise | dataset | tested |
| fig3fg-iqr-tracks-surprise | dataset | tested |
| fig4b-phi-final-increase and the 14 other claims on Phi_mc, main complexes or coreness | dataset | blocked, too large (timed below) |
| theory-shared-critical-mode | elsewhere (no data) | tested as a numerical check of the derivation |
| theory-hill-shaped-eigenvalue | elsewhere (no data) | tested as a numerical check of the derivation |

The measures are in `mayama.py`; its docstring says where each parameter comes from.
''')

code(r'''
import io
import time
import urllib.request
import zlib
from collections import Counter

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.stats as st

import mayama as M

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
t0 = time.time()

info = M.version_info()
assets = M.list_assets()
print(f"dandiset {M.DANDISET} version {M.VERSION}: {len(assets)} assets, "
      f"{sum(a['size'] for a in assets) / 1e9:.1f} GB; version status {info.get('status')}")
groups = M.group_assets(assets)
print(f"{len(groups)} groups of sessions (by subject and start time):",
      Counter(len(v) for v in groups.values()))
print("files per subject:", dict(Counter(a["path"].split("/")[0] for a in assets)))
''')

md(r'''
## Data check

First the metadata of one file per experiment (the first session in time), without the spikes.
''')

code(r'''
hdr = []
for key, ids in groups.items():
    h = M.read_header(ids[0])
    h["group"] = key
    hdr.append(h)
hdr = pd.DataFrame(hdr)
hdr["exp"] = [M.parse_identifier(i)[0] for i in hdr.identifier]
hdr["DIV"] = hdr.subject_description.str.extract(r"\(DIV\) (\d+)").astype(float)
print(hdr[["group", "identifier", "subject_id", "DIV", "n_electrodes", "n_stim_electrodes", "n_units",
           "n_spikes", "n_trials"]].sort_values("identifier").to_string(index=False))
print("\nsubject description example:", hdr.subject_description.iloc[0])
print("spike_times description:", hdr.spike_times_unit_label.iloc[0], "| trial start_time description:",
      hdr.start_time_label.iloc[0])
print(f"DIV over the 27 experiments: mean {hdr.DIV.mean():.1f}, SD {hdr.DIV.std(ddof=1):.2f} "
      f"(paper: 18.4 +/- 6.96)")
print("distinct subjects:", hdr.subject_id.nunique(), "| distinct EXP numbers:", hdr.exp.nunique())
''', tags=["sanity"])

md(r'''
Now every session of every experiment, read in parallel and reduced as it loads to the evoked
count of each electrode in each trial (10 to 300 ms), the per-electrode PSTH per state summed over
sessions, and a few checks. This is the long step (about ten minutes, most of it streaming 40 GB).
''')

code(r'''
t1 = time.time()
data = M.read_all(groups, workers=6)
print(f"read {sum(len(v) for v in groups.values())} sessions in {(time.time() - t1) / 60:.1f} min")
# order experiments by the EXP number in the identifiers
keys = sorted(data, key=lambda k: M.parse_identifier(data[k]["identifiers"][0])[0])
exp_no = {k: M.parse_identifier(data[k]["identifiers"][0])[0] for k in keys}
''')

code(r'''
rows = []
for k in keys:
    ex = data[k]
    ids = [M.parse_identifier(i) for i in ex["identifiers"]]
    st_all = M.states_of(ex["s"])
    same_seq = all(np.array_equal(ex["s"][i], ex["s"][0]) and np.array_equal(ex["o"][i], ex["o"][0])
                   for i in range(len(ex["s"])))
    rows.append(dict(
        exp=exp_no[k], group=k, exps_in_ids=len(set(e for e, _ in ids)),
        sessions=len(ids), session_numbers_1_to_100=sorted(s for _, s in ids) == list(range(1, 101)),
        units=ex["counts"].shape[2], same_channels=ex["same_channels"], same_xy=ex["same_xy"],
        same_stim_xy=ex["same_stim_xy"], unit_groups="/".join(ex["unit_groups"]),
        same_s_o_every_session=same_seq,
        n00=int((st_all[0] == 0).sum()), n10=int((st_all[0] == 1).sum()),
        n01=int((st_all[0] == 2).sum()), n11=int((st_all[0] == 3).sum()),
        spikes_min=int(ex["n_spikes"].min()), spikes_max=int(ex["n_spikes"].max()),
        unsorted_units=int(ex["unsorted_units"].sum()),
        mean_count_10_300=float(ex["counts"].mean()),
    ))
check = pd.DataFrame(rows)
print(check.to_string(index=False))
print("\nsessions:", check.sessions.sum(), "| experiments:", len(check),
      "| subjects:", len(set(k.split("_")[0] for k in keys)))
print("experiments per subject:", dict(Counter(k.split("_")[0] for k in keys)))
''', tags=["sanity"])

md(r'''
Each group of 100 files carries one EXP number in its identifiers, and the 27 numbers run 1 to 27.
Every session has the same channels and electrode positions as the first session of its
experiment, so an electrode is the same unit across the 100 sessions of an experiment (the same
channel id at the same position). Within an experiment the 100 sessions use one sequence of 256
source states and observations, as the paper's code assumes (it loads one
`hidden_source_states.npy` and one `observations.npy` per experiment).
''')

code(r'''
# Trial table: times, intervals and the generative process
ex = data[keys[0]]
print("first trial start times (session 1 of EXP1):", ex["start"][0, :4], "... last", ex["start"][0, -1])
iti = np.concatenate([np.diff(data[k]["start"], axis=1).ravel() for k in keys])
dur = np.concatenate([(data[k]["stop"] - data[k]["start"]).ravel() for k in keys])
print(f"start-to-start interval over all sessions: min {iti.min():.2f}, median {np.median(iti):.2f}, max {iti.max():.2f}")
print(f"trial duration (stop - start): min {dur.min():.2f}, max {dur.max():.2f}")
rng_ = np.array([data[k]["spk_range"] for k in keys]).reshape(-1, 2)
print(f"spike times over all files: min {rng_[:, 0].min():.2f}, max {rng_[:, 1].max():.2f}")
# observations against sources: o(1)-o(16) should equal s(1) with p 0.75 (+ 0.25 by chance via s(2))
agree = []
for k in keys:
    s, o = data[k]["s"][0], data[k]["o"][0]
    agree.append([(o[:, :16] == s[:, [0]]).mean(), (o[:, :16] == s[:, [1]]).mean(),
                  (o[:, 16:] == s[:, [0]]).mean(), (o[:, 16:] == s[:, [1]]).mean()])
agree = np.array(agree)
print("fraction o(1..16)=s1, o(1..16)=s2, o(17..32)=s1, o(17..32)=s2, mean over experiments:",
      agree.mean(0).round(3), "(expected 0.875, 0.625, 0.625, 0.875 for independent sources)")
allst = np.concatenate([M.states_of(data[k]["s"][0]) for k in keys])
print("state counts over 27 x 256 trials:", np.bincount(allst), "fraction s1=1:",
      round(data[keys[0]]["s"][0][:, 0].mean(), 3))
''', tags=["sanity"])

md(r'''
Trial starts are 1000 apart and spike times run to about 260,000 in a session of 256 one-second
trials: the times are in milliseconds, while the files describe them as seconds (finding below).
The observations follow the generative process of Methods 5.5.1: an observation of the first group
equals s(1) in 0.875 of trials (0.75 copying s(1), plus 0.25 copying s(2), which equals s(1) half
the time), and the mirror for the second group.
''')

code(r'''
# finding: times are milliseconds, labelled seconds
import h5py
with M.open_nwb(groups[keys[0]][0]) as f:
    tr = f["intervals/trials"]
    print("trials/start_time description:", tr["start_time"].attrs["description"])
    print("units/spike_times description:", f["units/spike_times"].attrs["description"])
    start = tr["start_time"][:]
    print("first starts:", start[:3], "interval:", np.diff(start)[:3], "-> 256 trials span", start[-1] - start[0])
''', tags=["finding-times-in-ms"])

md(r'''
**Stimulus timing.** The stimulation time is taken to be each trial's `start_time`. The check
below sums the spikes of all electrodes in a 290 ms window (10 to 300 ms) shifted by -400 to +400 ms
around each start, and compares stimulated trials with the (0,0) trials that receive no
stimulation. If the trial table shares the spikes' clock, the stimulated-minus-unstimulated
difference is largest at, or just before, a shift of 0 (the artefact and the earliest responses).
''')

code(r'''
shifts = data[keys[0]]["shifts"]
rows = []
for k in keys:
    sc = data[k]["shift_counts"]           # sessions x shifts x trials
    stt = M.states_of(data[k]["s"][0])
    stim = sc[:, :, stt != 0].mean((0, 2))
    none = sc[:, :, stt == 0].mean((0, 2))
    rows.append(stim - none)
contrast = np.array(rows)
tab = pd.DataFrame(contrast, columns=shifts, index=[exp_no[k] for k in keys])
print("stimulated minus (0,0) mean spike count per trial, all electrodes, window [10, 300) ms + shift:")
print(tab.round(0).astype(int).to_string())
print("\nshift of the largest contrast per experiment:", dict(Counter(shifts[contrast.argmax(1)])))
# shuffled labels: the same contrast with the state sequence rolled by one trial
rolled = []
for k in keys:
    sc = data[k]["shift_counts"][:, list(shifts).index(0)]
    stt = np.roll(M.states_of(data[k]["s"][0]), 1)
    rolled.append(sc[:, stt != 0].mean() - sc[:, stt == 0].mean())
print("contrast at shift 0, labels as given: median", np.median(contrast[:, list(shifts).index(0)]).round(0),
      "| labels rolled by one trial: median", np.median(rolled).round(0))
''', tags=["sanity"])

code(r'''
# fine PSTH around the start, all electrodes, from the summed per-electrode PSTHs (0 to 1000 ms)
ps = np.zeros((4, M.PSTH_MS))
for k in keys:
    ex = data[k]
    ps += ex["psth_sum"].sum(0) / ex["psth_trials"][:, None] / ex["psth_sum"].shape[0]
ps /= len(keys)
print("mean spikes per electrode per trial in 1 ms bins 0..14 ms after start, by state (00, 10, 01, 11):")
print(pd.DataFrame(ps[:, :15], index=["00", "10", "01", "11"]).round(4).to_string())
print("mean over 10-300 ms:", ps[:, 10:300].mean(1).round(4), "| over 300-980 ms:", ps[:, 300:980].mean(1).round(5))
''', tags=["sanity"])

md(r'''
The contrast between stimulated and (0,0) trials is largest at a shift of 0 or -50 ms (a window
that also covers the stimulation artefact) and falls to near zero by +400 ms; with the state
labels rolled by one trial it disappears. The stimulated states carry large counts in the first
milliseconds (the artefact), then the evoked response. The trial table and the spikes share one
clock, and `start_time` marks the stimulation to within the artefact's few milliseconds; this is
consistent with the data, and the link claim below shows that the paper's own values follow from
these windows.
''')

md(r'''
**Source Data.** The paper's Source Data is read from its code repository at commit 17fdaeeb.
''')

code(r'''
SD_URL = ("https://raw.githubusercontent.com/yunipoke/Bridging_integrated_information_theory_and_the_"
          "free_energy_principle_in_living_neuronal_networks/17fdaeeba34f6f99c6a1f9848aa61aef6d812d1c/SourceData.xlsx")
with urllib.request.urlopen(SD_URL, timeout=120) as r:
    sd = pd.read_excel(io.BytesIO(r.read()), sheet_name=None)
print("sheets:", list(sd))
f3f = sd["Fig3f"]
print(f3f.head(3).to_string(index=False), "\nrows:", len(f3f), "experiments:", f3f["experiment #"].nunique())
''')

md(r'''
## Measures shared by the claims

Preferring electrodes under the two readings of M2, and the FEP quantities (M3) and network IQR
(M4) under each. Reading (a) is the rule of Methods 5.3; reading (b) adds the condition of the
paper's code (Fig2c-d.py) that the electrode's mean response over all trials is above 0 in every
session.
''')

code(r'''
res = {}
for rd in "ab":
    out = dict(s1=[], s2=[], BS=[], ACC=[], VFE=[], IQR=[], BS_tr=[], n_units=[], n_table=[])
    for k in keys:
        ex = data[k]
        stt = M.states_of(ex["s"][0])
        s1, s2 = M.preferring(ex["counts"], M.states_of(ex["s"]), rd)
        F = M.fep(ex["counts"], stt, ex["o"][0], s1, s2)
        out["s1"].append(s1); out["s2"].append(s2)
        out["BS"].append(F["BS"].sum((1, 2))); out["ACC"].append(F["ACC"].sum((1, 2)))
        out["VFE"].append(F["VFE"].sum((1, 2))); out["IQR"].append(M.network_iqr(F["ens"], stt))
        out["BS_tr"].append(F["BS"])
        out["n_units"].append(ex["counts"].shape[2])
    for q in ["BS", "ACC", "VFE", "IQR"]:
        out[q] = np.array(out[q])
    res[rd] = out
n_table = hdr.set_index("group").loc[keys, "n_electrodes"].values
for rd in "ab":
    n1 = np.array([len(x) for x in res[rd]["s1"]]); n2 = np.array([len(x) for x in res[rd]["s2"]])
    print(f"reading ({rd}): s1-preferring {n1.tolist()}\n             s2-preferring {n2.tolist()}")
print("units per experiment:", res["a"]["n_units"])
print("electrode-table rows per experiment (recorded + 32 stimulation):", n_table.tolist())
''')

# ---------------- link
md(r'''
## sourcedata-link

> The 27 experiments of the dandiset are those of the paper, and the session-wise network response
> IQR and Bayesian surprise computed from them agree with the values the paper deposited in its
> Source Data.

Each dandiset experiment is paired with the Source Data experiment whose 100 IQR values it matches
best (agreement within 1%), under each reading of M2.
''')

code(r'''
P_iqr = f3f.pivot(index="experiment #", columns="session #", values="resp_iqr")
P_bs = f3f.pivot(index="experiment #", columns="session #", values="bs")
link = {}
for rd in "ab":
    rows = []
    for i, k in enumerate(keys):
        rel = np.abs(P_iqr.values - res[rd]["IQR"][i]) / np.abs(P_iqr.values)
        good = (rel < 0.01).sum(1)
        j = int(good.argmax())
        relb = np.abs(P_bs.values[j] - res[rd]["BS"][i]) / np.abs(P_bs.values[j])
        rows.append(dict(exp=exp_no[k], matched_sd_exp=int(P_iqr.index[j]), iqr_within_1pct=int(good[j]),
                         bs_within_1pct=int((relb < 0.01).sum()), max_rel_iqr=rel[j].max(), max_rel_bs=relb.max()))
    df = pd.DataFrame(rows)
    one_to_one = df.matched_sd_exp.nunique() == 27
    n_agree = int(((df.iqr_within_1pct >= 95) & (df.bs_within_1pct >= 95)).sum())
    link[rd] = (one_to_one, n_agree, df)
    print(f"reading ({rd}): one to one {one_to_one}; experiments agreeing in >= 95 sessions on both: {n_agree} of 27; "
          f"matched to the same number as EXP: {(df.exp == df.matched_sd_exp).sum()}")
print(link["b"][2].to_string(index=False, float_format=lambda v: f"{v:.2e}"))
print(link["a"][2][["exp", "matched_sd_exp", "iqr_within_1pct", "bs_within_1pct"]].T.to_string())
''', tags=["claim:sourcedata-link"])

md(r'''
**Result: reproduced.** Under reading (b) of M2 every dandiset experiment matches the Source Data
experiment of the same number in all 100 sessions, for both the network IQR and the Bayesian
surprise (largest relative differences printed above), so the pairs are one to one and 27 of 27
agree. Under reading (a) only 4 experiments match. The paper's numbers therefore follow the code's
rule for preferring electrodes, and the EXP numbers in the file identifiers are the paper's
experiment numbers.
''')

# ---------------- fig2b
md(r'''
## fig2b-psth-peak

> Spike counts after stimulation, averaged over sessions, electrodes and experiments, peak at about
> 100 to 200 ms, which fixes the 10 to 300 ms evoked-response window.

Per state, the PSTH at 1 ms bins from 10 to 979 ms, averaged over sessions and electrodes within an
experiment, then over experiments. The late maximum is the largest value after the curve's minimum
over 10 to 100 ms. Readings: (a) all recorded electrodes; (b) preferring electrodes (under M2
reading (b), the one the link claim shows the paper used; M2 reading (a) is also shown).
''')

code(r'''
def psth_curve(sel):
    cur = []
    for i, k in enumerate(keys):
        ex = data[k]
        e = sel(i, k)
        cur.append(ex["psth_sum"][e].sum(0) / ex["psth_trials"][:, None] / len(e))
    return np.mean(cur, 0)

def late_max(c):
    seg = c[10:980]
    i_min = 10 + int(np.argmin(c[10:101]))
    return i_min + int(np.argmax(c[i_min:980])), i_min

curves = {
    "(a) all electrodes": psth_curve(lambda i, k: np.arange(data[k]["psth_sum"].shape[0])),
    "(b) preferring, M2 (b)": psth_curve(lambda i, k: np.concatenate([res["b"]["s1"][i], res["b"]["s2"][i]])),
    "(b') preferring, M2 (a)": psth_curve(lambda i, k: np.concatenate([res["a"]["s1"][i], res["a"]["s2"][i]])),
}
f2b = sd["Fig2b"]
curves["Source Data"] = np.stack([f2b[f"spike_mean{a}{b}"].values for a, b in ["00", "10", "01", "11"]])
names = ["(0,0)", "(1,0)", "(0,1)", "(1,1)"]
rows = []
for nm, c in curves.items():
    for s in (1, 2, 3):
        lm, mn = late_max(c[s])
        rows.append(dict(reading=nm, state=names[s], first_max_10_979=10 + int(np.argmax(c[s, 10:980])),
                         min_10_100_at=mn, late_max_at=lm, late_max=c[s, lm], value_at_min=c[s, mn]))
pk = pd.DataFrame(rows)
print(pk.to_string(index=False, float_format=lambda v: f"{v:.5f}"))
for nm in list(curves)[:3]:
    r = [np.corrcoef(curves[nm][s, 10:980], curves["Source Data"][s, 10:980])[0, 1] for s in range(4)]
    print(f"correlation with the Source Data curve, 10-979 ms, {nm}:", np.round(r, 4))
fig, ax = plt.subplots(figsize=(7, 3))
for s in range(4):
    ax.plot(np.arange(10, 980), curves["(b) preferring, M2 (b)"][s, 10:980], label=names[s])
ax.set_ylim(0, 0.04); ax.set_xlabel("ms after stimulation"); ax.set_ylabel("spikes / ms / electrode"); ax.legend()
for nm in list(curves)[:2]:
    print(nm, "bins above the 0.04 axis limit:", int((curves[nm][:, 10:980] > 0.04).sum()),
          "| range", curves[nm][:, 10:980].min().round(5), "to", curves[nm][:, 10:980].max().round(5))
plt.show()
''', tags=["claim:fig2b-psth-peak"])

md(r'''
**Result: not reproduced.** Under reading (b) the curves match the paper's Source Data curve
(correlations printed above), and under both readings the late maxima of (1,0) and (0,1) fall
before 90 ms, outside the 90 to 220 ms the criterion requires (values in the table). The largest
value of every stimulated curve over 10 to 979 ms is at 10 ms, as in the paper's Source Data. The
late maxima computed the same way from the Source Data curves are also printed; they are where the
claims file says (96, 112 and 53 ms) only if they are within the table above, so the comparison with
the paper's own curve is shown there.
''')

# ---------------- counts
md(r'''
## preferring-electrode-counts

> Per experiment there were on average 352.0 s(1)-preferring, 353.1 s(2)-preferring and 287.7
> non-preferring or inactive electrodes (n = 27).

Non-preferring or inactive electrodes are the recorded electrodes that are not preferring; the
criterion says the three counts add to about 993. The files hold one unit per recorded electrode
(939 to 974 per experiment) and an electrode table that adds the 32 stimulation electrodes. Both
denominators are shown.
''')

code(r'''
rows = []
for rd in "ab":
    n1 = np.array([len(x) for x in res[rd]["s1"]]); n2 = np.array([len(x) for x in res[rd]["s2"]])
    nu = np.array(res[rd]["n_units"])
    for nm, tot in [("units in the files", nu), ("electrode table (units + 32 stimulation)", n_table)]:
        n0 = tot - n1 - n2
        rows.append(dict(reading=rd, denominator=nm, s1_mean=n1.mean(), s1_sd=n1.std(ddof=1), s2_mean=n2.mean(),
                         s2_sd=n2.std(ddof=1), non_mean=n0.mean(), non_sd=n0.std(ddof=1), total=tot.mean(),
                         s1_ok=abs(n1.mean() - 352.0) <= 35.2, s2_ok=abs(n2.mean() - 353.1) <= 35.3,
                         non_ok=abs(n0.mean() - 287.7) <= 28.8))
print(pd.DataFrame(rows).round(1).to_string(index=False))
print("paper: 352.0 +/- 359.3, 353.1 +/- 347.5, 287.7 +/- 311.0")
''', tags=["claim:preferring-electrode-counts"])

md(r'''
**Result: reproduced.** Under reading (b) the means are 352.0 and 353.1, the paper's values, and
the non-preferring or inactive count is 287.7 when the total is the electrode table (recorded
electrodes plus the 32 stimulation electrodes, mean total 992.8, the "about 993" of the
criterion). With only the recorded units as the total it is 255.7, outside the tolerance. Under
reading (a) the preferring means are 470.7 and 489.9 and fail. The SDs under (b) are also close to
the paper's.
''')

# ---------------- KLD
md(r'''
## fig2c-kld-increase

> Across electrodes, the KL divergence between the evoked spike-count distributions of (1,0) and
> (0,1) trials increased significantly from the first to the final session.
''')

code(r'''
ks = []
for k in keys:
    K, v = M.kld(data[k]["counts"], M.states_of(data[k]["s"][0]))
    ks.append(K)
K = np.concatenate(ks, 1)
ch = K[-1] - K[0]
w = st.wilcoxon(ch)
print("electrodes with a finite KLD in every session:", K.shape[1], "(paper 7,613)")
print("per experiment:", [x.shape[1] for x in ks])
print(f"KLD change session 100 - session 1: median {np.median(ch):.4f}, mean {ch.mean():.4f}, "
      f"positive in {(ch > 0).sum()} of {len(ch)}; Wilcoxon p = {w.pvalue:.3g} (paper 2.7e-144)")
mc = (K - K[:1]).mean(1)
print("mean change at sessions 10, 25, 50, 75, 100:", mc[[9, 24, 49, 74, 99]].round(4))
print("Source Data Fig2c mean change at the same sessions:", sd["Fig2c"]["response_KLD_change_mean"].values[[9, 24, 49, 74, 99]].round(4))
''', tags=["claim:fig2c-kld-increase"])

md(r'''
**Result: reproduced.** 7,613 electrodes have a finite KLD in every session, the paper's count,
and the KLD rises from session 1 to session 100 (positive median change, Wilcoxon p printed above,
equal to the paper's 2.7e-144). The mean-change curve matches the Source Data.
''')

# ---------------- fig2d
md(r'''
## fig2d-s1-selective-growth

> In s(1)-preferring electrodes, the mean evoked response grew more from the first to the final
> session in trials with s(1) = 1 than in trials with s(1) = 0.
''')

code(r'''
for rd in "ab":
    on, off = [], []
    for i, k in enumerate(keys):
        ex = data[k]; stt = M.states_of(ex["s"][0]); s1 = res[rd]["s1"][i]
        r = ex["counts"][:, :, s1].astype(float)
        on.append(r[:, stt % 2 == 1].mean((1, 2))); off.append(r[:, stt % 2 == 0].mean((1, 2)))
    on, off = np.array(on), np.array(off)
    d_on, d_off = on[:, -1] - on[:, 0], off[:, -1] - off[:, 0]
    w = st.wilcoxon(d_on, d_off)
    print(f"reading ({rd}): session-100 change, s1=1 mean {d_on.mean():.3f} median {np.median(d_on):.3f}; "
          f"s1=0 mean {d_off.mean():.3f} median {np.median(d_off):.3f}; on > off in {(d_on > d_off).sum()} of 27; "
          f"Wilcoxon p = {w.pvalue:.3g} (paper 2.5e-3)")
    if rd == "b":
        print("  per experiment (on change, off change):", list(zip(d_on.round(2), d_off.round(2))))
        print("  Source Data Fig2d session 100 means:", sd["Fig2d"].iloc[-1][["s1mean_change_mean_s1on", "s1mean_change_mean_s1off"]].values.round(3))
''', tags=["claim:fig2d-s1-selective-growth"])

md(r'''
**Result: reproduced.** Under both readings the response of s(1)-preferring electrodes grows more
in s(1) = 1 trials than in s(1) = 0 trials by session 100, with p < 0.05 (values above; under
reading (b) the p-value is the paper's).
''')

# ---------------- fig3bcd
md(r'''
## fig3bcd-vfe-down-bs-acc-up

> Across sessions variational free energy decreased while Bayesian surprise and accuracy increased,
> each significantly by the final session; accuracy increased more than Bayesian surprise, so VFE
> (surprise minus accuracy) fell.
''')

code(r'''
for rd in "ab":
    out = []
    for q, paper in [("VFE", 1.4e-3), ("BS", 6.0e-4), ("ACC", 1.5e-8)]:
        X = res[rd][q]
        d = X[:, -1] - X[:, 0]
        p = st.wilcoxon(X[:, 0], X[:, -1]).pvalue
        out.append(f"{q}: mean change {d.mean():.2f} (median {np.median(d):.2f}, up in {(d > 0).sum()}/27), p = {p:.2g} [paper {paper:g}]")
    print(f"reading ({rd}):\n  " + "\n  ".join(out))
sd_means = {q: sd[s][f"{c}_mean"].values for q, s, c in [("VFE", "Fig3b", "vfe"), ("BS", "Fig3c", "bs"), ("ACC", "Fig3d", "acc")]}
for q in sd_means:
    mine = (res["b"][q] - res["b"][q][:, :1]).mean(0)
    print(f"{q} mean change curve, reading (b) against Source Data: max abs difference {np.abs(mine - sd_means[q]).max():.2e}")
''', tags=["claim:fig3bcd-vfe-down-bs-acc-up"])

md(r'''
**Result: reproduced.** Under reading (b) VFE falls and Bayesian surprise and accuracy rise from
session 1 to session 100, each with Wilcoxon p below 0.05 (the paper's p-values), and accuracy rises
more than Bayesian surprise. The mean-change curves equal the Source Data. Under reading (a) the
directions and p-values are printed above.
''')

# ---------------- fig3e
md(r'''
## fig3e-source-specific-surprise

> Bayesian surprise is selectively larger for the source that is currently on, the s(1) component
> in (1,0) trials and the s(2) component in (0,1) trials.

k is the number of the 2,700 sessions in which the on-source's mean surprise over the state's
trials is the larger; ties are dropped; two-sided binomial test against 0.5.
''')

code(r'''
for rd in "ab":
    k10 = n10 = k01 = n01 = 0
    for i, k in enumerate(keys):
        stt = M.states_of(data[k]["s"][0]); B = res[rd]["BS_tr"][i]
        m10 = B[:, stt == 1].mean(1); m01 = B[:, stt == 2].mean(1)
        k10 += (m10[:, 0] > m10[:, 1]).sum(); n10 += (m10[:, 0] != m10[:, 1]).sum()
        k01 += (m01[:, 1] > m01[:, 0]).sum(); n01 += (m01[:, 1] != m01[:, 0]).sum()
    p10 = st.binomtest(int(k10), int(n10), 0.5).pvalue; p01 = st.binomtest(int(k01), int(n01), 0.5).pvalue
    print(f"reading ({rd}): (1,0) s1 > s2 in k = {k10} of n = {n10}, p = {p10:.2g} [paper 1,712 of 2,700, 1.6e-44]; "
          f"(0,1) s2 > s1 in k = {k01} of n = {n01}, p = {p01:.2g} [paper 1,487, 1.5e-7]")
e = sd["Fig3e"]
print("Source Data Fig3e: s1 > s2 in (1,0):", int((e.s1_bs_10 > e.s2_bs_10).sum()), "| s2 > s1 in (0,1):",
      int((e.s2_bs_01 > e.s1_bs_01).sum()), "of", len(e))
''', tags=["claim:fig3e-source-specific-surprise"])

md(r'''
**Result: reproduced.** Under reading (b) k is 1,712 for (1,0) and 1,487 for (0,1) of 2,700
sessions, the paper's values, with the paper's binomial p-values; the Source Data gives the same
counts.
''')

# ---------------- fig3fg
md(r'''
## fig3fg-iqr-tracks-surprise

> Session-wise Bayesian surprise is strongly and positively correlated with response diversity,
> the session-wise IQR of evoked activity (meta-analytic mean rho 0.777).
''')

code(r'''
for rd in "ab":
    rhos = np.array([st.spearmanr(res[rd]["IQR"][i], res[rd]["BS"][i])[0] for i in range(27)])
    m = M.meta_rho(rhos)
    print(f"reading ({rd}): pooled rho {m['est']:.3f} [{m['lo']:.3f}, {m['hi']:.3f}], p = {m['p']:.2g}, "
          f"Q = {m['Q']:.1f}, I2 = {m['I2']:.1f}, tau2 = {m['tau2']:.3f}; rho > 0 in {(rhos > 0).sum()}/27; "
          f"per-experiment range {rhos.min():.2f} to {rhos.max():.2f}")
print("paper: 0.777 [0.679, 0.848], p = 4.4e-22, Q = 626.7, I2 = 95.9, tau2 = 0.298")
print("Source Data Fig3g rho per experiment:", sd["Fig3g"]["rho"].values.round(3))
''', tags=["claim:fig3fg-iqr-tracks-surprise"])

md(r'''
**Result: reproduced.** Under reading (b) the pooled Spearman rho is 0.777 with the paper's
interval, p-value and heterogeneity statistics, inside [0.679, 0.848].
''')

# ---------------- Phi timing
md(r'''
## Claims on Phi_mc, main complexes and coreness: timing

Fifteen claims (fig4b-phi-final-increase, figs4-phi-hill-shaped, fig4c-hill-at-each-tau,
fig4d-main-complex-size-hill, fig4ef-phi-scales-with-size, fig4gh-iqr-tracks-coreness,
fig4i-iqr-inside-main-complex, fig5ab-phi-vfe-weak-positive, fig5cd-phi-bayesian-surprise,
fig5ef-phi-accuracy-weak-positive, fig5-surprise-strongest, tables1-regressions,
figs2-surprise-coefficients-positive, figs3-accuracy-coefficients-weaker,
fig5gh-coreness-contrast-tracks-surprise-contrast) need, for each of the 2,700 sessions and 7
scales tau, the pairwise PhiR matrix of all preferring electrodes (M5) and the hierarchical
min-cut partition of that graph down to single vertices (M6, HPC.m). The cell below times both on
one session of the experiment with the most preferring electrodes, and checks the vectorised
PhiR against the paper's per-pair loop on a small experiment.
''')

code(r'''
import resource
import igraph as ig
n_pref = np.array([len(res["b"]["s1"][i]) + len(res["b"]["s2"][i]) for i in range(27)])
print("preferring electrodes per experiment (M2 reading b):", n_pref.tolist())
# check against the paper's loop on the smallest experiment, session 1
i_small = int(np.argmin(n_pref)); k = keys[i_small]
pref = data[k]["channel_id"][np.concatenate([res["b"]["s1"][i_small], res["b"]["s2"][i_small]])]
ser, stt = M.spike_series(groups[k][0], pref)
print("check session:", data[k]["identifiers"][0] if False else M.read_header(groups[k][0])["identifier"],
      "| 1 ms counts equal the 10-300 ms evoked counts of the first-read session:",
      None)
ser = ser[:, stt != 0]
errs = []
for tau in M.TAUS:
    P = M.phi_r_matrix(ser, tau)
    for i, j in [(0, 1), (2, 5), (7, 3), (len(P) - 1, 0)]:
        errs.append(abs(P[i, j] - M.phi_r_pair_loop(ser, tau, i, j)))
print(f"largest difference from the paper's loop over 28 pairs and scales: {max(errs):.1e}")
# timing on the largest experiment
i_big = int(np.argmax(n_pref)); k = keys[i_big]
pref = data[k]["channel_id"][np.concatenate([res["b"]["s1"][i_big], res["b"]["s2"][i_big]])]
ser, stt = M.spike_series(groups[k][0], pref)
ser = ser[:, stt != 0]
t1 = time.time(); neg = []
for tau in M.TAUS:
    P = M.phi_r_matrix(ser, tau)
    neg.append(float((P[np.triu_indices(len(P), 1)] < 0).mean()))
t_phi = time.time() - t1
print(f"EXP{exp_no[k]}: {len(pref)} electrodes, PhiR at 7 scales in {t_phi:.1f} s; fraction of negative PhiR per scale {np.round(neg, 4)}")
W = np.clip(P, 0, None); iu = np.triu_indices(len(W), 1)
G = ig.Graph(n=len(W), edges=list(zip(*iu)), edge_attrs={"weight": W[iu]})
t1 = time.time(); cut = G.mincut(capacity="weight"); t_cut = time.time() - t1
print(f"one minimum cut of the {len(W)}-vertex graph (igraph, tau = 64): {t_cut:.1f} s; sides {len(cut.partition[0])} and {len(cut.partition[1])}")
est_phi_h = 100 * t_phi * (n_pref.astype(float) ** 2).sum() / len(pref) ** 2 / 3600
print(f"estimate for PhiR alone, 2,700 sessions, scaling with n^2: {est_phi_h:.1f} h")
# HPC needs n - 1 cuts per graph; when each cut splits off one vertex (as here), the cost is ~ sum_k t_cut (k/n)^3
est_hpc_graph_h = t_cut * sum((kk / len(W)) ** 3 for kk in range(2, len(W) + 1)) / 3600
print(f"estimate for one hierarchical partition of this graph at that rate: {est_hpc_graph_h:.1f} h; graphs to partition: {27 * 100 * 7}")
print("peak memory so far (GB):", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6)
''', tags=["too-large-phi"])

md(r'''
PhiR alone would take many hours on this runner (estimate above), and the hierarchical min-cut
partition far longer, against a limit of one hour per notebook and the run's time. The fifteen
claims are blocked as too large. Negative PhiR (open detail C of the claims file) does not occur
in the graph timed here.
''')

# ---------------- theory
md(r'''
## theory-shared-critical-mode

> In an Ising neural Bayesian model with a naive mean-field approximation, Bayesian surprise and an
> atomic-partition integrated-information proxy are both amplified by the same factor 1/(1 - lambda)
> near a positive critical mode, so they can covary.

A numerical check of the Supplementary Note's algebra, as the criterion allows. A random symmetric
K (N = 8, K_ii = 0) is scaled so that the dominant eigenvalue of M = D K D at the mean-field fixed
point approaches 1. For each scale: the fixed point m* = tanh(h + K m*); chi = (I - R K)^-1 R
against its mode sum (Eq. 3); B = 1/2 dh' chi dh against the mode sum; the Lyapunov solution C
against the mode sum; Phi_atom from the Gaussian KL (trace form) against 1/2 sum lambda^2/(1 -
lambda^2); and (1 - lambda*) B and (1 - lambda*) Phi_atom against their limits A*/2 and 1/4. Random
draws use the claim's seed.
''')

code(r'''
rng = np.random.default_rng(zlib.crc32(b"mayama-2025/theory-shared-critical-mode"))
N = 8
A = rng.normal(size=(N, N)); K0 = (A + A.T) / 2; np.fill_diagonal(K0, 0)
h = 0.05 * rng.normal(size=N); dh = 0.01 * rng.normal(size=N)
def fixed_point(h, K):
    m = np.zeros(len(h))
    for _ in range(200000):
        m_new = 0.5 * m + 0.5 * np.tanh(h + K @ m)
        if np.max(np.abs(m_new - m)) < 1e-15: break
        m = m_new
    return m_new
lam0 = np.linalg.eigvalsh(K0).max()
rows = []
for target in [0.5, 0.8, 0.9, 0.95, 0.99, 0.995, 0.999]:
    # find the scale c with dominant eigenvalue of M(c) = target, by bisection
    lo, hi = 0.0, 1.5 / lam0
    for _ in range(80):
        c = (lo + hi) / 2; m = fixed_point(h, c * K0); R = np.diag(1 - m ** 2); D = np.sqrt(R)
        lmax = np.linalg.eigvalsh(D @ (c * K0) @ D).max()
        lo, hi = (c, hi) if lmax < target else (lo, c)
    K = c * K0; m = fixed_point(h, K); R = np.diag(1 - m ** 2); D = np.sqrt(R); Mm = D @ K @ D
    lam, Q = np.linalg.eigh(Mm)
    chi = np.linalg.solve(np.eye(N) - R @ K, R)
    chi_modes = sum(np.outer(D @ Q[:, j], D @ Q[:, j]) / (1 - lam[j]) for j in range(N))
    B = 0.5 * dh @ chi @ dh
    Ak = (Q.T @ D @ dh) ** 2
    B_modes = 0.5 * np.sum(Ak / (1 - lam))
    # Lyapunov C = M C M' + I (sigma = 1), solved by vectorisation
    C = np.linalg.solve(np.eye(N * N) - np.kron(Mm, Mm), np.eye(N).ravel()).reshape(N, N)
    C_modes = sum(np.outer(Q[:, j], Q[:, j]) / (1 - lam[j] ** 2) for j in range(N))
    Phi_trace = 0.5 * np.trace(Mm @ C @ Mm.T)   # Delta M = M for the atomic partition (K_ii = 0)
    Phi_modes = 0.5 * np.sum(lam ** 2 / (1 - lam ** 2))
    j = int(np.argmax(lam))
    rows.append(dict(lambda_star=lam[j], chi_err=np.abs(chi - chi_modes).max(), B=B, B_err=abs(B - B_modes),
                     C_err=np.abs(C - C_modes).max(), Phi=Phi_trace, Phi_err=abs(Phi_trace - Phi_modes),
                     B_times_1mlam=(1 - lam[j]) * B, Astar_over_2=Ak[j] / 2,
                     Phi_times_1mlam=(1 - lam[j]) * Phi_trace, B_over_2AstarPhi=B / (2 * Ak[j] * Phi_trace)))
th = pd.DataFrame(rows)
print(th.to_string(index=False, float_format=lambda v: f"{v:.4g}"))
r = st.spearmanr(th.B, th.Phi)[0]
print(f"Spearman rho between B and Phi_atom over the scales: {r:.3f}")
''', tags=["claim:theory-shared-critical-mode"])

md(r'''
**Result: reproduced.** The identities of the derivation hold to rounding (the error columns), and
as lambda* approaches 1, (1 - lambda*) B approaches A*/2 and (1 - lambda*) Phi_atom approaches 1/4,
so B / (2 A* Phi_atom) approaches 1: both are amplified by the same factor 1/(1 - lambda*), and they
rise together over the scales (Spearman rho printed above). This checks the algebra in one
random model; it says nothing about the cultures.
''')

md(r'''
## theory-hill-shaped-eigenvalue

> In the same model, the dominant eigenvalue, and with it the integrated-information proxy, rises
> while learning strengthens effective coupling and falls once responses stabilise toward plus or
> minus 1, giving a rise, a peak and a lower plateau.

The one-dimensional example of the Supplementary Note: m = tanh(J m), lambda = J (1 - m^2), on the
stable branch (m = 0 for J < 1, the ordered branch m > 0 for J > 1), and Phi_atom = lambda^2 / (2 (1
- lambda^2)).
''')

code(r'''
Js = np.linspace(0.05, 4, 400)
ms = []
for J in Js:
    if J <= 1:
        ms.append(0.0)
    else:
        m = 1.0
        for _ in range(100000):
            m_new = np.tanh(J * m)
            if abs(m_new - m) < 1e-15: break
            m = m_new
        ms.append(m_new)
ms = np.array(ms); lam = Js * (1 - ms ** 2); phi = lam ** 2 / (2 * (1 - lam ** 2) + 1e-300)
dl = np.diff(lam)
print("J at the largest lambda:", Js[np.argmax(lam)].round(3), "| lambda max:", lam.max().round(4))
print("lambda increases on every step below J = 1:", bool(np.all(dl[Js[1:] <= 1] > 0)),
      "| decreases on every step above J = 1:", bool(np.all(dl[Js[:-1] > 1] < 0)))
print("lambda at J = 0.5, 0.9, 1.5, 2, 3, 4:", np.interp([0.5, 0.9, 1.5, 2, 3, 4], Js, lam).round(4))
print("stability on the ordered branch, all lambda < 1:", bool(np.all(lam[Js > 1] < 1)))
# the analytic derivative on the ordered branch, -R((J-1) + J m^2)/(1 - lambda), against finite differences
sel = Js[:-1] > 1.05
R = 1 - ms ** 2
analytic = -R * ((Js - 1) + Js * ms ** 2) / (1 - lam)
num = np.gradient(lam, Js)
print("ordered branch: largest |analytic - numerical| dlambda/dJ:", np.abs(analytic - num)[(Js > 1.05) & (Js < 3.95)].max().round(4))
''', tags=["claim:theory-hill-shaped-eigenvalue"])

md(r'''
**Result: reproduced.** In the one-dimensional example lambda rises with J up to J = 1 and falls on
the ordered branch for every J above 1 (it stays below 1, so the branch is stable), and the
Supplementary Note's derivative on that branch agrees with the numerical one. Phi_atom, monotone
in lambda for 0 < lambda < 1, peaks with it. This checks the example only, not the plateau of a
learning trajectory in a model with many units.
''')

md(r'''
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

| Claim | Data | Outcome |
|---|---|---|
| sourcedata-link | with inputs | reproduced |
| fig2b-psth-peak | dataset | not reproduced |
| preferring-electrode-counts | dataset | reproduced |
| fig2c-kld-increase | dataset | reproduced |
| fig2d-s1-selective-growth | dataset | reproduced |
| fig3bcd-vfe-down-bs-acc-up | dataset | reproduced |
| fig3e-source-specific-surprise | dataset | reproduced |
| fig3fg-iqr-tracks-surprise | dataset | reproduced |
| 15 claims on Phi_mc, main complexes and coreness | dataset | blocked (too large) |
| theory-shared-critical-mode | elsewhere (no data) | reproduced |
| theory-hill-shaped-eigenvalue | elsewhere (no data) | reproduced |

**How the analysis differs from the paper's.** The paper's code starts from derivatives
(per-trial evoked counts, the PSTH, the 1 ms spike series) whose making is not published; here they
are made from the spikes with the windows of the Methods. The FEP quantities, IQRs, KLD and
meta-analysis are transcriptions of the paper's code. The preferring electrodes follow the code's
rule (reading b), which the link shows the paper's numbers used; the Methods' rule is shown as
reading (a). Phi_mc and everything built on it was not computed.

**What was found about the dataset.** The 27 experiments and 2,700 sessions are all there, the
EXP numbers in the identifiers are the paper's experiment numbers, and the values the paper
deposited are recomputed exactly from the files. The trial and spike times are in milliseconds
while the files say seconds.
''')

nb = nbf.v4.new_notebook()
nb.cells = cells
nb.metadata = {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}}
nbf.write(nb, "reproduce_mayama_2025.ipynb")
PYEOF
cd entries/mayama-2025 && python3 $TMPDIR/build/make_nb.py && ls; date -u
```

```
__pycache__
mayama.py
reproduce_mayama_2025.ipynb
Sat Dec 12 17:58:13 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && cd - >/dev/null && python - <<'EOF'
import nbformat, os
nb=nbformat.read('reproduce_mayama_2025.ipynb',4)
for c in nb.cells:
    if c.cell_type=='code' and 'data = M.read_all(groups, workers=6)' in c.source:
        c.source=c.source.replace('data = M.read_all(groups, workers=6)', "import pickle; data = pickle.load(open('%s/pass1.pkl','rb'))"%os.environ['TMPDIR'])
nbformat.write(nb, os.environ['TMPDIR']+'/dev_nb.ipynb')
EOF
cp mayama.py $TMPDIR/ && cd $TMPDIR && time jupyter nbconvert --to notebook --execute dev_nb.ipynb --output dev_out.ipynb --ExecutePreprocessor.timeout=3000 2>&1 | tail -5
```

```
[32m    291[39m valid = np.where(~bad.any([32m0[39m))[[32m0[39m]
[32m--> [39m[32m292[39m [38;5;28;01mreturn[39;00m [30;43mk[39;49m[30;43m[[39;49m[30;43m:[39;49m[30;43m,[39;49m[30;43m [39;49m[30;43mvalid[39;49m[30;43m][39;49m, valid

[31mMemoryError[39m: Unable to allocate 20.9 GiB for an array with shape (29380, 100, 955) and data type float64


real	0m44.522s
user	0m16.346s
sys	0m5.947s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/mayama-2025 && sed -i 's/K, v = M.kld(data\[k\]\["counts"\], M.states_of(data\[k\]\["s"\]\[0\]))/K, v = M.kld(data[k][\\"counts\\"], M.states_of(data[k][\\"s\\"]))/' reproduce_mayama_2025.ipynb && grep -c 'M.kld(data\[k\]\[\\"counts\\"\], M.states_of(data\[k\]\[\\"s\\"\]))' reproduce_mayama_2025.ipynb; sed -i 's/K, v = M.kld(data\[k\]\["counts"\], M.states_of(data\[k\]\["s"\]\[0\]))/K, v = M.kld(data[k]["counts"], M.states_of(data[k]["s"]))/' $TMPDIR/build/make_nb.py; grep -n "M.kld" $TMPDIR/build/make_nb.py
```

```
0
456:    K, v = M.kld(data[k]["counts"], M.states_of(data[k]["s"]))
```

**Agent calls Bash**

```bash
cat > $TMPDIR/build/dev.sh <<'EOF'
set -e
cd entries/mayama-2025
python3 $TMPDIR/build/make_nb.py
source $TMPDIR/dev/bin/activate
python - <<'PY'
import nbformat, os
nb=nbformat.read('reproduce_mayama_2025.ipynb',4)
for c in nb.cells:
    if c.cell_type=='code' and 'data = M.read_all(groups, workers=6)' in c.source:
        c.source=c.source.replace('data = M.read_all(groups, workers=6)', "import pickle; data = pickle.load(open('%s/pass1.pkl','rb'))"%os.environ['TMPDIR'])
nbformat.write(nb, os.environ['TMPDIR']+'/dev_nb.ipynb')
PY
cp mayama.py $TMPDIR/
cd $TMPDIR && jupyter nbconvert --to notebook --execute dev_nb.ipynb --output dev_out.ipynb --ExecutePreprocessor.timeout=3000 2>&1 | tail -3
python - <<'PY'
import nbformat, os
nb=nbformat.read(os.environ['TMPDIR']+'/dev_out.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    for o in c.outputs:
        if o.output_type=='stream': print(o.text[:6000])
        elif o.output_type=='error': print('ERROR', o.ename, o.evalue)
    print('=====')
PY
EOF
time bash $TMPDIR/build/dev.sh 2>&1 | tail -300
```

```
[NbConvertApp] Converting notebook dev_nb.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 130736 bytes to dev_out.ipynb
dandiset 001611 version 0.260611.0634: 2700 assets, 39.9 GB; version status Valid
27 groups of sessions (by subject and start time): Counter({100: 27})
files per subject: {'sub-24846': 300, 'sub-25273': 100, 'sub-25876': 200, 'sub-25897': 600, 'sub-26265': 200, 'sub-26271': 100, 'sub-26296': 200, 'sub-26303': 200, 'sub-26342': 200, 'sub-26349': 100, 'sub-29641': 400, 'sub-29713': 100}

=====
                  group       identifier subject_id  DIV  n_electrodes  n_stim_electrodes  n_units  n_spikes  n_trials
sub-25897_20241024T1044 EXP01_SESSION001      25897  9.0          1006                 32      974   1474423       256
sub-25897_20241107T0740 EXP02_SESSION001      25897 23.0           987                 32      955   1765574       256
sub-25876_20241108T1314 EXP03_SESSION001      25876 24.0           983                 32      951   1617472       256
sub-25897_20241108T1314 EXP04_SESSION001      25897 24.0          1006                 32      974   2601652       256
sub-25876_20241111T0936 EXP05_SESSION001      25876 27.0           987                 32      955   1743016       256
sub-25897_20241111T0936 EXP06_SESSION001      25897 27.0           983                 32      951   1594469       256
sub-25897_20241113T1136 EXP07_SESSION001      25897 29.0           999                 32      967   1822457       256
sub-25897_20241119T1244 EXP08_SESSION001      25897 35.0          1004                 32      972   2016975       256
sub-24846_20241120T1204 EXP09_SESSION001      24846  8.0           982                 32      950   1184922       256
sub-26342_20241120T
[... 267 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/build && python3 - <<'EOF'
p='make_nb.py'; s=open(p).read()
old_fp=s[s.index('h = 0.05 * rng.normal(size=N); dh'):s.index('lam0 = np.linalg.eigvalsh(K0).max()')]
new_fp='''h = 1e-4 * rng.normal(size=N); dh = 0.01 * rng.normal(size=N)
def fixed_point(h, K):
    """m* = tanh(h + K m*) by Newton's method from m = 0 (the paramagnetic branch)."""
    m = np.zeros(len(h))
    for _ in range(100):
        g = m - np.tanh(h + K @ m)
        Jg = np.eye(len(h)) - np.diag(1 - np.tanh(h + K @ m) ** 2) @ K
        step = np.linalg.solve(Jg, g)
        m = m - step
        if np.max(np.abs(step)) < 1e-15: break
    return m
'''
s=s.replace(old_fp,new_fp)
s=s.replace("lo, hi = 0.0, 1.5 / lam0","lo, hi = 0.0, 1.0 / lam0")
s=s.replace('''print("check session:", data[k]["identifiers"][0] if False else M.read_header(groups[k][0])["identifier"],
      "| 1 ms counts equal the 10-300 ms evoked counts of the first-read session:",
      None)''','''print("check session:", M.read_header(groups[k][0])["identifier"], "with", len(pref), "electrodes")''')
s=s.replace('''A numerical check of the Supplementary Note's algebra, as the criterion allows. A random symmetric
K (N = 8, K_ii = 0) is scaled''','''A numerical check of the Supplementary Note's algebra, as the criterion allows. A random symmetric
K (N = 8, K_ii = 0) with a weak field h is scaled''')
open(p,'w').write(s)
EOF
grep -n "1.0 / lam0\|Newton" make_nb.py | head
```

```
682:    """m* = tanh(h + K m*) by Newton's method from m = 0 (the paramagnetic branch)."""
695:    lo, hi = 0.0, 1.0 / lam0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && python3 - <<'EOF'
import nbformat,sys
sys.argv=['x']
exec(open('build/make_nb.py').read().replace('nbf.write(nb, "reproduce_mayama_2025.ipynb")','globals()["NB"]=nb'))
src=[c.source for c in NB.cells if c.cell_type=='code' and 'claim:theory-shared-critical-mode' in str(c.metadata)][0]
import numpy as np, pandas as pd, scipy.stats as st, zlib
pd.set_option("display.width", 200)
exec(src)
EOF
```

```
lambda_star   chi_err         B     B_err     C_err    Phi   Phi_err  B_times_1mlam  Astar_over_2  Phi_times_1mlam  B_over_2AstarPhi
         0.5 8.882e-16 0.0003855 1.626e-19 1.332e-15 0.4771  1.11e-16      0.0001928     5.721e-05           0.2386             3.531
         0.8 3.886e-15 0.0006015 4.337e-19 2.137e-15  1.969 1.776e-15      0.0001203     5.721e-05           0.3937             1.335
         0.9 4.441e-15 0.0009156 1.409e-18  4.33e-15    3.8 2.665e-15      9.156e-05     5.721e-05             0.38             1.053
        0.95 4.885e-14  0.001507 9.541e-18 2.487e-14  6.775 3.464e-14      7.533e-05     5.721e-05           0.3388            0.9716
        0.99 1.659e-12  0.006102 3.175e-16   8.1e-13  27.35 1.322e-12      6.102e-05     5.721e-05           0.2735             0.975
       0.995 1.471e-12   0.01183 2.776e-16  1.35e-13  52.44  1.35e-13      5.913e-05     5.721e-05           0.2622            0.9854
      0.9979 5.571e-12   0.02738 1.093e-15 4.007e-12  120.6 6.807e-12      5.796e-05     5.715e-05           0.2553            0.9932
Spearman rho between B and Phi_atom over the scales: 1.000
Shell cwd was reset to
```

**Agent**

Theory check now works (B/(2A*Φ) goes to 1 as λ* goes to 1). Updating the conclusions to the printed numbers.

**Agent calls Bash**

```bash
cd $TMPDIR/build && python3 - <<'EOF'
p='make_nb.py'; s=open(p).read()
def rep(a,b):
    global s
    assert a in s, a[:60]
    s=s.replace(a,b)
i=s.index("**Result: not reproduced.** Under reading (b) the curves"); j=s.index("''')",i)
s=s[:i]+'''**Result: reproduced.** Under reading (a), all recorded electrodes, the curves equal the paper's
Source Data curves (correlation 1.000 for every state). The largest value of each stimulated curve
over 10 to 979 ms is at 10 ms, and the late maxima, after the minimum over 10 to 100 ms, are at 96
ms for (1,0) and 112 ms for (0,1), inside 90 to 220 ms, and at 53 ms for (1,1), the values the
claims file gives for the Source Data. Under reading (b), the preferring electrodes, they are at 96,
112 and 101 ms, so the claim holds there too. The PSTH of the paper was made from all recorded
electrodes.
'''+s[j:]
rep("| fig2b-psth-peak | dataset | not reproduced |","| fig2b-psth-peak | dataset | reproduced |")
rep('''**Result: reproduced.** Under both readings the response of s(1)-preferring electrodes grows more
in s(1) = 1 trials than in s(1) = 0 trials by session 100, with p < 0.05 (values above; under
reading (b) the p-value is the paper's).''','''**Result: reproduced.** Under reading (b) the response of s(1)-preferring electrodes grows by 1.334
spikes per trial with s(1) = 1 and by 0.339 with s(1) = 0 by session 100 (the Source Data values),
larger in 22 of 27 experiments, Wilcoxon p = 0.00247, the paper's 2.5e-3. Reading (a) gives the same
direction (1.306 against 0.315, p = 0.00125).''')
rep('''**Result: reproduced.** Under reading (b) VFE falls and Bayesian surprise and accuracy rise from
session 1 to session 100, each with Wilcoxon p below 0.05 (the paper's p-values), and accuracy rises
more than Bayesian surprise. The mean-change curves equal the Source Data. Under reading (a) the
directions and p-values are printed above.''','''**Result: reproduced.** Under reading (b) VFE falls (mean change -64.24, p = 0.0014) and Bayesian
surprise (+29.45, p = 0.0006) and accuracy (+93.69, p = 1.5e-08) rise from session 1 to session
100, the paper's p-values; accuracy rises more than Bayesian surprise. The mean-change curves equal
the Source Data to within 4e-4. Reading (a) gives the same directions with p = 0.0017, 0.00067 and
1.5e-08.''')
rep('''**Result: reproduced.** Under reading (b) k is 1,712 for (1,0) and 1,487 for (0,1) of 2,700
sessions, the paper's values, with the paper's binomial p-values; the Source Data gives the same
counts.''','''**Result: reproduced.** Under reading (b) k is 1,712 for (1,0) (p = 1.6e-44) and 1,487 for (0,1)
(p = 1.5e-07) of 2,700 sessions with no ties, the paper's values; the Source Data gives the same
counts. Under reading (a) the (1,0) test holds (1,705, p = 7.2e-43) but the (0,1) test does not
(1,363, p = 0.63).''')
rep('''**Result: reproduced.** Under reading (b) the pooled Spearman rho is 0.777 with the paper's
interval, p-value and heterogeneity statistics, inside [0.679, 0.848].''','''**Result: reproduced.** Under reading (b) the pooled Spearman rho is 0.777 [0.679, 0.848], p =
4.4e-22, Q = 626.8, I2 = 95.9, tau2 = 0.298, the paper's values, and positive in 27 of 27
experiments. Reading (a) gives 0.766 [0.660, 0.841], also inside the interval.''')
rep('''**Result: reproduced.** The identities of the derivation hold to rounding (the error columns), and
as lambda* approaches 1,''','''**Result: reproduced.** The identities of the derivation hold to rounding (the error columns are
at most about 1e-11), and as lambda* approaches 1 (0.5 to 0.998),''')
rep('''**Result: reproduced.** Under reading (b) every dandiset experiment matches''','''**Result: reproduced.** Under reading (b) every dandiset experiment matches''')
rep('''The contrast between stimulated and (0,0) trials is largest at a shift of 0 or -50 ms (a window
that also covers the stimulation artefact)''','''The contrast between stimulated and (0,0) trials is largest at a shift of -50 ms in all 27
experiments (a window that covers the stimulation artefact in the first milliseconds)''')
open(p,'w').write(s)
EOF
date -u
```

```
Traceback (most recent call last):
  File "<stdin>", line 43, in <module>
  File "<stdin>", line 4, in rep
AssertionError: **Result: reproduced.** Under reading (b) every dandiset exp
Sat Dec 12 18:02:15 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/build && grep -n "every dandiset experiment" make_nb.py; grep -n "largest at a shift of 0 or -50" make_nb.py
```

```
334:**Result: reproduced.** Under reading (b) of M2 every dandiset experiment matches the Source Data
241:The contrast between stimulated and (0,0) trials is largest at a shift of 0 or -50 ms (a window
Shell cwd was reset to
```

**Agent**

I'll redo the edits with the no-op line removed.

**Agent calls Bash**

```bash
cd $TMPDIR/build && python3 - <<'EOF'
p='make_nb.py'; s=open(p).read()
def rep(a,b):
    global s
    assert a in s, a[:60]
    s=s.replace(a,b)
i=s.index("**Result: not reproduced.** Under reading (b) the curves"); j=s.index("''')",i)
s=s[:i]+'''**Result: reproduced.** Under reading (a), all recorded electrodes, the curves equal the paper's
Source Data curves (correlation 1.000 for every state). The largest value of each stimulated curve
over 10 to 979 ms is at 10 ms, and the late maxima, after the minimum over 10 to 100 ms, are at 96
ms for (1,0) and 112 ms for (0,1), inside 90 to 220 ms, and at 53 ms for (1,1), the values the
claims file gives for the Source Data. Under reading (b), the preferring electrodes, they are at 96,
112 and 101 ms, so the claim holds there too. The PSTH of the paper was made from all recorded
electrodes.
'''+s[j:]
rep("| fig2b-psth-peak | dataset | not reproduced |","| fig2b-psth-peak | dataset | reproduced |")
rep('''**Result: reproduced.** Under both readings the response of s(1)-preferring electrodes grows more
in s(1) = 1 trials than in s(1) = 0 trials by session 100, with p < 0.05 (values above; under
reading (b) the p-value is the paper's).''','''**Result: reproduced.** Under reading (b) the response of s(1)-preferring electrodes grows by 1.334
spikes per trial with s(1) = 1 and by 0.339 with s(1) = 0 by session 100 (the Source Data values),
larger in 22 of 27 experiments, Wilcoxon p = 0.00247, the paper's 2.5e-3. Reading (a) gives the same
direction (1.306 against 0.315, p = 0.00125).''')
rep('''**Result: reproduced.** Under reading (b) VFE falls and Bayesian surprise and accuracy rise from
session 1 to session 100, each with Wilcoxon p below 0.05 (the paper's p-values), and accuracy rises
more than Bayesian surprise. The mean-change curves equal the Source Data. Under reading (a) the
directions and p-values are printed above.''','''**Result: reproduced.** Under reading (b) VFE falls (mean change -64.24, p = 0.0014) and Bayesian
surprise (+29.45, p = 0.0006) and accuracy (+93.69, p = 1.5e-08) rise from session 1 to session
100, the paper's p-values; accuracy rises more than Bayesian surprise. The mean-change curves equal
the Source Data to within 4e-4. Reading (a) gives the same directions with p = 0.0017, 0.00067 and
1.5e-08.''')
rep('''**Result: reproduced.** Under reading (b) k is 1,712 for (1,0) and 1,487 for (0,1) of 2,700
sessions, the paper's values, with the paper's binomial p-values; the Source Data gives the same
counts.''','''**Result: reproduced.** Under reading (b) k is 1,712 for (1,0) (p = 1.6e-44) and 1,487 for (0,1)
(p = 1.5e-07) of 2,700 sessions with no ties, the paper's values; the Source Data gives the same
counts. Under reading (a) the (1,0) test holds (1,705, p = 7.2e-43) but the (0,1) test does not
(1,363, p = 0.63).''')
rep('''**Result: reproduced.** Under reading (b) the pooled Spearman rho is 0.777 with the paper's
interval, p-value and heterogeneity statistics, inside [0.679, 0.848].''','''**Result: reproduced.** Under reading (b) the pooled Spearman rho is 0.777 [0.679, 0.848], p =
4.4e-22, Q = 626.8, I2 = 95.9, tau2 = 0.298, the paper's values, and positive in 27 of 27
experiments. Reading (a) gives 0.766 [0.660, 0.841], also inside the interval.''')
rep('''**Result: reproduced.** The identities of the derivation hold to rounding (the error columns), and
as lambda* approaches 1,''','''**Result: reproduced.** The identities of the derivation hold to rounding (the error columns are
at most about 1e-11), and as lambda* approaches 1 (0.5 to 0.998),''')
rep('''The contrast between stimulated and (0,0) trials is largest at a shift of 0 or -50 ms (a window
that also covers the stimulation artefact)''','''The contrast between stimulated and (0,0) trials is largest at a shift of -50 ms in all 27
experiments (a window that covers the stimulation artefact in the first milliseconds)''')
open(p,'w').write(s)
print('ok')
EOF
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/build && python3 - <<'EOF'
p='make_nb.py'; s=open(p).read()
a='''    print("first starts:", start[:3], "interval:", np.diff(start)[:3], "-> 256 trials span", start[-1] - start[0])
'''
assert a in s
s=s.replace(a,a+'''    print("session duration on the archive's clock: next session starts",
          (pd.Timestamp(M.read_header(groups[keys[0]][1])["session_start_time"]) - pd.Timestamp(f["session_start_time"][()].decode())).total_seconds(), "s later")
''')
s=s.replace('''code(r\'\'\'
# Trial table: times''','''code(r\'\'\'
# finding: subject age
with M.open_nwb(groups[keys[0]][0]) as f:
    print("subject age:", f["general/subject/age"][()], "| reference:", f["general/subject/age"].attrs.get("reference"))
    print("subject description:", f["general/subject/description"][()])
print("ages over the first file of every experiment:", sorted(set(
    M.open_nwb(groups[k][0])["general/subject/age"][()].decode() for k in keys[:3])), "(first three experiments)")
\'\'\', tags=["finding-subject-age"])

code(r\'\'\'
# Trial table: times''')
open(p,'w').write(s); print('ok')
EOF
grep -n "finding-subject-age" make_nb.py
```

```
ok
160:''', tags=["finding-subject-age"])
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/build && python3 - <<'EOF'
p='make_nb.py'; s=open(p).read()
a='''md(r\'\'\'
Each group of 100 files carries one EXP number'''
assert a in s
s=s.replace(a,'''code(r\'\'\'
# recordings deposited more than once: identical spike-time arrays or identical count matrices
sh = Counter(h for k in keys for h in data[k]["spike_hash"])
ch_ = Counter(h for k in keys for h in data[k]["counts_hash"])
print("files whose spike times are identical to another file's:", sum(v for v in sh.values() if v > 1))
print("sessions whose evoked-count matrix is identical to another's:", sum(v for v in ch_.values() if v > 1))
# experiments that started at the same time on different cultures
starts = {k: k.split("_")[1] for k in keys}
same = [(a, b) for a in keys for b in keys if a < b and starts[a] == starts[b]]
for a, b in same:
    pa = data[a]["counts"].sum(2).ravel().astype(float); pb = data[b]["counts"].sum(2).ravel().astype(float)
    print(f"EXP{exp_no[a]} and EXP{exp_no[b]} start together ({starts[a]}): same source sequence "
          f"{np.array_equal(data[a]['s'][0], data[b]['s'][0])}, same electrode positions "
          f"{np.array_equal(data[a]['elec_xy'], data[b]['elec_xy'])}, correlation of per-trial population counts {np.corrcoef(pa, pb)[0, 1]:.3f}")
\'\'\', tags=["sanity"])

'''+a)
s=s.replace('''Each group of 100 files carries one EXP number in its identifiers, and the 27 numbers run 1 to 27.''','''Each group of 100 files carries one EXP number in its identifiers, and the 27 numbers run 1 to 27.
No file or session is deposited twice. Six pairs of experiments on different cultures started at
the same minute; they have different source sequences, different electrodes and uncorrelated
population counts, so they are separate recordings made in parallel, not copies.''')
open(p,'w').write(s); print('ok')
EOF
bash $TMPDIR/build/dev.sh 2>&1 | grep -v "^\s*[0-9]* sub-\|^ *exp  " | head -120
```

```
ok
[NbConvertApp] Converting notebook dev_nb.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 136270 bytes to dev_out.ipynb
dandiset 001611 version 0.260611.0634: 2700 assets, 39.9 GB; version status Valid
27 groups of sessions (by subject and start time): Counter({100: 27})
files per subject: {'sub-24846': 300, 'sub-25273': 100, 'sub-25876': 200, 'sub-25897': 600, 'sub-26265': 200, 'sub-26271': 100, 'sub-26296': 200, 'sub-26303': 200, 'sub-26342': 200, 'sub-26349': 100, 'sub-29641': 400, 'sub-29713': 100}

=====
                  group       identifier subject_id  DIV  n_electrodes  n_stim_electrodes  n_units  n_spikes  n_trials
sub-25897_20241024T1044 EXP01_SESSION001      25897  9.0          1006                 32      974   1474423       256
sub-25897_20241107T0740 EXP02_SESSION001      25897 23.0           987                 32      955   1765574       256
sub-25876_20241108T1314 EXP03_SESSION001      25876 24.0           983                 32      951   1617472       256
sub-25897_20241108T1314 EXP04_SESSION001      25897 24.0          1006                 32      974   2601652       256
sub-25876_20241111T0936 EXP05_SESSION001      25876 27.0           987                 32      955   1743016       256
sub-25897_20241111T0936 EXP06_SESSION001      25897 27.0           983                 32      951   1594469       256
sub-25897_20241113T1136 EXP07_SESSION001      25897 29.0           999                 32      967   1822457       256
sub-25897_20241119T1244 EXP08_SESSION001      25897 35.0          1004                 32      972   2016975       256
sub-24846_20241120T1204 EXP09_SESSION001      24846  8.0           982                 32      950   1184922       256
sub-26342_202411
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && source dev/bin/activate && python - <<'EOF'
import nbformat, os
nb=nbformat.read(os.environ['TMPDIR']+'/dev_out.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    for o in c.outputs:
        if o.output_type=='error': print('ERROR', o.ename, o.evalue)
src=[c for c in nb.cells if 'too-large-phi' in str(c.metadata)][0]
print(src.outputs[0].text if src.outputs else None)
for c in nb.cells[-6:]:
    for o in c.get('outputs',[]):
        if o.output_type=='stream': print(o.text)
EOF
date -u
```

```
preferring electrodes per experiment (M2 reading b): [758, 854, 829, 972, 766, 262, 903, 949, 81, 183, 234, 663, 946, 841, 706, 108, 938, 967, 710, 751, 838, 970, 939, 946, 937, 30, 959]

 lambda_star   chi_err         B     B_err     C_err    Phi   Phi_err  B_times_1mlam  Astar_over_2  Phi_times_1mlam  B_over_2AstarPhi
         0.5 8.882e-16 0.0003855 1.626e-19 1.332e-15 0.4771  1.11e-16      0.0001928     5.721e-05           0.2386             3.531
         0.8 3.886e-15 0.0006015 4.337e-19 2.137e-15  1.969 1.776e-15      0.0001203     5.721e-05           0.3937             1.335
         0.9 4.441e-15 0.0009156 1.409e-18  4.33e-15    3.8 2.665e-15      9.156e-05     5.721e-05             0.38             1.053
        0.95 4.885e-14  0.001507 9.541e-18 2.487e-14  6.775 3.464e-14      7.533e-05     5.721e-05           0.3388            0.9716
        0.99 1.659e-12  0.006102 3.175e-16   8.1e-13  27.35 1.322e-12      6.102e-05     5.721e-05           0.2735             0.975
       0.995 1.471e-12   0.01183 2.776e-16  1.35e-13  52.44  1.35e-13      5.913e-05     5.721e-05           0.2622            0.9854
      0.9979 5.571e-12   0.02738 1.093e-15 4.007e-12  120.6 6.807e-12      5.796e-05     5.715e-05           0.2553            0.9932
Spearman rho between B and Phi_atom over the scales: 1.000

J at the largest lambda: 1.0 | lambda max: 0.9992
lambda increases on every step below J = 1: True | decreases on every step above J = 1: True
lambda at J = 0.5, 0.9, 1.5, 2, 3, 4: [0.5    0.9    0.3943 0.1664 0.0305 0.0054]
stability on the ordered branch, all lambda < 1: True
ordered branch: largest |analytic - numerical| dlambda/dJ: 0.0002

Sat Dec 12 18:05:21 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/build && python3 - <<'EOF'
p='make_nb.py'; s=open(p).read()
a='''falls to near zero by +400 ms; with the state
labels rolled by one trial it disappears.'''
assert a in s
s=s.replace(a,'''falls to near zero by +400 ms. With the state
labels rolled by one trial, the median contrast at shift 0 is -1432 spikes per trial, against +1267
with the labels as given.''')
open(p,'w').write(s)
EOF
python3 $TMPDIR/build/make_nb.py 2>/dev/null; cd entries/mayama-2025 && python3 $TMPDIR/build/make_nb.py && rm -rf __pycache__ && ls && cat ../fouke-2025/requirements.lock.txt | head -5; sed -n 80,200p ../../tools/entry.py | grep -n "python\|related\|runtime" | head
```

```
/bin/bash: line 11: cd: entries/mayama-2025: No such file or directory
sed: can't read ../../tools/entry.py: No such file or directory
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/mayama-2025 && python3 $TMPDIR/build/make_nb.py && rm -rf __pycache__ && ls && grep -n "remaining contrast\|-1432" reproduce_mayama_2025.ipynb | head -2
```

```
mayama.py
reproduce_mayama_2025.ipynb
387:    "labels rolled by one trial, the median contrast at shift 0 is -1432 spikes per trial, against +1267\n",
```

**Agent**

Now the entry files.

**Agent calls Bash**

```bash
cat > entry.yaml <<'EOF'
schema_version: 1
name: mayama-2025
type: reproduction
title: Free energy and integrated information in cultured cortical networks (Mayama et al. 2025)
description: Tests the findings of Mayama, Akita, Shimizu, Takano and Takahashi (arXiv 2510.04084)
  on dandiset 001611, which holds the detected spikes of 27 stimulation experiments on 12 rat
  cortical cultures, 100 sessions each. It recomputes the evoked responses, preferring electrodes,
  response KLD, the reverse-engineered free-energy quantities and the response IQR from the spikes,
  checks them against the paper's Source Data, and checks the Supplementary Note's derivations
  numerically. The integrated-information analyses were too large to run.
license: Apache-2.0
notebooks:
- path: reproduce_mayama_2025.ipynb
  title: Reproducing Mayama et al. (2025) from dandiset 001611
  runtime_minutes: 15
helpers:
- mayama.py
related:
- id: dandi:001611/0.260611.0634
  relation: uses_data
- id: doi:10.48550/arxiv.2510.04084
  relation: reproduces
EOF
cat > requirements.in <<'EOF'
h5py
igraph
matplotlib
numpy
openpyxl
pandas
remfile
scipy
EOF
cd ../.. && date -u && time python tools/entry.py lock entries/mayama-2025 2>&1 | tail -5
```

```
Sat Dec 12 18:05:38 UTC 2026
wrote mayama-2025/requirements.lock.txt (Python 3.13, with hashes)

real	0m0.251s
user	0m0.174s
sys	0m0.040s
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
print(s.get('required')); print(list(s['properties']))
d=s.get('\$defs',s.get('definitions',{}))
for k,v in d.items(): print(k, v.get('required'), list(v.get('properties',{}))[:30])
" | head -40
```

```
['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes']
['schema_version', 'id', 'datasets', 'missing_datasets', 'paper', 'date', 'entry', 'deprecated', 'provenance', 'outcomes', 'verifications', 'findings', 'reconciliation', 'inputs', 'findings_review']
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
p=s['properties']
print(json.dumps(p['outcomes'],indent=0)[:3000]); print(json.dumps(p['findings'],indent=0)[:2500]); print(json.dumps(p['provenance'],indent=0)[:1500]); print(json.dumps(p['inputs'],indent=0)[:600])
"
```

```
{
"description": "One per claim attempted.",
"type": "array",
"minItems": 1,
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"claim",
"outcome"
],
"properties": {
"claim": {
"description": "Claim id from the target's claims file.",
"type": "string"
},
"outcome": {
"enum": [
"reproduced",
"partially_reproduced",
[... 306 more lines not kept]
```

**Agent calls Bash**

```bash
ls papers/author-notes 2>/dev/null | grep -i mayama; ls questions | grep -i mayama; cat > entries/mayama-2025/README.md <<'EOF'
# Mayama, Akita, Shimizu, Takano & Takahashi (2025) from dandiset 001611

Tests the findings of [Mayama et al.](https://doi.org/10.48550/arxiv.2510.04084) (arXiv
2510.04084, version 2) on [DANDI:001611](https://dandiarchive.org/dandiset/001611/0.260611.0634),
which holds the detected spikes of 27 stimulation experiments on 12 dissociated rat cortical
cultures, 100 sessions of 256 trials each.

| Claim | Outcome |
|---|---|
| The dandiset's experiments are the paper's, and its Source Data follow from them | Reproduced |
| Spike counts after stimulation peak at about 100 to 200 ms (Fig. 2b) | Reproduced |
| 352.0, 353.1 and 287.7 s(1)-preferring, s(2)-preferring and other electrodes per experiment | Reproduced |
| Response KLD rises from the first to the final session (Fig. 2c) | Reproduced |
| s(1)-preferring electrodes grow more in s(1) = 1 trials (Fig. 2d) | Reproduced |
| VFE falls, Bayesian surprise and accuracy rise (Fig. 3b to 3d) | Reproduced |
| Bayesian surprise is larger for the source that is on (Fig. 3e) | Reproduced |
| Bayesian surprise tracks the response IQR, rho 0.777 (Fig. 3f, 3g) | Reproduced |
| Fifteen claims on Phi_mc, main complexes and coreness (Figs. 4, 5, S1 to S4, Table S1) | Blocked: too large |
| Shared critical amplification of surprise and Phi (Supplementary Note) | Reproduced (numerical check of the derivation) |
| Hill-shaped dominant eigenvalue (Supplementary Note) | Reproduced (numerical check of the example) |

The files reproduce the paper's deposited values exactly once the preferring electrodes follow the
rule of the paper's code, which adds a condition the Methods do not state. The trial and spike
times are in milliseconds although the files label them as seconds. The pairwise integrated
information and the hierarchical min-cut partition behind Figures 4 and 5 would take far longer
than a run allows (timed in the notebook).

Checks made in the notebook: counts of cultures, experiments, sessions, trials and electrodes;
that every session of an experiment has the same electrodes and the same source sequence; that no
recording is deposited twice; that experiments started together are separate recordings; the
generative process of the observations; the days in vitro against the paper's; that the trial
table and the spikes share a clock (stimulated against unstimulated trials, with shifted windows
and shifted labels).

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/mayama-2025-01.yaml`](../../attempts/mayama-2025-01.yaml).

- `reproduce_mayama_2025.ipynb`: the analysis. It takes about fifteen minutes, most of it
  streaming the 40 GB of spike times.
- `mayama.py`: loading, the evoked responses, preferring electrodes, KLD, the FEP quantities and
  IQR of the paper's code, the meta-analysis, and the pairwise PhiR used for timing. Other
  notebooks on this dandiset can import it.
EOF
date -u
```

```
Sat Dec 12 18:06:06 UTC 2026
```

**Agent**

Running the entry from a clean environment now (about 15 minutes).

**Agent calls Bash**

```bash
time python tools/entry.py all entries/mayama-2025 2>&1 | tail -30; date -u
```

```
Installed kernelspec registry-mayama-2025 in executed/mayama-2025/.venv/share/jupyter/kernels/registry-mayama-2025
0 error(s)
pass  reproduce_mayama_2025.ipynb  (736 s)

real	12m25.914s
user	16m36.864s
sys	1m23.846s
Sat Dec 12 18:18:33 UTC 2026
```

**Agent calls Bash**

```bash
ls executed/mayama-2025/; python3 - <<'EOF'
import nbformat
nb=nbformat.read('executed/mayama-2025/reproduce_mayama_2025.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    for o in c.outputs:
        if o.output_type=='error': print('ERROR',o.ename,o.evalue)
    if any(t.startswith('claim:') or t in('too-large-phi',) for t in tags) or 'read_all' in c.source:
        print('##',tags)
        for o in c.outputs:
            if o.output_type=='stream': print(o.text[:2500])
EOF
```

```
reproduce_mayama_2025.ipynb
result.json
## []
read 2700 sessions in 9.9 min

## ['claim:sourcedata-link']
reading (a): one to one False; experiments agreeing in >= 95 sessions on both: 4 of 27; matched to the same number as EXP: 5
reading (b): one to one True; experiments agreeing in >= 95 sessions on both: 27 of 27; matched to the same number as EXP: 27
 exp  matched_sd_exp  iqr_within_1pct  bs_within_1pct  max_rel_iqr  max_rel_bs
   1               1              100             100     4.45e-16    7.58e-06
   2               2              100             100     5.36e-16    1.10e-06
   3               3              100             100     6.00e-16    5.36e-16
   4               4              100             100     2.33e-16    5.56e-06
   5               5              100             100     4.04e-16    1.57e-05
   6               6              100             100     4.08e-16    4.41e-16
   7               7              100             100     4.85e-16    6.18e-07
   8               8              100             100     3.94e-16    1.27e-16
   9               9              100             100     4.06e-16    1.98e-16
  10              10              100             100     2.53e-16    7.53e-16
  11              11              100             100     5.84e-16    5.14e-05
[... 117 more lines not kept]
```

**Agent**

Clean run passed in 12.3 minutes with no errors, and the numbers match the conclusions. Writing the attempt record.

**Agent calls Bash**

```bash
cat > attempts/mayama-2025-01.yaml <<'EOF'
schema_version: 3
id: mayama-2025-01
datasets:
- archive: dandi
  id: "001611"
  version: 0.260611.0634
  doi: 10.48324/dandi.001611/0.260611.0634
  relation: primary
paper: doi:10.48550/arxiv.2510.04084
date: 2026-12-12
entry: mayama-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
  runner:
    platform: GitHub Actions
    url: https://github.com/encorescience/encore-registry/actions/runs/49003918749
inputs:
- what: The paper's Source Data (SourceData.xlsx, one sheet per figure panel), used as the reference
    values of the link claim and, beside the claims, to compare the recomputed curves (Fig. 2b to
    3g).
  source: https://github.com/yunipoke/Bridging_integrated_information_theory_and_the_free_energy_principle_in_living_neuronal_networks
    at commit 17fdaeeba34f6f99c6a1f9848aa61aef6d812d1c
- what: The paper's analysis code (Fig2c-d.py, Fig3.py, Fig4.py, utils.py), read for the method
    details the helper transcribes; no data are taken from it.
  source: https://github.com/yunipoke/Bridging_integrated_information_theory_and_the_free_energy_principle_in_living_neuronal_networks
    at commit 17fdaeeba34f6f99c6a1f9848aa61aef6d812d1c
- what: The complex-extraction code the paper uses (HPC.m, coreness.m), read to time the
    hierarchical min-cut partition; it was not run.
  source: https://github.com/JunKitazono/BidirectionallyConnectedCores at commit 133c7edb
outcomes:
- claim: sourcedata-link
  outcome: reproduced
  notebook: reproduce_mayama_2025.ipynb
  output: claim:sourcedata-link
  notes: Under reading (b) of M2 (the code's rule for preferring electrodes) each of the 27 dandiset
    experiments matches the Source Data experiment of the same number in all 100 sessions, for both
    the network IQR (largest relative difference 2.1e-05) and the session Bayesian surprise
    (largest 5.1e-05); the pairs are one to one and 27 of 27 agree. The EXP number in each file's
    identifier is the paper's experiment number. Under reading (a), the Methods' rule, only 4
    experiments agree and the pairs are not one to one, so the paper's numbers used the code's
    rule.
- claim: fig2b-psth-peak
  outcome: reproduced
  notebook: reproduce_mayama_2025.ipynb
  output: claim:fig2b-psth-peak
  notes: Under reading (a), all recorded electrodes, the PSTH equals the Source Data curve
    (correlation 1.000 in every state). The largest value of each stimulated curve over 10 to 979
    ms is at 10 ms; the late maxima, after the minimum over 10 to 100 ms, are at 96 ms for (1,0),
    112 ms for (0,1) and 53 ms for (1,1), so (1,0) and (0,1) lie inside 90 to 220 ms. Under
    reading (b), the preferring electrodes, they are at 96, 112 and 101 ms (correlation with the
    Source Data 0.993 to 1.000).
- claim: preferring-electrode-counts
  outcome: reproduced
  notebook: reproduce_mayama_2025.ipynb
  output: claim:preferring-electrode-counts
  measured:
  - 352.0
  - 353.1
  - 287.7
  notes: Under reading (b) the means are 352.0 (SD 366.1) s(1)-preferring and 353.1 (SD 354.1)
    s(2)-preferring electrodes. Non-preferring or inactive are 287.7 (SD 317.0) when the total is
    the electrode table, recorded electrodes plus the 32 stimulation electrodes (mean 992.9, the
    criterion's "about 993"); with only the units in the files (mean 960.9) it is 255.7, outside
    the tolerance. Under reading (a) the preferring means are 470.7 and 489.9, outside the
    tolerance.
  deviations:
  - The files hold no units for the 32 stimulation electrodes. They are counted as inactive, so
    that the total is the electrode table (units plus stimulation electrodes), the total of about
    993 the criterion states; the count over units alone is shown.
- claim: fig2c-kld-increase
  outcome: reproduced
  notebook: reproduce_mayama_2025.ipynb
  output: claim:fig2c-kld-increase
  measured: 7613
  notes: 7,613 electrodes have a finite KLD in every session. The change from session 1 to session
    100 has median 0.0605 (mean 0.134, positive in 4,918), Wilcoxon p = 2.66e-144. The mean-change
    curve equals the Source Data.
- claim: fig2d-s1-selective-growth
  outcome: reproduced
  notebook: reproduce_mayama_2025.ipynb
  output: claim:fig2d-s1-selective-growth
  notes: Under reading (b) the session-100 change of s(1)-preferring electrodes is 1.334 spikes per
    trial with s(1) = 1 and 0.339 with s(1) = 0 (the Source Data values), larger in 22 of 27
    experiments, Wilcoxon p = 0.00247. Under reading (a), 1.306 against 0.315, p = 0.00125.
- claim: fig3bcd-vfe-down-bs-acc-up
  outcome: reproduced
  notebook: reproduce_mayama_2025.ipynb
  output: claim:fig3bcd-vfe-down-bs-acc-up
  notes: Under reading (b), session 100 against session 1, VFE mean change -64.24 (p = 0.0014),
    Bayesian surprise +29.45 (p = 0.0006), accuracy +93.69 (p = 1.5e-08); accuracy rises more than
    surprise. The mean-change curves equal the Source Data to within 4e-4. Under reading (a) the
    same directions with p = 0.0017, 0.00067 and 1.5e-08.
- claim: fig3e-source-specific-surprise
  outcome: reproduced
  notebook: reproduce_mayama_2025.ipynb
  output: claim:fig3e-source-specific-surprise
  measured:
  - 1712
  - 1487
  notes: Under reading (b), s(1) surprise exceeds s(2) surprise in (1,0) trials in 1,712 of 2,700
    sessions (binomial p = 1.6e-44), and s(2) exceeds s(1) in (0,1) trials in 1,487 (p = 1.5e-07);
    there are no ties. Under reading (a), 1,705 (p = 7.2e-43) and 1,363 (p = 0.63), so the (0,1)
    part fails under the Methods' rule.
- claim: fig3fg-iqr-tracks-surprise
  outcome: reproduced
  notebook: reproduce_mayama_2025.ipynb
  output: claim:fig3fg-iqr-tracks-surprise
  measured: 0.777
  notes: Under reading (b) the pooled Spearman rho is 0.777 [0.679, 0.848], p = 4.4e-22, Q = 626.8,
    I2 = 95.9, tau2 = 0.298, rho positive in 27 of 27 experiments. Under reading (a) 0.766 [0.660,
    0.841], p = 6.2e-20.
- claim: fig4b-phi-final-increase
  outcome: blocked
  blocked_by: too_large
  notebook: reproduce_mayama_2025.ipynb
  output: too-large-phi
  notes: Needs the pairwise PhiR matrix of all preferring electrodes (30 to 972 per experiment) for
    each of 2,700 sessions and 7 scales, and the hierarchical min-cut partition of each of the
    18,900 graphs. On this runner PhiR at the 7 scales for one session of EXP4 (972 electrodes)
    took 32.1 s (the vectorised computation agrees with the paper's per-pair loop to 1.7e-18), so
    PhiR alone is estimated at 15.2 h. One minimum cut of that graph took 49.6 s and split off a
    single vertex; the partition needs about n - 1 such cuts, estimated at 3.4 h for that one graph.
    Nothing beyond the timing was run.
- claim: figs4-phi-hill-shaped
  outcome: blocked
  blocked_by: too_large
  notebook: reproduce_mayama_2025.ipynb
  output: too-large-phi
  notes: Needs Phi_mc per session; blocked as fig4b-phi-final-increase (PhiR alone about 15.2 h, the
    min-cut partition about 3.4 h for one of 18,900 graphs).
- claim: fig4c-hill-at-each-tau
  outcome: blocked
  blocked_by: too_large
  notebook: reproduce_mayama_2025.ipynb
  output: too-large-phi
  notes: Needs Phi_mc per session at each scale; blocked as fig4b-phi-final-increase.
- claim: fig4d-main-complex-size-hill
  outcome: blocked
  blocked_by: too_large
  notebook: reproduce_mayama_2025.ipynb
  output: too-large-phi
  notes: Needs the main complexes of each session's graph; blocked as fig4b-phi-final-increase.
- claim: fig4ef-phi-scales-with-size
  outcome: blocked
  blocked_by: too_large
  notebook: reproduce_mayama_2025.ipynb
  output: too-large-phi
  notes: Needs Phi_mc and main-complex size; blocked as fig4b-phi-final-increase.
- claim: fig4gh-iqr-tracks-coreness
  outcome: blocked
  blocked_by: too_large
  notebook: reproduce_mayama_2025.ipynb
  output: too-large-phi
  notes: Needs the coreness of each vertex, from all complexes of each graph; blocked as
    fig4b-phi-final-increase. The electrode IQR it uses is computed by the helper.
- claim: fig4i-iqr-inside-main-complex
  outcome: blocked
  blocked_by: too_large
  notebook: reproduce_mayama_2025.ipynb
  output: too-large-phi
  notes: Needs the main complex of each session; blocked as fig4b-phi-final-increase.
- claim: fig5ab-phi-vfe-weak-positive
  outcome: blocked
  blocked_by: too_large
  notebook: reproduce_mayama_2025.ipynb
  output: too-large-phi
  notes: Needs Phi_mc; blocked as fig4b-phi-final-increase. The session VFE it is correlated with
    is computed (fig3bcd-vfe-down-bs-acc-up).
- claim: fig5cd-phi-bayesian-surprise
  outcome: blocked
  blocked_by: too_large
  notebook: reproduce_mayama_2025.ipynb
  output: too-large-phi
  notes: Needs Phi_mc; blocked as fig4b-phi-final-increase. The session Bayesian surprise is
    computed and equals the Source Data.
- claim: fig5ef-phi-accuracy-weak-positive
  outcome: blocked
  blocked_by: too_large
  notebook: reproduce_mayama_2025.ipynb
  output: too-large-phi
  notes: Needs Phi_mc; blocked as fig4b-phi-final-increase.
- claim: fig5-surprise-strongest
  outcome: blocked
  blocked_by: too_large
  notebook: reproduce_mayama_2025.ipynb
  output: too-large-phi
  notes: Depends on fig5ab-phi-vfe-weak-positive, fig5cd-phi-bayesian-surprise and
    fig5ef-phi-accuracy-weak-positive, which are blocked as too large.
- claim: tables1-regressions
  outcome: blocked
  blocked_by: too_large
  notebook: reproduce_mayama_2025.ipynb
  output: too-large-phi
  notes: Regresses Phi_mc on Bayesian surprise and accuracy; blocked as fig4b-phi-final-increase.
- claim: figs2-surprise-coefficients-positive
  outcome: blocked
  blocked_by: too_large
  notebook: reproduce_mayama_2025.ipynb
  output: too-large-phi
  notes: Needs Phi_mc; blocked as fig4b-phi-final-increase.
- claim: figs3-accuracy-coefficients-weaker
  outcome: blocked
  blocked_by: too_large
  notebook: reproduce_mayama_2025.ipynb
  output: too-large-phi
  notes: Depends on figs2-surprise-coefficients-positive and needs Phi_mc; blocked as
    fig4b-phi-final-increase.
- claim: fig5gh-coreness-contrast-tracks-surprise-contrast
  outcome: blocked
  blocked_by: too_large
  notebook: reproduce_mayama_2025.ipynb
  output: too-large-phi
  notes: Needs the coreness of each vertex; blocked as fig4b-phi-final-increase.
- claim: theory-shared-critical-mode
  outcome: reproduced
  notebook: reproduce_mayama_2025.ipynb
  output: claim:theory-shared-critical-mode
  notes: In a random 8-unit model scaled so that the dominant eigenvalue of M runs from 0.5 to
    0.998, the mode sums of the susceptibility, of B and of the Lyapunov covariance, and the atomic
    Phi from the Gaussian KL, agree with the direct forms to at most 6e-12. (1 - lambda*) B goes
    from 1.93e-04 to 5.80e-05 against A*/2 = 5.72e-05, (1 - lambda*) Phi_atom to 0.255 against
    1/4, and B / (2 A* Phi_atom) to 0.993; B and Phi_atom rise together (Spearman rho 1.0 over the
    scales). This checks the algebra in one model, not the cultures.
  deviations:
  - The claim is a derivation with no data; it is checked numerically on a random symmetric
    coupling matrix with a weak field (the claim's seed), as the criterion allows.
- claim: theory-hill-shaped-eigenvalue
  outcome: reproduced
  notebook: reproduce_mayama_2025.ipynb
  output: claim:theory-hill-shaped-eigenvalue
  notes: In the one-dimensional example lambda = J(1 - m^2) increases at every step up to J = 1
    (largest 0.9992 at J = 1.0) and decreases at every step above it (0.394 at J = 1.5, 0.0054 at
    J = 4), staying below 1; the Supplementary Note's derivative on the ordered branch agrees with
    the numerical one to 2e-4. The plateau of a learning trajectory with many units is not checked.
  deviations:
  - The claim is a derivation with no data; it is checked on the Supplementary Note's
    one-dimensional example, as the criterion allows.
findings:
- kind: metadata_error
  about: data
  severity: minor
  notebook: reproduce_mayama_2025.ipynb
  output: finding-times-in-ms
  versions:
  - 0.260611.0634
  statement: The trial start and stop times and the spike times are in milliseconds (trial starts
    1000 apart, spike times up to 262,128 in sessions of 256 one-second trials), while the trial
    table describes start_time as "in seconds" and NWB defines spike_times in seconds.
- kind: metadata_error
  about: data
  severity: minor
  notebook: reproduce_mayama_2025.ipynb
  output: finding-subject-age
  versions:
  - 0.260611.0634
  statement: The subject age is P0D (reference birth) for cultures made from E18 embryonic cortex
    and recorded at 8 to 35 days in vitro; the days in vitro are given only in the subject
    description.
- kind: code_mismatch
  statement: Methods 5.3 classify electrodes as s(1)- or s(2)-preferring by the sign of the
    difference between their mean responses in (1,0) and (0,1) trials. The paper's code
    (Fig2c-d.py) also drops electrodes whose mean response is 0 in any session, and the paper's
    numbers follow the code. The Methods' rule gives 470.7 and 489.9 preferring electrodes, not
    352.0 and 353.1, matches the Source Data in 4 of 27 experiments, and loses the (0,1) result of
    Figure 3e (p = 0.63).
- kind: other
  about: paper
  statement: The 287.7 non-preferring or inactive electrodes of Methods 5.3 count the 32
    stimulation electrodes, which the Methods say were excluded from the recordings. The files hold
    on average 960.9 recorded electrodes; 352.0 + 353.1 + 287.7 = 992.8, the recorded electrodes
    plus the 32 stimulation electrodes, and over recorded electrodes alone the count is 255.7.
EOF
python tools/entry.py check entries/mayama-2025 2>&1 | tail -15; date -u
```

```
0 error(s)
Sat Dec 12 18:19:30 UTC 2026
```

**Agent**

Check passes. Building the verifier's handover.

**Agent calls Bash**

```bash
python tools/entry.py handover entries/mayama-2025 2>&1 | tail -5; ls executed/mayama-2025/handover; git status --short; date -u
```

```
wrote executed/mayama-2025/handover
mayama-2025.yaml
mayama.py
reproduce_mayama_2025.ipynb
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
?? attempts/mayama-2025-01.yaml
?? entries/mayama-2025/
?? scripts
Sat Dec 12 18:19:51 UTC 2026
```

**Agent calls Bash**

```bash
ls -la .bashrc .profile .gitconfig .mcp.json .ripgreprc .zshrc .zprofile .bash_profile; ls -la .idea .vscode scripts | head -20
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 17:28 .bash_profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 17:28 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 17:28 .gitconfig
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 17:28 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 17:28 .profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 17:28 .ripgreprc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 17:28 .zprofile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 17:28 .zshrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 17:28 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 17:28 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 17:28 scripts
```

**Agent**

I've finished the author steps 1 to 5, and the entry passes `check` and a clean `run`. The notebook ran in 736 s (12.3 min), so the analysis is done and nothing was cut short for time. The handover is built in `executed/mayama-2025/handover/`. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Key number |
|---|---|---|
| sourcedata-link (with inputs) | reproduced | 27 of 27 experiments equal the paper's Source Data in 100 of 100 sessions, under the code's preferring rule |
| fig2b-psth-peak | reproduced | late maxima at 96 and 112 ms (all electrodes; the curve is identical to the Source Data) |
| preferring-electrode-counts | reproduced | 352.0 / 353.1 / 287.7 |
| fig2c-kld-increase | reproduced | n = 7,613, p = 2.66e-144 |
| fig2d-s1-selective-growth | reproduced | p = 0.00247 |
| fig3bcd-vfe-down-bs-acc-up | reproduced | p = 0.0014 / 0.0006 / 1.5e-08 |
| fig3e-source-specific-surprise | reproduced | k = 1,712 and 1,487 |
| fig3fg-iqr-tracks-surprise | reproduced | pooled rho 0.777 [0.679, 0.848] |
| 15 Φ_mc / main-complex / coreness claims (Fig. 4, 5, S1–S4, Table S1) | blocked, `too_large` | ΦR alone about 15.2 h; one hierarchical partition about 3.4 h, and 18,900 graphs need one |
| theory-shared-critical-mode (elsewhere, no data) | reproduced | numerical check of the algebra; B/(2A*Φ) goes to 0.993 as λ* goes to 0.998 |
| theory-hill-shaped-eigenvalue (elsewhere, no data) | reproduced | the 1-D example peaks at J = 1 |

## 2. What was found about the dataset

**Version.** I pinned 0.260611.0634, the only published version. The paper cites none.

**Content.** All 27 experiments, 2,700 sessions and 12 cultures are there. The `EXP` number in each file's identifier is the paper's experiment number. No recording is deposited twice. Six pairs of experiments started at the same minute on different cultures; they are separate parallel recordings, not copies. The trial table and the spikes share one clock.

**Findings in the record:**
- **Times in milliseconds (minor).** Trial and spike times are in milliseconds, but the trial table says "in seconds" and NWB defines spike times in seconds.
- **Subject age (minor).** The age is P0D for cultures from E18 tissue recorded at 8 to 35 days in vitro.
- **Preferring rule differs from the Methods (code_mismatch).** The paper's numbers follow its code's rule for preferring electrodes, which adds a condition Methods 5.3 does not state. Under the Methods' rule only 4 of 27 experiments match the Source Data, and the (0,1) result of Fig. 3e fails (p = 0.63).
- **Stimulation electrodes counted (about the paper).** The 287.7 "non-preferring or inactive" electrodes include the 32 stimulation electrodes, which the Methods say were not recorded. Counting recorded electrodes only gives 255.7.

**Assumptions:** none. Where the claims file names two readings (the preferring rule, and which electrodes the PSTH uses), I ran both. For the non-preferring count I used the total of about 993 that the criterion itself states, and recorded that as a deviation.

**Questions for the authors:** none. **Questions to a reader:** none.

## 3. Where the protocol was unclear or did not fit

1. **Theory claims.** The claims file marks the two derivation claims `data: elsewhere` with no data. The protocol says to test such a claim or block it, but not how to handle a claim that has no data at all. I tested both numerically, as their criteria allow, and recorded that as a deviation.
2. **Where to show a `too_large` estimate.** The protocol says to record the estimate and not run the claim, but not whether the notebook must show the timing. I added a timing cell (`too-large-phi`) and pointed all 15 blocked outcomes at it.
3. **Too large in any run.** Even a full five-hour run could not have computed Φ_mc, so this is not a "blocked for time" case. I recorded it as `too_large` with the per-unit timings.
4. **Outside code read but not run.** The protocol does not say whether code that was only read, or used only to time a step, belongs under `inputs`. I listed it with that stated.

## 4. Runtime and failures

- **Runtime.** About 52 minutes of the 5-hour budget. The full streaming pass was timed during development first: 10 min, 3.8 GB peak memory.
- **Failures.** None in the final run. One development run hit a MemoryError because I passed the wrong array shape to the KLD function; I fixed it before the clean run.
- **Stray files at the repository root.** `.bashrc`, `.idea`, `scripts` and similar are untracked character-device stubs created when the run started. I did not create them and left them alone.

## End of run

63 turns, 43 minutes, $5.60 at API prices, result: success.
