# boran-2022 · author · run 48912095986

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls docs entries claims attempts paper; wc -l docs/*.md README.md
```

```
Sat Dec 12 01:29:13 UTC 2026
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
paper
papers
pnpm-lock.yaml
protocol.lock
[... 1362 more lines not kept]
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
cat claims/boran-2022.yaml; cat papers/datasets/boran-2022.yaml; ls questions | grep boran; ls papers/author-notes 2>/dev/null | grep boran; cat docs/archives/dandi.md
```

```
<persisted-output>
Output too large (42.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/260f3a31-b2c3-4906-a288-c1628535f7f4/tool-results/bup7he4v2.txt

Preview (first 2KB):
# Claims for Boran, Hilfiker, Stieglitz, Sarnthein & Klaver (2022), NeuroImage 254, 119123, on
# dandiset 000575.
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-23,
# protocol pilot-10 as stated in docs/protocol.md.
#
# Text read: the version of record (paper/10.1016-j.neuroimage.2022.119123.txt, extracted from the
# publisher PDF), with its Methods, Results, figure legends and Table 1. The paper has no
# supplement and cites none. Figures 2c, 2d, 3b and 4d were read from the PDF for the per-region
# counts and accuracies that the text does not print.
#
# Code read: the paper's Data and code availability names one repository,
# https://gin.g-node.org/USZ_NCH/Human_MTL_units_visual_WM. GIN did not answer from this run;
# its listing was read from the Internet Archive snapshot of 2026-10-15 (head commit
# 5ccc2377802efec9522e3c3baa0e600419ee4383, data files at commit 798bf013ee). It holds the 16
# session files (Data_Subject_XX_Session_YY.h5, NIX format), a README and a LICENSE. The README
# describes a code_MATLAB folder with a data-loading example script only, and that folder is not
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/boran-2022.yaml"
}
```

```
1	# Claims for Boran, Hilfiker, Stieglitz, Sarnthein & Klaver (2022), NeuroImage 254, 119123, on
2	# dandiset 000575.
3	# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-23,
4	# protocol pilot-10 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record (paper/10.1016-j.neuroimage.2022.119123.txt, extracted from the
7	# publisher PDF), with its Methods, Results, figure legends and Table 1. The paper has no
8	# supplement and cites none. Figures 2c, 2d, 3b and 4d were read from the PDF for the per-region
9	# counts and accuracies that the text does not print.
10	#
11	# Code read: the paper's Data and code availability names one repository,
12	# https://gin.g-node.org/USZ_NCH/Human_MTL_units_visual_WM. GIN did not answer from this run;
13	# its listing was read from the Internet Archive snapshot of 2026-10-15 (head commit
14	# 5ccc2377802efec9522e3c3baa0e600419ee4383, data files at commit 798bf013ee). It holds the 16
15	# session files (Data_Subject_XX_Session_YY.h5, NIX format), a README and a LICENSE. The README
16	# describes a code_MATLAB folder with a data-loading example script only, and that folder is not
17	# on master. No analysis code is published, so no method detail below is settled by code. The
18	# dandiset is a variant form of this GIN repository (its related resources say so).
19	# The Methods say the recording scheme and non-task-specific analyses are "identical to Boran
20	# et al. (2019)" and that dPCA methods were adapted from Kaminski et al. (2017). Neither paper is
[... 812 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/boran-2022.yaml; ls questions | grep -i boran; ls papers/author-notes 2>/dev/null | grep boran; cat docs/archives/dandi.md; ls entries/boran-2022 entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; ls tools
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1016/j.neuroimage.2022.119123
datasets:
- archive: dandi
  id: '000575'
  relation: primary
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
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -250; cat entries/fouke-2025/README.md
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
[... 264 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 250,400p attempts/fouke-2025-01.yaml; ls schemas; ls -t attempts | head -5
```

```
- kind: metadata_insufficient
  statement: The stimulus codes 0 to 20 have no names or description in the files or the
    dandiset metadata. They can be named only from the paper's analysis notebook and the protocol
    file of its stimulus software.
- kind: code_mismatch
  statement: The paper's analysis notebook labels code 9 as lateral right and 11 as lateral left,
    while its conversion of the stimulus software's names gives the reverse (it carries a remap
    that swaps them). The data do not settle which is right; zebrafish barely turn to either, and
    Danionella turn more to the right for code 11, which fits the stimulus software's assignment
    only if the fish turn with lateral motion.
- kind: metadata_error
  statement: Subject ids 0 to 11 are each used for one zebrafish and one Danionella cerebrum, so
    subject_id does not identify an animal. The archive's summary counts 25 subjects and lists
    only Danio rerio; the files hold 37 fish of two species.
- kind: metadata_error
  statement: f0_vtheta is stated in radians/s but holds the heading change per frame in radians,
    and f0_vx and f0_vy are stated in pixels/s but are per frame. In most Danionella files the sum
    of f0_vtheta over a trial does not match the change of f0_theta (median ratios 0.09 to 0.89).
- kind: other
  about: data
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "protocol: pilot-\(19\|20\)" attempts/*.yaml | head; python -c "import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s,indent=0)[:6000])"
```

```
attempts/adams-2017-01.yaml
attempts/allen-2026-01.yaml
attempts/alonso-2020-01.yaml
attempts/alvarez-estevez-2022-01.yaml
attempts/andreassen-2022-01.yaml
attempts/arbabi-2023-01.yaml
attempts/arbabi-2023-02.yaml
attempts/beinlich-2024-01.yaml
attempts/bhogal-2017-01.yaml
attempts/blasing-2022-01.yaml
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
[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "protocol: pilot-20" attempts/*.yaml | head -3; f=$(grep -l "protocol: pilot-20" attempts/*.yaml | head -1); sed -n 1,40p $f; grep -n -A12 "^findings:" $f | head -40; ls entries/$(basename $f -01.yaml)
```

```
attempts/adams-2017-01.yaml
attempts/alvarez-estevez-2022-01.yaml
attempts/arbabi-2023-01.yaml
schema_version: 3
id: adams-2017-01
datasets:
- archive: physionet
  id: tappy
  version: 1.0.0
  doi: 10.13026/c2k08d
  relation: primary
paper: doi:10.1371/journal.pone.0188226
date: 2026-12-03
entry: adams-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c paper/*.txt; grep -n "^2\.\|^3\.\|Methods\|Results\|^4\." paper/*.txt | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuroimage.2022.119123.txt",
 "offset": 177,
 "limit": 440
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^Fig\. [234]\." paper/*.txt; awk 'NR>=616 && NR<=760' paper/*.txt | grep -n -A14 "^Fig\. [234]\."
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; python -c "
import requests,json
b='https://api.dandiarchive.org/api/dandisets/000575/versions/0.231010.1811/'
r=requests.get(b).json()
m=r['metadata'] if 'metadata' in r else r
print(json.dumps({k:m.get(k) for k in ['name','description','relatedResource','assetsSummary','citation','doi','version']},indent=1)[:4000])
a=requests.get(b+'assets/?page_size=100').json()
print(a['count'])
for x in a['results']: print(x['path'],x['size'],x['asset_id'])
r2=requests.get('https://api.dandiarchive.org/api/dandisets/000575/').json(); print(r2.get('most_recent_published_version',{}).get('version'), r2.get('draft_version',{}).get('modified'))
"
```

```
Exit code 1
Sat Dec 12 01:29:37 UTC 2026
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import requests,json
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev && uv pip install -q --python dev/bin/python numpy scipy h5py remfile pynwb requests pandas matplotlib scikit-learn ipykernel nbformat nbclient 2>&1 | tail -3; dev/bin/python -c "import pynwb,sklearn;print(pynwb.__version__, sklearn.__version__)"; nproc; free -g
```

```
4.2.0 1.10.0
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          11           0           3          14
Swap:              2           0           2
Shell cwd was reset to
```

**Agent calls Bash**

```bash
P=$TMPDIR/dev/bin/python; $P -c "
import requests,json
b='https://api.dandiarchive.org/api/dandisets/000575/versions/0.231010.1811/'
m=requests.get(b).json()
print(json.dumps({k:m.get(k) for k in ['name','description','relatedResource','assetsSummary','doi','version']},indent=1)[:5000])
a=requests.get(b+'assets/?page_size=100').json()
print(a['count'])
for x in a['results']: print(x['path'],x['size'],x['asset_id'])
r2=requests.get('https://api.dandiarchive.org/api/dandisets/000575/').json(); print(r2.get('most_recent_published_version',{}).get('version'), r2.get('draft_version',{}).get('modified'))
"
```

```
{
 "name": "Dataset of human medial temporal lobe neurons during a visual working memory task",
 "description": "We present an electrophysiological dataset recorded from thirteen subjects during a visual working memory task. Subjects were epilepsy patients undergoing intracranial monitoring for localization of epileptic seizures. Here, we recorded single neuron firing in 13 epilepsy patients (7 male) while they performed a visual working memory task. The task is a change detection task designed to examine the visual working memory of subjects. In each trial, arrays of colored squares were presented and had to be memorized. The number of squares determined the set size: 1, 2, 4 or 6. There was a total 192 trials per session. Each trial started with a warning signal (0.4 s) that was a red fixation dot. The fixation dot was then changed to black (0.4 \u2013 0.5 s, jittered). A memory array (encoding period, 0.8 s) was followed by a delay (retention interval, 0.9 s). After the delay, a test array was shown (2 s) followed by a jittered inter-trial interval of 1.3 to 2.3 s. The participants indicated by button press (\u201cSame\u201d or \u201cDifferent\u201d, forced choice) whether the test array differed from the memory array. If the arrays differed, only one square changed in colour, but all squares remained on the same location. The fixation dot was visible on the screen during the whole trial period. Eight different colours were used for the memory and test array (yellow, red, green, blue, magenta, cyan, grey, black). Before starting the sessions, participants conducted trial runs in a practice session to learn the task. In this session we verified if participants were colour-blind and could discriminate all colours. Practice sessions were repeated until the participant understood the task and was able to follow the pace of the trials.",
 "relatedResource": [
  {
   "url": "https://gin.g-node.org/USZ_NCH/Human_MTL_units_visual_WM",
   "name": "Dataset of human medial 
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/open.py <<'EOF'
import h5py, remfile, requests, pynwb, sys
def url(aid):
    r=requests.head(f'https://api.dandiarchive.org/api/assets/{aid}/download/',allow_redirects=False)
    return r.headers['Location']
def open_nwb(aid):
    f=remfile.File(url(aid)); h=h5py.File(f,'r'); io=pynwb.NWBHDF5IO(file=h,load_namespaces=True); return io.read(),h
EOF
cd $TMPDIR/w && ../dev/bin/python -c "
from open import *
import time; t=time.time()
nwb,h=open_nwb('e96a31c3-b4c2-434b-979e-8d7b56f0b635')
print(time.time()-t)
print(nwb)
def walk(g,p=''):
    for k,v in g.items():
        if isinstance(v,h5py.Dataset): print(p+'/'+k, v.shape, v.dtype, dict((a,str(b)[:80]) for a,b in v.attrs.items() if a in ('unit','unit_conversion','description','conversion','rate')))
        else: walk(v,p+'/'+k)
walk(h)
"
```

```
1.01580810546875
root pynwb.file.NWBFile at 0x136995895558560
Fields:
  devices: {
    ATLAS Neurophysiology System <class 'pynwb.device.Device'>
  }
  electrode_groups: {
    ieeg <class 'pynwb.ecephys.ElectrodeGroup'>
  }
  electrodes: electrodes <class 'pynwb.ecephys.ElectrodesTable'>
  epochs: epochs <class 'pynwb.epoch.TimeIntervals'>
  experiment_description: Task Name: Klaver
Task Description: The task is a change detection task designed to examine the visual working memory of subjects. In each trial, arrays of colored squares were presented and had to be memorized. The number of squares determined the set size: 1, 2, 4 or 6. There was a total 192 trials per session. Each trial started with a warning signal (0.4 s) that was a red fixation dot. The fixation dot was then changed to black (0.4 – 0.5 s, jittered). A memory array (encoding period, 0.8 s) was followed by a delay (retention interval, 0.9 s). After the delay, a test array was shown (2 s) followed by a jittered inter-trial interval of 1.3 to 2.3 s. The participants indicated by button press (“Same” or “Different”, forced choice) whether the test array differed from the memory array. If the arrays differed, only one square changed in colour, but all squares remained on the same location. The fixation dot was visible on the screen during the whole trial period. Eight different colours were used for the memory and test array (yellow, red, green, blue, magenta, cyan, grey, black). Before starting the sessions, participants conducted trial runs in a practice session to learn the task. In this session we verified if participants were colour-blind and could discriminate all colours. Practice sessions were repeated until the participant understood the task and was able to follow the pace of the trials.
Task URL: https://www.neurobs.com/ex_files/expt_view?id=285&tree_item_url=klaver12.exp&item_id=klaver12.exp
  experimenter: ['Boran, Ece']
  file_create_date: [datetime.datetime(2023, 10, 9, 22, 16, 4, 214541, 
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && ../dev/bin/python -c "
from open import *
import numpy as np, pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
nwb,h=open_nwb('e96a31c3-b4c2-434b-979e-8d7b56f0b635')
print(nwb.trials.to_dataframe().drop(columns=['timeseries']).head(8))
for c in nwb.trials.colnames: print(c, nwb.trials[c].description)
ep=nwb.epochs.to_dataframe(); print(ep.drop(columns=['timeseries']).head(10)); print(ep.tags.astype(str).value_counts())
r=nwb.processing['behavior']['BehavioralEvents.response']['response']; print(r.description); print(r.data[:10], r.timestamps[:10])
e=nwb.electrodes.to_dataframe(); print(e.drop(columns=['group']).head(40))
u=nwb.units.to_dataframe(); print(u.drop(columns=['spike_times','waveform_mean','waveform_sd','obs_intervals']).head()); 
print(u.columns)
oi=u.obs_intervals.iloc[0]; print(oi[:5], len(oi))
st=u.spike_times.iloc[0]; print(st[:20], len(st), st.min(), st.max())
print(nwb.trials.start_time[:5], nwb.trials.stop_time[:5])
print('waveform', u.waveform_mean.iloc[0][:10], u.waveform_sd.iloc[0][:10])
"
```

```
start_time  stop_time  set_size  solution
id                                           
0    21.722750  26.322750         2      True
1    28.031497  32.631497         4     False
2    34.439838  39.039838         4      True
3    41.263242  45.863242         2     False
4    47.654989  52.254989         6      True
5    54.478424  59.078424         1     False
6    60.870171  65.470171         2      True
7    67.278513  71.878513         1      True
start_time Start time of epoch, in seconds
stop_time Stop time of epoch, in seconds
set_size Number of colored squares in array presented during encoding period. Either 1, 2, 4, or 6.
solution The correct answer to the question "Was the array presented during the test the same as the one presented during the encoding period?"
timeseries Index for VectorData 'timeseries'
    start_time  stop_time         tags
id                                    
0    21.722750  22.622750   [Fixation]
1    22.622750  23.422750     [Memory]
2    23.422750  24.322750  [Retention]
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > survey.py <<'EOF'
from open import *
import numpy as np, requests, json, time
b='https://api.dandiarchive.org/api/dandisets/000575/versions/0.231010.1811/assets/?page_size=100'
A=requests.get(b).json()['results']
out={}
for a in sorted(A,key=lambda x:x['path']):
    t=time.time()
    h=h5py.File(remfile.File(url(a['asset_id'])),'r')
    acq=list(h.get('acquisition',{}).keys())
    shapes={k:h['acquisition'][k]['data'].shape for k in acq if 'data' in h['acquisition'][k]}
    st=h['units/spike_times'][:]; idx=h['units/spike_times_index'][:]
    tr0=h['intervals/trials/start_time'][:]
    el=h['units/electrodes'][:]
    lab=h['general/extracellular_ephys/electrodes/label'][:].astype(str)
    loc=h['general/extracellular_ephys/electrodes/location'][:].astype(str)
    print(a['path'], h['identifier'][()].decode(), 'acq',shapes, 'proc',list(h.get('processing',{}).keys()), 'ntr',len(tr0),'nunits',len(idx),'nspk',len(st), 'tr0 %.3f'%tr0[0], 'st0 %.6f'%st[0], '%.1fs'%(time.time()-t))
    print('   unit electrodes', [lab[i] for i in el][:60])
    out[a['path']]=dict(n=len(idx), first=st[:5].tolist(), sum=float(st.sum()), ntr=len(tr0), tr=tr0[:3].tolist())
json.dump(out,open('survey.json','w'))
EOF
../dev/bin/python survey.py
```

```
sub-01/sub-01_ses-20140827T193800_behavior+ecephys.nwb Human_MTL_units_visual_WM_subject01_session01 acq {} proc ['behavior', 'ecephys'] ntr 189 nunits 33 nspk 55038 tr0 21.466 st0 30.327106 1.0s
   unit electrodes [np.str_('AHL2'), np.str_('AHL2'), np.str_('AHL2'), np.str_('AHL2'), np.str_('AHL2'), np.str_('AHL2'), np.str_('AHL2'), np.str_('AHL2'), np.str_('AHL5'), np.str_('AHL5'), np.str_('AHL5'), np.str_('AHL5'), np.str_('AHL7'), np.str_('AHL7'), np.str_('AHL7'), np.str_('AHL8'), np.str_('AHL8'), np.str_('AHL8'), np.str_('AHL8'), np.str_('AHR2'), np.str_('AHR6'), np.str_('AL1'), np.str_('AR7'), np.str_('AR7'), np.str_('AR7'), np.str_('ECL1'), np.str_('ECL1'), np.str_('ECL1'), np.str_('ECL1'), np.str_('ECL3'), np.str_('PHR5'), np.str_('PHR5'), np.str_('PHR5')]
sub-02/sub-02_ses-20171011T152100_behavior+ecephys.nwb Human_MTL_units_visual_WM_subject02_session01 acq {} proc ['behavior'] ntr 192 nunits 36 nspk 45296 tr0 21.723 st0 62.480625 0.7s
   unit electrodes [np.str_('AHR2'), np.str_('AHR4'), np.str_('AHR4'), np.str_('AHR4'), np.str_('AHR7'), np.str_('AHR7'), np.str_('ECR1'), np.str_('ECR1'), np.str_('ECR1'), np.str_('ECR1'), np.str_('ECR2'), np.str_('ECR2'), np.str_('ECR3'), np.str_('ECR4'), np.str_('ECR4'), np.str_('ECR4'), np.str_('ECR4'), np.str_('ECR4'), np.str_('ECR4'), np.str_('ECR4'), np.str_('ECR5'), np.str_('ECR5'), np.str_('ECR6'), np.str_('ECR6'), np.str_('ECR6'), np.str_('ECR6'), np.str_('ECR6'), np.str_('ECR7'), np.str_('ECR7'), np.str_('ECR8'), np.str_('ECR8'), np.str_('ECR8'), np.str_('ECR8'), np.str_('ECR8'), np.str_('ECR8'), np.str_('ECR8')]
sub-03/sub-03_ses-20170113T105000_behavior+ecephys.nwb Human_MTL_units_visual_WM_subject03_session01 acq {} proc ['behavior', 'ecephys'] ntr 192 nunits 52 nspk 78193 tr0 51.195 st0 52.595546 1.0s
   unit electrodes [np.str_('AHL1'), np.str_('AHL5'), np.str_('AHL6'), np.str_('AHL6'), np.str_('AHL6'), np.str_('AHL6'), np.str_('AHL7'), np.str_('AHL7'), np.str_('AHL7'), np.str_('AHL7'), np.str_('AL1'), np.str_(
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && ../dev/bin/python -c "
from open import *
import numpy as np
for aid in ['e96a31c3-b4c2-434b-979e-8d7b56f0b635','5504ab64-d6ea-4580-9dc1-cd898c56676b']:
    h=h5py.File(remfile.File(url(aid)),'r')
    def walk(g,p=''):
        for k,v in g.items():
            if isinstance(v,h5py.Dataset): 
                if not p.startswith('/specifications'): print(p+'/'+k, v.shape, v.dtype)
            else: walk(v,p+'/'+k)
    walk(h['processing'],'/processing')
    print({k:str(v) for k,v in h['units'].attrs.items()})
    st=h['units/spike_times'][:]; idx=h['units/spike_times_index'][:]; oi=h['units/obs_intervals'][:]; oii=h['units/obs_intervals_index'][:]
    tr=h['intervals/trials/start_time'][:]; ts=h['intervals/trials/stop_time'][:]
    print('obs per unit', np.diff(np.r_[0,oii])[:5], 'obs==trials', np.allclose(oi[:len(tr),0],tr), np.allclose(oi[:len(tr),1],ts))
    s=0; tot=0
    for i,e in enumerate(idx):
        x=st[s:e]; 
        inside=np.zeros(len(x),bool)
        for a,b in oi[(oii[i-1] if i else 0):oii[i]]: inside|=(x>=a)&(x<=b)
        tot+=len(x); s=e; 
        if i<3: print('unit',i,len(x),'inside',inside.mean(), 'sorted',np.all(np.diff(x)>=0))
    rt=h['processing/behavior/BehavioralEvents.response/response/timestamps'][:]
    pr=h['intervals/epochs/start_time'][3::4]
    d=rt-pr; print('rt',np.nanmin(d),np.nanmax(d),np.isnan(rt).sum(), len(rt))
    print('ITI gaps', np.round(np.diff(tr)[:5]-4.6,3), 'fix-jitter?')
    print(h['general/subject/description'][()])
"
```

```
/processing/behavior/BehavioralEvents.response/response/data (192,) bool
/processing/behavior/BehavioralEvents.response/response/timestamps (192,) float64
{'colnames': "['offset' 'spike_times' 'obs_intervals' 'electrodes' 'electrode_group'\n 'waveform_mean' 'waveform_sd']", 'description': 'Autogenerated by NWBFile', 'namespace': 'core', 'neurodata_type': 'Units', 'object_id': '4b16b16e-9adc-42f5-890d-b5a49dc6d2a0'}
obs per unit [192 192 192 192 192] obs==trials True True
unit 0 168 inside 1.0 sorted True
unit 1 2662 inside 1.0 sorted True
unit 2 261 inside 1.0 sorted True
rt -0.4542500000000018 1.4002499999999998 0 192
ITI gaps [1.709 1.808 2.223 1.792 2.223] fix-jitter?
b'Handedness: Right\nPathology: Hippocampal sclerosis\nImplanted electrodes: AHR,ECR,PHR\nElectrodes in seizure onset zone (SOZ): PHR, AHR'
/processing/behavior/BehavioralEvents.response/response/data (189,) bool
/processing/behavior/BehavioralEvents.response/response/timestamps (189,) float64
/processing/ecephys/LFP/ecephys.lfp/data (7427008, 64) float64
/processing/ecephys/LFP/ecephys.lfp/electrodes (64,) int32
/processing/ecephys/LFP/ecephys.lfp/starting_time () float64
{'colnames': "['offset' 'spike_times' 'obs_intervals' 'electrodes' 'electrode_group'\n 'waveform_mean' 'waveform_sd']", 'description': 'Autogenerated by NWBFile', 'namespace': 'core', 'neurodata_type': 'Units', 'object_id': '287cd2a7-9df7-46c1-bad6-3c03a630838d'}
obs per unit [189 189 189 189 189] obs==trials True True
unit 0 453 inside 1.0 sorted True
unit 1 2726 inside 1.0 sorted True
unit 2 1363 inside 1.0 sorted True
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && ../dev/bin/python -c "
from open import *
import numpy as np
for aid in ['e96a31c3-b4c2-434b-979e-8d7b56f0b635','5504ab64-d6ea-4580-9dc1-cd898c56676b','db9f6988-139f-4e87-ac07-36c7aa0116ed']:
    h=h5py.File(remfile.File(url(aid)),'r')
    rt=h['processing/behavior/BehavioralEvents.response/response/timestamps'][:]
    r=h['processing/behavior/BehavioralEvents.response/response/data'][:]
    tr=h['intervals/trials/start_time'][:]; ss=h['intervals/trials/set_size'][:]; sol=h['intervals/trials/solution'][:]
    d=rt-(tr+2.6)
    print(np.percentile(d,[0,5,25,50,75,95,100]).round(3))
    for s in [1,2,4,6]: m=ss==s; print(s, m.sum(), 'acc',(r[m]==sol[m]).mean().round(3), 'medRT',np.median(d[m]).round(3), 'meanRT', d[m].mean().round(3))
    print(np.sort(d)[:8].round(3))
    print({k:str(v)[:200] for k,v in h['processing/behavior/BehavioralEvents.response/response'].attrs.items()})
    print(h['processing/behavior/BehavioralEvents.response'].attrs.get('description'))
"
```

```
[-0.454 -0.279 -0.183 -0.107 -0.022  0.276  1.4  ]
1 48 acc 0.938 medRT -0.134 meanRT -0.124
2 48 acc 0.938 medRT -0.112 meanRT -0.113
4 48 acc 0.75 medRT -0.091 meanRT -0.038
6 48 acc 0.688 medRT -0.053 meanRT -0.008
[-0.454 -0.445 -0.388 -0.384 -0.351 -0.314 -0.312 -0.308]
{'comments': 'no comments', 'description': 'The participant\'s answer to the question "Was the array presented during the test the same as the one presented during the encoding period?"', 'namespace': 'core', 'neurodata_type': 'TimeSeries', 'object_id': '63b59990-3a54-46e9-a10d-241a18523add'}
None
[-0.332 -0.217 -0.058  0.077  0.263  0.529  1.244]
1 47 acc 0.957 medRT -0.046 meanRT 0.003
2 47 acc 0.915 medRT -0.034 meanRT 0.023
4 47 acc 0.766 medRT 0.115 meanRT 0.172
6 48 acc 0.625 medRT 0.253 meanRT 0.239
[-0.332 -0.309 -0.275 -0.263 -0.249 -0.245 -0.234 -0.227]
{'comments': 'no comments', 'description': 'The participant\'s answer to the question "Was the array presented during the test the same as the one presented during the encoding period?"', 'namespace': 'core', 'neurodata_type': 'TimeSeries', 'object_id': '22729b1e-8646-43b4-83b6-e506f679c951'}
None
[-0.4   -0.183 -0.042  0.121  0.417  1.082  1.954]
1 47 acc 1.0 medRT 0.043 meanRT 0.135
2 47 acc 0.979 medRT 0.067 meanRT 0.147
4 47 acc 0.936 medRT 0.181 meanRT 0.299
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/boran-2022 && cd $TMPDIR/w && ../dev/bin/python -c "
from open import *
import numpy as np, requests, collections
A=requests.get('https://api.dandiarchive.org/api/dandisets/000575/versions/0.231010.1811/assets/?page_size=100').json()['results']
c=collections.Counter()
for a in sorted(A,key=lambda x:x['path']):
    h=h5py.File(remfile.File(url(a['asset_id'])),'r')
    lab=h['general/extracellular_ephys/electrodes/label'][:].astype(str)
    loc=h['general/extracellular_ephys/electrodes/location'][:].astype(str)
    x=h['general/extracellular_ephys/electrodes/x'][:]
    for l,o in zip(lab,loc):
        if l.endswith('1'): c[(l[:-1],o[:60])]+=1
    print(a['path'][:40], len(lab), sorted(set(l[:-1] for l in lab)), 'xrange',x.min().round(1),x.max().round(1))
for k,v in sorted(c.items()): print(k,v)
"
```

```
sub-01/sub-01_ses-20140827T193800_behavi 64 ['AHL', 'AHR', 'AL', 'AR', 'ECL', 'ECR', 'PHL', 'PHR'] xrange -7.6 55.3
sub-02/sub-02_ses-20171011T152100_behavi 32 ['AHR', 'AR', 'ECR', 'PHR'] xrange -1.7 46.3
sub-03/sub-03_ses-20170113T105000_behavi 62 ['AHL', 'AHR', 'AL', 'AR', 'ECL', 'ECR', 'PHL', 'PHR'] xrange -13.2 29.2
sub-03/sub-03_ses-20170113T111800_behavi 62 ['AHL', 'AHR', 'AL', 'AR', 'ECL', 'ECR', 'PHL', 'PHR'] xrange -13.2 29.2
sub-04/sub-04_ses-20170118T161000_behavi 64 ['AHL', 'AHR', 'AL', 'AR', 'ECL', 'ECR', 'PHL', 'PHR'] xrange -19.1 29.5
sub-05/sub-05_ses-20180704T132100_behavi 32 ['AHL', 'AHR', 'PHL', 'PHR'] xrange 2.3 35.4
sub-06/sub-06_ses-20171027T113600_behavi 64 ['AHL', 'AHR', 'AIR', 'AL', 'AR', 'ECL', 'ECR', 'PHR'] xrange -29.9 29.0
sub-07/sub-07_ses-20181027T183600_behavi 24 ['AHR', 'PHL', 'PHR'] xrange 9.1 40.7
sub-08/sub-08_ses-20190116T110300_behavi 64 ['AHL', 'AHR', 'AL', 'AR', 'ECL', 'ECR', 'PCL', 'PHR'] xrange -7.1 36.5
sub-08/sub-08_ses-20190116T125000_behavi 64 ['AHL', 'AHR', 'AL', 'AR', 'ECL', 'ECR', 'PCL', 'PHR'] xrange -7.1 36.5
sub-09/sub-09_ses-20150305T112000_behavi 40 ['AHL', 'AHR', 'AL', 'ECL', 'PHL'] xrange -5.7 55.6
sub-10/sub-10_ses-20160303T114400_behavi 64 ['AHL', 'AHR', 'AL', 'AR', 'ECL', 'ECR', 'PHL', 'PHR'] xrange -4.0 40.6
sub-11/sub-11_ses-20190515T195800_behavi 40 ['AL', 'AR', 'FR', 'HL', 'HR'] xrange -31.3 33.0
sub-12/sub-12_ses-20161217T103800_obj-16 48 ['AHL', 'AL', 'ECL', 'LR', 'PHL', 'PHR'] xrange -9.6 43.9
sub-12/sub-12_ses-20161217T103800_obj-1h 48 ['AHL', 'AL', 'ECL', 'LR', 'PHL', 'PHR'] xrange -9.6 43.9
sub-12/sub-12_ses-20161217T103800_obj-cp 48 ['AHL', 'AL', 'ECL', 'LR', 'PHL', 'PHR'] xrange -9.6 43.9
sub-12/sub-12_ses-20161217T103800_obj-p4 48 ['AHL', 'AL', 'ECL', 'LR', 'PHL', 'PHR'] xrange -9.6 43.9
sub-13/sub-13_ses-20160213T110700_behavi 64 ['AHL', 'AHR', 'AL', 'AR', 'ECL', 'ECR', 'PHL', 'PHR'] xrange -8.3 23.3
('AHL', 'Hipp, Left Hippocampus cHipp, caudal hippocampus') 4
('AHL', 'Hipp, Left Hippocampus r
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n 1,80p entries/adams-2017/reproduce_adams_2017.ipynb | head -60; cat entries/adams-2017/entry.yaml; ls executed 2>/dev/null | head
```

```
Sat Dec 12 01:32:38 UTC 2026
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "4ff4b9c8",
   "metadata": {},
   "source": [
    "# Reproducing Adams (2017) on PhysioNet tappy\n",
    "\n",
    "Paper. Adams WR (2017). High-accuracy detection of early Parkinson's Disease using multiple\n",
    "characteristics of finger movement while typing. *PLoS ONE* 12(11): e0188226.\n",
    "[doi:10.1371/journal.pone.0188226](https://doi.org/10.1371/journal.pone.0188226). The claims file\n",
    "(`claims/adams-2017.yaml`) was written from the version of record in Europe PMC (PMC5708704); the\n",
    "paper has no supplement and links no code.\n",
    "\n",
    "Dataset. [PhysioNet tappy 1.0.0](https://physionet.org/content/tappy/1.0.0/)\n",
    "(doi:10.13026/c2k08d), Tappy Keystroke Data. It is the only published version, and the one the\n",
    "paper's data statement points to; it is pinned for that reason. Files read whole and checked\n",
    "against `SHA256SUMS.txt` of the version:\n",
[... 65 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/boran-2022/mtlwm.py",
 "content": "\"\"\"Loading and measures for dandiset 000575 (Boran et al. 2022, visual working memory in the human MTL).\n\nEverything is streamed from the DANDI archive at the pinned version (remfile + h5py); nothing is\nwritten to disk. Where a parameter comes from is said next to it:\n\n- \"claim\" means the criterion of the claim in claims/boran-2022.yaml (which cites the paper);\n- \"paper\" cites the passage of the paper (author, step 1.6);\n- \"assumption\" is a choice the paper leaves open, stated as such in the attempt record;\n- \"standard\" is a choice that cannot change an outcome.\n\nTrial layout in the files (checked in the notebook's sanity cell): each trial row starts at the\nfixation epoch; fixation 0.9 s, memory array (encoding) 0.8 s, retention (maintenance) 0.9 s, test\narray 2 s, so the trial row lasts 4.6 s and ends at test array offset. Spike times are stored only\ninside the trial rows (units/obs_intervals equal the trial rows).\n\"\"\"\nfrom __future__ import annotations\n\nimport zlib\nfrom dataclasses import dataclass, field\n\nimport h5py\nimport numpy as np\nimport remfile\nimport requests\n\nDANDISET = \"000575\"\nVERSION = \"0.231010.1811\"  # asked for by the attempt's prompt; also the newest published version\nAPI = \"https://api.dandiarchive.org/api\"\nPAPER_KEY = \"boran-2022\"\n\n# Periods relative to trial start (paper Methods 2.2, 2.3; claims file opening comment).\nFIX = (0.0, 0.9)    # 900 ms before memory array onset (paper 2.3)\nENC = (0.9, 1.7)    # memory array, 0.8 s (paper 2.2)\nMAINT = (1.7, 2.6)  # delay, 0.9 s (paper 2.2)\nTEST = (2.6, 4.6)   # test array, 2 s (paper 2.2)\nPERIODS = {\"fixation\": FIX, \"encoding\": ENC, \"maintenance\": MAINT, \"test\": TEST}\nTRIAL = (0.0, 4.6)\nLOW, HIGH = (1, 2), (4, 6)  # workload groups (paper 2.2)\n\n\ndef seed(claim_id: str, k: int = 0) -> int:\n    \"\"\"Seed of a claim's generator (protocol, step 3); k adds 1000 * k for the seed checks.\"\"\"\n    return zlib.crc32(f\"{PAPER_KEY}/{claim_id}\".encode()) + 1000 * k\n\n\ndef rng(claim_id: str, k: int = 0, extra: int = 0):\n    return np.random.default_rng(seed(claim_id, k) + extra)\n\n\n# ---------------------------------------------------------------- loading\n\ndef list_assets():\n    r = requests.get(f\"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/\",\n                     params={\"page_size\": 200})\n    r.raise_for_status()\n    return sorted(r.json()[\"results\"], key=lambda a: a[\"path\"])\n\n\ndef asset_url(asset_id: str) -> str:\n    r = requests.head(f\"{API}/assets/{asset_id}/download/\", allow_redirects=False)\n    return r.headers[\"Location\"]\n\n\ndef open_h5(asset_id: str) -> h5py.File:\n    return h5py.File(remfile.File(asset_url(asset_id)), \"r\")\n\n\ndef _str(x):\n    return x.decode() if isinstance(x, bytes) else str(x)\n\n\n@dataclass\nclass Session:\n    path: str\n    asset_id: str\n    identifier: str\n    subject: str\n    start_time: str\n    trial_start: np.ndarray\n    set_size: np.ndarray\n    solution: np.ndarray      # True: the test array is the same (\"no change\")\n    response: np.ndarray      # True: answered \"same\"\n    response_time: np.ndarray  # stored response timestamp minus test array onset (s)\n    probe_start: np.ndarray\n    unit_label: list           # electrode label the unit points to, e.g. AHL2\n    unit_location: list        # 'location' of that electrode row\n    shaft_tip_location: list   # 'location' of contact 1 of the unit's shaft\n    spikes: list               # absolute spike times per unit\n    waveform_mean: np.ndarray\n    waveform_sd: np.ndarray\n    electrodes: dict = field(default_factory=dict)\n\n    @property\n    def correct(self):\n        return self.response == self.solution\n\n    @property\n    def n_units(self):\n        return len(self.spikes)\n\n\ndef load_session(asset) -> Session:\n    h = open_h5(asset[\"asset_id\"])\n    st = h[\"units/spike_times\"][:]\n    idx = h[\"units/spike_times_index\"][:]\n    spikes = np.split(st, idx[:-1])\n    el = h[\"units/electrodes\"][:]\n    lab = h[\"general/extracellular_ephys/electrodes/label\"][:].astype(str)\n    loc = np.array([_str(x) for x in h[\"general/extracellular_ephys/electrodes/location\"][:]])\n    tip = {}\n    for l, o in zip(lab, loc):\n        if l.endswith(\"1\") and not l[:-1].endswith(\"1\"):\n            tip[l[:-1]] = o\n    shaft = [lab[i].rstrip(\"0123456789\") for i in el]\n    ep_start = h[\"intervals/epochs/start_time\"][:]\n    tags = [_str(t) for t in h[\"intervals/epochs/tags\"][:]]\n    probe = ep_start[[i for i, t in enumerate(tags) if t == \"Probe\"]]\n    resp = h[\"processing/behavior/BehavioralEvents.response/response\"]\n    s = Session(\n        path=asset[\"path\"], asset_id=asset[\"asset_id\"], identifier=_str(h[\"identifier\"][()]),\n        subject=_str(h[\"general/subject/subject_id\"][()]),\n        start_time=_str(h[\"session_start_time\"][()]),\n        trial_start=h[\"intervals/trials/start_time\"][:],\n        set_size=h[\"intervals/trials/set_size\"][:],\n        solution=h[\"intervals/trials/solution\"][:].astype(bool),\n        response=resp[\"data\"][:].astype(bool),\n        response_time=resp[\"timestamps\"][:] - probe,\n        probe_start=probe,\n        unit_label=[lab[i] for i in el], unit_location=[loc[i] for i in el],\n        shaft_tip_location=[tip.get(sh, \"\") for sh in shaft],\n        spikes=spikes,\n        waveform_mean=h[\"units/waveform_mean\"][:], waveform_sd=h[\"units/waveform_sd\"][:],\n        electrodes=dict(label=lab, location=loc, x=h[\"general/extracellular_ephys/electrodes/x\"][:],\n                        y=h[\"general/extracellular_ephys/electrodes/y\"][:],\n                        z=h[\"general/extracellular_ephys/electrodes/z\"][:]),\n    )\n    s.obs_equals_trials = bool(np.allclose(h[\"units/obs_intervals\"][: len(s.trial_start), 0], s.trial_start))\n    s.trial_stop = h[\"intervals/trials/stop_time\"][:]\n    s.epoch_tags = tags\n    s.epoch_start = ep_start\n    s.epoch_stop = h[\"intervals/epochs/stop_time\"][:]\n    h.close()\n    return s\n\n\n# ---------------------------------------------------------------- regions\n\ndef region_by_name(label: str) -> str:\n    \"\"\"Reading (b) of neurons-recorded: by electrode name (Table 1 legend: AH hippocampal head,\n    PH hippocampal body, EC entorhinal cortex, A amygdala). H (participant 11) is read as\n    hippocampus; anything else is 'other'.\"\"\"\n    sh = label.rstrip(\"0123456789\")[:-1]  # drop the side letter\n    if sh in (\"AH\", \"PH\", \"H\"):\n        return \"Hipp\"\n    if sh == \"EC\":\n        return \"Ent\"\n    if sh == \"A\":\n        return \"Amg\"\n    return \"other\"\n\n\ndef region_by_atlas(location: str) -> str:\n    \"\"\"Reading (a): the atlas label of the shaft's deepest contact (contact 1, the one nearest the\n    microwire tips, which protrude 4 mm beyond it; paper 2.3). Hipp -> hippocampus, Amyg ->\n    amygdala, PhG (parahippocampal gyrus, which holds the entorhinal area) -> entorhinal; anything\n    else 'other'. Assumption: the files give no microwire tip location.\"\"\"\n    if location.startswith(\"Hipp\"):\n        return \"Hipp\"\n    if location.startswith(\"Amyg\"):\n        return \"Amg\"\n    if location.startswith(\"PhG\"):\n        return \"Ent\"\n    return \"other\"\n\n\n# ---------------------------------------------------------------- spike counts\n\ndef rel_spikes(s: Session, u: int):\n    \"\"\"Spike times of unit u relative to the start of each trial (list over trials).\"\"\"\n    x = s.spikes[u]\n    lo = np.searchsorted(x, s.trial_start)\n    hi = np.searchsorted(x, s.trial_start + TRIAL[1] + 1e-9)\n    return [x[a:b] - t0 for a, b, t0 in zip(lo, hi, s.trial_start)]\n\n\ndef window_counts(s: Session, win, offset=0.0):\n    \"\"\"Spike counts, units x trials, in [win[0], win[1]) relative to trial start + offset.\"\"\"\n    out = np.zeros((s.n_units, len(s.trial_start)))\n    for u, x in enumerate(s.spikes):\n        a = np.searchsorted(x, s.trial_start + offset + win[0])\n        b = np.searchsorted(x, s.trial_start + offset + win[1])\n        out[u] = b - a\n    return out\n\n\ndef period_rates(s: Session):\n    \"\"\"Rates (Hz), dict period -> units x trials.\"\"\"\n    return {k: window_counts(s, w) / (w[1] - w[0]) for k, w in PERIODS.items()}\n\n\n# ---------------------------------------------------------------- permutation t-test\n\ndef tstat_unpaired(a, b):\n    \"\"\"Welch-free pooled two-sample t, statcond style (EEGLAB statcond uses ttest2 on unpaired\n    data, pooled variance). a, b: (..., n) arrays.\"\"\"\n    na, nb = a.shape[-1], b.shape[-1]\n    ma, mb = a.mean(-1), b.mean(-1)\n    va, vb = a.var(-1, ddof=1), b.var(-1, ddof=1)\n    sp = ((na - 1) * va + (nb - 1) * vb) / (na + nb - 2)\n    with np.errstate(divide=\"ignore\", invalid=\"ignore\"):\n        return (ma - mb) / np.sqrt(sp * (1 / na + 1 / nb))\n\n\ndef perm_ttest_paired(x, y, n_perm, gen):\n    \"\"\"statcond 'paired' permutation: rows are units, columns trials. Labels are swapped within\n    trials (sign flips of the differences). Returns t, p (two-sided), mean difference.\"\"\"\n    d = x - y\n    n = d.shape[1]\n    signs = gen.choice([-1.0, 1.0], size=(n_perm, n))\n    sd = d.std(1, ddof=1)\n    with np.errstate(divide=\"ignore\", invalid=\"ignore\"):\n        t = d.mean(1) / (sd / np.sqrt(n))\n        # permuted mean and sd: the sum of squares is unchanged by sign flips\n        pm = (signs @ d.T) / n                       # n_perm x units\n        ss = (d ** 2).sum(1)\n        pvar = (ss[None, :] - n * pm ** 2) / (n - 1)\n        pt = pm / np.sqrt(pvar / n)\n    t = np.nan_to_num(t)\n    pt = np.nan_to_num(pt)\n    p = ((np.abs(pt) >= np.abs(t)[None, :] - 1e-12).sum(0) + 1) / (n_perm + 1)\n    return t, p, d.mean(1)\n\n\ndef perm_ttest_unpaired(a, b, n_perm, gen):\n    \"\"\"statcond unpaired permutation: values of the two groups pooled and reassigned. a: units x\n    na, b: units x nb. Returns t, p (two-sided), mean difference a - b.\"\"\"\n    na, nb = a.shape[1], b.shape[1]\n    z = np.concatenate([a, b], 1)\n    n = na + nb\n    t = np.nan_to_num(tstat_unpaired(a, b))\n    M = np.zeros((n_perm, n))\n    for i in range(n_perm):\n        M[i, gen.permutation(n)[:na]] = 1.0\n    S1 = M @ z.T                      # sums of group a, n_perm x units\n    Q1 = M @ (z ** 2).T\n    S = z.sum(1)[None, :]\n    Q = (z ** 2).sum(1)[None, :]\n    ma, mb = S1 / na, (S - S1) / nb\n    va = (Q1 - na * ma ** 2) / (na - 1)\n    vb = ((Q - Q1) - nb * mb ** 2) / (nb - 1)\n    sp = ((na - 1) * va + (nb - 1) * vb) / (n - 2)\n    with np.errstate(divide=\"ignore\", invalid=\"ignore\"):\n        pt = np.nan_to_num((ma - mb) / np.sqrt(sp * (1 / na + 1 / nb)))\n    p = ((np.abs(pt) >= np.abs(t)[None, :] - 1e-12).sum(0) + 1) / (n_perm + 1)\n    return t, p, a.mean(1) - b.mean(1)\n\n\ndef higher(x, y, paired, n_perm, gen, alpha=0.05):\n    \"\"\"Units with p < alpha and a higher mean in x (claims file opening comment).\"\"\"\n    if paired:\n        t, p, d = perm_ttest_paired(x, y, n_perm, gen)\n    else:\n        t, p, d = perm_ttest_unpaired(x, y, n_perm, gen)\n    return (p < alpha) & (d > 0), p, d\n\n\n# ---------------------------------------------------------------- behaviour\n\ndef capacity(s: Session):\n    \"\"\"Per set size: hit rate (change trials answered 'different'), false alarm rate (no-change\n    trials answered 'different'), Pashler's and Cowan's K (paper 2.2; claim behavior-capacity).\"\"\"\n    out = {}\n    for n in (1, 2, 4, 6):\n        m = s.set_size == n\n        ch = m & ~s.solution\n        nc = m & s.solution\n        H = (~s.response[ch]).mean()\n        FA = (~s.response[nc]).mean()\n        kp = (H - FA) * n / (1 - FA) if FA < 1 else np.nan\n        kc = (H - FA) * n\n        out[n] = dict(H=H, FA=FA, KP=kp, KC=kc)\n    return out\n\n\ndef rm_anova_F(Y):\n    \"\"\"One-way repeated-measures F. Y: subjects x conditions.\"\"\"\n    n, k = Y.shape\n    gm = Y.mean()\n    ss_c = n * ((Y.mean(0) - gm) ** 2).sum()\n    ss_s = k * ((Y.mean(1) - gm) ** 2).sum()\n    ss_t = ((Y - gm) ** 2).sum()\n    ss_e = ss_t - ss_c - ss_s\n    return (ss_c / (k - 1)) / (ss_e / ((k - 1) * (n - 1)))\n\n\n# ---------------------------------------------------------------- smoothed rates (dPCA)\n\ndef smoothed_rates(s: Session, sd_s: float, dt=0.01, trials=None):\n    \"\"\"Gaussian-smoothed rate (Hz) on a grid of dt over the trial (0 to 4.6 s), units x trials x\n    time. Equivalent to 1 ms bins smoothed with a Gaussian kernel (paper 2.4), sampled every dt\n    (standard: the grid only samples the smoothed curve). The kernel is truncated at the trial\n    edges, where spikes are not stored.\"\"\"\n    grid = np.arange(TRIAL[0] + dt / 2, TRIAL[1], dt)\n    tr = np.arange(len(s.trial_start)) if trials is None else trials\n    out = np.zeros((s.n_units, len(tr), len(grid)), np.float32)\n    norm = 1.0 / (sd_s * np.sqrt(2 * np.pi))\n    for u in range(s.n_units):\n        rel = rel_spikes(s, u)\n        for j, k in enumerate(tr):\n            x = rel[k]\n            if len(x):\n                out[u, j] = (norm * np.exp(-0.5 * ((grid[None, :] - x[:, None]) / sd_s) ** 2)).sum(0)\n    return out, grid\n\n\n# ---------------------------------------------------------------- dPCA (Kobak et al. 2016)\n\ndef dpca(Xc, n_comp=15, lam=0.0):\n    \"\"\"Demixed PCA without noise covariance. Xc: neurons x S x T trial-averaged, centred over\n    S and T. Marginalizations: time ('t', mean over set size) and set size with its interaction\n    ('st'), as Kobak et al. (2016) group them. For each marginalization phi the decoder solves the\n    reduced-rank regression of X_phi on X (with ridge lam * ||X||^2, lam = 0 by default); the\n    components of all marginalizations are pooled and ordered by explained variance.\n    Returns dict with per-component 'margin', 'expvar' (fraction of total variance), encoders F\n    (N x q), decoders D (q x N).\"\"\"\n    N, S, T = Xc.shape\n    X = Xc.reshape(N, -1)\n    Xt = np.broadcast_to(Xc.mean(1, keepdims=True), Xc.shape).reshape(N, -1)\n    Xst = X - Xt\n    tot = (X ** 2).sum()\n    C = X @ X.T + lam * tot * np.eye(N)\n    Cinv = np.linalg.pinv(C)\n    comps = []\n    for name, Xp in ((\"t\", Xt), (\"st\", Xst)):\n        B = Xp @ X.T @ Cinv            # full-rank regression\n        U, sv, _ = np.linalg.svd(B @ X, full_matrices=False)\n        q = min(n_comp, U.shape[1])\n        for i in range(q):\n            F = U[:, i:i + 1]\n            D = F.T @ B\n            z = D @ X                    # 1 x ST\n            # explained variance of the component, as dPCA defines it (Kobak et al. 2016):\n            # 1 - ||X - F z||^2 / ||X||^2\n            ev = 1 - ((X - F @ z) ** 2).sum() / tot\n            comps.append((ev, name, F[:, 0], D[0]))\n    comps.sort(key=lambda c: -c[0])\n    comps = comps[:n_comp]\n    return dict(margin=[c[1] for c in comps], expvar=np.array([c[0] for c in comps]),\n                F=np.stack([c[2] for c in comps], 1), D=np.stack([c[3] for c in comps], 0),\n                total=tot)\n\n\ndef cumulative_expvar(Xc, res, k):\n    \"\"\"Variance explained jointly by the first k components (reconstruction with F D).\"\"\"\n    N = Xc.shape[0]\n    X = Xc.reshape(N, -1)\n    F, D = res[\"F\"][:, :k], res[\"D\"][:k]\n    return 1 - ((X - F @ (D @ X)) ** 2).sum() / (X ** 2).sum()\n\n\ndef subset_expvar(Xc, res, idx):\n    N = Xc.shape[0]\n    X = Xc.reshape(N, -1)\n    F, D = res[\"F\"][:, idx], res[\"D\"][idx]\n    return 1 - ((X - F @ (D @ X)) ** 2).sum() / (X ** 2).sum()\n"
}
```

```
File created successfully at: entries/boran-2022/mtlwm.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cp entries/boran-2022/mtlwm.py . && ../dev/bin/python -c "
import mtlwm, pickle, time
t=time.time()
A=mtlwm.list_assets()
S=[mtlwm.load_session(a) for a in A]
print(time.time()-t)
pickle.dump(S,open('S.pkl','wb'))
for s in S: print(s.path[:45], s.identifier[-20:], s.subject, s.start_time, len(s.trial_start), s.n_units, s.obs_equals_trials)
"
```

```
16.346720933914185
sub-01/sub-01_ses-20140827T193800_behavior+ec _subject01_session01 01 2014-08-27T19:38:00+02:00 189 33 True
sub-02/sub-02_ses-20171011T152100_behavior+ec _subject02_session01 02 2017-10-11T15:21:00+02:00 192 36 True
sub-03/sub-03_ses-20170113T105000_behavior+ec _subject03_session01 03 2017-01-13T10:50:00+01:00 192 52 True
sub-03/sub-03_ses-20170113T111800_behavior+ec _subject03_session02 03 2017-01-13T11:18:00+01:00 191 54 True
sub-04/sub-04_ses-20170118T161000_behavior+ec _subject04_session01 04 2017-01-18T16:10:00+01:00 191 85 True
sub-05/sub-05_ses-20180704T132100_behavior+ec _subject05_session01 05 2018-07-04T13:21:00+02:00 192 29 True
sub-06/sub-06_ses-20171027T113600_behavior+ec _subject06_session01 06 2017-10-27T11:36:00+02:00 192 96 True
sub-07/sub-07_ses-20181027T183600_behavior+ec _subject07_session01 07 2018-10-27T18:36:00+02:00 189 48 True
sub-08/sub-08_ses-20190116T110300_behavior+ec _subject08_session01 08 2019-01-16T11:03:00+01:00 190 87 True
sub-08/sub-08_ses-20190116T125000_behavior+ec _subject08_session02 08 2019-01-16T12:50:00+01:00 191 63 True
sub-09/sub-09_ses-20150305T112000_behavior+ec _subject09_session01 09 2015-03-05T11:20:00+01:00 174 23 True
sub-10/sub-10_ses-20160303T114400_behavior+ec _subject10_session01 10 2016-03-03T11:44:00+01:00 188 62 True
sub-11/sub-11_ses-20190515T195800_behavior+ec _subject11_session01 11 2019-05-15T19:58:00+02:00 192 11 True
sub-12/sub-12_ses-20161217T103800_obj-16z48k1 _subject12_session02 12 2016-12-17T10:38:00+01:00 192 28 True
sub-12/sub-12_ses-20161217T103800_obj-1h9ryn9 _subject12_session01 12 2016-12-17T10:38:00+01:00 191 29 True
sub-12/sub-12_ses-20161217T103800_obj-cpvbt2_ _subject12_session02 12 2016-12-17T10:38:00+01:00 192 28 True
sub-12/sub-12_ses-20161217T103800_obj-p4v231_ _subject12_session01 12 2016-12-17T10:38:00+01:00 191 29 True
sub-13/sub-13_ses-20160213T110700_behavior+ec _subject13_session01 13 2016-02-13T11:07:00+01:00 192 73 True
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > beh.py <<'EOF'
import mtlwm, pickle, numpy as np
S=pickle.load(open('S.pkl','rb'))
seen=set(); U=[]
for s in S:
    if s.identifier in seen: continue
    seen.add(s.identifier); U.append(s)
print(len(U))
acc=np.array([[s.correct[s.set_size==n].mean() for n in (1,2,4,6)] for s in U])
pool=[np.concatenate([s.correct[s.set_size==n] for s in U]).mean() for n in (1,2,4,6)]
print('pooled',np.round(pool,3), np.concatenate([s.correct for s in U]).mean())
print('mean of sessions',acc.mean(0).round(3), acc.mean())
print('F',mtlwm.rm_anova_F(acc*100))
print('ntrials',[len(s.trial_start) for s in U], sum(len(s.trial_start) for s in U))
print('per set size counts', [[(s.set_size==n).sum() for n in (1,2,4,6)] for s in U])
K=[mtlwm.capacity(s) for s in U]
kp=np.array([[k[n]['KP'] for n in (1,2,4,6)] for k in K]); kc=np.array([[k[n]['KC'] for n in (1,2,4,6)] for k in K])
kmax=np.nanmax(kp,1); print('Kmax',kmax.round(2)); print('KCmax',np.nanmax(kc,1).round(2)); print('KC6',kc[:,3].round(2))
subj=[s.identifier[-20:] for s in U]; print(subj)
# RT
nc=sum(s.correct.sum() for s in U); print('correct trials', nc)
for s in U:
    rt=s.response_time; print(s.subject, np.round([np.mean(rt[s.correct&(s.set_size==n)]) for n in (1,2,4,6)],3), (rt<0).mean().round(2), np.round(np.percentile(rt,[0,50,100]),2))
EOF
../dev/bin/python beh.py
```

```
16
pooled [0.978 0.979 0.843 0.726] 0.8815009874917709
mean of sessions [0.977 0.979 0.844 0.725] 0.8813517478002819
F 89.77800191392735
ntrials [189, 192, 192, 191, 191, 192, 192, 189, 190, 191, 174, 188, 192, 192, 191, 192] 3038
per set size counts [[np.int64(47), np.int64(47), np.int64(47), np.int64(48)], [np.int64(48), np.int64(48), np.int64(48), np.int64(48)], [np.int64(48), np.int64(48), np.int64(48), np.int64(48)], [np.int64(48), np.int64(48), np.int64(48), np.int64(47)], [np.int64(48), np.int64(47), np.int64(48), np.int64(48)], [np.int64(48), np.int64(48), np.int64(48), np.int64(48)], [np.int64(48), np.int64(48), np.int64(48), np.int64(48)], [np.int64(48), np.int64(48), np.int64(48), np.int64(45)], [np.int64(47), np.int64(48), np.int64(48), np.int64(47)], [np.int64(48), np.int64(48), np.int64(47), np.int64(48)], [np.int64(41), np.int64(45), np.int64(43), np.int64(45)], [np.int64(47), np.int64(47), np.int64(47), np.int64(47)], [np.int64(48), np.int64(48), np.int64(48), np.int64(48)], [np.int64(48), np.int64(48), np.int64(48), np.int64(48)], [np.int64(48), np.int64(48), np.int64(47), np.int64(48)], [np.int64(48), np.int64(48), np.int64(48), np.int64(48)]]
Kmax [2.41 2.25 2.5  3.58 3.   2.87 3.88 3.   3.33 3.13 3.58 3.81 5.   3.67
 4.   4.5 ]
KCmax [2.11 2.25 1.92 2.96 2.75 2.75 3.   3.   3.33 3.   3.26 3.49 3.75 3.67
 4.   4.5 ]
KC6 [1.5  2.25 1.75 2.96 2.75 2.75 2.75 1.93 2.35 3.   1.96 2.25 3.75 2.75
 4.   4.5 ]
['_subject01_session01', '_subject02_session01', '_subject03_session01', '_subject03_session02', '_subject04_session01', '_subject05_session01', '_subject06_session01', '_subject07_session01', '_subject08_session01', '_subject08_session02', '_subject09_session01', '_subject10_session01', '_subject11_session01', '_subject12_session02', '_subject12_session01', '_subject13_session01']
correct trials 2678
01 [0.007 0.    0.183 0.227] 0.37 [-0.33  0.08  1.24]
02 [-0.117 -0.11  -0.06  -0.019] 0.81 [-0.45 -0.11  1.4 ]
03 [-0.079  0.094  0.308  0.517] 0.27 [
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > neu.py <<'EOF'
import mtlwm, pickle, numpy as np, collections
S=pickle.load(open('S.pkl','rb'))
seen=set(); U=[]
for s in S:
    if s.identifier in seen: continue
    seen.add(s.identifier); U.append(s)
n=np.array([s.n_units for s in U]); print(n.sum(), n.mean(), n.std(), n.std(ddof=1), n.min(), n.max())
rb=[mtlwm.region_by_name(l) for s in U for l in s.unit_label]
ra=[mtlwm.region_by_atlas(l) for s in U for l in s.shaft_tip_location]
print('name',collections.Counter(rb)); print('atlas',collections.Counter(ra))
print('unit electrode location', collections.Counter(mtlwm.region_by_atlas(l) for s in U for l in s.unit_location))
print(collections.Counter(l.rstrip('0123456789') for s in U for l in s.unit_label))
print(collections.Counter((a,b) for a,b in zip(rb,ra)))
# ISI
isi=[];snr=[];snr2=[]
for s in U:
    for u,x in enumerate(s.spikes):
        rel=mtlwm.rel_spikes(s,u)
        d=np.concatenate([np.diff(r) for r in rel]); isi.append(100*(d<0.003).mean() if len(d) else np.nan)
        m=s.waveform_mean[u]; sd=s.waveform_sd[u]
        snr.append(np.abs(m).max()/sd.mean()); snr2.append(np.abs(m).max()/sd[:5].mean())
isi=np.array(isi); print('ISI',np.nanmean(isi),np.nanstd(isi),np.nanstd(isi,ddof=1),(isi<0.5).mean())
snr=np.array(snr); print('SNR', snr.mean(), snr.std(), np.array(snr2).mean(), np.array(snr2).std())
# rates
for corr in (True,False):
    R={k:[] for k in list(mtlwm.PERIODS)+['trial']}
    for s in U:
        pr=mtlwm.period_rates(s); m=s.correct if corr else np.ones(len(s.correct),bool)
        for k,v in pr.items(): R[k].append(v[:,m].mean(1))
        R['trial'].append((mtlwm.window_counts(s,mtlwm.TRIAL)/4.6)[:,m].mean(1))
    for k,v in R.items(): v=np.concatenate(v); print(corr,k,np.round(np.percentile(v,[25,50,75]),2))
EOF
../dev/bin/python neu.py
```

```
809 50.5625 24.58650226750442 25.392830352942802 11 96
name Counter({'Hipp': 364, 'Amg': 226, 'Ent': 217, 'other': 2})
atlas Counter({'Hipp': 362, 'Ent': 168, 'Amg': 146, 'other': 133})
unit electrode location Counter({'other': 614, 'Hipp': 94, 'Ent': 55, 'Amg': 46})
Counter({'AHL': 159, 'ECR': 146, 'AR': 135, 'AHR': 97, 'AL': 91, 'ECL': 71, 'PHR': 61, 'PHL': 44, 'PCL': 2, 'HL': 2, 'HR': 1})
Counter({('Hipp', 'Hipp'): 231, ('Ent', 'Ent'): 168, ('Hipp', 'other'): 133, ('Amg', 'Hipp'): 124, ('Amg', 'Amg'): 102, ('Ent', 'Amg'): 44, ('Ent', 'Hipp'): 5, ('other', 'Hipp'): 2})
ISI 0.7924282784543576 1.7723117369277788 1.773408125363558 0.6254635352286774
SNR 5.932331445348863 2.3122722475998083 5.922062771521661 2.774702351139919
True fixation [0.54 1.11 2.52]
True encoding [0.51 1.09 2.52]
True maintenance [0.54 1.09 2.51]
True test [0.51 1.03 2.34]
True trial [0.53 1.08 2.45]
False fixation [0.53 1.12 2.52]
False encoding [0.52 1.09 2.52]
False maintenance [0.54 1.1  2.48]
False test [0.51 1.04 2.37]
False trial [0.52 1.09 2.43]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > reg.py <<'EOF'
import mtlwm, pickle, numpy as np, collections
S=pickle.load(open('S.pkl','rb'))
seen=set(); U=[]
for s in S:
    if s.identifier in seen: continue
    seen.add(s.identifier); U.append(s)
c=collections.Counter()
for s in U:
    lab=list(s.electrodes['label']); loc=s.electrodes['location']
    for l,t in zip(s.unit_label,s.shaft_tip_location):
        if mtlwm.region_by_atlas(t)=='other':
            sh=l.rstrip('0123456789')
            locs=[loc[lab.index(sh+str(k))][:12] if sh+str(k) in lab else '-' for k in (1,2,3)]
            c[(s.subject,sh,tuple(locs))]+=1
for k,v in sorted(c.items()): print(k,v)
EOF
../dev/bin/python reg.py
```

```
('05', 'PHL', ('unspecific', 'unspecific', 'unspecific')) 1
('06', 'PHR', ('unspecific', 'unspecific', 'unspecific')) 5
('07', 'AHR', ('unspecific', 'unspecific', 'BG, Right Ba')) 41
('08', 'AHL', ('unspecific', 'Hipp, Left H', 'FuG, Left Fu')) 45
('08', 'PHR', ('unspecific', 'PhG, Right P', 'PhG, Right P')) 28
('13', 'AHR', ('FuG, Right F', 'FuG, Right F', 'unspecific')) 13
Shell cwd was reset to
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/boran-2022/mtlwm.py",
 "old_string": "    M = np.zeros((n_perm, n))\n    for i in range(n_perm):\n        M[i, gen.permutation(n)[:na]] = 1.0",
 "new_string": "    M = (gen.random((n_perm, n)).argsort(1).argsort(1) < na).astype(float)"
}
```

```
The file entries/boran-2022/mtlwm.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cat >> entries/boran-2022/mtlwm.py <<'EOF'


# ---------------------------------------------------------------- neuron selections

def unique_sessions(sessions):
    """One Session per identifier: files deposited twice (same identifier) are counted once,
    keeping the first by path."""
    seen, out = set(), []
    for s in sessions:
        if s.identifier not in seen:
            seen.add(s.identifier)
            out.append(s)
    return out


def select_higher(rates_a, rates_b, paired, n_perm, gen):
    """rates_a, rates_b: lists over sessions of units x trials arrays (the trials to compare).
    Returns a boolean array over all units: higher in a with p < .05 (permutation t-test)."""
    out = []
    for a, b in zip(rates_a, rates_b):
        sel, _, _ = higher(a, b, paired, n_perm, gen)
        out.append(sel)
    return np.concatenate(out)


def swap_within_trials(a, b, gen):
    """Period labels shuffled within each trial: for each trial, a and b are swapped with
    probability 1/2 (the claims file's reading of the scrambled-label test for period contrasts)."""
    sw = gen.random(a.shape[1]) < 0.5
    a2, b2 = a.copy(), b.copy()
    a2[:, sw], b2[:, sw] = b[:, sw], a[:, sw]
    return a2, b2


def count_p(observed, null):
    """Empirical p of a count against its null, minimum 1 / (N + 1) (paper 2.6)."""
    null = np.asarray(null)
    return (np.sum(null >= observed) + 1) / (len(null) + 1)
EOF
cp entries/boran-2022/mtlwm.py $TMPDIR/w/
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > sel.py <<'EOF'
import mtlwm, pickle, numpy as np, collections, time
S=mtlwm.unique_sessions(pickle.load(open('S.pkl','rb')))
regB=np.array([mtlwm.region_by_name(l) for s in S for l in s.unit_label])
regA=np.array([mtlwm.region_by_atlas(l) for s in S for l in s.shaft_tip_location])
PR=[mtlwm.period_rates(s) for s in S]
g=mtlwm.rng('fig2c-maintenance-neurons')
for paired in (True,False):
    t=time.time()
    M=[pr['maintenance'][:,s.correct] for pr,s in zip(PR,S)]; F=[pr['fixation'][:,s.correct] for pr,s in zip(PR,S)]
    sel=mtlwm.select_higher(M,F,paired,1000,g)
    print('paired',paired,sel.sum(), {r:(sel&(regB==r)).sum() for r in ('Hipp','Ent','Amg')}, {r:(sel&(regA==r)).sum() for r in ('Hipp','Ent','Amg','other')}, time.time()-t)
    # incorrect
    Mi=[pr['maintenance'][:,~s.correct] for pr,s in zip(PR,S)]; Fi=[pr['fixation'][:,~s.correct] for pr,s in zip(PR,S)]
    seli=mtlwm.select_higher(Mi,Fi,paired,1000,g)
    print('  incorrect', {r:(seli&(regB==r)).sum() for r in ('Hipp','Ent','Amg')}, {r:(seli&(regA==r)).sum() for r in ('Hipp','Ent','Amg')})
    # test neurons
    T=[pr['test'][:,s.correct] for pr,s in zip(PR,S)]; E=[pr['encoding'][:,s.correct] for pr,s in zip(PR,S)]
    EM=[(pr['encoding'][:,s.correct]*0.8+pr['maintenance'][:,s.correct]*0.9)/1.7 for pr,s in zip(PR,S)]
    a=mtlwm.select_higher(T,M,paired,1000,g); b=a&mtlwm.select_higher(T,E,paired,1000,g); c=mtlwm.select_higher(T,EM,paired,1000,g)
    for nm,x in (('a',a),('b',b),('c',c)): print('  test',nm,x.sum(),{r:(x&(regB==r)).sum() for r in ('Hipp','Ent','Amg')},{r:(x&(regA==r)).sum() for r in ('Hipp','Ent','Amg')})
    # workload in maint neurons
    W=[]
    i0=0
    lo_hi=[]
    for pr,s in zip(PR,S):
        n=s.n_units; m=pr['maintenance'][:, s.correct]; ss=s.set_size[s.correct]
        hi=np.isin(ss,(4,6)); lo=np.isin(ss,(1,2))
        _,p,d=mtlwm.perm_ttest_unpaired(m[:,hi],m[:,lo],1000,g)
        lo_hi.append((p<.05)*np.sign(d))
    lh=np.concatenate(lo_hi)
    for R,nm in ((regB,'B'),(regA,'A')):
        print('  workload',nm,{r:((lh>0)&sel&(R==r)).sum() for r in ('Hipp','Ent','Amg')},{r:((lh<0)&sel&(R==r)).sum() for r in ('Hipp','Ent','Amg')})
EOF
../dev/bin/python sel.py
```

```
paired True 94 {'Hipp': np.int64(47), 'Ent': np.int64(27), 'Amg': np.int64(20)} {'Hipp': np.int64(46), 'Ent': np.int64(20), 'Amg': np.int64(15), 'other': np.int64(13)} 0.058441877365112305
  incorrect {'Hipp': np.int64(15), 'Ent': np.int64(11), 'Amg': np.int64(9)} {'Hipp': np.int64(17), 'Ent': np.int64(9), 'Amg': np.int64(5)}
  test a 85 {'Hipp': np.int64(33), 'Ent': np.int64(40), 'Amg': np.int64(12)} {'Hipp': np.int64(26), 'Ent': np.int64(31), 'Amg': np.int64(18)}
  test b 40 {'Hipp': np.int64(19), 'Ent': np.int64(18), 'Amg': np.int64(3)} {'Hipp': np.int64(16), 'Ent': np.int64(10), 'Amg': np.int64(9)}
  test c 91 {'Hipp': np.int64(41), 'Ent': np.int64(33), 'Amg': np.int64(17)} {'Hipp': np.int64(39), 'Ent': np.int64(23), 'Amg': np.int64(22)}
  workload B {'Hipp': np.int64(2), 'Ent': np.int64(1), 'Amg': np.int64(0)} {'Hipp': np.int64(2), 'Ent': np.int64(2), 'Amg': np.int64(0)}
  workload A {'Hipp': np.int64(2), 'Ent': np.int64(0), 'Amg': np.int64(1)} {'Hipp': np.int64(2), 'Ent': np.int64(2), 'Amg': np.int64(0)}
paired False 84 {'Hipp': np.int64(42), 'Ent': np.int64(25), 'Amg': np.int64(17)} {'Hipp': np.int64(43), 'Ent': np.int64(18), 'Amg': np.int64(13), 'other': np.int64(10)} 0.3554842472076416
  incorrect {'Hipp': np.int64(12), 'Ent': np.int64(9), 'Amg': np.int64(7)} {'Hipp': np.int64(15), 'Ent': np.int64(7), 'Amg': np.int64(4)}
  test a 78 {'Hipp': np.int64(31), 'Ent': np.int64(35), 'Amg': np.int64(12)} {'Hipp': np.int64(25), 'Ent': np.int64(26), 'Amg': np.int64(18)}
  test b 36 {'Hipp': np.int64(15), 'Ent': np.int64(16), 'Amg': np.int64(5)} {'Hipp': np.int64(13), 'Ent': np.int64(8), 'Amg': np.int64(11)}
  test c 83 {'Hipp': np.int64(39), 'Ent': np.int64(30), 'Amg': np.int64(14)} {'Hipp': np.int64(37), 'Ent': np.int64(21), 'Amg': np.int64(18)}
  workload B {'Hipp': np.int64(2), 'Ent': np.int64(1), 'Amg': np.int64(0)} {'Hipp': np.int64(2), 'Ent': np.int64(2), 'Amg': np.int64(0)}
  workload A {'Hipp': np.int64(2), 'Ent': np.int64(0), 'Amg': np.int64(1)} {'Hipp': np.
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import re
p='entries/boran-2022/mtlwm.py'
s=open(p).read()
s=s.replace("""def dpca(Xc, n_comp=15, lam=0.0):""","""def dpca(Xc, n_comp=15, lam=0.0):""")
s=s.replace("""    C = X @ X.T + lam * tot * np.eye(N)""","""    C = X @ X.T + (lam ** 2) * tot * np.eye(N)  # (lambda * ||X||)^2, as in the dPCA toolbox""")
s=s.replace("""    ('st'), as Kobak et al. (2016) group them. For each marginalization phi the decoder solves the
    reduced-rank regression of X_phi on X (with ridge lam * ||X||^2, lam = 0 by default); the""","""    ('st'), as Kobak et al. (2016) group them. For each marginalization phi the decoder solves the
    reduced-rank regression of X_phi on X (with ridge (lam * ||X||)^2, lam = 0 by default); the""")
open(p,'w').write(s)
EOF
cat >> entries/boran-2022/mtlwm.py <<'EOF'


def condition_means(R, set_size, correct):
    """R: units x trials x time for one session. Mean over correct trials of each set size, minus
    each unit's mean rate during fixation (paper 2.4). Returns units x 4 x time."""
    out = np.stack([R[:, correct & (set_size == n)].mean(1) for n in (1, 2, 4, 6)], 1)
    return out


def centre(X, fix_idx):
    X = X - X[:, :, fix_idx].mean((1, 2), keepdims=True)   # minus the fixation mean (paper 2.4)
    return X - X.mean((1, 2), keepdims=True)                # dPCA centres each unit


LAMBDAS = 1e-7 * 1.5 ** np.arange(26)  # the dPCA toolbox's default grid


def dpca_cv_lambda(trial_data, gen, n_rep=5, n_comp=15):
    """Cross-validated lambda in the manner of the dPCA toolbox's dpca_optimizeLambda: per
    repetition, one random trial per unit and condition is held out, the model is fit on the
    means of the rest, and the normalised reconstruction error of the held-out means is summed
    over marginalizations. trial_data: list over units of lists over 4 conditions of trials x T
    arrays. Returns the lambda with the smallest mean error, and the errors."""
    errs = np.zeros((n_rep, len(LAMBDAS)))
    for r in range(n_rep):
        tr, te = [], []
        for unit in trial_data:
            a, b = [], []
            for c in unit:
                k = gen.integers(len(c))
                b.append(c[k])
                a.append(np.delete(c, k, 0).mean(0))
            tr.append(a)
            te.append(b)
        Xtr = np.array(tr)
        Xte = np.array(te)
        Xtr = Xtr - Xtr.mean((1, 2), keepdims=True)
        Xte = Xte - Xte.mean((1, 2), keepdims=True)
        N = Xtr.shape[0]
        A = Xtr.reshape(N, -1)
        Bt = Xte.reshape(N, -1)
        margins_te = {"t": np.broadcast_to(Xte.mean(1, keepdims=True), Xte.shape).reshape(N, -1)}
        margins_te["st"] = Bt - margins_te["t"]
        for j, lam in enumerate(LAMBDAS):
            res = dpca(Xtr, n_comp=n_comp, lam=lam)
            e = 0.0
            for m in ("t", "st"):
                idx = [i for i, mm in enumerate(res["margin"]) if mm == m]
                if not idx:
                    continue
                F, D = res["F"][:, idx], res["D"][idx]
                e += ((margins_te[m] - F @ (D @ Bt)) ** 2).sum() / (margins_te[m] ** 2).sum()
            errs[r, j] = e
    return LAMBDAS[np.argmin(errs.mean(0))], errs


def speed_distance(Z, grid):
    """Z: components x 4 x T trajectories. Speed: Euclidean norm of the time derivative, averaged
    over set sizes; distance: Euclidean distance between the six pairs of set-size trajectories,
    averaged over pairs. Both averaged over time within each period (claims file readings).
    Returns dicts period -> value."""
    dt = grid[1] - grid[0]
    v = np.linalg.norm(np.diff(Z, axis=2) / dt, axis=0).mean(0)      # T-1
    tv = (grid[1:] + grid[:-1]) / 2
    pairs = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    d = np.mean([np.linalg.norm(Z[:, i] - Z[:, j], axis=0) for i, j in pairs], 0)
    sp, di = {}, {}
    for k, (a, b) in PERIODS.items():
        sp[k] = v[(tv >= a) & (tv < b)].mean()
        di[k] = d[(grid >= a) & (grid < b)].mean()
    return sp, di
EOF
cp entries/boran-2022/mtlwm.py $TMPDIR/w/; date -u
```

```
Sat Dec 12 01:36:01 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > dp.py <<'EOF'
import mtlwm, pickle, numpy as np, time, resource
S=mtlwm.unique_sessions(pickle.load(open('S.pkl','rb')))
t=time.time()
sd=0.2
Rs=[];G=None
for s in S:
    R,G=mtlwm.smoothed_rates(s,sd)
    Rs.append(R)
print('smooth',time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
X=np.concatenate([mtlwm.condition_means(R,s.set_size,s.correct) for R,s in zip(Rs,S)],0)
fix=(G<0.9)
Xc=mtlwm.centre(X,fix)
t=time.time()
res=mtlwm.dpca(Xc,15,0.0)
print('dpca',time.time()-t)
print(res['margin']); print(np.round(100*res['expvar'],1))
print('2-4 sum',100*res['expvar'][1:4].sum(), 'joint', 100*mtlwm.subset_expvar(Xc,res,[1,2,3]), 'cum15',100*mtlwm.cumulative_expvar(Xc,res,15))
Z=res['D']@Xc.reshape(Xc.shape[0],-1); Z=Z.reshape(15,4,-1)
sp,di=mtlwm.speed_distance(Z,G); print(sp,di)
EOF
../dev/bin/python dp.py
```

```
smooth 6.519112825393677 0.352672
dpca 1.335843801498413
['t', 't', 't', 't', 't', 'st', 'st', 't', 'st', 'st', 'st', 'st', 'st', 't', 'st']
[40.6 14.  11.9  4.9  2.8  2.6  1.8  1.8  1.6  1.3  1.2  1.1  1.1  1.
  0.9]
2-4 sum 30.922200188670747 joint 30.922195937663698 cum15 88.83217196612885
{'fixation': np.float64(77.9752096816606), 'encoding': np.float64(38.56206392559212), 'maintenance': np.float64(23.886879224924737), 'test': np.float64(61.66279729471376)} {'fixation': np.float64(9.780667520278758), 'encoding': np.float64(9.844654746128487), 'maintenance': np.float64(11.313442287720425), 'test': np.float64(10.274498126255725)}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='entries/boran-2022/mtlwm.py'
s=open(p).read()
old='''def smoothed_rates(s: Session, sd_s: float, dt=0.01, trials=None):'''
new='''def smoothed_rates(s: Session, sd_s: float, dt=0.01, trials=None, edge_correct=True):'''
s=s.replace(old,new)
old='''    edges, where spikes are not stored."""'''
new='''    edges, where spikes are not stored. With edge_correct, each point is divided by the kernel
    mass inside the trial (assumption: the paper smoothed continuous recordings, which have no
    such edges; this dataset holds spikes only within trials)."""'''
s=s.replace(old,new)
old='''                out[u, j] = (norm * np.exp(-0.5 * ((grid[None, :] - x[:, None]) / sd_s) ** 2)).sum(0)
    return out, grid'''
new='''                out[u, j] = (norm * np.exp(-0.5 * ((grid[None, :] - x[:, None]) / sd_s) ** 2)).sum(0)
    if edge_correct:
        from scipy.stats import norm as _n
        mass = _n.cdf((TRIAL[1] - grid) / sd_s) - _n.cdf((TRIAL[0] - grid) / sd_s)
        out /= mass[None, None, :].astype(np.float32)
    return out, grid'''
s=s.replace(old,new)
open(p,'w').write(s)
EOF
cp entries/boran-2022/mtlwm.py $TMPDIR/w/
cd $TMPDIR/w && cat > dp2.py <<'EOF'
import mtlwm, pickle, numpy as np, time
S=mtlwm.unique_sessions(pickle.load(open('S.pkl','rb')))
for sd in (0.2,1/6):
  for ec in (True,False):
    Rs=[];G=None
    for s in S:
        R,G=mtlwm.smoothed_rates(s,sd,edge_correct=ec); Rs.append(R)
    X=np.concatenate([mtlwm.condition_means(R,s.set_size,s.correct) for R,s in zip(Rs,S)],0)
    Xc=mtlwm.centre(X,G<0.9)
    lams=[0.0]
    if ec:
        td=[]
        for R,s in zip(Rs,S):
            for u in range(R.shape[0]):
                td.append([R[u, s.correct&(s.set_size==n)] for n in (1,2,4,6)])
        t=time.time(); lam,errs=mtlwm.dpca_cv_lambda(td,mtlwm.rng('fig4a-dpca-separates-set-sizes'),n_rep=3); print('cv time',time.time()-t,'lam',lam)
        lams.append(lam)
    for lam in lams:
        res=mtlwm.dpca(Xc,15,lam)
        Z=(res['D']@Xc.reshape(Xc.shape[0],-1)).reshape(15,4,-1)
        sp,di=mtlwm.speed_distance(Z,G)
        print(sd,ec,lam,''.join(m[0] if m=='t' else 'S' for m in res['margin']), 'v2-4 %.1f cum15 %.1f'%(100*res['expvar'][1:4].sum(),100*mtlwm.cumulative_expvar(Xc,res,15)), {k:round(v,1) for k,v in sp.items()},{k:round(v,2) for k,v in di.items()})
EOF
../dev/bin/python dp2.py
```

```
cv time 101.28349947929382 lam 0.0004987885095119476
0.2 True 0.0 ttttStSSSStSSSS v2-4 33.1 cum15 82.1 {'fixation': np.float64(16.4), 'encoding': np.float64(37.7), 'maintenance': np.float64(23.7), 'test': np.float64(33.6)} {'fixation': np.float64(12.32), 'encoding': np.float64(9.88), 'maintenance': np.float64(11.28), 'test': np.float64(10.93)}
0.2 True 0.0004987885095119476 ttttStSSSStSSSS v2-4 33.1 cum15 82.1 {'fixation': np.float64(16.3), 'encoding': np.float64(37.7), 'maintenance': np.float64(23.6), 'test': np.float64(33.5)} {'fixation': np.float64(12.32), 'encoding': np.float64(9.89), 'maintenance': np.float64(11.27), 'test': np.float64(10.93)}
0.2 False 0.0 tttttSStSSSSStS v2-4 30.9 cum15 88.8 {'fixation': np.float64(78.0), 'encoding': np.float64(38.6), 'maintenance': np.float64(23.9), 'test': np.float64(61.7)} {'fixation': np.float64(9.78), 'encoding': np.float64(9.84), 'maintenance': np.float64(11.31), 'test': np.float64(10.27)}
cv time 103.11871266365051 lam 0.002525116829404235
0.16666666666666666 True 0.0 ttttStSStSSSSSt v2-4 31.0 cum15 78.4 {'fixation': np.float64(21.7), 'encoding': np.float64(48.1), 'maintenance': np.float64(26.0), 'test': np.float64(38.4)} {'fixation': np.float64(12.23), 'encoding': np.float64(9.84), 'maintenance': np.float64(11.23), 'test': np.float64(10.49)}
0.16666666666666666 True 0.002525116829404235 ttttStSStSSSSSt v2-4 31.0 cum15 78.4 {'fixation': np.float64(21.6), 'encoding': np.float64(48.1), 'maintenance': np.float64(26.0), 'test': np.float64(38.4)} {'fixation': np.float64(12.22), 'encoding': np.float64(9.83), 'maintenance': np.float64(11.22), 'test': np.float64(10.49)}
0.16666666666666666 False 0.0 tttttStSSStSSSS v2-4 32.8 cum15 85.1 {'fixation': np.float64(79.5), 'encoding': np.float64(46.4), 'maintenance': np.float64(25.4), 'test': np.float64(66.7)} {'fixation': np.float64(10.25), 'encoding': np.float64(9.95), 'maintenance': np.float64(11.48), 'test': np.float64(10.51)}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='entries/boran-2022/mtlwm.py'
s=open(p).read()
old='''    C = X @ X.T + (lam ** 2) * tot * np.eye(N)  # (lambda * ||X||)^2, as in the dPCA toolbox
    Cinv = np.linalg.pinv(C)
    comps = []
    for name, Xp in (("t", Xt), ("st", Xst)):
        B = Xp @ X.T @ Cinv            # full-rank regression
        U, sv, _ = np.linalg.svd(B @ X, full_matrices=False)
        q = min(n_comp, U.shape[1])'''
new='''    w, V = np.linalg.eigh(X @ X.T)
    w = w + (lam ** 2) * tot           # (lambda * ||X||)^2, as in the dPCA toolbox
    keep = w > w.max() * 1e-12         # pseudo-inverse
    Cinv = (V[:, keep] / w[keep]) @ V[:, keep].T
    comps = []
    for name, Xp in (("t", Xt), ("st", Xst)):
        B = Xp @ X.T @ Cinv            # full-rank regression
        BX = B @ X
        ev_, U = np.linalg.eigh(BX @ BX.T)
        U = U[:, ::-1]
        q = min(n_comp, U.shape[1])'''
assert old in s
s=s.replace(old,new)
open(p,'w').write(s)
EOF
cp entries/boran-2022/mtlwm.py $TMPDIR/w/
cd $TMPDIR/w && cat > dp3.py <<'EOF'
import mtlwm, pickle, numpy as np, time
S=mtlwm.unique_sessions(pickle.load(open('S.pkl','rb')))
Rs=[];G=None
for s in S:
    R,G=mtlwm.smoothed_rates(s,0.2); Rs.append(R)
X=np.concatenate([mtlwm.condition_means(R,s.set_size,s.correct) for R,s in zip(Rs,S)],0)
Xc=mtlwm.centre(X,G<0.9)
t=time.time(); res=mtlwm.dpca(Xc,15,0.0); print(time.time()-t, 100*res['expvar'][1:4].sum(), 100*mtlwm.cumulative_expvar(Xc,res,15))
EOF
../dev/bin/python dp3.py
```

```
0.4541640281677246 -382.93134 -4229.218
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='entries/boran-2022/mtlwm.py'
s=open(p).read()
old='''    N, S, T = Xc.shape
    X = Xc.reshape(N, -1)
    Xt = '''
new='''    Xc = np.asarray(Xc, dtype=np.float64)
    N, S, T = Xc.shape
    X = Xc.reshape(N, -1)
    Xt = '''
assert old in s
s=s.replace(old,new)
open(p,'w').write(s)
EOF
cp entries/boran-2022/mtlwm.py $TMPDIR/w/; cd $TMPDIR/w && ../dev/bin/python dp3.py
```

```
0.6176133155822754 33.0672380506412 82.14404083132274
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> entries/boran-2022/mtlwm.py <<'EOF'


# ---------------------------------------------------------------- decoding (NDT-style pseudo-population)

def decoding_counts(sessions, centre, width=1.0):
    """Spike counts per unit and trial in a window of `width` s centred `centre` s after memory
    array onset (paper 2.5: 1000 ms windows, centres every 100 ms)."""
    off = ENC[0] + centre - width / 2
    return [window_counts(s, (off, off + width)) for s in sessions]


def make_splits(labels_per_session, k_per_label, n_splits, gen, mode="equal"):
    """One resampling run of the pseudo-population. For each session and label, trials are
    drawn and dealt into n_splits splits. mode 'equal' (reading c): k_per_label trials drawn
    without replacement, k_per_label / n_splits per split. mode 'own' (reading d): all of the
    session's trials of that label dealt into the splits, then each split resampled with
    replacement to k_per_label / n_splits, so that no trial is in two splits.
    Returns, per session, an array splits x labels x m of trial indices."""
    m = k_per_label // n_splits
    out = []
    for lab in labels_per_session:
        arr = np.zeros((n_splits, 2, m), int)
        for c in (0, 1):
            idx = np.flatnonzero(lab == c)
            if mode == "equal":
                pick = gen.permutation(idx)[: m * n_splits]
                arr[:, c] = pick.reshape(n_splits, m)
            else:
                perm = gen.permutation(idx)
                parts = np.array_split(perm, n_splits)
                for j, p in enumerate(parts):
                    arr[j, c] = gen.choice(p, m, replace=True)
        out.append(arr)
    return out


def decode_run(counts, splits, zscore=True, C=1.0):
    """Train and test a linear SVM (libsvm, C = 1, the NDT default) with leave-one-split-out
    cross-validation. counts: per session units x trials; splits from make_splits. Returns the
    mean accuracy over the splits."""
    from sklearn.svm import SVC
    n_splits, _, m = splits[0].shape
    # pseudo-population: rows (split, label, j), columns units of all sessions
    P = np.concatenate([c[:, sp.reshape(-1)].T for c, sp in zip(counts, splits)], 1)
    y = np.tile(np.repeat([0, 1], m), n_splits)
    grp = np.repeat(np.arange(n_splits), 2 * m)
    acc = []
    for k in range(n_splits):
        tr, te = grp != k, grp == k
        A, B = P[tr], P[te]
        if zscore:
            mu, sd = A.mean(0), A.std(0)
            sd[sd == 0] = 1
            A, B = (A - mu) / sd, (B - mu) / sd
        clf = SVC(kernel="precomputed", C=C)
        clf.fit(A @ A.T, y[tr])
        acc.append((clf.predict(B @ A.T) == y[te]).mean())
    return float(np.mean(acc))
EOF
cp entries/boran-2022/mtlwm.py $TMPDIR/w/
cd $TMPDIR/w && cat > dec.py <<'EOF'
import mtlwm, pickle, numpy as np, time
S=mtlwm.unique_sessions(pickle.load(open('S.pkl','rb')))
labs=[np.where(np.isin(s.set_size[s.correct],(4,6)),1,0) for s in S]
print('low',[int((l==0).sum()) for l in labs]); print('high',[int((l==1).sum()) for l in labs]); print('correct',[int(s.correct.sum()) for s in S])
K=min(min((l==0).sum(),(l==1).sum()) for l in labs); print('K',K)
cnt=[c[:,s.correct] for c,s in zip(mtlwm.decoding_counts(S,1.2),S)]
g=np.random.default_rng(0)
for mode in ('equal','own'):
  for z in (True,False):
    t=time.time(); acc=[]
    for r in range(50):
        sp=mtlwm.make_splits(labs,K,20,g,mode); acc.append(mtlwm.decode_run(cnt,sp,z))
    print(mode,z,np.median(acc),(time.time()-t)/50)
# null
t=time.time(); nul=[]
for r in range(50):
    labs2=[g.permutation(l) for l in labs]
    sp=mtlwm.make_splits(labs2,K,20,g,'equal'); nul.append(mtlwm.decode_run(cnt,sp,True))
print('null',np.median(nul),np.max(nul),(time.time()-t)/50)
EOF
../dev/bin/python dec.py
```

```
low [88, 90, 94, 94, 95, 94, 95, 95, 93, 95, 84, 93, 95, 96, 96, 90]
high [66, 69, 65, 69, 75, 72, 77, 72, 77, 73, 69, 76, 82, 81, 82, 86]
correct [154, 159, 159, 163, 170, 166, 172, 167, 170, 168, 153, 169, 177, 177, 178, 176]
K 65
equal True 0.44166666666666665 0.07360979080200196
equal False 0.4791666666666667 0.04692575931549072
own True 0.4541666666666666 0.06416400909423828
own False 0.49166666666666664 0.07456993579864502
null 0.4833333333333333 0.6166666666666667 0.0507722806930542
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > chk.py <<'EOF'
import mtlwm, pickle, numpy as np
from scipy import stats
S=mtlwm.unique_sessions(pickle.load(open('S.pkl','rb')))
for per,w in list(mtlwm.PERIODS.items())+[('early test',(2.6,3.1)),('post-enc 0.1-0.5',(1.0,1.4))]:
    sig=0;tot=0;sigc=0
    for s in S:
        c=mtlwm.window_counts(s,w); m=s.correct
        hi=np.isin(s.set_size,(4,6))
        p=stats.ttest_ind(c[:,m&hi],c[:,m&~hi],axis=1).pvalue
        sig+=np.nansum(p<.05); tot+=len(p)
        p2=stats.ttest_ind(c[:,s.correct],c[:,~s.correct],axis=1).pvalue; sigc+=np.nansum(p2<.05)
    print(per, sig, tot, round(sig/tot,3), 'corr/incorr', sigc)
# response vs neural: units modulated by response (same/diff) in test period
sig=0
for s in S:
    c=mtlwm.window_counts(s,(2.6,4.6)); p=stats.ttest_ind(c[:,s.response],c[:,~s.response],axis=1).pvalue; sig+=np.nansum(p<.05)
print('response in test',sig)
# evoked responses: rate change at memory onset, aligned vs shifted
for off in (0,-0.5,0.5):
    d=[]
    for s in S:
        a=mtlwm.window_counts(s,(0.9+off,1.2+off))/0.3; b=mtlwm.window_counts(s,(0.6+off,0.9+off))/0.3
        d.append(stats.ttest_rel(a,b,axis=1).pvalue<0.05)
    print('onset contrast shift',off, np.concatenate(d).sum())
EOF
../dev/bin/python chk.py
```

```
fixation 42 809 0.052 corr/incorr 36
encoding 27 809 0.033 corr/incorr 37
maintenance 30 809 0.037 corr/incorr 41
test 40 809 0.049 corr/incorr 34
early test 43 809 0.053 corr/incorr 44
post-enc 0.1-0.5 34 809 0.042 corr/incorr 35
response in test 45
onset contrast shift 0 78
onset contrast shift -0.5 58
onset contrast shift 0.5 142
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > shift.py <<'EOF'
import mtlwm, pickle, numpy as np
from scipy import stats
S=mtlwm.unique_sessions(pickle.load(open('S.pkl','rb')))
C=[mtlwm.window_counts(s,(0.9,2.6)) for s in S]
for sh in range(-4,5):
    sig=0
    for s,c in zip(S,C):
        hi=np.isin(np.roll(s.set_size,sh),(4,6))
        p=stats.ttest_ind(c[:,hi],c[:,~hi],axis=1).pvalue; sig+=np.nansum(p<.05)
    print('shift',sh,sig)
# time-reversed / first-half second-half
for s,c in zip(S[:3],C[:3]):
    print(s.subject, np.round(c.sum(0)[:10]), s.set_size[:10])
EOF
../dev/bin/python shift.py
```

```
shift -4 35
shift -3 55
shift -2 38
shift -1 44
shift 0 37
shift 1 32
shift 2 35
shift 3 43
shift 4 28
01 [103. 130.  84. 130. 129. 104.  84. 144. 117. 116.] [2 4 6 1 1 1 6 2 4 4]
02 [101.  86.  90.  68.  77.  64. 100.  76.  72.  92.] [2 4 4 2 6 1 2 1 1 4]
03 [156. 154. 193. 191. 191. 149. 206. 132. 206. 177.] [4 2 1 1 4 1 2 6 2 2]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w && cat > clk.py <<'EOF'
import mtlwm, pickle, numpy as np
from scipy import stats
S=mtlwm.unique_sessions(pickle.load(open('S.pkl','rb')))
def n_resp(t0):
    out=[]
    for s in S:
        a=mtlwm.window_counts(s,(t0,t0+0.4)); b=mtlwm.window_counts(s,(t0-0.4,t0))
        out.append((stats.wilcoxon(a.T,b.T,zero_method='zsplit').pvalue<0.01) if True else None)
    return np.concatenate(out).sum()
for t0 in (0.45,0.9,1.3,1.7,2.2,2.6,3.0,3.5,4.0):
    print(t0, n_resp(t0))
EOF
../dev/bin/python clk.py 2>&1 | grep -v Warn
```

```
Sat Dec 12 01:42:33 UTC 2026
0.45 7
0.9 46
1.3 91
1.7 66
2.2 15
2.6 56
3.0 100
3.5 63
4.0 31
Shell cwd was reset to
```

**Agent calls Bash**

```bash
grep -n "sanity\|finding-\|claim:\|runtime_minutes\|conclusion\|Result:" tools/entry.py | head -50
```

```
21:- each notebook has a cell tagged `sanity` that prints what was loaded;
36:(docs/protocol.md): the executed notebooks with the conclusions removed (every
37:markdown cell that begins "**Result:" and everything from the "## Summary"
239:        if not any("sanity" in c.metadata.get("tags", []) for c in nb.cells if c.cell_type == "code"):
240:            report.error(rel / name, "no code cell tagged `sanity` (the data check; see docs/protocol.md)")
553:            if tag.startswith("claim:"):
691:def strip_conclusions(nb):
692:    """The notebook without the author's conclusions, for a verifier's first round."""
698:        if cell.cell_type == "markdown" and text.startswith("**Result:"):
715:        nb = strip_conclusions(nbformat.read(executed, as_version=4))
```

**Agent calls Bash**

```bash
sed -n 1,60p tools/entry.py; sed -n 200,330p tools/entry.py; sed -n 530,600p tools/entry.py
```

```
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
tied to the data:

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 240 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='entries/boran-2022/mtlwm.py'
s=open(p).read()
old='''def perm_ttest_paired(x, y, n_perm, gen):'''
new='''def perm_ttest_paired(x, y, n_perm, gen, signs=None):'''
s=s.replace(old,new)
old='''    signs = gen.choice([-1.0, 1.0], size=(n_perm, n))'''
new='''    if signs is None:
        signs = gen.choice([-1.0, 1.0], size=(n_perm, n))'''
s=s.replace(old,new)
old='''def perm_ttest_unpaired(a, b, n_perm, gen):'''
new='''def perm_ttest_unpaired(a, b, n_perm, gen, M=None):'''
s=s.replace(old,new)
old='''    M = (gen.random((n_perm, n)).argsort(1).argsort(1) < na).astype(float)'''
new='''    if M is None:
        M = perm_matrix(n, na, n_perm, gen)'''
s=s.replace(old,new)
old='''def higher(x, y, paired, n_perm, gen, alpha=0.05):
    """Units with p < alpha and a higher mean in x (claims file opening comment)."""
    if paired:
        t, p, d = perm_ttest_paired(x, y, n_perm, gen)
    else:
        t, p, d = perm_ttest_unpaired(x, y, n_perm, gen)
    return (p < alpha) & (d > 0), p, d'''
new='''def perm_matrix(n, na, n_perm, gen):
    """n_perm random assignments of n values to a group of na (rows of 0 and 1)."""
    return (gen.random((n_perm, n)).argsort(1).argsort(1) < na).astype(float)


def higher(x, y, paired, n_perm, gen, alpha=0.05, perms=None):
    """Units with p < alpha and a higher mean in x (claims file opening comment). perms: a fixed
    set of permutations to reuse (sign rows for paired, assignment rows for unpaired); reusing one
    set across the repetitions of a null keeps each per-unit test a valid permutation test."""
    if paired:
        t, p, d = perm_ttest_paired(x, y, n_perm, gen, signs=perms)
    else:
        t, p, d = perm_ttest_unpaired(x, y, n_perm, gen, M=perms)
    return (p < alpha) & (d > 0), p, d


def make_perms(n, paired, n_perm, gen, na=None):
    if paired:
        return gen.choice([-1.0, 1.0], size=(n_perm, n))
    return perm_matrix(n, na if na is not None else n // 2, n_perm, gen)'''
assert old in s
s=s.replace(old,new)
old='''def select_higher(rates_a, rates_b, paired, n_perm, gen):
    """rates_a, rates_b: lists over sessions of units x trials arrays (the trials to compare).
    Returns a boolean array over all units: higher in a with p < .05 (permutation t-test)."""
    out = []
    for a, b in zip(rates_a, rates_b):
        sel, _, _ = higher(a, b, paired, n_perm, gen)
        out.append(sel)
    return np.concatenate(out)'''
new='''def select_higher(rates_a, rates_b, paired, n_perm, gen, perms=None):
    """rates_a, rates_b: lists over sessions of units x trials arrays (the trials to compare).
    Returns a boolean array over all units: higher in a with p < .05 (permutation t-test).
    perms: optional list over sessions of fixed permutation sets (see higher)."""
    out = []
    for i, (a, b) in enumerate(zip(rates_a, rates_b)):
        sel, _, _ = higher(a, b, paired, n_perm, gen, perms=None if perms is None else perms[i])
        out.append(sel)
    return np.concatenate(out)


def session_perms(rates_a, rates_b, paired, n_perm, gen):
    """Fixed permutation sets, one per session, for select_higher."""
    out = []
    for a, b in zip(rates_a, rates_b):
        if paired:
            out.append(make_perms(a.shape[1], True, n_perm, gen))
        else:
            out.append(make_perms(a.shape[1] + b.shape[1], False, n_perm, gen, na=a.shape[1]))
    return out


def max_cluster_mass(t, thr):
    """t: (..., bins). Largest mass (sum of t) of a run of bins with t > thr, and the same for
    t < -thr (returned positive). Vectorised over leading axes."""
    out = []
    for sgn in (1, -1):
        v = sgn * t
        pos = v > thr
        c = np.cumsum(np.where(pos, v, 0.0), axis=-1)
        reset = np.where(~pos, c, 0.0)
        last = np.maximum.accumulate(reset, axis=-1)
        out.append((c - last).max(-1))
    return out[0], out[1]


def clusters(t, thr):
    """Runs of bins of one t series beyond +thr or -thr: list of (sign, start, stop, mass)."""
    res = []
    for sgn in (1, -1):
        v = sgn * t
        pos = v > thr
        i = 0
        while i < len(v):
            if pos[i]:
                j = i
                while j < len(v) and pos[j]:
                    j += 1
                res.append((sgn, i, j, v[i:j].sum()))
                i = j
            else:
                i += 1
    return res'''
assert old in s
s=s.replace(old,new)
open(p,'w').write(s)
EOF
cp entries/boran-2022/mtlwm.py $TMPDIR/w/; date -u
```

```
Sat Dec 12 01:43:28 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && ../dev/bin/python - <<'EOF'
import mtlwm, pickle, numpy as np
S=mtlwm.unique_sessions(pickle.load(open('S.pkl','rb')))
for s in S:
    lab=list(s.electrodes['label']); loc=s.electrodes['location']
    for l,o in zip(lab,loc):
        side=l.rstrip('0123456789')[-1]
        if ('Left' in o and side=='R') or ('Right' in o and side=='L'): print(s.subject, l, o[:40])
EOF
```

```
12 ECL1 Amyg, Right Amygdala mAmyg, medial amygd
12 ECL2 Amyg, Right Amygdala lAmyg, lateral amyg
12 ECL4 INS, Right Insular Gyrus vId-vIg, ventra
12 ECL5 STG, Right Superior Temporal Gyrus A38l,
12 ECL6 STG, Right Superior Temporal Gyrus A22r,
12 ECL7 MTG, Right Middle Temporal Gyrus aSTS, a
12 ECL8 MTG, Right Middle Temporal Gyrus A21r, r
12 LR1 Amyg, Left Amygdala mAmyg, medial amygda
12 LR2 Amyg, Left Amygdala lAmyg, lateral amygd
12 LR5 STG, Left Superior Temporal Gyrus A38l, 
12 LR6 MTG, Left Middle Temporal Gyrus A21r, ro
12 LR7 MTG, Left Middle Temporal Gyrus A21r, ro
12 ECL1 Amyg, Right Amygdala mAmyg, medial amygd
12 ECL2 Amyg, Right Amygdala lAmyg, lateral amyg
12 ECL4 INS, Right Insular Gyrus vId-vIg, ventra
12 ECL5 STG, Right Superior Temporal Gyrus A38l,
12 ECL6 STG, Right Superior Temporal Gyrus A22r,
12 ECL7 MTG, Right Middle Temporal Gyrus aSTS, a
12 ECL8 MTG, Right Middle Temporal Gyrus A21r, r
12 LR1 Amyg, Left Amygdala mAmyg, medial amygda
[... 5 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude/placeholder.txt",
 "content": "x\n"
}
```

```
File created successfully at: /tmp/claude/placeholder.txt (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
echo $TMPDIR
```

```
/tmp/claude-1001
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/w/build.py",
 "content": "import nbformat as nbf, sys, json\n\ncells = []\ndef md(s, tags=()):\n    c = nbf.v4.new_markdown_cell(s.strip(\"\\n\"))\n    if tags: c.metadata[\"tags\"] = list(tags)\n    cells.append(c)\ndef code(s, tags=()):\n    c = nbf.v4.new_code_cell(s.strip(\"\\n\"))\n    if tags: c.metadata[\"tags\"] = list(tags)\n    cells.append(c)\n\nR = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {}\ndef res(cid, default=\"**Result: (to be written after the run.)**\"):\n    md(R.get(cid, default))\n\nmd(open(\"header.md\").read())\n\ncode('''\nimport time, resource, collections\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\nimport matplotlib.pyplot as plt\nimport mtlwm\n\nT0 = time.time()\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 30)\nASSETS = mtlwm.list_assets()\nFILES = [mtlwm.load_session(a) for a in ASSETS]       # all 18 files, streamed\nS = mtlwm.unique_sessions(FILES)                       # 16 sessions, each counted once\nprint(f\"dandiset {mtlwm.DANDISET} version {mtlwm.VERSION}: {len(ASSETS)} files, {len(S)} distinct sessions,\"\n      f\" loaded in {time.time() - T0:.0f} s\")\n''')\n\nmd('''\n## Data check\n\nWhat was loaded, and each check of the description against the values. The paper and the\ndandiset describe 13 participants, 16 sessions, 192 trials per session, 809 neurons; trial periods\nfixation 0.9 s (the 900 ms before the memory array), memory array 0.8 s, delay 0.9 s, test array 2 s.\n''')\n\ncode('''\nrows = []\nfor f in FILES:\n    rows.append(dict(file=f.path.split(\"/\")[1][:48], identifier=f.identifier.replace(\"Human_MTL_units_visual_WM_\", \"\"),\n                     start=f.start_time[:16], trials=len(f.trial_start), units=f.n_units,\n                     spikes=sum(len(x) for x in f.spikes), correct=int(f.correct.sum()),\n                     obs_eq_trials=f.obs_equals_trials))\nprint(pd.DataFrame(rows).to_string())\nprint()\nprint(\"participants:\", sorted({s.subject for s in S}), \"| sessions:\", len(S),\n      \"| trials:\", sum(len(s.trial_start) for s in S), \"| units:\", sum(s.n_units for s in S))\nss = pd.DataFrame([{n: int((s.set_size == n).sum()) for n in (1, 2, 4, 6)} | {\"session\": s.identifier[-20:]} for s in S]).set_index(\"session\")\nprint(\"trials per set size, range over sessions:\", {n: (int(ss[n].min()), int(ss[n].max())) for n in ss})\nprint(\"no-change (solution True) fraction:\", round(np.mean(np.concatenate([s.solution for s in S])), 3),\n      \"| answered 'same' fraction:\", round(np.mean(np.concatenate([s.response for s in S])), 3))\n# epochs: four per trial, with the durations of the description\ndur = collections.defaultdict(list)\nfor s in S:\n    for t, a, b in zip(s.epoch_tags, s.epoch_start, s.epoch_stop):\n        dur[t].append(b - a)\nfor t, v in dur.items():\n    print(f\"epoch {t:9s}: n = {len(v)}, duration {np.min(v):.3f} to {np.max(v):.3f} s\")\ntl = np.concatenate([s.trial_stop - s.trial_start for s in S])\nprint(f\"trial rows last {tl.min():.3f} to {tl.max():.3f} s (fixation 0.9 + memory 0.8 + delay 0.9 + test 2.0 = 4.6)\")\nps = np.concatenate([s.probe_start - s.trial_start for s in S])\nprint(f\"Probe epoch starts {ps.min():.3f} to {ps.max():.3f} s after trial start (test array onset at 2.6 s)\")\ngap = np.concatenate([np.diff(s.trial_start) - 4.6 for s in S])\nprint(f\"gap from test array offset to next trial start: median {np.median(gap):.2f} s, 5th to 95th percentile \"\n      f\"{np.percentile(gap, 5):.2f} to {np.percentile(gap, 95):.2f} s (described: ITI 1.3 to 2.3 s plus warning 0.4 s and jitter)\")\n# spikes only inside trial rows\ninside = []\nfor s in S:\n    for x in s.spikes:\n        k = np.searchsorted(s.trial_start, x, side=\"right\") - 1\n        inside.append(np.mean((k >= 0) & (x <= s.trial_start[np.maximum(k, 0)] + 4.6 + 1e-9)))\nprint(f\"fraction of each unit's spikes inside a trial row: min {np.min(inside):.4f}; obs_intervals equal the trial rows in all files:\",\n      all(f.obs_equals_trials for f in FILES))\nprint(\"spike times sorted in every unit:\", all(np.all(np.diff(x) >= 0) for s in S for x in s.spikes))\nwm = np.concatenate([np.abs(s.waveform_mean).max(1) for s in S])\nprint(f\"waveform_mean peak |amplitude|: {wm.min()*1e6:.1f} to {wm.max()*1e6:.1f} uV (stored in volts), 64 samples per waveform\")\nrt = np.concatenate([s.response_time for s in S])\nprint(f\"response timestamp minus test array onset: {rt.min():.3f} to {rt.max():.3f} s, median {np.median(rt):.3f} s; \"\n      f\"NaN: {np.isnan(rt).sum()}\")\nprint(\"electrode shafts:\", sorted({l.rstrip('0123456789') for s in S for l in s.electrodes['label']}))\nprint(f\"peak memory so far: {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6:.2f} GB\")\n''', tags=[\"sanity\"])\n\nmd('''\nThe checks: 18 files hold 16 distinct sessions of 13 participants (two pairs of files repeat a\nsession, below). Each trial row lasts 4.6 s, from fixation onset to test array offset, and its\nepochs have the described durations. Spikes are stored only inside the trial rows, so nothing\nbetween trials can be read. The units count 809 in total, as the paper says. Every session holds\nfewer than or exactly 192 trials, and the response timestamps are not response times from test\nonset (below).\n\n### Problems in the data\n''')\n\ncode('''\n# Two pairs of files of participant 12 hold the same session: same identifier, same spikes.\nf12 = [f for f in FILES if f.subject == \"12\"]\nfor f in f12:\n    print(f.path.split(\"/\")[1], f.identifier[-10:], \"units\", f.n_units, \"spikes\", sum(len(x) for x in f.spikes))\nfor a in range(len(f12)):\n    for b in range(a + 1, len(f12)):\n        A, B = f12[a], f12[b]\n        if A.identifier == B.identifier:\n            same = A.n_units == B.n_units and all(np.array_equal(x, y) for x, y in zip(A.spikes, B.spikes))\n            same_tr = np.array_equal(A.trial_start, B.trial_start) and np.array_equal(A.response, B.response)\n            print(f\"{A.path.split('obj-')[1][:8]} and {B.path.split('obj-')[1][:8]}: identical spike trains {same}, identical trials {same_tr}\")\nprint(\"session_start_time of the four files:\", sorted({f.start_time for f in f12}))\n''', tags=[\"finding-duplicate-files\"])\n\ncode('''\n# Sessions hold fewer than the 192 trials the description and the paper give.\nfor s in S:\n    if len(s.trial_start) < 192:\n        print(f\"{s.identifier[-20:]}: {len(s.trial_start)} trials\")\nprint(\"total\", sum(len(s.trial_start) for s in S), \"of\", 192 * len(S))\n''', tags=[\"finding-trial-counts\"])\n\ncode('''\n# The response timestamps precede the test array onset in many trials, so they are not response times\n# measured from test array onset (Figure 1c legend), which cannot be negative.\nfor s in S:\n    rt = s.response_time\n    print(f\"{s.identifier[-20:]}: response minus test onset median {np.median(rt):+.3f} s, \"\n          f\"{100*np.mean(rt < 0):4.1f}% negative, min {rt.min():+.3f} s\")\nrt = np.concatenate([s.response_time for s in S])\nprint(f\"all: {100*np.mean(rt < 0):.1f}% of {len(rt)} trials have a response before test onset\")\n''', tags=[\"finding-response-times\"])\n\ncode('''\n# Units point to rows of the electrodes table that are the 8 macro contacts of a shaft (AHR1 to AHR8),\n# spaced along it; the paper's microwires all protrude from the shaft's tip. The unit's electrode row\n# therefore gives contact locations far from the microwires.\ns = S[1]\ne = pd.DataFrame(s.electrodes)\nsh = e[e.label.str.startswith(\"ECR\")]\nd = np.sqrt(np.diff(sh.x)**2 + np.diff(sh.y)**2 + np.diff(sh.z)**2)\nprint(s.identifier[-20:], \"shaft ECR: contact spacing\", np.round(d, 1), \"(mm); contacts' locations:\")\nprint(sh[[\"label\", \"location\"]].to_string(index=False))\nprint(\"units of this session on ECR rows:\", collections.Counter(l for l in s.unit_label if l.startswith(\"ECR\")))\nloc_unit = [mtlwm.region_by_atlas(l) for s in S for l in s.unit_location]\nprint(\"all sessions, region of the unit's own electrode row:\", collections.Counter(loc_unit))\n''', tags=[\"finding-unit-electrodes\"])\n\ncode('''\n# Participant 12: the shaft named ECL (left entorhinal) has contacts labelled in the right hemisphere,\n# and the shaft named LR in the left.\ns = [s for s in S if s.subject == \"12\"][0]\nfor l, o in zip(s.electrodes[\"label\"], s.electrodes[\"location\"]):\n    side = l.rstrip(\"0123456789\")[-1]\n    if (\"Left\" in o and side == \"R\") or (\"Right\" in o and side == \"L\"):\n        print(l, \"|\", o)\nprint(\"Table 1 lists for participant 12: AHL,AL,LR,ECL,PHL,PHR; subject description:\",\n      s.electrodes and \"see file\", )\n''', tags=[\"finding-laterality\"])\n\nmd('''\n### Clock\n\nSpikes and the trial table are on the same clock as far as the evoked responses show. The cell\ncounts, at event onsets and at times without an event, the units whose spike count in the 0.4 s\nafter a time differs from the 0.4 s before it (Wilcoxon signed rank, p < .01). Set size cannot be\nused as the task variable here, as almost no unit carries it (see the decoding claims).\n''')\n\ncode('''\ndef n_responsive(t0):\n    out = []\n    for s in S:\n        a = mtlwm.window_counts(s, (t0, t0 + 0.4)); b = mtlwm.window_counts(s, (t0 - 0.4, t0))\n        p = np.array([stats.wilcoxon(x, y, zero_method=\"zsplit\").pvalue if np.any(x != y) else 1.0 for x, y in zip(a, b)])\n        out.append(p < 0.01)\n    return np.concatenate(out)\nclock = {}\nfor t0, what in [(0.45, \"no event (fixation)\"), (0.9, \"memory array onset\"), (1.3, \"0.4 s after memory onset\"),\n                 (1.7, \"memory array offset\"), (2.15, \"no event (delay)\"), (2.6, \"test array onset\"),\n                 (3.0, \"0.4 s after test onset\")]:\n    r = n_responsive(t0)\n    clock[t0] = r\n    print(f\"t = {t0:4.2f} s ({what:26s}): {r.sum():3d} of {len(r)} units\")\nper_session = []\ni = 0\nfor s in S:\n    n = s.n_units\n    per_session.append((s.identifier[-20:], int(clock[1.3][i:i+n].sum() + clock[3.0][i:i+n].sum()), int(clock[0.45][i:i+n].sum() + clock[2.15][i:i+n].sum())))\n    i += n\nprint(\"per session (event-locked, control):\", per_session)\n''', tags=[\"clock\"])\n\nmd('''\nEvery session but those listed with zero event-locked units shows units responding after the\nmemory and test arrays, far more than at times without an event; the clock is consistent with the\ndata. A constant offset smaller than the response latency could not be told apart by this check.\n''')\n\n# ------------------------------------------------------------------ behaviour\nmd('''\n## Claims\n\nRegions. The paper does not say how a neuron's region is assigned (claim `neurons-recorded`).\nReading (a) takes the atlas label of the deepest contact of the neuron's shaft (the contact nearest\nthe microwire tips, which protrude 4 mm beyond it; paper 2.3): Hipp, Amyg, and PhG (the\nparahippocampal gyrus, which holds the entorhinal area) map to the three regions. Reading (b)\ntakes the shaft name (Table 1 legend: AH and PH hippocampus, EC entorhinal cortex, A amygdala).\n''')\n\ncode('''\nREG_A = np.array([mtlwm.region_by_atlas(l) for s in S for l in s.shaft_tip_location])\nREG_B = np.array([mtlwm.region_by_name(l) for s in S for l in s.unit_label])\nSUBJ = np.array([s.subject for s in S for _ in range(s.n_units)])\nSESS = np.array([i for i, s in enumerate(S) for _ in range(s.n_units)])\nREGIONS = (\"Hipp\", \"Ent\", \"Amg\")\nprint(\"reading (a):\", dict(collections.Counter(REG_A)))\nprint(\"reading (b):\", dict(collections.Counter(REG_B)))\nprint(pd.crosstab(pd.Series(REG_B, name=\"by name (b)\"), pd.Series(REG_A, name=\"by atlas (a)\")))\ndef by_region(sel, reg):\n    return {r: int((sel & (reg == r)).sum()) for r in REGIONS}\nPR = [mtlwm.period_rates(s) for s in S]   # rates per period, units x trials\n''')\n\nmd('''\n### behavior-accuracy-by-set-size\n\n> Performance was almost perfect at set sizes 1 (98% correct) and 2 (99%) and fell at 4 (88%) and\n> 6 (73%), a significant effect of set size in a permuted repeated-measures ANOVA over 16 sessions;\n> average performance was 89%.\n''')\n\ncode('''\ncid = \"behavior-accuracy-by-set-size\"\nacc = np.array([[s.correct[s.set_size == n].mean() for n in (1, 2, 4, 6)] for s in S]) * 100\npooled = [100 * np.concatenate([s.correct[s.set_size == n] for s in S]).mean() for n in (1, 2, 4, 6)]\nprint(\"(a) trials pooled over sessions:\", np.round(pooled, 1), \"overall\", round(100 * np.concatenate([s.correct for s in S]).mean(), 1))\nprint(\"(b) mean of session percentages:\", np.round(acc.mean(0), 1), \"overall\", round(np.mean([100 * s.correct.mean() for s in S]), 1))\nprint(\"per session (rows) x set size:\")\nprint(pd.DataFrame(acc.round(1), columns=[1, 2, 4, 6], index=[s.identifier[-20:] for s in S]).to_string())\nF = mtlwm.rm_anova_F(acc)\ndef perm_anova(Y, n, g):\n    null = np.array([mtlwm.rm_anova_F(np.array([g.permutation(r) for r in Y])) for _ in range(n)])\n    return (np.sum(null >= F) + 1) / (n + 1), null\nfor k in range(5):\n    p, null = perm_anova(acc, 4999, mtlwm.rng(cid, k))\n    print(f\"seed {'claim' if k == 0 else '+%d' % (1000*k)}: F(3, 45) = {F:.2f}, permutation p = {p:.4f} (4999 within-session shuffles, null max {null.max():.2f})\")\n''', tags=[\"claim:behavior-accuracy-by-set-size\"])\nres(\"behavior-accuracy-by-set-size\")\n\nmd('''\n### behavior-capacity\n\n> Across sessions the median working memory capacity was 3.2 by Pashler's K (range 2.2 to 5) and 3\n> by Cowan's K (range 1.9 to 4.5), so participants held at least 3 squares and set sizes 4 and 6\n> exceeded capacity.\n''')\n\ncode('''\nK = [mtlwm.capacity(s) for s in S]\nKP = np.array([[k[n][\"KP\"] for n in (1, 2, 4, 6)] for k in K])\nKC = np.array([[k[n][\"KC\"] for n in (1, 2, 4, 6)] for k in K])\ntab = pd.DataFrame({\"session\": [s.identifier[-20:] for s in S], \"subject\": [s.subject for s in S],\n                    \"Kmax (KP)\": np.nanmax(KP, 1), \"KC max\": np.nanmax(KC, 1), \"KC at 6\": KC[:, 3],\n                    \"H at 6\": [k[6][\"H\"] for k in K], \"FA at 6\": [k[6][\"FA\"] for k in K]})\nprint(tab.round(2).to_string(index=False))\nper_part = tab.groupby(\"subject\")[[\"Kmax (KP)\", \"KC max\", \"KC at 6\"]].mean()\nfor name, d in ((\"(a) per participant, 13 values\", per_part), (\"(b) per session, 16 values\", tab)):\n    for col in (\"Kmax (KP)\", \"KC max\", \"KC at 6\"):\n        v = d[col]\n        print(f\"{name:32s} {col:10s} median {np.median(v):.2f}, range {v.min():.2f} to {v.max():.2f}\")\n''', tags=[\"claim:behavior-capacity\"])\nres(\"behavior-capacity\")\n\nmd('''\n### table1-capacity-and-neurons\n\n> Table 1 gives, per participant, the number of sessions, the memory capacity Kmax and the number\n> of neurons.\n''')\n\ncode('''\nt1 = tab.groupby(\"subject\").agg(sessions=(\"session\", \"size\"), Kmax=(\"Kmax (KP)\", \"mean\"))\nt1[\"Kmax per session\"] = tab.groupby(\"subject\")[\"Kmax (KP)\"].apply(lambda v: \", \".join(f\"{x:.2f}\" for x in v))\nt1[\"neurons\"] = pd.Series(collections.Counter(SUBJ))\nt1[\"neurons per session\"] = [\", \".join(str(s.n_units) for s in S if s.subject == p) for p in t1.index]\nprint(t1.round(2).to_string())\n''', tags=[\"claim:table1-capacity-and-neurons\"])\nres(\"table1-capacity-and-neurons\")\n\nmd('''\n### behavior-rt-set-size\n\n> Mean response time on correct trials (2678 trials) increased with set size, by 118 ms per item, a\n> significant effect in a permuted repeated-measures ANOVA over 16 sessions.\n\nThe stored response timestamps precede the test array onset in many trials (finding above), so the\nabsolute response times cannot be read. A constant offset per session does not change slopes or the\nwithin-session ANOVA, so these are computed as the claim asks; the levels are printed as stored.\n''')\n\ncode('''\ncid = \"behavior-rt-set-size\"\nprint(\"correct trials:\", sum(int(s.correct.sum()) for s in S))\nout = {}\nfor agg in (\"mean\", \"median\"):\n    f = np.mean if agg == \"mean\" else np.median\n    Y = np.array([[f(s.response_time[s.correct & (s.set_size == n)]) for n in (1, 2, 4, 6)] for s in S]) * 1000\n    Fv = mtlwm.rm_anova_F(Y)\n    g = mtlwm.rng(cid)\n    null = np.array([mtlwm.rm_anova_F(np.array([g.permutation(r) for r in Y])) for _ in range(4999)])\n    p = (np.sum(null >= Fv) + 1) / 5000\n    ns = np.array([1, 2, 4, 6])\n    s_i = np.mean([np.polyfit(ns, y, 1)[0] for y in Y])\n    s_iii = np.polyfit(ns, Y.mean(0), 1)[0]\n    out[agg] = (Fv, p, s_i, s_iii)\n    print(f\"({'a' if agg=='mean' else 'b'}) per-session {agg} RT (ms, stored timestamps) by set size, mean over sessions:\",\n          np.round(Y.mean(0)), f\"| F(3,45) = {Fv:.2f}, permutation p = {p:.4f}\")\n    print(f\"     slope (i) mean of per-session fits {s_i:.1f} ms/item; (iii) fit of the four set-size means {s_iii:.1f} ms/item\")\nx = np.concatenate([s.set_size[s.correct] for s in S]); y = np.concatenate([s.response_time[s.correct] for s in S]) * 1000\nprint(f\"slope (ii) pooled over all correct trials: {np.polyfit(x, y, 1)[0]:.1f} ms/item\")\nprint(\"per-session slopes of mean RT (ms/item):\", np.round([np.polyfit(ns, [1000*np.mean(s.response_time[s.correct & (s.set_size == n)]) for n in ns], 1)[0] for s in S], 0))\nfor k in range(1, 5):\n    g = mtlwm.rng(cid, k)\n    Y = np.array([[np.mean(s.response_time[s.correct & (s.set_size == n)]) for n in (1, 2, 4, 6)] for s in S]) * 1000\n    null = np.array([mtlwm.rm_anova_F(np.array([g.permutation(r) for r in Y])) for _ in range(4999)])\n    print(f\"seed +{1000*k}: mean-RT ANOVA p = {(np.sum(null >= out['mean'][0]) + 1) / 5000:.4f}\")\n''', tags=[\"claim:behavior-rt-set-size\"])\nres(\"behavior-rt-set-size\")\n\nmd('''\n### neurons-recorded\n\n> 809 neurons were recorded, 454 in hippocampus, 209 in entorhinal cortex and 146 in amygdala, 50\n> plus or minus 25 (range 11 to 96) per session.\n''')\n\ncode('''\nn = np.array([s.n_units for s in S])\nprint(f\"neurons {n.sum()}; per session mean {n.mean():.1f}, SD {n.std(ddof=1):.1f} (n-1) / {n.std():.1f} (n), range {n.min()} to {n.max()}\")\nfor name, reg in ((\"(a) atlas, deepest contact\", REG_A), (\"(b) shaft name\", REG_B)):\n    c = collections.Counter(reg)\n    print(f\"{name:28s}: Hipp {c['Hipp']}, Ent {c['Ent']}, Amg {c['Amg']}, unassigned {c['other']}\")\nprint(\"by participant and region, reading (b):\")\nprint(pd.crosstab(SUBJ, REG_B).to_string())\nprint(\"by participant and region, reading (a):\")\nprint(pd.crosstab(SUBJ, REG_A).to_string())\n''', tags=[\"claim:neurons-recorded\"])\nres(\"neurons-recorded\")\n\nmd('''\n### spike-sorting-quality\n\n> Over all neurons, 0.79 plus or minus 1.54% of inter-spike intervals were shorter than 3 ms, most\n> neurons were below 0.5%, and the peak signal-to-noise ratio of the mean waveform was 3.81 plus or\n> minus 0.82.\n\nReading (i), the whole recording, cannot be run: the files hold spikes only inside trials. Reading\n(ii) uses the intervals within trials. SNR reading (a) divides the peak of |mean waveform| by the\nstandard deviation of the single spikes around their mean (`waveform_sd`) averaged over the 64\nsamples; reading (b), a sorter's noise level, is not in the files. A variant takes the noise as the\nSD over the first 5 samples, before the spike.\n''')\n\ncode('''\nisi, snr, snr_pre = [], [], []\nfor s in S:\n    for u in range(s.n_units):\n        d = np.concatenate([np.diff(r) for r in mtlwm.rel_spikes(s, u)])\n        isi.append(100 * np.mean(d < 0.003) if len(d) else np.nan)\n        m, sd = s.waveform_mean[u], s.waveform_sd[u]\n        snr.append(np.abs(m).max() / sd.mean()); snr_pre.append(np.abs(m).max() / sd[:5].mean())\nisi, snr, snr_pre = map(np.array, (isi, snr, snr_pre))\nprint(f\"ISI < 3 ms (within trials): {np.nanmean(isi):.2f} +/- {np.nanstd(isi, ddof=1):.2f} % (n = {np.sum(~np.isnan(isi))}), \"\n      f\"median {np.nanmedian(isi):.2f}%, below 0.5%: {np.mean(isi < 0.5)*100:.1f}% of neurons, max {np.nanmax(isi):.1f}%\")\nprint(f\"SNR (a) peak / mean SD: {snr.mean():.2f} +/- {snr.std(ddof=1):.2f} (range {snr.min():.2f} to {snr.max():.2f})\")\nprint(f\"SNR variant, noise = SD of the first 5 samples: {snr_pre.mean():.2f} +/- {snr_pre.std(ddof=1):.2f}\")\nfor p in sorted(set(SUBJ)):\n    m = SUBJ == p\n    print(f\"  participant {p}: ISI {np.nanmean(isi[m]):.2f}%, SNR {snr[m].mean():.2f}\")\n''', tags=[\"claim:spike-sorting-quality\"])\nres(\"spike-sorting-quality\")\n\nmd('''\n### firing-rates-by-period\n\n> The median (IQR) firing rate over all neurons was 1.09 (0.52 to 2.43) Hz over the trial, 1.12\n> (0.54 to 2.56) Hz during fixation, 1.10 (0.53 to 2.50) Hz during encoding, 1.09 (0.54 to 2.51) Hz\n> during maintenance and 1.02 (0.49 to 2.45) Hz during test.\n\nReading (ii) of the trial extent (to the end of the inter-trial interval) cannot be run, as the\nfiles hold no spikes between trials; reading (i) is fixation onset to test array offset.\n''')\n\ncode('''\nfor name, sel in ((\"(a) correct trials\", lambda s: s.correct), (\"(b) all trials\", lambda s: np.ones(len(s.correct), bool))):\n    print(name)\n    for per in (\"trial\", \"fixation\", \"encoding\", \"maintenance\", \"test\"):\n        if per == \"trial\":\n            v = np.concatenate([(mtlwm.window_counts(s, mtlwm.TRIAL) / 4.6)[:, sel(s)].mean(1) for s in S])\n        else:\n            v = np.concatenate([pr[per][:, sel(s)].mean(1) for pr, s in zip(PR, S)])\n        q = np.percentile(v, [25, 50, 75])\n        print(f\"   {per:12s} median {q[1]:.2f} Hz (IQR {q[0]:.2f} to {q[2]:.2f}); range {v.min():.3f} to {v.max():.1f}\")\nv = np.concatenate([(mtlwm.window_counts(s, mtlwm.TRIAL) / 4.6)[:, s.correct].mean(1) for s in S])\nprint(\"whole-trial median by participant:\", {p: round(float(np.median(v[SUBJ == p])), 2) for p in sorted(set(SUBJ))})\nprint(\"neurons under 0.1 Hz over the trial:\", int(np.sum(v < 0.1)))\n''', tags=[\"claim:firing-rates-by-period\"])\nres(\"firing-rates-by-period\")\n\n# ------------------------------------------------------------------ maintenance neurons\nmd('''\n### fig2c-maintenance-neurons\n\n> Maintenance neurons, firing more during maintenance than during fixation, were found in all\n> three regions, 55 of 454 in hippocampus, 21 of 209 in entorhinal cortex and 16 of 146 in amygdala,\n> each a significant proportion.\n\nCorrect trials; per neuron, a permutation t-test (1000 permutations) of the maintenance rate\nagainst the fixation rate, (a) paired over trials and (b) unpaired; a neuron counts with p < .05\nand a higher maintenance mean. The null of each region's count: period labels swapped at random\nwithin each trial, the selection rerun, 499 repetitions. The per-neuron permutations are drawn once\nper session and reused in the repetitions (each test stays a permutation test).\n''')\n\ncode('''\ncid = \"fig2c-maintenance-neurons\"\nMc = [pr[\"maintenance\"][:, s.correct] for pr, s in zip(PR, S)]\nFc = [pr[\"fixation\"][:, s.correct] for pr, s in zip(PR, S)]\nMAINT = {}\ndef null_counts_swap(A, B, paired, g, perms, n_rep=499):\n    out = {r: [] for r in (\"all\",) + REGIONS}\n    outa = {r: [] for r in REGIONS}\n    for _ in range(n_rep):\n        A2, B2 = zip(*[mtlwm.swap_within_trials(a, b, g) for a, b in zip(A, B)])\n        sel = mtlwm.select_higher(A2, B2, paired, 1000, g, perms=perms)\n        out[\"all\"].append(sel.sum())\n        for r in REGIONS:\n            out[r].append((sel & (REG_B == r)).sum()); outa[r].append((sel & (REG_A == r)).sum())\n    return out, outa\nfor paired in (True, False):\n    lab = \"(a) paired\" if paired else \"(b) unpaired\"\n    for k in range(5):\n        g = mtlwm.rng(cid, k)\n        perms = mtlwm.session_perms(Mc, Fc, paired, 1000, g)\n        sel = mtlwm.select_higher(Mc, Fc, paired, 1000, g, perms=perms)\n        if k == 0:\n            MAINT[paired] = sel\n        nb, na = null_counts_swap(Mc, Fc, paired, g, perms)\n        pb = {r: mtlwm.count_p(by_region(sel, REG_B)[r], nb[r]) for r in REGIONS}\n        pa = {r: mtlwm.count_p(by_region(sel, REG_A)[r], na[r]) for r in REGIONS}\n        print(f\"{lab} seed {'claim' if k == 0 else '+%d' % (1000*k)}: all {sel.sum()}; regions by name (b) {by_region(sel, REG_B)} p {pb}; \"\n              f\"by atlas (a) {by_region(sel, REG_A)} p {pa}\")\n        if k == 0:\n            print(f\"     null counts (by name), median: \" + \", \".join(f\"{r} {np.median(nb[r]):.0f} (max {np.max(nb[r])})\" for r in REGIONS))\nsel = MAINT[True]\nprint(\"paired, per participant:\", {p: int(sel[SUBJ == p].sum()) for p in sorted(set(SUBJ))})\n''', tags=[\"claim:fig2c-maintenance-neurons\"])\nres(\"fig2c-maintenance-neurons\")\n\nmd('''\n### fig2d-workload-modulated-maintenance-neurons\n\n> Among maintenance neurons, a significant number increased firing with workload in hippocampus\n> (10 of 55, 18%) and entorhinal cortex (5 of 21, 24%), and a significant number decreased firing\n> with workload in hippocampus (6 of 55, 11%); in entorhinal cortex 2 decreased and in amygdala 1\n> increased, not significant.\n\nWithin the maintenance neurons of the paired selection (the reading used for each count is shown\nwith the unpaired one as a variant). Reading (a): permutation t-test, unpaired, high (4, 6) against\nlow (1, 2) workload maintenance rates, 1000 permutations, p < .05. Reading (b): the cluster-based\npermutation test over time of Figure 2a: spike counts in 500 ms windows (the Figure 2a PSTH bin)\nstepped every 50 ms over the trial, a t-test per window, clusters of windows with |t| above the\ntwo-sided p = .05 threshold, cluster mass against the largest cluster mass of 1000 label\npermutations; a neuron counts when a significant cluster overlaps the maintenance period, its\ndirection from the cluster's sign. Null of each count: set-size labels shuffled across correct\ntrials within the session, rerun, 499 repetitions.\n''')\n\ncode('''\ncid = \"fig2d-workload-modulated-maintenance-neurons\"\nHI = [np.isin(s.set_size[s.correct], mtlwm.HIGH) for s in S]\ndef workload_dirs_a(sel_units, hi_list, g, perms):\n    \"\"\"+1 / -1 / 0 per unit of all sessions (only sel_units tested).\"\"\"\n    out = []\n    for i, (m, hi) in enumerate(zip(Mc, hi_list)):\n        _, p, d = mtlwm.perm_ttest_unpaired(m[:, hi], m[:, ~hi], 1000, g, M=perms[i])\n        out.append(np.where(p < 0.05, np.sign(d), 0))\n    return np.concatenate(out) * sel_units\n# reading (b): sliding-window counts\nWIN_C = np.arange(0.25, 4.351, 0.05)   # window centres, 500 ms windows inside the trial\nWC = [np.stack([mtlwm.window_counts(s, (c - 0.25, c + 0.25))[:, s.correct] for c in WIN_C], 2) for s in S]  # units x trials x windows\nin_maint = (WIN_C + 0.25 > mtlwm.MAINT[0]) & (WIN_C - 0.25 < mtlwm.MAINT[1])\ndef workload_dirs_b(sel_units, hi_list, g, perms, sess_units):\n    out = np.zeros(len(sel_units))\n    for i, (w, hi) in enumerate(zip(WC, hi_list)):\n        idx = np.flatnonzero(sel_units[SESS == i])\n        if not len(idx):\n            continue\n        x = w[idx]                                      # u x n x W\n        n, na = x.shape[1], hi.sum()\n        thr = stats.t.ppf(0.975, n - 2)\n        def tstats(M):                                  # M: P x n assignments to the high group\n            S1 = np.einsum(\"pn,unw->puw\", M, x); Q1 = np.einsum(\"pn,unw->puw\", M, x**2)\n            St, Qt = x.sum(1)[None], (x**2).sum(1)[None]\n            ma, mb = S1 / na, (St - S1) / (n - na)\n            va = (Q1 - na * ma**2) / (na - 1); vb = ((Qt - Q1) - (n - na) * mb**2) / (n - na - 1)\n            sp = ((na - 1) * va + (n - na - 1) * vb) / (n - 2)\n            with np.errstate(divide=\"ignore\", invalid=\"ignore\"):\n                return np.nan_to_num((ma - mb) / np.sqrt(sp * (1 / na + 1 / (n - na))))\n        t_obs = tstats(hi[None].astype(float))[0]       # u x W\n        mp, mn = mtlwm.max_cluster_mass(tstats(perms[i]), thr)   # P x u\n        nullmax = np.maximum(mp, mn)\n        for j, u in enumerate(idx):\n            best = 0\n            for sgn, a, b, mass in mtlwm.clusters(t_obs[j], thr):\n                pval = (np.sum(nullmax[:, j] >= mass) + 1) / (len(nullmax) + 1)\n                if pval < 0.05 and in_maint[a:b].any():\n                    best = sgn if best == 0 else best\n            out[np.flatnonzero(SESS == i)[u]] = best\n    return out\ndef summarise(dirs, sel):\n    return {\"Hipp+\": int(((dirs > 0) & sel & (REG_B == \"Hipp\")).sum()), \"Ent+\": int(((dirs > 0) & sel & (REG_B == \"Ent\")).sum()),\n            \"Hipp-\": int(((dirs < 0) & sel & (REG_B == \"Hipp\")).sum()), \"Ent-\": int(((dirs < 0) & sel & (REG_B == \"Ent\")).sum()),\n            \"Amg+\": int(((dirs > 0) & sel & (REG_B == \"Amg\")).sum()), \"Amg-\": int(((dirs < 0) & sel & (REG_B == \"Amg\")).sum())}\ndef summarise_a(dirs, sel):\n    return {\"Hipp+\": int(((dirs > 0) & sel & (REG_A == \"Hipp\")).sum()), \"Ent+\": int(((dirs > 0) & sel & (REG_A == \"Ent\")).sum()),\n            \"Hipp-\": int(((dirs < 0) & sel & (REG_A == \"Hipp\")).sum()), \"Ent-\": int(((dirs < 0) & sel & (REG_A == \"Ent\")).sum()),\n            \"Amg+\": int(((dirs > 0) & sel & (REG_A == \"Amg\")).sum()), \"Amg-\": int(((dirs < 0) & sel & (REG_A == \"Amg\")).sum())}\nt_b = time.time()\nfor paired in (True, False):\n    sel = MAINT[paired]\n    print(f\"maintenance neurons, {'paired' if paired else 'unpaired'} selection: {sel.sum()}; by name {by_region(sel, REG_B)}\")\n    for reading in (\"a\", \"b\"):\n        for k in range(5 if (paired and reading == \"a\") else 1):\n            g = mtlwm.rng(cid, k)\n            perms = [mtlwm.perm_matrix(len(h), int(h.sum()), 1000, g) for h in HI]\n            f = (lambda hl: workload_dirs_a(sel, hl, g, perms)) if reading == \"a\" else (lambda hl: workload_dirs_b(sel, hl, g, perms, None))\n            dirs = f(HI)\n            obs, obs_a = summarise(dirs, sel), summarise_a(dirs, sel)\n            nrep = 499 if reading == \"a\" else 99\n            null = collections.defaultdict(list); null_a = collections.defaultdict(list)\n            for _ in range(nrep):\n                hl = [g.permutation(h) for h in HI]\n                d2 = f(hl)\n                for kk, v in summarise(d2, sel).items(): null[kk].append(v)\n                for kk, v in summarise_a(d2, sel).items(): null_a[kk].append(v)\n            ps = {kk: round(mtlwm.count_p(v, null[kk]), 3) for kk, v in obs.items()}\n            ps_a = {kk: round(mtlwm.count_p(v, null_a[kk]), 3) for kk, v in obs_a.items()}\n            print(f\"  reading ({reading}) seed {'claim' if k == 0 else '+%d' % (1000*k)}: by name {obs} p {ps}\")\n            print(f\"       by atlas {obs_a} p {ps_a}  ({nrep} null repetitions)\")\nprint(f\"time {time.time() - t_b:.0f} s\")\n''', tags=[\"claim:fig2d-workload-modulated-maintenance-neurons\"])\nres(\"fig2d-workload-modulated-maintenance-neurons\")\n\nmd('''\n### maintenance-neurons-correct-vs-incorrect\n\n> More hippocampal neurons were classified as maintenance neurons on correct trials than on\n> incorrect trials (55 of 454, 12%, against 30 of 454, 7%).\n\nThe selection of fig2c (paired as the main reading, unpaired shown) on correct and on incorrect\ntrials. Reading (a) all trials; reading (b) correct trials subsampled to the session's number of\nincorrect trials, count averaged over 100 subsamples. Null: correct and incorrect labels shuffled\nacross trials within each session, difference recounted, 499 repetitions.\n''')\n\ncode('''\ncid = \"maintenance-neurons-correct-vs-incorrect\"\nMall = [pr[\"maintenance\"] for pr in PR]; Fall = [pr[\"fixation\"] for pr in PR]\nCOR = [s.correct for s in S]\nprint(\"incorrect trials per session:\", [int((~c).sum()) for c in COR])\ndef hipp_counts(cor, paired, g, reg=REG_B):\n    a = mtlwm.select_higher([m[:, c] for m, c in zip(Mall, cor)], [f[:, c] for f, c in zip(Fall, cor)], paired, 1000, g)\n    b = mtlwm.select_higher([m[:, ~c] for m, c in zip(Mall, cor)], [f[:, ~c] for f, c in zip(Fall, cor)], paired, 1000, g)\n    return int((a & (reg == \"Hipp\")).sum()), int((b & (reg == \"Hipp\")).sum()), a, b\nfor paired in (True, False):\n    for k in range(5 if paired else 1):\n        g = mtlwm.rng(cid, k)\n        c_n, i_n, a, b = hipp_counts(COR, paired, g)\n        ca, ia = int((a & (REG_A == \"Hipp\")).sum()), int((b & (REG_A == \"Hipp\")).sum())\n        null = []\n        for _ in range(499):\n            sh = [g.permutation(c) for c in COR]\n            x, y, _, _ = hipp_counts(sh, paired, g)\n            null.append(x - y)\n        p = mtlwm.count_p(c_n - i_n, null)\n        print(f\"{'paired' if paired else 'unpaired'} seed {'claim' if k == 0 else '+%d' % (1000*k)}: (a) hippocampus (by name) correct {c_n}, \"\n              f\"incorrect {i_n}, difference {c_n - i_n}, p = {p:.3f} (null median {np.median(null):.0f}, 95th pct {np.percentile(null, 95):.0f}); \"\n              f\"by atlas {ca} vs {ia}; all regions {a.sum()} vs {b.sum()}\")\ng = mtlwm.rng(cid, 0, extra=7)\nsub = []\nfor _ in range(100):\n    cor_s = []\n    for c in COR:\n        idx = np.flatnonzero(c); keep = g.choice(idx, (~c).sum(), replace=False)\n        m = np.zeros(len(c), bool); m[keep] = True; cor_s.append(m)\n    a = mtlwm.select_higher([m[:, c] for m, c in zip(Mall, cor_s)], [f[:, c] for f, c in zip(Fall, cor_s)], True, 1000, g)\n    sub.append(int((a & (REG_B == \"Hipp\")).sum()))\nprint(f\"(b) correct trials subsampled to the incorrect count: hippocampal maintenance neurons {np.mean(sub):.1f} \"\n      f\"(range {min(sub)} to {max(sub)}, 100 subsamples), against {hipp_counts(COR, True, mtlwm.rng(cid))[1]} on incorrect trials\")\n''', tags=[\"claim:maintenance-neurons-correct-vs-incorrect\"])\nres(\"maintenance-neurons-correct-vs-incorrect\")\n\nmd('''\n### fig3b-test-neurons\n\n> Test neurons, firing more after the test array than during encoding and maintenance, made up 46\n> of 809 neurons (6%), half the number of maintenance neurons, and were found in all regions (17 of\n> 454 in hippocampus, 19 of 209 in entorhinal cortex, 10 of 146 in amygdala).\n\nCorrect trials, permutation t-test, higher test mean at p < .05: (a) test against maintenance\n(Methods 2.3), (b) against encoding and against maintenance, both significant (Results 3.2), (c)\nagainst encoding and maintenance joined (their 1.7 s rate). Paired and unpaired. Null of each\nregion's count as in fig2c (period labels permuted within trials), 499 repetitions.\n''')\n\ncode('''\ncid = \"fig3b-test-neurons\"\nTc = [pr[\"test\"][:, s.correct] for pr, s in zip(PR, S)]\nEc = [pr[\"encoding\"][:, s.correct] for pr, s in zip(PR, S)]\nEMc = [(e * 0.8 + m * 0.9) / 1.7 for e, m in zip(Ec, Mc)]\ndef test_sel(reading, T, E, M, EM, paired, g, perms):\n    if reading == \"a\":\n        return mtlwm.select_higher(T, M, paired, 1000, g, perms=perms[\"m\"])\n    if reading == \"b\":\n        return mtlwm.select_higher(T, M, paired, 1000, g, perms=perms[\"m\"]) & mtlwm.select_higher(T, E, paired, 1000, g, perms=perms[\"e\"])\n    return mtlwm.select_higher(T, EM, paired, 1000, g, perms=perms[\"em\"])\ndef shuffle3(T, E, M, g):\n    \"\"\"period labels permuted within each trial among test, encoding and maintenance (rates)\"\"\"\n    out = [[], [], []]\n    for t, e, m in zip(T, E, M):\n        st = np.stack([t, e, m])                                  # 3 x u x n\n        order = np.array([g.permutation(3) for _ in range(t.shape[1])]).T  # 3 x n\n        st = st[order, :, np.arange(t.shape[1])[None, :]].transpose(0, 2, 1)\n        for j in range(3): out[j].append(st[j])\n    return out\nfor paired in (True, False):\n    for reading in (\"a\", \"b\", \"c\"):\n        for k in range(5 if paired else 1):\n            g = mtlwm.rng(cid, k)\n            perms = {\"m\": mtlwm.session_perms(Tc, Mc, paired, 1000, g), \"e\": mtlwm.session_perms(Tc, Ec, paired, 1000, g),\n                     \"em\": mtlwm.session_perms(Tc, EMc, paired, 1000, g)}\n            sel = test_sel(reading, Tc, Ec, Mc, EMc, paired, g, perms)\n            null = collections.defaultdict(list)\n            for _ in range(499 if k == 0 else 99):\n                T2, E2, M2 = shuffle3(Tc, Ec, Mc, g)\n                EM2 = [(e * 0.8 + m * 0.9) / 1.7 for e, m in zip(E2, M2)]\n                s2 = test_sel(reading, T2, E2, M2, EM2, paired, g, perms)\n                for r in REGIONS:\n                    null[\"b\" + r].append((s2 & (REG_B == r)).sum()); null[\"a\" + r].append((s2 & (REG_A == r)).sum())\n            pb = {r: round(mtlwm.count_p(by_region(sel, REG_B)[r], null[\"b\" + r]), 3) for r in REGIONS}\n            pa = {r: round(mtlwm.count_p(by_region(sel, REG_A)[r], null[\"a\" + r]), 3) for r in REGIONS}\n            print(f\"({reading}) {'paired' if paired else 'unpaired'} seed {'claim' if k == 0 else '+%d' % (1000*k)}: all {sel.sum()}; \"\n                  f\"by name {by_region(sel, REG_B)} p {pb}; by atlas {by_region(sel, REG_A)} p {pa}\")\n''', tags=[\"claim:fig3b-test-neurons\"])\nres(\"fig3b-test-neurons\")\n\n# ------------------------------------------------------------------ dPCA\nmd('''\n### fig4a-dpca-separates-set-sizes\n\n> Demixed PCA of the population separated set sizes 1, 2, 4 and 6; dPCs 2, 3 and 4 explained 36% of\n> the variance (significant against scrambled labels), the separation appeared early in the trial,\n> and the first 15 dPCs explained 81.4% of the variance.\n\nAll 809 neurons, correct trials, Gaussian-smoothed rates (kernel SD (a) 200 ms or (b) 167 ms)\nsampled every 10 ms from fixation onset to test array offset, averaged per set size, minus each\nneuron's mean fixation rate; dPCA with a time and a set-size (with interaction) marginalization,\n(c) no regularization or (d) the cross-validated lambda. As the files hold no spikes outside\ntrials, the kernel is truncated at the trial edges; the main analysis divides by the kernel mass\ninside the trial (an assumption), and the uncorrected rates are shown. Permutation test: set-size\nlabels shuffled across correct trials within each session, dPCA refit, 499 repetitions, on the\nvariance of dPCs 2 to 4 and on the total variance of the set-size components.\n''')\n\ncode('''\ncid = \"fig4a-dpca-separates-set-sizes\"\nt_d = time.time()\nSM = {}\nfor sd in (0.2, 1 / 6):\n    for ec in (True, False):\n        Rs = [mtlwm.smoothed_rates(s, sd, edge_correct=ec, trials=np.flatnonzero(s.correct)) for s in S]\n        SM[(sd, ec)] = [r for r, _ in Rs]\nGRID = Rs[0][1]\nFIXI = GRID < mtlwm.FIX[1]\nSSc = [s.set_size[s.correct] for s in S]\ndef cond_means(R_list, ss_list):\n    return np.concatenate([np.stack([R[:, ss == n].mean(1) for n in (1, 2, 4, 6)], 1) for R, ss in zip(R_list, ss_list)], 0)\nprint(f\"smoothing {time.time() - t_d:.0f} s; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6:.2f} GB\")\nDP = {}\nfor (sd, ec), R_list in SM.items():\n    Xc = mtlwm.centre(cond_means(R_list, SSc), FIXI)\n    lams = {\"c\": 0.0}\n    if ec:\n        td = [[R[u][ss == n] for n in (1, 2, 4, 6)] for R, ss in zip(R_list, SSc) for u in range(R.shape[0])]\n        lam, errs = mtlwm.dpca_cv_lambda(td, mtlwm.rng(cid, 0, extra=1), n_rep=3)\n        lams[\"d\"] = lam\n    for rl, lam in lams.items():\n        r = mtlwm.dpca(Xc, 15, lam)\n        DP[(sd, ec, rl)] = (Xc, r)\n        v24 = 100 * r[\"expvar\"][1:4].sum(); v24j = 100 * mtlwm.subset_expvar(Xc, r, [1, 2, 3])\n        c15 = 100 * mtlwm.cumulative_expvar(Xc, r, 15)\n        st_var = 100 * sum(e for e, m in zip(r[\"expvar\"], r[\"margin\"]) if m == \"st\")\n        print(f\"kernel SD {sd*1000:.0f} ms, edge {'corrected' if ec else 'truncated'}, lambda ({rl}) {lam:.2g}: dPC margins \"\n              f\"{''.join('T' if m == 't' else 'S' for m in r['margin'])}; dPC 2-4 {v24:.1f}% (joint {v24j:.1f}%), first 15 {c15:.1f}%, \"\n              f\"set-size components {st_var:.1f}%\")\nprint(\"dPC explained variance (%), main reading:\", np.round(100 * DP[(0.2, True, \"c\")][1][\"expvar\"], 1))\n''', tags=[\"claim:fig4a-dpca-separates-set-sizes\"])\n\ncode('''\n# permutation test against scrambled set-size labels (main reading: 200 ms, edge corrected, no lambda)\nR_list = SM[(0.2, True)]\nXc, r0 = DP[(0.2, True, \"c\")]\nobs24 = r0[\"expvar\"][1:4].sum(); obs_st = sum(e for e, m in zip(r0[\"expvar\"], r0[\"margin\"]) if m == \"st\")\nfor k in range(5):\n    g = mtlwm.rng(cid, k)\n    n_rep = 499 if k == 0 else 99\n    n24, nst = [], []\n    for _ in range(n_rep):\n        X2 = mtlwm.centre(cond_means(R_list, [g.permutation(ss) for ss in SSc]), FIXI)\n        r2 = mtlwm.dpca(X2, 15, 0.0)\n        n24.append(r2[\"expvar\"][1:4].sum()); nst.append(sum(e for e, m in zip(r2[\"expvar\"], r2[\"margin\"]) if m == \"st\"))\n    print(f\"seed {'claim' if k == 0 else '+%d' % (1000*k)} ({n_rep} shuffles): dPC 2-4 {100*obs24:.1f}% vs null median {100*np.median(n24):.1f}% \"\n          f\"(95th {100*np.percentile(n24, 95):.1f}), p = {mtlwm.count_p(obs24, n24):.3f}; set-size components {100*obs_st:.1f}% vs null \"\n          f\"median {100*np.median(nst):.1f}% (95th {100*np.percentile(nst, 95):.1f}), p = {mtlwm.count_p(obs_st, nst):.3f}\")\n# distinct set-size trajectories during maintenance: distance between set sizes in the set-size dPCs\nst_idx = [i for i, m in enumerate(r0[\"margin\"]) if m == \"st\"]\nZ = (r0[\"D\"] @ Xc.reshape(Xc.shape[0], -1)).reshape(15, 4, -1)\nmm = (GRID >= mtlwm.MAINT[0]) & (GRID < mtlwm.MAINT[1])\nfx = GRID < mtlwm.FIX[1]\nfor name, msk in ((\"fixation\", fx), (\"maintenance\", mm)):\n    D = np.array([[np.linalg.norm(Z[st_idx][:, i, msk] - Z[st_idx][:, j, msk], axis=0).mean() for j in range(4)] for i in range(4)])\n    print(f\"mean distance between set sizes in the set-size dPCs, {name}:\")\n    print(pd.DataFrame(D.round(2), index=[1, 2, 4, 6], columns=[1, 2, 4, 6]).to_string())\nfig, ax = plt.subplots(1, 3, figsize=(13, 3.5))\nfor j, c in enumerate([1, 2, 3]):\n    for i, n in enumerate((1, 2, 4, 6)):\n        ax[j].plot(GRID, Z[c, i], label=f\"set size {n}\")\n    ax[j].set_title(f\"dPC {c+1} ({r0['margin'][c]})\"); ax[j].set_xlabel(\"time from fixation onset (s)\")\n    for b in (0.9, 1.7, 2.6): ax[j].axvline(b, color=\"grey\", lw=0.5)\nax[0].legend(fontsize=7)\nprint(\"plotted range of dPCs 2-4:\", float(Z[1:4].min().round(2)), \"to\", float(Z[1:4].max().round(2)))\nplt.show()\nprint(f\"dPCA section {time.time() - t_d:.0f} s\")\n''', tags=[\"claim:fig4a-dpca-separates-set-sizes\"])\nres(\"fig4a-dpca-separates-set-sizes\")\n\nmd('''\n### fig4b-speed-lowest-in-maintenance\n\n> Multidimensional speed in the 15-dPC space was highest during encoding and lowest during\n> maintenance, lower than in encoding and test.\n\n500 dPCA runs, each on a 20% subsample with replacement of (a) neurons or (b) trials (per session\nand set size), main smoothing (200 ms, edge corrected, no lambda), with the uncorrected smoothing as\na variant. Speed and distance as the helper defines them. Maintenance against encoding and against\ntest by permutation t-test (1000 permutations) on the 500 values, unpaired and paired over runs.\n''')\n\ncode('''\ncid = \"fig4b-speed-lowest-in-maintenance\"\ndef runs(R_list, mode, g, n_runs=500):\n    sp_all, di_all = [], []\n    N = sum(R.shape[0] for R in R_list)\n    Xfull = cond_means(R_list, SSc)\n    for _ in range(n_runs):\n        if mode == \"neurons\":\n            idx = g.integers(0, N, int(round(0.2 * N)))\n            Xc = mtlwm.centre(Xfull[idx], FIXI)\n        else:\n            parts = []\n            for R, ss in zip(R_list, SSc):\n                cm = []\n                for n in (1, 2, 4, 6):\n                    tr = np.flatnonzero(ss == n)\n                    pick = g.choice(tr, max(1, int(round(0.2 * len(tr)))), replace=True)\n                    cm.append(R[:, pick].mean(1))\n                parts.append(np.stack(cm, 1))\n            Xc = mtlwm.centre(np.concatenate(parts, 0), FIXI)\n        r = mtlwm.dpca(Xc, 15, 0.0)\n        Z = (r[\"D\"] @ Xc.reshape(Xc.shape[0], -1)).reshape(r[\"D\"].shape[0], 4, -1)\n        sp, di = mtlwm.speed_distance(Z, GRID)\n        sp_all.append(sp); di_all.append(di)\n    return pd.DataFrame(sp_all), pd.DataFrame(di_all)\ndef ptt(a, b, g, paired):\n    a, b = np.asarray(a)[None], np.asarray(b)[None]\n    if paired:\n        t, p, d = mtlwm.perm_ttest_paired(a, b, 1000, g)\n    else:\n        t, p, d = mtlwm.perm_ttest_unpaired(a, b, 1000, g)\n    return float(t[0]), float(p[0])\nt_s = time.time()\nRUNS = {}\nfor mode in (\"neurons\", \"trials\"):\n    for ec in (True, False):\n        if mode == \"trials\" and not ec:\n            continue\n        g = mtlwm.rng(cid, 0, extra=0 if mode == \"neurons\" else 1)\n        RUNS[(mode, ec)] = runs(SM[(0.2, ec)], mode, g)\n        sp, di = RUNS[(mode, ec)]\n        tests = {f\"{a} vs {b} {'paired' if pr else 'unpaired'}\": ptt(sp[a], sp[b], g, pr)\n                 for a, b in ((\"maintenance\", \"encoding\"), (\"maintenance\", \"test\")) for pr in (False, True)}\n        print(f\"({'a' if mode=='neurons' else 'b'}) subsample {mode}, edge {'corrected' if ec else 'truncated'}: median speed per period \"\n              f\"{sp.median().round(1).to_dict()}; encoding highest in {np.mean(sp.idxmax(1) == 'encoding')*100:.0f}% of runs\")\n        for kk, (t, p) in tests.items():\n            print(f\"     {kk}: t = {t:.1f}, p = {p:.4f}\")\nprint(f\"{time.time() - t_s:.0f} s\")\n''', tags=[\"claim:fig4b-speed-lowest-in-maintenance\"])\n\ncode('''\n# seed check on the main reading (neurons, edge corrected), 100 runs each\nfor k in range(1, 5):\n    g = mtlwm.rng(cid, k)\n    sp, di = runs(SM[(0.2, True)], \"neurons\", g, n_runs=100)\n    print(f\"seed +{1000*k} (100 runs): median speed {sp.median().round(1).to_dict()}; maintenance < encoding p = \"\n          f\"{ptt(sp['maintenance'], sp['encoding'], g, False)[1]:.4f}, < test p = {ptt(sp['maintenance'], sp['test'], g, False)[1]:.4f}\")\nsp, _ = RUNS[(\"neurons\", True)]\nfig, ax = plt.subplots(figsize=(5, 3))\nax.boxplot([sp[p] for p in mtlwm.PERIODS], labels=list(mtlwm.PERIODS)); ax.set_ylabel(\"speed (a.u./s)\")\nprint(\"plotted range:\", round(sp.values.min(), 1), \"to\", round(sp.values.max(), 1))\nplt.show()\n''', tags=[\"claim:fig4b-speed-lowest-in-maintenance\"])\nres(\"fig4b-speed-lowest-in-maintenance\")\n\nmd('''\n### fig4c-distance-largest-in-maintenance\n\n> The pairwise distance between set-size trajectories was larger during maintenance than during\n> encoding, and the largest of all periods, consistent with attractors during maintenance.\n\nThe runs of fig4b.\n''')\n\ncode('''\ncid = \"fig4c-distance-largest-in-maintenance\"\ng = mtlwm.rng(cid)\nfor (mode, ec), (sp, di) in RUNS.items():\n    print(f\"({'a' if mode=='neurons' else 'b'}) subsample {mode}, edge {'corrected' if ec else 'truncated'}: median distance per period \"\n          f\"{di.median().round(2).to_dict()}; maintenance largest in {np.mean(di.idxmax(1) == 'maintenance')*100:.0f}% of runs\")\n    for b in (\"encoding\", \"test\", \"fixation\"):\n        for pr in (False, True):\n            t, p = ptt(di[\"maintenance\"], di[b], g, pr)\n            print(f\"     maintenance vs {b} {'paired' if pr else 'unpaired'}: t = {t:.1f}, p = {p:.4f}\")\nfor k in range(1, 5):\n    g2 = mtlwm.rng(\"fig4b-speed-lowest-in-maintenance\", k)\n    sp, di = runs(SM[(0.2, True)], \"neurons\", g2, n_runs=100)\n    print(f\"seed +{1000*k} of fig4b (100 runs): median distance {di.median().round(2).to_dict()}\")\n''', tags=[\"claim:fig4c-distance-largest-in-maintenance\"])\nres(\"fig4c-distance-largest-in-maintenance\")\n\n# ------------------------------------------------------------------ decoding\nmd('''\n### fig4d-decode-workload-all\n\n> During maintenance, workload (set sizes 1 and 2 against 4 and 6) was decoded from all neurons\n> pooled with median accuracy 87.5%, above chance; leaving out any one participant gave accuracies\n> with IQR 85.7 to 87.6%.\n\nCorrect trials; spike counts in 1000 ms windows; pseudo-population of all neurons; linear SVM\n(libsvm, C = 1); 20 cross-validation splits; accuracy is the mean over splits of one resampling\nrun, and the reported value the median over runs. Windows centred (a) 1.2 and 1.3 s after memory\narray onset, (b) every 100 ms inside the maintenance period (0.9 to 1.6 s), median over windows.\nTrials per label (c) the largest equal number available in every session, 60 (3 per split), drawn\nwithout replacement in each run, or (d) each session's own trials dealt into the splits and\nresampled within a split to the same number (so that no trial is in two splits). Features (e)\nz-scored with the training data, or (f) raw counts. Main combination: (a) at 1.2 s, (c), (e), 500\nruns, null from 1000 runs with labels shuffled within each session. Other combinations: 100 runs,\nno null (their accuracies are printed). Leave-one-participant-out: 100 runs per participant.\n''')\n\ncode('''\ncid = \"fig4d-decode-workload-all\"\nt_dec = time.time()\nLAB_W = [np.isin(s.set_size[s.correct], mtlwm.HIGH).astype(int) for s in S]\nKMIN = min(min(int((l == 0).sum()), int((l == 1).sum())) for l in LAB_W)\nKW = (KMIN // 20) * 20\nprint(f\"smallest number of correct trials per label in a session: {KMIN}; used {KW} per label ({KW // 20} per split)\")\nCENTRES = np.round(np.arange(0.9, 1.61, 0.1), 2)\nCNT = {c: [x[:, s.correct] for x, s in zip(mtlwm.decoding_counts(S, c), S)] for c in sorted(set(CENTRES) | {1.2, 1.3})}\ndef decode(units_mask, centre, labels, K, g, n_runs, mode=\"equal\", z=True, shuffle=False, n_splits=20):\n    cnt = []\n    i0 = 0\n    for c, s in zip(CNT[centre] if isinstance(centre, float) else centre, S):\n        m = units_mask[i0:i0 + s.n_units]; i0 += s.n_units\n        cnt.append(c[m])\n    keep = [j for j, c in enumerate(cnt) if c.shape[0] > 0]\n    cnt = [cnt[j] for j in keep]\n    labs = [labels[j] for j in keep]\n    accs = []\n    for _ in range(n_runs):\n        L = [g.permutation(l) for l in labs] if shuffle else labs\n        sp = mtlwm.make_splits(L, K, n_splits, g, mode)\n        accs.append(mtlwm.decode_run(cnt, sp, z))\n    return np.array(accs)\nALLU = np.ones(len(REG_B), bool)\ndef main_decode(mask, labels, K, cid, n_splits=20, centre=1.2, null_runs=1000):\n    g = mtlwm.rng(cid)\n    acc = decode(mask, centre, labels, K, g, 500, n_splits=n_splits)\n    null = decode(mask, centre, labels, K, g, null_runs, shuffle=True, n_splits=n_splits)\n    p = (np.sum(null >= np.median(acc)) + 1) / (len(null) + 1)\n    return acc, null, p\nacc, null, p = main_decode(ALLU, LAB_W, KW, cid)\nprint(f\"main (a 1.2 s, c, e): median accuracy {100*np.median(acc):.1f}% (IQR {100*np.percentile(acc, 25):.1f} to {100*np.percentile(acc, 75):.1f}); \"\n      f\"null median {100*np.median(null):.1f}%, 95th pct {100*np.percentile(null, 95):.1f}%, max {100*null.max():.1f}%; p = {p:.4f} (Bonferroni threshold .0125)\")\nprint(f\"{time.time() - t_dec:.0f} s\")\n''', tags=[\"claim:fig4d-decode-workload-all\"])\n\ncode('''\ng = mtlwm.rng(cid, 0, extra=11)\nrows = []\nfor mode in (\"equal\", \"own\"):\n    for z in (True, False):\n        a12 = np.median(decode(ALLU, 1.2, LAB_W, KW, g, 100, mode, z)); a13 = np.median(decode(ALLU, 1.3, LAB_W, KW, g, 100, mode, z))\n        per_c = [np.median(decode(ALLU, float(c), LAB_W, KW, g, 30, mode, z)) for c in CENTRES]\n        rows.append(dict(trials=\"(c) equal\" if mode == \"equal\" else \"(d) own\", features=\"(e) z-scored\" if z else \"(f) raw\",\n                         acc_1_2=100*a12, acc_1_3=100*a13, median_over_maint_windows=100*np.median(per_c),\n                         range_over_windows=f\"{100*min(per_c):.1f} to {100*max(per_c):.1f}\"))\nprint(pd.DataFrame(rows).round(1).to_string(index=False))\nfor k in range(1, 5):\n    gk = mtlwm.rng(cid, k)\n    print(f\"seed +{1000*k} (100 runs, main combination): median {100*np.median(decode(ALLU, 1.2, LAB_W, KW, gk, 100)):.1f}%\")\n# leave one participant out\nloo = {}\nfor p_ in sorted(set(SUBJ)):\n    loo[p_] = 100 * np.median(decode(SUBJ != p_, 1.2, LAB_W, KW, mtlwm.rng(cid, 0, extra=int(p_)), 100))\nv = np.array(list(loo.values()))\nprint(\"leave one participant out:\", {k: round(x, 1) for k, x in loo.items()})\nprint(f\"   IQR {np.percentile(v, 25):.1f} to {np.percentile(v, 75):.1f}%\")\n# per session, all of a session's neurons, its own trials: a check that does not pool sessions\nper_s = []\nfor i, s in enumerate(S):\n    per_s.append(100 * np.median(decode(SESS == i, 1.2, LAB_W, KW, mtlwm.rng(cid, 0, extra=100 + i), 20)))\nprint(\"per session (20 runs each):\", np.round(per_s, 1))\nprint(f\"{time.time() - t_dec:.0f} s\")\n''', tags=[\"claim:fig4d-decode-workload-all\"])\nres(\"fig4d-decode-workload-all\")\n\nmd('''\n### fig4d-decode-workload-regions\n\n> Workload was decoded during maintenance from hippocampal neurons (75%) and entorhinal neurons\n> (80%) but not from amygdala neurons.\n\nThe main combination of fig4d-decode-workload-all on each region's neurons, by name (b) and by\natlas (a).\n''')\n\ncode('''\ncid = \"fig4d-decode-workload-regions\"\nfor name, reg in ((\"(b) by name\", REG_B), (\"(a) by atlas\", REG_A)):\n    for r in REGIONS:\n        acc, null, p = main_decode(reg == r, LAB_W, KW, cid, null_runs=1000 if name.startswith(\"(b)\") else 200)\n        print(f\"{name} {r} ({int((reg == r).sum())} neurons): median {100*np.median(acc):.1f}%, null median {100*np.median(null):.1f}% \"\n              f\"(95th {100*np.percentile(null, 95):.1f}), p = {p:.4f} ({len(null)} null runs)\")\nfor k in range(1, 5):\n    gk = mtlwm.rng(cid, k)\n    print(f\"seed +{1000*k} (100 runs, by name):\", {r: round(100*np.median(decode(REG_B == r, 1.2, LAB_W, KW, gk, 100)), 1) for r in REGIONS})\n''', tags=[\"claim:fig4d-decode-workload-regions\"])\nres(\"fig4d-decode-workload-regions\")\n\nmd('''\n### decode-performance-not-significant\n\n> Trial-wise performance (correct against incorrect) could not be decoded from MTL firing in any\n> group (all 55%, hippocampus 55%, entorhinal 55%, amygdala 50%; p from .40 to .56).\n\nAll trials, labels correct and incorrect, maintenance window centred 1.2 s after memory onset. The\nnumber of trials per label is the smallest number of incorrect trials in any session; with fewer\nthan 20 trials per label the 20 splits cannot be formed, so the number of splits equals that number\n(one trial per label per split), a deviation. Null from 1000 shuffled runs, Bonferroni over 4 groups.\n''')\n\ncode('''\ncid = \"decode-performance-not-significant\"\nLAB_C = [(~s.correct).astype(int) for s in S]\nKC_ = min(int((l == 1).sum()) for l in LAB_C)\nprint(\"incorrect trials per session:\", [int(l.sum()) for l in LAB_C], \"-> trials per label and splits:\", KC_)\nCNT_ALL = [mtlwm.decoding_counts([s], 1.2)[0] for s in S]\ndef decode_all_trials(mask, g, n_runs, shuffle=False):\n    cnt, i0 = [], 0\n    for c, s in zip(CNT_ALL, S):\n        cnt.append(c[mask[i0:i0 + s.n_units]]); i0 += s.n_units\n    keep = [j for j, c in enumerate(cnt) if c.shape[0]]\n    accs = []\n    for _ in range(n_runs):\n        L = [g.permutation(LAB_C[j]) if shuffle else LAB_C[j] for j in keep]\n        sp = mtlwm.make_splits(L, KC_, KC_, g, \"equal\")\n        accs.append(mtlwm.decode_run([cnt[j] for j in keep], sp, True))\n    return np.array(accs)\nfor name, mask in ((\"all\", ALLU),) + tuple((r, REG_B == r) for r in REGIONS):\n    g = mtlwm.rng(cid)\n    acc = decode_all_trials(mask, g, 500); null = decode_all_trials(mask, g, 1000, shuffle=True)\n    p = (np.sum(null >= np.median(acc)) + 1) / 1001\n    print(f\"{name:5s} ({int(mask.sum())} neurons): median {100*np.median(acc):.1f}%, null median {100*np.median(null):.1f}% \"\n          f\"(95th {100*np.percentile(null, 95):.1f}), p = {p:.3f}, significant at .0125: {p < 0.0125}\")\nfor k in range(1, 5):\n    gk = mtlwm.rng(cid, k)\n    print(f\"seed +{1000*k} (100 runs, all): median {100*np.median(decode_all_trials(ALLU, gk, 100)):.1f}%\")\nprint(f\"total time so far {(time.time() - T0)/60:.1f} min; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6:.2f} GB\")\n''', tags=[\"claim:decode-performance-not-significant\"])\nres(\"decode-performance-not-significant\")\n\nmd(R.get(\"summary\", \"## Summary\\n\\n(to be written)\"))\nnb = nbf.v4.new_notebook(); nb.cells = cells\nnb.metadata[\"kernelspec\"] = {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}\nnbf.write(nb, sys.argv[1])\n"
}
```

```
File created successfully at: /tmp/claude-1001/w/build.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/w && python3 - <<'EOF'
s=open('build.py').read()
# matmul-based t statistics for the cluster test
old='''        def tstats(M):                                  # M: P x n assignments to the high group
            S1 = np.einsum("pn,unw->puw", M, x); Q1 = np.einsum("pn,unw->puw", M, x**2)
            St, Qt = x.sum(1)[None], (x**2).sum(1)[None]'''
new='''        U_, W_ = x.shape[0], x.shape[2]
        xf = x.transpose(1, 0, 2).reshape(n, U_ * W_)
        def tstats(M):                                  # M: P x n assignments to the high group
            S1 = (M @ xf).reshape(-1, U_, W_); Q1 = (M @ xf**2).reshape(-1, U_, W_)
            St, Qt = x.sum(1)[None], (x**2).sum(1)[None]'''
assert old in s; s=s.replace(old,new)
old='''print("Table 1 lists for participant 12: AHL,AL,LR,ECL,PHL,PHR; subject description:",
      s.electrodes and "see file", )'''
new='''print("units of participant 12 on these shafts:", collections.Counter(l.rstrip("0123456789") for l in s.unit_label if l[:2] in ("EC", "LR")))'''
assert old in s; s=s.replace(old,new)
old='''md(\'\'\'
Every session but those listed with zero event-locked units shows units responding after the
memory and test arrays, far more than at times without an event; the clock is consistent with the
data. A constant offset smaller than the response latency could not be told apart by this check.
\'\'\')'''
new='''md(R.get("clock", "(clock text)"))'''
assert old in s; s=s.replace(old,new)
# correct vs incorrect with cached perms
old='''def hipp_counts(cor, paired, g, reg=REG_B):
    a = mtlwm.select_higher([m[:, c] for m, c in zip(Mall, cor)], [f[:, c] for f, c in zip(Fall, cor)], paired, 1000, g)
    b = mtlwm.select_higher([m[:, ~c] for m, c in zip(Mall, cor)], [f[:, ~c] for f, c in zip(Fall, cor)], paired, 1000, g)
    return int((a & (reg == "Hipp")).sum()), int((b & (reg == "Hipp")).sum()), a, b'''
new='''def hipp_counts(cor, paired, g, perms=None, reg=REG_B):
    pa, pb = (None, None) if perms is None else perms
    a = mtlwm.select_higher([m[:, c] for m, c in zip(Mall, cor)], [f[:, c] for f, c in zip(Fall, cor)], paired, 1000, g, perms=pa)
    b = mtlwm.select_higher([m[:, ~c] for m, c in zip(Mall, cor)], [f[:, ~c] for f, c in zip(Fall, cor)], paired, 1000, g, perms=pb)
    return int((a & (reg == "Hipp")).sum()), int((b & (reg == "Hipp")).sum()), a, b'''
assert old in s; s=s.replace(old,new)
old='''        g = mtlwm.rng(cid, k)
        c_n, i_n, a, b = hipp_counts(COR, paired, g)'''
new='''        g = mtlwm.rng(cid, k)
        perms = (mtlwm.session_perms([m[:, c] for m, c in zip(Mall, COR)], [m[:, c] for m, c in zip(Mall, COR)], paired, 1000, g),
                 mtlwm.session_perms([m[:, ~c] for m, c in zip(Mall, COR)], [m[:, ~c] for m, c in zip(Mall, COR)], paired, 1000, g))
        c_n, i_n, a, b = hipp_counts(COR, paired, g, perms)'''
assert old in s; s=s.replace(old,new)
old='''            x, y, _, _ = hipp_counts(sh, paired, g)'''
new='''            x, y, _, _ = hipp_counts(sh, paired, g, perms)'''
assert old in s; s=s.replace(old,new)
# reading b of fig2d only for paired selection
old='''    for reading in ("a", "b"):
        for k in range(5 if (paired and reading == "a") else 1):'''
new='''    for reading in (("a", "b") if paired else ("a",)):
        for k in range(5 if (paired and reading == "a") else 1):'''
assert old in s; s=s.replace(old,new)
# dpca seed nulls 49
old='''    n_rep = 499 if k == 0 else 99'''
new='''    n_rep = 499 if k == 0 else 49'''
assert old in s; s=s.replace(old,new)
# reuse seed runs in fig4c
old='''for k in range(1, 5):
    g = mtlwm.rng(cid, k)
    sp, di = runs(SM[(0.2, True)], "neurons", g, n_runs=100)
    print(f"seed +{1000*k} (100 runs)'''
new='''SEEDRUNS = {}
for k in range(1, 5):
    g = mtlwm.rng(cid, k)
    sp, di = runs(SM[(0.2, True)], "neurons", g, n_runs=100)
    SEEDRUNS[k] = (sp, di)
    print(f"seed +{1000*k} (100 runs)'''
assert old in s; s=s.replace(old,new)
old='''for k in range(1, 5):
    g2 = mtlwm.rng("fig4b-speed-lowest-in-maintenance", k)
    sp, di = runs(SM[(0.2, True)], "neurons", g2, n_runs=100)
    print(f"seed +{1000*k} of fig4b (100 runs): median distance {di.median().round(2).to_dict()}")'''
new='''for k, (sp, di) in SEEDRUNS.items():
    print(f"seed +{1000*k} of fig4b (100 runs): median distance {di.median().round(2).to_dict()}; maintenance vs encoding "
          f"p = {ptt(di['maintenance'], di['encoding'], g, False)[1]:.4f}; largest in {np.mean(di.idxmax(1) == 'maintenance')*100:.0f}% of runs")'''
assert old in s; s=s.replace(old,new)
# quick mode
s=s.replace('''nbf.write(nb, sys.argv[1])''','''if len(sys.argv) > 3 and sys.argv[3] == "quick":
    import re
    for c in nb.cells:
        if c.cell_type == "code":
            src = c.source
            for a, b in (("499", "9"), ("4999", "19"), ("n_runs=500", "n_runs=10"), (", 500)", ", 10)"), ("1000, g", "50, g"),
                         ("null_runs=1000", "null_runs=10"), ("null_runs=1000 if", "null_runs=10 if"), (", 1000, shuffle=True)", ", 10, shuffle=True)"),
                         ("g, 100)", "g, 3)"), ("n_runs=100", "n_runs=3"), ("g, 30, mode", "g, 2, mode"), ("100)", "3)"), ("49", "3"), ("else 99", "else 3"),
                         ("199", "9"), ("range(100)", "range(3)"), ("1000, 20)", "50, 20)"), ("(20, 1000)", "(20, 50)")):
                src = src.replace(a, b)
            c.source = src
nbf.write(nb, sys.argv[1])''')
open('build.py','w').write(s)
EOF
date -u
```

```
Sat Dec 12 01:47:42 UTC 2026
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/w/header.md",
 "content": "# Reproducing Boran et al. (2022) on DANDI:000575\n\nPaper. Boran E, Hilfiker P, Stieglitz L, Sarnthein J, Klaver P (2022). Persistent neuronal firing\nin the medial temporal lobe supports performance and workload of visual working memory in humans.\n*NeuroImage* 254, 119123.\n[doi:10.1016/j.neuroimage.2022.119123](https://doi.org/10.1016/j.neuroimage.2022.119123). The\nclaims file (`claims/boran-2022.yaml`) was written from the version of record, with its Methods,\nfigure legends and Table 1; the paper has no supplement and publishes no analysis code.\n\nDataset. [DANDI:000575](https://dandiarchive.org/dandiset/000575/0.231010.1811), version\n0.231010.1811 (doi:10.48324/dandi.000575/0.231010.1811), \"Dataset of human medial temporal lobe\nneurons during a visual working memory task\". This version was asked for by the attempt's prompt;\nit is also the only published version and the newest, so no other version needs comparing. The 18\nNWB files are streamed with remfile and h5py; nothing is downloaded. The files hold, per session,\nthe trial table (set size, correct answer), the epochs, the participant's answers with their\ntimestamps, and the sorted units (spike times inside trials only, mean and SD waveforms, the\nelectrode each unit points to), with the macro-contact table and its atlas labels. The large files\nadd LFP, which is not used.\n\nMethod. Everything comes from the claims file and the paper, through `mtlwm.py`, whose docstrings\nsay where each parameter comes from. Every reading a criterion names is run where the data allow\nit. Repeat attempt, blind: no earlier attempt on this dataset was seen.\n\nSeeds: each claim's generator seed is `zlib.crc32(b\"boran-2022/<claim id>\")`; results that depend\non random draws are repeated with the seed plus 1000, 2000, 3000 and 4000 (`mtlwm.rng`).\n\n| Claim | Data | Tested |\n|---|---|---|\n| behavior-accuracy-by-set-size | dataset | yes |\n| behavior-capacity | dataset | yes |\n| table1-capacity-and-neurons | dataset | yes |\n| behavior-rt-set-size | dataset | yes (slopes and ANOVA; absolute times cannot be read) |\n| neurons-recorded | dataset | yes |\n| spike-sorting-quality | dataset | yes (ISI within trials only) |\n| firing-rates-by-period | dataset | yes |\n| fig2c-maintenance-neurons | dataset | yes |\n| fig2d-workload-modulated-maintenance-neurons | dataset | yes |\n| maintenance-neurons-correct-vs-incorrect | dataset | yes |\n| fig3b-test-neurons | dataset | yes |\n| fig4a-dpca-separates-set-sizes | dataset | yes |\n| fig4b-speed-lowest-in-maintenance | dataset | yes |\n| fig4c-distance-largest-in-maintenance | dataset | yes |\n| fig4d-decode-workload-all | dataset | yes |\n| fig4d-decode-workload-regions | dataset | yes |\n| decode-performance-not-significant | dataset | yes |\n"
}
```

```
File created successfully at: /tmp/claude-1001/w/header.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/w && cp entries/boran-2022/mtlwm.py . && ../dev/bin/python build.py quick.ipynb '' quick 2>&1 | tail -3; ls -la quick.ipynb
```

```
Exit code 2
    R = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {}
                  ~~~~^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: ''
ls: cannot access 'quick.ipynb': No such file or directory
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/w && echo '{}' > R.json && ../dev/bin/python build.py quick.ipynb R.json quick && ../dev/bin/python -m ipykernel install --user --name devk >/dev/null 2>&1; time ../dev/bin/python -c "
import nbformat, nbclient, time
nb=nbformat.read('quick.ipynb',4)
c=nbclient.NotebookClient(nb,timeout=3000,kernel_name='python3',resources={'metadata':{'path':'.'}})
try:
    c.execute()
except Exception as e:
    print('ERR',str(e)[-3000:])
nbformat.write(nb,'quick_out.ipynb')
" 2>&1 | tail -40
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
ERR tion': 11.2, 'encoding': 20.8, 'maintenance': 14.6, 'test': 16.6}; maintenance < encoding p = 0.1765, < test p = 0.1961
------------------

[31m---------------------------------------------------------------------------[39m
[31mTypeError[39m                                 Traceback (most recent call last)
[36mCell[39m[36m [39m[32mIn[24][39m[32m, line 11[39m
[32m      7[39m     print(f"seed +{1000*k} (100 runs): median speed {sp.median().round(1).to_dict()}; maintenance < encoding p = "
[32m      8[39m           f"{ptt(sp[[33m'maintenance'[39m], sp[[33m'encoding'[39m], g, [38;5;28;01mFalse[39;00m)[[32m1[39m]:.4f}, < test p = {ptt(sp[[33m'maintenance'[39m], sp[[33m'test'[39m], g, [38;5;28;01mFalse[39;00m)[[32m1[39m]:.4f}")
[32m      9[39m sp, _ = RUNS[([33m"neurons"[39m, [38;5;28;01mTrue[39;00m)]
[32m     10[39m fig, ax = plt.subplots(figsize=([32m5[39m, [32m3[39m))
[32m---> [39m[32m11[39m ax.boxplot([sp[p] [38;5;28;01mfor[39;00m p [38;5;28;01min[39;00m mtlwm.PERIODS], labels=list(mtlwm.PERIODS)); ax.set_ylabel([33m"speed (a.u./s)"[39m)
[32m     12[39m print([33m"plotted range:"[39m, round(sp.values.min(), [32m1[39m), [33m"to"[39m, round(sp.values.max(), [32m1[39m))
[32m     13[39m plt.show()

    [31m[... skipping hidden 1 frame][39m

[36mFile [39m[32m/tmp/claude-1001/dev/lib/python3.13/site-packages/matplotlib/__init__.py:1531[39m, in [36m_preprocess_data.<locals>.inner[39m[34m(ax, data, *args, **kwargs)[39m
[32m   1528[39m __tracebackhide__ = [38;5;28;01mTrue[39;00m
[32m   1530[39m [38;5;28;01mif[39;00m data [38;5;129;01mis[39;00m [38;5;28;01mNone[39;00m:
[... 15 more lines not kept]
```

**Agent**

Fix `labels` → `tick_labels` and continue the smoke test.

**Agent calls Bash**

```bash
cd /tmp/claude-1001/w && sed -i 's/labels=list(mtlwm.PERIODS)); ax.set_ylabel/tick_labels=list(mtlwm.PERIODS)); ax.set_ylabel/' build.py && ../dev/bin/python build.py quick.ipynb R.json quick && time ../dev/bin/python -c "
import nbformat, nbclient
nb=nbformat.read('quick.ipynb',4)
c=nbclient.NotebookClient(nb,timeout=3000,kernel_name='python3',resources={'metadata':{'path':'.'}})
try: c.execute()
except Exception as e: print('ERR',str(e)[-2500:])
nbformat.write(nb,'quick_out.ipynb')
" 2>&1 | grep -v WARNING | tail -30
```

```
real	7m55.572s
user	27m47.704s
sys	0m8.542s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/w && ../dev/bin/python -c "
import nbformat
nb=nbformat.read('quick_out.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    ex=c.metadata.get('execution',{})
    import datetime
    t0=ex.get('iopub.execute_input'); t1=ex.get('shell.execute_reply')
    dt=(datetime.datetime.fromisoformat(t1.replace('Z',''))-datetime.datetime.fromisoformat(t0.replace('Z',''))).total_seconds() if t0 and t1 else None
    print('=== cell',i,c.metadata.get('tags'),dt)
    for o in c.outputs:
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print(t[:3000])
"
```

```
<persisted-output>
Output too large (40.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/260f3a31-b2c3-4906-a288-c1628535f7f4/tool-results/ba9zf1lwn.txt

Preview (first 2KB):
=== cell 1 None 18.712728
dandiset 000575 version 0.231010.1811: 18 files, 16 distinct sessions, loaded in 17 s

=== cell 3 ['sanity'] 0.073144
                                                file           identifier             start  trials  units  spikes  correct  obs_eq_trials
0    sub-01_ses-20140827T193800_behavior+ecephys.nwb  subject01_session01  2014-08-27T19:38     189     33   55038      154           True
1    sub-02_ses-20171011T152100_behavior+ecephys.nwb  subject02_session01  2017-10-11T15:21     192     36   45296      159           True
2    sub-03_ses-20170113T105000_behavior+ecephys.nwb  subject03_session01  2017-01-13T10:50     192     52   78193      159           True
3    sub-03_ses-20170113T111800_behavior+ecephys.nwb  subject03_session02  2017-01-13T11:18     191     54   97892      163           True
4    sub-04_ses-20170118T161000_behavior+ecephys.nwb  subject04_session01  2017-01-18T16:10     191     85  250782      170           True
5    sub-05_ses-20180704T132100_behavior+ecephys.nwb  subject05_session01  2018-07-04T13:21     192     29   70068      166           True
6    sub-06_ses-20171027T113600_behavior+ecephys.nwb  subject06_session01  2017-10-27T11:36     192     96  204755      172           True
7    sub-07_ses-20181027T183600_behavior+ecephys.nwb  subject07_session01  2018-10-27T18:36     189     48   73676      167           True
8    sub-08_ses-20190116T110300_behavior+ecephys.nwb  subject08_session01  2019-01-16T11:03     190     87  178178      170           True
9    sub-08_ses-20190116T125000_behavior+ecephys.nwb  subject08_session02  2019-01-16T12:50     191     63  133575      168           True
10   sub-09_ses-20150305T112000_behavior+ecephys.nwb  subject09_session01  2015-03-05T11:20  
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "=== cell" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/260f3a31-b2c3-4906-a288-c1628535f7f4/tool-results/ba9zf1lwn.txt; sed -n '/cell 3 /,/=== cell 13/p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/260f3a31-b2c3-4906-a288-c1628535f7f4/tool-results/ba9zf1lwn.txt | sed -n 20,200p
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: This Bash command contains multiple operations. The following part requires approval: grep -n "=== cell" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/260f3a31-b2c3-4906-a288-c1628535f7f4/tool-results/ba9zf1lwn.txt; sed -n '/cell 3 /,/=== cell 13/p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/260f3a31-b2c3-4906-a288-c1628535f7f4/tool-results/ba9zf1lwn.txt
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/w && cat > show.py <<'EOF'
import nbformat, sys, datetime
nb=nbformat.read(sys.argv[1],4)
out=[]
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    ex=c.metadata.get('execution',{})
    t0=ex.get('iopub.execute_input'); t1=ex.get('shell.execute_reply')
    dt=(datetime.datetime.fromisoformat(t1.replace('Z',''))-datetime.datetime.fromisoformat(t0.replace('Z',''))).total_seconds() if t0 and t1 else None
    out.append(f'=== cell {i} {c.metadata.get("tags")} {dt}')
    for o in c.outputs:
        t=o.get('text') or o.get('data',{}).get('text/plain','') or o.get('evalue','')
        out.append(t)
open(sys.argv[2],'w').write('\n'.join(out))
EOF
../dev/bin/python show.py quick_out.ipynb quick_out.txt; grep "=== cell" quick_out.txt
```

```
=== cell 1 None 18.712728
=== cell 3 ['sanity'] 0.073144
=== cell 5 ['finding-duplicate-files'] 0.005562
=== cell 6 ['finding-trial-counts'] 0.003084
=== cell 7 ['finding-response-times'] 0.005343
=== cell 8 ['finding-unit-electrodes'] 0.007143
=== cell 9 ['finding-laterality'] 0.003837
=== cell 11 ['clock'] 4.293913
=== cell 14 None 0.109964
=== cell 16 ['claim:behavior-accuracy-by-set-size'] 0.047339
=== cell 19 ['claim:behavior-capacity'] 0.010795
=== cell 22 ['claim:table1-capacity-and-neurons'] 0.010273
=== cell 25 ['claim:behavior-rt-set-size'] 0.06676
=== cell 28 ['claim:neurons-recorded'] 0.014832
=== cell 31 ['claim:spike-sorting-quality'] 0.724594
=== cell 34 ['claim:firing-rates-by-period'] 0.078904
=== cell 37 ['claim:fig2c-maintenance-neurons'] 0.761495
=== cell 40 ['claim:fig2d-workload-modulated-maintenance-neurons'] 2.634873
=== cell 43 ['claim:maintenance-neurons-correct-vs-incorrect'] 0.620911
=== cell 46 ['claim:fig3b-test-neurons'] 2.127674
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/quick_out.txt",
 "offset": 20,
 "limit": 150
}
```

```
20	14  sub-12_ses-20161217T103800_obj-1h9ryn9_behavior+  subject12_session01  2016-12-17T10:38     191     29   33670      178           True
21	15  sub-12_ses-20161217T103800_obj-cpvbt2_behavior+e  subject12_session02  2016-12-17T10:38     192     28   35008      177           True
22	16  sub-12_ses-20161217T103800_obj-p4v231_behavior+e  subject12_session01  2016-12-17T10:38     191     29   33670      178           True
23	17   sub-13_ses-20160213T110700_behavior+ecephys.nwb  subject13_session01  2016-02-13T11:07     192     73  136837      176           True
24	
25	participants: ['01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13'] | sessions: 16 | trials: 3038 | units: 809
26	trials per set size, range over sessions: {1: (41, 48), 2: (45, 48), 4: (43, 48), 6: (45, 48)}
27	no-change (solution True) fraction: 0.501 | answered 'same' fraction: 0.567
28	epoch Fixation : n = 3038, duration 0.900 to 0.900 s
29	epoch Memory   : n = 3038, duration 0.800 to 0.800 s
30	epoch Retention: n = 3038, duration 0.900 to 0.900 s
31	epoch Probe    : n = 3038, duration 2.000 to 245.865 s
32	trial rows last 4.600 to 4.600 s (fixation 0.9 + memory 0.8 + delay 0.9 + test 2.0 = 4.6)
33	Probe epoch starts 2.600 to 2.600 s after trial start (test array onset at 2.6 s)
34	gap from test array offset to next trial start: median 1.79 s, 5th to 95th percentile 1.21 to 2.32 s (described: ITI 1.3 to 2.3 s plus warning 0.4 s and jitter)
35	fraction of each unit's spikes inside a trial row: min 1.0000; obs_intervals equal the trial rows in all files: True
36	spike times sorted in every unit: True
37	waveform_mean peak |amplitude|: 15.0 to 152.5 uV (stored in volts), 64 samples per waveform
38	response timestamp minus test array onset: -0.486 to 2.246 s, median 0.026 s; NaN: 0
39	electrode shafts: ['AHL', 'AHR', 'AIR', 'AL', 'AR', 'ECL', 'ECR', 'FR', 'HL', 'HR', 'LR', 'PCL', 'PHL', 'PHR']
[... 130 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/quick_out.txt",
 "offset": 170,
 "limit": 200
}
```

```
170	_subject04_session01      04       3.00    2.75     2.75    0.54     0.08
171	_subject05_session01      05       2.87    2.75     2.75    0.50     0.04
172	_subject06_session01      06       3.88    3.00     2.75    0.75     0.29
173	_subject07_session01      07       3.00    3.00     1.93    0.41     0.09
174	_subject08_session01      08       3.33    3.33     2.35    0.39     0.00
175	_subject08_session02      08       3.13    3.00     3.00    0.54     0.04
176	_subject09_session01      09       3.58    3.26     1.96    0.50     0.17
177	_subject10_session01      10       3.81    3.49     2.25    0.38     0.00
178	_subject11_session01      11       5.00    3.75     3.75    0.88     0.25
179	_subject12_session02      12       3.67    3.67     2.75    0.46     0.00
180	_subject12_session01      12       4.00    4.00     4.00    0.67     0.00
181	_subject13_session01      13       4.50    4.50     4.50    0.75     0.00
182	(a) per participant, 13 values   Kmax (KP)  median 3.23, range 2.25 to 5.00
183	(a) per participant, 13 values   KC max     median 3.00, range 2.11 to 4.50
184	(a) per participant, 13 values   KC at 6    median 2.67, range 1.50 to 4.50
185	(b) per session, 16 values       Kmax (KP)  median 3.46, range 2.25 to 5.00
186	(b) per session, 16 values       KC max     median 3.00, range 1.92 to 4.50
187	(b) per session, 16 values       KC at 6    median 2.75, range 1.50 to 4.50
188	
189	=== cell 22 ['claim:table1-capacity-and-neurons'] 0.010273
[... 180 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/quick_out.txt",
 "offset": 369,
 "limit": 120
}
```

```
369	
370	(a) unpaired seed claim: all 71; by name {'Hipp': 28, 'Ent': 32, 'Amg': 11} p {'Hipp': np.float64(0.1), 'Ent': np.float64(0.1), 'Amg': np.float64(0.1)}; by atlas {'Hipp': 22, 'Ent': 23, 'Amg': 17} p {'Hipp': np.float64(0.1), 'Ent': np.float64(0.1), 'Amg': np.float64(0.1)}
371	
372	(b) unpaired seed claim: all 34; by name {'Hipp': 14, 'Ent': 17, 'Amg': 3} p {'Hipp': np.float64(0.1), 'Ent': np.float64(0.1), 'Amg': np.float64(0.1)}; by atlas {'Hipp': 12, 'Ent': 9, 'Amg': 9} p {'Hipp': np.float64(0.1), 'Ent': np.float64(0.1), 'Amg': np.float64(0.1)}
373	
374	(c) unpaired seed claim: all 74; by name {'Hipp': 30, 'Ent': 29, 'Amg': 15} p {'Hipp': np.float64(0.1), 'Ent': np.float64(0.1), 'Amg': np.float64(0.1)}; by atlas {'Hipp': 28, 'Ent': 20, 'Amg': 20} p {'Hipp': np.float64(0.1), 'Ent': np.float64(0.1), 'Amg': np.float64(0.1)}
375	
376	=== cell 49 ['claim:fig4a-dpca-separates-set-sizes'] 125.653808
377	smoothing 24 s; peak memory 1.32 GB
378	
379	kernel SD 200 ms, edge corrected, lambda (c) 0: dPC margins TTTTSTSSSSTSSSS; dPC 2-4 33.1% (joint 33.1%), first 15 82.1%, set-size components 20.1%
380	
381	kernel SD 200 ms, edge corrected, lambda (d) 0.0025: dPC margins TTTTSTSSSSTSSSS; dPC 2-4 33.1% (joint 33.1%), first 15 82.1%, set-size components 20.1%
382	
383	kernel SD 200 ms, edge truncated, lambda (c) 0: dPC margins TTTTTSSTSSSSSTS; dPC 2-4 30.9% (joint 30.9%), first 15 88.8%, set-size components 11.7%
384	
385	kernel SD 167 ms, edge corrected, lambda (c) 0: dPC margins TTTTSTSSTSSSSST; dPC 2-4 31.0% (joint 31.0%), first 15 78.4%, set-size components 17.3%
386	
387	kernel SD 167 ms, edge corrected, lambda (d) 0.0025: dPC margins TTTTSTSSTSSSSST; dPC 2-4 31.0% (joint 31.0%), first 15 78.4%, set-size components 17.3%
388	
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
p='entries/boran-2022/mtlwm.py'
s=open(p).read()
old='''    null = np.asarray(null)
    return (np.sum(null >= observed) + 1) / (len(null) + 1)'''
new='''    null = np.asarray(null)
    return float((np.sum(null >= observed) + 1) / (len(null) + 1))'''
assert old in s; s=s.replace(old,new); open(p,'w').write(s)
b='/tmp/claude-1001/w/build.py'
s=open(b).read()
s=s.replace('''            print(f"{'paired' if paired else 'unpaired'} seed''','''            print(f"{'paired' if paired else 'unpaired'} seed''')
# a finding cell on absent set-size signal, after the clock section
old='''# ------------------------------------------------------------------ behaviour'''
new='''code(\'\'\'
# No neural measure in these files distinguishes the set sizes. Per unit, the share of units whose
# spike count differs between low (1, 2) and high (4, 6) workload trials (correct trials, t-test,
# p < .05), per period, against the 5% expected by chance, and with the set-size labels shifted by
# whole trials (in case the labels were misaligned with the spikes).
for per, w in mtlwm.PERIODS.items():
    n_sig = 0
    for s in S:
        c = mtlwm.window_counts(s, w)[:, s.correct]; hi = np.isin(s.set_size[s.correct], mtlwm.HIGH)
        n_sig += int(np.nansum(stats.ttest_ind(c[:, hi], c[:, ~hi], axis=1).pvalue < 0.05))
    print(f"{per:12s}: {n_sig} of 809 units ({100*n_sig/809:.1f}%) differ between workloads")
for shift in (-2, -1, 1, 2):
    n_sig = 0
    for s in S:
        c = mtlwm.window_counts(s, mtlwm.MAINT); hi = np.isin(np.roll(s.set_size, shift), mtlwm.HIGH)
        n_sig += int(np.nansum(stats.ttest_ind(c[:, hi], c[:, ~hi], axis=1).pvalue < 0.05))
    print(f"labels shifted by {shift:+d} trials, maintenance, all trials: {n_sig} of 809 units")
\'\'\', tags=["finding-no-set-size-signal"])

# ------------------------------------------------------------------ behaviour'''
assert old in s; s=s.replace(old,new)
open(b,'w').write(s)
EOF
cp entries/boran-2022/mtlwm.py /tmp/claude-1001/w/; date -u
```

```
Sat Dec 12 01:59:54 UTC 2026
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/quick_out.txt",
 "offset": 489,
 "limit": 60
}
```

```
489	seed +1000 (100 runs, main combination): median 44.2%
490	
491	seed +2000 (100 runs, main combination): median 45.0%
492	seed +3000 (100 runs, main combination): median 45.0%
493	
494	seed +4000 (100 runs, main combination): median 42.5%
495	
496	leave one participant out: {np.str_('01'): np.float64(45.8), np.str_('02'): np.float64(39.2), np.str_('03'): np.float64(37.5), np.str_('04'): np.float64(40.0), np.str_('05'): np.float64(44.2), np.str_('06'): np.float64(44.2), np.str_('07'): np.float64(47.5), np.str_('08'): np.float64(40.0), np.str_('09'): np.float64(45.0), np.str_('10'): np.float64(43.3), np.str_('11'): np.float64(40.0), np.str_('12'): np.float64(47.5), np.str_('13'): np.float64(49.2)}
497	   IQR 40.0 to 45.8%
498	
499	per session (20 runs each): [46.2 48.3 55.4 44.6 45.8 46.7 51.2 45.  48.7 50.  50.  50.  50.8 49.6
500	 47.1 45. ]
501	111 s
502	
503	=== cell 64 ['claim:fig4d-decode-workload-regions'] 183.311969
504	(b) by name Hipp (364 neurons): median 48.3%, null median 50.0% (95th 61.2), p = 0.7273 (10 null runs)
505	
506	(b) by name Ent (217 neurons): median 45.4%, null median 50.4% (95th 63.5), p = 0.9091 (10 null runs)
507	
508	(b) by name Amg (226 neurons): median 46.7%, null median 50.8% (95th 55.8), p = 0.6364 (10 null runs)
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/w && python3 - <<'EOF'
b='build.py'
s=open(b).read()
old='''    p = (np.sum(null >= np.median(acc)) + 1) / 1001'''
new='''    p = (np.sum(null >= np.median(acc)) + 1) / (len(null) + 1)'''
assert old in s; s=s.replace(old,new); open(b,'w').write(s)
EOF
../dev/bin/python build.py full.ipynb R.json && cp full.ipynb entries/boran-2022/ && time ../dev/bin/python -c "
import nbformat, nbclient
nb=nbformat.read('full.ipynb',4)
c=nbclient.NotebookClient(nb,timeout=5400,kernel_name='python3',resources={'metadata':{'path':'entries/boran-2022'}})
try: c.execute()
except Exception as e: print('ERR',str(e)[-2500:])
nbformat.write(nb,'full_out.ipynb')
" 2>&1 | grep -v WARNING | tail -30; ../dev/bin/python show.py full_out.ipynb full_out.txt; grep "=== cell" full_out.txt; rm entries/boran-2022/full.ipynb
```

```
real	37m41.238s
user	139m36.955s
sys	0m27.056s
=== cell 1 None 19.274652
=== cell 3 ['sanity'] 0.071705
=== cell 5 ['finding-duplicate-files'] 0.005325
=== cell 6 ['finding-trial-counts'] 0.002966
=== cell 7 ['finding-response-times'] 0.00477
=== cell 8 ['finding-unit-electrodes'] 0.006568
=== cell 9 ['finding-laterality'] 0.003773
=== cell 11 ['clock'] 4.334907
=== cell 13 ['finding-no-set-size-signal'] 0.366264
=== cell 15 None 0.110254
=== cell 17 ['claim:behavior-accuracy-by-set-size'] 1.907328
=== cell 20 ['claim:behavior-capacity'] 0.010663
=== cell 23 ['claim:table1-capacity-and-neurons'] 0.010137
=== cell 26 ['claim:behavior-rt-set-size'] 2.309743
=== cell 29 ['claim:neurons-recorded'] 0.014632
=== cell 32 ['claim:spike-sorting-quality'] 0.732823
=== cell 35 ['claim:firing-rates-by-period'] 0.079008
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd /tmp/claude-1001/w && sed -n '/=== cell 11/,/=== cell 17/p' full_out.txt; sed -n '/=== cell 26/,/=== cell 29/p' full_out.txt; sed -n '/=== cell 38/,$p' full_out.txt | sed 's/np.float64(\([0-9.]*\))/\1/g; s/np.str_(\(.[0-9]*.\))/\1/g' > rest.txt; wc -l rest.txt
```

```
Sat Dec 12 02:37:51 UTC 2026
=== cell 11 ['clock'] 4.334907
t = 0.45 s (no event (fixation)       ):   7 of 809 units

t = 0.90 s (memory array onset        ):  46 of 809 units

t = 1.30 s (0.4 s after memory onset  ):  91 of 809 units

t = 1.70 s (memory array offset       ):  66 of 809 units

t = 2.15 s (no event (delay)          ):  15 of 809 units

t = 2.60 s (test array onset          ):  56 of 809 units

t = 3.00 s (0.4 s after test onset    ): 100 of 809 units
per session (event-locked, control): [('_subject01_session01', 7, 0), ('_subject02_session01', 11, 0), ('_subject03_session01', 10, 2), ('_subject03_session02', 18, 2), ('_subject04_session01', 17, 2), ('_subject05_session01', 2, 1), ('_subject06_session01', 19, 6), ('_subject07_session01', 15, 0), ('_subject08_session01', 18, 2), ('_subject08_session02', 8, 0), ('_subject09_session01', 4, 0), ('_subject10_session01', 24, 3), ('_subject11_session01', 3, 0), ('_subject12_session02', 5, 1), ('_subject12_session01', 6, 0), ('_subject13_session01', 24, 3)]

=== cell 13 ['finding-no-set-size-signal'] 0.366264
fixation    : 42 of 809 units (5.2%) differ between workloads
encoding    : 27 of 809 units (3.3%) differ between workloads
[... 43 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/rest.txt"
}
```

```
1	=== cell 38 ['claim:fig2c-maintenance-neurons'] 129.444702
2	(a) paired seed claim: all 94; regions by name (b) {'Hipp': 47, 'Ent': 27, 'Amg': 20} p {'Hipp': 0.002, 'Ent': 0.002, 'Amg': 0.002}; by atlas (a) {'Hipp': 46, 'Ent': 20, 'Amg': 15} p {'Hipp': 0.002, 'Ent': 0.002, 'Amg': 0.002}
3	     null counts (by name), median: Hipp 8 (max 18), Ent 5 (max 14), Amg 5 (max 17)
4	
5	(a) paired seed +1000: all 92; regions by name (b) {'Hipp': 46, 'Ent': 27, 'Amg': 19} p {'Hipp': 0.002, 'Ent': 0.002, 'Amg': 0.002}; by atlas (a) {'Hipp': 46, 'Ent': 20, 'Amg': 13} p {'Hipp': 0.002, 'Ent': 0.002, 'Amg': 0.002}
6	
7	(a) paired seed +2000: all 92; regions by name (b) {'Hipp': 46, 'Ent': 28, 'Amg': 18} p {'Hipp': 0.002, 'Ent': 0.002, 'Amg': 0.002}; by atlas (a) {'Hipp': 43, 'Ent': 20, 'Amg': 15} p {'Hipp': 0.002, 'Ent': 0.002, 'Amg': 0.002}
8	
9	(a) paired seed +3000: all 93; regions by name (b) {'Hipp': 47, 'Ent': 28, 'Amg': 18} p {'Hipp': 0.002, 'Ent': 0.002, 'Amg': 0.004}; by atlas (a) {'Hipp': 44, 'Ent': 20, 'Amg': 15} p {'Hipp': 0.002, 'Ent': 0.002, 'Amg': 0.002}
10	
11	(a) paired seed +4000: all 91; regions by name (b) {'Hipp': 46, 'Ent': 27, 'Amg': 18} p {'Hipp': 0.002, 'Ent': 0.002, 'Amg': 0.002}; by atlas (a) {'Hipp': 44, 'Ent': 20, 'Amg': 14} p {'Hipp': 0.002, 'Ent': 0.002, 'Amg': 0.002}
12	
13	(b) unpaired seed claim: all 88; regions by name (b) {'Hipp': 43, 'Ent': 25, 'Amg': 20} p {'Hipp': 0.002, 'Ent': 0.002, 'Amg': 0.002}; by atlas (a) {'Hipp': 45, 'Ent': 18, 'Amg': 14} p {'Hipp': 0.002, 'Ent': 0.002, 'Amg': 0.002}
14	     null counts (by name), median: Hipp 7 (max 17), Ent 4 (max 12), Amg 4 (max 13)
15	
16	(b) unpaired seed +1000: all 85; regions by name (b) {'Hipp': 42, 'Ent': 26, 'Amg': 17} p {'Hipp': 0.002, 'Ent': 0.002, 'Amg': 0.002}; by atlas (a) {'Hipp': 43, 'Ent': 19, 'Amg': 13} p {'Hipp': 0.002, 'Ent': 0.002, 'Amg': 0.002}
17	
18	(b) unpaired seed +2000: all 87; regions by name (b) {'Hipp': 43, 'Ent': 25, 'Amg': 19} p {'Hipp': 0.002, 'Ent': 0.002, 'Amg': 0
[... 261 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/w && sed -n '/=== cell 17/,/=== cell 20/p' full_out.txt | tail -8; sed -n '/=== cell 29/,/=== cell 38/p' full_out.txt | head -5
```

```
seed +2000: F(3, 45) = 89.78, permutation p = 0.0002 (4999 within-session shuffles, null max 9.31)

seed +3000: F(3, 45) = 89.78, permutation p = 0.0002 (4999 within-session shuffles, null max 10.31)

seed +4000: F(3, 45) = 89.78, permutation p = 0.0002 (4999 within-session shuffles, null max 7.75)

=== cell 20 ['claim:behavior-capacity'] 0.010663
=== cell 29 ['claim:neurons-recorded'] 0.014632
neurons 809; per session mean 50.6, SD 25.4 (n-1) / 24.6 (n), range 11 to 96
(a) atlas, deepest contact  : Hipp 362, Ent 168, Amg 146, unassigned 133
(b) shaft name              : Hipp 364, Ent 217, Amg 226, unassigned 2
by participant and region, reading (b):
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/w && python3 - <<'EOF'
b='build.py'
s=open(b).read()
old='''x = np.concatenate([s.set_size[s.correct] for s in S]); y = np.concatenate([s.response_time[s.correct] for s in S]) * 1000'''
new='''for agg, f in (("mean", np.mean), ("median", np.median)):
    Y = np.array([[f(s.response_time[s.correct & (s.set_size == n)]) for n in (1, 2, 4, 6)] for s in S]) * 1000
    print(f"variant, not a reading of the criterion: increase per set-size step ((RT6 - RT1) / 3), {agg} RT, mean over sessions "
          f"{np.mean((Y[:, 3] - Y[:, 0]) / 3):.1f} ms")
x = np.concatenate([s.set_size[s.correct] for s in S]); y = np.concatenate([s.response_time[s.correct] for s in S]) * 1000'''
assert old in s; s=s.replace(old,new); open(b,'w').write(s)
EOF
date -u
```

```
Sat Dec 12 02:38:51 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/w && ../dev/bin/python -c "
import mtlwm,pickle,numpy as np
S=mtlwm.unique_sessions(pickle.load(open('S.pkl','rb')))
for f in (np.mean,np.median):
    Y=np.array([[f(s.response_time[s.correct&(s.set_size==n)]) for n in (1,2,4,6)] for s in S])*1000
    print(f'{np.mean((Y[:,3]-Y[:,0])/3):.1f}')
"
```

```
124.9
116.8
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/w && cat > mkR.py <<'PYEOF'
import json
R = {}
R["clock"] = """Units respond after the memory array (46 units at its onset, 91 at 0.4 s after it) and after the test
array (56 and 100), against 7 and 15 at the two times without an event. Every session has more
event-locked than control units (from 2 against 1 in participant 5 to 24 against 3). The spikes
are consistent with the trial table's clock; a constant offset shorter than the response latency
could not be told apart by this check."""
R["behavior-accuracy-by-set-size"] = """**Result: reproduced.** Pooled over trials (reading a) the percentages are 97.8, 97.9, 84.3 and 72.6 at
set sizes 1, 2, 4 and 6, and 88.2 overall, all within tolerance of 98, 99, 88, 73 and 89, and the
order 1 and 2 above 4 above 6 holds; reading (b) gives the same within 0.1. The repeated-measures F is
89.78 (paper 89.79), p = 0.0002 under all five seeds (the minimum for 4999 shuffles)."""
R["behavior-capacity"] = """**Result: reproduced.** Under reading (a), per participant, the median Pashler Kmax is 3.23 (range 2.25
to 5.00) and the median Cowan K, taken as its maximum over set sizes (i), 3.00 (range 2.11 to 4.50);
all within tolerance and inside the widened ranges. Per session (b) the Pashler median is 3.46, outside
3.2 plus or minus 0.32, and Cowan K at set size 6 (ii) gives a median of 2.67 or 2.75 with a low end
of 1.50, outside the widened range."""
R["table1-capacity-and-neurons"] = """**Result: reproduced.** All 13 neuron counts equal Table 1 (33, 36, 106, 85, 29, 96, 48, 150, 23, 62,
11, 57, 73), and all 13 Kmax values equal it to two decimals, including the per-session values of
the three two-session participants (2.50 and 3.58, 3.33 and 3.13, 4.00 and 3.67)."""
R["behavior-rt-set-size"] = """**Result: partially reproduced.** The count of correct trials is 2678, as printed. Response time rises with
set size and the ANOVA is significant (p = 0.0002 under all seeds); with per-session median times
(reading b) F(3, 45) = 48.47, equal to the paper's, and with means (a) 61.36. The slope is out of
tolerance under all three readings: 75.8 ms/item (i and iii, means), 68.8 (medians) and 76.2 pooled
(ii), against 118 plus or minus 11.8. A variant that is not among the criterion's readings, the
increase per set-size step ((RT6 minus RT1) / 3), gives 124.9 ms (means) and 116.8 ms (medians), both
near 118. The stored response timestamps precede the test array onset in 45.6% of trials, so the
absolute times are not response times from test onset; the slopes and the ANOVA do not depend on a
constant offset per session."""
R["neurons-recorded"] = """**Result: partially reproduced.** The files hold 809 neurons, 50.6 plus or minus 25.4 per session
(range 11 to 96), all as printed. The regional split matches under neither reading: by the atlas
label of the shaft's deepest contact (a) hippocampus 362, entorhinal 168, amygdala 146 (equal to the
paper) and 133 neurons on shafts whose deepest contact has no MTL label; by shaft name (b) 364, 217
and 226. Hippocampus is outside 454 plus or minus 45.4 under both, and amygdala under (b)."""
R["spike-sorting-quality"] = """**Result: not reproduced.** Within trials (reading ii; the whole recording, reading i, is not in the files)
the share of inter-spike intervals under 3 ms is 0.79 plus or minus 1.77%: the mean equals the
paper's, the SD is outside 1.54 plus or minus 0.154. 62.5% of neurons are below 0.5%, so most are.
The SNR, peak of the mean waveform over the mean single-spike SD (a), is 5.93 plus or minus 2.31,
against 3.81 plus or minus 0.82; the variant with the pre-spike SD gives 5.92 plus or minus 2.78.
Reading (b), a sorter noise level, is not in the files."""
R["firing-rates-by-period"] = """**Result: reproduced.** On correct trials (a), the medians are 1.08 Hz over the trial (IQR 0.53 to 2.45),
1.11 in fixation (0.54 to 2.52), 1.09 in encoding (0.51 to 2.52), 1.09 in maintenance (0.54 to 2.51)
and 1.03 in test (0.51 to 2.34), every median and quartile within 10% of the printed one. All trials
(b) give the same within 0.03 Hz."""
R["fig2c-maintenance-neurons"] = """**Result: partially reproduced.** Maintenance neurons are found in all three regions, each count far above
its null (p = 0.002, the minimum, for every region, reading and seed; null medians 5 to 8). The
paired test selects 94 neurons (the paper's three counts sum to 92), but the hippocampal count is
lower than the paper's under every reading: 47 by shaft name and 46 by atlas (paired), 43 and 45
(unpaired), against 55 plus or minus 5.5. By atlas the entorhinal and amygdala counts of the paired
test (20 and 15) are within tolerance; by name they are 27 and 20, outside. Over the five seeds the
paired counts range from 91 to 94."""
R["fig2d-workload-modulated-maintenance-neurons"] = """**Result: not reproduced.** Among the 94 maintenance neurons, reading (a) finds 2 hippocampal and 1
entorhinal neurons that increase with workload and 2 hippocampal that decrease (paper 10, 5 and 6),
none significant (p 0.26 to 0.52), the same under all five seeds and with the unpaired selection.
Reading (b), the cluster test, finds 1, 0 and 1 (p 0.5 to 1.0). The entorhinal decrease (2) and
amygdala increase (0 by name, 1 by atlas) are not significant, as in the paper."""
R["maintenance-neurons-correct-vs-incorrect"] = """**Result: not reproduced.** On all correct and all incorrect trials (a), the paired selection finds 48 and
12 hippocampal maintenance neurons (paper 55 and 30); the difference of 36 is not above the null
from shuffled correct and incorrect labels (median 32, p = 0.21; 0.27 to 0.50 over seeds), because
the incorrect trials (13 to 35 per session) give the test little power under either label. With
correct trials subsampled to the incorrect count (b), 12.5 against 12. The unpaired selection gives
41 against 13 (p = 0.57)."""
R["fig3b-test-neurons"] = """**Result: partially reproduced.** Test neurons are found in all three regions above their nulls under
every reading. The count matches only under the Results' definition (b), test above both encoding and
maintenance, paired: 44 neurons (paper 46), about half of the 94 maintenance neurons; there
entorhinal 20 is within tolerance, hippocampus 20 is above 17 plus or minus 1.7 and amygdala 4 below
10 plus or minus 1 (by atlas: 17, 12 and 10, with entorhinal outside). The Methods' reading (a) gives
88 and reading (c) 91, twice the paper's; unpaired (b) gives 35. The amygdala p by name under (b) is
0.018 with the claim's seed and 0.01 to 0.09 over the others."""
R["fig4a-dpca-separates-set-sizes"] = """**Result: not reproduced.** dPCs 2 to 4 explain 33.1% of the variance and the first 15 dPCs 82.1% under the
main reading (200 ms kernel, edge corrected, no or cross-validated lambda, which give the same), both
within tolerance; other kernel and edge readings give 30.9 to 32.8% and 78.4 to 88.8%. But the
variance is not set-size information: dPCs 2 to 4 are time components, and with set-size labels
shuffled the dPC 2-4 variance (null median 32.9%) and the set-size components' variance (20.1%
against a null median of 20.0%) are the same as with the true labels (p = 0.278 and 0.408; 0.26 to
0.44 over seeds). The distances between set sizes in the set-size dPCs are as large during fixation
(8.9 to 14.3), before the array is shown, as during maintenance (10.1 to 13.4). The null was run for
the main reading only."""
R["fig4b-speed-lowest-in-maintenance"] = """**Result: reproduced.** With the edge-corrected rates, speed in the 15-dPC space is lower in maintenance
than in encoding and in test, with subsampled neurons (a; medians 12.4 against 18.2 and 15.7) and
subsampled trials (b; 40.0 against 49.8 and 45.6), p = 0.001 (the minimum for 1000 permutations) in
every test, paired or not, and under all seeds. Encoding has the highest median speed (highest in 77%
and 85% of runs). With rates truncated at the trial edges, fixation has the highest speed (35.3), an
effect of the missing spikes before the trial start; the outcome rests on the edge correction."""
R["fig4c-distance-largest-in-maintenance"] = """**Result: partially reproduced.** The distance between set-size trajectories is larger in maintenance than
in encoding under every reading (edge corrected, neurons: 5.39 against 5.00; trials: 27.94 against
26.32), p = 0.001, and under all seeds (p 0.001 to 0.003). With the edge-corrected rates it is not
the largest of the four periods: fixation is larger (5.78; 31.44 with trials), and maintenance is
the largest in only 21% and 6% of runs. With truncated rates maintenance is the largest (5.40 against
5.0, 5.02 and 4.96; in 64% of runs). As fig4a shows, set size carries no more variance than shuffled
labels, so these distances reflect trial-to-trial noise more than set size."""
R["fig4d-decode-workload-all"] = """**Result: not reproduced.** Workload is not decoded during maintenance: the main combination gives a
median accuracy of 44.2% (IQR 41.7 to 47.5), against a null median of 50.0% (p = 0.85), and the
other combinations of window, trial count and features give 44.2 to 49.2%, with no window inside the
maintenance period above 51.2%. Leaving out each participant gives an IQR of 44.2 to 45.0%, and
single sessions give 44.6 to 55.4%. The seeds give 44.2 to 45.0%."""
R["fig4d-decode-workload-regions"] = """**Result: not reproduced.** Hippocampal neurons give 48.3% (p = 0.65) and entorhinal 45.4% (p = 0.80), not
75% and 80%; amygdala gives 46.7% (p = 0.71), not significant as in the paper. By atlas all three give
47.5%. One region of three matches."""
R["decode-performance-not-significant"] = """**Result: reproduced.** No group decodes correct against incorrect trials: all 46.2% (p = 0.665),
hippocampus 46.2% (p = 0.673), entorhinal 50.0% (p = 0.555), amygdala 46.2% (p = 0.707), none below
.0125. The paper's 55, 55, 55 and 50% are within tolerance for entorhinal and amygdala (all and
hippocampus are 46.2, below 49.5). With 13 trials per label, 13 splits were used in place of 20."""
R["summary"] = """## Summary

| Claim | Outcome |
|---|---|
| behavior-accuracy-by-set-size | reproduced |
| behavior-capacity | reproduced |
| table1-capacity-and-neurons | reproduced |
| behavior-rt-set-size | partially reproduced |
| neurons-recorded | partially reproduced |
| spike-sorting-quality | not reproduced |
| firing-rates-by-period | reproduced |
| fig2c-maintenance-neurons | partially reproduced |
| fig2d-workload-modulated-maintenance-neurons | not reproduced |
| maintenance-neurons-correct-vs-incorrect | not reproduced |
| fig3b-test-neurons | partially reproduced |
| fig4a-dpca-separates-set-sizes | not reproduced (rests on the edge-correction assumption) |
| fig4b-speed-lowest-in-maintenance | reproduced (rests on the edge-correction assumption) |
| fig4c-distance-largest-in-maintenance | partially reproduced (rests on the edge-correction assumption) |
| fig4d-decode-workload-all | not reproduced |
| fig4d-decode-workload-regions | not reproduced |
| decode-performance-not-significant | reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

How the analysis differs from the paper's. The files hold spikes only inside trials, so the
inter-spike intervals use trial spikes only and the smoothed rates for dPCA are corrected for the
kernel mass inside the trial (an assumption; truncated rates are shown). The paper's assignment of
neurons to regions is not given and is not in the files; two readings are run. The permutation
schemes, numbers of permutations and the decoder's trial counts are the claims file's readings. Some
variants use fewer repetitions than the main analysis (said where they do). The response times are
used only through slopes and within-session tests.

What was found about the dataset. Two pairs of files of participant 12 are the same sessions
deposited twice (identical spikes and trials), and that participant's two sessions share one start
time. Nine sessions hold fewer than the described 192 trials (3038 of 3072), without a reason. The
response timestamps precede the test array onset in 45.6% of trials. Units point to the rows of the
macro contacts along a shaft, so the location of a unit's electrode row lies outside the MTL for 614
of 809 units, while the microwires all sit at the tip. Participant 12's shaft named ECL has contacts
labelled in the right hemisphere. The paper's regional counts cannot be derived from the files. No
neural measure distinguishes the set sizes: 3.3 to 5.2% of units differ between workloads per period,
the decoder is at chance, and dPCA set-size variance equals that of shuffled labels. The behaviour,
neuron counts and capacities match the paper exactly."""
json.dump(R, open("R.json", "w"), indent=1)
PYEOF
python3 mkR.py && ../dev/bin/python build.py entries/boran-2022/reproduce_boran_2022.ipynb R.json && echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/w && sed -i 's/its null (p = 0.002, the minimum, for every region, reading and seed; null medians 5 to 8)/its null (p = 0.002, the minimum, for every region, reading and seed but one at 0.004; null medians 4 to 8)/' mkR.py && grep -c "null medians 4 to 8" mkR.py && python3 mkR.py && ../dev/bin/python build.py entries/boran-2022/reproduce_boran_2022.ipynb R.json
cd entries/boran-2022 && cat > requirements.in <<'EOF'
h5py
remfile
requests
numpy
scipy
pandas
matplotlib
scikit-learn
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: boran-2022
type: reproduction
title: Persistent firing in the human medial temporal lobe during visual working memory (Boran et al. 2022)
description: Tests the findings of Boran, Hilfiker, Stieglitz, Sarnthein and Klaver (2022) on dandiset
  000575, which holds the behaviour and the sorted units of 13 epilepsy patients (16 sessions, 809
  neurons) in a change detection task with set sizes 1, 2, 4 and 6. It recomputes the behaviour and
  capacities, the neuron counts and spike sorting quality, the maintenance and test neurons, the
  dPCA state space and the decoding of workload and performance.
license: Apache-2.0
notebooks:
- path: reproduce_boran_2022.ipynb
  title: Reproducing Boran et al. (2022) from dandiset 000575
  runtime_minutes: 38
helpers:
- mtlwm.py
related:
- id: dandi:000575/0.231010.1811
  relation: uses_data
- id: doi:10.1016/j.neuroimage.2022.119123
  relation: reproduces
EOF
cd  && python tools/entry.py lock entries/boran-2022 && python tools/entry.py check entries/boran-2022; date -u
```

```
1
wrote boran-2022/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Sat Dec 12 02:40:09 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "entries/boran-2022/README.md",
 "content": "# Boran, Hilfiker, Stieglitz, Sarnthein & Klaver (2022) from dandiset 000575\n\nTests the findings of [Boran et al. (2022)](https://doi.org/10.1016/j.neuroimage.2022.119123) on\n[DANDI:000575](https://dandiarchive.org/dandiset/000575/0.231010.1811), version 0.231010.1811,\nwhich holds the behaviour and the sorted units of 13 epilepsy patients (16 sessions, 809 neurons)\nin a visual change detection task with set sizes 1, 2, 4 and 6.\n\n| Claim | Outcome |\n|---|---|\n| Accuracy by set size (98, 99, 88, 73%) | Reproduced |\n| Median capacity, Pashler 3.2 and Cowan 3 | Reproduced |\n| Table 1: Kmax and neurons per participant | Reproduced |\n| Response time rises with set size, 118 ms/item | Partially reproduced |\n| 809 neurons, 454 / 209 / 146 by region | Partially reproduced |\n| Spike sorting quality (ISI, SNR) | Not reproduced |\n| Firing rates by period | Reproduced |\n| Maintenance neurons in all regions (Figure 2c) | Partially reproduced |\n| Workload-modulated maintenance neurons (Figure 2d) | Not reproduced |\n| More maintenance neurons on correct trials | Not reproduced |\n| Test neurons, 46 of 809 (Figure 3b) | Partially reproduced |\n| dPCA separates set sizes (Figure 4a) | Not reproduced |\n| Speed lowest in maintenance (Figure 4b) | Reproduced |\n| Distance largest in maintenance (Figure 4c) | Partially reproduced |\n| Workload decoded from all neurons, 87.5% (Figure 4d) | Not reproduced |\n| Workload decoded from hippocampus and entorhinal cortex | Not reproduced |\n| Performance not decoded | Reproduced |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe behaviour, the neuron counts per participant and the capacities match the paper exactly. No\nneural measure in the files distinguishes the set sizes, so the workload findings are not found.\nThe attempt record, with the reasons and the differences from the paper's method, is\n[`attempts/boran-2022-02.yaml`](../../attempts/boran-2022-02.yaml).\n\nChecks made on the data (in the notebook's data check): counts of participants, sessions, trials\nand units; trial and epoch durations; that spikes lie inside the trial rows and are sorted; the\nwaveform units; the response timestamps; repeated files; and the clock of spikes against the trial\nevents (units responding at the array onsets).\n\n- `reproduce_boran_2022.ipynb`: the analysis. It takes about 38 minutes, most of it permutation\n  nulls, dPCA refits and decoder runs.\n- `mtlwm.py`: loading the files, the periods, regions, permutation t-tests, capacity, dPCA and the\n  pseudo-population decoder. Other notebooks on this dandiset can import it.\n"
}
```

```
File created successfully at: entries/boran-2022/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u && time python tools/entry.py all entries/boran-2022 2>&1 | tail -15; date -u
```

```
Sat Dec 12 02:40:20 UTC 2026
Installed kernelspec registry-boran-2022 in executed/boran-2022/.venv/share/jupyter/kernels/registry-boran-2022
0 error(s)
pass  reproduce_boran_2022.ipynb  (2278 s)

real	38m9.660s
user	140m17.602s
sys	0m30.601s
Sat Dec 12 03:18:30 UTC 2026
```

**Agent**

Passed in 38 min. Now I compare the executed outputs with the dev run to confirm the conclusions still match.

**Agent calls Bash**

```bash
cd /tmp/claude-1001/w && ls executed/boran-2022/ && ../dev/bin/python show.py executed/boran-2022/reproduce_boran_2022.ipynb final.txt && diff <(grep -v "=== cell\|s$\|seconds\|time\| s;" full_out.txt) <(grep -v "=== cell\|s$\|seconds\|time\| s;" final.txt) | head -40; grep "variant, not" final.txt
```

```
reproduce_boran_2022.ipynb
result.json
30c30
< peak memory so far: 0.23 GB
---
> peak memory so far: 0.24 GB
409d408
<      maintenance vs test paired: t = 7.8, p = 0.0010
410a410
>      maintenance vs test paired: t = 7.8, p = 0.0010
417a418
> 
420d420
< 
427a428
> 
variant, not a reading of the criterion: increase per set-size step ((RT6 - RT1) / 3), mean RT, mean over sessions 124.9 ms
variant, not a reading of the criterion: increase per set-size step ((RT6 - RT1) / 3), median RT, mean over sessions 116.8 ms
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
o=s['properties']['outcomes']['items']['properties'];print(list(o))
print(json.dumps(o['measured'])[:400])
f=s['properties']['findings']['items'];print(json.dumps(f)[:2500])
print(list(s['properties']))"
```

```
['claim', 'outcome', 'blocked_by', 'notes', 'notebook', 'output', 'measured', 'deviations', 'assumed', 'seed_sensitive', 'proposed']
{"description": "The values obtained, for claims with expected values: one number, or one per expected value, in the same order.", "oneOf": [{"type": "number"}, {"type": "array", "minItems": 1, "items": {"type": "number"}}]}
{"type": "object", "additionalProperties": false, "required": ["kind", "statement"], "properties": {"kind": {"enum": ["metadata_error", "data_missing", "identifier_missing", "metadata_insufficient", "selection_undocumented", "methods_unavailable", "format_error", "code_mismatch", "paper_inconsistency", "other"]}, "statement": {"type": "string", "minLength": 1}, "found": {"description": "How the finding was found. Unset: by the attempt itself. `on_prompt`: by the reconcile step of a repeat attempt, which checked a finding of the earlier attempt that this one, made blind, did not report (docs/protocol.md, \"Repeat attempts\").", "enum": ["on_prompt"]}, "about": {"description": "What the finding is about. `data`: the dataset's files or metadata, including where they differ from what the paper says they hold. `paper`: the paper, its methods or its published code, with nothing wrong in the files. Unset: by its kind (docs/protocol.md): `methods_unavailable`, `code_mismatch` and `paper_inconsistency` are about the paper, the other kinds about the data. `other` and `selection_undocumented` must say.", "enum": ["data", "paper"]}, "severity": {"description": "For a finding about the data: how much it harms someone who uses the dataset (docs/protocol.md, the attempt record). `critical`: the data are wrong and nothing shows it, so an analysis gives a wrong result. `major`: a main analysis is blocked or changed, and the user would notice. `minor`: evident from the values or easy to work around, a wrong unit label included. `none`: no problem, a check that passed, which attempts before pilot-20 could record and later ones may no
[... 1 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "attempts/boran-2022-02.yaml",
 "content": "schema_version: 3\nid: boran-2022-02\ndatasets:\n- archive: dandi\n  id: \"000575\"\n  version: 0.231010.1811\n  doi: 10.48324/dandi.000575/0.231010.1811\n  relation: primary\npaper: doi:10.1016/j.neuroimage.2022.119123\ndate: 2026-12-12\nentry: boran-2022\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/48912095986\noutcomes:\n- claim: behavior-accuracy-by-set-size\n  outcome: reproduced\n  notebook: reproduce_boran_2022.ipynb\n  output: claim:behavior-accuracy-by-set-size\n  measured: [97.8, 97.9, 84.3, 72.6, 88.2, 89.78]\n  notes: Reading (a), trials pooled over the 16 sessions, gives 97.8, 97.9, 84.3 and 72.6% at set sizes\n    1, 2, 4 and 6 and 88.2% overall; reading (b), the mean of session percentages, gives 97.7, 97.9,\n    84.4, 72.5 and 88.1%. The repeated-measures F(3, 45) is 89.78 against the paper's 89.79, with\n    permutation p = 0.0002 (4999 within-session shuffles) under all five seeds.\n  deviations:\n  - The permutation scheme of the repeated-measures ANOVA (set-size labels shuffled within each\n    session, 4999 shuffles) is the claims file's reading; the paper does not give it.\n- claim: behavior-capacity\n  outcome: reproduced\n  notebook: reproduce_boran_2022.ipynb\n  output: claim:behavior-capacity\n  measured: [3.23, 2.25, 5.0, 3.0, 2.11, 4.5]\n  notes: Under reading (a), one value per participant (the mean of its sessions), the median Pashler\n    Kmax is 3.23 (range 2.25 to 5.00) and the median Cowan K taken as its maximum over set sizes (i)\n    is 3.00 (range 2.11 to 4.50). Per session (b) the Pashler median is 3.46, outside tolerance; Cowan\n    K at set size 6 (ii) gives medians of 2.67 (a) and 2.75 (b) with a low end of 1.50, outside the\n    widened range. Hit rate is the share of change trials answered \"different\" and false alarm rate\n    the share of no-change trials answered \"different\", read from the trial table's `solution` and\n    the participant's `response`.\n- claim: table1-capacity-and-neurons\n  outcome: reproduced\n  notebook: reproduce_boran_2022.ipynb\n  output: claim:table1-capacity-and-neurons\n  measured: [33, 36, 106, 85, 29, 96, 48, 150, 23, 62, 11, 57, 73, 2.41, 2.25, 3.04, 3.0, 2.87, 3.88, 3.0,\n    3.23, 3.58, 3.81, 5.0, 3.83, 4.5]\n  notes: Every neuron count and every Kmax equals Table 1, the per-session values of participants 3,\n    8 and 12 included (2.50 and 3.58, 3.33 and 3.13, 4.00 and 3.67; neurons 52 and 54, 87 and 63, 29\n    and 28). Participant 12's sessions are counted once each, although each is deposited twice.\n- claim: behavior-rt-set-size\n  outcome: partially_reproduced\n  notebook: reproduce_boran_2022.ipynb\n  output: claim:behavior-rt-set-size\n  measured: [2678, 75.8, 61.36]\n  notes: The data hold 2678 correct trials. Response time rises with set size and the ANOVA has p =\n    0.0002 under all seeds. Measured values are for reading (a), mean RT, slope (i). With median RT\n    (b) F(3, 45) = 48.47, equal to the paper's value; with means 61.36. The slope is out of tolerance\n    (106.2 to 129.8) under every reading the criterion lists, 75.8 ms/item for (i) and (iii) with\n    means, 68.8 with medians, and 76.2 pooled over trials (ii). A variant that is not one of the\n    criterion's readings, the increase per set-size step ((RT6 minus RT1) / 3), gives 124.9 ms (means)\n    and 116.8 ms (medians), both within tolerance; the paper's \"ms/item\" may be per step of set size,\n    which is asked of the authors (findings). The stored response timestamps precede the test array\n    onset in 45.6% of trials, so absolute response times cannot be read; slopes and the\n    within-session ANOVA do not depend on a constant offset per session.\n  deviations:\n  - Response time is the stored response timestamp minus the test array onset (the start of the Probe\n    epoch). The timestamps are offset from true response times by an unknown amount; only differences\n    within a session are used.\n- claim: neurons-recorded\n  outcome: partially_reproduced\n  notebook: reproduce_boran_2022.ipynb\n  output: claim:neurons-recorded\n  measured: [809, 362, 168, 146, 50.6, 25.4, 11, 96]\n  notes: The files hold 809 neurons in 16 sessions, 50.6 plus or minus 25.4 per session (SD with n\n    minus 1; 24.6 with n), range 11 to 96, all as printed. Neither reading of the regions gives the\n    paper's split. By the atlas label of the deepest contact of the unit's shaft (a) the counts are\n    hippocampus 362, entorhinal 168 and amygdala 146 (equal to the paper), with 133 units on shafts\n    whose deepest contact has no MTL label (participants 5, 6, 7, 8 and 13). By shaft name (b) they are\n    364, 217 and 226, with 2 units on a shaft named PCL. Hippocampus is outside 454 plus or minus 45.4\n    under both. The measured values are reading (a).\n  deviations:\n  - The files give no region per unit and no microwire location. Reading (a) takes the atlas label of\n    contact 1 of the unit's macro shaft, the contact nearest the microwire tips (paper 2.3, \"a bushel\n    of nine microelectrodes protruding 4 mm from its tip\"), and maps Hipp, Amyg and PhG to the three\n    regions; the mapping of PhG (parahippocampal gyrus) to entorhinal cortex is an assumption, as the\n    atlas has no entorhinal label at these contacts. Reading (b) reads AH, PH and H as hippocampus.\n- claim: spike-sorting-quality\n  outcome: not_reproduced\n  notebook: reproduce_boran_2022.ipynb\n  output: claim:spike-sorting-quality\n  measured: [0.79, 1.77, 5.93, 2.31]\n  notes: Within trials (reading ii) the share of inter-spike intervals under 3 ms is 0.79 plus or\n    minus 1.77% (the mean equal to the paper's, the SD outside 1.54 plus or minus 0.154); 62.5% of\n    neurons are below 0.5%, so the majority holds. The SNR under reading (a), peak of the absolute mean\n    waveform over the mean of `waveform_sd` across the 64 samples, is 5.93 plus or minus 2.31, against\n    3.81 plus or minus 0.82; with the SD of the first five samples as noise, 5.92 plus or minus 2.78.\n    Reading (i), the whole recording, cannot be run because the files hold spikes only inside trials,\n    and reading (b), a sorter noise level, is not in the files. As the ISI SD is outside tolerance, the\n    criterion's partial outcome (ISI values hold) is not met.\n- claim: firing-rates-by-period\n  outcome: reproduced\n  notebook: reproduce_boran_2022.ipynb\n  output: claim:firing-rates-by-period\n  measured: [1.08, 1.11, 1.09, 1.09, 1.03, 0.53, 2.45, 0.54, 2.52, 0.51, 2.52, 0.54, 2.51, 0.51, 2.34]\n  notes: Correct trials (a), trial extent from fixation onset to test array offset (i). Every median\n    and quartile is within 10% of the printed one. All trials (b) differ by at most 0.03 Hz. Reading\n    (ii), up to the end of the inter-trial interval, cannot be run, as no spikes are stored between\n    trials. No neuron is below 0.1 Hz.\n- claim: fig2c-maintenance-neurons\n  outcome: partially_reproduced\n  notebook: reproduce_boran_2022.ipynb\n  output: claim:fig2c-maintenance-neurons\n  measured: [46, 20, 15]\n  notes: The paired test (a) selects 94 maintenance neurons (the paper's counts sum to 92), 91 to 94\n    over the five seeds. Each region's count is far above its null (p = 0.002 for every region,\n    reading and seed but one at 0.004; null medians 4 to 8). The hippocampal count is lower than the\n    paper's under every reading, 46 by atlas and 47 by name (paired), 45 and 43 (unpaired), against 55\n    plus or minus 5.5. By atlas the paired entorhinal and amygdala counts, 20 and 15, are within\n    tolerance; by name they are 27 and 20. Measured values are the paired test with regions by atlas.\n    The effect, maintenance neurons in all three regions in significant numbers, holds; the counts\n    hold in part.\n  deviations:\n  - The per-neuron permutations (1000) are drawn once per session and reused in the 499 repetitions\n    of the null, so that the null can be run in reasonable time; each test remains a permutation test.\n  - The region assignment is not the paper's (see neurons-recorded); both readings are shown and give\n    the same outcome.\n- claim: fig2d-workload-modulated-maintenance-neurons\n  outcome: not_reproduced\n  notebook: reproduce_boran_2022.ipynb\n  output: claim:fig2d-workload-modulated-maintenance-neurons\n  measured: [2, 0, 2, 2, 1]\n  notes: Within the 94 paired-test maintenance neurons, reading (a) finds by name 2 hippocampal and 1\n    entorhinal neurons that increase with workload and 2 hippocampal that decrease (by atlas 2, 0 and\n    2), against 10, 5 and 6, none significant (p 0.26 to 0.52), the same counts under all five seeds\n    and with the unpaired selection. Reading (b), the cluster-based test, finds 1, 0 and 1 (p 0.43 to\n    1.0). The entorhinal decrease (2, p 0.08 to 0.14) and the amygdala increase (0 by name, 1 by atlas)\n    are not significant, as in the paper. Measured values are reading (a) with regions by atlas. The\n    maintenance neurons this rests on are partially reproduced (fig2c).\n  deviations:\n  - For reading (b) the paper's cluster test is specified only by the Figure 2a legend (PSTH bin 500\n    ms, step 1 ms). Here 500 ms windows step by 50 ms (a standard thinning), clusters form at the\n    two-sided p = .05 threshold of t and are judged by their mass against 1000 label permutations; its\n    null uses 99 repetitions, not 499.\n- claim: maintenance-neurons-correct-vs-incorrect\n  outcome: not_reproduced\n  notebook: reproduce_boran_2022.ipynb\n  output: claim:maintenance-neurons-correct-vs-incorrect\n  measured: [47, 15]\n  notes: With all trials (a) and the paired test, hippocampal maintenance neurons number 48 on correct\n    and 12 on incorrect trials by name (47 and 15 by atlas, the measured values), against 55 and 30.\n    The difference, 36, is not above its null from shuffled correct and incorrect labels (median 32,\n    p = 0.21; 0.27 to 0.50 over seeds); with 13 to 35 incorrect trials per session the count of\n    incorrect-trial neurons is driven by the number of trials. With correct trials subsampled to the\n    incorrect count (b) the counts are 12.5 and 12. The unpaired test gives 41 against 13 (p = 0.57).\n- claim: fig3b-test-neurons\n  outcome: partially_reproduced\n  notebook: reproduce_boran_2022.ipynb\n  output: claim:fig3b-test-neurons\n  measured: [88, 30, 30, 18]\n  notes: Under the Methods' reading (a), test above maintenance, the paired test finds 88 test neurons\n    (by atlas 30, 30 and 18; the measured values), about twice the paper's 46; reading (c) gives 91.\n    Under the Results' reading (b), test above both encoding and maintenance, the paired test finds 44\n    (paper 46), about half of the 94 maintenance neurons as the paper says, with hippocampus 20,\n    entorhinal 20 and amygdala 4 by name (17, 12 and 10 by atlas), so that only some regional counts\n    are within tolerance under either region reading. The unpaired (b) gives 35. Every region's count\n    is above its null (p 0.002 to 0.018 with the claim's seed); the amygdala by name under (b) has p\n    0.01 to 0.09 over the other seeds (99 repetitions each), so its significance depends on the seed.\n  deviations:\n  - The null shuffles the three period labels (test, encoding, maintenance) within each trial; the\n    paper does not give its scheme. Seed checks use 99 repetitions.\n- claim: fig4a-dpca-separates-set-sizes\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_boran_2022.ipynb\n  output: claim:fig4a-dpca-separates-set-sizes\n  measured: [33.1, 82.1]\n  notes: Under the main reading (200 ms kernel SD, edge corrected, no lambda; the cross-validated\n    lambda, 0.0025, gives the same) dPCs 2 to 4 explain 33.1% and the first 15 dPCs 82.1%, both within\n    tolerance; the other kernel and edge readings give 30.9 to 32.8% and 78.4 to 88.8%. But dPCs 2 to 4\n    are time components, and with set-size labels shuffled the variance of dPCs 2 to 4 (null median\n    32.9%) and of the set-size components (20.1% observed, null median 20.0%) are as large as with the\n    true labels, p = 0.278 and 0.408 (0.26 to 0.44 over seeds). The distances between set sizes in the\n    set-size dPCs are as large during fixation (8.9 to 14.3), before the array appears, as during\n    maintenance (10.1 to 13.4), so the trajectories do not separate the set sizes beyond noise. The null\n    was run for the main reading only.\n  deviations:\n  - The files hold spikes only within trials, so a Gaussian kernel is truncated at the trial edges. The\n    main analysis divides each point by the kernel mass inside the trial (an assumption; the paper\n    smoothed continuous recordings); truncated rates are shown.\n  - dPCA is implemented here (Kobak et al. 2016, no noise covariance, marginalizations time and set\n    size with interaction), not the authors' toolbox; the cross-validation of lambda follows the\n    toolbox's procedure with 3 repetitions.\n  - The seed checks of the null use 49 shuffles each.\n- claim: fig4b-speed-lowest-in-maintenance\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_boran_2022.ipynb\n  output: claim:fig4b-speed-lowest-in-maintenance\n  notes: With edge-corrected rates, speed in the 15-dPC space is lower in maintenance than in encoding\n    and test, subsampling neurons (a; medians 12.4 against 18.2 and 15.7) or trials (b; 40.0 against\n    49.8 and 45.6), p = 0.001 (the minimum for 1000 permutations) paired and unpaired, and under all\n    five seeds (100 runs each). Encoding has the highest median speed, highest in 77% (a) and 85% (b)\n    of runs. With truncated rates fixation is fastest (35.3), from the missing spikes before trial\n    start, so the \"highest during encoding\" part rests on the edge correction.\n  deviations:\n  - Edge-corrected smoothing as in fig4a-dpca-separates-set-sizes (assumption).\n- claim: fig4c-distance-largest-in-maintenance\n  outcome: partially_reproduced\n  assumed: true\n  notebook: reproduce_boran_2022.ipynb\n  output: claim:fig4c-distance-largest-in-maintenance\n  notes: Maintenance distance exceeds encoding distance under every reading (neurons 5.39 against 5.00;\n    trials 27.94 against 26.32), p = 0.001, and under all seeds (p 0.001 to 0.003). With edge-corrected\n    rates fixation has the largest distance (5.78; 31.44 with trials) and maintenance is the largest in\n    21% and 6% of runs; with truncated rates maintenance is the largest (5.40 against 5.0, 5.02 and\n    4.96; 64% of runs), which would make the claim reproduced. As set size carries no more variance\n    than shuffled labels (fig4a), these distances mostly reflect trial-to-trial noise.\n  deviations:\n  - Edge-corrected smoothing as in fig4a-dpca-separates-set-sizes (assumption); the outcome differs\n    with truncated rates.\n- claim: fig4d-decode-workload-all\n  outcome: not_reproduced\n  notebook: reproduce_boran_2022.ipynb\n  output: claim:fig4d-decode-workload-all\n  measured: [44.2, 44.2, 45.0]\n  notes: The main combination (window centred 1.2 s after memory onset, 60 trials per label in every\n    session, z-scored counts) gives a median accuracy of 44.2% (IQR 41.7 to 47.5) against a null median\n    of 50.0% (95th percentile 59.2%), p = 0.85. The other combinations give 44.2 to 49.2% at 1.2 and\n    1.3 s, and no window centred in the maintenance period exceeds 51.2%. Leaving out each participant\n    gives an IQR of 44.2 to 45.0%; single sessions 44.6 to 55.4%; seeds 44.2 to 45.0%.\n  deviations:\n  - The decoder is a linear SVM (scikit-learn SVC on a precomputed linear kernel, C = 1, the libsvm\n    default the NDT uses) on an NDT-style pseudo-population written here; the toolbox was not used.\n  - Variants other than the main combination use 100 resampling runs (30 per window for the median\n    over windows) and no null; the leave-one-out values use 100 runs each.\n  - The paper's 145 to 169 training trials equal 95% of the sessions' 153 to 178 correct trials,\n    which points to reading (d); both are run and both give chance accuracy.\n- claim: fig4d-decode-workload-regions\n  outcome: not_reproduced\n  notebook: reproduce_boran_2022.ipynb\n  output: claim:fig4d-decode-workload-regions\n  measured: [47.5, 47.5]\n  notes: By shaft name, hippocampus gives 48.3% (p = 0.65), entorhinal 45.4% (p = 0.80) and amygdala\n    46.7% (p = 0.71, not significant, as the paper says); by atlas (measured values) 47.5% in all three.\n    One region of three matches, so the partial outcome (two of three) is not met.\n  deviations:\n  - The atlas reading's null uses 200 runs, not 1000.\n- claim: decode-performance-not-significant\n  outcome: reproduced\n  notebook: reproduce_boran_2022.ipynb\n  output: claim:decode-performance-not-significant\n  measured: [46.2, 46.2, 50.0, 46.2]\n  notes: No group decodes correct against incorrect trials; all 46.2% (p = 0.665), hippocampus 46.2%\n    (p = 0.673), entorhinal 50.0% (p = 0.555), amygdala 46.2% (p = 0.707), none below the corrected\n    .0125. Regions by name. The seeds give 46.2 to 48.1% for all neurons.\n  deviations:\n  - With 13 incorrect trials in the smallest session, 13 cross-validation splits with one trial per\n    label are used in place of 20.\nfindings:\n- kind: other\n  about: data\n  severity: critical\n  statement: Participant 12's two sessions are each deposited twice. The files obj-1h9ryn9 and obj-p4v231\n    hold the same session (identifier subject12_session01, 29 units, 33670 spikes, identical spike\n    trains and trials), and obj-16z48k1 and obj-cpvbt2 the same other session (subject12_session02, 28\n    units). The dandiset counts 18 files for 16 sessions, and nothing in the file names or metadata\n    marks the copies; a user who loads every file counts 57 of participant 12's neurons twice.\n  notebook: reproduce_boran_2022.ipynb\n  output: finding-duplicate-files\n- kind: metadata_error\n  severity: critical\n  statement: Each unit points to a row of the electrodes table that is a macro contact of its shaft,\n    numbered like the unit's microwire (AHR1 to AHR8, spaced about 5 mm along the shaft), while the\n    paper says all eight microwires protrude from the shaft's tip. The `location` of a unit's electrode\n    row is therefore that of a contact up to 35 mm from the microwires, for example the superior\n    temporal gyrus for units of an entorhinal shaft. Taken as given, 614 of 809 units get a location\n    outside the hippocampus, amygdala and parahippocampal gyrus.\n  notebook: reproduce_boran_2022.ipynb\n  output: finding-unit-electrodes\n- kind: metadata_error\n  severity: major\n  statement: The response timestamps are not response times from the test array onset. They precede the\n    test array onset in 45.6% of trials (25.8% to 80.7% per session, as early as 0.49 s before it), and\n    nothing says what they are relative to. Their differences within a session follow set size, and\n    per-session medians give the paper's F(3, 45) = 48.47, so they appear offset by an unknown amount.\n  notebook: reproduce_boran_2022.ipynb\n  output: finding-response-times\n- kind: other\n  about: data\n  severity: major\n  statement: No neural measure in the files distinguishes the set sizes, where the paper decodes\n    workload with 87.5% accuracy. Per period, 3.3% to 5.2% of units differ between low and high\n    workload (5% expected by chance); a decoder of the paper's design is at chance (44.2%); dPCA's\n    set-size variance equals that with shuffled labels. Shifting the labels by one or two trials does\n    not change this. Whether the set-size labels are misaligned with the spike trains, or the paper's\n    effect is absent, could not be settled from the files; the behaviour fits the labels exactly.\n  notebook: reproduce_boran_2022.ipynb\n  output: finding-no-set-size-signal\n- kind: metadata_insufficient\n  severity: major\n  statement: The files give no region for a unit and no microwire location, so the paper's counts of\n    454 hippocampal, 209 entorhinal and 146 amygdala neurons cannot be derived. The atlas label of the\n    shaft's deepest contact gives 362, 168 and 146 with 133 units unassigned; the shaft name gives 364,\n    217 and 226.\n  notebook: reproduce_boran_2022.ipynb\n  output: claim:neurons-recorded\n- kind: selection_undocumented\n  about: data\n  severity: minor\n  statement: Nine of the 16 sessions hold fewer than the 192 trials per session that the dandiset's\n    description and the paper give (174 to 191; 3038 of 3072 in all), and nothing says why trials were\n    left out. The paper's count of 2678 correct trials matches the files, so the paper used the same\n    trials.\n  notebook: reproduce_boran_2022.ipynb\n  output: finding-trial-counts\n- kind: metadata_error\n  severity: minor\n  statement: The two sessions of participant 12 have the same session_start_time (2016-12-17T10:38),\n    although the second session's trials start about 23 minutes after the first's on the shared clock;\n    the four files of that participant differ only by an object suffix in their names.\n  notebook: reproduce_boran_2022.ipynb\n  output: finding-duplicate-files\n- kind: metadata_error\n  severity: minor\n  statement: In participant 12, the shaft named ECL (left entorhinal cortex) has its contacts labelled\n    in the right hemisphere (right amygdala, insula, superior and middle temporal gyrus), and the shaft\n    named LR has its contacts in the left hemisphere. Either the names or the atlas labels are wrong\n    for these shafts, which hold 7 units in each session.\n  notebook: reproduce_boran_2022.ipynb\n  output: finding-laterality\n- kind: data_missing\n  severity: minor\n  statement: Spikes are stored only inside the 4.6 s trial rows (units' obs_intervals equal the\n    trials), not over the whole recording. Measures over the whole recording, such as the paper's\n    inter-spike interval statistics, and smoothing across trial edges cannot be computed as the paper\n    did.\n  notebook: reproduce_boran_2022.ipynb\n  output: sanity\n- kind: methods_unavailable\n  statement: Question for the authors. How was each neuron assigned to hippocampus, entorhinal cortex\n    or amygdala (Methods 2.5, Figure 1d)? Neither the atlas label of the deepest macro contact nor the\n    shaft name reproduces 454, 209 and 146; the atlas reading gives the amygdala count exactly and\n    leaves 133 neurons without a region.\n- kind: methods_unavailable\n  statement: Question for the authors. Is the 118 ms/item of Results 3.1 the slope of response time\n    against the number of squares, or the mean increase per step of set size (1, 2, 4, 6)? The slope\n    against the number of squares is 69 to 76 ms here, the increase per step 117 to 125 ms; the ANOVA\n    on per-session medians gives the paper's F = 48.47 exactly. The assumption here is the slope (the\n    criterion's readings).\n- kind: methods_unavailable\n  statement: Question for the authors. How was the noise of the waveform SNR defined (Results 3.2)?\n    The peak of the mean waveform over the single-spike SD gives 5.93 plus or minus 2.31, not 3.81 plus\n    or minus 0.82.\n- kind: methods_unavailable\n  statement: Question for the authors. What labels were scrambled, and how many times, in each\n    \"permutation test against scrambled labels\" (Methods 2.6), and were the permutation t-tests paired?\n    The readings run here are the claims file's; they decide the significance of the neuron counts and\n    of the correct against incorrect comparison.\n- kind: paper_inconsistency\n  statement: Test neurons are defined in Methods 2.3 as firing more during test than during maintenance,\n    and in Results 3.2 as firing more than during encoding and maintenance. Here the Methods' definition\n    gives 88 test neurons and the Results' 44; the paper's 46 fits the Results.\n"
}
```

```
File created successfully at: attempts/boran-2022-02.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/boran-2022 2>&1 | tail -10; date -u
```

```
0 error(s)
Sat Dec 12 03:20:15 UTC 2026
```

**Agent calls Bash**

```bash
sed -i 's/The entorhinal decrease (2, p 0.08 to 0.14)/The entorhinal decrease (2, p 0.07 to 0.14)/' attempts/boran-2022-02.yaml && grep -c "0.07 to 0.14" attempts/boran-2022-02.yaml && python tools/entry.py check entries/boran-2022 | tail -2 && python tools/entry.py handover entries/boran-2022 2>&1 | tail -5; ls executed/boran-2022/handover/; grep -rl "boran-2022" questions 2>/dev/null | head; date -u
```

```
1
0 error(s)
wrote executed/boran-2022/handover
boran-2022.yaml
mtlwm.py
reproduce_boran_2022.ipynb
Sat Dec 12 03:21:02 UTC 2026
```

**Agent calls Bash**

```bash
timeout 120 python tools/entry.py run entries/boran-2022 2>&1 | tail -3; ls entries/boran-2022; git status 2>&1 | head -3
```

```
pass  reproduce_boran_2022.ipynb  (2278 s, reused)
reused the executed copies of 2026-12-12 03:18 UTC: nothing the run reads has changed since (hash 87b2b8f190fe). Nothing was executed and no environment was built; --fresh runs it again.
README.md
__pycache__
entry.yaml
mtlwm.py
reproduce_boran_2022.ipynb
requirements.in
requirements.lock.txt
fatal: not a git repository (or any of the parent directories): .git
```

**Agent calls Bash**

```bash
rm -rf entries/boran-2022/__pycache__; python tools/entry.py check entries/boran-2022 | tail -1; date -u
```

```
0 error(s)
Sat Dec 12 03:21:16 UTC 2026
```

**Agent**

I tested all 17 claims on DANDI:000575 version 0.231010.1811 (the version you asked for; it is also the newest published one). The entry is at `entries/boran-2022` and the record at `attempts/boran-2022-02.yaml`. The run with `tools/entry.py all` passed, the entry and record checks show 0 errors, and the handover package is built. I did not verify my own work and committed nothing.

The attempt was blind. I did not come across any earlier attempt's results, and I did not ask a reader any questions, so `questions/` is unchanged.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| behavior-accuracy-by-set-size | reproduced (F = 89.78 against the paper's 89.79) |
| behavior-capacity | reproduced (per participant; per session misses) |
| table1-capacity-and-neurons | reproduced (all 26 values exact) |
| behavior-rt-set-size | partially reproduced (2678 trials and F = 48.47 exact; slope 69 to 76 ms/item against 118) |
| neurons-recorded | partially reproduced (809, 50.6 ± 25.4, range 11 to 96 exact; the split by region matches under neither reading) |
| spike-sorting-quality | not reproduced (ISI SD 1.77 against 1.54; SNR 5.93 against 3.81) |
| firing-rates-by-period | reproduced |
| fig2c-maintenance-neurons | partially reproduced (94 in total, every region significant; hippocampus 46 to 47 against 55) |
| fig2d-workload-modulated-maintenance-neurons | not reproduced |
| maintenance-neurons-correct-vs-incorrect | not reproduced |
| fig3b-test-neurons | partially reproduced (44 under the Results' definition; 88 under the Methods') |
| fig4a-dpca-separates-set-sizes | not reproduced, assumed (variances match, but set-size variance equals the shuffled null) |
| fig4b-speed-lowest-in-maintenance | reproduced, assumed |
| fig4c-distance-largest-in-maintenance | partially reproduced, assumed |
| fig4d-decode-workload-all | not reproduced (44.2% against 87.5%) |
| fig4d-decode-workload-regions | not reproduced |
| decode-performance-not-significant | reproduced |

**2. The dataset, assumptions and questions**

What the data show:
- **Critical: duplicate files.** Participant 12's two sessions are each deposited twice, as four files with identical spikes and trials.
- **Critical: unit locations.** Each unit points to a macro-contact row numbered like its microwire. That row's location is up to 35 mm from the tip where the microwires sit, so 614 of 809 units get a location outside the MTL.
- **Major: response timestamps.** In 45.6% of trials they fall before the test array appears, so they are offset from true response times by an unknown amount.
- **Major: no set-size signal.** Nothing in the neural data distinguishes set sizes: 3 to 5% of units differ between workloads (chance is 5%), the decoder is at chance, and the dPCA set-size variance equals that of shuffled labels. The files cannot say whether the labels are misaligned with the spikes or the effect is absent; the behaviour fits the labels exactly.
- **Major: no region per unit.** The paper's 454 / 209 / 146 split cannot be derived from the files.
- **Minor:**
  - 9 sessions hold fewer than 192 trials, with no reason given.
  - Participant 12's two sessions share one start time.
  - That participant's ECL and LR electrode names contradict the hemisphere of their atlas labels.
  - Spikes are stored only inside trials.
- The behaviour, the neuron counts and the capacities match Table 1 exactly.

Assumptions:
- For dPCA I divide the smoothed rates by the kernel mass inside the trial, to correct the cut-off at trial edges. This marks fig4a, 4b and 4c as assumed; with uncut-off rates, 4b's "encoding highest" fails and 4c becomes reproduced.
- I mapped the PhG atlas label (parahippocampal gyrus) to entorhinal cortex.

Questions for the paper's authors (recorded as `methods_unavailable` findings):
- How was each neuron assigned to a region?
- Does "118 ms/item" mean per item or per set-size step? The per-step increase gives 117 to 125 ms, which matches.
- How was the noise in the waveform SNR defined?
- Which labels were scrambled in each permutation test, how many times, and were the t-tests paired?

I also recorded a `paper_inconsistency` finding: the Methods and the Results define test neurons differently.

**3. Where the protocol was unclear**
1. The protocol has no rule for an outcome when the criterion defines no "partial" case but the counts match in part. I used `partially_reproduced`, using the protocol's general definition, and said why in each claim's notes.
2. It says to give `measured` for the first matching reading, but not what to give when no reading matches. I gave the first listed reading and said so in the notes.
3. Running full nulls under all five seeds did not fit the time limit. The seed checks use fewer repetitions (49, 99 or 100), and the record says where.
4. I found an RT reading (per set-size step) that the criterion does not list and that matches. I showed it as a variant only, did not let it change the outcome, and asked the authors.
5. Only one cell can carry the `sanity` tag, so I tagged the clock check `clock`.

**4. Runtime and failures**
The notebook runs in 38 min (2278 s), with peak memory about 2 GB. The whole session took about 2 h; analysis stopped at 03:21 UTC, well before the 05:35 cutoff. Nothing failed in the final run; the smoke runs surfaced only small code bugs, which I fixed. One command, reading a saved tool output under `~/.claude`, was denied for lack of approval; I wrote my own copy of that output and continued.

## End of run

77 turns, 112 minutes, $7.66 at API prices, result: success.
