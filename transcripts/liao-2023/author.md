# liao-2023 · author · run 48236828284

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper docs docs/archives
```

```
<persisted-output>
Output too large (70.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/da343c05-8f99-4b7b-8212-dd395ef8332e/tool-results/btoifch54.txt

Preview (first 2KB):
Wed Dec  9 05:46:48 UTC 2026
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/da343c05-8f99-4b7b-8212-dd395ef8332e/tool-results/btoifch54.txt"
}
```

```
1	Wed Dec  9 05:46:48 UTC 2026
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
[... 990 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper docs docs/archives entries/fouke-2025; cat claims/liao-2023.yaml; ls attempts | grep liao; ls entries | grep liao; cat papers/datasets/liao-2023.yaml; ls questions | grep liao; ls papers/author-notes | grep liao
```

```
<persisted-output>
Output too large (59.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/da343c05-8f99-4b7b-8212-dd395ef8332e/tool-results/bk0uayox7.txt

Preview (first 2KB):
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
[... 45 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/da343c05-8f99-4b7b-8212-dd395ef8332e/tool-results/bk0uayox7.txt"
}
```

```
1	docs:
2	agents
3	archives
4	archives.md
5	author-responses.md
6	badges.md
7	conversion-tracker.md
8	design.md
9	encore.md
10	fixing-conversions.md
11	outside-runs.md
12	paper-first.md
13	pilot-notes
14	pilot-notes.md
15	pipeline.md
16	protocol.md
17	queue.md
18	replicates.md
19	
20	docs/archives:
[... 752 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/da343c05-8f99-4b7b-8212-dd395ef8332e/tool-results/bk0uayox7.txt",
 "offset": 773
}
```

```
773	    p_relation: "<"
774	    n: 11 of 17 rats
775	  - about: head-turn speed, INS against EXP
776	    test: Kolmogorov-Smirnov test
777	    p: 0.001
778	    p_relation: "<"
779	    n: 16 of 17 rats
780	  depends_on:
781	  - fig6de-inward-on-inspiration
782	  expected:
783	  - quantity: rats significant, radial location
784	    value: 5
785	    tolerance: 0.5
786	    unit: rats
787	  - quantity: rats significant, locomotion speed
788	    value: 11
789	    tolerance: 1.1
790	    unit: rats
791	  - quantity: rats significant, head-turn speed
792	    value: 16
[... 121 more lines not kept]
```

**Agent**

Read the protocol and the 29-claim file. Next: the archive docs, the example entry, and the dataset itself.

**Agent calls Bash**

```bash
cat docs/archives/dandi.md; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -c 3000 entries/fouke-2025/README.md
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
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -150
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
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/000540/ | python -m json.tool | head -40; curl -s https://api.dandiarchive.org/api/dandisets/000540/versions/ | python -m json.tool
```

Result: the fetched text is not kept.

**Agent**

One published version (0.230515.0530), 990 assets, 1 TB in total. Listing the assets now.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import requests, json, collections
url="https://api.dandiarchive.org/api/dandisets/000540/versions/0.230515.0530/assets/?page_size=1000"
out=[]
while url:
    r=requests.get(url).json(); out+=r['results']; url=r['next']
json.dump(out,open('assets.json','w'))
print(len(out))
subs=collections.Counter(a['path'].split('/')[0] for a in out)
print(len(subs)); print(subs)
import numpy as np
sz=np.array([a['size'] for a in out]); print(sz.min()/1e6, np.median(sz)/1e6, sz.max()/1e6)
for a in out[:15]: print(a['path'], a['size']//1e6)
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'requests'
```

**Agent**

Setting up a working environment first.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q work && . work/bin/activate && uv pip install -q dandi h5py remfile pynwb numpy scipy pandas matplotlib requests 2>&1 | tail -2; python -c "import pynwb, remfile; print(pynwb.__version__)"
```

```
4.2.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && python - <<'EOF'
import requests, json, collections
url="https://api.dandiarchive.org/api/dandisets/000540/versions/0.230515.0530/assets/?page_size=1000"
out=[]
while url:
    r=requests.get(url).json(); out+=r['results']; url=r['next']
json.dump(out,open('assets.json','w'))
print(len(out))
subs=collections.Counter(a['path'].split('/')[0] for a in out)
print(len(subs)); print(subs)
import numpy as np
sz=np.array([a['size'] for a in out]); print(sz.min()/1e6, np.median(sz)/1e6, sz.max()/1e6)
for a in out[:15]: print(a['path'], a['size']//1e6)
EOF
```

```
990
33
Counter({'sub-SLR092': 52, 'sub-SLR095': 52, 'sub-SLR089': 52, 'sub-SLR090': 48, 'sub-SLR087': 48, 'sub-SLR093': 44, 'sub-SLR097': 40, 'sub-SLR119': 36, 'sub-SLR105': 34, 'sub-SLR096': 34, 'sub-SLR094': 32, 'sub-SLR114': 32, 'sub-SLR124': 30, 'sub-SLR102': 30, 'sub-SLR100': 28, 'sub-SLR121': 28, 'sub-SLR116': 26, 'sub-SLR106': 26, 'sub-SLR120': 26, 'sub-SLR103': 26, 'sub-SLR122': 26, 'sub-SLR099': 26, 'sub-SLR107': 26, 'sub-SLR123': 24, 'sub-SLR108': 22, 'sub-SLR117': 22, 'sub-SLR115': 20, 'sub-SLR113': 20, 'sub-SLR112': 18, 'sub-SLR125': 18, 'sub-SLR126': 16, 'sub-SLR111': 14, 'sub-SLR110': 14})
70.76092 602.171512 2100.271616
sub-SLR105/sub-SLR105_ses-20191129_obj-macpa_behavior+image.nwb 577.0
sub-SLR105/sub-SLR105_ses-20191127_obj-1wrdv6g_behavior+image.nwb 491.0
sub-SLR105/sub-SLR105_ses-20191130_obj-9fb5hm_behavior+image.nwb 578.0
sub-SLR105/sub-SLR105_ses-20191201_obj-140gnyv_behavior+image.nwb 600.0
sub-SLR105/sub-SLR105_ses-20191129_obj-9430j9_behavior+image.nwb 578.0
sub-SLR105/sub-SLR105_ses-20191130_obj-16p23xr_behavior+image.nwb 578.0
sub-SLR105/sub-SLR105_ses-20191129_obj-hsve5s_behavior+image.nwb 550.0
sub-SLR105/sub-SLR105_ses-20191128_obj-17dn8ai_behavior+image.nwb 568.0
sub-SLR105/sub-SLR105_ses-20191128_obj-1fpclqu_behavior+image.nwb 547.0
sub-SLR105/sub-SLR105_ses-20191128_obj-1se88lt_behavior+image.nwb 562.0
sub-SLR105/sub-SLR105_ses-20191127_obj-rjvhk4_behavior+image.nwb 499.0
sub-SLR105/sub-SLR105_ses-20191129_obj-9rsez1_behavior+image.nwb 577.0
sub-SLR105/sub-SLR105_ses-20191127_obj-1wqdd0h_behavior+image.nwb 474.0
sub-SLR105/sub-SLR105_ses-20191201_obj-z6osxu_behavior+image.nwb 592.0
sub-SLR105/sub-SLR105_ses-20191128_obj-4wg4qu_behavior+image.nwb 569.0
Shell cwd was reset to
```

**Agent**

33 subjects, 990 files of about 600 MB each (they contain images). Opening one to see what it holds.

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && cat > open1.py <<'EOF'
import json, h5py, remfile, pynwb, sys, time
assets=json.load(open('assets.json'))
p=sys.argv[1]
a=[x for x in assets if x['path']==p][0]
url=f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"
import requests
s3=requests.head(url,allow_redirects=True).url
t=time.time()
f=h5py.File(remfile.File(s3),'r')
def walk(g,pre=''):
    for k,v in g.items():
        if isinstance(v,h5py.Dataset):
            print(pre+k, v.shape, v.dtype, dict((kk,(vv if not hasattr(vv,'shape') or vv.size<5 else '...')) for kk,vv in v.attrs.items() if kk not in('namespace','object_id','neurodata_type')))
        else:
            print(pre+k+'/', dict((kk,vv) for kk,vv in v.attrs.items() if kk in ('neurodata_type','description','comments')))
            walk(v,pre+'  ')
walk(f)
print(time.time()-t)
EOF
python open1.py sub-SLR105/sub-SLR105_ses-20191127_obj-1wrdv6g_behavior+image.nwb 2>&1 | head -150
```

```
acquisition/ {}
  ImageSeries/ {'comments': 'a:201.76619290121886; b:200.82302422944; phi:-0.11278461134875933; X0:218.51376359247917; Y0:-277.35764749026345; X0_in:248.3408459546385; Y0_in:-251.00269666124632; long_axis:403.5323858024377; short_axis:401.64604845888; ', 'description': 'Rat forages in open arena', 'neurodata_type': 'ImageSeries'}
    data (0, 0, 0) uint8 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'unknown'}
    external_file (1,) object {'starting_frame': array([0])}
    format () object {}
    starting_time () float64 {'rate': np.float64(20.0), 'unit': 'seconds'}
analysis/ {}
file_create_date (1,) object {}
general/ {}
  devices/ {}
    LabChart-BNO055-Basler/ {'description': 'LabChart-BNO055-Basler', 'neurodata_type': 'Device'}
  experimenter (1,) object {}
  institution () object {}
  keywords (1,) object {}
  notes () object {}
  pharmacology () object {}
  stimulus () object {}
  subject/ {'neurodata_type': 'Subject'}
    age () object {}
    date_of_birth () object {}
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && cat > peek.py <<'EOF'
import json, h5py, remfile, sys, numpy as np, requests
assets=json.load(open('assets.json'))
def openf(p):
    a=[x for x in assets if x['path']==p][0]
    s3=requests.head(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/",allow_redirects=True).url
    return h5py.File(remfile.File(s3),'r')
f=openf(sys.argv[1])
g=f['general']
for k in ['experimenter','institution','keywords','notes','pharmacology','stimulus']: print(k, g[k][()])
for k in g['subject']: print('subj',k, g['subject'][k][()])
print(f['identifier'][()], f['session_description'][()], f['session_start_time'][()])
print(f['acquisition/ImageSeries/external_file'][()], f['acquisition/ImageSeries/format'][()])
P='processing/'
d36=f[P+'data_36columns/data_36columns/data_36columns/data']
x=d36[:200000]
np.set_printoptions(linewidth=200,precision=4,suppress=True)
print('36 cols min/median/max/std'); 
for i in range(36): print(i, x[:,i].min(), np.median(x[:,i]), x[:,i].max(), x[:,i].std(), np.mean(np.isnan(x[:,i])))
b=f[P+'behavioral_booleans/analysis/analysis/data'][:]
print('bools', b.mean(0), np.unique(b))
print(f[P+'behavioral_booleans/analysis/analysis/starting_time'][()])
sp=f[P+'signal_percentiles/processing/processing/data']
print(sp[:40]); print(sp[-10:])
r=f[P+'raw_sensor_data/raw_sensor_data/raw_sensor_data/data'][:]
print('sensor'); 
for i in range(18): print(i, r[:,i].min(), np.median(r[:,i]), r[:,i].max())
t=f[P+'torso_dlc/torso_dlc/torso_dlc/data'][:]
for i in range(4): print('dlc',i, np.nanmin(t[:,i]), np.nanmedian(t[:,i]), np.nanmax(t[:,i]), np.isnan(t[:,i]).mean())
EOF
python peek.py sub-SLR105/sub-SLR105_ses-20191127_obj-1wrdv6g_behavior+image.nwb
```

```
experimenter [b'Liao, Song-Mao']
institution b'UC San Diego'
keywords [b'Researchers: Liao, Song-Mao']
notes b'Annotation,frame_start,frame_end|Video Boundary,41,6621 | Unusable Behavior,303,348 | Unusable Behavior,412,417 | Unusable Behavior,461,502 | Unusable Behavior,1223,1315 | Unusable Behavior,1788,1794 | Unusable Behavior,2435,3511 | Unusable Behavior,3872,3879 | Unusable Behavior,4733,4738 | Unusable Behavior,5000,5039 | Unusable Behavior,5086,5103 | Unusable Behavior,5150,5193 | Unusable Behavior,5298,5305 | Unusable Behavior,5378,5445 | Unusable Behavior,5471,5865 | Unusable Behavior,5953,5959 | Unusable Behavior,6518,6559 | '
pharmacology b'NA'
stimulus b'epoch_start,epoch_end,epoch_status,pellet_loc_X,pellet_loc_Y,pellet_loc_status|nan,nan,nan,nan,nan,nan | '
subj age b'P170D'
subj date_of_birth b'2019-06-07T00:00:00-07:00'
subj description b'HeadSensor|TorsoSensor|Breathing|EMG'
subj genotype b'nan'
subj sex b'F'
subj species b'Rattus norvegicus'
subj strain b'Long Evans'
subj subject_id b'SLR105'
subj weight b'283'
b'nan' b'Rat forages in open arena' b'2019-11-27T00:00:00-08:00'
[b'sub-SLR105_ses-20191127_obj-1wrdv6g_behavior+image/97a5f004-a312-4759-a60b-981ca6ad1f92_external_file_0.avi'] b'external'
36 cols min/median/max/std
0 3.0 52.99975 102.9995 28.867513459120445 0.0
1 -0.5304444223513841 0.17466103361704927 0.8352060204869289 0.2462899248855574 0.0
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && cat > peek2.py <<'EOF'
import json, h5py, remfile, sys, numpy as np, requests
assets=json.load(open('assets.json'))
def openf(p):
    a=[x for x in assets if x['path']==p][0]
    s3=requests.head(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/",allow_redirects=True).url
    return h5py.File(remfile.File(s3),'r')
f=openf(sys.argv[1])
P='processing/'
for n in ['data_36columns/data_36columns/data_36columns/data','raw_labchart_data/raw_labchart_data/raw_labchart_data/data','raw_sensor_data/raw_sensor_data/raw_sensor_data/data']:
    d=f[P+n]; print(n, d.chunks, d.compression)
sp=f[P+'signal_percentiles/processing/processing/data'][:]
names=sorted(set(s[0].decode().split('|')[0] for s in sp)); print(names)
pcts=sorted(set(s[0].decode().split('|')[1] for s in sp)); print(pcts)
EOF
python peek2.py sub-SLR105/sub-SLR105_ses-20191127_obj-1wrdv6g_behavior+image.nwb
```

```
data_36columns/data_36columns/data_36columns/data None None
raw_labchart_data/raw_labchart_data/raw_labchart_data/data None None
raw_sensor_data/raw_sensor_data/raw_sensor_data/data None None
['d_-27', 'd_-28', 'd_-29', 'd_-30', 'd_-31', 'd_-32', 'd_-33', 'd_-34', 'd_-35', 'd_27', 'd_28', 'd_29', 'd_3', 'd_30', 'd_31', 'd_32', 'd_33', 'd_34', 'd_35', 'd_4', 'd_5', 'd_6', 'x_3', 'x_4', 'x_5', 'x_6']
['pct0.05', 'pct0.1', 'pct0.5', 'pct1', 'pct10', 'pct11', 'pct12', 'pct13', 'pct14', 'pct15', 'pct16', 'pct17', 'pct18', 'pct19', 'pct2', 'pct20', 'pct21', 'pct22', 'pct23', 'pct24', 'pct25', 'pct26', 'pct27', 'pct28', 'pct29', 'pct3', 'pct30', 'pct31', 'pct32', 'pct33', 'pct34', 'pct35', 'pct36', 'pct37', 'pct38', 'pct39', 'pct4', 'pct40', 'pct41', 'pct42', 'pct43', 'pct44', 'pct45', 'pct46', 'pct47', 'pct48', 'pct49', 'pct5', 'pct50', 'pct51', 'pct52', 'pct53', 'pct54', 'pct55', 'pct56', 'pct57', 'pct58', 'pct59', 'pct6', 'pct60', 'pct61', 'pct62', 'pct63', 'pct64', 'pct65', 'pct66', 'pct67', 'pct68', 'pct69', 'pct7', 'pct70', 'pct71', 'pct72', 'pct73', 'pct74', 'pct75', 'pct76', 'pct77', 'pct78', 'pct79', 'pct8', 'pct80', 'pct81', 'pct82', 'pct83', 'pct84', 'pct85', 'pct86', 'pct87', 'pct88', 'pct89', 'pct9', 'pct90', 'pct91', 'pct92', 'pct93', 'pct94', 'pct95', 'pct96', 'pct97', 'pct98', 'pct99', 'pct99.5', 'pct99.9', 'pct99.95', 'pct99.99', 'pctstd']
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && cat > survey.py <<'EOF'
import json, h5py, remfile, numpy as np, requests, time
from concurrent.futures import ThreadPoolExecutor
assets=json.load(open('assets.json'))
P='processing/'
def one(a):
    for attempt in range(3):
        try:
            s3=requests.head(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/",allow_redirects=True).url
            f=h5py.File(remfile.File(s3),'r')
            g=f['general']; r={'path':a['path'],'asset_id':a['asset_id'],'s3':s3,'size':a['size']}
            r['subj_desc']=g['subject/description'][()].decode()
            r['weight']=g['subject/weight'][()].decode()
            r['notes']=g['notes'][()].decode(); r['stimulus']=g['stimulus'][()].decode()
            r['start']=f['session_start_time'][()].decode()
            r['img_comments']=f['acquisition/ImageSeries'].attrs.get('comments','')
            for k in ['data_36columns','raw_labchart_data','raw_sensor_data','torso_dlc','behavioral_booleans']:
                if k in f[P]:
                    m=f[P+k]; ts=list(m.values())[0]; ts=list(ts.values())[0]
                    r[k+'_desc']=m.attrs.get('description',''); r[k+'_shape']=ts['data'].shape
                    r[k+'_unit']=ts['data'].attrs.get('unit','')
                    r[k+'_rate']=float(ts['starting_time'].attrs.get('rate',np.nan))
                else: r[k+'_shape']=None
            r['modules']=list(f[P].keys())
            return r
        except Exception as e:
            err=repr(e); time.sleep(2)
    return {'path':a['path'],'error':err}
t=time.time()
with ThreadPoolExecutor(24) as ex: res=list(ex.map(one,assets))
json.dump(res,open('survey.json','w'),default=str)
print(time.time()-t, sum('error' in r for r in res))
EOF
python survey.py
```

```
Exit code 143
Command timed out after 30m 0s
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . work/bin/activate && sed -i 's/from concurrent.futures import ThreadPoolExecutor/from multiprocessing import Pool\nimport sys/; s/^with ThreadPoolExecutor(24) as ex: res=list(ex.map(one,assets))/N=int(sys.argv[1]); sel=assets[::max(1,len(assets)\/\/N)][:N]\nwith Pool(16) as ex: res=list(ex.imap(one,sel))/' survey.py && sed -i "s/^t=time.time()/if __name__=='__main__':\n  t=time.time()/" survey.py && python - <<'EOF'
s=open('survey.py').read()
head,tail=s.split("if __name__=='__main__':\n")
tail='\n'.join('  '+l.strip() for l in tail.strip().splitlines())
open('survey.py','w').write(head+"if __name__=='__main__':\n"+tail+'\n')
EOF
tail -8 survey.py; timeout 300 python survey.py 32
```

```
Wed Dec  9 06:18:22 UTC 2026
            err=repr(e); time.sleep(2)
    return {'path':a['path'],'error':err}
if __name__=='__main__':
  t=time.time()
  N=int(sys.argv[1]); sel=assets[::max(1,len(assets)//N)][:N]
  with Pool(16) as ex: res=list(ex.imap(one,sel))
  json.dump(res,open('survey.json','w'),default=str)
  print(time.time()-t, sum('error' in r for r in res))
17.277796030044556 15
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && python -c "
import json; r=json.load(open('survey.json'))
for x in r:
  if 'error' in x: print(x['path'], x['error'][:300])
  else: print(x['path'], x['subj_desc'], x['data_36columns_desc'], x['raw_labchart_data_desc'], x['data_36columns_shape'], x['raw_sensor_data_shape'], x['stimulus'][:150])
"
```

```
sub-SLR105/sub-SLR105_ses-20191129_obj-macpa_behavior+image.nwb HeadSensor|TorsoSensor|Breathing|EMG RCT|RCT|LCT|LCT RCT|RCT|RCT|RCT|LCT|LCT|LCT|LCT|breathing|torso|head [774000, 36] [38073, 18] epoch_start,epoch_end,epoch_status,pellet_loc_X,pellet_loc_Y,pellet_loc_status|nan,nan,nan,nan,nan,nan | 
sub-SLR116/sub-SLR116_ses-20210913_obj-w47raw_behavior+image.nwb HeadSensor|Breathing|EMG LVI|RVI|LDN|RDN LVI|LVI|RVI|RVI|LDN|LDN|RDN|RDN|breathing|head [774000, 36] [46524, 9] epoch_start,epoch_end,epoch_status,pellet_loc_X,pellet_loc_Y,pellet_loc_status|nan,nan,nan,nan,nan,nan | 
sub-SLR111/sub-SLR111_ses-20200209_obj-hlt52x_behavior+image.nwb HeadSensor|TorsoSensor|Breathing|EMG LCM|LSM|RCM|RSM LCM|LCM|LSM|LSM|RCM|RCM|RSM|RSM|breathing|torso|head [754000, 36] [34966, 18] epoch_start,epoch_end,epoch_status,pellet_loc_X,pellet_loc_Y,pellet_loc_status|nan,nan,nan,nan,nan,nan | 
sub-SLR096/sub-SLR096_ses-20190302_obj-19t7ioo_behavior+image.nwb HeadSensor|Breathing|EMG RCT|RSP|LSP|LCT RCT|RCT|RSP|RSP|LSP|LSP|LCT|LCT|breathing|head [594000, 36] [29824, 9] epoch_start,epoch_end,epoch_status,pellet_loc_X,pellet_loc_Y,pellet_loc_status|138,1020,0,242,80,0 | 1206,1820,0,76,247,0 | 1997,2949,0,283,254,0 | 31
sub-SLR092/sub-SLR092_ses-20181215_obj-1w9w73c_behavior+image.nwb HeadSensor|TorsoSensor|Breathing nan|nan|nan|nan breathing|torso|head [474000, 36] [23382, 18] epoch_start,epoch_end,epoch_status,pellet_loc_X,pellet_loc_Y,pellet_loc_status|144,482,0,134,332,0 | 764,1524,0,102,249,0 | 1655,1794,0,160,260,0 | 19
sub-SLR115/sub-SLR115_ses-20210305_obj-xzqtkv_behavior+image.nwb HeadSensor|Breathing|EMG RSP|LSP|RBC|LBC RSP|RSP|LSP|LSP|RBC|RBC|LBC|LBC|breathing|head [780000, 36] [93687, 9] epoch_start,epoch_end,epoch_status,pellet_loc_X,pellet_loc_Y,pellet_loc_status|nan,nan,nan,nan,nan,nan | 
sub-SLR095/sub-SLR095_ses-20190218_obj-edknru_behavior+image.nwb HeadSensor|TorsoSensor|Breathing nan|nan|nan|nan breathing|torso|head [602000, 36] [26208, 18] epoch_start,epoch_end,epoch_st
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && sed -i "s/  N=int(sys.argv\[1\]); sel=assets\[::max(1,len(assets)\/\/N)\]\[:N\]/  sel=[a for a in assets if a['path'].endswith('.nwb')]/" survey.py && timeout 900 python survey.py && python - <<'EOF'
import json, collections
r=json.load(open('survey.json'))
print(len(r), sum('error' in x for x in r))
by=collections.defaultdict(list)
for x in r: by[x['path'].split('/')[0]].append(x)
for s,xs in sorted(by.items()):
    descs=collections.Counter(x['subj_desc'] for x in xs); mus=collections.Counter(x['data_36columns_desc'] for x in xs)
    tri=sum(not x['stimulus'].split('|',1)[1].strip().startswith('nan') for x in xs)
    rates=collections.Counter(x['raw_labchart_data_rate'] for x in xs); sh=collections.Counter(x['raw_sensor_data_shape'][1] for x in xs)
    dur=sum(x['data_36columns_shape'][0] for x in xs)/2000/60
    print(s,len(xs),dict(descs),dict(mus),'trials',tri,dict(rates),dict(sh),round(dur,1),'min', xs[0]['weight'])
EOF
```

```
55.35529565811157 0
495 0
sub-SLR087 24 {'HeadSensor|TorsoSensor|Breathing': 24} {'nan|nan|nan|nan': 24} trials 24 {40000.0: 24} {15: 24} 81.2 min 268
sub-SLR089 26 {'HeadSensor|TorsoSensor|Breathing': 26} {'nan|nan|nan|nan': 26} trials 26 {40000.0: 26} {15: 26} 99.8 min 322
sub-SLR090 24 {'HeadSensor|TorsoSensor|Breathing': 24} {'nan|nan|nan|nan': 24} trials 24 {40000.0: 24} {15: 24} 95.5 min 284
sub-SLR092 26 {'HeadSensor|TorsoSensor|Breathing': 26} {'nan|nan|nan|nan': 26} trials 26 {40000.0: 26} {18: 26} 107.0 min 339
sub-SLR093 22 {'HeadSensor|TorsoSensor|Breathing': 22} {'nan|nan|nan|nan': 22} trials 22 {40000.0: 22} {18: 22} 99.3 min 425
sub-SLR094 16 {'HeadSensor|Breathing|EMG': 16} {'RSP|RSP|LSP|LSP': 16} trials 0 {20000.0: 16} {9: 16} 69.8 min 275
sub-SLR095 26 {'HeadSensor|TorsoSensor|Breathing': 26} {'nan|nan|nan|nan': 26} trials 26 {40000.0: 26} {18: 26} 119.0 min 402
sub-SLR096 17 {'HeadSensor|Breathing|EMG': 17} {'RCT|RSP|LSP|LCT': 17} trials 17 {20000.0: 17} {9: 17} 83.2 min 277
sub-SLR097 20 {'HeadSensor|Breathing|EMG': 20} {'RCT|RSP|LSP|LCT': 20} trials 20 {20000.0: 20} {9: 20} 99.2 min 293
sub-SLR099 13 {'HeadSensor|Breathing|EMG': 13} {'LVI|LNL|RNL|RDN': 13} trials 13 {20000.0: 13} {9: 13} 70.0 min 358
sub-SLR100 14 {'HeadSensor|Breathing|EMG': 14} {'LNS|LDN|RDN|RDN': 14} trials 14 {20000.0: 14} {9: 14} 76.0 min 305
sub-SLR102 15 {'HeadSensor|TorsoSensor|Breathing|EMG': 15} {'RCT|RCT|LCT|LCT': 15} trials 15 {20000.0: 15} {18: 15} 76.0 min 401
sub-SLR103 13 {'HeadSensor|TorsoSensor|Breathing|EMG': 13} {'RCT|RCT|LCT|LCT': 13} trials 13 {20000.0: 13} {18: 13} 75.3 min 342
sub-SLR105 17 {'HeadSensor|TorsoSensor|Breathing|EMG': 17} {'RCT|RCT|LCT|LCT': 17} trials 0 {20000.0: 17} {18: 17} 106.0 min 283
sub-SLR106 13 {'HeadSensor|TorsoSensor|Breathing|EMG': 13} {'RCT|RCT|LCT|LCT': 13} trials 0 {20000.0: 13} {18: 13} 80.2 min 281
sub-SLR107 13 {'HeadSensor|Breathing|EMG': 13} {'LCM|nan|nan|RCM': 13} trials 0 {20000.0: 13} {9: 13} 75.7 min 310
sub-SLR108 11
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && cat > rd.py <<'EOF'
import json, h5py, remfile, numpy as np, requests, time
r=json.load(open('survey.json'))
x=[e for e in r if 'SLR105_ses-20191127_obj-1wrdv6g' in e['path']][0]
s3=x['s3']
f=h5py.File(remfile.File(s3),'r')
d=f['processing/data_36columns/data_36columns/data_36columns/data']
off=d.id.get_offset(); n=d.shape[0]
t=time.time()
b=requests.get(s3,headers={'Range':f'bytes={off}-{off+n*36*8-1}'}).content
a=np.frombuffer(b,dtype='<f8').reshape(n,36)
print('read',time.time()-t, len(b)/1e6)
np.save('m.npy',a)
s=f['processing/raw_sensor_data/raw_sensor_data/raw_sensor_data/data'][:]; np.save('s.npy',s)
bo=f['processing/behavioral_booleans/analysis/analysis/data'][:]; np.save('b.npy',bo)
dl=f['processing/torso_dlc/torso_dlc/torso_dlc/data'][:]; np.save('dlc.npy',dl)
print(a[:3,0], a[-3:,0])
EOF
python rd.py
```

```
read 3.852167844772339 189.504
[3.     3.0005 3.001 ] [331.9985 331.999  331.9995]
Shell cwd was reset to
```

**Agent**

A direct range read gets 190 MB in 4 s, so all 495 files (94 GB) should take about 10 minutes with 4 parallel streams. Now matching the columns against each other and against the sensor file.

**Agent calls Bash**

```bash
cd $TMPDIR && . work/bin/activate && python - <<'EOF'
import numpy as np
a=np.load('m.npy'); s=np.load('s.npy'); b=np.load('b.npy')
fs=2000
t=a[:,0]
def corr(x,y): 
    m=np.isfinite(x)&np.isfinite(y); return np.corrcoef(x[m],y[m])[0,1]
# sensor at 100Hz: compare with 36col angles sampled at sensor times
ts=np.arange(len(s))/100.
for c in [8,9,10,17,18,19]:
    best=[]
    for sc in range(18):
        # interpolate 36col onto sensor times
        y=np.interp(ts, t, a[:,c]); m=(ts>t[0])&(ts<t[-1])
        best.append(corr(y[m], s[m,sc]))
    j=int(np.nanargmax(np.abs(best))); print('col',c,'-> sensor',j, round(best[j],4))
# lag between sensor pitch and 36col pitch
y=a[::20,9]; tt=t[::20]
for lag in [-3,-2,-1,-0.5,0,0.5,1,2,3]:
    z=np.interp(tt, ts+lag, s[:,10]); print('lag',lag, np.mean(np.abs(z-y)))
# derivatives
for c,name in [(8,'hy'),(9,'hp'),(10,'hr'),(17,'ty'),(18,'tp'),(19,'tr')]:
    dv=np.gradient(a[:,c])*fs
    cs=[corr(dv[::10],a[::10,k]) for k in range(36)]
    k=np.argsort(-np.abs(np.nan_to_num(cs)))[:3]; print(name, [(int(i), round(cs[i],3)) for i in k])
hty=a[:,8]-a[:,17]; dv=np.gradient(hty)*fs
cs=[corr(dv[::10],a[::10,k]) for k in range(36)]; k=np.argsort(-np.abs(np.nan_to_num(cs)))[:4]; print('head-torso yaw vel', [(int(i), round(cs[i],3)) for i in k])
for c in [11,12,13,20,21,22,35]:
    cs=[corr(a[::10,c],a[::10,k]) for k in range(36)]; k=np.argsort(-np.abs(np.nan_to_num(cs)))[1:4]; print(c,[(int(i), round(cs[i],3)) for i in k])
# integrate col 11?
for c in [11,12,13,20,21,22,35]:
    dv=np.gradient(a[:,c])*fs; cs=[corr(dv[::10],a[::10,k]) for k in range(36)]; k=np.argsort(-np.abs(np.nan_to_num(cs)))[:3]; print('d',c,[(int(i), round(cs[i],3)) for i in k])
print('hty range', hty.min(), hty.max(), hty.mean())
EOF
```

```
/tmp/claude-1001/work/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py:3037: RuntimeWarning: invalid value encountered in divide
  c /= stddev[:, None]
/tmp/claude-1001/work/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py:3038: RuntimeWarning: invalid value encountered in divide
  c /= stddev[None, :]
col 8 -> sensor 0 -0.1488
col 9 -> sensor 0 0.0949
col 10 -> sensor 2 0.344
col 17 -> sensor 0 -0.1485
col 18 -> sensor 10 -0.0852
col 19 -> sensor 0 -0.0634
lag -3 37.519415334351294
lag -2 37.772250281324645
lag -1 38.45421643480729
lag -0.5 38.61196174609915
lag 0 37.885982420836605
lag 0.5 37.45119344682528
lag 1 36.45739964876566
lag 2 31.27167249604512
lag 3 27.716152623137422
hy [(26, np.float64(1.0)), (16, np.float64(-0.931)), (32, np.float64(0.79))]
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . work/bin/activate && python - <<'EOF'
import json, h5py, remfile, numpy as np, requests
r=json.load(open('survey.json'))
def pct(x):
    f=h5py.File(remfile.File(x['s3']),'r')
    sp=f['processing/signal_percentiles/processing/processing/data'][:]
    return {s[0].decode():float(s[1]) for s in sp}, f
xs=[e for e in r if e['path'].startswith('sub-SLR105/')][:2]+[e for e in r if e['path'].startswith('sub-SLR116/')][:1]+[e for e in r if e['path'].startswith('sub-SLR087/')][:1]
p0,_=pct(xs[0]); p1,_=pct(xs[1]); print('same rat same pct:', all(np.isclose(p0[k],p1[k]) for k in p0), p0['d_27|pct75'], p1['d_27|pct75'])
for x in xs[2:]:
    p,f=pct(x); print(x['path'], sorted(set(k.split('|')[0] for k in p)))
    d=f['processing/data_36columns/data_36columns/data_36columns/data']; a=d[100000:120000]
    print(np.round(np.nanstd(a,0),3)); print(np.isnan(a).mean(0).round(2))
    print(f['processing/behavioral_booleans/analysis/analysis/data'][:].mean(0))
a=np.load('m.npy'); hty=a[:,8]-a[:,17]
print('col19 vs hty', np.corrcoef(a[:,19],hty)[0,1], 'col19 vs headyaw-? ', np.corrcoef(np.gradient(a[:,19]),np.gradient(a[:,8]))[0,1])
print('col31 vs d col19', np.corrcoef(a[::10,31], np.gradient(a[:,19])[::10])[0,1], 'col 33 vs d(hp-tp)', np.corrcoef(a[::10,33], np.gradient(a[:,9]-a[:,18])[::10]*2000)[0,1], 'col34 vs d(hr-col19)', np.corrcoef(a[::10,34], np.gradient(a[:,10]-a[:,19])[::10]*2000)[0,1])
EOF
```

```
Wed Dec  9 06:21:18 UTC 2026
same rat same pct: True 65.3543256853482 65.3543256853482
sub-SLR116/sub-SLR116_ses-20210914_obj-1emp0eg_behavior+image.nwb ['h_-27', 'h_-28', 'h_-29', 'h_27', 'h_28', 'h_29', 'h_3', 'h_4', 'h_5', 'h_6', 'x_3', 'x_4', 'x_5', 'x_6']
[2.88700e+00 1.04000e-01 3.00000e-03 2.00000e-03 9.00000e-03 1.40000e-02
 0.00000e+00 0.00000e+00 7.77310e+01 1.53210e+01 1.45460e+01 2.83000e+00
 2.43100e+00 1.97200e+00 5.07460e+01 1.01742e+02 1.45548e+02 0.00000e+00
 0.00000e+00 3.43980e+01 0.00000e+00 0.00000e+00 0.00000e+00 0.00000e+00
 0.00000e+00 0.00000e+00 1.46565e+02 1.02263e+02 1.00075e+02 0.00000e+00
 0.00000e+00 0.00000e+00 1.46565e+02 1.02263e+02 1.00075e+02 9.60000e-02]
[0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0.
 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]
[0.99922351 0.         0.        ]
sub-SLR087/sub-SLR087_ses-20180711_obj-cgo0ri_behavior+image.nwb ['d_-27', 'd_-28', 'd_-29', 'd_-30', 'd_-31', 'd_-32', 'd_-33', 'd_-34', 'd_-35', 'd_27', 'd_28', 'd_29', 'd_30', 'd_31', 'd_32', 'd_33', 'd_34', 'd_35']
[2.88700e+00 6.50000e-02 0.00000e+00 0.00000e+00 0.00000e+00 0.00000e+00
 0.00000e+00 0.00000e+00 6.87920e+01 1.04080e+01 2.20230e+01 0.00000e+00
 0.00000e+00 0.00000e+00 0.00000e+00 0.00000e+00 0.00000e+00 5.96000e+01
 7.25400e+00 3.12880e+01 0.00000e+00 0.00000e+00 0.00000e+00 0.00000e+00
 0.00000e+00 0.00000e+00 1.34185e+02 9.01050e+01 1.15019e+02 7.63010e+01
 6.71730e+01 4.74620e+01 1.31617e+02 1.18309e+02 1.17419e+02 5.90000e-02]
[0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0.
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper && grep -n -i -E "Eq \(|\(2[2-9]\)|\(3[01]\)|\(7\)|chronux|hilbert|10%|percentile|prominence|epoch|pellet|usable|deeplabcut|ellipse|0\.4 s|trialave|jackknife" 10.1016-j.cub.2023.04.008.txt | head -80; wc -c 10.1016-j.cub.2023.04.008.txt
```

```
23:We trained 33 food-restricted rats to search in the dark for food within an open circular arena of 1 m in diameter ( Figure 1A ). A 9-axis absolute orientation sensor was mounted onto the skull to measure acceleration of the head in Euclidian coordinates, the 3-dimensional angular velocity in Euler coordinates, and the absolute orientation, i.e., yaw, pitch, and roll, at 100 Hz ( Figure 1B ); these define movement in allocentric coordinates. In 17 animals, a second absolute orientation sensor was embedded subcutaneously to measure movement and orientation of the torso ( Figure 1B ). The torso sensor signals were subtracted from the head sensor signals to obtain the relative head-torso orientation and angular velocities; these define movement in egocentric coordinates. 34 The difference in sensor orientation was found to drift by less than 0.01° over the period of recording. In all animals, respiration was recorded by an implanted thermocouple in the nasal cavity that measured the cyclic change in air temperature concurrent with inhalation and expiration ( Figure 1B ). We used a Hilbert transform to locate the onsets of inspiration, which we took as the start of each breathing cycle with a phase of 0 radians. Videography was used to track the position of the animal in the arena ( Figure 1B , C ).
27:Small, regularly-sized pellets of food were individually dropped at a random location in the arena after an auditory clue ( Figure 1A ). The rats were observed to travel along approximate curvilinear arcs that spanned the entire arena as they searched for a pellet and then lapped the pellet with their tongue and swallowed. After a brief delay, the process started anew. Each rat executed rich head movements in both the horizontal (yaw) and vertical (pitch) directions in the search for food. Figure 1D shows an example measurement of head-torso movement and breathing in a trial where the animal was locomoting and sniffing with its head downward to the floor in an act desi
[... 38 more lines not kept]
```

**Agent**

I have the model equations and Methods passages. Writing the helper module now.

**Agent calls Bash**

```bash
mkdir -p entries/liao-2023; date -u
```

```
Wed Dec  9 06:22:07 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "entries/liao-2023/liao.py",
 "content": "\"\"\"Loading and per-file reduction of DANDI:000540 (Liao and Kleinfeld 2023).\n\nEach NWB file holds one recording of up to about 7 minutes. The analysis reads the processed\n36-column matrix (`processing/data_36columns`, 2 kHz), the behaviour masks\n(`processing/behavioral_booleans`), the DeepLabCut torso track (`processing/torso_dlc`, 20 Hz),\nthe per-rat signal percentiles (`processing/signal_percentiles`), the arena ellipse (the comments of\n`acquisition/ImageSeries`) and the trial epochs (`general/stimulus`). `reduce_file` turns one file\ninto small tables (sniff cycles, peaks, onset-triggered sums, multitaper cross-spectra, 20 Hz\ntracking) that the notebook pools.\n\nWhere each parameter comes from:\n\n- Column meanings of the 36-column matrix: not documented in the files. Identified in the notebook\n  (sanity section) from the values: 0 time (s), 1 breathing, 2 to 5 EMG envelopes in the order of the\n  module description, 8/9/10 head yaw/pitch/roll (deg), 17/18 torso yaw/pitch, 26/27/28 head\n  yaw/pitch/roll velocity (exact time derivatives of 8/9/10, deg/s), 32 head-torso yaw velocity\n  (derivative of 8 minus 17). An identification, checked in the notebook, not a documented fact.\n- State thresholds, foraging pitch < -16.5 deg and rearing > 43.5 deg: claims file, opening comment\n  (Figure 1F).\n- Inspiration onsets, Hilbert transform peaks and troughs, onset at the 10% rise from each trough:\n  STAR Methods, Data analysis (\"the Hilbert transform was applied on the thermocouple signal to\n  extract all the local peaks (maximal inhalation) and troughs (maximal exhalation), and the\n  inspiration onsets were defined to be the 10 % rise times from each trough\"). Increasing values\n  are inhalation (Figure 1D legend).\n- Peak rules: movement peaks height >= 75th percentile, prominence >= 0.5 SD; EMG peaks height\n  between the 90th and 99.99th percentiles, prominence >= 0.5 SD, \"calculated from all recording\n  sessions in the same rat\" (STAR Methods, Data analysis). The percentiles are read from the file's\n  `signal_percentiles`, which are the same in every file of a rat (checked in the notebook).\n- Multitaper: 4 s non-overlapping segments, half-bandwidth 1 Hz with 7 tapers or 2 Hz with 15\n  tapers (Figure 2C, 5B legends; claims file, opening comment C). Signals are reduced to 200 Hz\n  before the transform (a standard choice; every frequency analysed is below 30 Hz). The segment\n  mean is removed (a standard choice).\n- Onset-triggered windows of +-0.15 s at 1 kHz: a plotting choice (claims file, fig2d criterion:\n  \"plus and minus one sniff cycle\").\n- Rearing epochs shorter than 0.4 s flagged (Figure 2D legend).\n- Video frame k is taken to be at k/20 s on the clock of the raw LabChart record, whose first\n  sample is 0 s (the 36-column time starts at 3 s). An assumption; the notebook checks it with a\n  lagged correlation of DLC speed and head angular speed.\n\"\"\"\nimport json\nimport re\n\nimport h5py\nimport numpy as np\nimport remfile\nimport requests\nfrom scipy.signal import find_peaks, hilbert, resample_poly, butter, sosfiltfilt\nfrom scipy.signal.windows import dpss\n\nDANDISET = \"000540\"\nVERSION = \"0.230515.0530\"\nAPI = \"https://api.dandiarchive.org/api\"\nFS = 2000.0\nFORAGE, REAR = -16.5, 43.5\nP = \"processing/\"\nM36 = P + \"data_36columns/data_36columns/data_36columns/data\"\nBOOL = P + \"behavioral_booleans/analysis/analysis/data\"\nDLC = P + \"torso_dlc/torso_dlc/torso_dlc/data\"\nPCT = P + \"signal_percentiles/processing/processing/data\"\nFMAX = 30.0  # highest frequency kept from the spectra (Hz)\nFD = 200.0  # rate of the signals entering the spectra (Hz)\nSEG = 4.0  # segment length (s)\n\n\ndef list_assets():\n    \"\"\"Every asset of the pinned version, as (path, asset_id, size).\"\"\"\n    url = f\"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000\"\n    out = []\n    while url:\n        r = requests.get(url, timeout=60).json()\n        out += [(a[\"path\"], a[\"asset_id\"], a[\"size\"]) for a in r[\"results\"]]\n        url = r[\"next\"]\n    return out\n\n\ndef s3_url(asset_id):\n    return requests.head(f\"{API}/assets/{asset_id}/download/\", allow_redirects=True, timeout=60).url\n\n\ndef open_nwb(asset_id):\n    url = s3_url(asset_id)\n    return h5py.File(remfile.File(url), \"r\"), url\n\n\ndef _s(x):\n    return x.decode() if isinstance(x, bytes) else str(x)\n\n\ndef read_meta(path, asset_id):\n    \"\"\"Metadata and array shapes of one file (no bulk data).\"\"\"\n    f, url = open_nwb(asset_id)\n    g = f[\"general\"]\n    m = dict(path=path, asset_id=asset_id, subject=_s(g[\"subject/subject_id\"][()]),\n             subj_desc=_s(g[\"subject/description\"][()]), weight=_s(g[\"subject/weight\"][()]),\n             sex=_s(g[\"subject/sex\"][()]), start=_s(f[\"session_start_time\"][()]),\n             notes=_s(g[\"notes\"][()]), stimulus=_s(g[\"stimulus\"][()]),\n             img_comments=_s(f[\"acquisition/ImageSeries\"].attrs.get(\"comments\", \"\")),\n             emg_desc=_s(f[P + \"data_36columns\"].attrs[\"description\"]),\n             raw_desc=_s(f[P + \"raw_labchart_data\"].attrs[\"description\"]),\n             n36=f[M36].shape[0], raw_rate=float(f[P + \"raw_labchart_data/raw_labchart_data/raw_labchart_data/starting_time\"].attrs[\"rate\"]),\n             n_raw=f[P + \"raw_labchart_data/raw_labchart_data/raw_labchart_data/data\"].shape[0],\n             sensor_cols=f[P + \"raw_sensor_data/raw_sensor_data/raw_sensor_data/data\"].shape[1],\n             n_dlc=f[DLC].shape[0])\n    m[\"t0_36\"], m[\"t1_36\"] = float(f[M36][0, 0]), float(f[M36][-1, 0])\n    return m\n\n\ndef read_matrix(f, url):\n    \"\"\"The 36-column matrix, read in one HTTP range request (it is stored contiguous, uncompressed).\"\"\"\n    d = f[M36]\n    off, n = d.id.get_offset(), d.shape[0]\n    assert d.chunks is None and d.compression is None\n    b = requests.get(url, headers={\"Range\": f\"bytes={off}-{off + n * 36 * 8 - 1}\"}, timeout=600).content\n    return np.frombuffer(b, dtype=\"<f8\").reshape(n, 36)\n\n\ndef parse_ellipse(comments):\n    v = dict(re.findall(r\"(\\w+):([-\\d.eE]+)\", comments))\n    return {k: float(x) for k, x in v.items()}\n\n\ndef parse_trials(stimulus):\n    \"\"\"Trial epochs (video frames) from general/stimulus; rows with -1 or nan are left out.\"\"\"\n    rows = [r.strip() for r in stimulus.split(\"|\")[1:] if r.strip()]\n    out = []\n    for r in rows:\n        v = [float(x) for x in r.split(\",\")]\n        if len(v) >= 2 and np.isfinite(v[0]) and np.isfinite(v[1]) and v[0] >= 0 and v[1] > v[0]:\n            out.append(v)\n    return out\n\n\ndef parse_unusable(notes):\n    \"\"\"(start_frame, end_frame) of the 'Unusable Behavior' annotations in general/notes.\"\"\"\n    return [(int(a), int(b)) for a, b in re.findall(r\"Unusable Behavior,(\\d+),(\\d+)\", notes)]\n\n\ndef percentiles(f):\n    sp = f[PCT][:]\n    return {_s(a): float(_s(b)) for a, b in sp}\n\n\ndef onsets_from_breathing(b):\n    \"\"\"Inspiration onsets: troughs and peaks from the Hilbert phase, onset at the 10% rise from each\n    trough to the next peak (STAR Methods, Data analysis). Returns onset and peak sample indices.\"\"\"\n    x = b - np.mean(b)\n    ph = np.angle(hilbert(x))\n    trough = np.where((ph[:-1] > 2) & (ph[1:] < -2))[0] + 1  # phase wraps at the minimum\n    peak = np.where((ph[:-1] < 0) & (ph[1:] >= 0))[0] + 1\n    ons, pks = [], []\n    j = 0\n    for i in range(len(trough) - 1):\n        t0, t1 = trough[i], trough[i + 1]\n        while j < len(peak) and peak[j] <= t0:\n            j += 1\n        if j >= len(peak) or peak[j] >= t1:\n            continue\n        p = peak[j]\n        lo = t0 + np.argmin(x[t0:p + 1])\n        hi = lo + np.argmax(x[lo:p + 1])\n        if hi <= lo:\n            continue\n        th = x[lo] + 0.1 * (x[hi] - x[lo])\n        k = lo + np.argmax(x[lo:hi + 1] >= th)\n        ons.append(k)\n        pks.append(hi)\n    return np.array(ons, int), np.array(pks, int)\n\n\ndef state_of(p):\n    \"\"\"0 foraging, 1 between, 2 rearing, by head pitch (deg).\"\"\"\n    return np.where(p < FORAGE, 0, np.where(p > REAR, 2, 1))\n\n\ndef _tapers(nw, k, n):\n    return dpss(n, nw, k)\n\n\nTAP = {1: _tapers(4, 7, int(SEG * FD)), 2: _tapers(8, 15, int(SEG * FD))}\nFREQ = np.fft.rfftfreq(int(SEG * FD), 1 / FD)\nKF = FREQ <= FMAX\n\n\ndef mt_fft(seg, w):\n    \"\"\"Multitaper Fourier transforms of one segment (tapers x freqs), mean removed.\"\"\"\n    x = seg - seg.mean()\n    return np.fft.rfft(TAP[w] * x[None, :], axis=1)[:, KF]\n\n\ndef reduce_file(rec):\n    \"\"\"Reduce one file to the tables the notebook pools. `rec` holds path, asset_id, emg_desc,\n    stimulus, notes, img_comments (from read_meta).\"\"\"\n    f, url = open_nwb(rec[\"asset_id\"])\n    a = read_matrix(f, url)\n    bo = f[BOOL][:]\n    dlc = f[DLC][:]\n    pct = percentiles(f)\n    f.close()\n    n = a.shape[0]\n    t = a[:, 0]\n    usable = bo[:, 0] == 1\n    has_torso = bool(bo[:, 1].any())\n    pitch = a[:, 9]\n    st = state_of(pitch)\n    hty = a[:, 8] - a[:, 17]\n    hty_c = hty - (hty[bo[:, 1] == 1].mean() if has_torso else 0.0)  # mean over the recording set to zero (Methods)\n    out = dict(path=rec[\"path\"], n=n, t0=float(t[0]), has_torso=has_torso,\n               usable_frac=float(usable.mean()), torso_frac=float(bo[:, 1].mean()))\n    # 100 Hz decimated pitch and head-torso yaw for the distributions (every 20th sample)\n    sl = slice(0, n, 20)\n    out[\"pitch100\"] = pitch[sl].astype(np.float32)\n    out[\"usable100\"] = usable[sl]\n    out[\"hty100\"] = hty[sl].astype(np.float32) if has_torso else None\n    out[\"torso100\"] = (bo[sl, 1] == 1)\n    # rearing epochs shorter than 0.4 s (Figure 2D legend)\n    rear = st == 2\n    short = np.zeros(n, bool)\n    d = np.diff(np.r_[0, rear.astype(np.int8), 0])\n    for s0, s1 in zip(np.where(d == 1)[0], np.where(d == -1)[0]):\n        if (s1 - s0) / FS < 0.4:\n            short[s0:s1] = True\n    # breathing cycles\n    ons, pks = onsets_from_breathing(a[:, 1])\n    cyc = []\n    cs_us = np.r_[0, np.cumsum(~usable)]\n    for i in range(len(ons) - 1):\n        o0, o1 = ons[i], ons[i + 1]\n        seg = pitch[o0:o1]\n        cyc.append((o0, o1, FS / (o1 - o0), (pks[i] - o0) / (o1 - o0), pitch[o0], seg.mean(), seg.min(), seg.max(),\n                    cs_us[o1] - cs_us[o0] == 0, short[o0], bo[o0, 1] == 1))\n    cyc = np.array(cyc, dtype=[(\"on\", int), (\"off\", int), (\"freq\", float), (\"insp\", float), (\"p_on\", float),\n                               (\"p_mean\", float), (\"p_min\", float), (\"p_max\", float), (\"usable\", bool),\n                               (\"short_rear\", bool), (\"torso\", bool)])\n    out[\"t_on\"] = t[cyc[\"on\"]] if len(cyc) else np.array([])\n    out[\"cycles\"] = cyc\n    # cycle index and phase of every sample\n    cidx = np.full(n, -1)\n    phase = np.full(n, np.nan)\n    for i, c in enumerate(cyc):\n        cidx[c[\"on\"]:c[\"off\"]] = i\n        phase[c[\"on\"]:c[\"off\"]] = 2 * np.pi * np.arange(c[\"off\"] - c[\"on\"]) / (c[\"off\"] - c[\"on\"])\n    # EMG channels\n    names = rec[\"emg_desc\"].split(\"|\")\n    emg = [(k, nm) for k, nm in enumerate(names) if nm != \"nan\" and np.nanstd(a[:, 2 + k]) > 0]\n    out[\"emg\"] = [nm for _, nm in emg]\n    pref = \"d_\" if has_torso else \"h_\"\n    if not any(key.startswith(pref) for key in pct):\n        pref = \"h_\" if pref == \"d_\" else \"d_\"\n\n    def pk(name, sig, lo_pct, hi_pct=None):\n        h = pct.get(f\"{name}|pct{lo_pct}\")\n        sd = pct.get(f\"{name}|pctstd\")\n        if h is None or sd is None:\n            return np.array([], int)\n        hgt = (h, pct[f\"{name}|pct{hi_pct}\"]) if hi_pct else h\n        return find_peaks(sig, height=hgt, prominence=0.5 * sd)[0]\n\n    # movement peaks (col 26 head yaw velocity = 1-based 27; col 32 head-torso = 33)\n    peaks = []\n    for kind, col in ((\"allo\", 26), (\"ego\", 32)):\n        if kind == \"ego\" and not has_torso:\n            continue\n        for sgn in (1, -1):\n            name = f\"{pref}{'-' if sgn < 0 else ''}{col + 1}\"\n            ix = pk(name, sgn * a[:, col], 75)\n            for i in ix:\n                peaks.append((kind, sgn, i, a[i, col], cidx[i], phase[i], pitch[i], st[i], usable[i], hty_c[i] if has_torso else np.nan))\n    pkdt = [(\"kind\", \"U4\"), (\"sign\", int), (\"i\", int), (\"v\", float), (\"cyc\", int), (\"phase\", float), (\"pitch\", float),\n            (\"state\", int), (\"usable\", bool), (\"hty\", float)]\n    out[\"move_peaks\"] = np.array(peaks, dtype=pkdt)\n    epk = []\n    for k, nm in emg:\n        ix = pk(f\"x_{k + 3}\", a[:, 2 + k], 90, 99.99)\n        for i in ix:\n            epk.append((nm, k, i, cidx[i], phase[i], st[i], usable[i]))\n    out[\"emg_peaks\"] = np.array(epk, dtype=[(\"muscle\", \"U4\"), (\"ch\", int), (\"i\", int), (\"cyc\", int), (\"phase\", float),\n                                            (\"state\", int), (\"usable\", bool)])\n    # onset-triggered sums (+-0.15 s at 1 kHz), cycles of 4 to 14 Hz\n    W = 300\n    good = (cyc[\"freq\"] >= 4) & (cyc[\"freq\"] <= 14) & cyc[\"usable\"] if len(cyc) else np.array([], bool)\n    on = cyc[\"on\"][good] if len(cyc) else np.array([], int)\n    keep = (on - W >= 0) & (on + W < n)\n    on = on[keep]\n    cs = cyc[good][keep] if len(cyc) else cyc\n    slow = {}\n    sos5 = butter(3, 5, \"low\", fs=FS, output=\"sos\")\n    sigs = {\"allo_yaw\": a[:, 26], \"pitch_v\": a[:, 27], \"roll_v\": a[:, 28], \"breath\": a[:, 1]}\n    if has_torso:\n        sigs[\"ego_yaw\"] = a[:, 32]\n    for k, nm in emg:\n        sigs[f\"emg{k}\"] = a[:, 2 + k]\n    for key in (\"allo_yaw\", \"ego_yaw\"):\n        if key in sigs:\n            slow[key] = sosfiltfilt(sos5, sigs[key])\n    idx = on[:, None] + np.arange(-W, W + 1, 2)[None, :]\n    trig = {}\n    for key, sig in sigs.items():\n        X = sig[idx]\n        variants = {\"all\": X}\n        if key in slow:\n            variants[\"cw_sample\"] = np.maximum(X, 0)\n            variants[\"ccw_sample\"] = np.minimum(X, 0)\n            sgn = slow[key][on]\n            variants[\"cw_slow\"] = np.where((sgn > 0)[:, None], X, np.nan)\n            variants[\"ccw_slow\"] = np.where((sgn < 0)[:, None], X, np.nan)\n        for vname, V in variants.items():\n            for rd, stv in ((\"b\", state_of(cs[\"p_on\"])), (\"a\", np.where(cs[\"p_max\"] < FORAGE, 0, np.where(cs[\"p_min\"] > REAR, 2, 1)))):\n                for s in (0, 1, 2):\n                    m = stv == s\n                    if s == 2:\n                        m = m & ~cs[\"short_rear\"]\n                    Vm = V[m]\n                    okc = np.isfinite(Vm).all(1)\n                    Vm = Vm[okc]\n                    trig[(key, vname, rd, s)] = (Vm.sum(0), (Vm ** 2).sum(0), len(Vm))\n    out[\"trig\"] = trig\n    # spectra at 200 Hz, 4 s segments\n    dsig = {\"breath\": a[:, 1], \"allo_yaw\": a[:, 26], \"pitch_v\": a[:, 27], \"roll_v\": a[:, 28]}\n    if has_torso:\n        dsig[\"ego_yaw\"] = a[:, 32]\n    for k, nm in emg:\n        dsig[f\"emg{k}\"] = a[:, 2 + k]\n    pp = np.zeros(n)\n    pp[ons] = 1.0\n    D = {k: resample_poly(v, 1, 10) for k, v in dsig.items()}\n    D[\"breath_pp\"] = pp.reshape(-1)[: (n // 10) * 10].reshape(-1, 10).sum(1)\n    L = int(SEG * FD)\n    nseg = min(len(v) for v in D.values()) // L\n    pitch_d = pitch[: nseg * L * 10].reshape(nseg, L * 10)\n    us_d = usable[: nseg * L * 10].reshape(nseg, L * 10).all(1)\n    seg_state_a = np.where(pitch_d.max(1) < FORAGE, 0, np.where(pitch_d.min(1) > REAR, 2, 1))\n    seg_state_c = state_of(pitch_d.mean(1))\n    pairs = [(\"breath\", \"ego_yaw\", 2), (\"breath_pp\", \"ego_yaw\", 2), (\"breath\", \"pitch_v\", 2), (\"breath_pp\", \"pitch_v\", 2),\n             (\"breath\", \"roll_v\", 2), (\"breath\", \"ego_yaw\", 1), (\"breath\", \"allo_yaw\", 2)]\n    for k, _ in emg:\n        pairs += [(\"breath\", f\"emg{k}\", 1), (\"breath_pp\", f\"emg{k}\", 1), (f\"emg{k}\", \"allo_yaw\", 1), (f\"emg{k}\", \"ego_yaw\", 1)]\n    for i1 in range(len(emg)):\n        for i2 in range(i1 + 1, len(emg)):\n            pairs.append((f\"emg{emg[i1][0]}\", f\"emg{emg[i2][0]}\", 2))\n    pairs = [p for p in pairs if p[0] in D and p[1] in D]\n    spec = {}\n    for s in range(nseg):\n        if not us_d[s]:\n            continue\n        J = {}\n        for x1, x2, w in pairs:\n            for x in (x1, x2):\n                if (x, w) not in J:\n                    J[(x, w)] = mt_fft(D[x][s * L:(s + 1) * L], w)\n            J1, J2 = J[(x1, w)], J[(x2, w)]\n            s12 = (np.conj(J1) * J2).mean(0)\n            s11 = (np.abs(J1) ** 2).mean(0)\n            s22 = (np.abs(J2) ** 2).mean(0)\n            for rd, sst in ((\"a\", seg_state_a[s]), (\"c\", seg_state_c[s])):\n                key = (x1, x2, w, rd, int(sst))\n                if key not in spec:\n                    spec[key] = [np.zeros(KF.sum(), complex), np.zeros(KF.sum()), np.zeros(KF.sum()), 0]\n                e = spec[key]\n                e[0] += s12; e[1] += s11; e[2] += s22; e[3] += 1\n    out[\"spec\"] = spec\n    # bilateral cross-correlation of left and right envelopes of the same muscle, foraging segments (reading a)\n    xc = {}\n    lags = np.arange(-100, 101)  # +-0.5 s at 200 Hz\n    side = {}\n    for k, nm in emg:\n        side.setdefault(nm[1:], {}).setdefault(nm[0], k)\n    for mus, sides in side.items():\n        if \"L\" in sides and \"R\" in sides:\n            xl, xr = D[f\"emg{sides['L']}\"], D[f\"emg{sides['R']}\"]\n            acc_p, acc_p2, acc_c, cnt = np.zeros(len(lags)), np.zeros(len(lags)), np.zeros(len(lags)), 0\n            for s in range(nseg):\n                if not us_d[s] or seg_state_a[s] != 0:\n                    continue\n                l = xl[s * L:(s + 1) * L] - xl[s * L:(s + 1) * L].mean()\n                r = xr[s * L:(s + 1) * L] - xr[s * L:(s + 1) * L].mean()\n                full = np.correlate(l, r, \"full\")[L - 1 - 100:L + 100] / L\n                p = full / (l.std() * r.std() + 1e-30)\n                acc_p += p; acc_p2 += p ** 2; acc_c += full; cnt += 1\n            xc[mus] = (acc_p, acc_p2, acc_c, cnt)\n    out[\"xcorr\"] = xc\n    # envelope averages around head yaw peaks, normalised (median 0, 10-90 range 1; Figure S2D legend)\n    ipsi = {}\n    mp = out[\"move_peaks\"]\n    for kind in (\"allo\", \"ego\"):\n        sel = mp[(mp[\"kind\"] == kind) & mp[\"usable\"]]\n        for k, nm in emg:\n            e = a[:, 2 + k]\n            q10, q50, q90 = np.percentile(e, [10, 50, 90])\n            en = (e - q50) / (q90 - q10)\n            for sgn in (1, -1):\n                ii = sel[\"i\"][(sel[\"sign\"] == sgn)]\n                ii = ii[(ii - 400 >= 0) & (ii + 400 < n)]\n                if len(ii) == 0:\n                    continue\n                X = en[ii[:, None] + np.arange(-400, 401, 4)[None, :]]\n                ipsi[(kind, nm, sgn)] = (X.sum(0), (X ** 2).sum(0), len(X))\n    out[\"ipsi\"] = ipsi\n    # 20 Hz tracking: frame k at k/20 s on the LabChart clock (assumption; checked in the notebook)\n    fr = dlc[:, 0]\n    tf = fr / 20.0\n    ii = np.round((tf - t[0]) * FS).astype(int)\n    inside = (ii >= 0) & (ii < n)\n    trk = np.full((len(fr), 6), np.nan)  # x, y, pitch, usable, head angular speed, state\n    trk[:, 0], trk[:, 1] = dlc[:, 1], dlc[:, 2]\n    trk[inside, 2] = pitch[ii[inside]]\n    trk[inside, 3] = usable[ii[inside]]\n    hspeed = np.sqrt(a[:, 26] ** 2 + a[:, 27] ** 2 + a[:, 28] ** 2)\n    trk[inside, 4] = hspeed[ii[inside]]\n    trk[inside, 5] = st[ii[inside]]\n    out[\"track\"] = trk\n    out[\"frames\"] = fr\n    out[\"track_like\"] = dlc[:, 3]\n    # tracking at each movement peak (frame nearest the peak)\n    fpk = np.round((t[mp[\"i\"]]) * 20).astype(int) if len(mp) else np.array([], int)\n    out[\"peak_frame\"] = fpk\n    return out\n"
}
```

```
File created successfully at: entries/liao-2023/liao.py (file state is current in your context — no need to Read it back)
```

**Agent**

Testing the reduction on one file for time and memory.

**Agent calls Bash**

```bash
cd entries/liao-2023 && . $TMPDIR/work/bin/activate && python - <<'EOF'
import json, time, resource, numpy as np, sys, os
sys.path.insert(0,'.')
import liao
r=json.load(open(os.environ['TMPDIR']+'/survey.json'))
x=[e for e in r if 'SLR105_ses-20191127_obj-1wrdv6g' in e['path']][0]
x['emg_desc']=x['data_36columns_desc']
t=time.time(); o=liao.reduce_file(x); print('time',time.time()-t, 'maxrss MB', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e3)
c=o['cycles']; print(len(c), np.percentile(c['freq'],[5,25,50,75,95]), np.mean(c['usable']), np.mean(c['insp']))
print('state at onset', np.bincount(liao.state_of(c['p_on']),minlength=3))
mp=o['move_peaks']; print(len(mp), np.unique(mp['kind'],return_counts=True), np.unique(mp['sign'],return_counts=True))
ep=o['emg_peaks']; print(len(ep), np.unique(ep['muscle'],return_counts=True))
print(len(o['spec']), list(o['spec'])[:5])
k=('breath','ego_yaw',2,'a',0); S=o['spec'][k]; C=np.abs(S[0])/np.sqrt(S[1]*S[2]); f=liao.FREQ[liao.KF]
print('nseg',S[3]); print(np.round(C[::4],2)); print(f[::4])
k=('breath','emg0',1,'a',0); S=o['spec'][k]; C=np.abs(S[0])/np.sqrt(S[1]*S[2]); print(np.round(C[::4],2))
import pickle; print('pickle MB', len(pickle.dumps(o))/1e6)
tr=o['trig'][('ego_yaw','all','b',0)]; print(tr[2], np.round(tr[0][::15]/tr[2],1))
print(o['xcorr'].keys())
EOF
```

```
time 6.914835691452026 maxrss MB 550.844
2602 [ 3.90625     7.54716981  9.52380952 10.86956522 12.5       ] 0.8055342044581092 0.3461698088805604
state at onset [1762  599  241]
5316 (array(['allo', 'ego'], dtype='<U4'), array([2395, 2921])) (array([-1,  1]), array([2599, 2717]))
7046 (array(['LCT', 'RCT'], dtype='<U4'), array([2965, 4081]))
145 [('breath', 'ego_yaw', 2, 'a', 1), ('breath', 'ego_yaw', 2, 'c', 1), ('breath_pp', 'ego_yaw', 2, 'a', 1), ('breath_pp', 'ego_yaw', 2, 'c', 1), ('breath', 'pitch_v', 2, 'a', 1)]
nseg 2
[0.35 0.37 0.31 0.37 0.33 0.36 0.26 0.44 0.24 0.3  0.23 0.14 0.19 0.09
 0.06 0.21 0.27 0.08 0.12 0.24 0.23 0.27 0.07 0.19 0.16 0.32 0.18 0.26
 0.24 0.16 0.28]
[ 0.  1.  2.  3.  4.  5.  6.  7.  8.  9. 10. 11. 12. 13. 14. 15. 16. 17.
 18. 19. 20. 21. 22. 23. 24. 25. 26. 27. 28. 29. 30.]
[0.24 0.33 0.14 0.19 0.18 0.29 0.15 0.37 0.16 0.33 0.47 0.41 0.41 0.52
 0.19 0.15 0.23 0.26 0.15 0.23 0.18 0.11 0.29 0.23 0.19 0.19 0.26 0.27
 0.34 0.16 0.05]
pickle MB 2.939895
1345 [ 2.2 -2.6 -3.1  2.2 10.8  9.9  1.2 -7.1 -7.   0.8  4.8  4.3 -0.6 -8.8
 -8.7 -4.  -2.7  1.3  2.7 -0.9 -4.9]
dict_keys(['CT'])
```

**Agent calls Bash**

```bash
. $TMPDIR/work/bin/activate && python - <<'EOF'
import json, numpy as np, sys, os
sys.path.insert(0,'.')
import liao
r=json.load(open(os.environ['TMPDIR']+'/survey.json'))
x=[e for e in r if 'SLR105_ses-20191127_obj-1wrdv6g' in e['path']][0]; x['emg_desc']=x['data_36columns_desc']
o=liao.reduce_file(x)
f=liao.FREQ[liao.KF]
for k in [('breath','ego_yaw',2,'c',0),('breath','ego_yaw',2,'c',2),('breath','emg0',1,'c',0),('breath','emg2',1,'c',0),('breath_pp','ego_yaw',2,'c',0)]:
    S=o['spec'].get(k); 
    if S is None: print(k,'none'); continue
    C=np.abs(S[0])/np.sqrt(S[1]*S[2]); print(k,'nseg',S[3]); print(np.round(C[::4],2))
print('usable frac', o['usable_frac'])
EOF
```

```
('breath', 'ego_yaw', 2, 'c', 0) nseg 25
[0.23 0.19 0.16 0.16 0.15 0.16 0.09 0.02 0.1  0.14 0.12 0.1  0.07 0.06
 0.12 0.1  0.08 0.05 0.05 0.07 0.04 0.03 0.05 0.07 0.04 0.07 0.03 0.03
 0.1  0.06 0.03]
('breath', 'ego_yaw', 2, 'c', 2) nseg 4
[0.01 0.12 0.09 0.01 0.07 0.14 0.22 0.26 0.31 0.37 0.33 0.26 0.1  0.12
 0.18 0.15 0.23 0.27 0.31 0.14 0.21 0.25 0.05 0.17 0.21 0.14 0.07 0.04
 0.1  0.17 0.19]
('breath', 'emg0', 1, 'c', 0) nseg 25
[0.02 0.13 0.06 0.07 0.13 0.13 0.09 0.11 0.16 0.26 0.33 0.3  0.29 0.33
 0.15 0.12 0.08 0.17 0.16 0.11 0.09 0.05 0.06 0.04 0.07 0.04 0.04 0.04
 0.08 0.07 0.07]
('breath', 'emg2', 1, 'c', 0) nseg 25
[0.01 0.13 0.16 0.06 0.1  0.12 0.15 0.05 0.06 0.21 0.33 0.32 0.31 0.2
 0.09 0.07 0.11 0.06 0.08 0.05 0.05 0.06 0.16 0.1  0.04 0.03 0.12 0.08
 0.07 0.09 0.04]
('breath_pp', 'ego_yaw', 2, 'c', 0) nseg 25
[0.08 0.11 0.11 0.12 0.14 0.13 0.09 0.02 0.1  0.14 0.11 0.1  0.09 0.08
 0.13 0.08 0.03 0.01 0.04 0.06 0.05 0.05 0.04 0.03 0.03 0.07 0.1  0.02
 0.02 0.05 0.03]
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; . $TMPDIR/work/bin/activate && cat > $TMPDIR/runall.py <<'EOF'
import json, os, sys, time, pickle
from multiprocessing import Pool
sys.path.insert(0,'entries/liao-2023')
import liao
T=os.environ['TMPDIR']
r=[e for e in json.load(open(T+'/survey.json'))]
for e in r: e['emg_desc']=e['data_36columns_desc']
os.makedirs(T+'/red',exist_ok=True)
def go(e):
    fn=T+'/red/'+e['path'].replace('/','__')+'.pkl'
    if os.path.exists(fn): return 0
    for k in range(3):
        try:
            o=liao.reduce_file(e); pickle.dump(o,open(fn,'wb')); return 0
        except Exception as ex: err=repr(ex); time.sleep(3)
    print('FAIL',e['path'],err,flush=True); return 1
if __name__=='__main__':
    t=time.time()
    with Pool(4,maxtasksperchild=5) as p:
        fails=sum(p.imap_unordered(go,r))
    print('done',time.time()-t,'fails',fails)
EOF
timeout 2400 python $TMPDIR/runall.py; date -u
```

```
Wed Dec  9 06:24:03 UTC 2026
FAIL sub-SLR116/sub-SLR116_ses-20210914_obj-1emp0eg_behavior+image.nwb KeyError('Unable to synchronously open object (component not found)')
FAIL sub-SLR116/sub-SLR116_ses-20210911_obj-80vule_behavior+image.nwb KeyError('Unable to synchronously open object (component not found)')
FAIL sub-SLR116/sub-SLR116_ses-20210911_obj-1p2osyl_behavior+image.nwb KeyError('Unable to synchronously open object (component not found)')
FAIL sub-SLR116/sub-SLR116_ses-20210909_obj-bfp412_behavior+image.nwb KeyError('Unable to synchronously open object (component not found)')
FAIL sub-SLR116/sub-SLR116_ses-20210909_obj-14yxygr_behavior+image.nwb KeyError('Unable to synchronously open object (component not found)')
FAIL sub-SLR116/sub-SLR116_ses-20210909_obj-dtq198_behavior+image.nwb KeyError('Unable to synchronously open object (component not found)')
FAIL sub-SLR116/sub-SLR116_ses-20210914_obj-11btoco_behavior+image.nwb KeyError('Unable to synchronously open object (component not found)')
FAIL sub-SLR116/sub-SLR116_ses-20210913_obj-4iqcuh_behavior+image.nwb KeyError('Unable to synchronously open object (component not found)')
FAIL sub-SLR116/sub-SLR116_ses-20210914_obj-za6q4l_behavior+image.nwb KeyError('Unable to synchronously open object (component not found)')
FAIL sub-SLR116/sub-SLR116_ses-20210911_obj-1gvsenh_behavior+image.nwb KeyError('Unable to synchronously open object (component not found)')
FAIL sub-SLR116/sub-SLR116_ses-20210911_obj-uhqsy8_behavior+image.nwb KeyError('Unable to synchronously open object (component not found)')
FAIL sub-SLR124/sub-SLR124_ses-20220302_obj-50qg12_behavior+image.nwb KeyError('Unable to synchronously open object (component not found)')
FAIL sub-SLR116/sub-SLR116_ses-20210913_obj-w47raw_behavior+image.nwb KeyError('Unable to synchronously open object (component not found)')
FAIL sub-SLR124/sub-SLR124_ses-20220303_obj-1s71z1p_behavior+image.nwb KeyError('Unable to synchronously open object (component not found)')
FAIL 
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
s=open('liao.py').read()
s=s.replace('    dlc = f[DLC][:]\n','    dlc = f[DLC][:] if DLC in f else None\n')
s=s.replace('''    # 20 Hz tracking: frame k at k/20 s on the LabChart clock (assumption; checked in the notebook)
    fr = dlc[:, 0]''','''    # 20 Hz tracking: frame k at k/20 s on the LabChart clock (assumption; checked in the notebook)
    if dlc is None:
        out["track"] = None
        return out
    fr = dlc[:, 0]''')
open('liao.py','w').write(s)
EOF
grep -n "dlc is None" liao.py; date -u; . $TMPDIR/work/bin/activate && sed -i 's/Pool(4,maxtasksperchild=5)/Pool(8,maxtasksperchild=5)/' $TMPDIR/runall.py && timeout 1800 python $TMPDIR/runall.py; date -u
```

```
399:    if dlc is None:
Wed Dec  9 06:54:21 UTC 2026
done 192.41258597373962 fails 0
Wed Dec  9 06:57:34 UTC 2026
```

**Agent calls Bash**

```bash
cat >> liao.py <<'EOF'


def _meta_safe(pa):
    path, aid = pa
    for _ in range(3):
        try:
            return read_meta(path, aid)
        except Exception as e:  # network errors are retried, then raised
            err = e
    raise err


def _reduce_safe(rec):
    for _ in range(3):
        try:
            return reduce_file(rec)
        except (OSError, requests.RequestException) as e:
            err = e
    raise err


def read_all_meta(procs=16):
    """Metadata of every NWB file of the pinned version (one process per file, h5py is not thread-safe)."""
    from multiprocessing import Pool
    nwb = [(p, a) for p, a, _ in list_assets() if p.endswith(".nwb")]
    with Pool(procs) as pool:
        return pool.map(_meta_safe, nwb)


def reduce_all(metas, procs=8):
    """reduce_file over all files, 8 processes (about 0.6 GB of memory each)."""
    from multiprocessing import Pool
    with Pool(procs, maxtasksperchild=5) as pool:
        return pool.map(_reduce_safe, metas, chunksize=1)
EOF
date -u
```

```
Wed Dec  9 06:57:57 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/work/bin/activate && cd $TMPDIR && timeout 600 python -c "
import sys, pickle, time; sys.path.insert(0,'entries/liao-2023')
import liao
if __name__=='__main__':
    t=time.time(); m=liao.read_all_meta(); print(len(m), time.time()-t); pickle.dump(m,open('metas.pkl','wb'))
"
```

```
Exit code 1
multiprocessing.pool.RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/pool.py", line 125, in worker
    result = (True, func(*args, **kwds))
                    ~~~~^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/pool.py", line 48, in mapstar
    return list(map(*args))
  File "entries/liao-2023/liao.py", line 429, in _meta_safe
    raise err
  File "entries/liao-2023/liao.py", line 426, in _meta_safe
    return read_meta(path, aid)
  File "entries/liao-2023/liao.py", line 103, in read_meta
    n_dlc=f[DLC].shape[0])
          ~^^^^^
  File "/tmp/claude-1001/work/lib/python3.13/site-packages/h5py/_hl/group.py", line 407, in __getitem__
    return self._get(name)
           ~~~~~~~~~^^^^^^
  File "h5py/_objects.pyx", line 54, in h5py._objects.with_phil.wrapper
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/             n_dlc=f\[DLC\].shape\[0\])/             n_dlc=f[DLC].shape[0] if DLC in f else 0)/' liao.py && . $TMPDIR/work/bin/activate && cd $TMPDIR && timeout 600 python -c "
import sys, pickle, time; sys.path.insert(0,'entries/liao-2023')
import liao
if __name__=='__main__':
    t=time.time(); m=liao.read_all_meta(); print(len(m), time.time()-t); pickle.dump(m,open('metas.pkl','wb'))
"
```

```
495 57.47461223602295
Shell cwd was reset to
```

**Agent**

Metadata for all 495 files read in 57 s. Writing the analysis notebook source now (clock 07:01), with all claims in one script that I'll debug against the cache.

**Agent calls Write**

```json
{
 "file_path": "entries/liao-2023/build_nb.py",
 "content": "\"\"\"Builds reproduce_liao_2023.ipynb from the cells below (not part of the entry's run).\"\"\"\nimport nbformat as nbf\nimport re\nimport sys\n\nsrc = open(sys.argv[1]).read()\ncells = []\nfor block in re.split(r\"^# %%\", src, flags=re.M)[1:]:\n    head, _, body = block.partition(\"\\n\")\n    tags = re.findall(r\"tag=(\\S+)\", head)\n    if \"[markdown]\" in head:\n        text = \"\\n\".join(l[2:] if l.startswith(\"# \") else l.lstrip(\"#\") for l in body.strip().splitlines())\n        c = nbf.v4.new_markdown_cell(text)\n    else:\n        c = nbf.v4.new_code_cell(body.strip())\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\nnb = nbf.v4.new_notebook(cells=cells, metadata={\"kernelspec\": {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}})\nnbf.write(nb, sys.argv[2])\n"
}
```

```
File created successfully at: entries/liao-2023/build_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
mv entries/liao-2023/build_nb.py $TMPDIR/build_nb.py; . $TMPDIR/work/bin/activate && uv pip install -q nbformat nbclient ipykernel 2>&1 | tail -1; date -u
```

```
Wed Dec  9 07:00:18 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/nb_src.py",
 "content": "# %% [markdown]\n# # Liao and Kleinfeld (2023) on DANDI:000540\n#\n# Paper: Liao S-M, Kleinfeld D (2023). A change in behavioral state switches the pattern of motor\n# output that underlies rhythmic head and orofacial movements. Current Biology 33.\n# doi:10.1016/j.cub.2023.04.008.\n#\n# Dataset: DANDI:000540, version 0.230515.0530 (doi:10.48324/dandi.000540/0.230515.0530), streamed.\n# Why this version: the paper cites no version (its Data availability names Dryad, with no\n# identifier), and 0.230515.0530 is the only published version; the draft (modified 2023-06-20) has the\n# same 990 assets and size.\n#\n# Claims: `claims/liao-2023.yaml`, written from the accepted manuscript in PubMed Central\n# (PMC10225163) and the publisher's supplement (mmc2.pdf). Method details the claims file lacks are\n# taken from the paper and cited where used; the helper `liao.py` says where each parameter comes from.\n#\n# What the dataset holds: 495 NWB files (one recording of up to 7 minutes each) and 495 videos, from 33\n# rats. Each file has a processed matrix of 36 unnamed columns at 2 kHz (breathing, four EMG\n# envelopes, head and torso angles and angular velocities), a mask of usable samples, the rat's signal\n# percentiles, and, for 20 rats, DeepLabCut torso tracking at 20 Hz; 12 rats have trial epochs.\n#\n# | Claim | Tested or blocked |\n# |---|---|\n# | methods-cohort | tested |\n# | fig1f-pitch-three-gaussians | tested |\n# | fig1g-yaw-single-gaussian | tested |\n# | fig1h-sniff-frequency-by-state | tested |\n# | fig1i-foraging-near-food | tested |\n# | fig1j-rearing-near-wall | tested |\n# | fig2abc-yaw-breathing-coherence | tested |\n# | fig2d-yaw-locked-both-states | tested |\n# | fig2d-yaw-lag-difference | tested |\n# | fig2d-cw-ccw-balance | tested |\n# | fig2e-pitch-phase-shift | tested |\n# | fig2d-roll-state-dependent | tested |\n# | figs1-neck-locked-to-head | tested |\n# | fig3e-neck-onset-modulation | tested |\n# | fig4d-orofacial-timing | tested |\n# | fig5a-neck-subgroups | tested |\n# | fig5b-neck-coherence-significant | tested |\n# | fig5b-neck-phase-shifts | tested |\n# | fig5c-orofacial-activation-phase | tested |\n# | fig5d-orofacial-phase-shifts | tested |\n# | figs2ab-dn-unilateral | tested |\n# | figs2c-dn-ct-order | tested |\n# | figs2d-ipsilateral-whisk-nose | tested |\n# | fig6bc-two-yaw-clusters | tested |\n# | fig6de-inward-on-inspiration | tested |\n# | figs3ab-rearing-less-evident | tested |\n# | figs3cdef-other-features | tested |\n# | figs3f-expiratory-turns-faster | tested |\n# | figs3g-bilateral-coactivation | tested |\n# | model-neck-three-oscillators | tested (equations of the paper) |\n# | model-nose-two-oscillators | tested (equations of the paper) |\n\n# %%\nimport collections, time, resource, zlib\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats, optimize\nimport matplotlib.pyplot as plt\nimport liao\n\nnp.set_printoptions(precision=3, suppress=True, linewidth=160)\nT0 = time.time()\nmetas = liao.read_all_meta()\nR = liao.reduce_all(metas)\nprint(f\"{len(metas)} files read and reduced in {time.time() - T0:.0f} s; peak memory of this process \"\n      f\"{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB\")\n\n# %%\nfor m, r in zip(metas, R):\n    assert m[\"path\"] == r[\"path\"]\n    m[\"rat\"] = m[\"subject\"]\nrats = sorted(set(m[\"rat\"] for m in metas))\nby_rat = collections.defaultdict(list)\nfor i, m in enumerate(metas):\n    by_rat[m[\"rat\"]].append(i)\ntorso_rats = [s for s in rats if any(R[i][\"has_torso\"] for i in by_rat[s])]\nemg_by_rat = {s: sorted(set(nm[1:] for i in by_rat[s] for nm in R[i][\"emg\"])) for s in rats}\nMUSCLES = [\"SM\", \"CM\", \"CT\", \"SP\", \"BC\", \"VI\", \"NL\", \"DN\"]\nrats_with = {mu: [s for s in rats if mu in emg_by_rat[s]] for mu in MUSCLES}\nside_by_rat = {s: sorted(set(nm for i in by_rat[s] for nm in R[i][\"emg\"])) for s in rats}\n\n# %% [markdown]\n# ## Data check\n\n# %% tag=sanity\nrows = []\nfor s in rats:\n    ii = by_rat[s]\n    rows.append(dict(rat=s, files=len(ii), minutes=round(sum(metas[i][\"n36\"] for i in ii) / 2000 / 60, 1),\n                     raw_rate_hz=sorted(set(metas[i][\"raw_rate\"] for i in ii)),\n                     torso_files=sum(R[i][\"has_torso\"] for i in ii), tracking_files=sum(R[i][\"track\"] is not None for i in ii),\n                     trial_files=sum(len(liao.parse_trials(metas[i][\"stimulus\"])) > 0 for i in ii),\n                     emg=\" \".join(side_by_rat[s]), usable=round(np.mean([R[i][\"usable_frac\"] for i in ii]), 3),\n                     sex=sorted(set(metas[i][\"sex\"] for i in ii)), weight_g=sorted(set(metas[i][\"weight\"] for i in ii))))\ncohort = pd.DataFrame(rows)\npd.set_option(\"display.width\", 250, \"display.max_columns\", 30, \"display.max_colwidth\", 60)\nprint(cohort.to_string())\nprint(\"rats\", len(rats), \"files\", len(metas), \"hours\", round(cohort.minutes.sum() / 60, 1))\nprint(\"36-column time starts at (s):\", sorted(set(round(m[\"t0_36\"], 3) for m in metas)))\nprint(\"36-column length / raw length, s:\", np.round(np.percentile([m[\"n36\"] / 2000 - m[\"n_raw\"] / 11 / m[\"raw_rate\"] for m in metas], [0, 50, 100]), 2))\n\n# %% [markdown]\n# The 36 columns carry no names in the files. The cell below identifies them from the values of\n# one file: column 26, 27 and 28 are the exact time derivatives of columns 8, 9 and 10, column 32 of\n# column 8 minus column 17, and columns 1 and 35 are two versions of the breathing signal. In files\n# without a torso sensor, columns 32 to 34 repeat columns 26 to 28 (allocentric head velocity) while\n# the `behavioral_booleans` head-torso flag is 0.\n\n# %% tag=sanity\nf, url = liao.open_nwb(metas[by_rat[\"SLR105\"][0]][\"asset_id\"])\nA = liao.read_matrix(f, url)[: 2000 * 120]\nf.close()\nd = lambda c: np.gradient(A[:, c]) * 2000\ncc = lambda x, y: np.corrcoef(x, y)[0, 1]\nprint(\"corr(d col8, col26) =\", round(cc(d(8), A[:, 26]), 5), \" corr(d col9, col27) =\", round(cc(d(9), A[:, 27]), 5),\n      \" corr(d col10, col28) =\", round(cc(d(10), A[:, 28]), 5))\nprint(\"corr(d(col8-col17), col32) =\", round(cc(np.gradient(A[:, 8] - A[:, 17]) * 2000, A[:, 32]), 5),\n      \" corr(col1, col35) =\", round(cc(A[:, 1], A[:, 35]), 3))\nprint(\"time column 0: first\", A[0, 0], \"step\", A[1, 0] - A[0, 0])\nfor c, nm in [(1, \"breathing\"), (2, \"EMG 1\"), (8, \"head yaw deg\"), (9, \"head pitch deg\"), (10, \"head roll deg\"),\n              (17, \"torso yaw deg\"), (26, \"head yaw vel deg/s\"), (27, \"pitch vel\"), (28, \"roll vel\"), (32, \"head-torso yaw vel\")]:\n    print(f\"col {c:2d} {nm:20s} range {A[:, c].min():9.3f} to {A[:, c].max():9.3f}\")\nj = [i for i in range(len(metas)) if not R[i][\"has_torso\"]][0]\nf, url = liao.open_nwb(metas[j][\"asset_id\"])\nB = liao.read_matrix(f, url)[:200000]\nf.close()\nprint(\"no-torso file\", metas[j][\"path\"], \": cols 32-34 equal cols 26-28:\", np.allclose(B[:, 32:35], B[:, 26:29]),\n      \"; cols 17-18 all zero:\", np.all(B[:, 17:19] == 0))\n# percentiles are per rat: identical across the files of each rat\nsame = []\nfor s in rats:\n    ii = by_rat[s][:3]\n    ps = [liao.percentiles(liao.open_nwb(metas[i][\"asset_id\"])[0]) for i in ii]\n    same.append(all(ps[0] == p for p in ps[1:]))\nprint(\"signal_percentiles identical across files (first 3 files of each rat):\", sum(same), \"of\", len(rats))\n\n# %% tag=sanity\n# Clock check of the 20 Hz tracking against the 2 kHz matrix: correlation of DLC torso speed with\n# head angular speed at lags of -2 to 2 s (frame k taken at k/20 s).\nlags = np.arange(-40, 41)\nacc = np.zeros(len(lags)); nf = 0\nfor i, r in enumerate(R):\n    tr = r[\"track\"]\n    if tr is None:\n        continue\n    sp = np.hypot(np.gradient(tr[:, 0]), np.gradient(tr[:, 1]))\n    hs = tr[:, 4]\n    ok = np.isfinite(sp) & np.isfinite(hs)\n    if ok.sum() < 1000:\n        continue\n    x = (sp - np.nanmean(sp[ok])) / np.nanstd(sp[ok]); y = (hs - np.nanmean(hs[ok])) / np.nanstd(hs[ok])\n    x[~ok] = 0; y[~ok] = 0\n    acc += np.array([np.mean(x[max(0, -l):len(x) - max(0, l)] * y[max(0, l):len(y) - max(0, -l)]) for l in lags]); nf += 1\nacc /= nf\nprint(\"files with tracking\", nf, \"; correlation peak at lag\", lags[np.argmax(acc)] / 20, \"s (positive: head speed later)\")\nprint(\"correlation at lags -1, -0.5, 0, 0.5, 1 s:\", np.round(acc[[20, 30, 40, 50, 60]], 3))\n\n# %% tag=sanity\n# Duplicate recordings: files of identical length with identical pitch traces\nkey = collections.defaultdict(list)\nfor i, r in enumerate(R):\n    key[(r[\"n\"], np.round(r[\"pitch100\"][:500].astype(float), 3).tobytes())].append(metas[i][\"path\"])\ndups = [v for v in key.values() if len(v) > 1]\nprint(\"files sharing length and first 5 s of pitch:\", dups if dups else \"none\")\n# breathing cycles\nallc = np.concatenate([r[\"cycles\"] for r in R])\nprint(\"sniff cycles\", len(allc), \"usable\", allc[\"usable\"].sum(), \"frequency percentiles 1/50/99:\",\n      np.round(np.percentile(allc[\"freq\"][allc[\"usable\"]], [1, 50, 99]), 2), \"Hz; inspiration fraction median\",\n      round(np.median(allc[\"insp\"][allc[\"usable\"]]), 3))\npall = np.concatenate([r[\"pitch100\"][r[\"usable100\"]] for r in R])\nprint(\"head pitch range (usable) \", np.round(np.percentile(pall, [0, 0.1, 50, 99.9, 100]), 1), \"deg\")\n\n# %% [markdown]\n# ## methods-cohort\n# \"33 rats were trained to search for food in a 1 m circular arena; all had a head orientation sensor\n# and a nasal thermocouple, and 17 had a second, torso orientation sensor.\"\n\n# %% tag=claim:methods-cohort\ndesc = {s: sorted(set(metas[i][\"subj_desc\"] for i in by_rat[s])) for s in rats}\nn_head_breath = sum(all(\"HeadSensor\" in d and \"Breathing\" in d for d in desc[s]) for s in rats)\nprint(\"rats with head sensor and breathing:\", n_head_breath, \"of\", len(rats))\nprint(\"rats with torso sensor data:\", len(torso_rats), torso_rats)\nprint(\"  of which with torso data in only some files:\", [s for s in torso_rats if not all(R[i][\"has_torso\"] for i in by_rat[s])])\npaper_emg = dict(SM=7, CM=8, CT=11, SP=10, BC=7, VI=5, NL=3, DN=7)\nfor mu in MUSCLES:\n    bil = [s for s in rats_with[mu] if {\"L\" + mu, \"R\" + mu} <= set(side_by_rat[s])]\n    print(f\"{mu}: {len(rats_with[mu])} rats (paper {paper_emg[mu]}); bilateral {len(bil)}, unilateral {len(rats_with[mu]) - len(bil)}\")\nprint(\"channels named outside the paper's muscles:\", sorted(set(nm for s in rats for nm in side_by_rat[s] if nm[1:] not in MUSCLES)))\nprint(\"raw sampling rates: 40 kHz in\", sum(40000.0 in cohort.raw_rate_hz[k] for k in range(len(cohort))), \"rats, 20 kHz in\",\n      sum(20000.0 in cohort.raw_rate_hz[k] for k in range(len(cohort))))\n\n# %% [markdown]\n# **Result: ...** (filled after the run)\n\n# %% [markdown]\n# ## fig1f-pitch-three-gaussians\n# \"The probability density of head pitch, pooled over 29 rats, is well fit by three Gaussians\n# (r2 = 0.983), whose intersections set the foraging threshold at -16.5 degrees and the rearing\n# threshold at 43.5 degrees.\"\n\n# %% tag=claim:fig1f-pitch-three-gaussians\ndef g(x, a, m, s):\n    return a * np.exp(-0.5 * ((x - m) / s) ** 2) / (s * np.sqrt(2 * np.pi))\n\ndef g3(x, a1, m1, s1, a2, m2, s2, a3, m3, s3):\n    return g(x, a1, m1, s1) + g(x, a2, m2, s2) + g(x, a3, m3, s3)\n\ndef fit3(x, y):\n    p0 = [0.6, -35, 12, 0.3, 10, 15, 0.1, 55, 10]\n    lo = [0, -90, 1, 0, -40, 1, 0, 20, 1]; hi = [1, -5, 40, 1, 40, 40, 1, 90, 40]\n    p, _ = optimize.curve_fit(g3, x, y, p0=p0, bounds=(lo, hi), maxfev=20000)\n    r2 = 1 - np.sum((y - g3(x, *p)) ** 2) / np.sum((y - y.mean()) ** 2)\n    comps = sorted([p[0:3], p[3:6], p[6:9]], key=lambda c: c[1])\n    def cross(c1, c2):\n        xs = np.linspace(c1[1], c2[1], 20001)\n        dd = g(xs, *c1) - g(xs, *c2)\n        k = np.where(np.diff(np.sign(dd)) != 0)[0]\n        return xs[k[0]] if len(k) else np.nan\n    return cross(comps[0], comps[1]), cross(comps[1], comps[2]), r2, comps\n\npitch_by_rat = {s: np.concatenate([R[i][\"pitch100\"][R[i][\"usable100\"]] for i in by_rat[s]]) for s in rats}\nnsamp = pd.Series({s: len(v) for s, v in pitch_by_rat.items()}).sort_values(ascending=False)\nsets = {\"all 33 rats\": rats, \"29 rats with most pitch data\": list(nsamp.index[:29])}\nres1f = []\nfor sname, rs in sets.items():\n    for bw in (1, 2):\n        edges = np.arange(-90, 90 + bw, bw); x = edges[:-1] + bw / 2\n        for pool in (\"samples pooled\", \"rats weighted equally\"):\n            if pool == \"samples pooled\":\n                y = np.histogram(np.concatenate([pitch_by_rat[s] for s in rs]), edges, density=True)[0]\n            else:\n                y = np.mean([np.histogram(pitch_by_rat[s], edges, density=True)[0] for s in rs], 0)\n            lo_, hi_, r2, comps = fit3(x, y)\n            res1f.append(dict(rats=sname, bin_deg=bw, pooling=pool, forage_thr=round(lo_, 2), rear_thr=round(hi_, 2), r2=round(r2, 4),\n                              means=[round(c[1], 1) for c in comps], sds=[round(c[2], 1) for c in comps], weights=[round(c[0], 3) for c in comps]))\nres1f = pd.DataFrame(res1f)\nres1f[\"within_tol\"] = (abs(res1f.forage_thr + 16.5) <= 1.65) & (abs(res1f.rear_thr - 43.5) <= 4.35) & (abs(res1f.r2 - 0.983) <= 0.017)\nprint(res1f.to_string())\nprint(\"usable pitch samples (100 Hz):\", len(pall), \"; rats left out of the 29:\", list(nsamp.index[29:]))\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig1g-yaw-single-gaussian\n# \"The head-torso yaw angle, pooled over 17 rats, is well fit by a single Gaussian centred at zero\n# (r2 = 0.992, SD 19.7 degrees).\"\n\n# %% tag=claim:fig1g-yaw-single-gaussian\ndef g1(x, a, s):\n    return g(x, a, 0, s)\n\nhty_file, hty_rat = {}, {}\nfor s in torso_rats:\n    vals = []\n    for i in by_rat[s]:\n        r = R[i]\n        if r[\"has_torso\"]:\n            ok = r[\"torso100\"] & r[\"usable100\"]\n            v = r[\"hty100\"][r[\"torso100\"]].astype(float)\n            vals.append((r[\"hty100\"][ok].astype(float), v.mean()))\n    hty_file[s] = np.concatenate([v - mu for v, mu in vals])\n    rat_mu = np.average([mu for _, mu in vals], weights=[len(v) for v, _ in vals])\n    hty_rat[s] = np.concatenate([v - rat_mu for v, _ in vals])\nres1g = []\nfor cen, dd in ((\"per file\", hty_file), (\"per rat\", hty_rat)):\n    allv = np.concatenate(list(dd.values()))\n    for bw in (1, 2):\n        edges = np.arange(-120, 120 + bw, bw); x = edges[:-1] + bw / 2\n        y = np.histogram(allv, edges, density=True)[0]\n        p, _ = optimize.curve_fit(g1, x, y, p0=[1, 20])\n        r2 = 1 - np.sum((y - g1(x, *p)) ** 2) / np.sum((y - y.mean()) ** 2)\n        res1g.append(dict(centring=cen, bin_deg=bw, sd=round(abs(p[1]), 2), r2=round(r2, 4), n=len(allv),\n                          sample_sd=round(allv.std(), 2), median=round(np.median(allv), 2)))\nres1g = pd.DataFrame(res1g)\nres1g[\"within_tol\"] = (abs(res1g.sd - 19.7) <= 1.97) & (abs(res1g.r2 - 0.992) <= 0.008)\nprint(\"torso rats:\", len(torso_rats)); print(res1g.to_string())\nprint(\"range of centred angles (per file):\", np.round(np.percentile(np.concatenate(list(hty_file.values())), [0, 0.1, 99.9, 100]), 1))\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig1h-sniff-frequency-by-state\n# \"Sniffing frequency depends on state, centred near 11 Hz in foraging and near 8 Hz in rearing\n# (Gaussian fits 10.7 Hz, SD 1.5, with a minor 5.5 Hz component in foraging; 8.1 Hz, SD 1.4 in\n# rearing), and the separation is significant in 32 of 33 rats.\"\n\n# %% tag=claim:fig1h-sniff-frequency-by-state\ndef cyc_state(c, reading):\n    if reading == \"a\":\n        return np.where(c[\"p_max\"] < liao.FORAGE, 0, np.where(c[\"p_min\"] > liao.REAR, 2, 1))\n    if reading == \"b\":\n        return liao.state_of(c[\"p_on\"])\n    return liao.state_of(c[\"p_mean\"])\n\ncyc_rat = {s: np.concatenate([R[i][\"cycles\"] for i in by_rat[s]]) for s in rats}\nfor s in rats:\n    c = cyc_rat[s]; cyc_rat[s] = c[c[\"usable\"]]\n\ndef g2(x, a1, m1, s1, a2, m2, s2):\n    return g(x, a1, m1, s1) + g(x, a2, m2, s2)\n\nres1h, per_rat_tests = [], {}\nedges = np.arange(1, 20.25, 0.25); x = edges[:-1] + 0.125\nfor rd in (\"a\", \"b\", \"c\"):\n    fo = np.concatenate([c[\"freq\"][cyc_state(c, rd) == 0] for c in cyc_rat.values()])\n    re_ = np.concatenate([c[\"freq\"][cyc_state(c, rd) == 2] for c in cyc_rat.values()])\n    yf = np.histogram(fo, edges, density=True)[0]; yr = np.histogram(re_, edges, density=True)[0]\n    pf, _ = optimize.curve_fit(g2, x, yf, p0=[0.9, 10.7, 1.5, 0.1, 5.5, 1.8], bounds=([0, 7, 0.3, 0, 1, 0.3], [2, 15, 5, 2, 8, 5]))\n    pr, _ = optimize.curve_fit(g, x, yr, p0=[1, 8, 1.4])\n    main, minor = (pf[0:3], pf[3:6]) if pf[1] > pf[4] else (pf[3:6], pf[0:3])\n    res1h.append(dict(reading=rd, n_forage=len(fo), n_rear=len(re_), f_main_mean=round(main[1], 2), f_main_sd=round(main[2], 2),\n                      f_minor_mean=round(minor[1], 2), f_minor_sd=round(minor[2], 2), f_main_rel_amp=round(main[0] / (main[0] + minor[0]), 3),\n                      r_mean=round(pr[1], 2), r_sd=round(abs(pr[2]), 2), median_f=round(np.median(fo), 2), median_r=round(np.median(re_), 2)))\n    for test in (\"t\", \"mwu\", \"ks\"):\n        sig = 0; higher = 0; n_test = 0\n        for s, c in cyc_rat.items():\n            st = cyc_state(c, rd); a_, b_ = c[\"freq\"][st == 0], c[\"freq\"][st == 2]\n            if len(a_) < 3 or len(b_) < 3:\n                continue\n            n_test += 1\n            if test == \"t\":\n                p = stats.ttest_ind(a_, b_, equal_var=False, alternative=\"greater\").pvalue\n            elif test == \"mwu\":\n                p = stats.mannwhitneyu(a_, b_, alternative=\"greater\").pvalue\n            else:\n                p = stats.ks_2samp(a_, b_).pvalue\n            sig += (p < 0.001) and (np.median(a_) > np.median(b_)); higher += np.median(a_) > np.median(b_)\n        per_rat_tests[(rd, test)] = (sig, higher, n_test)\nres1h = pd.DataFrame(res1h)\nres1h[\"decides\"] = (abs(res1h.f_main_mean - 10.7) <= 1.07) & (abs(res1h.f_main_sd - 1.5) <= 0.15) & (abs(res1h.r_mean - 8.1) <= 0.81) & (abs(res1h.r_sd - 1.4) <= 0.14)\nprint(res1h.to_string())\nprint(\"per-rat tests (rats significant at p < 0.001 with foraging higher, rats with foraging median higher, rats tested):\")\nfor k, v in per_rat_tests.items():\n    print(\"  reading\", k[0], \"test\", k[1], v)\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig1i-foraging-near-food\n# \"Foraging and rearing are interspersed in time, but foraging dominates as the rat approaches the food\n# pellet (1,167 foraging trials from 10 rats).\"\n\n# %% tag=claim:fig1i-foraging-near-food\ntrials = []\nfor i, m in enumerate(metas):\n    tr = R[i][\"track\"]\n    if tr is None:\n        continue\n    for v in liao.parse_trials(m[\"stimulus\"]):\n        s0, s1 = int(v[0]), int(v[1])\n        if s1 >= len(tr):\n            continue\n        stt = tr[s0:s1 + 1, 5]; us = tr[s0:s1 + 1, 3]\n        trials.append(dict(rat=m[\"rat\"], status=v[2], dur=(s1 - s0) / 20, state=stt, usable=us))\nprint(\"trials\", len(trials), \"rats\", len(set(t[\"rat\"] for t in trials)), \"; status values\", collections.Counter(t[\"status\"] for t in trials))\nprint(\"trial duration percentiles 5/50/95 (s):\", np.round(np.percentile([t[\"dur\"] for t in trials], [5, 50, 95]), 1))\ndef approach(reading, bins):\n    P = np.zeros((len(bins) - 1, 2)); N = np.zeros(len(bins) - 1)\n    for t in trials:\n        n = len(t[\"state\"]); tt = (n - 1 - np.arange(n)) / 20 if reading == \"time before find\" else 1 - np.arange(n) / max(n - 1, 1)\n        ok = t[\"usable\"] == 1\n        k = np.digitize(tt[ok], bins) - 1; st = t[\"state\"][ok]; good = (k >= 0) & (k < len(bins) - 1)\n        np.add.at(P[:, 0], k[good], st[good] == 0); np.add.at(P[:, 1], k[good], st[good] == 2); np.add.at(N, k[good], 1)\n    return P / np.maximum(N, 1)[:, None], N\nfor reading, bins in ((\"time before find\", np.arange(0, np.median([t[\"dur\"] for t in trials]) + 1, 1.0)),\n                      (\"normalised time\", np.linspace(0, 1, 21))):\n    Pr, N = approach(reading, bins)\n    centre = (bins[:-1] + bins[1:]) / 2\n    q = centre <= bins[-1] / 4  # final quarter of the approach: nearest the find\n    rho, p = stats.spearmanr(centre, Pr[:, 0])\n    print(f\"{reading}: bins {len(centre)}, final-quarter bins {q.sum()}, foraging > rearing in all of them: {bool(np.all(Pr[q, 0] > Pr[q, 1]))};\"\n          f\" Spearman(foraging prob, time to find) rho = {rho:.3f}, p = {p:.2g}\")\n    print(\"   foraging prob (nearest find first):\", np.round(Pr[:8, 0], 3), \" rearing:\", np.round(Pr[:8, 1], 3))\n    print(\"   foraging prob range\", np.round([Pr[:, 0].min(), Pr[:, 0].max()], 3), \"rearing range\", np.round([Pr[:, 1].min(), Pr[:, 1].max()], 3))\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig1j-rearing-near-wall\n# \"Rearing is more frequent closer to the arena wall; the fractions of time spent foraging and rearing\n# both have significant linear-regression slopes against radial distance (p < 0.001, 17 rats).\"\n\n# %% tag=claim:fig1j-rearing-near-wall\ndef radial(i):\n    tr = R[i][\"track\"]\n    e = liao.parse_ellipse(metas[i][\"img_comments\"])\n    # centre (X0, -Y0) in image pixels (the stored Y0 is negative); radius scale: the long axis is the 1 m diameter\n    rr = np.hypot(tr[:, 0] - e[\"X0\"], tr[:, 1] + e[\"Y0\"]) / e[\"long_axis\"]\n    return rr\ntrack_rats = [s for s in rats if any(R[i][\"track\"] is not None for i in by_rat[s])]\nprint(\"rats with tracking:\", len(track_rats), \"; torso-sensor rats among them:\", len(set(track_rats) & set(torso_rats)))\nrad = {}\nfor s in track_rats:\n    rs_, st_ = [], []\n    for i in by_rat[s]:\n        if R[i][\"track\"] is None:\n            continue\n        tr = R[i][\"track\"]; ok = tr[:, 3] == 1\n        rs_.append(radial(i)[ok]); st_.append(tr[ok, 5])\n    rad[s] = (np.concatenate(rs_), np.concatenate(st_))\nallr = np.concatenate([v[0] for v in rad.values()])\nprint(\"radial distance percentiles 1/50/99/100 (m):\", np.round(np.percentile(allr, [1, 50, 99, 100]), 3))\nfor rs in ((\"17 torso rats with tracking\", [s for s in track_rats if s in torso_rats]), (\"all rats with tracking\", track_rats)):\n    for bw in (0.05, 0.10):\n        edges = np.arange(0, 0.5 + bw / 2, bw); cen = (edges[:-1] + edges[1:]) / 2\n        F = []\n        for s in rs[1]:\n            r_, st = rad[s]; k = np.digitize(r_, edges) - 1\n            for b in range(len(cen)):\n                m = k == b\n                if m.sum() > 20:\n                    F.append((s, cen[b], np.mean(st[m] == 0), np.mean(st[m] == 2)))\n        F = pd.DataFrame(F, columns=[\"rat\", \"r\", \"fo\", \"re\"])\n        for what, D in ((\"per rat and bin\", F), (\"across-rat mean per bin\", F.groupby(\"r\")[[\"fo\", \"re\"]].mean().reset_index())):\n            lf = stats.linregress(D.r, D.fo); lr = stats.linregress(D.r, D.re)\n            print(f\"{rs[0]} ({len(rs[1])}), bins {bw} m, {what}: foraging slope {lf.slope:.3f} p={lf.pvalue:.2g}; rearing slope {lr.slope:.3f} p={lr.pvalue:.2g}\")\n        print(\"   mean rearing fraction by bin:\", np.round(F.groupby(\"r\")[\"re\"].mean().values, 3))\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## Spectral coherence\n# Multitaper coherence pooled over segments (Chronux `coherencyc` with `trialave`), its phase, and the\n# 0.95 confidence level `sqrt(1 - 0.05^(1/(dof - 1)))`, dof = 2 x tapers x segments (Chronux). The\n# phase is that of conj(J1) J2, so it is positive when the second signal leads the first.\n\n# %%\nFQ = liao.FREQ[liao.KF]\nNTAP = {1: 7, 2: 15}\n\ndef coh(x1, x2, w, rd, state, files):\n    S = [np.zeros(len(FQ), complex), np.zeros(len(FQ)), np.zeros(len(FQ)), 0]\n    for i in files:\n        e = R[i][\"spec\"].get((x1, x2, w, rd, state))\n        if e is not None:\n            S[0] += e[0]; S[1] += e[1]; S[2] += e[2]; S[3] += e[3]\n    if S[3] == 0:\n        return None\n    C = np.abs(S[0]) / np.sqrt(S[1] * S[2])\n    conf = np.sqrt(1 - 0.05 ** (1 / (2 * NTAP[w] * S[3] - 1)))\n    return dict(C=C, phase=np.angle(S[0]), conf=conf, n=S[3], S1=S[1] / S[3], S2=S[2] / S[3])\n\ndef band(lo, hi):\n    return (FQ >= lo) & (FQ <= hi)\n\ndef frac_sig(c, lo, hi):\n    b = band(lo, hi)\n    return float(np.mean(c[\"C\"][b] > c[\"conf\"]))\n\ndef phase_at(c, state_, reading):\n    lo, hi = (8, 14) if state_ == 0 else (6, 11)\n    b = band(lo, hi); sig = b & (c[\"C\"] > c[\"conf\"])\n    if reading == \"a\":\n        return c[\"phase\"][np.argmin(abs(FQ - (11 if state_ == 0 else 8)))]\n    use = sig if sig.any() else b\n    if reading == \"b\":\n        k = np.where(use)[0][np.argmax(c[\"C\"][use])]\n        return c[\"phase\"][k]\n    return np.angle(np.mean(np.exp(1j * c[\"phase\"][use])))\n\ndef wrap(x):\n    return (x + np.pi) % (2 * np.pi) - np.pi\n\ndef files_of(rs, need=None):\n    return [i for s in rs for i in by_rat[s] if need is None or need(R[i])]\n\ndef emg_key(i, mu, side=None):\n    return [f\"emg{k}\" for k, nm in enumerate(metas[i][\"emg_desc\"].split(\"|\")) if nm[1:] == mu and (side is None or nm[0] == side) and nm in R[i][\"emg\"]]\n\ndef coh_muscle(mu, partner, w, rd, state, rs, first=True, side=None):\n    \"\"\"Coherence of a muscle's envelope with `partner`, pooled over rats; per file the muscle's first\n    channel (left when bilateral) unless first=False.\"\"\"\n    S = [np.zeros(len(FQ), complex), np.zeros(len(FQ)), np.zeros(len(FQ)), 0]\n    for s in rs:\n        for i in by_rat[s]:\n            ks = emg_key(i, mu, side)\n            for k in (ks[:1] if first else ks):\n                for key in ((partner, k, w, rd, state), (k, partner, w, rd, state)):\n                    e = R[i][\"spec\"].get(key)\n                    if e is not None:\n                        s12 = e[0] if key[0] == partner else np.conj(e[0])\n                        S[0] += s12; S[1] += e[1] if key[0] == partner else e[2]; S[2] += e[2] if key[0] == partner else e[1]; S[3] += e[3]\n                        break\n    if S[3] == 0:\n        return None\n    C = np.abs(S[0]) / np.sqrt(S[1] * S[2])\n    return dict(C=C, phase=np.angle(S[0]), conf=np.sqrt(1 - 0.05 ** (1 / (2 * NTAP[w] * S[3] - 1))), n=S[3])\n\n# %% [markdown]\n# ## fig2abc-yaw-breathing-coherence\n# \"Head-torso yaw velocity has a slow component below 5 Hz and a fast one near the sniffing frequency;\n# it is strongly coherent with breathing at 8 to 12 Hz and weakly at 1 to 5 Hz.\"\n\n# %% tag=claim:fig2abc-yaw-breathing-coherence\nout = []\nfor br in (\"breath\", \"breath_pp\"):\n    for rd in (\"c\", \"a\"):\n        per = []\n        for s in torso_rats:\n            c = coh(br, \"ego_yaw\", 2, rd, 0, by_rat[s])\n            if c is None or c[\"n\"] < 5:\n                continue\n            ok = frac_sig(c, 8, 12) >= 0.5 and c[\"C\"][band(8, 12)].mean() > c[\"C\"][band(1, 5)].mean()\n            per.append((s, c[\"n\"], round(frac_sig(c, 8, 12), 2), round(c[\"C\"][band(8, 12)].mean(), 3), round(c[\"C\"][band(1, 5)].mean(), 3), ok))\n        c = coh(br, \"ego_yaw\", 2, rd, 0, files_of(torso_rats))\n        out.append(dict(breathing=br, seg_state=rd, rats_tested=len(per), rats_meeting=sum(p[-1] for p in per),\n                        pooled_segments=c[\"n\"], pooled_frac_sig_8_12=round(frac_sig(c, 8, 12), 2), pooled_C_8_12=round(c[\"C\"][band(8, 12)].mean(), 3),\n                        pooled_C_1_5=round(c[\"C\"][band(1, 5)].mean(), 3), conf=round(c[\"conf\"], 3)))\n        if br == \"breath\" and rd == \"c\":\n            print(\"per rat (rat, segments, fraction of 8-12 Hz significant, mean C 8-12, mean C 1-5, meets):\")\n            for p in per: print(\"  \", p)\nprint(pd.DataFrame(out).to_string())\nc = coh(\"breath\", \"ego_yaw\", 1, \"c\", 0, files_of(torso_rats))\nsp = c[\"S2\"]; lo = band(0.5, 5); hi = band(8, 14)\nprint(\"yaw velocity spectrum (7 tapers, foraging, pooled): peak below 5 Hz at\", FQ[lo][np.argmax(sp[lo])], \"Hz; peak 8-14 Hz at\", FQ[hi][np.argmax(sp[hi])], \"Hz\")\nprint(\"local maximum in 8-14 Hz (above both 6 and 16 Hz):\", sp[hi].max() > sp[np.argmin(abs(FQ - 6))] and sp[hi].max() > sp[np.argmin(abs(FQ - 16))])\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## Onset-triggered averages\n# Per rat, the average of a signal over inspiration onsets of 4 to 14 Hz cycles (usable cycles;\n# rearing cycles in epochs under 0.4 s left out), then the mean and SE across rats.\n\n# %%\nTL = np.arange(-300, 301, 2) / 2000.0  # s\n\ndef trig_rat(key, variant, rd, state, rs):\n    M = []\n    for s in rs:\n        S1 = 0; n = 0\n        for i in by_rat[s]:\n            e = R[i][\"trig\"].get((key, variant, rd, state))\n            if e is not None and e[2] > 0:\n                S1 = S1 + e[0]; n += e[2]\n        if n >= 10:\n            M.append(S1 / n)\n    M = np.array(M)\n    return M.mean(0), M.std(0, ddof=1) / np.sqrt(len(M)), len(M), M\n\ndef locked(mean, se, state_):\n    \"\"\"Peak near onset above 2 SE, repeating at the sniff period (claims file criterion).\"\"\"\n    per = 1 / 11 if state_ == 0 else 1 / 8\n    near = abs(TL) <= per / 2\n    k = np.argmax(np.where(near, mean, -np.inf))\n    lo_ = np.where(abs(TL - TL[k]) <= per / 2, mean, np.inf).min()\n    amp = mean[k] - lo_\n    from scipy.signal import find_peaks\n    pk = find_peaks(mean, prominence=2 * se.mean())[0]\n    rep = len(pk) >= 2 and np.any(np.abs(np.diff(TL[pk]) - per) <= 0.3 * per)\n    return amp, 2 * se.mean(), TL[k], rep\n\n# %% [markdown]\n# ## fig2d-yaw-locked-both-states\n# \"Head-torso and allocentric head yaw angular velocity, taken separately for clockwise and\n# counterclockwise movements, are rhythmic and phase-locked to breathing in both foraging and\n# rearing, while the sum of the two directions shows no correlation.\"\n\n# %% tag=claim:fig2d-yaw-locked-both-states\nrows2d = []\nfor split in (\"sample\", \"slow\"):\n    for key, rs in ((\"ego_yaw\", torso_rats), (\"allo_yaw\", rats)):\n        for state_ in (0, 2):\n            for dirn in (\"cw\", \"ccw\", \"sum\"):\n                var = \"all\" if dirn == \"sum\" else f\"{dirn}_{split}\"\n                m_, se_, n_, _ = trig_rat(key, var, \"b\", state_, rs)\n                sig_ = m_ if dirn != \"ccw\" else -m_  # CCW velocities are negative: their peak is a minimum\n                amp, bound, tpk, rep = locked(sig_, se_, state_)\n                rows2d.append(dict(split=split, signal=key, state=\"forage\" if state_ == 0 else \"rear\", dir=dirn, rats=n_,\n                                   amp=round(amp, 2), two_se=round(bound, 2), peak_ms=round(tpk * 1000, 1), repeats=rep,\n                                   locked=bool(amp > bound and rep)))\nrows2d = pd.DataFrame(rows2d)\nprint(rows2d.to_string())\nfor split in (\"sample\", \"slow\"):\n    d_ = rows2d[rows2d.split == split]\n    ok_dir = d_[d_.dir != \"sum\"].locked.all(); ok_sum = not d_[d_.dir == \"sum\"].locked.any()\n    print(f\"split by {split} sign: CW and CCW locked in all 8 cases: {ok_dir}; sum never locked: {ok_sum}\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig2d-yaw-lag-difference\n# \"The peak of head-torso yaw angular velocity lies close to inspiration onset for both CW and CCW\n# movements, with a time lag 11 ms greater in foraging than in rearing.\"\n\n# %% tag=claim:fig2d-yaw-lag-difference\nfor split in (\"sample\", \"slow\"):\n    lag = {}\n    for dirn in (\"cw\", \"ccw\"):\n        for state_ in (0, 2):\n            m_, se_, n_, _ = trig_rat(\"ego_yaw\", f\"{dirn}_{split}\", \"b\", state_, torso_rats)\n            sig_ = m_ if dirn == \"cw\" else -m_\n            per = 1 / 11 if state_ == 0 else 1 / 8\n            near = abs(TL) <= per / 2\n            lag[(dirn, state_)] = TL[np.argmax(np.where(near, sig_, -np.inf))] * 1000\n    dcw = lag[(\"cw\", 0)] - lag[(\"cw\", 2)]; dccw = lag[(\"ccw\", 0)] - lag[(\"ccw\", 2)]\n    within = all(abs(lag[(d_, s_)]) <= 1000 / (11 if s_ == 0 else 8) / 4 for d_ in (\"cw\", \"ccw\") for s_ in (0, 2))\n    print(f\"split by {split}: peak lags (ms) CW forage {lag[('cw', 0)]:.0f}, rear {lag[('cw', 2)]:.0f}; CCW forage {lag[('ccw', 0)]:.0f}, rear {lag[('ccw', 2)]:.0f}\")\n    print(f\"   foraging minus rearing: CW {dcw:.0f} ms, CCW {dccw:.0f} ms, mean {(dcw + dccw) / 2:.1f} ms; all peaks within a quarter cycle of onset: {within}\")\nprint(\"time resolution of the averages: 1 ms\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig2d-cw-ccw-balance\n# \"In foraging rats make about equal numbers of CW and CCW head movements, (NCCW - NCW) / (NCCW + NCW)\n# being -0.004 +/- 0.018 for head-torso turns (17 rats, 254 trials) and -0.017 +/- 0.028 for\n# allocentric turns (33 rats, 471 trials).\"\n\n# %% tag=claim:fig2d-cw-ccw-balance\nfor kind, rs in ((\"ego\", torso_rats), (\"allo\", rats)):\n    idxs = []\n    idxs_ep = []\n    for s in rs:\n        mp = np.concatenate([R[i][\"move_peaks\"] for i in by_rat[s]])\n        m_ = (mp[\"kind\"] == kind) & (mp[\"state\"] == 0) & mp[\"usable\"]\n        ncw = np.sum(m_ & (mp[\"sign\"] == 1)); nccw = np.sum(m_ & (mp[\"sign\"] == -1))\n        if ncw + nccw:\n            idxs.append((nccw - ncw) / (nccw + ncw))\n        e = [R[i][\"trig\"].get((f\"{kind}_yaw\", v, \"b\", 0)) for i in by_rat[s] for v in (\"cw_slow\", \"ccw_slow\")]\n        ncw2 = sum(x[2] for x in e[0::2] if x); nccw2 = sum(x[2] for x in e[1::2] if x)\n        if ncw2 + nccw2:\n            idxs_ep.append((nccw2 - ncw2) / (nccw2 + ncw2))\n    idxs = np.array(idxs); idxs_ep = np.array(idxs_ep)\n    print(f\"{kind}: reading (a) peaks, rats {len(idxs)}, index mean {idxs.mean():.4f}, SD {idxs.std(ddof=1):.4f}, SEM {idxs.std(ddof=1) / np.sqrt(len(idxs)):.4f}, range {idxs.min():.3f} to {idxs.max():.3f}\")\n    print(f\"{kind}: reading (b) onsets in CW and CCW slow epochs, rats {len(idxs_ep)}, index mean {idxs_ep.mean():.4f}, SD {idxs_ep.std(ddof=1):.4f}\")\nntr = collections.Counter(t[\"rat\"] for t in trials)\nprint(\"trials in the dataset: torso rats\", sum(v for k, v in ntr.items() if k in torso_rats), \"; all rats\", sum(ntr.values()))\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig2e-pitch-phase-shift\n# \"The timing of head pitch angular velocity relative to breathing advances from about a quarter cycle\n# after inspiration onset in foraging to about a quarter cycle before it in rearing, a shift of half a\n# cycle (pi radians).\"\n\n# %% tag=claim:fig2e-pitch-phase-shift\nfor br in (\"breath\", \"breath_pp\"):\n    for rd in (\"c\", \"a\"):\n        cf = coh(br, \"pitch_v\", 2, rd, 0, files_of(rats)); cr = coh(br, \"pitch_v\", 2, rd, 2, files_of(rats))\n        line = []\n        for P_ in (\"a\", \"b\", \"c\"):\n            sh = wrap(phase_at(cr, 2, P_) - phase_at(cf, 0, P_)) / np.pi\n            line.append(f\"P({P_}) shift {sh:+.3f} pi (abs {abs(sh):.3f})\")\n        print(f\"{br}, segment state {rd}: segments forage {cf['n']}, rear {cr['n']}; sig fraction forage 8-14 {frac_sig(cf, 8, 14):.2f}, rear 6-11 {frac_sig(cr, 6, 11):.2f}; \" + \"; \".join(line))\nfor state_ in (0, 2):\n    m_, se_, n_, _ = trig_rat(\"allo_yaw\", \"all\", \"b\", state_, rats)\n    mp_, sep_, n2, _ = trig_rat(\"pitch_v\", \"all\", \"b\", state_, rats)\n    per = 1 / 11 if state_ == 0 else 1 / 8\n    near = abs(TL) <= per / 2\n    print(f\"onset-triggered pitch velocity, {'forage' if state_ == 0 else 'rear'} ({n2} rats): peak at {TL[np.argmax(np.where(near, mp_, -np.inf))] * 1000:.0f} ms, \"\n          f\"peak-to-trough {np.ptp(mp_[near]):.2f} deg/s, 2 SE {2 * sep_.mean():.2f}\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig2d-roll-state-dependent\n# \"Head roll angular velocity is correlated with breathing during foraging but this correlation is\n# essentially absent during rearing.\"\n\n# %% tag=claim:fig2d-roll-state-dependent\nfor state_ in (0, 2):\n    m_, se_, n_, _ = trig_rat(\"roll_v\", \"all\", \"b\", state_, rats)\n    amp, bound, tpk, rep = locked(m_, se_, state_)\n    amp2, _, _, _ = locked(-m_, se_, state_)\n    print(f\"roll velocity, {'forage' if state_ == 0 else 'rear'}: rats {n_}, peak-to-trough {amp:.2f} (negative-going {amp2:.2f}) deg/s, 2 SE {bound:.2f}, peak at {tpk * 1000:.0f} ms, repeats {rep}\")\nfor rd in (\"c\", \"a\"):\n    for state_, (lo, hi) in ((0, (8, 14)), (2, (6, 11))):\n        c = coh(\"breath\", \"roll_v\", 2, rd, state_, files_of(rats))\n        print(f\"variant, coherence roll velocity-breathing, segment state {rd}, {'forage' if state_ == 0 else 'rear'}: segments {c['n']}, fraction of {lo}-{hi} Hz significant {frac_sig(c, lo, hi):.2f}, mean C {c['C'][band(lo, hi)].mean():.3f}, conf {c['conf']:.3f}\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## figs1-neck-locked-to-head\n# \"The activity of each of the five neck muscles is phase-locked with head movement.\"\n\n# %% tag=claim:figs1-neck-locked-to-head\nNECK = [\"SM\", \"CM\", \"CT\", \"SP\", \"BC\"]\nfor rd in (\"c\", \"a\"):\n    for mu in NECK:\n        c = coh_muscle(mu, \"allo_yaw\", 1, rd, 0, rats_with[mu])\n        ce = coh_muscle(mu, \"ego_yaw\", 1, rd, 0, [s for s in rats_with[mu] if s in torso_rats])\n        b = band(8, 14); k11 = np.argmin(abs(FQ - 11))\n        print(f\"seg {rd} {mu}: rats {len(rats_with[mu])}, segments {c['n']}, significant somewhere in 8-14 Hz {bool((c['C'][b] > c['conf']).any())},\"\n              f\" at 11 Hz {bool(c['C'][k11] > c['conf'])}, max C 8-14 {c['C'][b].max():.3f}, conf {c['conf']:.3f}\"\n              + (f\"; head-torso ({ce['n']} segments) significant in 8-14 {bool((ce['C'][b] > ce['conf']).any())}\" if ce else \"; no head-torso data\"))\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig3e-neck-onset-modulation\n# \"The EMG envelopes of all five neck muscles are correlated with inspiration onset; the sternomastoid\n# has its greatest modulation in rearing, while the other four have greater amplitude and a simpler\n# rhythm in foraging.\"\n\n# %% tag=claim:fig3e-neck-onset-modulation\ndef emg_trig(s, mu, state_, rd=\"b\"):\n    S1 = 0; S2 = 0; n = 0\n    for i in by_rat[s]:\n        ks = emg_key(i, mu)[:1]\n        for k in ks:\n            e = R[i][\"trig\"].get((k, \"all\", rd, state_))\n            if e is not None and e[2] > 0:\n                S1 = S1 + e[0]; S2 = S2 + e[1]; n += e[2]\n    if n < 10:\n        return None\n    m = S1 / n; sd = np.sqrt(np.maximum(S2 / n - m ** 2, 0)); return m, sd / np.sqrt(n), n\n\ndef modulation(m, se, state_):\n    per = 1 / 11 if state_ == 0 else 1 / 8\n    w = (TL >= 0) & (TL <= per)\n    return np.ptp(m[w]), 2 * se[w].mean()\n\nrows3 = []\nfor mu in NECK:\n    for s in rats_with[mu]:\n        r_ = {}\n        for state_ in (0, 1, 2):\n            e = emg_trig(s, mu, state_)\n            if e:\n                r_[state_] = modulation(e[0], e[1], state_) + (e[2],)\n        if 0 in r_ and 2 in r_:\n            rows3.append(dict(muscle=mu, rat=s, mod_f=r_[0][0], se2_f=r_[0][1], mod_r=r_[2][0], se2_r=r_[2][1], n_f=r_[0][2], n_r=r_[2][2]))\nrows3 = pd.DataFrame(rows3)\nrows3[\"modulated_f\"] = rows3.mod_f > rows3.se2_f\nrows3[\"rear_larger\"] = rows3.mod_r > rows3.mod_f\nprint(rows3.round(5).to_string())\nsumm = rows3.groupby(\"muscle\").agg(rats=(\"rat\", \"size\"), modulated_f=(\"modulated_f\", \"sum\"), rear_larger=(\"rear_larger\", \"sum\"))\nprint(summ)\n# reading R(a): pooled over rats, the across-rat mean of each rat's modulation ratio\nprint(\"median rearing/foraging modulation ratio:\", rows3.assign(q=rows3.mod_r / rows3.mod_f).groupby(\"muscle\").q.median().round(2).to_dict())\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig4d-orofacial-timing\n# \"From foraging to rearing the vibrissa intrinsic muscle changes its waveform from sine to sawtooth\n# with little change in timing, while nasolabialis and deflector nasi activity is delayed.\"\n\n# %% tag=claim:fig4d-orofacial-timing\nrows4 = []\nfor mu in (\"VI\", \"NL\", \"DN\"):\n    for s in rats_with[mu]:\n        lags_ = {}\n        for state_ in (0, 2):\n            e = emg_trig(s, mu, state_)\n            if e is None:\n                continue\n            per = 1 / 11 if state_ == 0 else 1 / 8\n            w = (TL >= 0) & (TL <= per)\n            k = np.argmax(np.where(w, e[0], -np.inf))\n            lags_[state_] = TL[k] * 1000\n            if mu == \"VI\":\n                kmin = np.argmin(np.where(w, e[0], np.inf))\n                lags_[f\"rise_fall_{state_}\"] = (round(TL[k] * 1000), round(TL[kmin] * 1000))\n        if 0 in lags_ and 2 in lags_:\n            rows4.append(dict(muscle=mu, rat=s, lag_f_ms=lags_[0], lag_r_ms=lags_[2], change_ms=lags_[2] - lags_[0],\n                              shape=lags_.get(\"rise_fall_0\", \"\"), shape_r=lags_.get(\"rise_fall_2\", \"\")))\nrows4 = pd.DataFrame(rows4)\nprint(rows4.to_string())\nmed = rows4.groupby(\"muscle\").change_ms.median(); later = rows4.assign(l=rows4.change_ms > 0).groupby(\"muscle\").l.mean()\nprint(\"median change (ms):\", med.to_dict(), \"; fraction of rats later in rearing:\", later.round(2).to_dict())\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## Peak phases in the sniff cycle\n\n# %%\ndef peak_phases(mu, state_, rs, fmin=4, fmax=14, side=None):\n    out_ = {}\n    for s in rs:\n        ph = []\n        for i in by_rat[s]:\n            ep = R[i][\"emg_peaks\"]\n            if len(ep) == 0:\n                continue\n            cyc = R[i][\"cycles\"]\n            chans = [int(k[3:]) for k in emg_key(i, mu, side)][:1]\n            m_ = np.isin(ep[\"ch\"], chans) & (ep[\"cyc\"] >= 0) & ep[\"usable\"]\n            e = ep[m_]\n            c = cyc[e[\"cyc\"]]\n            st = liao.state_of(c[\"p_on\"])\n            keep = (c[\"freq\"] >= fmin) & (c[\"freq\"] <= fmax) & (st == state_) & c[\"usable\"]\n            ph.append(e[\"phase\"][keep])\n        out_[s] = np.concatenate(ph) if ph else np.array([])\n    return out_\n\ndef mode_phase(ph, bw):\n    edges = np.arange(0, 2 * np.pi + bw / 2, bw)\n    h = np.histogram(ph, edges, density=True)[0]\n    return (edges[np.argmax(h)] + bw / 2), h.max() / max(h.min(), 1e-9), h\n\ninsp_frac = {s: np.median(cyc_rat[s][\"insp\"]) for s in rats}\nprint(\"median inspiration fraction of the cycle per rat (2 pi x this is the end of inspiration):\", np.round(np.median(list(insp_frac.values())), 3))\n\n# %% [markdown]\n# ## fig5a-neck-subgroups\n# \"In foraging sternomastoid and cleidomastoid fire most at exhalation and clavotrapezius, splenius and\n# biventer cervicis just after inspiration onset, about -0.75 pi apart; in rearing SM and CM shift to\n# inspiration onset, the second group's modulation weakens and moves toward expiration, and the\n# difference between the groups is kept.\"\n\n# %% tag=claim:fig5a-neck-subgroups\ndef circmean(a):\n    return np.angle(np.mean(np.exp(1j * np.asarray(a))))\n\nfor bw in (np.pi / 8, np.pi / 16):\n    for rmode in (\"pooled\", \"per rat\"):\n        modes = {}\n        for mu in NECK:\n            for state_ in (0, 2):\n                ph = peak_phases(mu, state_, rats_with[mu])\n                if rmode == \"pooled\":\n                    allp = np.concatenate(list(ph.values()))\n                    md, depth, _ = mode_phase(allp, bw); modes[(mu, state_)] = (md, depth, len(allp))\n                else:\n                    ms = [mode_phase(p, bw)[0] for p in ph.values() if len(p) >= 50]\n                    ds = [mode_phase(p, bw)[1] for p in ph.values() if len(p) >= 50]\n                    modes[(mu, state_)] = (circmean(ms) % (2 * np.pi), np.median(ds), len(ms))\n        insp_end = 2 * np.pi * np.median(list(insp_frac.values()))\n        in_insp = lambda p: p <= insp_end\n        c1 = all(not in_insp(modes[(mu, 0)][0]) for mu in (\"SM\", \"CM\")) and all(min(modes[(mu, 2)][0], 2 * np.pi - modes[(mu, 2)][0]) <= np.pi / 4 for mu in (\"SM\", \"CM\"))\n        c2 = all(in_insp(modes[(mu, 0)][0]) and not in_insp(modes[(mu, 2)][0]) and modes[(mu, 2)][1] < modes[(mu, 0)][1] for mu in (\"CT\", \"SP\", \"BC\"))\n        g1f = circmean([modes[(mu, 0)][0] for mu in (\"SM\", \"CM\")]); g2f = circmean([modes[(mu, 0)][0] for mu in (\"CT\", \"SP\", \"BC\")])\n        g1r = circmean([modes[(mu, 2)][0] for mu in (\"SM\", \"CM\")]); g2r = circmean([modes[(mu, 2)][0] for mu in (\"CT\", \"SP\", \"BC\")])\n        df_ = wrap(g2f - g1f) / np.pi; dr_ = wrap(g2r - g1r) / np.pi\n        c3 = abs(df_ + 0.75) <= 0.075; c4 = abs(wrap((dr_ - df_) * np.pi)) / np.pi <= 0.25\n        print(f\"bin {bw / np.pi:.4f} pi, {rmode}: modes (pi rad; depth; n):\", {f\"{k[0]}{'F' if k[1] == 0 else 'R'}\": (round(v[0] / np.pi, 3), round(v[1], 2), v[2]) for k, v in modes.items()})\n        print(f\"   (1) SM/CM {c1}; (2) CT/SP/BC {c2}; (3) foraging group difference {df_:+.3f} pi, within tolerance {c3}; (4) rearing difference {dr_:+.3f} pi, maintained {c4}; holds {sum([c1, c2, c3, c4])} of 4\")\nprint(\"end of inspiration at\", round(insp_end / np.pi, 3), \"pi\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig5b-neck-coherence-significant\n# \"All five neck muscles are significantly coherent with breathing in foraging, at 8 to 14 Hz, and in\n# rearing, at 6 to 11 Hz.\"\n\n# %% tag=claim:fig5b-neck-coherence-significant\npaper_seg = dict(SM=(1803, 67), CM=(2039, 74), CT=(3013, 158), SP=(2557, 110), BC=(1435, 115))\nres5b = {}\nfor br in (\"breath\", \"breath_pp\"):\n    for rd in (\"c\", \"a\"):\n        okf = okr = True\n        for mu in NECK:\n            cf = coh_muscle(mu, br, 1, rd, 0, rats_with[mu]); cr = coh_muscle(mu, br, 1, rd, 2, rats_with[mu])\n            ff, fr_ = frac_sig(cf, 8, 14), (frac_sig(cr, 6, 11) if cr else np.nan)\n            res5b[(br, rd, mu)] = (cf, cr)\n            okf &= ff > 0.5; okr &= (fr_ > 0.5)\n            print(f\"{br} seg {rd} {mu}: segments {cf['n']}/{cr['n'] if cr else 0} (paper {paper_seg[mu]}); fraction significant forage 8-14 {ff:.2f}, rear 6-11 {fr_:.2f}; conf {cf['conf']:.3f}/{cr['conf'] if cr else np.nan:.3f}\")\n        print(f\"   -> all five foraging {okf}, all five rearing {okr}\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig5b-neck-phase-shifts\n# \"Sternomastoid, cleidomastoid, splenius and biventer cervicis shift their phase relative to\n# breathing by about pi radians from foraging to rearing; clavotrapezius, in phase with SP and BC in\n# foraging, shifts by only about pi/2.\"\n\n# %% tag=claim:fig5b-neck-phase-shifts\nexp5 = dict(SM=1.0, CM=1.0, SP=1.0, BC=1.0, CT=0.5)\nfor br in (\"breath\", \"breath_pp\"):\n    for rd in (\"c\", \"a\"):\n        for P_ in (\"a\", \"b\", \"c\"):\n            sh = {}; phf = {}\n            for mu in NECK:\n                cf, cr = res5b[(br, rd, mu)]\n                phf[mu] = phase_at(cf, 0, P_)\n                sh[mu] = abs(wrap(phase_at(cr, 2, P_) - phf[mu])) / np.pi\n            n_ok = sum(abs(sh[mu] - exp5[mu]) <= 0.1 * exp5[mu] for mu in NECK)\n            inph = abs(wrap(phf[\"CT\"] - phf[\"SP\"])) <= np.pi / 4 and abs(wrap(phf[\"CT\"] - phf[\"BC\"])) <= np.pi / 4\n            print(f\"{br} seg {rd} P({P_}): shifts (pi) \" + \", \".join(f\"{mu} {sh[mu]:.3f}\" for mu in NECK) + f\"; within tolerance {n_ok} of 5; CT in phase with SP and BC {inph}\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig5c-orofacial-activation-phase\n# \"In foraging the vibrissa intrinsic muscle fires at the start of inspiration, the nasolabialis after a\n# delay, and the deflector nasi twice, mid and end of inspiration; in rearing VI fires closer to onset,\n# NL later, and DN during expiration.\"\n\n# %% tag=claim:fig5c-orofacial-activation-phase\nfrom scipy.signal import find_peaks as _fp\nfor bw in (np.pi / 8, np.pi / 16):\n    md = {}\n    for mu in (\"VI\", \"NL\", \"DN\"):\n        for state_ in (0, 2):\n            allp = np.concatenate(list(peak_phases(mu, state_, rats_with[mu]).values()))\n            m_, depth, h = mode_phase(allp, bw); md[(mu, state_)] = (m_, h, len(allp))\n    ie = insp_end\n    vi_f = md[(\"VI\", 0)][0] <= ie / 3\n    nl_f = md[(\"NL\", 0)][0] > md[(\"VI\", 0)][0]\n    h = md[(\"DN\", 0)][1]; cen = np.arange(len(h)) * bw + bw / 2\n    pk = _fp(np.r_[h[-1], h, h[0]])[0] - 1\n    pk = pk[(pk >= 0) & (pk < len(h))]\n    dn_two = any((ie / 3 < cen[p] <= 2 * ie / 3) for p in pk) and any((2 * ie / 3 < cen[p] <= ie) for p in pk)\n    vi_r = min(md[(\"VI\", 2)][0], 2 * np.pi - md[(\"VI\", 2)][0]) < min(md[(\"VI\", 0)][0], 2 * np.pi - md[(\"VI\", 0)][0])\n    nl_r = md[(\"NL\", 2)][0] > md[(\"NL\", 0)][0]\n    dn_r = md[(\"DN\", 2)][0] > ie\n    print(f\"bin {bw / np.pi:.4f} pi: modes (pi rad, n) \" + \", \".join(f\"{k[0]}{'F' if k[1] == 0 else 'R'} {v[0] / np.pi:.3f} ({v[2]})\" for k, v in md.items()))\n    print(f\"   DN foraging local maxima at (pi):\", np.round(cen[pk] / np.pi, 3), \"; end of inspiration\", round(ie / np.pi, 3))\n    print(f\"   VI first third {vi_f}; NL later than VI {nl_f}; DN two maxima mid and end of inspiration {dn_two}; VI nearer onset in rearing {vi_r}; NL later in rearing {nl_r}; DN in expiration in rearing {dn_r}\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig5d-orofacial-phase-shifts\n# \"From foraging to rearing the coherence phase with breathing shifts by about pi/4 for the vibrissa\n# intrinsic and nasolabialis muscles and by about 0.65 pi for the deflector nasi.\"\n\n# %% tag=claim:fig5d-orofacial-phase-shifts\nexp5d = dict(VI=0.25, NL=0.25, DN=0.65)\nfor br in (\"breath\", \"breath_pp\"):\n    for rd in (\"c\", \"a\"):\n        cc_ = {mu: (coh_muscle(mu, br, 1, rd, 0, rats_with[mu]), coh_muscle(mu, br, 1, rd, 2, rats_with[mu])) for mu in exp5d}\n        print(f\"{br} seg {rd}: segments \" + \", \".join(f\"{mu} {v[0]['n']}/{v[1]['n']}\" for mu, v in cc_.items()) + \" (paper VI 648/72, NL 288/55, DN 1668/122); significant fraction forage/rear \"\n              + \", \".join(f\"{mu} {frac_sig(v[0], 8, 14):.2f}/{frac_sig(v[1], 6, 11):.2f}\" for mu, v in cc_.items()))\n        for P_ in (\"a\", \"b\", \"c\"):\n            sh = {mu: abs(wrap(phase_at(v[1], 2, P_) - phase_at(v[0], 0, P_))) / np.pi for mu, v in cc_.items()}\n            ok = all(abs(sh[mu] - exp5d[mu]) <= 0.1 * exp5d[mu] for mu in sh)\n            part = abs(sh[\"DN\"] - 0.65) <= 0.065 and sh[\"VI\"] < 0.5 and sh[\"NL\"] < 0.5\n            print(f\"   P({P_}): shifts (pi) \" + \", \".join(f\"{mu} {v:.3f}\" for mu, v in sh.items()) + f\"; all within tolerance {ok}; partial rule {part}\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## figs2ab-dn-unilateral\n# \"Bilateral coactivation of the deflector nasi predominates in both states, but unilateral activation\n# is more common in foraging than in rearing (3 rats).\"\n\n# %% tag=claim:figs2ab-dn-unilateral\nbil_dn = [s for s in rats_with[\"DN\"] if {\"LDN\", \"RDN\"} <= set(side_by_rat[s])]\nprint(\"rats with left and right DN:\", bil_dn)\nfor wnd in (\"quarter period\", \"same cycle\"):\n    tot = {0: [0, 0], 2: [0, 0]}; per_rat = []\n    for s in bil_dn:\n        q = 0.25 / np.median(cyc_rat[s][\"freq\"])\n        pr = {0: [0, 0], 2: [0, 0]}\n        for i in by_rat[s]:\n            ep = R[i][\"emg_peaks\"]; nm = metas[i][\"emg_desc\"].split(\"|\")\n            kl = [k for k, x in enumerate(nm) if x == \"LDN\"][:1]; kr = [k for k, x in enumerate(nm) if x == \"RDN\"][:1]\n            if not kl or not kr:\n                continue\n            L_ = ep[(ep[\"ch\"] == kl[0]) & ep[\"usable\"]]; R_ = ep[(ep[\"ch\"] == kr[0]) & ep[\"usable\"]]\n            for A_, B_ in ((L_, R_), (R_, L_)):\n                for e in A_:\n                    if e[\"state\"] not in (0, 2):\n                        continue\n                    if wnd == \"quarter period\":\n                        uni = not np.any(np.abs(B_[\"i\"] - e[\"i\"]) <= q * 2000)\n                    else:\n                        uni = e[\"cyc\"] < 0 or not np.any(B_[\"cyc\"] == e[\"cyc\"])\n                    pr[e[\"state\"]][0] += uni; pr[e[\"state\"]][1] += 1\n        for k in (0, 2):\n            tot[k][0] += pr[k][0]; tot[k][1] += pr[k][1]\n        per_rat.append((s, round(pr[0][0] / max(pr[0][1], 1), 3), pr[0][1], round(pr[2][0] / max(pr[2][1], 1), 3), pr[2][1]))\n    uf, ur = tot[0][0] / tot[0][1], tot[2][0] / tot[2][1]\n    print(f\"{wnd}: unilateral fraction foraging {uf:.3f} (n {tot[0][1]}), rearing {ur:.3f} (n {tot[2][1]}); per rat (rat, forage, n, rear, n): {per_rat}\")\nfor rd in (\"c\", \"a\"):\n    for state_ in (0, 2):\n        S = [np.zeros(len(FQ), complex), np.zeros(len(FQ)), np.zeros(len(FQ)), 0]\n        for s in bil_dn:\n            for i in by_rat[s]:\n                kl = emg_key(i, \"DN\", \"L\")[:1]; kr = emg_key(i, \"DN\", \"R\")[:1]\n                if kl and kr:\n                    key = (min(kl[0], kr[0]), max(kl[0], kr[0]))\n                    e = R[i][\"spec\"].get((key[0], key[1], 2, rd, state_))\n                    if e:\n                        for j in range(3): S[j] = S[j] + e[j]\n                        S[3] += e[3]\n        if S[3]:\n            C = np.abs(S[0]) / np.sqrt(S[1] * S[2]); fq = 11 if state_ == 0 else 8\n            print(f\"variant, L-R DN coherence seg {rd} {'forage' if state_ == 0 else 'rear'}: segments {S[3]} (paper 692/20), C at {fq} Hz {C[np.argmin(abs(FQ - fq))]:.3f}\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## figs2c-dn-ct-order\n# \"Nose twitching is phase-locked to head movement in both states; deflector nasi activation lags\n# clavotrapezius activation in foraging and precedes it in rearing.\"\n\n# %% tag=claim:figs2c-dn-ct-order\ndnct = [s for s in rats if \"LDN\" in side_by_rat[s] and \"LCT\" in side_by_rat[s]]\nprint(\"rats with left DN and left CT:\", dnct)\nfor rd in (\"c\", \"a\"):\n    res_ = {}\n    for state_ in (0, 2):\n        S = [np.zeros(len(FQ), complex), np.zeros(len(FQ)), np.zeros(len(FQ)), 0]\n        for s in dnct:\n            for i in by_rat[s]:\n                kd = emg_key(i, \"DN\", \"L\")[:1]; kc = emg_key(i, \"CT\", \"L\")[:1]\n                if not (kd and kc):\n                    continue\n                a_, b_ = kd[0], kc[0]\n                key = (a_, b_, 2, rd, state_) if (a_, b_, 2, rd, state_) in R[i][\"spec\"] else (b_, a_, 2, rd, state_)\n                e = R[i][\"spec\"].get(key)\n                if e:\n                    s12 = e[0] if key[0] == a_ else np.conj(e[0])  # phase of CT relative to DN\n                    S[0] = S[0] + s12; S[1] = S[1] + (e[1] if key[0] == a_ else e[2]); S[2] = S[2] + (e[2] if key[0] == a_ else e[1]); S[3] += e[3]\n        C = np.abs(S[0]) / np.sqrt(S[1] * S[2]); conf = np.sqrt(1 - 0.05 ** (1 / (2 * 15 * S[3] - 1)))\n        c = dict(C=C, phase=np.angle(S[0]), conf=conf, n=S[3]); res_[state_] = c\n        lo, hi = (8, 14) if state_ == 0 else (6, 11)\n        print(f\"seg {rd} {'forage' if state_ == 0 else 'rear'}: segments {S[3]} (paper 842/87), fraction of {lo}-{hi} Hz significant {frac_sig(c, lo, hi):.2f}, conf {conf:.3f}; \"\n              \"phase of CT relative to DN (positive: CT leads DN, so DN lags) \" + \", \".join(f\"P({P_}) {phase_at(c, state_, P_) / np.pi:+.3f} pi\" for P_ in \"abc\"))\n# sign check of the cross-spectrum convention on a shifted copy\nx = np.random.default_rng(zlib.crc32(b\"liao-2023/figs2c-dn-ct-order\")).standard_normal(800)\ny = np.roll(x, 2)  # y lags x by 10 ms\nJx, Jy = liao.mt_fft(x, 2), liao.mt_fft(y, 2)\nprint(\"sign check: phase of conj(Jx) Jy at 10 Hz for y lagging x =\", round(np.angle((np.conj(Jx) * Jy).mean(0))[np.argmin(abs(FQ - 10))] / np.pi, 3), \"pi (negative: second signal lags)\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## figs2d-ipsilateral-whisk-nose\n# \"During head turns the vibrissa intrinsic and deflector nasi muscles ipsilateral to the turn are more\n# active than the contralateral ones.\"\n\n# %% tag=claim:figs2d-ipsilateral-whisk-nose\ntw = np.arange(-400, 401, 4) / 2000\nfor kind in (\"allo\", \"ego\"):\n    for mu in (\"VI\", \"DN\"):\n        rs = [s for s in rats_with[mu] if {\"L\" + mu, \"R\" + mu} <= set(side_by_rat[s])]\n        n_ok = 0; det = []\n        for s in rs:\n            pk_ = {}\n            for side in \"LR\":\n                for sgn in (1, -1):\n                    S1 = 0; n = 0\n                    for i in by_rat[s]:\n                        e = R[i][\"ipsi\"].get((kind, side + mu, sgn))\n                        if e:\n                            S1 = S1 + e[0]; n += e[2]\n                    if n:\n                        pk_[(side, sgn)] = (S1 / n)[abs(tw) <= 0.1].max()\n            if len(pk_) < 4:\n                continue\n            ok = pk_[(\"R\", 1)] > pk_[(\"L\", 1)] and pk_[(\"L\", -1)] > pk_[(\"R\", -1)]  # CW: right ipsilateral; CCW: left\n            n_ok += ok; det.append((s, round(pk_[(\"R\", 1)] - pk_[(\"L\", 1)], 3), round(pk_[(\"L\", -1)] - pk_[(\"R\", -1)], 3), ok))\n        print(f\"{kind} yaw, {mu}: bilateral rats {len(rs)}, ipsilateral larger for both directions in {n_ok}; (rat, CW ipsi-contra, CCW ipsi-contra, both): {det}\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## Head-turn peaks in the sniff cycle (Figure 6, Figure S3)\n\n# %%\ndef yaw_peaks(state_, fmin, fmax, kind=\"ego\"):\n    rows_ = []\n    for s in torso_rats:\n        for i in by_rat[s]:\n            r = R[i]\n            mp = r[\"move_peaks\"]\n            if len(mp) == 0:\n                continue\n            m_ = (mp[\"kind\"] == kind) & (mp[\"cyc\"] >= 0) & mp[\"usable\"]\n            e = mp[m_]; c = r[\"cycles\"][e[\"cyc\"]]\n            keep = (c[\"freq\"] >= fmin) & (c[\"freq\"] <= fmax) & (liao.state_of(c[\"p_on\"]) == state_) & c[\"usable\"]\n            e = e[keep]\n            fr = r[\"peak_frame\"][m_][keep] if r[\"track\"] is not None else None\n            if r[\"track\"] is not None:\n                tr = r[\"track\"]; okf = (fr >= 0) & (fr < len(tr))\n                rr = np.full(len(e), np.nan); spd = np.full(len(e), np.nan)\n                rad_ = radial(i); v_ = np.hypot(np.gradient(tr[:, 0]), np.gradient(tr[:, 1])) * 20 / liao.parse_ellipse(metas[i][\"img_comments\"])[\"long_axis\"]\n                rr[okf] = 0.5 - rad_[fr[okf]]; spd[okf] = v_[fr[okf]]\n            else:\n                rr = np.full(len(e), np.nan); spd = np.full(len(e), np.nan)\n            for j in range(len(e)):\n                rows_.append((s, e[\"sign\"][j], e[\"phase\"][j], e[\"hty\"][j], abs(e[\"v\"][j]), rr[j], spd[j]))\n    return pd.DataFrame(rows_, columns=[\"rat\", \"sign\", \"phase\", \"angle\", \"speed\", \"wall_dist\", \"loco\"])\n\nYF = yaw_peaks(0, 8, 14)\nYR = yaw_peaks(2, 6, 10)\nprint(\"foraging peaks (8-14 Hz cycles):\", len(YF), \"from\", YF.rat.nunique(), \"rats; rearing peaks (6-10 Hz):\", len(YR), \"from\", YR.rat.nunique(), \"rats\")\nWINDOWS = {\"a (Fig 6C, pi/2 around 0.96 and 4.28 rad)\": ((0.96 - np.pi / 4, 0.96 + np.pi / 4), (4.28 - np.pi / 4, 4.28 + np.pi / 4)),\n           \"b (Fig S3, [0.05, 0.55] pi and [1.1, 1.6] pi)\": ((0.05 * np.pi, 0.55 * np.pi), (1.1 * np.pi, 1.6 * np.pi))}\n\ndef label(D, w):\n    (a0, a1), (b0, b1) = WINDOWS[w]\n    lab = np.where((D.phase >= a0) & (D.phase <= a1), \"INS\", np.where((D.phase >= b0) & (D.phase <= b1), \"EXP\", \"\"))\n    return D.assign(lab=lab)[lab != \"\"]\n\n# %% [markdown]\n# ## fig6bc-two-yaw-clusters\n# \"In foraging, peaks of head-torso yaw velocity, for both CW and CCW turns, fall in two clusters in the\n# sniff cycle, one inspiratory and one expiratory, centred near 0.96 and 4.28 radians (17 rats).\"\n\n# %% tag=claim:fig6bc-two-yaw-clusters\nfor bw in (np.pi / 8, np.pi / 16):\n    edges = np.arange(0, 2 * np.pi + bw / 2, bw); cen = edges[:-1] + bw / 2\n    for sgn, nm in ((1, \"CW\"), (-1, \"CCW\")):\n        h = np.histogram(YF.phase[YF.sign == sgn], edges, density=True)[0]\n        hp = np.r_[h[-1], h, h[0]]\n        pk = _fp(hp)[0] - 1; pk = pk[(pk >= 0) & (pk < len(h))]\n        top = pk[np.argsort(-h[pk])][:2]\n        tops = sorted(cen[top])\n        near = [min(abs(wrap(t - 0.96)) for t in tops), min(abs(wrap(t - 4.28)) for t in tops)]\n        ok = len(top) == 2 and min(abs(wrap(t - 0.96)) for t in tops) <= 0.785 and min(abs(wrap(t - 4.28)) for t in tops) <= 0.785 and abs(wrap(tops[0] - tops[1])) > 0.785\n        print(f\"bin {bw / np.pi:.4f} pi, {nm}: n {np.sum(YF.sign == sgn)}, two largest modes at {np.round(tops, 2)} rad (heights {np.round(h[top], 3)}); \"\n              f\"distance to 0.96 / 4.28: {np.round(near, 2)}; two modes within tolerance: {ok}; density max/min {h.max() / h.min():.2f}\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## fig6de-inward-on-inspiration\n# \"In foraging, whether a head turn falls in inspiration or expiration depends on where the head is\n# relative to the midline (p < 0.001 in 16 of 17 rats); inward turns occur more often in inspiration\n# and outward turns in expiration, for both directions.\"\n\n# %% tag=claim:fig6de-inward-on-inspiration\nfor w in WINDOWS:\n    D = label(YF, w)\n    for mode in (\"separately\", \"pooled\"):\n        nsig = 0; nr = 0\n        for s, Ds in D.groupby(\"rat\"):\n            if mode == \"pooled\":\n                a_, b_ = Ds.angle[Ds.lab == \"INS\"], Ds.angle[Ds.lab == \"EXP\"]\n                if min(len(a_), len(b_)) < 5: continue\n                nr += 1; nsig += stats.ks_2samp(a_, b_).pvalue < 0.001\n            else:\n                ps = []\n                for sgn in (1, -1):\n                    a_, b_ = Ds.angle[(Ds.lab == \"INS\") & (Ds.sign == sgn)], Ds.angle[(Ds.lab == \"EXP\") & (Ds.sign == sgn)]\n                    ps.append(stats.ks_2samp(a_, b_).pvalue if min(len(a_), len(b_)) >= 5 else 1)\n                nr += 1; nsig += all(p < 0.001 for p in ps)\n        med = {(l, sg): D.angle[(D.lab == l) & (D.sign == sg)].median() for l in (\"INS\", \"EXP\") for sg in (1, -1)}\n        dir_ok = med[(\"INS\", -1)] > med[(\"EXP\", -1)] and med[(\"INS\", 1)] < med[(\"EXP\", 1)]\n        print(f\"window {w}, directions {mode}: rats significant at p < 0.001: {nsig} of {nr}; median angle INS-CCW {med[('INS', -1)]:.2f}, EXP-CCW {med[('EXP', -1)]:.2f}, \"\n              f\"INS-CW {med[('INS', 1)]:.2f}, EXP-CW {med[('EXP', 1)]:.2f} deg; direction as stated {dir_ok}\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## figs3ab-rearing-less-evident\n# \"In rearing the dependence of inspiratory versus expiratory turns on head position is less evident,\n# significant for CCW turns (p = 0.0013, 269 INS and 458 EXP) but not for CW turns (p = 0.16, 400 INS\n# and 424 EXP), pooled over 17 rats.\"\n\n# %% tag=claim:figs3ab-rearing-less-evident\nw = list(WINDOWS)[1]\nDR = label(YR, w); DF = label(YF, w)\nfor sgn, nm in ((-1, \"CCW\"), (1, \"CW\")):\n    a_, b_ = DR.angle[(DR.lab == \"INS\") & (DR.sign == sgn)], DR.angle[(DR.lab == \"EXP\") & (DR.sign == sgn)]\n    kr = stats.ks_2samp(a_, b_)\n    af, bf = DF.angle[(DF.lab == \"INS\") & (DF.sign == sgn)], DF.angle[(DF.lab == \"EXP\") & (DF.sign == sgn)]\n    kf = stats.ks_2samp(af, bf)\n    print(f\"{nm} rearing: INS {len(a_)}, EXP {len(b_)}, KS D = {kr.statistic:.3f}, p = {kr.pvalue:.3g}; foraging pooled D = {kf.statistic:.3f} (p = {kf.pvalue:.3g}); rearing D smaller {kr.statistic < kf.statistic}\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## figs3cdef-other-features\n# \"Inspiratory and expiratory head turns also differ in distribution of radial position in the arena (p\n# < 0.01 in 5 of 17 rats), locomotion speed (p < 0.001 in 11 of 17) and head-turn speed (p < 0.001 in 16\n# of 17).\"\n\n# %% tag=claim:figs3cdef-other-features\nfor w in WINDOWS:\n    D = label(YF, w)\n    for mode in (\"pooled\", \"separately\"):\n        cnt = {}\n        for feat, alpha in ((\"wall_dist\", 0.01), (\"loco\", 0.001), (\"speed\", 0.001)):\n            n_ = 0; nr = 0\n            for s, Ds in D.groupby(\"rat\"):\n                groups = [Ds] if mode == \"pooled\" else [Ds[Ds.sign == 1], Ds[Ds.sign == -1]]\n                ps = []\n                for G in groups:\n                    a_, b_ = G[feat][G.lab == \"INS\"].dropna(), G[feat][G.lab == \"EXP\"].dropna()\n                    if min(len(a_), len(b_)) >= 5:\n                        ps.append(stats.ks_2samp(a_, b_).pvalue)\n                if ps:\n                    nr += 1; n_ += any(p < alpha for p in ps)\n            cnt[feat] = (n_, nr)\n        print(f\"window {w}, directions {mode}: rats significant (n, rats tested) radial {cnt['wall_dist']}, locomotion {cnt['loco']}, head-turn speed {cnt['speed']}\")\nprint(\"rats with tracking among torso rats:\", sorted(set(YF.dropna(subset=['wall_dist']).rat)))\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## figs3f-expiratory-turns-faster\n# \"The maximal head speed is in general greater in expiratory turns than in inspiratory turns.\"\n\n# %% tag=claim:figs3f-expiratory-turns-faster\nfor w in WINDOWS:\n    D = label(YF, w)\n    m_ = D.groupby([\"rat\", \"lab\"]).speed.median().unstack()\n    print(f\"window {w}: rats with EXP median > INS median {int((m_.EXP > m_.INS).sum())} of {len(m_)}; pooled medians EXP {D.speed[D.lab == 'EXP'].median():.1f}, INS {D.speed[D.lab == 'INS'].median():.1f} deg/s\")\n    print(\"   per-rat medians (INS, EXP):\", [(k, round(v.INS, 1), round(v.EXP, 1)) for k, v in m_.iterrows()])\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## figs3g-bilateral-coactivation\n# \"Left and right neck muscles are coactivated, their cross-correlation peaking at zero lag for all five\n# muscles; the cleidomastoid alone also shows peaks at plus and minus 0.25 s, tied to slow head\n# orientation.\"\n\n# %% tag=claim:figs3g-bilateral-coactivation\nxl = np.arange(-100, 101) / 200.0\nfor which, j in ((\"Pearson\", 0), (\"cross-covariance\", 2)):\n    for mu in NECK:\n        rs = [s for s in rats_with[mu] if {\"L\" + mu, \"R\" + mu} <= set(side_by_rat[s])]\n        per = []\n        for s in rs:\n            S1 = 0; S2 = 0; n = 0\n            for i in by_rat[s]:\n                e = R[i][\"xcorr\"].get(mu)\n                if e and e[3]:\n                    S1 = S1 + e[j]; S2 = S2 + e[1]; n += e[3]\n            if n:\n                m_ = S1 / n; se = np.sqrt(np.maximum(S2 / n - (S1 / n) ** 2, 0) / n) if j == 0 else np.zeros_like(m_)\n                k = np.argmax(m_)\n                side_pk = []\n                for c0 in (-0.25, 0.25):\n                    wnd = np.abs(xl - c0) <= 0.05\n                    kk = np.where(wnd)[0][np.argmax(m_[wnd])]\n                    trough = m_[(np.abs(xl) > 0.03) & (np.abs(xl) < abs(c0))].min() if True else 0\n                    is_max = 0 < kk < len(m_) - 1 and m_[kk] >= m_[kk - 1] and m_[kk] >= m_[kk + 1] and abs(xl[kk] - c0) <= 0.025\n                    side_pk.append(bool(is_max and m_[kk] - trough > 2 * se[kk]))\n                per.append((s, n, round(xl[k], 3), side_pk))\n        print(f\"{which} {mu}: bilateral rats {len(rs)}; (rat, segments, lag of largest peak s, side peaks at -0.25/+0.25 s): {per}\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## model-neck-three-oscillators\n# \"In the three-oscillator model, with neck intrinsic frequency 9.5 Hz and breathing at 11 Hz (foraging)\n# or 8 Hz (rearing), a delay of 20 ms with coupling 19.2 rad/s gives a phase shift of pi between\n# states, and an inhibitory neck-neck coupling of -13.2 rad/s gives the -0.75 pi offset between neck\n# groups.\"\n\n# %% tag=claim:model-neck-three-oscillators\nwN, wF, wR = 19 * np.pi, 22 * np.pi, 16 * np.pi\n\ndef shift_eq(GB, tau, k):\n    \"\"\"Eq (30) for k = 2, Eq (31) for k = 1: alpha_forage - alpha_rear.\"\"\"\n    return (np.arcsin(k * (wN - wF) / GB) - np.arcsin(k * (wN - wR) / GB) - (wF - wR) * tau)\n\nfor target in (np.pi, -np.pi):\n    sols = []\n    G = np.linspace(2 * abs(wN - wF) + 1e-6, 200, 400000)\n    v = shift_eq(G, 0.020, 2) - target\n    k = np.where(np.diff(np.sign(v)) != 0)[0]\n    print(f\"Eq (30), tau = 20 ms, shift {target / np.pi:+.0f} pi: Gamma_B solutions (rad/s) {np.round(G[k], 2)}; bound Gamma_B >= {2 * abs(wN - wF):.2f}\")\nfor wB, nm in ((wF, \"foraging\"), (wR, \"rearing\")):\n    for branch in (\"principal\", \"second\"):\n        b = -0.75 * np.pi\n        s_ = np.sin(b) if branch == \"principal\" else np.sin(np.pi - b)\n        GN = (wN - wB) / s_\n        print(f\"Eq (23), beta = -0.75 pi, omega_B {nm}, {branch} branch: Gamma_N = {GN:.2f} rad/s (|Gamma_N| {abs(GN):.2f})\")\nfor tau in (0.015, 0.020, 0.025):\n    G = np.linspace(2 * abs(wN - wF) + 1e-6, 200, 400000); v = np.abs(shift_eq(G, tau, 2)) - np.pi\n    k = np.where(np.diff(np.sign(v)) != 0)[0]\n    print(f\"   |shift| = pi at tau {tau * 1000:.0f} ms: Gamma_B {np.round(G[k], 2)}\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## model-nose-two-oscillators\n# \"In the two-oscillator model of breathing driving the nose, a delay of 10 ms with coupling 11.8 rad/s\n# gives the 0.65 pi phase shift of the deflector nasi between states.\"\n\n# %% tag=claim:model-nose-two-oscillators\nG = np.linspace(abs(wN - wF) + 1e-6, 200, 400000)\nfor tgt in (0.65 * np.pi, -0.65 * np.pi):\n    v = shift_eq(G, 0.010, 1) - tgt\n    k = np.where(np.diff(np.sign(v)) != 0)[0]\n    print(f\"Eq (31), tau = 10 ms, shift {tgt / np.pi:+.2f} pi: Gamma_B solutions {np.round(G[k], 2)} rad/s; bound Gamma_B >= {abs(wN - wF):.2f}\")\nv = np.abs(shift_eq(G, 0.010, 1)); print(\"range of |shift| over Gamma_B at tau = 10 ms:\", np.round([v.min() / np.pi, v.max() / np.pi], 3), \"pi\")\n\n# %% [markdown]\n# **Result: ...**\n\n# %% [markdown]\n# ## Summary\n# (filled after the run)\n\n# %%\nprint(f\"total run time {(time.time() - T0) / 60:.1f} min; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/nb_src.py (file state is current in your context — no need to Read it back)
```

**Agent**

The cross-spectrum keys for EMG pairs are strings (`emgK`). Fixing the DN left-right lookup, then running the whole script against the cache.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('nb_src.py').read()
s=s.replace('''                    key = (min(kl[0], kr[0]), max(kl[0], kr[0]))
                    e = R[i]["spec"].get((key[0], key[1], 2, rd, state_))''','''                    key = sorted([kl[0], kr[0]], key=lambda z: int(z[3:]))
                    e = R[i]["spec"].get((key[0], key[1], 2, rd, state_))''')
open('nb_src.py','w').write(s)
# dev script
import re
code=[]
for block in re.split(r"^# %%", s, flags=re.M)[1:]:
    head,_,body=block.partition("\n")
    if "[markdown]" in head: continue
    code.append(f"print('=== CELL', {head.strip()!r})\n"+body)
dev="\n".join(code)
dev=dev.replace('metas = liao.read_all_meta()\nR = liao.reduce_all(metas)','''import pickle, os
metas = pickle.load(open(os.environ["TMPDIR"] + "/metas.pkl", "rb"))
R = [pickle.load(open(os.environ["TMPDIR"] + "/red/" + m["path"].replace("/", "__") + ".pkl", "rb")) for m in metas]''')
open('dev.py','w').write(dev)
EOF
. work/bin/activate && cd entries/liao-2023 && date -u && timeout 1500 python $TMPDIR/dev.py 2>&1 | tail -150; date -u
```

```
Wed Dec  9 07:04:31 UTC 2026
=== CELL 
Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 7, in <module>
    import liao
ModuleNotFoundError: No module named 'liao'
Wed Dec  9 07:04:35 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/work/bin/activate && PYTHONPATH=. timeout 1500 python $TMPDIR/dev.py 2>&1 | tail -200; date -u
```

```
=== CELL 
495 files read and reduced in 1 s; peak memory of this process 1.31 GB
=== CELL 
=== CELL tag=sanity
       rat  files  minutes raw_rate_hz  torso_files  tracking_files  trial_files              emg  usable  sex weight_g
0   SLR087     24     81.2   [40000.0]           24              24           24                    0.917  [F]    [268]
1   SLR089     26     99.8   [40000.0]           26              26           23                    0.865  [F]    [322]
2   SLR090     24     95.5   [40000.0]           24              24           23                    0.625  [F]    [284]
3   SLR092     26    107.0   [40000.0]           26              26           26                    0.904  [F]    [339]
4   SLR093     22     99.3   [40000.0]           22              22           22                    0.911  [F]    [425]
5   SLR094     16     69.8   [20000.0]            0               0            0          LSP RSP   0.796  [F]    [275]
6   SLR095     26    119.0   [40000.0]           26              26           26                    0.865  [F]    [402]
7   SLR096     17     83.2   [20000.0]            0              17           17  LCT LSP RCT RSP   0.772  [F]    [277]
8   SLR097     20     99.2   [20000.0]            0              20           19  LCT LSP RCT RSP   0.832  [F]    [293]
9   SLR099     13     70.0   [20000.0]            0               0           13  LNL LVI RDN RNL   0.947  [F]    [358]
10  SLR100     14     76.0   [20000.0]            0               0           14      LDN LNS RDN   0.857  [F]    [305]
11  SLR102     15     76.0   [20000.0]           15              15           13          LCT RCT   0.954  [F]    [401]
12  SLR103     13     75.3   [20000.0]           13              13           13          LCT RCT   0.781  [F]    [342]
13  SLR105     17    106.0   [20000.0]           17              17            0          LCT RCT   0.792  [F]    [283]
14  SLR106     13     80.2   [20000.0]           13              13            0         
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('nb_src.py').read()
s=s.replace('''def radial(i):
    tr = R[i]["track"]
    e = liao.parse_ellipse(metas[i]["img_comments"])
    # centre (X0, -Y0) in image pixels (the stored Y0 is negative); radius scale: the long axis is the 1 m diameter
    rr = np.hypot(tr[:, 0] - e["X0"], tr[:, 1] + e["Y0"]) / e["long_axis"]
    return rr''','''from scipy.spatial import ConvexHull

def arena(i):
    """Centre (x, y) and 1 m diameter in pixels: the ellipse in the ImageSeries comments (centre (X0, -Y0),
    as the stored Y0 is negative; diameter its long axis); where a file has none, a least-squares circle
    through the convex hull of the tracked positions (claims file, fig1j criterion, an assumption)."""
    e = liao.parse_ellipse(metas[i]["img_comments"])
    if "X0" in e:
        return e["X0"], -e["Y0"], e["long_axis"], True
    tr = R[i]["track"]; P = tr[:, :2][np.isfinite(tr[:, :2]).all(1)]
    H = P[ConvexHull(P).vertices]
    A_ = np.c_[2 * H, np.ones(len(H))]; b_ = (H ** 2).sum(1)
    cx, cy, c0 = np.linalg.lstsq(A_, b_, rcond=None)[0]
    return cx, cy, 2 * np.sqrt(c0 + cx ** 2 + cy ** 2), False

def radial(i):
    tr = R[i]["track"]
    cx, cy, dia, _ = arena(i)
    return np.hypot(tr[:, 0] - cx, tr[:, 1] - cy) / dia''')
s=s.replace('''track_rats = [s for s in rats if any(R[i]["track"] is not None for i in by_rat[s])]''','''track_rats = [s for s in rats if any(R[i]["track"] is not None for i in by_rat[s])]
src = [arena(i)[3] for i in range(len(R)) if R[i]["track"] is not None]
print("files with tracking", len(src), "; arena ellipse in the file", sum(src), "; circle fitted to the tracking", len(src) - sum(src))
cmp_ = [(arena(i)[2], liao.parse_ellipse(metas[i]["img_comments"])["long_axis"]) for i in range(len(R)) if R[i]["track"] is not None and arena(i)[3]][:0]''')
s=s.replace('''print("36-column length / raw length, s:", np.round(np.percentile([m["n36"] / 2000 - m["n_raw"] / 11 / m["raw_rate"] for m in metas], [0, 50, 100]), 2))''','''dl = [m["n36"] / 2000 - m["n_raw"] / len(m["raw_desc"].split("|")) / m["raw_rate"] for m in metas]
print("36-column duration minus raw duration per channel, s, percentiles 0/50/100:", np.round(np.percentile(dl, [0, 50, 100]), 2))
pp = np.concatenate([r["pitch100"] for r in R])
print("head pitch samples outside -90 to 90 deg:", int(np.sum(np.abs(pp) > 90)), "of", len(pp), "in", sum(np.any(np.abs(r["pitch100"]) > 90) for r in R), "files")''')
s=s.replace('''def fit3(x, y):
    p0 = [0.6, -35, 12, 0.3, 10, 15, 0.1, 55, 10]
    lo = [0, -90, 1, 0, -40, 1, 0, 20, 1]; hi = [1, -5, 40, 1, 40, 40, 1, 90, 40]
    p, _ = optimize.curve_fit(g3, x, y, p0=p0, bounds=(lo, hi), maxfev=20000)
    r2 = 1 - np.sum((y - g3(x, *p)) ** 2) / np.sum((y - y.mean()) ** 2)''','''def fit3(x, y):
    """Least-squares fit from several starting points (a standard choice); the best r2 is kept."""
    lo = [0, -90, 1, 0, -60, 1, 0, -20, 1]; hi = [1, 0, 60, 1, 60, 60, 1, 90, 60]
    best = None
    for p0 in ([0.6, -35, 12, 0.3, 10, 15, 0.1, 55, 10], [0.5, -40, 10, 0.3, -10, 20, 0.2, 40, 20],
               [0.7, -30, 15, 0.2, 15, 15, 0.1, 60, 8], [0.4, -45, 8, 0.4, -25, 20, 0.2, 30, 25]):
        try:
            p, _ = optimize.curve_fit(g3, x, y, p0=p0, bounds=(lo, hi), maxfev=20000)
        except RuntimeError:
            continue
        r2_ = 1 - np.sum((y - g3(x, *p)) ** 2) / np.sum((y - y.mean()) ** 2)
        if best is None or r2_ > best[1]:
            best = (p, r2_)
    p, r2 = best''')
s=s.replace('''pitch_by_rat = {s: np.concatenate([R[i]["pitch100"][R[i]["usable100"]] for i in by_rat[s]]) for s in rats}''','''pitch_by_rat = {s: np.concatenate([R[i]["pitch100"][R[i]["usable100"]] for i in by_rat[s]]) for s in rats}
pitch_by_rat = {s: v[np.abs(v) <= 90] for s, v in pitch_by_rat.items()}  # values outside +-90 deg are not pitch angles''')
open('nb_src.py','w').write(s)
EOF
grep -n "cmp_" $TMPDIR/nb_src.py | head -2
```

```
426:cmp_ = [(arena(i)[2], liao.parse_ellipse(metas[i]["img_comments"])["long_axis"]) for i in range(len(R)) if R[i]["track"] is not None and arena(i)[3]][:0]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i '/^cmp_ = /d' nb_src.py && python - <<'EOF'
import re
s=open('nb_src.py').read()
code=[]
for block in re.split(r"^# %%", s, flags=re.M)[1:]:
    head,_,body=block.partition("\n")
    if "[markdown]" in head: continue
    code.append(f"print('=== CELL', {head.strip()!r})\n"+body)
dev="\n".join(code)
dev=dev.replace('metas = liao.read_all_meta()\nR = liao.reduce_all(metas)','''import pickle, os
metas = pickle.load(open(os.environ["TMPDIR"] + "/metas.pkl", "rb"))
R = [pickle.load(open(os.environ["TMPDIR"] + "/red/" + m["path"].replace("/", "__") + ".pkl", "rb")) for m in metas]''')
open('dev.py','w').write(dev)
EOF
. work/bin/activate && cd entries/liao-2023 && PYTHONPATH=. timeout 1500 python $TMPDIR/dev.py 2>&1 | grep -v "^ *[0-9]* *SLR" | tail -230; date -u
```

```
6   sample  allo_yaw  forage   cw    33   49.66    3.88    -18.0     True    True
7   sample  allo_yaw  forage  ccw    33   41.36    3.41    -23.0     True    True
8   sample  allo_yaw  forage  sum    33   19.69    3.35     -5.0     True    True
9   sample  allo_yaw    rear   cw    32   13.72    2.14    -15.0     True    True
10  sample  allo_yaw    rear  ccw    32   11.26    2.31    -20.0     True    True
11  sample  allo_yaw    rear  sum    32    2.66    2.91    -12.0    False   False
12    slow   ego_yaw  forage   cw    17   77.89    6.30    -17.0     True    True
13    slow   ego_yaw  forage  ccw    17   65.93    6.20    -24.0     True    True
14    slow   ego_yaw  forage  sum    17   16.18    3.48     -2.0     True    True
15    slow   ego_yaw    rear   cw    15   32.80    4.94     -9.0    False   False
16    slow   ego_yaw    rear  ccw    15   29.04    5.00    -16.0    False   False
17    slow   ego_yaw    rear  sum    15    2.86    4.95     -4.0    False   False
18    slow  allo_yaw  forage   cw    33  117.61    6.00    -17.0     True    True
19    slow  allo_yaw  forage  ccw    33  100.49    5.62    -22.0     True    True
20    slow  allo_yaw  forage  sum    33   19.69    3.35     -5.0     True    True
21    slow  allo_yaw    rear   cw    32   36.76    3.63    -13.0     True    True
22    slow  allo_yaw    rear  ccw    32   34.15    3.60    -14.0    False   False
23    slow  allo_yaw    rear  sum    32    2.66    2.91    -12.0    False   False
split by sample sign: CW and CCW locked in all 8 cases: True; sum never locked: False
split by slow sign: CW and CCW locked in all 8 cases: False; sum never locked: False
[... 211 more lines not kept]
```

**Agent**

Most claim cells now run (clock 07:11). One more fix: locomotion speed should use the same arena scale as the fallback. Re-running to see the remaining cells and the early ones I haven't seen yet.

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's|\* 20 / liao.parse_ellipse(metas\[i\]\["img_comments"\])\["long_axis"\]|* 20 / arena(i)[2]|' nb_src.py && python - <<'EOF'
import re
s=open('nb_src.py').read()
code=[]
for block in re.split(r"^# %%", s, flags=re.M)[1:]:
    head,_,body=block.partition("\n")
    if "[markdown]" in head: continue
    code.append(f"print('=== CELL', {head.strip()!r})\n"+body)
dev="\n".join(code)
dev=dev.replace('metas = liao.read_all_meta()\nR = liao.reduce_all(metas)','''import pickle, os
metas = pickle.load(open(os.environ["TMPDIR"] + "/metas.pkl", "rb"))
R = [pickle.load(open(os.environ["TMPDIR"] + "/red/" + m["path"].replace("/", "__") + ".pkl", "rb")) for m in metas]''')
open('dev.py','w').write(dev)
EOF
. work/bin/activate && cd entries/liao-2023 && PYTHONPATH=. timeout 1500 python $TMPDIR/dev.py > $TMPDIR/dev.out 2>&1; grep -n -A12 "claim:fig1f\|claim:fig1j\|claim:fig2abc" $TMPDIR/dev.out | head -80; grep -n "36-column duration\|outside -90" $TMPDIR/dev.out; sed -n '/claim:fig2d-yaw-locked/,/^ *5 /p' $TMPDIR/dev.out; sed -n '/=== CELL $/,$p' $TMPDIR/dev.out | tail -75; date -u
```

```
80:=== CELL tag=claim:fig1f-pitch-three-gaussians
81-                           rats  bin_deg                pooling  forage_thr  rear_thr      r2                 means                sds                weights  within_tol
82-0                   all 33 rats        1         samples pooled      -31.19     18.93  0.9986  [-41.7, -26.0, 39.2]  [9.4, 27.8, 24.7]  [0.322, 0.516, 0.175]       False
83-1                   all 33 rats        1  rats weighted equally      -31.27     18.30  0.9983  [-41.7, -26.3, 38.8]  [9.4, 27.9, 25.4]  [0.317, 0.515, 0.181]       False
84-2                   all 33 rats        2         samples pooled      -31.17     19.05  0.9986  [-41.8, -25.9, 39.3]  [9.4, 27.9, 24.6]  [0.322, 0.516, 0.174]       False
85-3                   all 33 rats        2  rats weighted equally      -31.25     18.48  0.9984  [-41.7, -26.2, 38.9]  [9.5, 27.9, 25.3]   [0.318, 0.516, 0.18]       False
86-4  29 rats with most pitch data        1         samples pooled      -31.13     18.99  0.9986  [-41.9, -25.8, 39.1]  [9.5, 27.9, 24.5]  [0.325, 0.513, 0.175]       False
87-5  29 rats with most pitch data        1  rats weighted equally      -30.98     20.14  0.9983  [-42.0, -25.3, 39.8]  [9.7, 28.6, 24.5]  [0.326, 0.515, 0.172]       False
88-6  29 rats with most pitch data        2         samples pooled      -31.11     19.12  0.9986  [-41.9, -25.7, 39.2]  [9.5, 28.0, 24.5]  [0.325, 0.513, 0.174]       False
89-7  29 rats with most pitch data        2  rats weighted equally      -30.95     20.34  0.9984  [-42.0, -25.2, 39.9]  [9.8, 28.6, 24.4]  [0.326, 0.516, 0.171]       False
90-usable pitch samples (100 Hz): 13347372 ; rats left out of the 29: ['SLR112', 'SLR111', 'SLR126', 'SLR110']
91-=== CELL tag=claim:fig1g-yaw-single-gaussian
92-torso rats: 17
--
123:=== CELL tag=claim:fig1j-rearing-near-wall
124-files with tracking 302 ; arena ellipse in the file 291 ; circle fitted to the tracking 11
125-rats with tracking: 19 ; torso-sensor rats among them: 17
126-radia
[... 109 more lines not kept]
```

**Agent**

The full analysis runs in 3 minutes on the cache (clock 07:14). Two things look wrong: radial distances reach 1.18 m in a 0.5 m-radius arena, and SLR100 gives no DN peaks. Checking both.

**Agent calls Bash**

```bash
. $TMPDIR/work/bin/activate && cd $TMPDIR && python - <<'EOF'
import pickle, numpy as np, sys, collections
sys.path.insert(0,'entries/liao-2023'); import liao
metas=pickle.load(open('metas.pkl','rb'))
rows=collections.defaultdict(list)
for m in metas:
    R=pickle.load(open('red/'+m['path'].replace('/','__')+'.pkl','rb'))
    if R['track'] is None: 
        if m['subject']=='SLR100':
            ep=R['emg_peaks']; print('SLR100', m['emg_desc'], R['emg'], np.unique(ep['ch'],return_counts=True), np.unique(ep['state'],return_counts=True))
        continue
    e=liao.parse_ellipse(m['img_comments']); tr=R['track']
    if 'X0' not in e: continue
    r=np.hypot(tr[:,0]-e['X0'], tr[:,1]+e['Y0'])/e['long_axis']
    rows[m['subject']].append((round(np.median(r),2), round(np.percentile(r,99),2), round(e['X0']), round(e['Y0']), round(e['long_axis']), round(np.nanmin(tr[:,0])),round(np.nanmax(tr[:,0])),round(np.nanmin(tr[:,1])),round(np.nanmax(tr[:,1]))))
for s,v in rows.items(): print(s, v[:3], 'n',len(v), 'files r99>0.6:', sum(x[1]>0.6 for x in v))
EOF
```

```
SLR100 LNS|LDN|RDN|RDN ['LNS', 'LDN', 'RDN', 'RDN'] (array([], dtype=int64), array([], dtype=int64)) (array([], dtype=int64), array([], dtype=int64))
SLR100 LNS|LDN|RDN|RDN ['LNS', 'LDN', 'RDN', 'RDN'] (array([], dtype=int64), array([], dtype=int64)) (array([], dtype=int64), array([], dtype=int64))
SLR100 LNS|LDN|RDN|RDN ['LNS', 'LDN', 'RDN', 'RDN'] (array([], dtype=int64), array([], dtype=int64)) (array([], dtype=int64), array([], dtype=int64))
SLR100 LNS|LDN|RDN|RDN ['LNS', 'LDN', 'RDN', 'RDN'] (array([], dtype=int64), array([], dtype=int64)) (array([], dtype=int64), array([], dtype=int64))
SLR100 LNS|LDN|RDN|RDN ['LNS', 'LDN', 'RDN', 'RDN'] (array([], dtype=int64), array([], dtype=int64)) (array([], dtype=int64), array([], dtype=int64))
SLR100 LNS|LDN|RDN|RDN ['LNS', 'LDN', 'RDN', 'RDN'] (array([], dtype=int64), array([], dtype=int64)) (array([], dtype=int64), array([], dtype=int64))
SLR100 LNS|LDN|RDN|RDN ['LNS', 'LDN', 'RDN', 'RDN'] (array([], dtype=int64), array([], dtype=int64)) (array([], dtype=int64), array([], dtype=int64))
SLR100 LNS|LDN|RDN|RDN ['LNS', 'LDN', 'RDN', 'RDN'] (array([], dtype=int64), array([], dtype=int64)) (array([], dtype=int64), array([], dtype=int64))
SLR100 LNS|LDN|RDN|RDN ['LNS', 'LDN', 'RDN', 'RDN'] (array([], dtype=int64), array([], dtype=int64)) (array([], dtype=int64), array([], dtype=int64))
SLR100 LNS|LDN|RDN|RDN ['LNS', 'LDN', 'RDN', 'RDN'] (array([], dtype=int64), array([], dtype=int64)) (array([], dtype=int64), array([], dtype=int64))
SLR100 LNS|LDN|RDN|RDN ['LNS', 'LDN', 'RDN', 'RDN'] (array([], dtype=int64), array([], dtype=int64)) (array([], dtype=int64), array([], dtype=int64))
SLR100 LNS|LDN|RDN|RDN ['LNS', 'LDN', 'RDN', 'RDN'] (array([], dtype=int64), array([], dtype=int64)) (array([], dtype=int64), array([], dtype=int64))
SLR100 LNS|LDN|RDN|RDN ['LNS', 'LDN', 'RDN', 'RDN'] (array([], dtype=int64), array([], dtype=int64)) (array([], dtype=int64), array([], dtype=int64))
SLR100 LNS|LDN|RDN|RDN ['LNS', 'LDN', 'RDN', 'RDN'
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/work/bin/activate && cd $TMPDIR && python - <<'EOF'
import pickle, sys
sys.path.insert(0,'entries/liao-2023'); import liao
metas=pickle.load(open('metas.pkl','rb'))
for s in ['SLR100','SLR099','SLR116']:
    m=[x for x in metas if x['subject']==s][0]
    f,_=liao.open_nwb(m['asset_id']); p=liao.percentiles(f)
    print(s, sorted(set(k.split('|')[0] for k in p)), {k:round(v,4) for k,v in p.items() if k.endswith('pct90') or k.endswith('pctstd')})
    d=f[liao.M36]; a=d[200000:240000]; import numpy as np; print(np.round(np.percentile(a[:,2:6],[50,90,99.99],axis=0),4))
EOF
```

```
SLR100 ['h_-27', 'h_-28', 'h_-29', 'h_27', 'h_28', 'h_29', 'h_3', 'h_4', 'h_5', 'h_6'] {'h_-27|pct90': 95.3175, 'h_-27|pctstd': 103.3601, 'h_-28|pct90': 104.6733, 'h_-28|pctstd': 91.8117, 'h_-29|pct90': 102.8941, 'h_-29|pctstd': 313.075, 'h_27|pct90': 110.3437, 'h_27|pctstd': 103.3601, 'h_28|pct90': 108.8801, 'h_28|pctstd': 91.8117, 'h_29|pct90': 102.637, 'h_29|pctstd': 313.075, 'h_3|pct90': 0.0154, 'h_3|pctstd': 0.0023, 'h_4|pct90': 0.0382, 'h_4|pctstd': 0.016, 'h_5|pct90': 0.0593, 'h_5|pctstd': 0.026, 'h_6|pct90': 0.0153, 'h_6|pctstd': 0.0015}
[[0.0132 0.0143 0.0214 0.0141]
 [0.0164 0.0403 0.0649 0.0157]
 [0.0489 0.137  0.234  0.0324]]
SLR099 ['h_-27', 'h_-28', 'h_-29', 'h_27', 'h_28', 'h_29', 'h_3', 'h_4', 'h_5', 'h_6'] {'h_-27|pct90': 123.2468, 'h_-27|pctstd': 100.6799, 'h_-28|pct90': 110.5759, 'h_-28|pctstd': 97.565, 'h_-29|pct90': 78.8149, 'h_-29|pctstd': 199.627, 'h_27|pct90': 80.1573, 'h_27|pctstd': 100.6799, 'h_28|pct90': 112.5707, 'h_28|pctstd': 97.565, 'h_29|pct90': 77.6035, 'h_29|pctstd': 199.627, 'h_3|pct90': 0.0189, 'h_3|pctstd': 0.004, 'h_4|pct90': 0.0194, 'h_4|pctstd': 0.0047, 'h_5|pct90': 0.0219, 'h_5|pctstd': 0.0077, 'h_6|pct90': 0.0185, 'h_6|pctstd': 0.0043}
[[0.0149 0.0129 0.0136 0.0132]
 [0.0211 0.0186 0.0249 0.021 ]
 [0.0553 0.0494 0.1892 0.0624]]
SLR116 ['h_-27', 'h_-28', 'h_-29', 'h_27', 'h_28', 'h_29', 'h_3', 'h_4', 'h_5', 'h_6', 'x_3', 'x_4', 'x_5', 'x_6'] {'h_-27|pct90': 140.3709, 'h_-27|pctstd': 149.1255, 'h_-28|pct90': 141.4419, 'h_-28|pctstd': 122.5304, 'h_-29|pct90': 120.225, 'h_-29|pctstd': 425.6283, 'h_27|pct90': 144.8608, 'h_27|pctstd': 149.1255, 'h_28|pct90': 143.8036, 'h_28|pctstd': 122.5304, 'h_29|pct90': 120.2771, 'h_29|pctstd': 425.6283, 'h_3|pct90': 0.0177, 'h_3|pctstd': 0.0026, 'h_4|pct90': 0.02, 'h_4|pctstd': 0.0047, 'h_5|pct90': 0.0441, 'h_5|pctstd': 0.016, 'h_6|pct90': 0.0431, 'h_6|pctstd': 0.0144, 'x_3|pct90': 0.015, 'x_3|pctstd': 0.0021, 'x_4|pct90': 0.018, 'x_4|pctstd': 0.0051, 'x_5|pct90': 0.0456, 'x_5|pctstd': 0.0185,
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/liao-2023 && python - <<'EOF'
s=open('liao.py').read()
s=s.replace('''        ix = pk(f"x_{k + 3}", a[:, 2 + k], 90, 99.99)''','''        # EMG percentiles are labelled x_3 to x_6 in most rats and only h_3 to h_6 in some (SLR099, SLR100)
        ename = f"x_{k + 3}" if f"x_{k + 3}|pct90" in pct else f"h_{k + 3}"
        ix = pk(ename, a[:, 2 + k], 90, 99.99)''')
open('liao.py','w').write(s)
EOF
grep -n "ename" liao.py; cd $TMPDIR && python - <<'EOF'
s=open('nb_src.py').read()
s=s.replace('''    """Centre (x, y) and 1 m diameter in pixels: the ellipse in the ImageSeries comments (centre (X0, -Y0),
    as the stored Y0 is negative; diameter its long axis); where a file has none, a least-squares circle''','''    """Centre (x, y) and 1 m diameter in pixels: the ellipse in the ImageSeries comments (centre (X0_in, -Y0_in),
    the centre in image coordinates, as the stored Y0_in is negative; X0 and Y0 are in the ellipse's rotated
    frame; diameter its long axis); where a file has none, a least-squares circle''')
s=s.replace('''    if "X0" in e:
        return e["X0"], -e["Y0"], e["long_axis"], True''','''    if "X0_in" in e:
        return e["X0_in"], -e["Y0_in"], e["long_axis"], True''')
open('nb_src.py','w').write(s)
EOF
. work/bin/activate && python - <<'EOF'
import pickle, os, glob
T=os.environ['TMPDIR']; n=0
for fn in glob.glob(T+'/red/*.pkl'):
    o=pickle.load(open(fn,'rb'))
    if o['emg'] and len(o['emg_peaks'])==0:
        os.remove(fn); n+=1
print('removed', n)
EOF
timeout 1200 python $TMPDIR/runall.py; date -u
```

```
274:        ename = f"x_{k + 3}" if f"x_{k + 3}|pct90" in pct else f"h_{k + 3}"
275:        ix = pk(ename, a[:, 2 + k], 90, 99.99)
removed 92
done 84.30284309387207 fails 0
Wed Dec  9 07:16:38 UTC 2026
Shell cwd was reset to
```

**Agent**

92 files were affected, now re-reduced (clock 07:16). Re-running the analysis.

**Agent calls Bash**

```bash
. $TMPDIR/work/bin/activate && cd entries/liao-2023 && python - <<'EOF'
import re, os
T=os.environ['TMPDIR']
s=open(T+'/nb_src.py').read()
code=[]
for block in re.split(r"^# %%", s, flags=re.M)[1:]:
    head,_,body=block.partition("\n")
    if "[markdown]" in head: continue
    code.append(f"print('=== CELL', {head.strip()!r})\n"+body)
dev="\n".join(code).replace('metas = liao.read_all_meta()\nR = liao.reduce_all(metas)','''import pickle, os
metas = pickle.load(open(os.environ["TMPDIR"] + "/metas.pkl", "rb"))
R = [pickle.load(open(os.environ["TMPDIR"] + "/red/" + m["path"].replace("/", "__") + ".pkl", "rb")) for m in metas]''')
open(T+'/dev.py','w').write(dev)
EOF
PYTHONPATH=. timeout 1500 python $TMPDIR/dev.py > $TMPDIR/dev.out 2>&1; grep -A14 "claim:fig1j" $TMPDIR/dev.out; sed -n '/claim:fig3e/,/claim:fig4d/p' $TMPDIR/dev.out | tail -9; sed -n '/claim:fig5a/,/claim:fig5b-neck-c/p' $TMPDIR/dev.out; sed -n '/claim:fig5c/,/claim:fig5d/p' $TMPDIR/dev.out; sed -n '/claim:figs2ab/,/variant/p' $TMPDIR/dev.out; sed -n '/claim:figs3cdef/,/rats with tracking/p' $TMPDIR/dev.out; grep -i "error\|Traceback" $TMPDIR/dev.out; date -u
```

```
=== CELL tag=claim:fig1j-rearing-near-wall
files with tracking 302 ; arena ellipse in the file 291 ; circle fitted to the tracking 11
rats with tracking: 19 ; torso-sensor rats among them: 17
radial distance percentiles 1/50/99/100 (m): [0.046 0.359 0.487 0.54 ]
17 torso rats with tracking (17), bins 0.05 m, per rat and bin: foraging slope -0.451 p=3.5e-11; rearing slope 0.164 p=4.2e-14
17 torso rats with tracking (17), bins 0.05 m, across-rat mean per bin: foraging slope -0.451 p=4.6e-06; rearing slope 0.164 p=4.6e-05
   mean rearing fraction by bin: [0.009 0.017 0.017 0.025 0.038 0.033 0.049 0.052 0.089 0.076]
17 torso rats with tracking (17), bins 0.1 m, per rat and bin: foraging slope -0.446 p=1.2e-06; rearing slope 0.169 p=9.3e-09
17 torso rats with tracking (17), bins 0.1 m, across-rat mean per bin: foraging slope -0.446 p=0.0064; rearing slope 0.169 p=0.011
   mean rearing fraction by bin: [0.015 0.022 0.035 0.051 0.086]
all rats with tracking (19), bins 0.05 m, per rat and bin: foraging slope -0.441 p=8.1e-13; rearing slope 0.157 p=2e-15
all rats with tracking (19), bins 0.05 m, across-rat mean per bin: foraging slope -0.441 p=6.2e-06; rearing slope 0.157 p=3.3e-05
   mean rearing fraction by bin: [0.008 0.016 0.016 0.024 0.035 0.032 0.046 0.05  0.084 0.073]
all rats with tracking (19), bins 0.1 m, per rat and bin: foraging slope -0.435 p=1.5e-07; rearing slope 0.161 p=2e-09
all rats with tracking (19), bins 0.1 m, across-rat mean per bin: foraging slope -0.435 p=0.0085; rearing slope 0.161 p=0.01
        rats  modulated_f  rear_larger
muscle                                
BC         7            7            0
CM         8            8            2
CT        11           10            2
[... 35 more lines not kept]
```

**Agent**

Most outcomes are now clear from the cached run. Checking the Fig 2A to 2C summary table before I write the conclusions.

**Agent calls Bash**

```bash
sed -n '/claim:fig2abc/,/claim:fig2d-yaw-locked/p' $TMPDIR/dev.out | tail -12; grep -A3 "claim:fig1i" $TMPDIR/dev.out | head -3; grep "clock\|lag 0\|correlation peak" $TMPDIR/dev.out
```

```
('SLR113', 557, 1.0, np.float64(0.115), np.float64(0.09), np.True_)
   ('SLR115', 59, 0.88, np.float64(0.122), np.float64(0.026), np.True_)
   ('SLR119', 126, 1.0, np.float64(0.096), np.float64(0.052), np.True_)
   breathing seg_state  rats_tested  rats_meeting  pooled_segments  pooled_frac_sig_8_12  pooled_C_8_12  pooled_C_1_5   conf
0     breath         c           17            15             9813                   1.0          0.062         0.013  0.003
1     breath         a           17            15             2899                   1.0          0.068         0.019  0.006
2  breath_pp         c           17            17             9813                   1.0          0.056         0.021  0.003
3  breath_pp         a           17            17             2899                   1.0          0.062         0.019  0.006
yaw velocity spectrum (7 tapers, foraging, pooled): peak below 5 Hz at 1.5 Hz; peak 8-14 Hz at 9.75 Hz
local maximum in 8-14 Hz (above both 6 and 16 Hz): True
=== CELL 
=== CELL tag=claim:fig2d-yaw-locked-both-states
=== CELL tag=claim:fig1i-foraging-near-food
trials 1189 rats 10 ; status values Counter({0.0: 1179, -1.0: 10})
trial duration percentiles 5/50/95 (s): [ 3.7 25.4 88.3]
files with tracking 301 ; correlation peak at lag 0.65 s (positive: head speed later)
```

**Agent**

Outcomes are settled from the cached run. Clock 07:24. Now adding the finding cells and conclusion text, then building the notebook and entry files.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('nb_src.py').read()
R={}
R['methods-cohort']="**Result: reproduced.** All 33 rats have head-sensor and breathing data and 17 have torso-sensor data (three of them, SLR110, SLR115 and SLR119, in only some files). The rats per muscle are those of the paper (SM 7, CM 8, CT 11, SP 10, BC 7, VI 5, NL 3, DN 7), and 6 rats were sampled at 40 kHz, as the Methods say."
R['fig1f-pitch-three-gaussians']="**Result: not reproduced.** A three-Gaussian fit describes the pitch density well (r2 0.998 in every reading), but its intersections lie near -31 and +19 degrees in all eight readings, against -16.5 and 43.5 degrees; neither threshold is within tolerance."
R['fig1g-yaw-single-gaussian']="**Result: reproduced.** With each file's mean set to zero, a single zero-mean Gaussian fits the head-torso yaw density with SD 18.87 degrees and r2 0.997 (1 degree bins; 18.88 and 0.997 with 2 degree bins), within tolerance of 19.7 and 0.992. Centring per rat fails (SD 62), as the yaw angle's offset differs between a rat's files."
R['fig1h-sniff-frequency-by-state']="**Result: partially reproduced.** The centres match (foraging main component 10.8 Hz, rearing 8.1 Hz, in all three state readings), and 32 or 33 of 33 rats separate the states at p < 0.001 under every test, but the fitted SDs are 1.13 to 1.14 Hz (foraging) and 1.14 to 1.16 Hz (rearing), outside the tolerances of 1.5 and 1.4 Hz. The minor foraging component sits near 7.8 to 8.0 Hz with SD 3.8, not 5.5 Hz."
R['fig1i-foraging-near-food']="**Result: reproduced.** 1,189 trials from 10 rats (paper 1,167 from 10). Foraging exceeds rearing in every bin of the final quarter of the approach in both time readings, and foraging probability rises toward the find (Spearman rho -0.85, p = 4.5e-08, time before the find; -0.73, p = 0.00029, normalised time)."
R['fig1j-rearing-near-wall']="**Result: reproduced.** In the 17 torso-sensor rats, with 5 cm bins, the rearing fraction rises with radial distance (slope 0.164 per m, p = 4.2e-14 over rat and bin values; p = 4.6e-05 over across-rat means) and the foraging fraction falls (slope -0.451, p = 3.5e-11 and 4.6e-06). With 10 cm bins the across-rat-mean regressions give p = 0.0064 and 0.011, above 0.001."
R['fig2abc-yaw-breathing-coherence']="**Result: reproduced.** Pooled over the 17 torso rats, the coherence of head-torso yaw velocity with breathing in foraging exceeds the 0.95 confidence level over all of 8 to 12 Hz, and its mean there (0.062 to 0.068) is above its mean over 1 to 5 Hz (0.013 to 0.021); per rat this holds in 15 of 17 rats (thermocouple) or 17 of 17 (onsets). The coherence values are small. The yaw velocity spectrum peaks at 1.5 Hz and at 9.75 Hz."
R['fig2d-yaw-locked-both-states']="**Result: not reproduced.** With CW and CCW split by the sign of each sample, all eight direction, frame and state averages have an onset-locked peak above 2 SE that repeats at the sniff period, but the CW plus CCW average is also locked in foraging (peak-to-trough 16.2 deg/s against 2 SE of 3.5, head-torso; 19.7 against 3.4, allocentric), so the control fails. Split by the sign of the slow component, the head-torso rearing averages are not locked."
R['fig2d-yaw-lag-difference']="**Result: partially reproduced.** The head-torso yaw velocity peaks lie 19 to 26 ms before onset; foraging minus rearing is +2 ms (CW), +1 ms (CCW) or +1.5 ms (mean) with the sample-sign split, positive but far from 11 ms. The foraging CCW peak (-25 ms) is more than a quarter cycle (22.7 ms) from onset. With the slow-sign split the difference is -8 ms."
R['fig2d-cw-ccw-balance']="**Result: reproduced.** Counting yaw velocity peaks in foraging, the per-rat index averages -0.0004 (SD 0.011, 17 rats) for head-torso turns and -0.0060 (SD 0.017, 33 rats) for allocentric turns, both within the stated spreads. The trial counts are not comparable: the dataset has trial epochs for 12 rats only (1,004 trials in torso rats, 1,189 in all)."
R['fig2e-pitch-phase-shift']="**Result: not reproduced.** The coherence of pitch velocity with breathing is significant over the sniff band in both states, and its phase shifts by 0.70 to 0.83 pi between states over all readings run, outside both pi (0.9 to 1.1) and pi/2 (0.45 to 0.55). The onset-triggered pitch velocity peaks 11 ms before onset in foraging and 22 ms after it in rearing, the opposite order to the statement."
R['fig2d-roll-state-dependent']="**Result: reproduced.** The onset-triggered roll velocity has a locked peak in foraging (peak-to-trough 18.2 deg/s against 2 SE of 3.4, repeating at the sniff period) and none in rearing (6.0 against 8.2). The coherence variant agrees: all of 8 to 14 Hz significant in foraging, 19 to 43% of 6 to 11 Hz in rearing."
R['figs1-neck-locked-to-head']="**Result: reproduced.** For each of the five neck muscles, the coherence of the envelope with head yaw velocity in foraging exceeds the 0.95 confidence level in the 8 to 14 Hz band and at 11 Hz, under both segment readings, and so does the coherence with head-torso yaw velocity in the torso rats. The coherences are small (maxima 0.02 to 0.12)."
R['fig3e-neck-onset-modulation']="**Result: reproduced** under the per-rat reading (R b). In foraging the onset-triggered envelope is modulated above 2 SE in 6 of 7 SM, 8 of 8 CM, 10 of 11 CT, 10 of 10 SP and 7 of 7 BC rats; SM's modulation is larger in rearing in 6 of 7 rats (median ratio 1.6), and CM, CT, SP and BC are larger in foraging in 6 of 8, 9 of 11, 10 of 10 and 7 of 7 rats (median ratios 0.73, 0.46, 0.26, 0.15)."
R['fig4d-orofacial-timing']="**Result: reproduced.** The envelope peak comes later in rearing for NL in 3 of 3 rats (median +24 ms) and DN in 7 of 7 (median +30 ms), while the VI change is a median 0 ms (range -22 to +3 ms), smaller than both."
R['fig5a-neck-subgroups']="**Result: not reproduced.** SM and CM peak in expiration in foraging (about 1.03 to 1.27 pi) and near onset in rearing (SM 0.05 to 0.09 pi, CM 1.78 to 1.94 pi) in three of four readings, but the foraging group difference is -0.84 to -0.92 pi (tolerance -0.675 to -0.825) and the rearing difference departs from it by more than 0.25 pi in every reading; at most two of the four parts hold."
R['fig5b-neck-coherence-significant']="**Result: reproduced, resting on an assumption.** With 4 s segments assigned to a state by their mean pitch (reading S c), all five muscles are significantly coherent with breathing over more than half of 8 to 14 Hz in foraging (100%) and of 6 to 11 Hz in rearing (57 to 100%), for both breathing signals. With segments kept only when every sample lies in the state (reading S a), SM in rearing is significant over 33 to 43% of the band (24 segments), and the claim holds in foraging only."
R['fig5b-neck-phase-shifts']="**Result: not reproduced.** The shifts are SM 0.66 to 0.84, CM 0.81 to 0.93, SP 0.81 to 0.89, BC 0.74 to 0.87 and CT 0.22 to 0.39 pi across the readings; at most one of five is within tolerance in any reading. The pattern of the statement is there (CT shifts least and is in phase with SP and BC in foraging), but the large shifts fall short of pi."
R['fig5c-orofacial-activation-phase']="**Result: not reproduced.** The rearing changes hold (VI nearer onset, NL later, DN in expiration), but in foraging the VI mode lies at 0.81 to 0.91 pi, after the end of inspiration (0.69 pi), NL (0.78 to 0.81 pi) is not later than VI, and the DN density has no pair of maxima in the middle and end of inspiration (maxima at 0.31 to 0.34 and 0.94 to 0.97 pi)."
R['fig5d-orofacial-phase-shifts']="**Result: partially reproduced.** No reading puts all three shifts within tolerance; the DN shift is 0.52 to 0.65 pi and within 0.585 to 0.715 pi in most readings, with VI (0.09 to 0.32 pi) and NL (0.25 to 0.46 pi) both below 0.5 pi, which is the partial rule. With the thermocouple signal, segments by all samples and phase at 11 and 8 Hz: VI 0.090, NL 0.442, DN 0.652 pi."
R['figs2ab-dn-unilateral']="**Result: reproduced.** In the 3 bilateral DN rats, unilateral peaks are a minority in both states and more common in foraging: 0.443 against 0.368 (quarter-period window) and 0.315 against 0.225 (same cycle), pooled; per rat this holds in 2 of 3 rats (SLR117 is the exception). Left-right coherence at the sniffing frequency is lower in foraging (0.476) than in rearing (0.684)."
R['figs2c-dn-ct-order']="**Result: reproduced.** In the 3 rats with left DN and left CT, the coherence is significant over the sniff band in both states (100% and 90% of the band, mean-pitch segments), and the phase reverses: CT leads DN by 0.33 to 0.44 pi in foraging (DN lags) and DN leads CT by 0.36 to 0.63 pi in rearing, in every reading. The sign convention is checked on a shifted copy (second signal lagging gives a negative phase)."
R['figs2d-ipsilateral-whisk-nose']="**Result: reproduced.** Around allocentric head-yaw peaks, the ipsilateral envelope exceeds the contralateral one for both turn directions in 3 of 4 bilateral VI rats and 2 of 3 bilateral DN rats. The head-torso variant cannot be run: no bilateral VI or DN rat has a torso sensor."
R['fig6bc-two-yaw-clusters']="**Result: partially reproduced.** The phase density of head-torso yaw velocity peaks in foraging is bimodal for CW and CCW, with modes at 1.67 to 1.87 rad and 4.81 to 5.01 rad; the inspiratory mode is 0.71 to 0.91 rad from 0.96 (tolerance 0.785) and within tolerance only for CW with pi/16 bins, so the claim holds in part."
R['fig6de-inward-on-inspiration']="**Result: reproduced.** Testing CW and CCW separately, 15 of 17 rats are significant at p < 0.001 in both directions under both windows, and the median head-torso angle is on the side that makes inspiratory turns inward (INS-CCW 7.0 against EXP-CCW -4.2 degrees; INS-CW -6.6 against EXP-CW 3.5). With the directions pooled, 4 or 5 of 17 rats are significant."
R['figs3ab-rearing-less-evident']="**Result: partially reproduced.** The dependence is weaker in rearing (KS D 0.032 CCW and 0.039 CW, against 0.208 and 0.193 in foraging pooled the same way), and CW is not significant (p = 0.146), but CCW is not significant either (p = 0.356). The scan counts (CCW 1,415 INS and 2,010 EXP; CW 1,713 and 1,692) are several times the paper's."
R['figs3cdef-other-features']="**Result: not reproduced.** Head-turn speed differs between INS and EXP turns in 16 of 17 rats (as stated), but radial position differs in 3 (directions pooled) or 12 (separately) rats, against 5, and locomotion speed in 5 or 7 to 8 rats, against 11; only one of the three counts is within tolerance under any reading."
R['figs3f-expiratory-turns-faster']="**Result: reproduced.** The median peak head-torso yaw speed is greater for EXP than for INS turns in 17 of 17 rats and pooled (184 against 125 deg/s), under both windows."
R['figs3g-bilateral-coactivation']="**Result: not reproduced.** The largest left-right cross-correlation peak lies within 0.025 s of zero lag for SP and BC in every rat, but not for all SM rats (SLR114 at 0.45 s Pearson, -0.03 s covariance) or for most CT rats, and CM shows a local maximum near 0.25 s in only one of its two bilateral rats, on one side."
R['model-neck-three-oscillators']="**Result: reproduced.** Eq (30) with tau = 20 ms and a shift of magnitude pi (alpha_forage - alpha_rear = -pi) has the solution Gamma_B = 19.19 rad/s, above the bound of 18.85; Eq (23) with beta = -0.75 pi gives |Gamma_N| = 13.33 rad/s, negative with the rearing breathing frequency and by mutual inhibition, so -13.33, within tolerance of -13.2."
R['model-nose-two-oscillators']="**Result: reproduced.** Eq (31) with tau = 10 ms and a shift of magnitude 0.65 pi has the solution Gamma_B = 11.79 rad/s (bound 9.42), against 11.8."
parts=s.split('# %% [markdown]\n# **Result: ...**')
# order of claims as they appear
ids=re.findall(r"tag=claim:(\S+)", s) if False else None
EOF
echo ok
```

```
ok
Shell cwd was reset to
```

**Agent**

The texts were not saved. Writing them to a file and applying them to the notebook source.

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/results.py",
 "content": "RES = {\n\"methods-cohort\": \"**Result: reproduced.** All 33 rats have head-sensor and breathing data and 17 have torso-sensor data (three of them, SLR110, SLR115 and SLR119, in only some files). The rats per muscle are those of the paper (SM 7, CM 8, CT 11, SP 10, BC 7, VI 5, NL 3, DN 7), and 6 rats were sampled at 40 kHz, as the Methods say.\",\n\"fig1f-pitch-three-gaussians\": \"**Result: not reproduced.** A three-Gaussian fit describes the pitch density well (r2 0.998 in every reading), but its intersections lie near -31 and +18 to +20 degrees in all eight readings, against -16.5 and 43.5 degrees; neither threshold is within tolerance.\",\n\"fig1g-yaw-single-gaussian\": \"**Result: reproduced.** With each file's mean set to zero, a single zero-mean Gaussian fits the head-torso yaw density with SD 18.87 degrees and r2 0.997 (1 degree bins; 18.88 and 0.997 with 2 degree bins), within tolerance of 19.7 and 0.992. Centring per rat fails (SD 62 degrees), as the yaw offset differs between a rat's files.\",\n\"fig1h-sniff-frequency-by-state\": \"**Result: partially reproduced.** The centres match (foraging main component 10.8 Hz, rearing 8.1 Hz, in all three state readings), and 32 or 33 of 33 rats separate the states at p < 0.001 under every test, but the fitted SDs are 1.13 to 1.14 Hz (foraging) and 1.14 to 1.16 Hz (rearing), outside the tolerances around 1.5 and 1.4 Hz. The minor foraging component lies at 7.8 to 8.0 Hz with SD near 3.8 Hz, not at 5.5 Hz.\",\n\"fig1i-foraging-near-food\": \"**Result: reproduced.** 1,189 trials from 10 rats (paper 1,167 from 10). Foraging exceeds rearing in every bin of the final quarter of the approach in both time readings, and foraging probability rises toward the find (Spearman rho -0.85, p = 4.5e-08, time before the find; -0.73, p = 0.00029, normalised time).\",\n\"fig1j-rearing-near-wall\": \"**Result: reproduced.** In the 17 torso-sensor rats, with 5 cm bins, the rearing fraction rises with radial distance (slope 0.164 per m, p = 4.2e-14 over rat and bin values; p = 4.6e-05 over across-rat means) and the foraging fraction falls (slope -0.451, p = 3.5e-11 and 4.6e-06). With 10 cm bins the across-rat-mean regressions give p = 0.0064 and 0.011, above 0.001.\",\n\"fig2abc-yaw-breathing-coherence\": \"**Result: reproduced.** Pooled over the 17 torso rats, the coherence of head-torso yaw velocity with breathing in foraging exceeds the 0.95 confidence level over all of 8 to 12 Hz, and its mean there (0.056 to 0.068) is above its mean over 1 to 5 Hz (0.013 to 0.021); per rat this holds in 15 of 17 rats (thermocouple signal) or 17 of 17 (onsets). The coherence values are small. The yaw velocity spectrum peaks at 1.5 Hz and at 9.75 Hz.\",\n\"fig2d-yaw-locked-both-states\": \"**Result: not reproduced.** With CW and CCW split by the sign of each sample, all eight direction, frame and state averages have an onset-locked peak above 2 SE that repeats at the sniff period, but the CW plus CCW average is also locked in foraging (peak-to-trough 16.2 deg/s against 2 SE of 3.5, head-torso; 19.7 against 3.4, allocentric), so the control fails. Split by the sign of the slow component, the head-torso rearing averages are not locked.\",\n\"fig2d-yaw-lag-difference\": \"**Result: partially reproduced.** The head-torso yaw velocity peaks lie 19 to 26 ms before onset; foraging minus rearing is +2 ms (CW), +1 ms (CCW) or +1.5 ms (mean) with the sample-sign split, positive but far from 11 ms. The foraging CCW peak (-25 ms) is more than a quarter cycle (22.7 ms) from onset. With the slow-sign split the difference is -8 ms.\",\n\"fig2d-cw-ccw-balance\": \"**Result: reproduced.** Counting yaw velocity peaks in foraging, the per-rat index averages -0.0004 (SD 0.011, 17 rats) for head-torso turns and -0.0060 (SD 0.017, 33 rats) for allocentric turns, both within the stated spreads. The trial counts are not comparable: the dataset has trial epochs for 12 rats only (1,004 trials in torso rats, 1,189 in all).\",\n\"fig2e-pitch-phase-shift\": \"**Result: not reproduced.** The coherence of pitch velocity with breathing is significant over the sniff band in both states, and its phase shifts by 0.70 to 0.83 pi between states in every reading run, outside both pi (0.9 to 1.1) and pi/2 (0.45 to 0.55). The onset-triggered pitch velocity peaks 11 ms before onset in foraging and 22 ms after it in rearing, the opposite order to the statement.\",\n\"fig2d-roll-state-dependent\": \"**Result: reproduced.** The onset-triggered roll velocity has a locked peak in foraging (peak-to-trough 18.2 deg/s against 2 SE of 3.4, repeating at the sniff period) and none in rearing (6.0 against 8.2). The coherence variant agrees: all of 8 to 14 Hz significant in foraging, 19 to 43% of 6 to 11 Hz in rearing.\",\n\"figs1-neck-locked-to-head\": \"**Result: reproduced.** For each of the five neck muscles, the coherence of the envelope with head yaw velocity in foraging exceeds the 0.95 confidence level in the 8 to 14 Hz band and at 11 Hz, under both segment readings, and so does the coherence with head-torso yaw velocity in the torso rats. The coherences are small (maxima 0.022 to 0.120).\",\n\"fig3e-neck-onset-modulation\": \"**Result: reproduced** under the per-rat reading (R b). In foraging the onset-triggered envelope is modulated above 2 SE in 6 of 7 SM, 8 of 8 CM, 10 of 11 CT, 10 of 10 SP and 7 of 7 BC rats; SM's modulation is larger in rearing in 6 of 7 rats (median ratio 1.6), and CM, CT, SP and BC are larger in foraging in 6 of 8, 9 of 11, 10 of 10 and 7 of 7 rats (median rearing to foraging ratios 0.73, 0.46, 0.26, 0.15).\",\n\"fig4d-orofacial-timing\": \"**Result: reproduced.** The envelope peak comes later in rearing for NL in 3 of 3 rats (median +24 ms) and DN in 7 of 7 (median +30 ms), while the VI change is a median 0 ms (range -22 to +3 ms), smaller than both.\",\n\"fig5a-neck-subgroups\": \"**Result: not reproduced.** The foraging group difference is -0.84 to -0.92 pi (tolerance -0.675 to -0.825) and the rearing difference departs from it by more than 0.25 pi in every reading; at most two of the four parts hold (SM and CM in expiration in foraging and near onset in rearing in three readings; CT, SP and BC in one).\",\n\"fig5b-neck-coherence-significant\": \"**Result: reproduced, resting on an assumption.** With 4 s segments assigned to a state by their mean pitch (reading S c), all five muscles are significantly coherent with breathing over more than half of 8 to 14 Hz in foraging (96 to 100%) and of 6 to 11 Hz in rearing (57 to 100%), for both breathing signals. With segments kept only when every sample lies in the state (reading S a), SM in rearing is significant over 33 to 43% of the band (24 segments), and the claim holds in foraging only.\",\n\"fig5b-neck-phase-shifts\": \"**Result: not reproduced.** The shifts are SM 0.66 to 0.84, CM 0.81 to 0.93, SP 0.81 to 0.89, BC 0.74 to 0.87 and CT 0.22 to 0.39 pi across the readings; at most one of five is within tolerance in any reading. The pattern of the statement is there (CT shifts least and is in phase with SP and BC in foraging), but the large shifts fall short of pi.\",\n\"fig5c-orofacial-activation-phase\": \"**Result: not reproduced.** The rearing changes hold (VI nearer onset, NL later, DN in expiration), but in foraging the VI mode lies at 0.81 to 0.91 pi, after the end of inspiration (0.69 pi), NL (0.78 to 0.81 pi) is not later than VI, and the DN density has no pair of maxima in the middle and end of inspiration (its maxima are at 0.31 to 0.34 and 0.94 to 0.97 pi).\",\n\"fig5d-orofacial-phase-shifts\": \"**Result: partially reproduced.** No reading puts all three shifts within tolerance. The DN shift is 0.52 to 0.65 pi, within 0.585 to 0.715 pi in most readings, with VI (0.09 to 0.32 pi) and NL (0.25 to 0.46 pi) both below 0.5 pi, which is the partial rule. With the thermocouple signal, segments by all samples and the phase at 11 and 8 Hz: VI 0.090, NL 0.442, DN 0.652 pi.\",\n\"figs2ab-dn-unilateral\": \"**Result: reproduced.** In the 3 bilateral DN rats, unilateral peaks are a minority in both states and more common in foraging: 0.443 against 0.368 (quarter-period window) and 0.315 against 0.225 (same cycle), pooled; per rat this holds in 2 of 3 rats (SLR117 is the exception). Left-right coherence at the sniffing frequency is lower in foraging (0.476) than in rearing (0.684).\",\n\"figs2c-dn-ct-order\": \"**Result: reproduced.** In the 3 rats with left DN and left CT, the coherence is significant over the sniff band in both states (100% and 90% of the band with mean-pitch segments, 100% and 100% with all-sample segments), and the phase reverses: CT leads DN by 0.33 to 0.44 pi in foraging (DN lags) and DN leads CT by 0.36 to 0.63 pi in rearing, in every reading. The sign convention is checked on a shifted copy (a lagging second signal gives a negative phase).\",\n\"figs2d-ipsilateral-whisk-nose\": \"**Result: reproduced.** Around allocentric head-yaw peaks, the ipsilateral envelope exceeds the contralateral one for both turn directions in 3 of 4 bilateral VI rats and 2 of 3 bilateral DN rats. The head-torso variant cannot be run: no bilateral VI or DN rat has a torso sensor.\",\n\"fig6bc-two-yaw-clusters\": \"**Result: partially reproduced.** The phase density of head-torso yaw velocity peaks in foraging is bimodal for CW and CCW, with modes at 1.67 to 1.87 rad and 4.81 to 5.01 rad; the inspiratory mode is 0.71 to 0.91 rad from 0.96 (tolerance 0.785), within tolerance only for CW with pi/16 bins.\",\n\"fig6de-inward-on-inspiration\": \"**Result: reproduced.** Testing CW and CCW separately, 15 of 17 rats are significant at p < 0.001 in both directions under both windows, and the median head-torso angle makes inspiratory turns inward (INS-CCW 7.0 against EXP-CCW -4.2 degrees; INS-CW -6.6 against EXP-CW 3.5). With the directions pooled, 4 or 5 of 17 rats are significant.\",\n\"figs3ab-rearing-less-evident\": \"**Result: partially reproduced.** The dependence is weaker in rearing (KS D 0.032 CCW and 0.039 CW, against 0.208 and 0.193 in foraging pooled the same way), and CW is not significant (p = 0.146), but CCW is not significant either (p = 0.356). The scan counts (CCW 1,415 INS and 2,010 EXP; CW 1,713 and 1,692) are several times the paper's.\",\n\"figs3cdef-other-features\": \"**Result: not reproduced.** Head-turn speed differs between INS and EXP turns in 16 of 17 rats, as stated, but radial position differs in 3 (directions pooled) or 12 (separately) rats, against 5, and locomotion speed in 5 or 7 to 8 rats, against 11; only one of the three counts is within tolerance under any reading.\",\n\"figs3f-expiratory-turns-faster\": \"**Result: reproduced.** The median peak head-torso yaw speed is greater for EXP than for INS turns in 17 of 17 rats and pooled (184 against 125 deg/s), under both windows.\",\n\"figs3g-bilateral-coactivation\": \"**Result: not reproduced.** The largest left-right cross-correlation peak lies within 0.025 s of zero lag for SP and BC in every rat, but not in SLR114 for SM (0.45 s Pearson, -0.03 s covariance) or in most CT rats, and CM shows a local maximum near 0.25 s in only one of its two bilateral rats, on one side, in one of the two measures.\",\n\"model-neck-three-oscillators\": \"**Result: reproduced.** Eq (30) with tau = 20 ms and a shift of magnitude pi (alpha_forage - alpha_rear = -pi) has the solution Gamma_B = 19.19 rad/s, above the bound of 18.85; Eq (23) with beta = -0.75 pi gives |Gamma_N| = 13.33 rad/s, negative with the rearing breathing frequency (and by the mutual inhibition the Methods state), within tolerance of -13.2.\",\n\"model-nose-two-oscillators\": \"**Result: reproduced.** Eq (31) with tau = 10 ms and a shift of magnitude 0.65 pi has the solution Gamma_B = 11.79 rad/s (bound 9.42), against 11.8.\",\n}\n"
}
```

```
File created successfully at: /tmp/claude-1001/results.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import re
exec(open('results.py').read())
s=open('nb_src.py').read()
parts=s.split('**Result: ...**')
out=parts[0]
for p_prev,p in zip(parts[:-1],parts[1:]):
    cid=re.findall(r"tag=claim:(\S+)", p_prev)[-1]
    out+=RES[cid]+p
assert '**Result: ...**' not in out
open('nb_src.py','w').write(out)
print(len(parts)-1, 'results applied')
EOF
```

```
31 results applied
Shell cwd was reset to
```

**Agent**

Adding the finding cells and the summary to the notebook source.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('nb_src.py').read()
find = '''# %% [markdown]
# ## Problems in the data
# Each cell below shows one problem with a few lines of code.

# %% tag=finding-unnamed-columns
f, url = liao.open_nwb(metas[by_rat["SLR116"][0]]["asset_id"])
g_ = f["processing/data_36columns/data_36columns/data_36columns"]
print("module description:", f["processing/data_36columns"].attrs["description"], "| TimeSeries description:", g_.attrs["description"],
      "| comments:", g_.attrs["comments"], "| unit:", g_["data"].attrs["unit"], "| shape:", g_["data"].shape)
X = liao.read_matrix(f, url)[:100000]
print("columns 32-34 identical to columns 26-28 in this file without a torso sensor:", np.array_equal(X[:, 32:35], X[:, 26:29]),
      "; head-torso flag of behavioral_booleans:", f[liao.BOOL][:100000, 1].mean())
f.close()

# %% tag=finding-emg-labels
for s in ("SLR100", "SLR107", "SLR108"):
    i = by_rat[s][0]
    print(s, "| channel labels:", metas[i]["emg_desc"], "| raw labels:", metas[i]["raw_desc"], "| channels with signal:", R[i]["emg"])
print("bilateral CM rats in the dataset:", [s for s in rats_with["CM"] if {"LCM", "RCM"} <= set(side_by_rat[s])], "(paper: 4 bilateral, 4 unilateral)")

# %% tag=finding-percentile-labels
pref = collections.Counter()
for s in rats:
    p_ = liao.percentiles(liao.open_nwb(metas[by_rat[s][0]]["asset_id"])[0])
    pref[" ".join(sorted(set(k.split("|")[0].split("_")[0] + "_" for k in p_)))] += 1
print("label prefixes of signal_percentiles (rats):", dict(pref))
print("no file documents what x_, d_ and h_ or the column numbers refer to; rats without x_ labels have their EMG percentiles only under h_")

# %% tag=finding-arena-ellipse
ell = [liao.parse_ellipse(metas[i]["img_comments"]) for i in range(len(R)) if R[i]["track"] is not None]
has = [e for e in ell if "X0_in" in e]
print("files with tracking:", len(ell), "; with an arena ellipse:", len(has))
print("X0 range", np.round([min(e["X0"] for e in has), max(e["X0"] for e in has)]), "| X0_in range", np.round([min(e["X0_in"] for e in has), max(e["X0_in"] for e in has)]),
      "| Y0_in range", np.round([min(e["Y0_in"] for e in has), max(e["Y0_in"] for e in has)]), "| long_axis range", np.round([min(e["long_axis"] for e in has), max(e["long_axis"] for e in has)]))

# %% tag=finding-trials-tracking
print("rats with trial epochs in general/stimulus:", sum(cohort.trial_files > 0), "of 33; with DeepLabCut tracking:", sum(cohort.tracking_files > 0))
print("rats without tracking:", list(cohort.rat[cohort.tracking_files == 0]))
'''
s=s.replace('''# %% [markdown]
# ## methods-cohort''', find+'''
# %% [markdown]
# ## methods-cohort''')
summ='''# %% [markdown]
# ## Summary
#
# | Claim | Outcome |
# |---|---|
# | methods-cohort | reproduced |
# | fig1f-pitch-three-gaussians | not reproduced |
# | fig1g-yaw-single-gaussian | reproduced |
# | fig1h-sniff-frequency-by-state | partially reproduced |
# | fig1i-foraging-near-food | reproduced |
# | fig1j-rearing-near-wall | reproduced |
# | fig2abc-yaw-breathing-coherence | reproduced |
# | fig2d-yaw-locked-both-states | not reproduced |
# | fig2d-yaw-lag-difference | partially reproduced |
# | fig2d-cw-ccw-balance | reproduced |
# | fig2e-pitch-phase-shift | not reproduced |
# | fig2d-roll-state-dependent | reproduced |
# | figs1-neck-locked-to-head | reproduced |
# | fig3e-neck-onset-modulation | reproduced |
# | fig4d-orofacial-timing | reproduced |
# | fig5a-neck-subgroups | not reproduced |
# | fig5b-neck-coherence-significant | reproduced (assumption) |
# | fig5b-neck-phase-shifts | not reproduced |
# | fig5c-orofacial-activation-phase | not reproduced |
# | fig5d-orofacial-phase-shifts | partially reproduced |
# | figs2ab-dn-unilateral | reproduced |
# | figs2c-dn-ct-order | reproduced |
# | figs2d-ipsilateral-whisk-nose | reproduced |
# | fig6bc-two-yaw-clusters | partially reproduced |
# | fig6de-inward-on-inspiration | reproduced |
# | figs3ab-rearing-less-evident | partially reproduced |
# | figs3cdef-other-features | not reproduced |
# | figs3f-expiratory-turns-faster | reproduced |
# | figs3g-bilateral-coactivation | not reproduced |
# | model-neck-three-oscillators | reproduced |
# | model-nose-two-oscillators | reproduced |
#
# A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
# differences from the paper's method.
#
# How the analysis differs from the paper's: it uses the dataset's processed breathing signal and EMG
# envelopes (the 36-column matrix) and does not re-filter the raw LabChart channels; sniff-cycle states
# are taken from the pitch at inspiration onset, and 4 s segments from their mean pitch or from all
# samples (the paper does not say which); the samples the dataset marks unusable are left out; the
# coherence is computed on signals reduced to 200 Hz; the 5 s segment reading of Figure 2E and the
# cross-correlation reading of Figure 2D were not run.
#
# What was found about the dataset: the 36 columns of the processed matrix have no names or units, and
# in files without a torso sensor the head-torso columns hold the allocentric head velocity; channel
# labels name channels without signal (RCM in SLR107 and SLR108) and a muscle the paper does not
# mention (LNS); the percentile labels are undocumented and differ between rats; the arena ellipse is
# stored in a rotated frame with no description and is missing from 11 files; trial epochs exist for 12
# rats and tracking for 20.
'''
s=s.replace('''# %% [markdown]
# ## Summary
# (filled after the run)
''', summ)
open('nb_src.py','w').write(s)
EOF
grep -c "tag=finding" $TMPDIR/nb_src.py; date -u
```

```
5
Wed Dec  9 07:22:59 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
sed -i 's/tracking for 20\./tracking for 19./; s/and, for 20 rats, DeepLabCut/and, for 19 rats, DeepLabCut/' $TMPDIR/nb_src.py; grep -n "19 rats\|for 19" $TMPDIR/nb_src.py | head; python tools/entry.py --help 2>&1 | head -30; ls schemas; grep -n "python" entries/fouke-2025/entry.yaml
```

```
20:# percentiles, and, for 19 rats, DeepLabCut torso tracking at 20 Hz; 12 rats have trial epochs.
1429:# rats and tracking for 19.
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

[... 18 more lines not kept]
```

**Agent**

Writing the entry files, building the notebook, and running a dev check of the new cells.

**Agent calls Bash**

```bash
cd entries/liao-2023 && cat > entry.yaml <<'EOF'
schema_version: 1
name: liao-2023
type: reproduction
title: Head, orofacial and neck rhythms in foraging and rearing rats (Liao and Kleinfeld 2023)
description: Tests the findings of Liao and Kleinfeld (2023) on dandiset 000540, which holds the
  breathing, head and torso orientation, EMG envelopes and torso tracking of 33 rats searching for
  food in an open arena. It compares the head pitch distribution and the behavioural states, sniffing
  frequency by state, the locking of head movements and of neck, vibrissa and nose muscles to
  breathing, the shift of their phases between foraging and rearing, the timing of head turns in the
  sniff cycle, and the coupling strengths of the paper's oscillator model.
license: Apache-2.0
notebooks:
- path: reproduce_liao_2023.ipynb
  title: Reproducing Liao and Kleinfeld (2023) from dandiset 000540
  runtime_minutes: 15
helpers:
- liao.py
related:
- id: dandi:000540/0.230515.0530
  relation: uses_data
- id: doi:10.1016/j.cub.2023.04.008
  relation: reproduces
EOF
printf "h5py\nmatplotlib\nnumpy\npandas\nremfile\nrequests\nscipy\n" > requirements.in
. $TMPDIR/work/bin/activate && python $TMPDIR/build_nb.py $TMPDIR/nb_src.py reproduce_liao_2023.ipynb && python - <<'EOF'
import nbformat; nb=nbformat.read('reproduce_liao_2023.ipynb',4); print(len(nb.cells), sum(1 for c in nb.cells if c.metadata.get('tags')))
EOF
cd $TMPDIR && python - <<'EOF'
import re
s=open('nb_src.py').read()
code=[]
for block in re.split(r"^# %%", s, flags=re.M)[1:]:
    head,_,body=block.partition("\n")
    if "[markdown]" in head: continue
    if 'tag=claim' in head and 'methods-cohort' not in head: continue
    code.append(f"print('=== CELL', {head.strip()!r})\n"+body)
dev="\n".join(code).replace('metas = liao.read_all_meta()\nR = liao.reduce_all(metas)','''import pickle, os
metas = pickle.load(open(os.environ["TMPDIR"] + "/metas.pkl", "rb"))
R = [pickle.load(open(os.environ["TMPDIR"] + "/red/" + m["path"].replace("/", "__") + ".pkl", "rb")) for m in metas]''')
open('dev2.py','w').write(dev)
EOF
cd entries/liao-2023 && PYTHONPATH=. timeout 900 python $TMPDIR/dev2.py 2>&1 | sed -n '/finding-unnamed/,$p' | head -40
```

```
118 40
=== CELL tag=finding-unnamed-columns
module description: LVI|RVI|LDN|RDN | TimeSeries description: LVI|RVI|LDN|RDN | comments: no comments | unit: NA | shape: (774000, 36)
columns 32-34 identical to columns 26-28 in this file without a torso sensor: True ; head-torso flag of behavioral_booleans: 0.0
=== CELL tag=finding-emg-labels
SLR100 | channel labels: LNS|LDN|RDN|RDN | raw labels: LNS|LNS|LDN|LDN|RDN|RDN|RDN|RDN|breathing|head | channels with signal: ['LNS', 'LDN', 'RDN', 'RDN']
SLR107 | channel labels: LCM|nan|nan|RCM | raw labels: LCM|LCM|RCM|RCM|breathing|head | channels with signal: ['LCM']
SLR108 | channel labels: LCM|nan|RCM|nan | raw labels: LCM|LCM|RCM|RCM|breathing|torso|head | channels with signal: ['LCM']
bilateral CM rats in the dataset: ['SLR110', 'SLR111'] (paper: 4 bilateral, 4 unilateral)
=== CELL tag=finding-percentile-labels
label prefixes of signal_percentiles (rats): {'d_': 4, 'd_ h_ x_': 8, 'h_': 6, 'd_ x_': 5, 'h_ x_': 10}
no file documents what x_, d_ and h_ or the column numbers refer to; rats without x_ labels have their EMG percentiles only under h_
=== CELL tag=finding-arena-ellipse
files with tracking: 302 ; with an arena ellipse: 291
X0 range [ -2. 352.] | X0_in range [241. 262.] | Y0_in range [-260. -233.] | long_axis range [349. 406.]
=== CELL tag=finding-trials-tracking
rats with trial epochs in general/stimulus: 12 of 33; with DeepLabCut tracking: 19
rats without tracking: ['SLR094', 'SLR099', 'SLR100', 'SLR107', 'SLR114', 'SLR116', 'SLR117', 'SLR120', 'SLR121', 'SLR122', 'SLR123', 'SLR124', 'SLR125', 'SLR126']
=== CELL tag=claim:methods-cohort
rats with head sensor and breathing: 33 of 33
[... 20 more lines not kept]
```

**Agent**

The finding cells work; the error is only because this dev script skips the claim cells. Locking the entry and starting the full clean run (clock 07:25).

**Agent calls Bash**

```bash
cd  && python tools/entry.py lock entries/liao-2023 2>&1 | tail -5 && python tools/entry.py check entries/liao-2023 2>&1 | tail -20; date -u
```

```
wrote liao-2023/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Wed Dec  9 07:27:21 UTC 2026
```

**Agent calls Bash**

```bash
time python tools/entry.py all entries/liao-2023 2>&1 | tail -20; date -u
```

```
Installed kernelspec registry-liao-2023 in executed/liao-2023/.venv/share/jupyter/kernels/registry-liao-2023
0 error(s)
pass  reproduce_liao_2023.ipynb  (801 s)

real	13m32.485s
user	12m32.043s
sys	5m17.354s
Wed Dec  9 07:40:56 UTC 2026
```

**Agent**

The clean run passed in 801 s (13.4 min). Comparing the executed outputs with the dev outputs the conclusions were written from.

**Agent calls Bash**

```bash
ls executed/liao-2023/; . $TMPDIR/work/bin/activate && python - <<'EOF'
import nbformat, os
nb=nbformat.read('executed/liao-2023/reproduce_liao_2023.ipynb',4)
txt=[]
for c in nb.cells:
    if c.cell_type!='code': continue
    for o in c.get('outputs',[]):
        if o.get('output_type')=='stream': txt+=o['text'].splitlines()
        elif o.get('output_type')=='error': print('ERROR', o['ename'], o['evalue'])
open(os.environ['TMPDIR']+'/exec.out','w').write('\n'.join(txt))
dev=[l for l in open(os.environ['TMPDIR']+'/dev.out').read().splitlines() if not l.startswith('=== CELL')]
ex=set(txt); d=[l for l in dev if l not in ex]
print(len(txt), len(dev), 'dev lines missing from executed:', len(d))
for l in d[:40]: print('  ', l[:220])
EOF
```

```
reproduce_liao_2023.ipynb
result.json
419 407 dev lines missing from executed: 2
   495 files read and reduced in 1 s; peak memory of this process 1.35 GB
   total run time 3.1 min; peak memory 2.47 GB
```

**Agent**

All analysis outputs are identical to the dev run, so the conclusions match the executed numbers. Checking the run-time and memory lines.

**Agent calls Bash**

```bash
grep -n "reduced in\|total run time\|correlation peak\|correlation at lags\|outside -90\|duration minus" $TMPDIR/exec.out; date -u
```

```
1:495 files read and reduced in 543 s; peak memory of this process 1.39 GB
38:36-column duration minus raw duration per channel, s, percentiles 0/50/100: [-333.68   -6.95   -4.45]
39:head pitch samples outside -90 to 90 deg: 15 of 15724200 in 5 files
55:files with tracking 301 ; correlation peak at lag 0.65 s (positive: head speed later)
56:correlation at lags -1, -0.5, 0, 0.5, 1 s: [0.06  0.073 0.086 0.109 0.08 ]
419:total run time 13.2 min; peak memory 2.72 GB
Wed Dec  9 07:41:04 UTC 2026
```

**Agent**

Every number matches. Before the final run I'll add the sanity-check statements to the notebook text. First, the attempt schema and the example's findings format.

**Agent calls Bash**

```bash
sed -n '/^findings:/,/^[a-z_]*:/p' attempts/fouke-2025-01.yaml | head -50; grep -n "^[a-z_]*:" attempts/fouke-2025-01.yaml; python - <<'EOF'
import json; s=json.load(open('schemas/attempt.schema.json'))
print(s.get('required')); 
o=s['properties']['outcomes']['items']; print(o.get('required'), list(o['properties']))
f=s['properties']['findings']['items']; print(f.get('required'), list(f['properties']))
print(json.dumps(s['properties']['provenance'])[:1500])
EOF
```

```
findings:
- kind: data_missing
  statement: The dandiset holds only the freely swimming tracking of Figure 1 and Figure S1. The
    two-photon imaging and the head-fixed tail tracking behind Figures 2 to 4 are not in it, and
    the GitLab repository the paper names for all behavioural and imaging data holds analysis
    notebooks only. Nine of the paper's main findings cannot be tested.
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
[... 46 more lines not kept]
```

**Agent**

Adding the statements of the sanity checks to the notebook text.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('nb_src.py').read()
note1='''# %% [markdown]
# Checks of the description against the data, from the cells above. The rats, files, sex (all female),
# weights (268 to 425 g, the paper's range 240 to 430 g), the 40 kHz rate in 6 rats and the muscles per
# rat agree with the paper. The 36-column matrix is on a 2 kHz clock whose time column starts 2 to 82 s
# into the raw LabChart record and ends a few seconds before it; the breathing, EMG and angle columns
# share that clock by construction (one matrix), and the angle velocities are the exact derivatives of
# the angles. The tracking clock could not be established: the correlation of DLC torso speed with
# head angular speed is weak (0.11 at its highest) and peaks with head speed 0.65 s later, which is
# consistent with frame k lying at k/20 s on the LabChart clock but does not show it. This bears on
# fig1i, fig1j and figs3cdef, in all 301 files with tracking that were used. 15 head pitch samples in 5
# files lie outside -90 to 90 degrees and are left out of the pitch distribution. No recording was
# found deposited twice.

'''
s=s.replace('''# %% [markdown]
# ## Problems in the data''', note1+'''# %% [markdown]
# ## Problems in the data''')
open('nb_src.py','w').write(s)
EOF
. work/bin/activate && python build_nb.py nb_src.py entries/liao-2023/reproduce_liao_2023.ipynb && echo built; date -u
```

```
built
Wed Dec  9 07:41:20 UTC 2026
Shell cwd was reset to
```

**Agent**

Writing the attempt record.

**Agent calls Write**

```json
{
 "file_path": "attempts/liao-2023-01.yaml",
 "content": "schema_version: 3\nid: liao-2023-01\ndatasets:\n- archive: dandi\n  id: \"000540\"\n  version: 0.230515.0530\n  doi: 10.48324/dandi.000540/0.230515.0530\n  relation: primary\npaper: doi:10.1016/j.cub.2023.04.008\ndate: 2026-12-09\nentry: liao-2023\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/48236828284\noutcomes:\n- claim: methods-cohort\n  outcome: reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:methods-cohort\n  measured:\n  - 33\n  - 17\n  notes: All 33 rats have head-sensor and breathing data; 17 have torso-sensor data, three of them\n    (SLR110, SLR115, SLR119) in only some files. Rats per muscle SM 7, CM 8, CT 11, SP 10, BC 7, VI 5,\n    NL 3, DN 7, as in the paper. 6 rats sampled at 40 kHz and 27 at 20 kHz, as in the Methods.\n    Bilateral and unilateral counts differ for CM (2 and 6 against 4 and 4), see the findings.\n- claim: fig1f-pitch-three-gaussians\n  outcome: not_reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:fig1f-pitch-three-gaussians\n  measured:\n  - -31.19\n  - 18.93\n  - 0.9986\n  notes: Usable head pitch at 100 Hz (13.3 million samples). In all eight readings (all 33 rats or the\n    29 with most data; 1 or 2 degree bins; samples pooled or rats weighted equally) the three-Gaussian\n    fit has r2 0.998 and intersections at -31.0 to -31.3 and 18.3 to 20.4 degrees, against -16.5 and\n    43.5. The fitted components lie near -42 (SD 9.5), -26 (SD 28) and 39 (SD 25) degrees. The fit\n    was started from four initial values and the best r2 kept.\n  deviations:\n  - The pitch is the dataset's processed head pitch (column 9 of the 36-column matrix), with the\n    samples the dataset marks unusable left out; the paper excludes hand-labelled miscellaneous\n    behaviours, which the usable mask is taken to hold.\n  - Which 29 rats the paper used is not said; two of the claims file's readings were run (all 33, the\n    29 with most data).\n- claim: fig1g-yaw-single-gaussian\n  outcome: reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:fig1g-yaw-single-gaussian\n  measured:\n  - 18.87\n  - 0.9968\n  notes: 17 torso rats, 5.5 million samples. Mean set to zero per file; SD 18.87 and r2 0.9968 (1\n    degree bins), 18.88 and 0.9969 (2 degree bins). Centring per rat gives SD 62.3 and r2 0.77, as the\n    yaw offset differs between a rat's files.\n- claim: fig1h-sniff-frequency-by-state\n  outcome: partially_reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:fig1h-sniff-frequency-by-state\n  measured:\n  - 10.8\n  - 1.13\n  - 8.0\n  - 3.82\n  - 0.689\n  - 8.12\n  - 1.14\n  - 32\n  notes: 1.02 million usable sniff cycles. Foraging main component 10.77 to 10.80 Hz, SD 1.13 to 1.14;\n    rearing 8.10 to 8.12 Hz, SD 1.14 to 1.16, over the three state readings. The SDs are outside the\n    tolerances (1.35 to 1.65 and 1.26 to 1.54). The minor foraging component is at 7.8 to 8.0 Hz, SD\n    3.8, relative amplitude 0.67 to 0.69, not 5.5 Hz. Per rat, 32 (state reading a) or 33 (b, c) of 33\n    rats are significant at p < 0.001 with foraging higher under each of the t, Mann-Whitney and\n    Kolmogorov-Smirnov tests; foraging is higher in 33 of 33. Measured values are for state reading a\n    and the t test.\n  deviations:\n  - Inspiration onsets are found on the dataset's processed breathing signal (column 1), not on a\n    re-filtered raw thermocouple signal.\n- claim: fig1i-foraging-near-food\n  outcome: reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:fig1i-foraging-near-food\n  notes: 1,189 trials from 10 rats (paper 1,167 from 10). Foraging probability exceeds rearing in\n    every bin of the final quarter of the approach in both readings, and rises toward the find\n    (Spearman rho -0.848, p = 4.5e-08, time before the find, 1 s bins over the median trial length;\n    rho -0.726, p = 0.00029, normalised time). Foraging probability 0.86 in the last second, rearing\n    0.008.\n  deviations:\n  - The trial end (epoch_end in general/stimulus) is taken as the time the rat finds the pellet;\n    the files do not describe the columns. Trial frames are placed on the LabChart clock at k/20 s,\n    which the clock check could not establish (sanity section).\n- claim: fig1j-rearing-near-wall\n  outcome: reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:fig1j-rearing-near-wall\n  notes: 17 torso rats with tracking, 5 cm bins. Per rat and bin, rearing slope 0.164 per m (p =\n    4.2e-14) and foraging slope -0.451 (p = 3.5e-11); over across-rat means p = 4.6e-05 and 4.6e-06.\n    With 10 cm bins, per rat and bin p = 9.3e-09 and 1.2e-06, across-rat means p = 0.011 and 0.0064.\n    The foraging slope is negative.\n  deviations:\n  - The arena centre is the ellipse centre in image coordinates (X0_in, -Y0_in of the ImageSeries\n    comments); in 11 files without an ellipse it is a circle fitted to the convex hull of the\n    tracking, as the claims file allows.\n- claim: fig2abc-yaw-breathing-coherence\n  outcome: reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:fig2abc-yaw-breathing-coherence\n  notes: Pooled over 17 torso rats (2,899 to 9,813 foraging segments), coherence exceeds the 0.95\n    level over all of 8 to 12 Hz, with mean 0.056 to 0.068 there and 0.013 to 0.021 over 1 to 5 Hz.\n    Per rat the rule holds in 15 of 17 (thermocouple signal) and 17 of 17 (onsets). The coherence\n    values are small, far below the paper's example rat as the claims file cannot give a threshold for\n    \"strongly\". The yaw velocity spectrum peaks at 1.5 Hz and 9.75 Hz.\n  deviations:\n  - Signals are reduced to 200 Hz before the multitaper transform; segments are kept when all their\n    samples are usable.\n- claim: fig2d-yaw-locked-both-states\n  outcome: not_reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:fig2d-yaw-locked-both-states\n  notes: Sample-sign split, onset-triggered averages across rats (17/15 egocentric, 33/32\n    allocentric). CW and CCW are locked in all eight cases (e.g. egocentric foraging CW 27.0 deg/s\n    peak-to-trough against 2 SE of 4.9). The CW plus CCW average is also locked in foraging, 16.2\n    against 3.5 (egocentric) and 19.7 against 3.4 (allocentric), so the control fails; in rearing it\n    is not (2.9 against 5.0; 2.7 against 2.9). With the slow-sign split, egocentric rearing CW and CCW\n    are not locked.\n  deviations:\n  - The cross-correlation reading (b) of the measure was not run; only onset-triggered averages\n    (reading a). Onset-triggered averages of the summed velocity are the same quantity a\n    cross-correlation with onsets would show.\n  - 32 rats have rearing allocentric averages where the paper has 31, from the 0.4 s rule and a\n    minimum of 10 cycles per rat.\n- claim: fig2d-yaw-lag-difference\n  outcome: partially_reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:fig2d-yaw-lag-difference\n  measured: 2\n  notes: Sample-sign split, peak lags CW -19 ms (foraging) and -21 ms (rearing), CCW -25 and -26 ms;\n    foraging minus rearing +2 ms (CW), +1 ms (CCW), +1.5 ms (mean). Positive, outside 11 +/- 1.1 ms.\n    The foraging CCW peak is 25 ms before onset, beyond a quarter cycle (22.7 ms). Slow-sign split\n    gives -8 ms for both directions.\n- claim: fig2d-cw-ccw-balance\n  outcome: reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:fig2d-cw-ccw-balance\n  measured:\n  - -0.0004\n  - -0.006\n  - 1004\n  - 1189\n  notes: Reading (a), yaw velocity peaks in foraging. Egocentric index mean -0.0004, SD 0.0112 (17\n    rats); allocentric -0.0060, SD 0.0167 (33 rats). Reading (b), onsets in slow CW and CCW epochs,\n    -0.0087 and -0.0113. Counts are over all foraging time, as the dataset has trial epochs for only 12\n    rats; its trials number 1,004 in torso rats and 1,189 in all, not comparable with 254 and 471.\n  deviations:\n  - Counted over whole recordings, not trials, as 21 rats have no trial epochs.\n- claim: fig2e-pitch-phase-shift\n  outcome: not_reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:fig2e-pitch-phase-shift\n  measured: 0.764\n  notes: All 33 rats, 4 s segments, 15 tapers. Coherence is significant over the whole sniff band in\n    both states. The phase shift (rearing minus foraging) is -0.70 to -0.83 pi over two breathing\n    signals, two segment state readings and three phase readings; its magnitude is outside both\n    readings, pi (0.9 to 1.1) and pi/2 (0.45 to 0.55). The onset-triggered pitch velocity peaks 11 ms\n    before onset in foraging and 22 ms after in rearing. Measured is the thermocouple signal, segments\n    by all samples, phase at 11 and 8 Hz.\n  deviations:\n  - The 5 s segment reading with 19 tapers was not run.\n- claim: fig2d-roll-state-dependent\n  outcome: reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:fig2d-roll-state-dependent\n  measured:\n  - 18.21\n  - 6.02\n  notes: Onset-triggered roll velocity, foraging peak-to-trough 18.21 deg/s against 2 SE of 3.43,\n    repeating at the sniff period (33 rats); rearing 6.02 against 8.17 (32 rats). Coherence variant\n    significant over all of 8 to 14 Hz in foraging (mean C 0.018 to 0.027) and over 19 to 43% of 6 to\n    11 Hz in rearing.\n- claim: figs1-neck-locked-to-head\n  outcome: reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:figs1-neck-locked-to-head\n  notes: Head yaw velocity coherence with each neck envelope in foraging is significant within 8 to\n    14 Hz and at 11 Hz for SM, CM, CT, SP and BC under both segment readings; maxima 0.022 to 0.120\n    against confidence levels 0.006 to 0.016. Head-torso yaw velocity gives the same in the torso\n    rats. Segments (mean-pitch reading) SM 3,470, CM 3,950, CT 6,248, SP 5,579, BC 3,431, against\n    1,803, 2,039, 3,013, 2,557, 1,435 in the legend; all-sample reading 853 to 1,784.\n  deviations:\n  - The analysis uses the dataset's EMG envelopes (columns 2 to 5) and the first channel of each\n    muscle per file (left where bilateral).\n- claim: fig3e-neck-onset-modulation\n  outcome: reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:fig3e-neck-onset-modulation\n  notes: Reading R b (more than half of the rats). Modulated above 2 SE in foraging in SM 6/7, CM 8/8,\n    CT 10/11, SP 10/10, BC 7/7. Rearing modulation larger than foraging for SM in 6/7 rats (median\n    ratio 1.6); smaller for CM in 6/8 (0.73), CT 9/11 (0.46), SP 10/10 (0.26), BC 7/7 (0.15). The\n    pooled reading R a was not computed as a separate pooled average.\n- claim: fig4d-orofacial-timing\n  outcome: reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:fig4d-orofacial-timing\n  notes: Peak lag of the onset-triggered envelope, rearing minus foraging. NL +24 to +33 ms (3 of 3\n    rats later), DN +23 to +53 ms (7 of 7), VI -22 to +3 ms (median 0, 2 of 5 later). The VI waveform\n    peak and trough times per state are printed; shape is not judged.\n- claim: fig5a-neck-subgroups\n  outcome: not_reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:fig5a-neck-subgroups\n  measured: -0.916\n  notes: Foraging group difference (CT/SP/BC minus SM/CM) -0.84 to -0.92 pi over two bins and two rat\n    readings, outside -0.75 +/- 0.075. Rearing differences -0.37 to +0.11 pi, not within 0.25 pi of\n    the foraging one. Part (1) (SM and CM in expiration in foraging, near onset in rearing) holds in\n    three of four readings, part (2) in one; at most two of four parts hold. End of inspiration at\n    0.687 pi (median over rats).\n- claim: fig5b-neck-coherence-significant\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:fig5b-neck-coherence-significant\n  notes: With segments assigned by mean pitch (S c), all five muscles are significant over more than\n    half of 8 to 14 Hz in foraging (96 to 100%) and of 6 to 11 Hz in rearing (57 to 100%) with both\n    breathing signals. With all samples in the state (S a), foraging holds for all five, but SM in\n    rearing is significant over 43% (thermocouple) or 33% (onsets) of the band, from 24 segments. Segment\n    counts, foraging/rearing, S c SM 3,470/249, CM 3,950/265, CT 6,248/419, SP 5,579/322, BC\n    3,431/313; S a 1,136/24, 1,275/27, 1,784/70, 1,583/51, 853/54; the legend's are 1,803/67,\n    2,039/74, 3,013/158, 2,557/110, 1,435/115, between the two readings. The question is for the\n    paper's authors (findings).\n  deviations:\n  - The paper does not say how a 4 s segment is assigned to a state, and the readings give different\n    outcomes. Assumed reading S c (a segment's state by its mean pitch), as a whole-segment criterion\n    keeps very few rearing segments while the legend reports rearing counts several times larger\n    than reading S a gives for SM, CM and CT.\n- claim: fig5b-neck-phase-shifts\n  outcome: not_reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:fig5b-neck-phase-shifts\n  measured:\n  - 0.698\n  - 0.906\n  - 0.821\n  - 0.757\n  - 0.262\n  notes: Absolute shifts over 12 readings (two breathing signals, two segment readings, three phase\n    readings) SM 0.66 to 0.84, CM 0.81 to 0.93, SP 0.81 to 0.89, BC 0.74 to 0.87, CT 0.22 to 0.39 pi; at\n    most one of five within tolerance in any reading (CM in four readings). CT is in phase with SP\n    and BC in foraging in every reading. Measured is the thermocouple, all-sample segments, phase at 11\n    and 8 Hz. The claim depends on fig5b-neck-coherence-significant, reproduced under an assumption.\n- claim: fig5c-orofacial-activation-phase\n  outcome: not_reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:fig5c-orofacial-activation-phase\n  notes: Pooled peak-phase densities, two bins. Foraging modes VI 0.81 to 0.91 pi (after the end of\n    inspiration at 0.69 pi), NL 0.78 to 0.81 pi, DN 0.94 to 0.97 pi; DN maxima at 0.31 to 0.34 and 0.94\n    to 0.97 pi, not in the middle and last third of inspiration. Rearing modes VI 0.41 to 0.44 pi\n    (nearer onset), NL 1.03 to 1.06 pi (later), DN 1.16 to 1.19 pi (expiration). The rearing parts\n    hold; the foraging parts fail.\n  deviations:\n  - The per-rat reading of opening comment R was not run for this claim; the densities are pooled.\n- claim: fig5d-orofacial-phase-shifts\n  outcome: partially_reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:fig5d-orofacial-phase-shifts\n  measured:\n  - 0.09\n  - 0.442\n  - 0.652\n  notes: No reading has all three shifts within tolerance. Over 12 readings, VI 0.09 to 0.32, NL 0.25\n    to 0.46, DN 0.52 to 0.65 pi. The partial rule (DN within tolerance, VI and NL below 0.5 pi) holds in\n    8 of 12 readings, including the first listed. Coherence significant over the sniff band in both\n    states. Segments, mean-pitch reading, VI 1,773/217, NL 936/120, DN 3,480/323 (legend 648/72,\n    288/55, 1,668/122).\n- claim: figs2ab-dn-unilateral\n  outcome: reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:figs2ab-dn-unilateral\n  measured:\n  - 0.443\n  - 0.368\n  notes: Bilateral DN rats SLR100, SLR116, SLR117. Unilateral fraction, quarter-period window,\n    foraging 0.443 and rearing 0.368 pooled; same-cycle window 0.315 and 0.225. Per rat higher in\n    foraging in SLR100 and SLR116, not SLR117. Left-right coherence at the sniffing frequency 0.476\n    (foraging) against 0.684 (rearing), mean-pitch segments.\n- claim: figs2c-dn-ct-order\n  outcome: reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:figs2c-dn-ct-order\n  notes: Rats SLR120, SLR121, SLR122. Significant over 100% (foraging) and 90% (rearing) of the sniff\n    band with mean-pitch segments, 100% and 100% with all-sample segments. Phase of CT relative to DN\n    +0.33 to +0.44 pi in foraging (CT leads, DN lags) and -0.36 to -0.63 pi in rearing (DN leads) in\n    every reading. Segments 1,618/181 and 484/42 (legend 842/87).\n- claim: figs2d-ipsilateral-whisk-nose\n  outcome: reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:figs2d-ipsilateral-whisk-nose\n  notes: Allocentric head yaw peaks. Ipsilateral larger for both directions in 3 of 4 bilateral VI\n    rats (SLR125 fails for CW) and 2 of 3 bilateral DN rats (SLR100 fails for CW). The head-torso\n    variant has no data, as no bilateral VI or DN rat has a torso sensor.\n- claim: fig6bc-two-yaw-clusters\n  outcome: partially_reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:fig6bc-two-yaw-clusters\n  measured:\n  - 1.77\n  - 4.91\n  notes: 327,084 foraging head-torso yaw peaks from 17 rats in 8 to 14 Hz cycles. The densities are\n    bimodal for CW and CCW (max/min 3.0 to 4.2), with modes at 1.67 to 1.87 and 4.81 to 5.01 rad. The\n    distance of the first mode to 0.96 rad is 0.71 to 0.91 rad (tolerance 0.785) and of the second to\n    4.28 rad 0.53 to 0.73; both are within tolerance only for CW with pi/16 bins. Measured is CW,\n    pi/8 bins.\n- claim: fig6de-inward-on-inspiration\n  outcome: reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:fig6de-inward-on-inspiration\n  measured: 15\n  notes: CW and CCW tested separately, 15 of 17 rats significant at p < 0.001 in both, under both\n    windows; with directions pooled 4 (window a) or 5 (window b). Median angles INS-CCW 7.0, EXP-CCW\n    -4.2, INS-CW -6.6, EXP-CW 3.5 degrees, so inspiratory turns are inward. The claim depends on\n    fig6bc-two-yaw-clusters, partially reproduced; the windows are the paper's, not the modes found.\n- claim: figs3ab-rearing-less-evident\n  outcome: partially_reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:figs3ab-rearing-less-evident\n  measured:\n  - 1415\n  - 2010\n  - 1713\n  - 1692\n  notes: Rearing, 6 to 10 Hz cycles, window b. CCW KS D 0.032, p = 0.356; CW D 0.039, p = 0.146.\n    Foraging pooled the same way D 0.208 and 0.193 (p below 1e-300). Rearing D is smaller in both\n    directions and CW is not significant, but CCW is not significant either, against p = 0.0013. The\n    scan counts are 3 to 7 times the paper's.\n- claim: figs3cdef-other-features\n  outcome: not_reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:figs3cdef-other-features\n  measured:\n  - 3\n  - 5\n  - 16\n  notes: Rats significant (radial at p < 0.01, locomotion and head-turn speed at p < 0.001), directions\n    pooled 3, 5, 16 of 17 under both windows; separately 12, 7 or 8, 16. Only head-turn speed is\n    within tolerance in any reading.\n  deviations:\n  - Radial position and locomotion speed rest on tracking frames placed on the LabChart clock at k/20\n    s, which could not be established (sanity section).\n- claim: figs3f-expiratory-turns-faster\n  outcome: reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:figs3f-expiratory-turns-faster\n  notes: Median peak head-torso yaw speed higher for EXP than INS turns in 17 of 17 rats under both\n    windows; pooled 184.5 against 124.6 deg/s (window a).\n- claim: figs3g-bilateral-coactivation\n  outcome: not_reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:figs3g-bilateral-coactivation\n  notes: Foraging all-sample segments. Largest peak within 0.025 s of zero lag in every SP and BC rat\n    and both bilateral CM rats with covariance (one with Pearson); SM in 2 of 3 rats (SLR114 at 0.45 s\n    Pearson, -0.03 s covariance); CT in 1 of 6 (Pearson) or 3 of 6 (covariance). CM side peaks near\n    0.25 s in one of two rats on one side (Pearson only). SP and BC rats also show side maxima near\n    0.25 s in several rats, so the CM-only pattern is not seen. Segments per rat 65 to 323.\n- claim: model-neck-three-oscillators\n  outcome: reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:model-neck-three-oscillators\n  measured:\n  - 19.19\n  - -13.33\n  notes: Eq (30), tau 20 ms, omega_N 19 pi, omega_B 22 pi and 16 pi rad/s. The shift alpha_forage minus\n    alpha_rear equals -pi at Gamma_B = 19.19 rad/s (bound 18.85); +pi has no solution. Eq (23) with beta\n    = -0.75 pi gives Gamma_N = 13.33 with the foraging omega_B and -13.33 with the rearing one, either\n    branch; the negative sign is the mutual inhibition the Methods state.\n  deviations:\n  - The sign of the shift and the omega_B entering Eq (23) are not given; the claims file's readings\n    were run and the matching one is reported.\n- claim: model-nose-two-oscillators\n  outcome: reproduced\n  notebook: reproduce_liao_2023.ipynb\n  output: claim:model-nose-two-oscillators\n  measured: 11.79\n  notes: Eq (31), tau 10 ms. The shift equals -0.65 pi at Gamma_B = 11.79 rad/s (bound 9.42); +0.65 pi\n    has no solution.\nfindings:\n- kind: metadata_insufficient\n  about: data\n  severity: major\n  notebook: reproduce_liao_2023.ipynb\n  output: finding-unnamed-columns\n  statement: The processed matrix `data_36columns` (36 columns at 2 kHz) that holds breathing, the EMG\n    envelopes, head and torso angles and angular velocities has no column names or units; its\n    description lists only the four EMG labels. The columns could be identified only from their values.\n    In the 19 rats without a torso sensor, columns 32 to 34, which hold head-torso velocity in torso\n    rats, hold the allocentric head velocity, so an analysis that takes them as head-torso data would\n    be wrong.\n- kind: data_missing\n  about: data\n  severity: major\n  notebook: reproduce_liao_2023.ipynb\n  output: finding-trials-tracking\n  statement: Trial epochs (pellet drop to find, in general/stimulus) are present for 12 of 33 rats and\n    DeepLabCut tracking for 19, while the paper counts trials across all 33 rats (471 trials, Figure\n    2D) and over 17 rats (254). The trial table's columns (epoch_status, pellet_loc_status) are not\n    described.\n- kind: metadata_error\n  about: data\n  severity: minor\n  notebook: reproduce_liao_2023.ipynb\n  output: finding-emg-labels\n  statement: In SLR107 and SLR108 the processed matrix labels a column RCM, but that column holds no\n    signal, although the raw RCM channels are deposited; the dataset therefore has 2 bilateral CM rats\n    where the paper reports 4. SLR100 has a channel labelled LNS, a muscle the paper does not name,\n    and two columns labelled RDN.\n- kind: metadata_insufficient\n  about: data\n  severity: minor\n  notebook: reproduce_liao_2023.ipynb\n  output: finding-percentile-labels\n  statement: The signal_percentiles table, which holds the per-rat percentiles the Methods use as peak\n    thresholds, labels its rows with undocumented prefixes (x_, d_, h_) and 1-based column numbers;\n    the prefixes present differ between rats, and in some rats the EMG percentiles appear only under\n    h_.\n- kind: metadata_insufficient\n  about: data\n  severity: minor\n  notebook: reproduce_liao_2023.ipynb\n  output: finding-arena-ellipse\n  statement: The arena ellipse is stored as text in the ImageSeries comments without a description;\n    X0 and Y0 are in the ellipse's rotated frame and range from -2 to 352 pixels across files, while\n    X0_in and Y0_in give the centre in image coordinates (Y negative). 11 of 302 files with tracking\n    have no ellipse.\n- kind: paper_inconsistency\n  statement: For the pitch velocity phase shift between foraging and rearing, the Results state pi\n    radians while the Figure 2E legend states about pi/2. The data give 0.70 to 0.83 pi.\n- kind: methods_unavailable\n  statement: Questions for the authors. How is a 4 s coherence segment assigned to foraging or rearing\n    (all samples in the state, the pitch at the segment centre, or the mean pitch)? The outcome of\n    fig5b-neck-coherence-significant depends on it, and the legend's segment counts lie between the\n    two readings run. Which 29 rats enter Figure 1F, and which test gives p < 0.001 in 32 of 33 rats\n    for Figure 1H? The EMG band-pass is printed as low pass 300 Hz and high pass 9,999 Hz; was it a\n    300 to 9,999 Hz band-pass? The analysis code (reference 92) is not linked.\n"
}
```

```
File created successfully at: attempts/liao-2023-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent**

Fixing a few statements in the record that don't match the outputs (figs3g CM, fig1h amplitude wording, rat count in the first finding).

**Agent calls Bash**

```bash
python - <<'EOF'
p='attempts/liao-2023-01.yaml'; s=open(p).read()
rep=[("""    and both bilateral CM rats with covariance (one with Pearson); SM in 2 of 3 rats""","""    rat; CM in 1 of 2 rats (SLR110 peaks near 0.2 s); SM in 2 of 3 rats"""),
("""  notes: Foraging all-sample segments. Largest peak within 0.025 s of zero lag in every SP and BC rat
""","""  notes: Foraging all-sample segments. Largest peak within 0.025 s of zero lag in every SP and BC
"""),
("""    3.8, relative amplitude 0.67 to 0.69, not 5.5 Hz.""","""    3.8, not 5.5 Hz; the main component's relative amplitude is 0.67 to 0.69, against 0.9."""),
("""    values are small, far below the paper's example rat as the claims file cannot give a threshold for
    "strongly". The yaw""","""    values are small; the criterion sets no threshold for strong coherence. The yaw"""),
("""    In the 19 rats without a torso sensor, columns 32 to 34""","""    In files without a torso sensor (16 rats, and some files of 3 others), columns 32 to 34"""),
]
for a,b in rep:
    assert a in s, a[:50]; s=s.replace(a,b)
open(p,'w').write(s)
EOF
grep -n "SLR110 peaks" attempts/liao-2023-01.yaml; python tools/entry.py check entries/liao-2023 2>&1 | tail -5
```

```
366:    rat; CM in 1 of 2 rats (SLR110 peaks near 0.2 s); SM in 2 of 3 rats (SLR114 at 0.45 s
0 error(s)
```

**Agent calls Bash**

```bash
. $TMPDIR/work/bin/activate && python - <<'EOF'
import yaml
d=yaml.safe_load(open('attempts/liao-2023-01.yaml'))
def walk(x,path=''):
    if isinstance(x,dict):
        for k,v in x.items(): walk(v,path+'.'+str(k))
    elif isinstance(x,list):
        for i,v in enumerate(x): walk(v,path+f'[{i}]')
    elif isinstance(x,str) and (': ' in x or '—' in x or 'rather' in x): print(path, x[:80])
walk(d); print(len(d['outcomes']), 'outcomes')
EOF
grep -n "—\|rather" entries/liao-2023/liao.py $TMPDIR/nb_src.py | head; date -u
```

```
31 outcomes
Wed Dec  9 07:43:21 UTC 2026
```

**Agent**

Record validated (31 outcomes, no colon-space strings). Writing the README.

**Agent calls Write**

```json
{
 "file_path": "entries/liao-2023/README.md",
 "content": "# Liao and Kleinfeld (2023) from dandiset 000540\n\nTests the findings of [Liao and Kleinfeld (2023)](https://doi.org/10.1016/j.cub.2023.04.008) on\n[DANDI:000540](https://dandiarchive.org/dandiset/000540/0.230515.0530), which holds 495 recordings from 33\nrats searching for food in an open arena: breathing, head and torso orientation, EMG envelopes of neck,\nvibrissa and nose muscles, and, for 19 rats, DeepLabCut torso tracking.\n\n| Claim | Outcome |\n|---|---|\n| Cohort: 33 rats, 17 with a torso sensor | Reproduced |\n| Head pitch fit by three Gaussians, thresholds -16.5 and 43.5 degrees | Not reproduced |\n| Head-torso yaw fit by one Gaussian, SD 19.7 degrees | Reproduced |\n| Sniffing near 11 Hz in foraging and 8 Hz in rearing | Partially reproduced |\n| Foraging dominates as the rat nears the food | Reproduced |\n| Rearing more frequent near the wall | Reproduced |\n| Head-torso yaw velocity coherent with breathing at 8 to 12 Hz | Reproduced |\n| CW and CCW yaw velocity locked to breathing, their sum not | Not reproduced |\n| Yaw peak lag 11 ms greater in foraging | Partially reproduced |\n| Equal numbers of CW and CCW turns | Reproduced |\n| Pitch velocity phase shifts by pi between states | Not reproduced |\n| Roll velocity locked in foraging only | Reproduced |\n| Neck muscles locked to head movement | Reproduced |\n| Neck muscle modulation at inspiration onset by state | Reproduced |\n| Nasolabialis and deflector nasi delayed in rearing, vibrissa not | Reproduced |\n| Two neck subgroups -0.75 pi apart | Not reproduced |\n| Neck muscles coherent with breathing in both states | Reproduced, resting on an assumption |\n| Neck phase shifts of pi (CT pi/2) | Not reproduced |\n| Orofacial activation phases by state | Not reproduced |\n| Orofacial phase shifts pi/4 and 0.65 pi | Partially reproduced |\n| Deflector nasi bilateral, unilateral more in foraging | Reproduced |\n| Deflector nasi lags clavotrapezius in foraging, leads in rearing | Reproduced |\n| Ipsilateral vibrissa and nose muscles more active in turns | Reproduced |\n| Yaw velocity peaks in two clusters of the sniff cycle | Partially reproduced |\n| Inward turns on inspiration (16 of 17 rats) | Reproduced |\n| Weaker dependence in rearing | Partially reproduced |\n| Radial position, locomotion and turn speed differ by phase | Not reproduced |\n| Expiratory turns faster | Reproduced |\n| Left and right neck muscles coactivated, CM side peaks | Not reproduced |\n| Neck oscillator model coupling strengths | Reproduced |\n| Nose oscillator model coupling strength | Reproduced |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe analysis uses the processed signals in the files (a 36-column matrix at 2 kHz) and does not\nre-filter the raw channels. The matrix has no column names; the notebook identifies the columns from\ntheir values. Checks made: counts of rats, files, muscles, sexes, weights and sampling rates against the\npaper; that the velocity columns are the derivatives of the angle columns; that the percentiles in the\nfiles are the same for all files of a rat; a search for recordings deposited twice (none found). The\nclock of the tracking could not be established. The attempt record, with the reasons and the\ndifferences from the paper's method, is [`attempts/liao-2023-01.yaml`](../../attempts/liao-2023-01.yaml).\n\n- `reproduce_liao_2023.ipynb`: the analysis. It takes about 14 minutes, most of it streaming 94 GB of\n  processed matrices with 8 processes.\n- `liao.py`: loading, the per-file reduction (sniff cycles, peaks, onset-triggered sums, multitaper\n  spectra) and where each parameter comes from. Other notebooks on this dandiset can import it.\n"
}
```

```
File created successfully at: entries/liao-2023/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; time python tools/entry.py all entries/liao-2023 2>&1 | tail -4; date -u
```

```
Wed Dec  9 07:43:36 UTC 2026
Installed kernelspec registry-liao-2023 in executed/liao-2023/.venv/share/jupyter/kernels/registry-liao-2023
0 error(s)
pass  reproduce_liao_2023.ipynb  (752 s)

real	12m43.915s
user	12m35.681s
sys	5m13.923s
Wed Dec  9 07:56:20 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/work/bin/activate && python - <<'EOF'
import nbformat, os
nb=nbformat.read('executed/liao-2023/reproduce_liao_2023.ipynb',4)
txt=[]
for c in nb.cells:
    for o in c.get('outputs',[]) if c.cell_type=='code' else []:
        if o.get('output_type')=='stream': txt+=o['text'].splitlines()
        elif o.get('output_type')=='error': print('ERROR', o['ename'])
old=open(os.environ['TMPDIR']+'/exec.out').read().splitlines()
print('changed lines:', [l for l in txt if l not in set(old)][:5])
EOF
python tools/entry.py handover entries/liao-2023 2>&1 | tail -5; ls executed/liao-2023/handover/; git status --short | head -20
```

```
changed lines: ['495 files read and reduced in 495 s; peak memory of this process 1.39 GB', 'total run time 12.4 min; peak memory 2.72 GB']
wrote executed/liao-2023/handover
liao-2023.yaml
liao.py
reproduce_liao_2023.ipynb
 M tools/build_site.py
 M tools/site_assets/app.css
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
?? attempts/liao-2023-01.yaml
?? entries/liao-2023/
?? scripts
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la .bash_profile .bashrc .gitconfig .mcp.json .profile .ripgreprc .zprofile .zshrc scripts .idea .vscode 2>&1 | head -30; date -u
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:19 .bash_profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:19 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:19 .gitconfig
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:19 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:19 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:19 .profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:19 .ripgreprc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:19 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:19 .zprofile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:19 .zshrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 05:19 scripts
Wed Dec  9 07:56:54 UTC 2026
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/liao-2023/liao.py",
 "old_string": "    out[\"spec\"] = spec\n",
 "new_string": "    out[\"spec\"] = spec\n    # 5 s segments, half-bandwidth 2 Hz, 19 tapers: the second segment reading of Figure 2E (claims file)\n    L5 = int(5 * FD)\n    n5 = min(len(v) for v in D.values()) // L5\n    p5 = pitch[: n5 * L5 * 10].reshape(n5, L5 * 10)\n    u5 = usable[: n5 * L5 * 10].reshape(n5, L5 * 10).all(1)\n    st5 = {\"a\": np.where(p5.max(1) < FORAGE, 0, np.where(p5.min(1) > REAR, 2, 1)), \"c\": state_of(p5.mean(1))}\n    spec5 = {}\n    for s in range(n5):\n        if not u5[s]:\n            continue\n        for x1 in (\"breath\", \"breath_pp\"):\n            J1 = np.fft.rfft(TAP5 * (D[x1][s * L5:(s + 1) * L5] - D[x1][s * L5:(s + 1) * L5].mean())[None, :], axis=1)[:, KF5]\n            J2 = np.fft.rfft(TAP5 * (D[\"pitch_v\"][s * L5:(s + 1) * L5] - D[\"pitch_v\"][s * L5:(s + 1) * L5].mean())[None, :], axis=1)[:, KF5]\n            for rd in (\"a\", \"c\"):\n                key = (x1, \"pitch_v\", rd, int(st5[rd][s]))\n                e = spec5.setdefault(key, [np.zeros(KF5.sum(), complex), np.zeros(KF5.sum()), np.zeros(KF5.sum()), 0])\n                e[0] += (np.conj(J1) * J2).mean(0); e[1] += (np.abs(J1) ** 2).mean(0); e[2] += (np.abs(J2) ** 2).mean(0); e[3] += 1\n    out[\"spec5\"] = spec5\n    # cross-correlation of yaw velocity (CW part, CCW part, sum) with breathing, 4 s segments, lags\n    # +-0.15 s at 200 Hz: reading (b) of the Figure 2D measure (claims file)\n    xcb = {}\n    for key in (\"ego_yaw\", \"allo_yaw\"):\n        if key not in D:\n            continue\n        v = D[key]\n        parts = {\"cw\": np.maximum(v, 0), \"ccw\": np.minimum(v, 0), \"sum\": v}\n        for s in range(nseg):\n            if not us_d[s]:\n                continue\n            b = D[\"breath\"][s * L:(s + 1) * L]; b = (b - b.mean()) / (b.std() + 1e-30)\n            for pn, pv in parts.items():\n                x = pv[s * L:(s + 1) * L]; x = (x - x.mean()) / (x.std() + 1e-30)\n                c = np.correlate(x, b, \"full\")[L - 1 - 30:L + 30] / L  # positive lag: velocity later than breathing\n                for rd, sst in ((\"a\", seg_state_a[s]), (\"c\", seg_state_c[s])):\n                    e = xcb.setdefault((key, pn, rd, int(sst)), [np.zeros(61), 0])\n                    e[0] += c; e[1] += 1\n    out[\"xcorr_breath\"] = xcb\n"
}
```

```
The file entries/liao-2023/liao.py has been updated successfully. (note: the file had been modified on disk since you last read it — the edit applied cleanly, but the file contains other changes not in your context. Read it before edits that depend on surrounding content.)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/liao-2023/liao.py",
 "old_string": "KF = FREQ <= FMAX\n",
 "new_string": "KF = FREQ <= FMAX\nTAP5 = _tapers(10, 19, int(5 * FD))\nFREQ5 = np.fft.rfftfreq(int(5 * FD), 1 / FD)\nKF5 = FREQ5 <= FMAX\n"
}
```

```
The file entries/liao-2023/liao.py has been updated successfully.
```

**Agent calls Bash**

```bash
cd entries/liao-2023 && . $TMPDIR/work/bin/activate && python - <<'EOF'
import json, time, sys, os, pickle, numpy as np
sys.path.insert(0,'.')
import liao
metas=pickle.load(open(os.environ['TMPDIR']+'/metas.pkl','rb'))
m=[x for x in metas if x['subject']=='SLR105'][0]
t=time.time(); o=liao.reduce_file(m); print(time.time()-t)
print(len(o['spec5']), list(o['spec5'])[:3], len(o['xcorr_breath']))
e=o['xcorr_breath'][('ego_yaw','cw','c',0)]; print(e[1], np.round(e[0][::6]/e[1],3))
old=pickle.load(open(os.environ['TMPDIR']+'/red/'+m['path'].replace('/','__')+'.pkl','rb'))
print('unchanged cycles', np.array_equal(old['cycles'], o['cycles']), 'emg peaks', np.array_equal(old['emg_peaks'],o['emg_peaks']))
EOF
date -u
```

```
7.69248628616333
10 [('breath', 'pitch_v', 'a', 1), ('breath', 'pitch_v', 'c', 1), ('breath_pp', 'pitch_v', 'a', 1)] 30
51 [ 0.009  0.027 -0.078  0.04   0.006 -0.098  0.091  0.01  -0.071  0.084
 -0.023]
unchanged cycles True emg peaks False
Wed Dec  9 07:57:30 UTC 2026
```

**Agent**

The new reductions work and the existing tables are unchanged (the EMG-peak inequality comes from NaN phases, which never compare equal). Adding the three readings to the notebook source.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('nb_src.py').read()
# fig2e 5 s reading
a='''for state_ in (0, 2):
    m_, se_, n_, _ = trig_rat("allo_yaw", "all", "b", state_, rats)
    mp_, sep_, n2, _ = trig_rat("pitch_v", "all", "b", state_, rats)'''
b='''FQ5 = liao.FREQ5[liao.KF5]
for br in ("breath", "breath_pp"):
    for rd in ("c", "a"):
        cs5 = {}
        for state_ in (0, 2):
            S = [np.zeros(len(FQ5), complex), np.zeros(len(FQ5)), np.zeros(len(FQ5)), 0]
            for r in R:
                e = r["spec5"].get((br, "pitch_v", rd, state_))
                if e:
                    for j in range(3): S[j] = S[j] + e[j]
                    S[3] += e[3]
            C = np.abs(S[0]) / np.sqrt(S[1] * S[2]); conf = np.sqrt(1 - 0.05 ** (1 / (2 * 19 * S[3] - 1)))
            cs5[state_] = dict(C=C, phase=np.angle(S[0]), conf=conf, n=S[3])
        line = []
        for P_ in ("a", "b", "c"):
            ph = []
            for state_ in (0, 2):
                c = cs5[state_]; lo, hi = (8, 14) if state_ == 0 else (6, 11)
                bnd = (FQ5 >= lo) & (FQ5 <= hi); sig = bnd & (c["C"] > c["conf"]); use = sig if sig.any() else bnd
                if P_ == "a":
                    ph.append(c["phase"][np.argmin(abs(FQ5 - (11 if state_ == 0 else 8)))])
                elif P_ == "b":
                    ph.append(c["phase"][np.where(use)[0][np.argmax(c["C"][use])]])
                else:
                    ph.append(np.angle(np.mean(np.exp(1j * c["phase"][use]))))
            line.append(f"P({P_}) |shift| {abs(wrap(ph[1] - ph[0])) / np.pi:.3f} pi")
        print(f"5 s segments, 19 tapers, {br}, segment state {rd}: segments forage {cs5[0]['n']}, rear {cs5[2]['n']}; " + "; ".join(line))
for state_ in (0, 2):
    m_, se_, n_, _ = trig_rat("allo_yaw", "all", "b", state_, rats)
    mp_, sep_, n2, _ = trig_rat("pitch_v", "all", "b", state_, rats)'''
assert a in s; s=s.replace(a,b)
# fig2d xcorr reading
a='''for split in ("sample", "slow"):
    d_ = rows2d[rows2d.split == split]'''
b='''# reading (b): cross-correlation of the velocity parts with the breathing signal, per rat then across rats
LAG = np.arange(-30, 31) / 200.0
rows_x = []
for rd in ("c", "a"):
    for key, rs in (("ego_yaw", torso_rats), ("allo_yaw", rats)):
        for state_ in (0, 2):
            for part in ("cw", "ccw", "sum"):
                M = []
                for s_ in rs:
                    S1 = 0; n = 0
                    for i in by_rat[s_]:
                        e = R[i]["xcorr_breath"].get((key, part, rd, state_))
                        if e and e[1]:
                            S1 = S1 + e[0]; n += e[1]
                    if n >= 3:
                        M.append(S1 / n)
                M = np.array(M); mu = M.mean(0); se = M.std(0, ddof=1) / np.sqrt(len(M))
                per = 1 / 11 if state_ == 0 else 1 / 8
                near = abs(LAG) <= per / 2
                amp = np.ptp(mu[near]); pk = _fp(np.abs(mu - mu.mean()), prominence=2 * se.mean())[0] if False else None
                rows_x.append(dict(seg=rd, signal=key, state="forage" if state_ == 0 else "rear", dir=part, rats=len(M),
                                   amp=round(amp, 4), two_se=round(2 * se.mean(), 4), locked=bool(amp > 2 * se.mean())))
rows_x = pd.DataFrame(rows_x)
print("reading (b), cross-correlation with breathing (peak-to-trough within one cycle of zero lag against 2 SE):")
print(rows_x.to_string())
for rd in ("c", "a"):
    d_ = rows_x[rows_x.seg == rd]
    print(f"segments {rd}: CW and CCW locked in all 8 cases: {d_[d_.dir != 'sum'].locked.all()}; sum never locked: {not d_[d_.dir == 'sum'].locked.any()}")
for split in ("sample", "slow"):
    d_ = rows2d[rows2d.split == split]'''
assert a in s; s=s.replace(a,b)
# fig5c per rat reading
a='''# %% [markdown]
# **Result: ...**''' 
b2='''    print(f"   VI first third {vi_f}; NL later than VI {nl_f}; DN two maxima mid and end of inspiration {dn_two}; VI nearer onset in rearing {vi_r}; NL later in rearing {nl_r}; DN in expiration in rearing {dn_r}")'''
c2=b2+'''
# reading R b: per rat, each rat's mode (pi/8 bins), and the fraction of rats meeting each part
for mu in ("VI", "NL", "DN"):
    mf = peak_phases(mu, 0, rats_with[mu]); mr = peak_phases(mu, 2, rats_with[mu])
    rr = []
    for s_ in rats_with[mu]:
        if len(mf[s_]) >= 50 and len(mr[s_]) >= 50:
            rr.append((s_, round(mode_phase(mf[s_], np.pi / 8)[0] / np.pi, 3), round(mode_phase(mr[s_], np.pi / 8)[0] / np.pi, 3)))
    print(f"per rat {mu} (rat, foraging mode, rearing mode, pi rad):", rr)'''
assert b2 in s; s=s.replace(b2,c2,1)
open('nb_src.py','w').write(s)
EOF
grep -n "_fp(np.abs" $TMPDIR/nb_src.py
```

```
683:                amp = np.ptp(mu[near]); pk = _fp(np.abs(mu - mu.mean()), prominence=2 * se.mean())[0] if False else None
Shell cwd was reset to
```

**Agent calls Bash**

```bash
sed -i 's/                amp = np.ptp(mu\[near\]); pk = _fp(np.abs(mu - mu.mean()), prominence=2 \* se.mean())\[0\] if False else None/                amp = np.ptp(mu[near])/' $TMPDIR/nb_src.py && grep -n "amp = np.ptp(mu\[near\])" $TMPDIR/nb_src.py && rm -f $TMPDIR/red/*.pkl && . $TMPDIR/work/bin/activate && date -u && timeout 1500 python $TMPDIR/runall.py; date -u
```

```
683:                amp = np.ptp(mu[near])
Wed Dec  9 07:57:56 UTC 2026
done 446.8913321495056 fails 0
Wed Dec  9 08:05:24 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import re
s=open('nb_src.py').read()
code=[]
for block in re.split(r"^# %%", s, flags=re.M)[1:]:
    head,_,body=block.partition("\n")
    if "[markdown]" in head: continue
    code.append(f"print('=== CELL', {head.strip()!r})\n"+body)
dev="\n".join(code).replace('metas = liao.read_all_meta()\nR = liao.reduce_all(metas)','''import pickle, os
metas = pickle.load(open(os.environ["TMPDIR"] + "/metas.pkl", "rb"))
R = [pickle.load(open(os.environ["TMPDIR"] + "/red/" + m["path"].replace("/", "__") + ".pkl", "rb")) for m in metas]''')
open('dev.py','w').write(dev)
EOF
. work/bin/activate && cd entries/liao-2023 && PYTHONPATH=. timeout 1500 python $TMPDIR/dev.py > $TMPDIR/dev3.out 2>&1; grep -n "Traceback\|Error" $TMPDIR/dev3.out; python - <<'EOF'
import os
T=os.environ['TMPDIR']
old=set(open(T+'/exec.out').read().splitlines())
new=[l for l in open(T+'/dev3.out').read().splitlines() if not l.startswith('=== CELL')]
for l in new:
    if l not in old: print(l[:230])
EOF
date -u
```

```
495 files read and reduced in 1 s; peak memory of this process 1.38 GB
reading (b), cross-correlation with breathing (peak-to-trough within one cycle of zero lag against 2 SE):
   seg    signal   state  dir  rats     amp  two_se  locked
0    c   ego_yaw  forage   cw    17  0.1957  0.0187    True
1    c   ego_yaw  forage  ccw    17  0.1523  0.0152    True
2    c   ego_yaw  forage  sum    17  0.0652  0.0152    True
3    c   ego_yaw    rear   cw    14  0.0588  0.0318    True
4    c   ego_yaw    rear  ccw    14  0.1179  0.0335    True
5    c   ego_yaw    rear  sum    14  0.0344  0.0361   False
6    c  allo_yaw  forage   cw    33  0.2974  0.0175    True
7    c  allo_yaw  forage  ccw    33  0.2442  0.0150    True
8    c  allo_yaw  forage  sum    33  0.0775  0.0127    True
9    c  allo_yaw    rear   cw    31  0.1331  0.0235    True
10   c  allo_yaw    rear  ccw    31  0.1342  0.0219    True
11   c  allo_yaw    rear  sum    31  0.0066  0.0240   False
12   a   ego_yaw  forage   cw    17  0.2268  0.0216    True
13   a   ego_yaw  forage  ccw    17  0.1577  0.0177    True
14   a   ego_yaw  forage  sum    17  0.0786  0.0168    True
15   a   ego_yaw    rear   cw     5  0.1833  0.0782    True
16   a   ego_yaw    rear  ccw     5  0.0882  0.0920   False
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
grep "per rat VI\|per rat NL\|per rat DN" $TMPDIR/dev3.out | sed 's/np.float64(\([^)]*\))/\1/g'
```

```
per rat VI (rat, foraging mode, rearing mode, pi rad): [('SLR099', 0.937, 0.438), ('SLR116', 0.813, 0.438), ('SLR117', 0.188, 0.188), ('SLR125', 0.562, 0.062), ('SLR126', 0.813, 0.438)]
per rat NL (rat, foraging mode, rearing mode, pi rad): [('SLR099', 0.813, 1.062), ('SLR125', 0.438, 0.562), ('SLR126', 0.687, 1.062)]
per rat DN (rat, foraging mode, rearing mode, pi rad): [('SLR099', 1.062, 1.312), ('SLR100', 1.188, 1.312), ('SLR116', 1.062, 1.312), ('SLR117', 0.312, 1.062), ('SLR120', 0.937, 1.188), ('SLR121', 0.937, 1.188), ('SLR122', 0.813, 1.062)]
```

**Agent**

Per rat, the VI foraging mode lies in the first third of inspiration in only 1 of 5 rats, so Fig 5C is not reproduced under that reading either. Updating the conclusions and the record.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('nb_src.py').read()
rep=[("Split by the sign of the slow component, the head-torso rearing averages are not locked.",
"Split by the sign of the slow component, the head-torso rearing averages are not locked. The cross-correlation reading gives the same: with mean-pitch segments CW and CCW are locked in all eight cases, and the sum is locked in foraging (0.065 against 2 SE of 0.015, head-torso; 0.078 against 0.013, allocentric)."),
("its phase shifts by 0.70 to 0.83 pi between states in every reading run,","its phase shifts by 0.67 to 0.83 pi between states in every reading (4 s with 15 tapers and 5 s with 19 tapers),"),
("(its maxima are at 0.31 to 0.34 and 0.94 to 0.97 pi).","(its maxima are at 0.31 to 0.34 and 0.94 to 0.97 pi). Per rat, the VI foraging mode lies in the first third of inspiration in 1 of 5 rats (SLR117)."),
("sniff-cycle states\n# are taken from the pitch at inspiration onset, and 4 s segments from their mean pitch or from all\n# samples (the paper does not say which); the samples the dataset marks unusable are left out; the\n# coherence is computed on signals reduced to 200 Hz; the 5 s segment reading of Figure 2E and the\n# cross-correlation reading of Figure 2D were not run.",
"sniff-cycle states\n# are taken from the pitch at inspiration onset, and 4 s segments from their mean pitch or from all\n# samples (the paper does not say which); the samples the dataset marks unusable are left out; the\n# coherence is computed on signals reduced to 200 Hz."),
]
for a,b in rep:
    assert a in s, a[:40]; s=s.replace(a,b)
open('nb_src.py','w').write(s)
p='attempts/liao-2023-01.yaml'; y=open(p).read()
rep=[("""    are not locked.
  deviations:
  - The cross-correlation reading (b) of the measure was not run; only onset-triggered averages
    (reading a). Onset-triggered averages of the summed velocity are the same quantity a
    cross-correlation with onsets would show.
  - 32 rats""","""    are not locked. Reading (b), cross-correlation with the breathing signal in mean-pitch segments,
    gives the same, CW and CCW locked in all eight cases and the sum locked in foraging (0.065 against
    2 SE of 0.015, egocentric; 0.078 against 0.013, allocentric); with all-sample segments egocentric
    rearing CCW is not locked (5 rats).
  deviations:
  - 32 rats"""),
("""    both states. The phase shift (rearing minus foraging) is -0.70 to -0.83 pi over two breathing
    signals, two segment state readings and three phase readings; its magnitude""","""    both states. The phase shift (rearing minus foraging) has magnitude 0.70 to 0.83 pi over two
    breathing signals, two segment state readings and three phase readings, and 0.67 to 0.78 pi with
    5 s segments and 19 tapers; its magnitude"""),
("""    by all samples, phase at 11 and 8 Hz.
  deviations:
  - The 5 s segment reading with 19 tapers was not run.
""","""    by all samples, phase at 11 and 8 Hz, 4 s segments.
"""),
("""    hold; the foraging parts fail.
  deviations:
  - The per-rat reading of opening comment R was not run for this claim; the densities are pooled.
""","""    hold; the foraging parts fail. Per rat (reading R b), the VI foraging mode is in the first third
    of inspiration in 1 of 5 rats (SLR117), so the reading does not change the outcome.
"""),
("""- kind: paper_inconsistency
  statement: For the pitch velocity phase shift between foraging and rearing, the Results state pi
    radians while the Figure 2E legend states about pi/2. The data give 0.70 to 0.83 pi.""","""- kind: paper_inconsistency
  statement: For the pitch velocity phase shift between foraging and rearing, the Results state pi
    radians while the Figure 2E legend states about pi/2. The data give 0.67 to 0.83 pi."""),
]
for a,b in rep:
    assert a in y, a[:40]; y=y.replace(a,b)
open(p,'w').write(y)
EOF
. $TMPDIR/work/bin/activate && python $TMPDIR/build_nb.py $TMPDIR/nb_src.py entries/liao-2023/reproduce_liao_2023.ipynb && cd  && python tools/entry.py check entries/liao-2023 | tail -2; date -u
```

```
0 error(s)
Wed Dec  9 08:10:12 UTC 2026
```

**Agent**

Final clean run (clock 08:10).

**Agent calls Bash**

```bash
time python tools/entry.py all entries/liao-2023 2>&1 | tail -3; date -u
```

```
Installed kernelspec registry-liao-2023 in executed/liao-2023/.venv/share/jupyter/kernels/registry-liao-2023
0 error(s)
pass  reproduce_liao_2023.ipynb  (777 s)

real	13m9.453s
user	13m38.781s
sys	5m22.952s
Wed Dec  9 08:23:24 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/work/bin/activate && python - <<'EOF'
import nbformat, os
nb=nbformat.read('executed/liao-2023/reproduce_liao_2023.ipynb',4)
txt=[]
for c in nb.cells:
    for o in c.get('outputs',[]) if c.cell_type=='code' else []:
        if o.get('output_type')=='stream': txt+=o['text'].splitlines()
        elif o.get('output_type')=='error': print('ERROR', o['ename'])
dev=[l for l in open(os.environ['TMPDIR']+'/dev3.out').read().splitlines() if not l.startswith('=== CELL')]
print('dev lines not in executed:', [l[:100] for l in dev if l not in set(txt)])
print([l for l in txt if 'reduced in' in l or 'total run time' in l])
EOF
python tools/entry.py handover entries/liao-2023 2>&1 | tail -2; git status --short entries attempts executed 2>/dev/null; date -u
```

```
dev lines not in executed: ['495 files read and reduced in 1 s; peak memory of this process 1.38 GB', 'total run time 4.2 min; peak memory 2.73 GB']
['495 files read and reduced in 519 s; peak memory of this process 1.42 GB', 'total run time 12.8 min; peak memory 2.76 GB']
wrote executed/liao-2023/handover
?? attempts/liao-2023-01.yaml
?? entries/liao-2023/
Wed Dec  9 08:23:55 UTC 2026
```

**Agent calls Bash**

```bash
ls -la entries/liao-2023/; grep -n "^python" entries/liao-2023/entry.yaml
```

```
total 252
drwxr-xr-x   4 runner runner   4096 Dec  9 07:57 .
drwxr-xr-x 400 runner runner  20480 Dec  9 06:22 ..
drwxr-xr-x   3 runner runner   4096 Dec  9 06:23 .claude
-rw-r--r--   1 runner runner   3734 Dec  9 07:43 README.md
drwxr-xr-x   2 runner runner   4096 Dec  9 07:57 __pycache__
-rw-r--r--   1 runner runner   1028 Dec  9 07:27 entry.yaml
-rw-r--r--   1 runner runner  22561 Dec  9 07:57 liao.py
-rw-r--r--   1 runner runner 114392 Dec  9 08:10 reproduce_liao_2023.ipynb
-rw-r--r--   1 runner runner     52 Dec  9 07:23 requirements.in
-rw-r--r--   1 runner runner  72288 Dec  9 07:27 requirements.lock.txt
12:python: "3.13"
```

**Agent calls Bash**

```bash
find entries/liao-2023/.claude -type f | head; rm -rf entries/liao-2023/__pycache__; ls -a entries/liao-2023
```

```
.
..
.claude
README.md
entry.yaml
liao.py
reproduce_liao_2023.ipynb
requirements.in
requirements.lock.txt
```

**Agent calls Bash**

```bash
find entries/liao-2023/.claude -depth -type d -empty -delete; ls -a entries/liao-2023; date -u
```

```
.
..
README.md
entry.yaml
liao.py
reproduce_liao_2023.ipynb
requirements.in
requirements.lock.txt
Wed Dec  9 08:24:02 UTC 2026
```

**Agent**

I tested all 31 claims on DANDI:000540: 16 reproduced (1 of them resting on an assumption), 6 partially reproduced, 9 not reproduced, none blocked. I pinned 0.230515.0530 because the paper cites no version and it is the only published one; the draft has the same 990 assets. The entry is in `entries/liao-2023/` and the record in `attempts/liao-2023-01.yaml`. Its last clean run passed with outputs identical to development, and the handover is built in `executed/liao-2023/handover/`. Nothing is committed.

**1. Outcome per claim**

| Claim | Outcome |
|---|---|
| methods-cohort | reproduced |
| fig1f-pitch-three-gaussians | not reproduced (thresholds −31 and +19°, against −16.5 and 43.5°) |
| fig1g-yaw-single-gaussian | reproduced (SD 18.9°) |
| fig1h-sniff-frequency-by-state | partially reproduced (means match, SDs 1.14 against 1.5 and 1.4 Hz) |
| fig1i-foraging-near-food | reproduced (1,189 trials, 10 rats) |
| fig1j-rearing-near-wall | reproduced |
| fig2abc-yaw-breathing-coherence | reproduced |
| fig2d-yaw-locked-both-states | not reproduced (the CW+CCW sum is also locked in foraging) |
| fig2d-yaw-lag-difference | partially reproduced (+1.5 ms, against 11) |
| fig2d-cw-ccw-balance | reproduced |
| fig2e-pitch-phase-shift | not reproduced (0.67 to 0.83 π) |
| fig2d-roll-state-dependent | reproduced |
| figs1-neck-locked-to-head | reproduced |
| fig3e-neck-onset-modulation | reproduced |
| fig4d-orofacial-timing | reproduced |
| fig5a-neck-subgroups | not reproduced |
| fig5b-neck-coherence-significant | reproduced, resting on an assumption |
| fig5b-neck-phase-shifts | not reproduced |
| fig5c-orofacial-activation-phase | not reproduced |
| fig5d-orofacial-phase-shifts | partially reproduced |
| figs2ab-dn-unilateral | reproduced |
| figs2c-dn-ct-order | reproduced |
| figs2d-ipsilateral-whisk-nose | reproduced |
| fig6bc-two-yaw-clusters | partially reproduced |
| fig6de-inward-on-inspiration | reproduced (15 of 17 rats) |
| figs3ab-rearing-less-evident | partially reproduced |
| figs3cdef-other-features | not reproduced |
| figs3f-expiratory-turns-faster | reproduced |
| figs3g-bilateral-coactivation | not reproduced |
| model-neck-three-oscillators | reproduced (Γ_B 19.19, Γ_N −13.33) |
| model-nose-two-oscillators | reproduced (Γ_B 11.79) |

**2. The dataset, assumptions and questions**

The dataset holds 33 rats and 495 NWB files, each with a video. Subjects, the 17 torso-sensor rats, the 6 rats at 40 kHz and the rats per muscle all match the paper. No recording was deposited twice. Problems found:
- **Unnamed columns (major).** The processed 36-column matrix has no column names or units. I identified the columns from their values. In files without a torso sensor, the "head-torso" columns hold the allocentric head velocity.
- **Missing trials and tracking (major).** Trial epochs exist for 12 of 33 rats and DeepLabCut tracking for 19.
- **EMG labels (minor).** Two rats (SLR107, SLR108) have an RCM label on an empty column, though the raw RCM channels are there; the dataset therefore has 2 bilateral CM rats where the paper reports 4. SLR100 has an "LNS" channel the paper does not name, and two columns labelled RDN.
- **Percentile labels (minor).** The per-rat peak thresholds are stored under undocumented prefixes that differ between rats.
- **Arena ellipse (minor).** The ellipse is stored undocumented: its X0 and Y0 are in a rotated frame, the image-coordinate centre is under separate fields, and 11 files have none.
- **Tracking clock (not established).** I could not confirm that the 20 Hz tracking shares the clock of the 2 kHz signals. The correlation is weak and peaks at +0.65 s. This bears on fig1i, fig1j and figs3cdef.

One assumption: in fig5b-neck-coherence-significant, a 4 s segment's state is taken from its mean pitch. Under the stricter reading (every sample in the state), SM in rearing fails, and the paper's segment counts fall between the two readings.

The questions for the paper's authors are recorded as a finding:
- How is a segment assigned to a state?
- Which 29 rats are in Figure 1F?
- Which test gives p < 0.001 in 32 of 33 rats in Figure 1H?
- Was the EMG filter a 300 to 9,999 Hz band-pass?

The second finding about the paper is that the Results give the Figure 2E phase shift as π while the legend gives π/2. I asked readers no questions.

**3. Where the protocol was unclear**
1. Step 2's clock check assumes a trial table or continuous annotations. Here the tracking is on a separate video clock, with nothing to decode against. I correlated tracking speed with head angular speed and stated the result as not established.
2. Step 3's "Develop on a subset" does not cover per-file reductions that need the whole archive. A 190 MB matrix has to be read whole for each file. I measured one file, then ran all 495 files in parallel and cached the results outside the entry for development. The notebook recomputes everything from the archive.
3. Some readings were added late. The first draft left three readings unrun (5 s segments in Fig 2E, cross-correlation in Fig 2D, per-rat in Fig 5C). The protocol requires every reading, so I added all three; none changed an outcome.
4. Processed signals in place of raw ones. The protocol does not say whether an analysis may use a dataset's own processed signals in place of re-processing the raw ones as the Methods do. I used the processed signals and recorded that as a deviation.

**4. Runtime and failures**
- The notebook runs in about 13 minutes with 2.8 GB peak memory, most of it streaming 94 GB. The session took about 2 h 50 min.
- Lost time:
  - My first metadata survey stalled for 30 minutes on threads, because h5py serialises them.
  - The first full reduction failed on the 193 files that have no tracking module.
  - EMG peaks came out empty in 92 files whose percentiles carry the other label prefix. Both were fixed and the files re-run.
- Two unrelated sets of items are untracked in the checkout. The repo root has empty character devices from the sandbox (`.bashrc`, `scripts` and others, created at 05:19, before this run started). `tools/api_schemas/` and the edits to `tools/build_site.py` and `tools/site_assets/app.css` were already there when the run began. I left all of these alone.

## End of run

77 turns, 158 minutes, $8.04 at API prices, result: success.
