# heiser-2025 · author · run 48934782229

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls docs entries claims attempts paper | head -80; wc -l docs/protocol.md README.md docs/design.md
```

```
Sat Dec 12 05:16:10 UTC 2026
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
[... 94 more lines not kept]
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
 "file_path": "claims/heiser-2025.yaml"
}
```

```
1	# Claims for Heiser, Kiessler, Roggenbach, Ibanez, Wieckhorst, Helmchen, Gjorgjieva & Wahl
2	# (2025), "Brain-wide microstrokes affect the stability of memory circuits in the hippocampus",
3	# Nature Communications, doi:10.1038/s41467-025-58688-4, on DANDI:001184.
4	#
5	# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub
6	# Actions"), 2026-12-09, protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
7	#
8	# Text read: the version of record (paper/10.1038-s41467-025-58688-4.txt, Europe PMC
9	# PMC11992252, open access JATS): main text, figure legends, Methods, Data and Code
10	# availability. The Supplementary Information (41467_2025_58688_MOESM1_ESM.pdf: Table S1 with
11	# the test and exact p-value of every significant comparison, Table S2 with each mouse's ID,
12	# strain, sex, group and neurons imaged per session, Figures S1 to S8 with legends) is in the
13	# same text file and was read there; the PDF was not opened, as the text was legible. The
14	# Source Data workbook and the Peer Review file are not under paper/ and were not read.
15	# Figure panels were read from their legends and the Results; no claim needs a value read off
16	# a plot.
17	#
18	# Code read (Code availability, Zenodo doi:10.5281/zenodo.14906653): the GitHub repository
19	# Wahl-lab/Heiser_BrainwideMicrostrokes, tag v1, commit
20	# 2bc9f982a7805f62087403634660c4a9a51cc74b (2025-01-28). It holds the DataJoint table code of
[... 922 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/heiser-2025.yaml",
 "offset": 943,
 "limit": 700
}
```

```
943	  expected:
944	  - quantity: accuracy, Sham, early
945	    value: 23.8
946	    tolerance: 2.6
947	    unit: percent
948	  - quantity: accuracy, Recovery, early
949	    value: 11.8
950	    tolerance: 0.7
951	    unit: percent
952	  - quantity: accuracy, No-Recovery, early
953	    value: 9.3
954	    tolerance: 1.1
955	    unit: percent
956	  - quantity: sensitivity, Sham, early
957	    value: 85.2
958	    tolerance: 2.4
959	    unit: percent
960	  - quantity: sensitivity, Recovery, early
961	    value: 72.5
962	    tolerance: 3.9
[... 667 more lines not kept]
```

**Agent calls Bash**

```bash
ls entries/fouke-2025/ papers/datasets/heiser-2025.yaml paper/ questions/ | head; cat papers/datasets/heiser-2025.yaml; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml | head -150; cat docs/archives/dandi.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://api.dandiarchive.org/api/dandisets/001184/ | python -m json.tool | head -40; curl -s "https://api.dandiarchive.org/api/dandisets/001184/versions/" | python -m json.tool | head -60
```

Result: the fetched text is not kept.

**Agent**

Brief update: I've read the protocol and the claims file (42 claims). The dandiset has one published version, 0.240829.1458 (309 assets, 131 GB). Next I'll list its files and open one.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/001184/versions/0.240829.1458/assets/?page_size=400" > assets.json; python -c "
import json; a=json.load(open('assets.json'))
print(a['count'])
for x in a['results']: print(x['path'], round(x['size']/1e6,1))
" | head -320; curl -s "https://api.dandiarchive.org/api/dandisets/001184/versions/0.240829.1458/" | python -c "import json,sys; d=json.load(sys.stdin); print(d.get('description')); print(d.get('relatedResource')); print(d.get('assetsSummary'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python -c "
import json,collections; a=json.load(open('assets.json'))
c=collections.Counter(x['path'].split('/')[0] for x in a['results']); print(sorted(c.items(), key=lambda t:int(t[0][4:])))
print(a['results'][0]['asset_id'])
"; python -c "import h5py, remfile, pynwb, numpy, scipy, pandas, statsmodels; print('ok')"; which python; python --version; ls tools
```

```
[('sub-33', 10), ('sub-41', 12), ('sub-63', 14), ('sub-69', 14), ('sub-83', 19), ('sub-85', 16), ('sub-86', 16), ('sub-89', 19), ('sub-90', 16), ('sub-91', 15), ('sub-93', 15), ('sub-95', 18), ('sub-108', 14), ('sub-110', 14), ('sub-111', 14), ('sub-113', 14), ('sub-114', 13), ('sub-115', 14), ('sub-116', 14), ('sub-121', 14), ('sub-122', 14)]
6996becc-8077-4a8e-a579-d2440417e200
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import h5py, remfile, pynwb, numpy, scipy, pandas, statsmodels; print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'h5py'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
Python 3.13.18
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev && . dev/bin/activate && uv pip install -q h5py remfile pynwb numpy scipy pandas statsmodels matplotlib pingouin dandi 2>&1 | tail -3; python -c "import h5py, remfile, pynwb, pingouin; print('ok')"
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > survey.py <<'EOF'
import h5py, remfile, json, sys, time
aid = sys.argv[1]
url = f"https://api.dandiarchive.org/api/assets/{aid}/download/"
import requests
r = requests.head(url, allow_redirects=True); s3 = r.url
t=time.time()
f = h5py.File(remfile.File(s3), 'r')
def show(name, obj):
    if isinstance(obj, h5py.Dataset):
        print(name, obj.shape, obj.dtype, dict((k, (v.decode() if isinstance(v, bytes) else v)) for k,v in obj.attrs.items() if k in ('unit','conversion','rate','description','neurodata_type','resolution','offset')))
    else:
        a = {k:(v.decode() if isinstance(v,bytes) else v) for k,v in obj.attrs.items() if k in ('neurodata_type','description','colnames')}
        print(name+'/', a)
f.visititems(show)
print('time', time.time()-t)
EOF
python survey.py 6996becc-8077-4a8e-a579-d2440417e200 2>&1 | grep -v "^acquisition/TwoPhoton" | head -150
```

```
acquisition/ {}
analysis/ {}
file_create_date (1,) object {}
general/ {}
general/devices/ {}
general/devices/Microscope/ {'description': 'Scientifica Hyperscope', 'neurodata_type': 'Device'}
general/experiment_description () object {}
general/experimenter (1,) object {}
general/institution () object {}
general/keywords (9,) object {}
general/lab () object {}
general/optophysiology/ {}
general/optophysiology/CA1/ {'neurodata_type': 'ImagingPlane'}
general/optophysiology/CA1/GCaMP6f/ {'neurodata_type': 'OpticalChannel'}
general/optophysiology/CA1/GCaMP6f/description () object {}
general/optophysiology/CA1/GCaMP6f/emission_lambda () float64 {}
general/optophysiology/CA1/description () object {}
general/optophysiology/CA1/excitation_lambda () float64 {}
general/optophysiology/CA1/grid_spacing (2,) float64 {'unit': 'meters'}
general/optophysiology/CA1/imaging_rate () float64 {}
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > meta.py <<'EOF'
import h5py, remfile, json, requests
from concurrent.futures import ThreadPoolExecutor
a=json.load(open('assets.json'))['results']
def get(x):
    url = f"https://api.dandiarchive.org/api/assets/{x['asset_id']}/download/"
    s3 = requests.head(url, allow_redirects=True).url
    f = h5py.File(remfile.File(s3), 'r')
    d = {'path': x['path'], 'asset_id': x['asset_id'], 's3': s3}
    for k in ['session_description','session_start_time','identifier','general/session_id','general/experiment_description','general/subject/age','general/subject/genotype','general/subject/sex','general/subject/subject_id','general/subject/weight','general/optophysiology/CA1/imaging_rate','general/optophysiology/CA1/description','general/optophysiology/CA1/location','general/keywords','general/optophysiology/CA1/grid_spacing']:
        try:
            v = f[k][()]
            if hasattr(v,'tolist'): v=v.tolist()
            if isinstance(v,bytes): v=v.decode()
            if isinstance(v,list): v=[i.decode() if isinstance(i,bytes) else i for i in v]
            d[k]=v
        except Exception as e: d[k]=None
    d['acq'] = {k: list(f['acquisition'][k].keys()) if isinstance(f['acquisition'][k], h5py.Group) else None for k in f['acquisition']}
    d['tps_shape'] = {k: f['acquisition'][k]['data'].shape for k in f['acquisition'] if 'data' in f['acquisition'][k]}
    d['n_rois'] = f['processing/ophys/DfOverF/RoiResponseSeries/data'].shape
    d['roi_ids_head'] = f['processing/ophys/ImageSegmentation/PlaneSegmentation/id'][:10].tolist()
    d['n_trials'] = f['intervals/trials/id'].shape[0]
    d['si_perf'] = f['intervals/trials/si_perf'][:].tolist()
    d['processing'] = {k: list(f['processing'][k].keys()) for k in f['processing']}
    d['intervals'] = list(f['intervals'].keys())
    d['analysis'] = list(f['analysis'].keys())
    d['ps_cols'] = list(f['processing/ophys/ImageSegmentation/PlaneSegmentation'].keys())
    return d
with ThreadPoolExecutor(16) as ex:
    out = list(ex.map(get, a))
json.dump(out, open('meta.json','w'), default=str)
EOF
time python meta.py; python -c "
import json; m=json.load(open('meta.json')); import pprint; pprint.pprint(m[0])"
```

```
real	5m3.722s
user	0m15.971s
sys	0m2.442s
{'acq': {'TwoPhotonSeries': ['data',
                             'dimension',
                             'external_file',
                             'field_of_view',
                             'format',
                             'imaging_plane',
                             'starting_time']},
 'analysis': [],
 'asset_id': '6996becc-8077-4a8e-a579-d2440417e200',
 'general/experiment_description': 'Chronic two-photon calcium imaging of '
                                   'hippocampal CA1 networks during a VR-based '
                                   'spatial navigation task, before and after '
                                   'microstrokes. Behavioral parameters '
                                   'recorded are running speed, VR position '
                                   'and licking (tongue touches to the water '
                                   'spout).',
 'general/keywords': ['two-photon calcium imaging',
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import json,ast,re,collections; m=json.load(open('meta.json'))
rows=[]
for d in m:
    s=d['session_description']; s2=re.sub(r'datetime.date\((\d+), (\d+), (\d+)\)', r\"'\1-\2-\3'\", s); sd=ast.literal_eval(s2)
    rows.append((int(d['general/subject/subject_id']), sd['Date'], sd['Phase'], sd['Days after microsphere injection'], d['n_rois'][1], d['n_rois'][0], d['n_trials'], round(d['si_perf'][0],3), len(set(d['si_perf'])), d['general/subject/sex'], d['general/subject/genotype'], d['general/subject/age'], d['general/optophysiology/CA1/imaging_rate'], d['roi_ids_head'][:3], d['tps_shape'], d['acq'].get('TwoPhotonSeries') and 'x'))
rows.sort()
for r in rows: print(r[:13])
print(collections.Counter(str(r[13]) for r in rows), collections.Counter(str(r[14]) for r in rows))
print(set(d['general/optophysiology/CA1/grid_spacing'][0] for d in m))
"
```

```
<persisted-output>
Output too large (29.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/379c5a0c-07c0-4cdd-a53f-1052f0bd3c81/tool-results/betq1sgix.txt

Preview (first 2KB):
(33, '2020-8-18', 'healthy', -8, 407, 18472, 14, 0.946, 1, 'M', 'WT', 'P336D', 29.9619)
(33, '2020-8-19', 'healthy', -7, 385, 22883, 17, 0.963, 1, 'M', 'WT', 'P337D', 29.9619)
(33, '2020-8-20', 'healthy', -6, 426, 40349, 19, 0.978, 1, 'M', 'WT', 'P338D', 29.9619)
(33, '2020-8-21', 'healthy', -5, 382, 30300, 14, 0.465, 1, 'M', 'WT', 'P339D', 29.9619)
(33, '2020-8-24', 'healthy', -2, 347, 24958, 12, 0.8, 1, 'M', 'WT', 'P342D', 29.9619)
(33, '2020-8-27', 'early post-stroke', 1, 312, 41585, 23, 0.448, 1, 'M', 'WT', 'P345D', 29.9619)
(33, '2020-8-30', 'early post-stroke', 4, 379, 56456, 18, 0.723, 1, 'M', 'WT', 'P348D', 29.9619)
(33, '2020-9-11', 'late post-stroke', 16, 307, 36547, 15, 0.617, 1, 'M', 'WT', 'P360D', 29.9619)
(33, '2020-9-2', 'early post-stroke', 7, 352, 33270, 19, 1.018, 1, 'M', 'WT', 'P351D', 29.9619)
(33, '2020-9-8', 'late post-stroke', 13, 359, 43909, 18, 0.54, 1, 'M', 'WT', 'P357D', 29.9619)
(41, '2020-8-18', 'healthy', -7, 1313, 14845, 20, 0.992, 1, 'F', 'Snap25-GCaMP6f', 'P353D', 29.9619)
(41, '2020-8-19', 'healthy', -6, 1116, 9653, 12, 1.108, 1, 'F', 'Snap25-GCaMP6f', 'P354D', 29.9619)
(41, '2020-8-20', 'healthy', -5, 1048, 31162, 32, 0.953, 1, 'F', 'Snap25-GCaMP6f', 'P355D', 29.9619)
(41, '2020-8-21', 'healthy', -4, 1321, 18451, 24, 1.145, 1, 'F', 'Snap25-GCaMP6f', 'P356D', 29.9619)
(41, '2020-8-24', 'healthy', -1, 1282, 22992, 31, 1.096, 1, 'F', 'Snap25-GCaMP6f', 'P359D', 29.9619)
(41, '2020-8-26', 'early post-stroke', 1, 948, 23957, 10, 0.232, 1, 'F', 'Snap25-GCaMP6f', 'P361D', 29.9619)
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import json,ast,re,collections; m=json.load(open('meta.json'))
import pandas as pd
rows=[]
for d in m:
    s=d['session_description']; s2=re.sub(r'datetime.date\((\d+), (\d+), (\d+)\)', r\"'\1-\2-\3'\", s); sd=ast.literal_eval(s2)
    rows.append(dict(mouse=int(d['general/subject/subject_id']), date=sd['Date'], phase=sd['Phase'], day=sd['Days after microsphere injection'], nroi=d['n_rois'][1], nfr=d['n_rois'][0], ntr=d['n_trials'], si=d['si_perf'][0], sex=d['general/subject/sex'], gt=d['general/subject/genotype'], rate=d['general/optophysiology/CA1/imaging_rate'], ss=d['session_start_time'][:10], keys=str(sorted(sd.keys()))))
df=pd.DataFrame(rows).sort_values(['mouse','day']); df.to_csv('sessions.csv',index=False)
print(df.keys.unique(), df.rate.unique(), (df.date.map(lambda s: '%04d-%02d-%02d'%tuple(map(int,s.split('-'))))==df.ss).all())
for mo,g in df.groupby('mouse'):
    print(mo, g.sex.iloc[0], g.gt.iloc[0], 'days', g.day.tolist(), 'phases', [p[0] for p in g.phase], 'nroi', g.nroi.min(), g.nroi.max(), 'ntr', g.ntr.min(), g.ntr.max())
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 9, in <module>
    print(df.keys.unique(), df.rate.unique(), (df.date.map(lambda s: '%04d-%02d-%02d'%tuple(map(int,s.split('-'))))==df.ss).all())
          ^^^^^^^^^^^^^^
AttributeError: 'function' object has no attribute 'unique'
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import pandas as pd
df=pd.read_csv('sessions.csv')
print(df['keys'].unique(), df.rate.unique(), (df.date.map(lambda s: '%04d-%02d-%02d'%tuple(map(int,s.split('-'))))==df.ss).all())
for mo,g in df.groupby('mouse'):
    print(mo, g.sex.iloc[0], g.gt.iloc[0], 'days', g.day.tolist(), 'ph', ''.join(p[0] for p in g.phase), 'nroi', g.nroi.min(), g.nroi.max(), 'ntr', g.ntr.min(), g.ntr.max())
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 6, in <module>
    print(mo, g.sex.iloc[0], g.gt.iloc[0], 'days', g.day.tolist(), 'ph', ''.join(p[0] for p in g.phase), 'nroi', g.nroi.min(), g.nroi.max(), 'ntr', g.ntr.min(), g.ntr.max())
                             ^^^^^^^^^
AttributeError: 'function' object has no attribute 'iloc'
<StringArray>
['['Date', 'Days after microsphere injection', 'Mouse', 'Phase']']
Length: 1, dtype: str [29.9619 29.9836] True
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import pandas as pd
df=pd.read_csv('sessions.csv')
for mo,g in df.groupby('mouse'):
    print(mo, g['sex'].iloc[0], g['gt'].iloc[0], 'days', g['day'].tolist(), 'ph', ''.join(p[0] for p in g['phase']), 'nroi', g.nroi.min(), g.nroi.max(), 'ntr', g.ntr.min(), g.ntr.max(), 'rate', g.rate.unique())
"
```

```
33 M WT days [-8, -7, -6, -5, -2, 1, 4, 7, 13, 16] ph hhhhheeell nroi 307 426 ntr 12 23 rate [29.9619]
41 F Snap25-GCaMP6f days [-7, -6, -5, -4, -1, 1, 2, 5, 8, 11, 14, 17] ph hhhhheeellll nroi 776 1321 ntr 8 32 rate [29.9619]
63 F WT days [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 8, 12, 15] ph hhhhhheeeeelll nroi 36 210 ntr 7 24 rate [29.9836]
69 M WT days [-8, -7, -6, -5, -4, -2, -1, 0, 2, 3, 6, 9, 12, 15] ph hhhhhhhheeelll nroi 679 1586 ntr 6 22 rate [29.9619]
83 F WT days [-13, -12, -11, -10, -7, -6, -3, -2, -1, 0, 3, 6, 9, 12, 15, 18, 21, 25, 27] ph hhhhhhhhhheelllllll nroi 485 781 ntr 5 29 rate [29.9619]
85 F WT days [-8, -7, -6, -5, -2, -1, 0, 3, 5, 8, 11, 14, 17, 20, 23, 26] ph hhhhhhheelllllll nroi 423 754 ntr 5 17 rate [29.9619]
86 F WT days [-8, -7, -6, -5, -2, -1, 0, 3, 5, 8, 11, 14, 17, 20, 23, 26] ph hhhhhhheelllllll nroi 682 809 ntr 5 19 rate [29.9619]
89 F WT days [-13, -12, -11, -10, -7, -6, -3, -2, -1, 0, 3, 6, 9, 12, 15, 18, 21, 25, 27] ph hhhhhhhhhheelllllll nroi 65 199 ntr 7 19 rate [29.9836]
90 F WT days [-8, -7, -6, -5, -2, -1, 0, 3, 5, 8, 11, 14, 17, 20, 23, 26] ph hhhhhhheelllllll nroi 480 937 ntr 7 21 rate [29.9619]
91 M Thy1-GCaMP6f days [-13, -12, -11, -3, -2, -1, 0, 3, 6, 9, 12, 18, 21, 25, 27] ph hhhhhhheellllll nroi 999 1650 ntr 6 16 rate [29.9619]
93 M Thy1-GCaMP6f days [-13, -12, -11, -3, -2, -1, 0, 3, 6, 9, 12, 18, 21, 25, 27] ph hhhhhhheellllll nroi 1264 1592 ntr 6 11 rate [29.9619]
95 F Thy1-GCaMP6f days [-13, -12, -11, -10, -7, -6, -3, -2, -1, 0, 3, 6, 9, 12, 18, 21, 25, 27] ph hhhhhhhhhheellllll nroi 550 1098 ntr 6 20 rate [29.9619]
108 F Thy1-GCaMP6f days [-4, -3, -2, -1, 0, 3, 6, 9, 12, 15, 18, 21, 24, 27] ph hhhhheelllllll nroi 688 1430 ntr 7 25 rate [29.9619]
110 F Thy1-GCaMP6f days [-4, -3, -2, -1, 0, 3, 6, 9, 12, 15, 18, 21, 24, 27] ph hhhhheelllllll nroi 346 620 ntr 9 21 rate [29.9619]
111 F Thy1-GCaMP6f days [-4, -3, -2, -1, 0, 3, 6, 9, 12, 15, 18, 21, 24, 27] ph hhhhheelllllll nroi 415 849 ntr 6 14 rate [29.9619]
113 F Thy
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper/; grep -n -i -E "data availability|dandi|Table S2|source data" paper/*.txt | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" paper/*.txt | head -80; sed -n 747,800p paper/10.1038-s41467-025-58688-4.txt | cut -c1-3000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 800,900p paper/10.1038-s41467-025-58688-4.txt | cut -c1-300
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import re, pandas as pd
txt=open('paper/10.1038-s41467-025-58688-4.txt').read()
i=txt.index('Table S2: General'); seg=txt[i:txt.index('=== page 7 ===', i)]
ents=re.findall(r'\n(\d+)\n([^\[]*?)\n([MF])\n([A-Za-z ]+)\n\[([\d,\s]+)\]', seg)
df=pd.read_csv('sessions.csv')
for mid,strain,sex,grp,lst in ents:
    t=[int(x) for x in lst.replace('\n',' ').split(',')]
    d=df[df.mouse==int(mid)].sort_values('day')
    ds=d.nroi.tolist()
    print(mid, sex, d['sex'].iloc[0], grp, len(t), len(ds), t==ds, '' if t==ds else (sorted(set(t)-set(ds)), sorted(set(ds)-set(t))))
EOF
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '141,143p;151,153p;155,157p;163,171p;179,189p;219,221p' paper/10.1038-s41467-025-58688-4.txt | sed 's/\\documentclass.*\\end{document}//g' | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '181p' paper/10.1038-s41467-025-58688-4.txt | sed 's/\\documentclass\[12pt\]{minimal}.*\\begin{document}//; s/\\usepackage{[a-z]*}//g' | cut -c1-5000; grep -n -o "Mean ± SEM[^.]*\.\|SEM[^.]*\." paper/10.1038-s41467-025-58688-4.txt | head; grep -n "Figure 3\.\|Fig. 3 \|Figure 3:" paper/*.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import h5py, remfile, json, numpy as np, time
m=json.load(open('meta.json')); d=[x for x in m if 'M108-2022-08-08' in x['path']][0]
f=h5py.File(remfile.File(d['s3']),'r')
b='processing/behavior/'
pos=f[b+'Position/SpatialSeries/data'][:,0]; pt=f[b+'Position/SpatialSeries/timestamps'][:]
sp=f[b+'BehavioralTimeSeries/speed/data'][:,0]
ft=f['processing/ophys/DfOverF/RoiResponseSeries/timestamps'][:]
print('pos', pos.min(), pos.max(), 'pt', pt[:3], pt[-3:], np.median(np.diff(pt)), 'ft', ft[:3], ft[-3:], np.median(np.diff(ft)), len(ft))
print('speed', np.percentile(sp,[0,50,99,100]))
tr=f['intervals/trials']; print('trials', tr['start_time'][:], tr['stop_time'][:])
for k in ['licking','reward_zones','running']:
    dd=f[b+'BehavioralEpochs/'+k+'/data'][:]; tt=f[b+'BehavioralEpochs/'+k+'/timestamps'][:]
    print(k, np.unique(dd, return_counts=True), dd[:6], tt[:6])
v=f[b+'BehavioralEvents/valve_openings/data'][:]; print('valve', v[:5], f[b+'BehavioralEvents/valve_openings/timestamps'][:5])
print(f[b+'Position/SpatialSeries/reference_frame'][()])
t=time.time(); F=f['processing/ophys/DfOverF/RoiResponseSeries/data'][:]; print('dff read', time.time()-t, F.shape, f['processing/ophys/DfOverF/RoiResponseSeries/data'].chunks, f['processing/ophys/DfOverF/RoiResponseSeries/data'].compression)
print('dff stats', np.nanpercentile(F,[0,1,50,99,100]), np.isnan(F).sum())
im=f['processing/ophys/ImageSegmentation/PlaneSegmentation/image_mask']; print('mask chunks', im.chunks, im.compression)
t=time.time(); mk=im[:50]; print('mask 50 read', time.time()-t, (mk>0).sum(axis=(1,2))[:10])
EOF
```

```
pos 0.0 4.0 pt [0.    0.008 0.016] [989.872 989.88  989.888] 0.008000000000009777 ft [0.    0.032 0.064] [989.84  989.872 989.888] 0.03200000000003911 29422
speed [-0.43071104  0.          0.22971255  1.0337065 ]
trials [  0.    110.928 221.776 339.992 438.64  570.584 651.072 872.232] [109.88  220.704 338.936 437.584 569.504 649.976 871.176 989.888]
licking (array([-1,  1], dtype=int32), array([532, 532])) [ 1 -1  1 -1  1 -1] [3.328 3.408 4.936 5.024 5.12  5.2  ]
reward_zones (array([-1,  1], dtype=int32), array([32, 32])) [ 1 -1  1 -1  1 -1] [ 4.552 10.072 20.088 31.688 43.512 51.976]
running (array([-1,  1], dtype=int32), array([1583, 1584])) [ 1 -1  1 -1  1 -1] [0.08  0.136 0.192 0.232 0.256 0.28 ]
valve [0.1 0.1 0.1 0.1 0.1] [  5.088  20.712  44.064  97.832 113.64 ]
b'(0) is start of corridor.'
dff read 1.5120036602020264 (29422, 941) None None
dff stats [-1.4221698  -0.30348611  0.02093984  1.04239009 11.42276001] 0
mask chunks None None
mask 50 read 0.3056676387786865 [246 171 227 353 263 204 392 278 270 283]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u; nproc; free -g | head -2
```

```
Sat Dec 12 05:24:23 UTC 2026
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           3          14
```

**Agent calls Bash**

```bash
cd $TMPDIR && curl -s -m 30 "https://api.github.com/repos/Wahl-lab/Heiser_BrainwideMicrostrokes/git/trees/2bc9f982a7805f62087403634660c4a9a51cc74b?recursive=1" | python -c "import json,sys; d=json.load(sys.stdin); [print(x['path'], x.get('size')) for x in d.get('tree',[]) if x['type']=='blob' and x['path'].endswith(('.py','.txt','.md','.csv'))]" | head -100
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p code && cd code && C=2bc9f982a7805f62087403634660c4a9a51cc74b; for p in linear_corridor_analysis/pc_classifier.py linear_corridor_analysis/place_cell_params.txt linear_corridor_analysis/hheise_placecell.py bayesian_decoder/bayesian_decoder.py bayesian_decoder/decoder_params.txt bayesian_decoder/hheise_decoder.py place_cell_transitions/place_cell_transitions.py experimental_groups/hheise_grouping.py experimental_groups/animal_groups.csv functional_connectivity/Kiessler_Gjorgjieva/figure-5/figure-5cd.py functional_connectivity/Kiessler_Gjorgjieva/figure-5/precompute-decon-dff-calc-corrmat-distancemat-all-cells.py functional_connectivity/Kiessler_Gjorgjieva/utilities.py vr_behavior/hheise_behav.py; do curl -s -m 60 -o $(basename $p) https://raw.githubusercontent.com/Wahl-lab/Heiser_BrainwideMicrostrokes/$C/$p; done; wc -l *; cat place_cell_params.txt decoder_params.txt animal_groups.csv
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code && sed -n 1,379p pc_classifier.py | grep -v "^\s*#" | grep -v '^\s*$' | head -330
```

```
"""
Created on 07/12/2021 15:32
@author: hheise
Functions that constitute the place cell classification pipeline for hheise_placecell.PlaceCells.
"""
import numpy as np
from typing import List, Optional, Tuple, Iterable, Union
import random
from schema import common_img, hheise_placecell
def bin_activity_to_vr(traces: np.ndarray, spikes: np.ndarray, n_bins: int,
                       trial_mask: np.ndarray, running_masks: Union[np.recarray, list], bin_frame_counts: Iterable,
                       key: Optional[dict] = None) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Spatially bins the dF/F and deconvolved traces of many neurons to the VR position. Extracted from
    BinnedActivity.make() because it is also used to bin the shuffled trace during place cell bootstrapping.
    Args:
        traces: dF/F traces with shape (n_neurons, n_frames_in_session), queried from common_img.Segmentation.ROI().
        spikes: CASCADE spike prediction of the trace, same shape and source as races.
        n_bins: Number of bins into which the trace should be binned, queried from PCAnalysis().
        trial_mask: 1D array with length n_frames_in_session, queried from PCAnalysis().
[... 238 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && grep -n -i -A40 "class TransientOnly" hheise_placecell.py | grep -v '^\S*\s*#' | head -90; grep -n -i "def get_noise\|fwhm\|def get_significant\|def bin_" *.py | head
```

```
143:class TransientOnly(dj.Computed):
144-    definition = """ # Transient-only thresholded traces of dF/F traces
145-    -> PCAnalysis
146-    ------
147-    time_transient = CURRENT_TIMESTAMP : timestamp   # automatic timestamp
148-    """
149-
150-    class ROI(dj.Part):
151-        definition = """ # Data of single neurons
152-        -> TransientOnly
153-        mask_id : smallint   #  Mask index (as in Segmentation.ROI, base 0)
154-        -----
155-        sigma   : float      # Noise level of dF/F determined by FWHM of Gaussian KDE (from Koay et al. 2019)
156-        trans   : longblob   # 1d array with shape (n_frames,) with transient-only thresholded dF/F
157-        """
158-
159-    def make(self, key: dict) -> None:
160-        """
161-        Automatically threshold dF/F for all traces of Segmentation.ROI() using FWHM from Koay et al. (2019)
162-
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && sed -n 181,215p hheise_placecell.py; grep -n "def align_days" -A30 place_cell_transitions.py | head -40
```

```
# get points above/below y_max that is closest to max_y/2 by subtracting it from the data and
            # looking for the minimum absolute value
            nearest_above = (np.abs(y_data[y_max:] - max(y_data) / 2)).argmin()
            nearest_below = (np.abs(y_data[:y_max] - max(y_data) / 2)).argmin()
            # get FWHM by subtracting the x-values of the two points
            fwhm = x_data[nearest_above + y_max] - x_data[nearest_below]
            # noise level is FWHM/2.3548 (https://en.wikipedia.org/wiki/Full_width_at_half_maximum)
            sigma = fwhm / 2.3548

            # Get time points where dF/F is above the threshold
            if sigma <= 0:
                raise ValueError('Sigma estimation of {} failed.'.format(dict(**key, mask_id=unit_id)))
            else:
                idx = np.where(traces[i] >= params['trans_thresh'] * sigma)[0]

            # Find blocks of sufficient length for a significant transient
            if idx.size > 0:
                blocks = np.split(idx, np.where(np.diff(idx) != 1)[0] + 1)
                duration = int(params['trans_length'] / (1 / (common_img.ScanInfo & key).fetch1('fr')))
                try:
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && grep -n "def align\|align_days" *.py | head; grep -n "def get_early\|early_day\|late_day\|pre_days\|include_d1" hheise_grouping.py | head -20
```

```
hheise_behav.py:1239:    def align_behavior_files(trial_key: dict, encoder: np.ndarray, position: np.ndarray, trigger: np.ndarray,
place_cell_transitions.py:20:def quantify_place_cell_transitions(pc_list, align_days=False, day_diff=3, shuffle=None, avg_mat=False):
place_cell_transitions.py:42:        if align_days:
place_cell_transitions.py:148:pc_transition = quantify_place_cell_transitions(pc_list=is_pc, align_days=True)
place_cell_transitions.py:150:pc_transition_rng = quantify_place_cell_transitions(pc_list=is_pc, shuffle=1000, avg_mat=True, align_days=True)
utilities.py:44:def align_days_poststroke(indices):
utilities.py:54:def align_row(row):
utilities.py:55:    idx = align_days_poststroke(row.index)
utilities.py:60:def align_df_poststroke(df):
utilities.py:63:    melted['rel_days'] = align_days_poststroke(melted['rel_days'])
36:    early_day       : tinyint           # Day after microsphere injection until when to compute early poststroke performance
38:    late_day        : tinyint           # Day after microsphere injection from when to compute late poststroke performance. Overrides n_last_sessions if mouse has less than >n_last_sessions< sessions after late_day.
40:    include_d1='0'  : tinyint # Bool flag whether to include poststroke day 1 in performance clustering
104:                f'mouse_id={key["mouse_id"]}').get_normalized_performance(attr=params['perf_metric'], pre_days=3,
115:        # Early timepoint (invert include_d1 to get first poststroke day)
116:        early = perf[(perf['day'] > (1 - params['include_d1'])) & (perf['day'] <= params['early_day'])]['performance'].mean()
119:        if (perf['day'] >= params['late_day']).sum() < params['n_last_sessions']:
120:            # If mouse has less than >n_last_sessions< sessions after late_day,
122:            late = perf[perf['day'] >= params['late_day']]['performance'].mean()
Shell cwd was reset to
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && sed -n 20,60p place_cell_transitions.py; sed -n 40,70p utilities.py; grep -n "get_normalized_performance" -A40 hheise_behav.py | grep -n "day\|norm\|pre_days\|mean" | head -30
```

```
def quantify_place_cell_transitions(pc_list, align_days=False, day_diff=3, shuffle=None, avg_mat=False):

    def get_adjusted_cell_counts(class_arr):
        counts = np.bincount(class_arr)[1:]
        if len(counts) == 1:
            counts = np.append(counts, values=0)
        elif len(counts) == 2:
            pass
        else:
            return
        return counts

    pc_transitions = []

    for mouse_idx, mouse in enumerate(pc_list):

        mouse_id = list(mouse.keys())[0]
        # if mouse_id == '63_1':
        #     break
        # Extract data and align days if necessary
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && grep -v '^\s*#' bayesian_decoder.py | grep -v '^\s*$' | sed -n '1,400p' | grep -n "def \|log\|norm\|prior\|window\|std\|argmax\|occup\|gauss" | head -60
```

```
55:df_long['value_norm'] = df_long.groupby('metric').transform(lambda x: (x - x.mean()) / x.std())
57:ax = sns.boxplot(data=df_long, x='metric', y='value_norm', hue='neuron_subset', showfliers=False)
96:test = numeric_only.apply(scistats.normaltest)
105:chance = chance[~chance.index.str.contains('std')]
127:mouse_sd = df.groupby('mouse_id')[chance.index].std()         # Error metric SDs
148:numeric_only_filt = numeric_only.iloc[:, (~numeric_only.columns.str.contains('shift')) & (~numeric_only.columns.str.contains('std'))]
289:    rel_sess = np.arange(len(rel_day)) - np.argmax(np.where(rel_day <= 0, rel_day, -np.inf))
292:    norm = mouse_data[useful_metrics] / mouse_data[rel_day.isin([-2, -1, 0])][useful_metrics].mean()
293:    norm = norm.add_suffix('_norm')
295:                                     period=period, rel_days=rel_day, period_day=phase_sess, **norm)))
301:data.pivot(index='rel_days', columns='mouse_id', values='specificity_rz_norm').to_clipboard(header=False, index=False)
305:                                                   values='specificity_rz_norm').loc[['pre', 'early', 'late']]
310:avg = merge.groupby(['mouse_id', 'period'])[[*useful_metrics, *[x+'_norm' for x in useful_metrics]]].mean(numeric_only=True)
345:def sigmoid(x, L, k, x0):
349:y_noise = 0.1 * np.random.normal(size=x_data.size)
368:def white_extend_cmap(cmap_name, white_frac, cmap_res=256):
390:ax = sns.heatmap(conf_norm.T, cmap='magma')
392:plt.savefig(r'C:\Users\hheise.UZH\Desktop\preprint\bayesian_decoder\M114_20220809_trial2_confidence_norm.png')
Shell cwd was reset to
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && grep -n "def \|norm.pdf\|log\|window\|prior\|std\|argmax\|zone\|sensitiv\|accuracy" hheise_decoder.py | head -90
```

```
15:import login
17:login.connect()
30:    window_halfsize : float                 # Half-size of decoding window (for raw activity trace) in seconds
47:    accuracy                : float     # Fraction of frames where the bin was correctly predicted 
50:    mae_std                 : float     # Standard deviation of the absolute error (SD-AE) (per frame)
52:    mse_std                 : float     # Standard deviation of the mean squared error
56:    acc_shift               : float     # Time shift of the predicted position that maximized the accuracy (in seconds). Negative shift means that prediction was delayed relative to true position.
58:    mae_in_rz               : float     # MAE when considering only frames where the mouse was inside a reward zone
59:    mae_in_rz_std           : float     # SD-AE when considering only frames where the mouse was inside a reward zone
60:    mae_out_rz              : float     # MAE when considering only frames where the mouse was outside a reward zone
61:    mae_out_rz_std          : float     # SD-AE when considering only frames where the mouse was outside a reward zone
63:    # Same errors, but computed when splitting the corridor into quadrants, taking into account the periodicity of reward zones
64:    accuracy_quad           : float     # Quadrant-wise accuracy
67:    mae_quad_std            : float     # Standard deviation of the quadrant-wise MAE
69:    mse_quad_std            : float     # Standard deviation of the quadrant-wise MSE
74:    acc_shift_quad          : float     # Time shift of the predicted position that maximized the quadrant-wise accuracy (in seconds)
75:    acc_max_quad            : float     # Quadrant-wise accuracy with predicted positions shifted by 'acc_shift' seconds
77:    mae_in_rz_quad_std      : float     # Quadrant-wise SD-AE when using only frames where the mouse was inside a RZ
79:    mae_out_rz_quad_std     : float     # Quadrant-wise SD-AE when using only frames where the mouse was outs
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && sed -n 148,300p hheise_decoder.py | grep -v '^\s*$' | head -150
```

```
def make(self, key):
        # print(key)
        # Fetch data
        params = (BayesianParameter & key).fetch1()
        fr = (common_img.ScanInfo & key).fetch1('fr')
        half_win_frames = int(np.round(fr * params['window_halfsize']))
        # Hard-code place_cell_id=2, most commonly used
        key['place_cell_id'] = 2
        bin_size = (hheise_placecell.PlaceCellParameter & key).fetch1('bin_length')
        if params['data_type'] == 'dff':
            act = (common_img.Segmentation & key).get_traces('dff')
            bin_act = np.stack((hheise_placecell.BinnedActivity.ROI & key).fetch('bin_activity'))
        elif params['data_type'] == 'decon':
            act = (common_img.Segmentation & key).get_traces('decon', decon_id=1)
            bin_act = np.stack((hheise_placecell.BinnedActivity.ROI & key).fetch('bin_spikerate'))
        else:
            raise NotImplementedError(f'Data type "{params["data_type"]}" not implemented.')
        trial_mask = (hheise_placecell.PCAnalysis & key).fetch1('trial_mask')
        pos = (hheise_behav.VRSession & key).get_array(attr='pos', get_frame_avg=True,
                                                       as_dataframe=True)['pos'].to_numpy()
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && sed -n 336,366p hheise_decoder.py; sed -n 505,545p hheise_decoder.py; grep -n "def get_trial_avg" -A25 hheise_placecell.py | grep -v '"""' | head -30; grep -n "stability" hheise_placecell.py | head -20
```

```
# neuron_zero_prob = np.zeros(y.shape) * np.nan

        for t in range(win, y.shape[1] - win):

            # print(t)

            curr_win = np.arange(t - win, t + win + 1)  # Get indices of time t +/- "win" frame window

            # Get mean activity in the current window
            win_mean = np.mean(y[:, curr_win], axis=1)

            # Get probability to be in each bin for each neuron
            # -> Formula adjusted from Shuman2020 to work in log space to handle very small probability numbers
            offset = -0.5 * np.log(2 * np.pi * x_sd ** 2)
            exponent = -((win_mean[:, None] - x_mean) ** 2) / (2 * x_sd ** 2)
            bin_prob = offset + exponent

            # Normalize probability (bin with highest probability is always == 1)
            with np.errstate(divide='ignore', invalid='ignore'):
                bin_prob_norm = bin_prob - np.max(bin_prob, axis=1)[:, None]
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && sed -n 740,760p hheise_placecell.py; sed -n 860,876p hheise_placecell.py
```

```
"""
            smoothed = gaussian_filter1d(act_map, sigma, axis=1)
            # First, correlate trials in the first vs second half of the session
            half_point = int(np.round(smoothed.shape[2] / 2))
            first_half = np.mean(smoothed[:, :, :half_point], axis=2)
            second_half = np.mean(smoothed[:, :, half_point:], axis=2)
            r_half = np.vstack([np.corrcoef(first_half[x], second_half[x])[0, 1] for x in range(len(smoothed))])
            fisher_z_half = np.arctanh(r_half)

            # Then, correlate even and odd trials
            even = np.mean(smoothed[:, :, ::2], axis=2)
            odd = np.mean(smoothed[:, :, 1::2], axis=2)
            r_even = np.vstack([np.corrcoef(even[x], odd[x])[0, 1] for x in range(len(smoothed))])
            fisher_z_even = np.arctanh(r_even)

            # Within-session stability is the average of the two measures
            stab = np.mean(np.hstack((fisher_z_half, fisher_z_even)), axis=1)

            return stab

[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && grep -n "percentile\|quantile\|95\|place\|def \|112\|121\|63\|last3" figure-5cd.py | head -50; grep -n "corrcoef\|dff\|decon\|percentile\|distance" precompute-decon-dff-calc-corrmat-distancemat-all-cells.py | head -30
```

```
13:from utilities import plot_quantiles_with_data, remove_unwanted_mice, df_corr_result, get_correlation_vector, avg_over_columns, divide_pre_early_late, avg_over_columns_nanmean
18:control =  [33, 83, 91, 93, 95, 108, 111, 112, 114, 115, 116, 122]
20:stroke = [41, 63, 69, 85, 86, 89, 90, 110, 113]
22:no_recovery = [41, 63, 69, 110]
24:sham = [91, 111, 115, 122, 33, 83, 93, 95, 108, 112, 114, 116]
27:control.remove(112)
28:sham.remove(112)
30:unwanted_mice = [121, 112]
32:def remove_mice_from_df(df, mice, axis = 0):
36:            filtered_df.drop(m, axis = axis, inplace = True)
39:def get_unique_cell_pair_categories(pc_df):
48:def apply_function_to_cells(df1, df2, func, ignore_nan=False):
86:def make_boxplots_pre_early_late(fig, axs, statistic_df_list, mouse_groups_coarse,
96:        axs[i] = plot_quantiles_with_data(axs[i], categories_str_list, 
101:def counts_from_uniques(cell, values):
104:def map_days_pre_early_late(day):
112:def map_mouse_behaviour_group_coarse(mouse):
118:def map_mouse_behaviour_group_fine(mouse):
126:def plot_grouped_boxplots(df, suptitle, baseline):
169:    def __init__(self, dset, quantile):
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/code; grep -n "1G\|Fig. 1 \|Figure 1G\|G Correlation\|Pearson correlation" paper/10.1038-s41467-025-58688-4.txt | cut -c1-200 | head; grep -o "G Pearson[^.]*\.[^.]*\.\|G Correlation[^.]*\.[^.]*\." paper/10.1038-s41467-025-58688-4.txt | head -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -o "Fig. 1 Microstrokes.\{0,4000\}" paper/10.1038-s41467-025-58688-4.txt | grep -o " F .\{0,1500\}"; grep -o "Fig. 5 .\{0,3000\}" paper/10.1038-s41467-025-58688-4.txt | head -c 3000
```

Result: not kept, because it reads the paper's text.

**Agent calls Write**

```json
{
 "file_path": "entries/heiser-2025/heiser2025.py",
 "content": "\"\"\"Loading and measures for Heiser et al. (2025) on DANDI:001184.\n\nPaper: Heiser, Kiessler, Roggenbach, Ibanez, Wieckhorst, Helmchen, Gjorgjieva and Wahl (2025),\n\"Brain-wide microstrokes affect the stability of memory circuits in the hippocampus\", Nature\nCommunications, doi:10.1038/s41467-025-58688-4. Claims: claims/heiser-2025.yaml.\n\nEach NWB file is one imaging session of one mouse. It holds dF/F of all accepted ROIs, the ROI\nmasks, the VR position and speed (125 Hz), lick, reward-zone and running epochs, the trials and\nthe session's SI task performance (`si_perf`). It holds no cross-session cell matches, no\nCASCADE spike probabilities, no histology and no sensorimotor tests.\n\nWhere each parameter comes from:\n- \"Methods\" means the paper's Methods section named after it; \"code\" means the paper's repository\n  github.com/Wahl-lab/Heiser_BrainwideMicrostrokes at commit 2bc9f982a7805f62087403634660c4a9a51cc74b\n  (Code availability), file named after it; \"claims\" means claims/heiser-2025.yaml.\n- A detail neither fixes is marked \"standard choice\" when it cannot change a result, and\n  \"assumption\" otherwise.\n\"\"\"\n\nimport ast\nimport re\nfrom concurrent.futures import ProcessPoolExecutor\n\nimport h5py\nimport numpy as np\nimport pandas as pd\nimport remfile\nimport requests\nfrom scipy import stats\nfrom scipy.ndimage import gaussian_filter1d\n\nDANDISET = \"001184\"\n# The version the paper cites (Data availability: 10.48324/dandi.001184/0.240829.1458); it is\n# also the only published version.\nVERSION = \"0.240829.1458\"\nAPI = \"https://api.dandiarchive.org/api\"\n\n# Groups of the 20 mice the paper analyses (Supplementary Table S2). Stroke = Recovery + No Recovery.\nGROUPS = {\n    33: \"Sham\", 83: \"Sham\", 91: \"Sham\", 93: \"Sham\", 95: \"Sham\", 108: \"Sham\", 111: \"Sham\",\n    114: \"Sham\", 115: \"Sham\", 116: \"Sham\", 122: \"Sham\",\n    85: \"Recovery\", 86: \"Recovery\", 89: \"Recovery\", 90: \"Recovery\", 113: \"Recovery\",\n    41: \"No Recovery\", 63: \"No Recovery\", 69: \"No Recovery\", 110: \"No Recovery\",\n}\nGROUP_ORDER = [\"Sham\", \"Recovery\", \"No Recovery\"]\nPHASE_ORDER = [\"healthy\", \"early\", \"late\"]\n# Sham-operated mice (no injection), hard-coded in the code, experimental_groups/hheise_grouping.py\n# (claims, fig3a-outcome-groups).\nSHAM_OPERATED = [91, 111, 115, 122]\n# Mice with anticipatory licking (Methods, Training protocol).\nANTICIPATORY = [33, 69, 91, 93, 110, 122]\n# Sex from Table S2.\nMALE = [33, 69, 91, 93, 116]\n\n# VR corridor (Methods, Virtual environment and task): 4 m, reward zones 40 cm wide centred at\n# 30, 137, 243 and 350 cm.\nTRACK_CM = 400.0\nRZ_CENTRES_CM = np.array([30.0, 137.0, 243.0, 350.0])\nRZ_WIDTH_CM = 40.0\n\n# Place cells (Methods, Linear corridor analysis). \"code\" values from\n# linear_corridor_analysis/place_cell_params.txt and pc_classifier.py, run as a variant.\nBIN_CM = 5.0\nN_BINS = 80\nRUN_THRESH_CM_S = 5.0\nPC_MAIN = dict(name=\"methods\", trans_sigma=3.0, infield=6.0, smooth=\"gauss\", trans_count=True)\nPC_CODE = dict(name=\"code\", trans_sigma=4.0, infield=7.0, smooth=\"boxcar\", trans_count=False)\nMIN_FIELD_BINS = 3        # 15 cm\nBASE_FRAC = 0.25          # baseline = mean of the lowest quartile of bins\nFIELD_THRESH = 0.25       # 25% of max minus baseline\nTRANS_LEN_S = 0.5\nTRANS_TIME = 0.2\nSPLIT = 50                # shuffle pieces, frames\nN_SHUFFLE = 1000\nP_PF = 0.05\n\n\n# ----------------------------------------------------------------------------------------------\n# Listing and loading\n# ----------------------------------------------------------------------------------------------\n\ndef list_sessions(version=VERSION):\n    \"\"\"One row per NWB asset, with mouse, date, phase and day after injection from the file's\n    session_description, read from the archive's asset metadata through the file itself.\"\"\"\n    url = f\"{API}/dandisets/{DANDISET}/versions/{version}/assets/?page_size=1000\"\n    assets = requests.get(url, timeout=60).json()[\"results\"]\n    rows = []\n    for a in assets:\n        m = re.match(r\"sub-(\\d+)/sub-\\d+_ses-session-hheise-M\\d+-(\\d{4}-\\d{2}-\\d{2})-(\\d+)_\", a[\"path\"])\n        rows.append(dict(mouse=int(m.group(1)), date=m.group(2), asset_id=a[\"asset_id\"],\n                         path=a[\"path\"], size=a[\"size\"]))\n    return pd.DataFrame(rows).sort_values([\"mouse\", \"date\"]).reset_index(drop=True)\n\n\ndef s3_url(asset_id):\n    r = requests.head(f\"{API}/assets/{asset_id}/download/\", allow_redirects=True, timeout=60)\n    return r.url\n\n\ndef open_nwb(asset_id):\n    return h5py.File(remfile.File(s3_url(asset_id)), \"r\")\n\n\ndef parse_description(text):\n    \"\"\"session_description holds a Python dict literal with Mouse, Date, Phase and\n    'Days after microsphere injection'.\"\"\"\n    text = re.sub(r\"datetime\\.date\\((\\d+), (\\d+), (\\d+)\\)\", r\"'\\1-\\2-\\3'\", text)\n    d = ast.literal_eval(text)\n    return dict(phase_label=d[\"Phase\"], day=int(d[\"Days after microsphere injection\"]),\n                desc_mouse=int(d[\"Mouse\"]))\n\n\ndef _intervals(f, name):\n    \"\"\"Onset and offset times of an IntervalSeries (data +1 at onset, -1 at offset).\"\"\"\n    g = f[f\"processing/behavior/BehavioralEpochs/{name}\"]\n    d = g[\"data\"][:]\n    t = g[\"timestamps\"][:]\n    return t[d > 0], t[d < 0]\n\n\ndef load_behavior(f):\n    \"\"\"Behaviour on its own 125 Hz clock, and the imaging frame times.\"\"\"\n    b = \"processing/behavior/\"\n    out = dict(\n        pos_t=f[b + \"Position/SpatialSeries/timestamps\"][:],\n        pos_cm=f[b + \"Position/SpatialSeries/data\"][:, 0] * 100.0,      # metres -> cm\n        speed_cm_s=f[b + \"BehavioralTimeSeries/speed/data\"][:, 0] * 100.0,\n        trial_start=f[\"intervals/trials/start_time\"][:],\n        trial_stop=f[\"intervals/trials/stop_time\"][:],\n        si_perf=f[\"intervals/trials/si_perf\"][:],\n        frame_t=f[\"processing/ophys/DfOverF/RoiResponseSeries/timestamps\"][:],\n        rate=float(f[\"general/optophysiology/CA1/imaging_rate\"][()]),\n        grid_spacing=f[\"general/optophysiology/CA1/grid_spacing\"][:],\n    )\n    out[\"lick_on\"], out[\"lick_off\"] = _intervals(f, \"licking\")\n    out[\"rz_on\"], out[\"rz_off\"] = _intervals(f, \"reward_zones\")\n    out[\"run_on\"], out[\"run_off\"] = _intervals(f, \"running\")\n    return out\n\n\ndef frame_behavior(beh):\n    \"\"\"Position, speed and trial of each imaging frame. Frame times lie on the 125 Hz behaviour\n    clock (checked in the notebook), so the behaviour sample at or before each frame is used.\"\"\"\n    idx = np.clip(np.searchsorted(beh[\"pos_t\"], beh[\"frame_t\"], side=\"right\") - 1, 0, len(beh[\"pos_t\"]) - 1)\n    pos = beh[\"pos_cm\"][idx]\n    speed = beh[\"speed_cm_s\"][idx]\n    trial = np.full(len(idx), -1)\n    for i, (a, b) in enumerate(zip(beh[\"trial_start\"], beh[\"trial_stop\"])):\n        trial[(beh[\"frame_t\"] >= a) & (beh[\"frame_t\"] <= b)] = i\n    bins = np.clip((pos // BIN_CM).astype(int), 0, N_BINS - 1)\n    running = (speed > RUN_THRESH_CM_S) & (trial >= 0)\n    return dict(pos=pos, speed=speed, trial=trial, bins=bins, running=running)\n\n\n# ----------------------------------------------------------------------------------------------\n# Behaviour measures\n# ----------------------------------------------------------------------------------------------\n\ndef rz_borders_cm():\n    \"\"\"Reward zone borders from the Methods (centre +- 20 cm).\"\"\"\n    return np.stack([RZ_CENTRES_CM - RZ_WIDTH_CM / 2, RZ_CENTRES_CM + RZ_WIDTH_CM / 2], axis=1)\n\n\ndef in_rz(pos_cm, borders=None):\n    borders = rz_borders_cm() if borders is None else borders\n    return np.any([(pos_cm >= a) & (pos_cm < b) for a, b in borders], axis=0)\n\n\ndef lick_si(beh, n_bins=120):\n    \"\"\"SI of the lick histogram (Methods, Training protocol, equation 1): licks binned in 120\n    spatial bins, lick probability per bin = fraction of trials with at least one lick there,\n    p_i = occupancy fraction of bin i (all behaviour samples within trials; standard choice).\"\"\"\n    edges = np.linspace(0, TRACK_CM, n_bins + 1)\n    lick_pos = np.interp(beh[\"lick_on\"], beh[\"pos_t\"], beh[\"pos_cm\"])\n    n_tr = len(beh[\"trial_start\"])\n    hit = np.zeros((n_tr, n_bins), bool)\n    occ = np.zeros(n_bins)\n    for i, (a, b) in enumerate(zip(beh[\"trial_start\"], beh[\"trial_stop\"])):\n        sel = (beh[\"lick_on\"] >= a) & (beh[\"lick_on\"] <= b)\n        hb = np.clip(np.digitize(lick_pos[sel], edges) - 1, 0, n_bins - 1)\n        hit[i, hb] = True\n        m = (beh[\"pos_t\"] >= a) & (beh[\"pos_t\"] <= b)\n        occ += np.histogram(beh[\"pos_cm\"][m], edges)[0]\n    lam = hit.mean(axis=0)\n    p = occ / occ.sum()\n    lbar = np.sum(p * lam)\n    with np.errstate(divide=\"ignore\", invalid=\"ignore\"):\n        terms = p * (lam / lbar) * np.log2(lam / lbar)\n    return float(np.nansum(terms))\n\n\ndef behavior_summary(beh):\n    lick_pos = np.interp(beh[\"lick_on\"], beh[\"pos_t\"], beh[\"pos_cm\"])\n    n_tr = len(beh[\"trial_start\"])\n    within = (beh[\"pos_t\"] >= beh[\"trial_start\"][0]) & (beh[\"pos_t\"] <= beh[\"trial_stop\"][-1])\n    # Reward zones as the file's reward_zones epochs place them: position at each entry and exit.\n    rz_entry = np.interp(beh[\"rz_on\"], beh[\"pos_t\"], beh[\"pos_cm\"])\n    rz_exit = np.interp(beh[\"rz_off\"], beh[\"pos_t\"], beh[\"pos_cm\"])\n    return dict(\n        n_trials=n_tr,\n        n_licks=len(lick_pos),\n        licks_per_trial=len(lick_pos) / n_tr,\n        pct_licks_in_rz=100.0 * np.mean(in_rz(lick_pos)) if len(lick_pos) else np.nan,\n        mean_speed=float(np.mean(beh[\"speed_cm_s\"][within])),\n        si_perf=float(beh[\"si_perf\"][0]),\n        si_perf_unique=len(np.unique(beh[\"si_perf\"])),\n        si_mine=lick_si(beh),\n        rz_entry=rz_entry, rz_exit=rz_exit,\n        pos_min=float(beh[\"pos_cm\"].min()), pos_max=float(beh[\"pos_cm\"].max()),\n        speed_min=float(beh[\"speed_cm_s\"].min()), speed_max=float(beh[\"speed_cm_s\"].max()),\n    )\n\n\n# ----------------------------------------------------------------------------------------------\n# Spatial maps, place cells, stability\n# ----------------------------------------------------------------------------------------------\n\ndef trial_maps(F, fb):\n    \"\"\"Mean dF/F per 5-cm bin and trial over running frames (code, pc_classifier.bin_activity_to_vr),\n    shape (cells, bins, trials); NaN where a trial has no running frame in a bin.\"\"\"\n    n_tr = fb[\"trial\"].max() + 1\n    out = np.full((F.shape[1], N_BINS, n_tr), np.nan, np.float32)\n    for t in range(n_tr):\n        m = fb[\"running\"] & (fb[\"trial\"] == t)\n        b = fb[\"bins\"][m]\n        cnt = np.bincount(b, minlength=N_BINS)\n        s = np.zeros((N_BINS, F.shape[1]), np.float64)\n        np.add.at(s, b, F[m])\n        ok = cnt > 0\n        out[:, ok, t] = (s[ok] / cnt[ok, None]).T\n    return out\n\n\ndef map_weights(fb):\n    \"\"\"Weights such that W @ F gives the trial average of per-trial bin means (the map that\n    trial_maps() then nanmean over trials gives), for the running frames. Returns frame indices,\n    their bins and weights.\"\"\"\n    m = np.where(fb[\"running\"])[0]\n    tr, b = fb[\"trial\"][m], fb[\"bins\"][m]\n    n_tr = fb[\"trial\"].max() + 1\n    cnt = np.zeros((n_tr, N_BINS))\n    np.add.at(cnt, (tr, b), 1)\n    n_tr_bin = (cnt > 0).sum(axis=0)\n    w = 1.0 / (cnt[tr, b] * n_tr_bin[b])\n    return m, b, w\n\n\ndef smooth_maps(maps, kind):\n    \"\"\"Methods: Gaussian, sigma 5 cm = 1 bin. Code (pc_classifier.smooth_trace, bin_window_avg=3):\n    mean over bins i-3 .. i+2.\"\"\"\n    if kind == \"gauss\":\n        return gaussian_filter1d(maps, 1.0, axis=-1)\n    cs = np.concatenate([np.zeros(maps.shape[:-1] + (1,)), np.cumsum(maps, axis=-1)], axis=-1)\n    n = maps.shape[-1]\n    i = np.arange(n)\n    lo = np.clip(i - 3, 0, n)\n    hi = np.clip(i + 3, 0, n)\n    return (cs[..., hi] - cs[..., lo]) / (hi - lo)\n\n\ndef noise_sigma(F):\n    \"\"\"Noise level of each trace from the FWHM of its dF/F distribution (Methods; code,\n    hheise_placecell.TransientOnly, Gaussian KDE on 1000 points). The KDE is evaluated by binning\n    each trace into 1000 bins and smoothing with the Scott bandwidth (standard choice; it\n    approximates the code's scipy gaussian_kde).\"\"\"\n    out = np.empty(F.shape[1])\n    for c in range(F.shape[1]):\n        x = F[:, c].astype(np.float64)\n        lo, hi = x.min(), x.max()\n        h, edges = np.histogram(x, 1000, (lo, hi))\n        dx = edges[1] - edges[0]\n        bw = x.std() * len(x) ** (-1 / 5)\n        y = gaussian_filter1d(h.astype(float), max(bw / dx, 1e-6), mode=\"constant\")\n        xc = (edges[:-1] + edges[1:]) / 2\n        k = y.argmax()\n        half = y[k] / 2\n        above = np.abs(y[k:] - half).argmin() + k\n        below = np.abs(y[:k] - half).argmin() if k > 0 else 0\n        out[c] = (xc[above] - xc[below]) / 2.3548\n    return out\n\n\ndef transient_mask(F, sigma, k, rate):\n    \"\"\"Frames within significant transients: at least 0.5 s above k * sigma (Methods; code\n    hheise_placecell.TransientOnly; threshold from 0, run length int(0.5 * rate) frames).\"\"\"\n    above = F >= (k * sigma)[None, :]\n    dur = int(TRANS_LEN_S / (1.0 / rate))\n    out = np.zeros_like(above)\n    for c in np.where(above.any(axis=0))[0]:\n        a = np.concatenate([[False], above[:, c], [False]])\n        d = np.diff(a.astype(np.int8))\n        s, e = np.where(d == 1)[0], np.where(d == -1)[0]\n        for i, j in zip(s, e):\n            if j - i >= dur:\n                out[i:j, c] = True\n    return out\n\n\ndef detect_fields(S, tcount, occ, infield, frac_thresh=TRANS_TIME):\n    \"\"\"Vectorised place-field criteria for smoothed maps S (cells, bins).\n    tcount (cells, bins): transient measure per bin over running frames (count of transient frames\n    for the Methods, sum of transient-only dF/F for the code); occ (bins,): running frames per bin.\n    Outside the field excludes all potential fields of the cell (code, pc_classifier.is_strong_enough).\n    Returns pass flag per cell and the list of passing fields (cell, start, end).\"\"\"\n    n_c, n_b = S.shape\n    fmax = S.max(axis=1)\n    fbase = np.sort(S, axis=1)[:, : int(round(n_b * BASE_FRAC))].mean(axis=1)\n    thr = fbase + FIELD_THRESH * (fmax - fbase)\n    M = S >= thr[:, None]\n    pad = np.zeros((n_c, 1), bool)\n    d = np.diff(np.concatenate([pad, M, pad], axis=1).astype(np.int8), axis=1)\n    cs_, ss = np.nonzero(d == 1)\n    ce_, ee = np.nonzero(d == -1)\n    width = ee - ss\n    csum = np.concatenate([np.zeros((n_c, 1)), np.cumsum(S, axis=1)], axis=1)\n    tsum = np.concatenate([np.zeros((n_c, 1)), np.cumsum(tcount, axis=1)], axis=1)\n    osum = np.concatenate([[0], np.cumsum(occ)])\n    infield_mean = (csum[cs_, ee] - csum[cs_, ss]) / width\n    all_w = M.sum(axis=1)\n    all_s = np.where(M, S, 0).sum(axis=1)\n    with np.errstate(divide=\"ignore\", invalid=\"ignore\"):\n        out_mean = (csum[:, -1] - all_s) / (n_b - all_w)\n        frac = (tsum[cs_, ee] - tsum[cs_, ss]) / (osum[ee] - osum[ss])\n    ok = (width >= MIN_FIELD_BINS) & (infield_mean >= infield * out_mean[cs_]) & (frac >= frac_thresh)\n    passed = np.zeros(n_c, bool)\n    passed[cs_[ok]] = True\n    return passed, np.stack([cs_[ok], ss[ok], ee[ok]], axis=1)\n\n\ndef shuffle_index(fb, rng):\n    \"\"\"Within each trial, split the frames into 50-frame pieces (and the remainder) and shuffle\n    the pieces (Methods; code, pc_classifier.perform_bootstrapping). Returns, for each frame, the\n    frame whose dF/F it receives.\"\"\"\n    idx = []\n    for t in range(fb[\"trial\"].max() + 1):\n        fr = np.where(fb[\"trial\"] == t)[0]\n        n = len(fr) - len(fr) % SPLIT\n        pieces = [fr[i:i + SPLIT] for i in range(0, n, SPLIT)]\n        if len(fr) % SPLIT:\n            pieces.append(fr[n:])\n        order = rng.permutation(len(pieces))\n        idx.append(np.concatenate([pieces[i] for i in order]))\n    return np.concatenate(idx)\n\n\ndef classify_place_cells(F, fb, rate, rng, variants=(PC_MAIN, PC_CODE), n_shuffle=N_SHUFFLE):\n    \"\"\"Place cells per the Methods (and the code's parameters as a variant). In the shuffles the\n    dF/F trace is shuffled and the transient trace is kept, as in the code\n    (pc_classifier.perform_bootstrapping passes the unshuffled pc_trans_only to run_classifier);\n    the Methods do not say which. A cell needs p_pf <= 0.05; shuffling of a cell stops once more\n    than 50 shuffles passed, since its p_pf can no longer be <= 0.05 (no change of result).\"\"\"\n    sigma = noise_sigma(F)\n    fidx, fbin, fw = map_weights(fb)\n    occ = np.bincount(fbin, minlength=N_BINS).astype(float)\n    order = np.argsort(fbin, kind=\"stable\")\n    bounds = np.searchsorted(fbin[order], np.arange(N_BINS))\n    maps = np.add.reduceat((fw[order, None] * F[fidx[order]]), bounds, axis=0).T  # (cells, bins)\n    res = {}\n    for v in variants:\n        T = transient_mask(F, sigma, v[\"trans_sigma\"], rate)\n        Tv = T.astype(np.float32) if v[\"trans_count\"] else np.where(T, F, 0).astype(np.float32)\n        tcount = np.zeros((N_BINS, F.shape[1]))\n        np.add.at(tcount, fbin, Tv[fidx])\n        tcount = tcount.T\n        S = smooth_maps(maps, v[\"smooth\"])\n        passed, fields = detect_fields(S, tcount, occ, v[\"infield\"])\n        res[v[\"name\"]] = dict(passed=passed, fields=fields, tcount=tcount, n_trans_cells=int(T.any(axis=0).sum()))\n    cand = np.where(np.any([res[v[\"name\"]][\"passed\"] for v in variants], axis=0))[0]\n    counts = {v[\"name\"]: np.zeros(len(cand)) for v in variants}\n    active = np.ones(len(cand), bool)\n    Fc = F[:, cand]\n    w_sorted = fw[order]\n    for i in range(n_shuffle):\n        if not active.any():\n            break\n        a = np.where(active)[0]\n        sidx = shuffle_index(fb, rng)\n        src = sidx[fidx[order]]\n        smap = np.add.reduceat(w_sorted[:, None] * Fc[src][:, a], bounds, axis=0).T\n        still = np.zeros(len(a), bool)\n        for v in variants:\n            S = smooth_maps(smap, v[\"smooth\"])\n            p, _ = detect_fields(S, res[v[\"name\"]][\"tcount\"][cand[a]], occ, v[\"infield\"])\n            counts[v[\"name\"]][a] += p\n            still |= counts[v[\"name\"]][a] <= P_PF * n_shuffle\n        active[a] = still\n    out = dict(maps=maps, sigma=sigma, n_candidates=len(cand))\n    for v in variants:\n        p = np.ones(F.shape[1])\n        p[cand] = counts[v[\"name\"]] / n_shuffle\n        is_pc = res[v[\"name\"]][\"passed\"] & (p <= P_PF)\n        flds = res[v[\"name\"]][\"fields\"]\n        out[v[\"name\"]] = dict(is_pc=is_pc, p=p, fields=flds[is_pc[flds[:, 0]]] if len(flds) else flds,\n                              n_trans_cells=res[v[\"name\"]][\"n_trans_cells\"])\n    return out\n\n\ndef within_session_stability(tmaps):\n    \"\"\"Pearson r of the Gaussian-smoothed (sigma 1 bin) maps between first and second half of the\n    trials and between odd and even trials, Fisher z, averaged (Methods; code,\n    hheise_placecell.compute_within_session_stability).\"\"\"\n    sm = gaussian_filter1d(np.nan_to_num(tmaps, nan=0.0), 1.0, axis=1)\n    n = sm.shape[2]\n    h = int(np.round(n / 2))\n\n    def rows_r(a, b):\n        a = a - a.mean(axis=1, keepdims=True)\n        b = b - b.mean(axis=1, keepdims=True)\n        with np.errstate(divide=\"ignore\", invalid=\"ignore\"):\n            return (a * b).sum(1) / np.sqrt((a * a).sum(1) * (b * b).sum(1))\n\n    r1 = rows_r(sm[:, :, :h].mean(2), sm[:, :, h:].mean(2))\n    r2 = rows_r(sm[:, :, ::2].mean(2), sm[:, :, 1::2].mean(2))\n    z = np.arctanh(np.clip(np.stack([r1, r2]), -0.999999, 0.999999))\n    return z.mean(axis=0)\n\n\n# ----------------------------------------------------------------------------------------------\n# Bayesian decoder (Methods, Bayesian decoder; code, bayesian_decoder/hheise_decoder.py)\n# ----------------------------------------------------------------------------------------------\n\ndef rz_bins_widened():\n    \"\"\"Reward-zone bins, widened by one bin on each side (code, hheise_decoder.quantify_error).\"\"\"\n    b = rz_borders_cm() / BIN_CM\n    lo = np.floor(b[:, 0]).astype(int) - 1\n    hi = np.ceil(b[:, 1]).astype(int) + 1\n    m = np.zeros(N_BINS, bool)\n    for a, c in zip(lo, hi):\n        m[max(a, 0):min(c, N_BINS)] = True\n    return m\n\n\ndef _decode(act, mean, sd, occ, win):\n    \"\"\"Code, hheise_decoder.estimate_position: window mean of activity over +-win frames, Gaussian\n    log-likelihood per neuron and bin, normalised to each neuron's maximum, summed over neurons,\n    plus log occupancy; argmax. Frames closer than win to the trial edges are not predicted.\"\"\"\n    n = act.shape[1]\n    pred = np.full(n, -1)\n    if n <= 2 * win:\n        return pred\n    cs = np.concatenate([np.zeros((act.shape[0], 1)), np.cumsum(act, axis=1)], axis=1)\n    t = np.arange(win, n - win)\n    wm = (cs[:, t + win + 1] - cs[:, t - win]) / (2 * win + 1)          # (neurons, frames)\n    off = -0.5 * np.log(2 * np.pi * sd ** 2)                              # (neurons, bins)\n    lp = off[None] - (wm.T[:, :, None] - mean[None]) ** 2 / (2 * sd[None] ** 2)  # (frames, neurons, bins)\n    lp = lp - lp.max(axis=2, keepdims=True)\n    with np.errstate(divide=\"ignore\"):\n        tot = lp.sum(axis=1) + np.log(occ)[None]\n    pred[t] = tot.argmax(axis=1)\n    return pred\n\n\ndef within_session_decoder(F, fb, tmaps, stab, rate, rng, n_chance=10, n_cells=100):\n    \"\"\"Leave-one-trial-out decoding with the top 100 neurons by within-session stability, dF/F,\n    running frames only (code, decoder_params.txt). Accuracy: fraction of predicted frames whose bin\n    is right. Sensitivity: of the frames in a reward zone, the fraction predicted in a reward zone,\n    both with zones widened by one bin (code, quantify_error). Chance: the same decoding with the\n    80 bins of the training maps permuted, n_chance times per session (the Methods shuffle the\n    training position bins 500 times and average over sessions of all animals; fewer shuffles per\n    session is a standard choice for a mean over ~300 sessions).\"\"\"\n    order = np.argsort(-np.nan_to_num(stab, nan=-np.inf))\n    cells = order[: min(n_cells, len(order))]\n    win = int(np.round(rate * 0.5))\n    rzm = rz_bins_widened()\n    n_tr = tmaps.shape[2]\n    run = fb[\"running\"]\n    tr_run = fb[\"trial\"][run]\n    act_run = F[run][:, cells].T.astype(np.float64)\n    bins_run = fb[\"bins\"][run]\n    cnt = np.zeros((n_tr, N_BINS))\n    np.add.at(cnt, (tr_run, bins_run), 1)\n    sm = gaussian_filter1d(np.nan_to_num(tmaps[cells], nan=0.0), 1.0, axis=1)\n    acc, sens, cacc, csens = [], [], [], []\n    for test in range(n_tr):\n        train = np.arange(n_tr) != test\n        mean = sm[:, :, train].mean(axis=2)\n        sd = sm[:, :, train].std(axis=2)\n        msd = sd.mean(axis=1, keepdims=True)\n        sd = np.where(sd < msd, msd, sd)\n        sd = np.where(sd <= 0, 1e-6, sd)\n        occ = cnt[train].sum(0) / cnt[train].sum()\n        occ = np.where(occ <= 0, 1e-12, occ)\n        sel = tr_run == test\n        y = bins_run[sel]\n        a = act_run[:, sel]\n\n        def score(pred):\n            ok = pred >= 0\n            if ok.sum() == 0:\n                return np.nan, np.nan\n            p, yt = pred[ok], y[ok]\n            inz = rzm[yt]\n            return np.mean(p == yt), (np.mean(rzm[p[inz]]) if inz.any() else np.nan)\n\n        s = score(_decode(a, mean, sd, occ, win))\n        acc.append(s[0]); sens.append(s[1])\n        for _ in range(n_chance):\n            perm = rng.permutation(N_BINS)\n            s = score(_decode(a, mean[:, perm], sd[:, perm], occ, win))\n            cacc.append(s[0]); csens.append(s[1])\n    return dict(dec_acc=np.nanmean(acc), dec_sens=np.nanmean(sens),\n                dec_chance_acc=np.nanmean(cacc), dec_chance_sens=np.nanmean(csens),\n                dec_n_cells=len(cells))\n\n\n# ----------------------------------------------------------------------------------------------\n# Pairwise activity (Methods, Analysis of pairwise firing activity between neurons)\n# ----------------------------------------------------------------------------------------------\n\nR_EDGES = np.linspace(-1, 1, 801)\n\n\ndef rz_category(centre_cm, close_cm):\n    \"\"\"'in' a reward zone (Methods borders), 'close' within close_cm of a zone border, else 'far'.\n    Neither the paper nor the code defines 'close' (claims, fig5g-sham-reward-zones, readings a, b).\"\"\"\n    b = rz_borders_cm()\n    if in_rz(np.array([centre_cm]))[0]:\n        return \"in\"\n    dist = np.min(np.minimum(np.abs(centre_cm - b[:, 0]), np.abs(centre_cm - b[:, 1])))\n    return \"close\" if dist <= close_cm else \"far\"\n\n\ndef rz_category_half(centre_cm):\n    \"\"\"Reading (c): the non-zone bins split into nearer and farther halves by distance to the\n    nearest zone border. The split distance is the median distance of the non-zone bin centres.\"\"\"\n    b = rz_borders_cm()\n    centres = (np.arange(N_BINS) + 0.5) * BIN_CM\n    out = ~in_rz(centres)\n    d_all = np.min(np.minimum(np.abs(centres[out, None] - b[None, :, 0]), np.abs(centres[out, None] - b[None, :, 1])), axis=1)\n    split = np.median(d_all)\n    if in_rz(np.array([centre_cm]))[0]:\n        return \"in\"\n    d = np.min(np.minimum(np.abs(centre_cm - b[:, 0]), np.abs(centre_cm - b[:, 1])))\n    return \"close\" if d <= split else \"far\"\n\n\ndef field_centres(fields, maps_s):\n    \"\"\"Centre of mass (cm) of each field (cell, start, end) on the smoothed map (claims,\n    fig5g, reading 'field centre of mass').\"\"\"\n    out = []\n    for c, s, e in fields:\n        w = np.clip(maps_s[c, s:e], 0, None)\n        x = (np.arange(s, e) + 0.5) * BIN_CM\n        out.append((c, float(np.sum(w * x) / np.sum(w)) if w.sum() > 0 else float(x.mean())))\n    return out\n\n\ndef pairwise_summary(F, maps_s, is_pc, fields, centroids_um):\n    \"\"\"Per session: dF/F correlation of all pairs of imaged cells, its 95th percentile, the\n    fraction of place cell (PC-PC) and noncoding (NC-NC) pairs above it, histograms of r per pair\n    class, the 95th percentile of the spatial map correlations, the place fields of highly\n    correlated place cells by reward-zone category, and the distance against r sums.\"\"\"\n    n = F.shape[1]\n    R = np.corrcoef(F.T.astype(np.float64))\n    iu = np.triu_indices(n, 1)\n    r = R[iu]\n    del R\n    q95 = np.quantile(r, 0.95)\n    above = r > q95\n    pci, pcj = is_pc[iu[0]], is_pc[iu[1]]\n    cls = pci.astype(int) + pcj.astype(int)          # 0 NC-NC, 1 PC-NC, 2 PC-PC\n    out = dict(mean_r=float(np.mean(r)), q95=float(q95), n_pairs=len(r))\n    for k, name in [(2, \"pcpc\"), (0, \"ncnc\"), (1, \"pcnc\")]:\n        m = cls == k\n        out[f\"n_{name}\"] = int(m.sum())\n        out[f\"frac_{name}_above\"] = float(above[m].mean()) if m.any() else np.nan\n        out[f\"share_{name}_of_above\"] = float((m & above).sum() / above.sum())\n        out[f\"hist_{name}\"] = np.histogram(r[m], R_EDGES)[0]\n    out[\"hist_all\"] = np.histogram(r, R_EDGES)[0]\n    # place fields of the place cells in PC-PC pairs above the percentile\n    sel = (cls == 2) & above\n    cells = np.unique(np.concatenate([iu[0][sel], iu[1][sel]]))\n    fl = fields[np.isin(fields[:, 0], cells)] if len(fields) else fields\n    cents = field_centres(fl, maps_s)\n    for lab, fn in [(\"c20\", lambda x: rz_category(x, 20)), (\"c40\", lambda x: rz_category(x, 40)),\n                    (\"half\", rz_category_half)]:\n        cat = [fn(x) for _, x in cents]\n        for k in [\"in\", \"close\", \"far\"]:\n            out[f\"fld_{lab}_{k}\"] = cat.count(k)\n    out[\"n_fields_sync\"] = len(cents)\n    # same with pairs of high spatial correlation (variant, claims fig5g)\n    Rs = np.corrcoef(maps_s)\n    rs = Rs[iu]\n    del Rs\n    out[\"q95_spatial\"] = float(np.nanquantile(rs, 0.95))\n    sel2 = (cls == 2) & (rs > np.nanquantile(rs, 0.95))\n    cells2 = np.unique(np.concatenate([iu[0][sel2], iu[1][sel2]]))\n    fl2 = fields[np.isin(fields[:, 0], cells2)] if len(fields) else fields\n    cat2 = [rz_category(x, 20) for _, x in field_centres(fl2, maps_s)]\n    for k in [\"in\", \"close\", \"far\"]:\n        out[f\"fldsp_c20_{k}\"] = cat2.count(k)\n    # distance against dF/F correlation (claims figs5a, reading b)\n    if centroids_um is not None:\n        d = np.sqrt(((centroids_um[iu[0]] - centroids_um[iu[1]]) ** 2).sum(1))\n        out.update(dist_n=len(d), dist_sx=d.sum(), dist_sy=r.sum(), dist_sxx=(d * d).sum(),\n                   dist_syy=(r * r).sum(), dist_sxy=(d * r).sum(), dist_r=float(np.corrcoef(d, r)[0, 1]))\n    return out\n\n\ndef roi_centroids(f, spacing, batch=100):\n    \"\"\"Weighted centre of each ROI mask in micrometres (image_mask x grid_spacing).\"\"\"\n    im = f[\"processing/ophys/ImageSegmentation/PlaneSegmentation/image_mask\"]\n    n, h, w = im.shape\n    yy, xx = np.mgrid[0:h, 0:w]\n    out = np.zeros((n, 2))\n    for i in range(0, n, batch):\n        m = im[i:i + batch].astype(np.float32)\n        s = m.sum(axis=(1, 2))\n        out[i:i + batch, 0] = (m * yy).sum(axis=(1, 2)) / s * spacing[1]\n        out[i:i + batch, 1] = (m * xx).sum(axis=(1, 2)) / s * spacing[0]\n    return out\n\n\n# ----------------------------------------------------------------------------------------------\n# One session\n# ----------------------------------------------------------------------------------------------\n\ndef process_session(asset_id, seed, with_centroids=True, n_shuffle=N_SHUFFLE):\n    \"\"\"All per-session measures used by the notebook. `seed` comes from the claim\n    (fig1g-performance-neural-correlations for the place cell shuffles; the decoder chance uses\n    seed + 1), combined with the asset so that each session has its own stream.\"\"\"\n    rng = np.random.default_rng([seed, int(asset_id.replace(\"-\", \"\")[:12], 16)])\n    rng_dec = np.random.default_rng([seed + 1, int(asset_id.replace(\"-\", \"\")[:12], 16)])\n    f = open_nwb(asset_id)\n    meta = parse_description(f[\"session_description\"][()].decode()\n                             if isinstance(f[\"session_description\"][()], bytes) else f[\"session_description\"][()])\n    beh = load_behavior(f)\n    out = dict(asset_id=asset_id, **meta, rate=beh[\"rate\"])\n    out.update(behavior_summary(beh))\n    fb = frame_behavior(beh)\n    frame_on_grid = np.isin(np.round(beh[\"frame_t\"] * 1000).astype(np.int64),\n                            np.round(beh[\"pos_t\"] * 1000).astype(np.int64)).mean()\n    out.update(frame_on_grid=float(frame_on_grid), n_frames=len(beh[\"frame_t\"]),\n               frame_dt_median=float(np.median(np.diff(beh[\"frame_t\"]))),\n               frames_per_s=len(beh[\"frame_t\"]) / (beh[\"frame_t\"][-1] - beh[\"frame_t\"][0]),\n               frac_running=float(fb[\"running\"].mean()),\n               frames_outside_trials=int((fb[\"trial\"] < 0).sum()))\n    F = f[\"processing/ophys/DfOverF/RoiResponseSeries/data\"][:].astype(np.float32)\n    out.update(n_cells=F.shape[1], dff_min=float(F.min()), dff_max=float(F.max()),\n               dff_median=float(np.median(F)), dff_nan=int(np.isnan(F).sum()))\n    # speed check of the running epochs: fraction of frames inside 'running' epochs with speed > 5 cm/s\n    run_ep = np.zeros(len(beh[\"frame_t\"]), bool)\n    for a, b in zip(beh[\"run_on\"], beh[\"run_off\"]):\n        run_ep[(beh[\"frame_t\"] >= a) & (beh[\"frame_t\"] < b)] = True\n    out[\"run_epoch_agree\"] = float(np.mean(run_ep == (fb[\"speed\"] > RUN_THRESH_CM_S)))\n    tm = trial_maps(F, fb)\n    stab = within_session_stability(tm)\n    pc = classify_place_cells(F, fb, beh[\"rate\"], rng, n_shuffle=n_shuffle)\n    maps_s = gaussian_filter1d(pc[\"maps\"], 1.0, axis=1)\n    is_pc = pc[\"methods\"][\"is_pc\"]\n    out.update(\n        n_pc=int(is_pc.sum()), pc_ratio=100 * is_pc.mean(),\n        n_pc_code=int(pc[\"code\"][\"is_pc\"].sum()), pc_ratio_code=100 * pc[\"code\"][\"is_pc\"].mean(),\n        n_candidates=pc[\"n_candidates\"], n_trans_cells=pc[\"methods\"][\"n_trans_cells\"],\n        stab_all=float(np.nanmean(stab)), stab_pc=float(np.nanmean(stab[is_pc])) if is_pc.any() else np.nan,\n        stab_pc_code=float(np.nanmean(stab[pc[\"code\"][\"is_pc\"]])) if pc[\"code\"][\"is_pc\"].any() else np.nan,\n        sigma_median=float(np.median(pc[\"sigma\"])),\n    )\n    out.update(within_session_decoder(F, fb, tm, stab, beh[\"rate\"], rng_dec))\n    cen = roi_centroids(f, beh[\"grid_spacing\"]) if with_centroids else None\n    out.update(pairwise_summary(F, maps_s, is_pc, pc[\"methods\"][\"fields\"], cen))\n    # the same pairwise measures with the code's place cells (variant)\n    pv = pairwise_summary(F, smooth_maps(pc[\"maps\"], \"boxcar\"), pc[\"code\"][\"is_pc\"], pc[\"code\"][\"fields\"], None)\n    out.update({f\"code_{k}\": v for k, v in pv.items() if k.startswith((\"frac_\", \"share_\", \"fld_\"))})\n    f.close()\n    return out\n\n\ndef process_all(asset_ids, seed, workers=4, **kw):\n    \"\"\"Runs process_session over sessions in parallel processes, keeping the input order.\"\"\"\n    with ProcessPoolExecutor(workers) as ex:\n        futs = [ex.submit(process_session, a, seed, **kw) for a in asset_ids]\n        return [fu.result() for fu in futs]\n\n\n# ----------------------------------------------------------------------------------------------\n# Phases, groups and statistics\n# ----------------------------------------------------------------------------------------------\n\ndef phase_methods(day):\n    \"\"\"Methods, Experimental stages & groups: healthy before injection (day <= 0), early <= 7 days,\n    late > 7 to 28 days.\"\"\"\n    return \"healthy\" if day <= 0 else (\"early\" if day <= 7 else \"late\")\n\n\ndef phase_code_fig5(day):\n    \"\"\"Kiessler_Gjorgjieva utilities (claims header): early days 1 to 6, late from day 7.\"\"\"\n    return \"healthy\" if day <= 0 else (\"early\" if day <= 6 else \"late\")\n\n\ndef align_day(days):\n    \"\"\"Code, place_cell_transitions.quantify_place_cell_transitions(align_days=True): post-injection\n    days to the 3-day grid; the last five sessions up to day 0 renumbered -4 .. 0.\"\"\"\n    d = np.array(days, dtype=int).copy()\n    if 3 not in d:\n        d[(d == 2) | (d == 4)] = 3\n    for lo, hi, v in [(5, 7, 6), (8, 10, 9), (11, 13, 12), (14, 16, 15), (17, 19, 18), (20, 22, 21), (23, 25, 24)]:\n        d[(d >= lo) & (d <= hi)] = v\n    if 28 not in d:\n        d[(d >= 26) & (d <= 28)] = 27\n    pre = np.where(np.array(days) <= 0)[0]\n    last5 = pre[-5:]\n    d[last5] = np.arange(-len(last5) + 1, 1)\n    d[pre[:-5]] = -99\n    return d\n\n\ndef rm_anova(df, dv, between=\"group\", within=\"phase\", subject=\"mouse\"):\n    \"\"\"Two-way mixed (repeated-measures) ANOVA with Greenhouse-Geisser correction (pingouin).\n    Mice missing a phase are dropped (Prism would fit a mixed-effects model; assumption).\"\"\"\n    import pingouin as pg\n    d = df.dropna(subset=[dv])\n    full = d.groupby(subject)[within].nunique()\n    d = d[d[subject].isin(full[full == d[within].nunique()].index)]\n    return pg.mixed_anova(data=d, dv=dv, within=within, between=between, subject=subject, correction=True)\n\n\ndef posthoc(df, dv, between=\"group\", within=\"phase\", subject=\"mouse\"):\n    \"\"\"Pairwise comparisons for a two-way RM design. Which comparisons form the Tukey family is not\n    stated (claims header): reading (a) Tukey-Kramer over all group x phase cell means; reading (b)\n    Tukey-Kramer between groups within each phase, and for phases within a group paired t-tests\n    with Bonferroni over the three phase pairs; and Bonferroni-corrected t-tests between groups\n    over all between-group comparisons of all phases. The Tukey tests treat cells as independent\n    (assumption; Prism uses the RM ANOVA's error terms).\"\"\"\n    from statsmodels.stats.multicomp import pairwise_tukeyhsd\n    d = df.dropna(subset=[dv]).copy()\n    rows = []\n    d[\"cell\"] = d[between].astype(str) + \"|\" + d[within].astype(str)\n    if d[\"cell\"].nunique() > 1:\n        tk = pairwise_tukeyhsd(d[dv], d[\"cell\"])\n        tab = pd.DataFrame(tk._results_table.data[1:], columns=tk._results_table.data[0])\n        for _, r in tab.iterrows():\n            rows.append(dict(a=r[\"group1\"], b=r[\"group2\"], test=\"tukey_all_cells\", p=float(r[\"p-adj\"])))\n    groups = [g for g in GROUP_ORDER if g in set(d[between])]\n    phases = [p for p in PHASE_ORDER if p in set(d[within])]\n    n_between = 0\n    tt = []\n    for ph in phases:\n        dp = d[d[within] == ph]\n        if dp[between].nunique() > 1:\n            tk = pairwise_tukeyhsd(dp[dv], dp[between])\n            tab = pd.DataFrame(tk._results_table.data[1:], columns=tk._results_table.data[0])\n            for _, r in tab.iterrows():\n                rows.append(dict(a=f\"{r['group1']}|{ph}\", b=f\"{r['group2']}|{ph}\", test=\"tukey_within_phase\",\n                                 p=float(r[\"p-adj\"])))\n        for i, g1 in enumerate(groups):\n            for g2 in groups[i + 1:]:\n                x, y = dp[dp[between] == g1][dv], dp[dp[between] == g2][dv]\n                if len(x) > 1 and len(y) > 1:\n                    tt.append((f\"{g1}|{ph}\", f\"{g2}|{ph}\", stats.ttest_ind(x, y).pvalue))\n                    n_between += 1\n    for a, b, p in tt:\n        rows.append(dict(a=a, b=b, test=\"bonferroni_between\", p=min(1.0, p * n_between)))\n    for g in groups:\n        dg = d[d[between] == g].pivot_table(index=subject, columns=within, values=dv)\n        pairs = [(p1, p2) for i, p1 in enumerate(phases) for p2 in phases[i + 1:]]\n        for p1, p2 in pairs:\n            if p1 in dg and p2 in dg:\n                m = dg[[p1, p2]].dropna()\n                if len(m) > 1:\n                    p = stats.ttest_rel(m[p1], m[p2]).pvalue\n                    rows.append(dict(a=f\"{g}|{p1}\", b=f\"{g}|{p2}\", test=\"paired_bonferroni_within_group\",\n                                     p=min(1.0, p * len(pairs))))\n    return pd.DataFrame(rows)\n\n\ndef get_p(ph, a, b, test):\n    \"\"\"p of the comparison a against b (either order) under a test of posthoc().\"\"\"\n    m = ph[(ph.test == test) & (((ph.a == a) & (ph.b == b)) | ((ph.a == b) & (ph.b == a)))]\n    return float(m.p.iloc[0]) if len(m) else np.nan\n"
}
```

```
File created successfully at: entries/heiser-2025/heiser2025.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > t1.py <<'EOF'
import sys, time, resource, json
sys.path.insert(0, 'entries/heiser-2025')
import os; os.environ['OMP_NUM_THREADS']='1'
import heiser2025 as h
import numpy as np
m=json.load(open('meta.json'))
for key in sys.argv[1:]:
    d=[x for x in m if key in x['path']][0]
    t=time.time()
    o=h.process_session(d['asset_id'], 123)
    print(key, 'time', round(time.time()-t,1), 'maxrss MB', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e3)
    print({k:(round(v,4) if isinstance(v,float) else v) for k,v in o.items() if not isinstance(v,np.ndarray)})
EOF
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python t1.py M063-2021-02-25 2>&1 | tail -5
```

```
M063-2021-02-25 time 10.2 maxrss MB 479.328
{'asset_id': '29b5ddfc-3ad5-48b7-812a-850bf9854c72', 'phase_label': 'healthy', 'day': -5, 'desc_mouse': 63, 'rate': 29.9836, 'n_trials': 20, 'n_licks': 1849, 'licks_per_trial': 92.45, 'pct_licks_in_rz': np.float64(89.0752), 'mean_speed': 8.7502, 'si_perf': 0.9151, 'si_perf_unique': 1, 'si_mine': 0.7409, 'pos_min': 0.0, 'pos_max': 400.0, 'speed_min': -14.357, 'speed_max': 117.7277, 'frame_on_grid': 1.0, 'n_frames': 27008, 'frame_dt_median': 0.032, 'frames_per_s': np.float64(29.3547), 'frac_running': 0.56, 'frames_outside_trials': 0, 'n_cells': 89, 'dff_min': -0.3791, 'dff_max': 3.2107, 'dff_median': 0.0039, 'dff_nan': 0, 'run_epoch_agree': 0.9896, 'n_pc': 10, 'pc_ratio': np.float64(11.236), 'n_pc_code': 1, 'pc_ratio_code': np.float64(1.1236), 'n_candidates': 12, 'n_trans_cells': 78, 'stab_all': 1.1724, 'stab_pc': 1.8821, 'stab_pc_code': 3.24, 'sigma_median': 0.0323, 'dec_acc': np.float64(0.2877), 'dec_sens': np.float64(0.8843), 'dec_chance_acc': np.float64(0.0116), 'dec_chance_sens': np.float64(0.52), 'dec_n_cells': 89, 'mean_r': 0.0046, 'q95': 0.1318, 'n_pairs': 3916, 'n_pcpc': 45, 'frac_pcpc_above': 0.1333, 'share_pcpc_of_above': 0.0306, 'n_ncnc': 3081, 'frac_ncnc_above': 0.0441, 'share_ncnc_of_above': 0.6939, 'n_pcnc': 790, 'frac_pcnc_above': 0.0684, 'share_pcnc_of_above': 0.2755, 'fld_c20_in': 3, 'fld_c20_close': 5, 'fld_c20_far': 5, 'fld_c40_in': 3, 'fld_c40_close': 10, 'fld_c40_far': 0, 'fld_half_in': 3, 'fld_half_close': 5, 'fld_half_far': 5, 'n_fields_sync': 13, 'q95_spatial': 0.581, 'fldsp_c20_in': 1, 'fldsp_c20_close': 5, 'fldsp_c20_far': 3, 'dist_n': 3916, 'dist_sx': np.float64(0.608), 'dist_sy': np.float64(17.9366), 'dist_sxx': np.float64(0.0001), 'dist_syy': np.float64(23.1135), 'dist_sxy': np.float64(0.0019), 'dist_r': -0.0356, 'code_frac_pcpc_above': nan, 'code_share_pcpc_of_above': 0.0, 'code_frac_ncnc_above': 0.0489, 'code_share_ncnc_of_above': 0.9541, 'code_frac_pcnc_above': 0.1023, 'code_share_pcnc_of_abo
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && sed -i 's/out\[i:i + batch, 0\] = (m \* yy).sum(axis=(1, 2)) \/ s \* spacing\[1\]/out[i:i + batch, 0] = (m * yy).sum(axis=(1, 2)) \/ s * spacing[1] * 1e6/; s/out\[i:i + batch, 1\] = (m \* xx).sum(axis=(1, 2)) \/ s \* spacing\[0\]/out[i:i + batch, 1] = (m * xx).sum(axis=(1, 2)) \/ s * spacing[0] * 1e6/' entries/heiser-2025/heiser2025.py && grep -n "1e6" entries/heiser-2025/heiser2025.py; OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python t1.py M093-2021-08-17 2>&1 | tail -3 | cut -c1-900
```

```
609:        out[i:i + batch, 0] = (m * yy).sum(axis=(1, 2)) / s * spacing[1] * 1e6
610:        out[i:i + batch, 1] = (m * xx).sum(axis=(1, 2)) / s * spacing[0] * 1e6
M093-2021-08-17 time 43.9 maxrss MB 2804.52
{'asset_id': '26663c81-2278-4963-834a-a2814414b5dc', 'phase_label': 'late post-stroke', 'day': 27, 'desc_mouse': 93, 'rate': 29.9619, 'n_trials': 10, 'n_licks': 750, 'licks_per_trial': 75.0, 'pct_licks_in_rz': np.float64(54.1333), 'mean_speed': 2.1804, 'si_perf': 0.5285, 'si_perf_unique': 1, 'si_mine': 0.5405, 'pos_min': 0.0, 'pos_max': 400.0, 'speed_min': -17.2284, 'speed_max': 134.9561, 'frame_on_grid': 1.0, 'n_frames': 53673, 'frame_dt_median': 0.032, 'frames_per_s': np.float64(29.7885), 'frac_running': 0.1632, 'frames_outside_trials': 0, 'n_cells': 1515, 'dff_min': -2.4171, 'dff_max': 14.1615, 'dff_median': 0.01, 'dff_nan': 0, 'run_epoch_agree': 0.9873, 'n_pc': 69, 'pc_ratio': np.float64(4.5545), 'n_pc_code': 75, 'pc_ratio_code': np.float64(4.9505), 'n_candidates': 205, 'n_trans_cells': 1515, 'stab_all': 0.2555, 'stab_pc': 0.6, 'stab_pc_code': 0.5041, 'sigma_median': 0.0834, 'dec_acc
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && date -u && OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -c "
import cProfile, pstats, sys, json
sys.path.insert(0, 'entries/heiser-2025')
import heiser2025 as h
m=json.load(open('meta.json')); d=[x for x in m if 'M093-2021-08-17' in x['path']][0]
cProfile.run('h.process_session(d[\"asset_id\"], 123)', 'prof')
p=pstats.Stats('prof'); p.sort_stats('cumulative').print_stats(25)
" 2>&1 | grep -E "heiser2025|corrcoef|reduceat|read|cumtime" | head -30
```

```
Sat Dec 12 05:42:08 UTC 2026
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.071    0.071   45.833   45.833 entries/heiser-2025/heiser2025.py:618(process_session)
      173    0.111    0.001   18.366    0.106 /tmp/claude-1001/dev/lib/python3.13/site-packages/remfile/RemFile.py:190(readinto)
      173    0.063    0.000   18.255    0.106 /tmp/claude-1001/dev/lib/python3.13/site-packages/remfile/RemFile.py:123(read)
   113077    0.287    0.000   14.609    0.000 /tmp/claude-1001/dev/lib/python3.13/site-packages/urllib3/response.py:1083(read)
   147751    0.134    0.000   14.560    0.000 /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/socket.py:710(readinto)
        1    0.845    0.845   14.486   14.486 entries/heiser-2025/heiser2025.py:600(roi_centroids)
   147751    0.087    0.000   14.100    0.000 /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/ssl.py:1140(read)
   147751   14.002    0.000   14.002    0.000 {method 'read' of '_ssl._SSLSocket' objects}
   113078    0.285    0.000   13.922    0.000 /tmp/claude-1001/dev/lib/python3.13/site-packages/urllib3/response.py:1031(_raw_read)
        1    8.232    8.232   13.737   13.737 entries/heiser-2025/heiser2025.py:346(classify_place_cells)
   113078    0.058    0.000   13.199    0.000 /tmp/claude-1001/dev/lib/python3.13/site-packages/urllib3/response.py:978(_fp_read)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/heiser-2025 && python - <<'EOF'
p='heiser2025.py'; s=open(p).read()
s=s.replace('''def lick_si(beh, n_bins=120):
    """SI of the lick histogram (Methods, Training protocol, equation 1): licks binned in 120
    spatial bins, lick probability per bin = fraction of trials with at least one lick there,
    p_i = occupancy fraction of bin i (all behaviour samples within trials; standard choice)."""''','''def lick_si(beh, n_bins=120, occupancy="all"):
    """SI of the lick histogram (Methods, Training protocol, equation 1): licks binned in 120
    spatial bins, lick probability per bin = fraction of trials with at least one lick there,
    p_i = occupancy fraction of bin i. Occupancy over all behaviour samples within trials
    ("all"), over samples with speed > 5 cm/s ("running"), or uniform ("uniform"); the Methods
    do not say, and the value is only compared with the file's si_perf."""''')
s=s.replace('''        m = (beh["pos_t"] >= a) & (beh["pos_t"] <= b)
        occ += np.histogram(beh["pos_cm"][m], edges)[0]''','''        m = (beh["pos_t"] >= a) & (beh["pos_t"] <= b)
        if occupancy == "running":
            m &= beh["speed_cm_s"] > RUN_THRESH_CM_S
        occ += np.histogram(beh["pos_cm"][m], edges)[0]
    if occupancy == "uniform":
        occ = np.ones(n_bins)''')
s=s.replace('''        si_mine=lick_si(beh),''','''        si_mine=lick_si(beh), si_mine_run=lick_si(beh, occupancy="running"),
        si_mine_uniform=lick_si(beh, occupancy="uniform"),''')
s=s.replace('''def process_session(asset_id, seed, with_centroids=True, n_shuffle=N_SHUFFLE):
    """All per-session measures used by the notebook. `seed` comes from the claim
    (fig1g-performance-neural-correlations for the place cell shuffles; the decoder chance uses
    seed + 1), combined with the asset so that each session has its own stream."""
    rng = np.random.default_rng([seed, int(asset_id.replace("-", "")[:12], 16)])
    rng_dec = np.random.default_rng([seed + 1, int(asset_id.replace("-", "")[:12], 16)])''','''def session_rng(seed, asset_id):
    """Generator of a claim's seed, combined with the asset so that each session has its own
    stream (the claim's seed stays the first entropy word)."""
    return np.random.default_rng([seed, int(asset_id.replace("-", "")[:12], 16)])


def process_session(asset_id, seed_pc, seed_dec, with_centroids=True, n_shuffle=N_SHUFFLE):
    """All per-session measures used by the notebook. seed_pc is the seed of the first claim that
    uses place cells (fig1g-performance-neural-correlations) and drives the place-field shuffles;
    seed_dec is that of fig3d-decoder-healthy-above-chance and drives the decoder's chance shuffles."""
    rng = session_rng(seed_pc, asset_id)
    rng_dec = session_rng(seed_dec, asset_id)''')
s=s.replace('''def process_all(asset_ids, seed, workers=4, **kw):
    """Runs process_session over sessions in parallel processes, keeping the input order."""
    with ProcessPoolExecutor(workers) as ex:
        futs = [ex.submit(process_session, a, seed, **kw) for a in asset_ids]''','''def process_all(asset_ids, seed_pc, seed_dec, workers=4, **kw):
    """Runs process_session over sessions in parallel processes, keeping the input order."""
    with ProcessPoolExecutor(workers) as ex:
        futs = [ex.submit(process_session, a, seed_pc, seed_dec, **kw) for a in asset_ids]''')
s=s.replace("R = np.corrcoef(F.T.astype(np.float64))","R = np.corrcoef(F.T)")
open(p,'w').write(s)
EOF
grep -n "def process_all\|def process_session\|si_mine_run\|corrcoef(F.T)" heiser2025.py
```

```
213:        si_mine=lick_si(beh), si_mine_run=lick_si(beh, occupancy="running"),
561:    R = np.corrcoef(F.T)
631:def process_session(asset_id, seed_pc, seed_dec, with_centroids=True, n_shuffle=N_SHUFFLE):
682:def process_all(asset_ids, seed_pc, seed_dec, workers=4, **kw):
```

**Agent calls Bash**

```bash
sed -i 's/R = np.corrcoef(F.T)$/R = np.corrcoef(F.T, dtype=np.float32)/' heiser2025.py && cd $TMPDIR && . dev/bin/activate && cat > full.py <<'EOF'
import sys, time, json, pickle, zlib, os, resource
os.environ['OMP_NUM_THREADS']='1'; os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0, 'entries/heiser-2025')
import heiser2025 as h
ses = h.list_sessions()
ses = ses[ses.mouse.isin(h.GROUPS)]
n = int(sys.argv[1]) if len(sys.argv) > 1 else len(ses)
if n < len(ses): ses = ses.sort_values('size', ascending=False).iloc[::len(ses)//n][:n]
sp = zlib.crc32(b"heiser-2025/fig1g-performance-neural-correlations"); sd = zlib.crc32(b"heiser-2025/fig3d-decoder-healthy-above-chance")
t = time.time()
res = h.process_all(list(ses.asset_id), sp, sd, workers=4)
print('n', len(res), 'time', time.time() - t, 'children maxrss MB', resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e3)
pickle.dump((ses, res), open(sys.argv[2] if len(sys.argv) > 2 else 'full.pkl', 'wb'))
EOF
python full.py 8 sub8.pkl 2>&1 | tail -3
```

```
n 8 time 56.23248362541199 children maxrss MB 1885.932
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && date -u && python full.py 100000 full.pkl 2>&1 | tail -5; date -u
```

```
Sat Dec 12 05:44:54 UTC 2026
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 402, in __get_result
    raise self._exception
IndexError: index 3114 out-of-bounds in add.reduceat [0, 3114)
Sat Dec 12 06:13:21 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/heiser-2025 && python - <<'EOF'
p='heiser2025.py'; s=open(p).read()
old_a='''    order = np.argsort(fbin, kind="stable")
    bounds = np.searchsorted(fbin[order], np.arange(N_BINS))
    maps = np.add.reduceat((fw[order, None] * F[fidx[order]]), bounds, axis=0).T  # (cells, bins)'''
new_a='''    # sparse (bins x running frames) weight matrix; a bin without running frames gets 0
    W = sparse.csr_matrix((fw, (fbin, np.arange(len(fidx)))), shape=(N_BINS, len(fidx)))
    maps = np.asarray(W @ F[fidx]).T  # (cells, bins)'''
assert old_a in s; s=s.replace(old_a,new_a)
old_b='''    Fc = F[:, cand]
    w_sorted = fw[order]
    for i in range(n_shuffle):
        if not active.any():
            break
        a = np.where(active)[0]
        sidx = shuffle_index(fb, rng)
        src = sidx[fidx[order]]
        smap = np.add.reduceat(w_sorted[:, None] * Fc[src][:, a], bounds, axis=0).T'''
new_b='''    Fc = F[:, cand]
    for i in range(n_shuffle):
        if not active.any():
            break
        a = np.where(active)[0]
        sidx = shuffle_index(fb, rng)
        src = sidx[fidx]
        smap = np.asarray(W @ Fc[src][:, a]).T'''
assert old_b in s; s=s.replace(old_b,new_b)
s=s.replace("from scipy import stats\n","from scipy import sparse, stats\n")
old_c='''    with ProcessPoolExecutor(workers) as ex:
        futs = [ex.submit(process_session, a, seed_pc, seed_dec, **kw) for a in asset_ids]
        return [fu.result() for fu in futs]'''
new_c='''    with ProcessPoolExecutor(workers) as ex:
        futs = [ex.submit(_safe_process, a, seed_pc, seed_dec, **kw) for a in asset_ids]
        return [fu.result() for fu in futs]


def _safe_process(asset_id, seed_pc, seed_dec, **kw):
    """process_session, returning the error in place of the result when a session fails, so that
    the notebook can report it."""
    import traceback
    try:
        return process_session(asset_id, seed_pc, seed_dec, **kw)
    except Exception:
        return dict(asset_id=asset_id, error=traceback.format_exc())'''
assert old_c in s; s=s.replace(old_c,new_c)
# record bins without running frames
s=s.replace('''    out = dict(maps=maps, sigma=sigma, n_candidates=len(cand))''','''    out = dict(maps=maps, sigma=sigma, n_candidates=len(cand), n_empty_bins=int((occ == 0).sum()))''')
s=s.replace('''        sigma_median=float(np.median(pc["sigma"])),''','''        sigma_median=float(np.median(pc["sigma"])), n_empty_bins=pc["n_empty_bins"],''')
open(p,'w').write(s)
EOF
cd $TMPDIR && . dev/bin/activate && python full.py 8 sub8.pkl 2>&1 | tail -2 && python -c "
import pickle; s,r=pickle.load(open('$TMPDIR/sub8.pkl','rb')); print([x.get('error','ok')[:200] for x in r]); print([ (x['n_pc'], x['n_empty_bins'], round(x['dec_acc'],3)) for x in r])"
```

```
n 8 time 58.87466382980347 children maxrss MB 1886.72
['ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok']
[(125, 0, np.float64(0.232)), (56, 0, np.float64(0.275)), (132, 0, np.float64(0.271)), (62, 0, np.float64(0.385)), (17, 0, np.float64(0.109)), (5, 0, np.float64(0.118)), (61, 0, np.float64(0.342)), (6, 0, np.float64(0.128))]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && date -u && python full.py 100000 full.pkl 2>&1 | tail -3; date -u; python -c "
import pickle; s,r=pickle.load(open('$TMPDIR/full.pkl','rb')); e=[x for x in r if 'error' in x]; print(len(r), 'errors', len(e)); [print(x['asset_id'], x['error'][-500:]) for x in e[:3]]"
```

```
Sat Dec 12 06:14:47 UTC 2026
/tmp/claude-1001/dev/lib/python3.13/site-packages/numpy/lib/_nanfunctions_impl.py:1573: RuntimeWarning: All-NaN slice encountered
  return _nanquantile_unchecked(
n 295 time 1779.5330142974854 children maxrss MB 1974.468
Sat Dec 12 06:44:28 UTC 2026
295 errors 0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' 2>&1 | grep -v Warning
import pickle, numpy as np, pandas as pd, sys
sys.path.insert(0, 'entries/heiser-2025')
import heiser2025 as h
s,r=pickle.load(open('full.pkl','rb'))
df=pd.DataFrame([{k:v for k,v in x.items() if not isinstance(v,np.ndarray)} for x in r])
df=s[['mouse','date','asset_id']].merge(df,on='asset_id')
df['group']=df.mouse.map(h.GROUPS); df['phase']=df.day.map(h.phase_methods)
print((df.desc_mouse==df.mouse).all(), (df.phase==df.phase_label.str.split().str[0]).all(), df.frame_on_grid.min(), df.run_epoch_agree.min(), df.n_empty_bins.max(), df.frames_outside_trials.max())
print(df[['si_perf','si_mine','si_mine_run','si_mine_uniform']].corr().round(3)); print((df.si_perf-df.si_mine).abs().describe().round(3), (df.si_perf-df.si_mine_run).abs().median(), (df.si_perf-df.si_mine_uniform).abs().median())
pm=df.groupby(['mouse','group','phase'])[['pct_licks_in_rz','pc_ratio','pc_ratio_code','stab_all','stab_pc','dec_acc','dec_sens','mean_r','q95_spatial','frac_pcpc_above','frac_ncnc_above','si_perf','licks_per_trial','mean_speed']].mean().reset_index()
print(pm.groupby(['group','phase']).mean(numeric_only=True).drop(columns='mouse').round(3).T.to_string())
print('chance', df.dec_chance_acc.mean(), df.dec_chance_sens.mean())
EOF
```

```
True True 1.0 0.0 80 29936
                 si_perf  si_mine  si_mine_run  si_mine_uniform
si_perf            1.000    0.458        0.749            0.690
si_mine            0.458    1.000        0.652            0.589
si_mine_run        0.749    0.652        1.000            0.950
si_mine_uniform    0.690    0.589        0.950            1.000
count    295.000
mean       0.495
std        0.448
min        0.004
25%        0.185
50%        0.399
75%        0.664
max        3.977
dtype: float64 0.5854193951249083 0.8602547188728531
group           No Recovery                 Recovery                    Sham                
phase                 early healthy    late    early healthy    late   early healthy    late
pct_licks_in_rz      65.149  90.486  70.415   88.095  85.090  95.200  87.775  85.864  85.851
pc_ratio              1.340   5.914   2.271    3.277   4.879   6.467   8.130   7.357   8.662
pc_ratio_code         2.151   4.720   3.055    4.274   5.127   5.192   8.427   7.584   8.505
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' 2>&1 | grep -v Warning
import pickle, numpy as np, pandas as pd
s,r=pickle.load(open('full.pkl','rb'))
df=pd.DataFrame([{k:v for k,v in x.items() if not isinstance(v,np.ndarray)} for x in r]); df=s[['mouse','date','asset_id']].merge(df,on='asset_id')
c=['mouse','date','day','n_trials','n_frames','frames_outside_trials','run_epoch_agree','n_empty_bins','frac_running','mean_speed','n_pc','dec_acc','frames_per_s','speed_max','n_licks']
print(df[(df.run_epoch_agree<0.9)|(df.n_empty_bins>0)|(df.frames_outside_trials>0)][c].to_string())
print(df.frames_per_s.describe())
EOF
```

```
mouse        date  day  n_trials  n_frames  frames_outside_trials  run_epoch_agree  n_empty_bins  frac_running  mean_speed  n_pc   dec_acc  frames_per_s   speed_max  n_licks
19      41  2020-09-05   11        18     40508                      0         0.741063             0      0.258937    5.284097    14  0.153112     29.568056  155.055974      791
28      63  2021-03-03    1         7     44152                      0         0.970217            45      0.070529    0.834547     0  0.033608     29.869729   31.585476        3
29      63  2021-03-04    2        10     65865                      0         0.981386            45      0.071738    0.803430     0  0.026680     29.871399   57.428139       93
30      63  2021-03-05    3        19     33283                      0         0.985428            45      0.264549    3.056808     0  0.099688     29.509973   97.627836       23
31      63  2021-03-06    4        15     25927                      0         0.990589            45      0.243646    3.102337     0  0.126934     29.508103  117.727684      283
32      63  2021-03-07    5        10      9490                      0         0.972919            45      0.490727    5.809812     0  0.230923     29.146192   86.142208      730
33      63  2021-03-10    8        17     16557                      0         0.979827            45      0.465966    5.635349     0  0.165506     29.137747   91.885022      283
34      63  2021-03-14   12        13      8214                      0         0.977843            45      0.606769    8.961659     0  0.206330     28.709840   97.627836      749
101     89  2021-07-08  -13        10     18293                      0         0.982343            45      0.240256    2.981288     0  0.063315     29.550594   91.885022      772
102     89  2021-07-09  -12        12     25247                      0         0.982810            45      0.236741    2.562760     0  0.098986     29.599278   89.013615      800
104     89  2021-07-11  -10         
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' 2>&1 | grep -v Warning
import pickle, numpy as np, pandas as pd, sys
sys.path.insert(0, 'entries/heiser-2025')
import heiser2025 as h
s,r=pickle.load(open('full.pkl','rb'))
df=pd.DataFrame([{k:v for k,v in x.items() if not isinstance(v,np.ndarray)} for x in r]); df=s[['mouse','date','asset_id']].merge(df,on='asset_id')
print(df[df.frames_per_s<20][['mouse','date','frames_per_s','n_frames']])
print(df.groupby('mouse')[['pos_max']].agg(['min','max']).T.to_string())
for m_,d_ in [(115,'2022-08-21'),(63,'2021-03-10'),(90,'2021-07-08')]:
    a=df[(df.mouse==m_)&(df.date==d_)].asset_id.iloc[0]
    f=h.open_nwb(a); b=h.load_behavior(f); fb=h.frame_behavior(b)
    print(m_, d_, 'frame_t', b['frame_t'][[0,1,-1]], 'pos_t', b['pos_t'][[0,-1]], 'trials', b['trial_start'][:3], b['trial_stop'][-1], 'pos range', b['pos_cm'].min(), b['pos_cm'].max(), np.percentile(b['pos_cm'],[1,50,99]))
    print(' bins hist', np.bincount(fb['bins'],minlength=80)[::5])
    print(' run epochs', b['run_on'][:3], b['run_off'][:3], 'speed>5 frac', (fb['speed']>5).mean(), 'n run on', len(b['run_on']))
EOF
```

```
mouse        date  frames_per_s  n_frames
18     41  2020-09-02      3.377209     17642
mouse          33     41     63     69     83     85     86     89     90     91     93     95     108    110    111    113    114    115    116    122
pos_max min  400.0  400.0  170.0  400.0  400.0  400.0  400.0  170.0  400.0  400.0  400.0  170.0  400.0  400.0  400.0  400.0  400.0  400.0  400.0  400.0
        max  400.0  400.0  400.0  400.0  400.0  400.0  400.0  400.0  400.0  400.0  400.0  400.0  400.0  400.0  400.0  400.0  400.0  400.0  400.0  400.0
115 2022-08-21 frame_t [nan nan nan] pos_t [nan nan] trials [nan nan nan] nan pos range 0.0 400.0 [  9.68023303 158.25667063 383.34999084]
 bins hist [0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0]
 run epochs [nan nan nan] [nan nan nan] speed>5 frac 1.0 n run on 770
63 2021-03-10 frame_t [0.00000e+00 3.20000e-02 5.68232e+02] pos_t [  0.   568.24] trials [ 0.    28.392 69.568] 568.24 pos range 0.0 170.0 [  0.          76.24499957 169.26333809]
 bins hist [934 432 912 283 803 451 342   0   0   0   0   0   0   0   0   0]
 run epochs [0.08  0.256 0.392] [0.192 0.344 1.248] speed>5 frac 0.46596605665277524 n run on 1312
90 2021-07-08 frame_t [0.00000e+00 3.20000e-02 3.68432e+02] pos_t [  0.    368.432] trials [ 0.    26.672 52.88 ] 368.432 pos range 0.0 400.0 [3.73334885e-01 1.92633330e+02 3.93270009e+02]
 bins hist [206 237  88  76  66 650  79  67  71  72 111  75  82  63 140  79]
 run epochs [0.744 0.76  0.784] [0.6   0.744 0.76 ] speed>5 frac 0.5867418899858956 n run on 383
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' 2>&1 | grep -v Warning
import pickle, numpy as np, pandas as pd, sys
sys.path.insert(0, 'entries/heiser-2025')
import heiser2025 as h
s,r=pickle.load(open('full.pkl','rb'))
for x,(_,row) in zip(r, s.iterrows()):
    if row.mouse in (63,89,95) and x['day']<=12:
        e=np.round(np.median(np.sort(x['rz_entry'])[:0]) if False else 0)
        ent=x['rz_entry']; ex=x['rz_exit']
        # cluster entries
        print(row.mouse, x['day'], 'posmax', x['pos_max'], 'entries', np.round(np.unique(np.round(ent/5)*5),0)[:12], 'si', round(x['si_perf'],2), 'pct_rz', round(x['pct_licks_in_rz'],1))
a=s[(s.mouse==41)&(s.date=='2020-09-02')].asset_id.iloc[0]
f=h.open_nwb(a); b=h.load_behavior(f)
d=np.diff(b['frame_t']); print('41 09-02 frame_t', b['frame_t'][[0,-1]], 'n', len(b['frame_t']), 'big gaps', np.sort(d)[-5:], np.where(d>1)[0][:5], 'pos_t', b['pos_t'][[0,-1]], len(b['pos_t']), 'trials', len(b['trial_start']), b['trial_start'][:4], b['trial_stop'][:4])
EOF
```

```
63 -5 posmax 400.0 entries [ 15. 120. 225. 260. 335.] si 0.92 pct_rz 89.1
63 -4 posmax 400.0 entries [ 15. 120. 225. 335.] si 2.18 pct_rz 95.4
63 -3 posmax 400.0 entries [ 15. 120. 225. 335.] si 1.36 pct_rz 87.1
63 -2 posmax 400.0 entries [ 15. 120. 225. 335.] si 2.22 pct_rz 97.1
63 -1 posmax 400.0 entries [ 15. 120. 225. 335.] si 2.25 pct_rz 90.9
63 0 posmax 400.0 entries [ 15. 120. 225. 335.] si 2.05 pct_rz 97.3
63 1 posmax 170.0 entries [  5.  50.  95. 110. 140.] si 0.23 pct_rz 0.0
63 2 posmax 170.0 entries [  5.  20.  50.  65.  95. 140.] si 1.05 pct_rz 51.6
63 3 posmax 170.0 entries [  5.  50.  95. 140.] si 0.25 pct_rz 47.8
63 4 posmax 170.0 entries [  5.  50.  95. 140.] si 0.68 pct_rz 41.0
63 5 posmax 170.0 entries [  5.  50.  95. 140.] si 0.62 pct_rz 41.9
63 8 posmax 170.0 entries [  5.  50.  95. 140.] si 0.18 pct_rz 45.2
63 12 posmax 170.0 entries [  5.  50.  95. 140.] si 0.31 pct_rz 51.1
89 -13 posmax 170.0 entries [  5.  50.  95. 140.] si 0.48 pct_rz 35.4
89 -12 posmax 170.0 entries [  5.  50.  95. 140.] si 0.79 pct_rz 32.8
89 -11 posmax 400.0 entries [ 15. 120. 225. 335.] si 0.94 pct_rz 79.0
89 -10 posmax 170.0 entries [  5.  50.  95. 140.] si 1.36 pct_rz 29.8
89 -7 posmax 170.0 entries [  5.  50.  95. 140.] si 1.37 pct_rz 26.8
89 -6 posmax 170.0 entries [  5.  50.  95. 140.] si 1.03 pct_rz 26.9
89 -3 posmax 400.0 entries [ 15. 120. 225. 335.] si 1.25 pct_rz 87.1
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/heiser-2025 && python - <<'EOF'
p='heiser2025.py'; s=open(p).read()
old='''def frame_behavior(beh):'''
new='''# In 18 sessions (mouse 63 days 1 to 12, mouse 89 days -13 to -6 but -11, mouse 95 days -13 to -6)
# the position runs from 0 to 1.7 m in place of 0 to 4 m, and the reward zones are entered at the
# same fraction of that range (notebook, finding-short-position). Their position is rescaled by
# 4.0 / 1.7 (assumption: a scale error, since the zone layout is the same).
SHORT_POS_MAX_CM = 170.0


def rescale_position(beh):
    """Rescales a session's position to 0-400 cm when its maximum is 170 cm (see above)."""
    pmax = np.nanmax(beh["pos_cm"])
    beh["pos_rescaled"] = bool(abs(pmax - SHORT_POS_MAX_CM) < 1.0)
    if beh["pos_rescaled"]:
        beh["pos_cm"] = beh["pos_cm"] * (TRACK_CM / SHORT_POS_MAX_CM)
    return beh


def epoch_state(on, off, t):
    """State (inside an epoch or not) of an IntervalSeries at times t, from its onsets and offsets
    taken in time order (a series may start with an offset)."""
    ev_t = np.concatenate([on, off])
    ev_v = np.concatenate([np.ones(len(on), bool), np.zeros(len(off), bool)])
    o = np.argsort(ev_t, kind="stable")
    ev_t, ev_v = ev_t[o], ev_v[o]
    i = np.searchsorted(ev_t, t, side="right") - 1
    first = (not ev_v[0]) if len(ev_v) else False
    return np.where(i >= 0, ev_v[np.clip(i, 0, None)] if len(ev_v) else False, first)


def frame_behavior(beh):'''
assert old in s; s=s.replace(old,new,1)
old='''    beh = load_behavior(f)
    out = dict(asset_id=asset_id, **meta, rate=beh["rate"])'''
new='''    beh = load_behavior(f)
    out = dict(asset_id=asset_id, **meta, rate=beh["rate"])
    out["pos_max_raw"] = float(np.nanmax(beh["pos_cm"]))
    out["nan_timestamps"] = int(np.isnan(beh["frame_t"]).sum() + np.isnan(beh["pos_t"]).sum())
    if out["nan_timestamps"]:
        f.close()
        return out          # session cannot be aligned (notebook, finding-nan-timestamps)
    beh = rescale_position(beh)
    out["pos_rescaled"] = beh["pos_rescaled"]'''
assert old in s; s=s.replace(old,new,1)
old='''    run_ep = np.zeros(len(beh["frame_t"]), bool)
    for a, b in zip(beh["run_on"], beh["run_off"]):
        run_ep[(beh["frame_t"] >= a) & (beh["frame_t"] < b)] = True
    out["run_epoch_agree"]'''
new='''    run_ep = epoch_state(beh["run_on"], beh["run_off"], beh["frame_t"])
    out["run_epoch_agree"]'''
assert old in s; s=s.replace(old,new,1)
open(p,'w').write(s)
EOF
date -u
```

```
Sat Dec 12 06:46:05 UTC 2026
```

**Agent calls Bash**

```bash
grep -n "rescale_position(beh)\|behavior_summary(beh))\|frame_behavior(beh)$" heiser2025.py; cd $TMPDIR && . dev/bin/activate && cat > patch.py <<'EOF'
import sys, pickle, zlib, os, numpy as np
os.environ['OMP_NUM_THREADS']='1'
sys.path.insert(0, 'entries/heiser-2025')
import heiser2025 as h
s,r=pickle.load(open('full.pkl','rb'))
redo=[i for i,x in enumerate(r) if x['pos_max']<200 or np.isnan(x.get('frames_per_s',0)) or x['run_epoch_agree']<0.9]
print(len(redo))
sp = zlib.crc32(b"heiser-2025/fig1g-performance-neural-correlations"); sd = zlib.crc32(b"heiser-2025/fig3d-decoder-healthy-above-chance")
new=h.process_all([r[i]['asset_id'] for i in redo], sp, sd)
for i,x in zip(redo,new): r[i]=x
print([x.get('error','ok')[-300:] for x in new])
print([(x.get('pos_rescaled'), x.get('nan_timestamps'), round(x.get('run_epoch_agree',np.nan),3), x.get('n_pc'), x.get('n_empty_bins')) for x in new])
pickle.dump((s,r),open('full2.pkl','wb'))
EOF
python patch.py 2>&1 | grep -v Warn | tail -4; date -u
```

```
148:def rescale_position(beh):
674:    beh = rescale_position(beh)
676:    out.update(behavior_summary(beh))
677:    fb = frame_behavior(beh)
28
['ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok', 'ok']
[(False, 0, 0.99, 14, 0), (True, 0, 0.97, 0, 0), (True, 0, 0.982, 0, 0), (True, 0, 0.986, 0, 0), (True, 0, 0.991, 0, 0), (True, 0, 0.975, 3, 0), (True, 0, 0.981, 2, 0), (True, 0, 0.982, 0, 0), (True, 0, 0.983, 3, 0), (True, 0, 0.983, 1, 0), (True, 0, 0.983, 3, 0), (True, 0, 0.988, 2, 0), (True, 0, 0.984, 1, 0), (False, 0, 0.986, 0, 0), (False, 0, 0.99, 17, 0), (False, 0, 0.988, 73, 0), (True, 0, 0.982, 37, 0), (True, 0, 0.982, 41, 0), (True, 0, 0.986, 31, 0), (True, 0, 0.976, 52, 0), (True, 0, 0.972, 29, 0), (True, 0, 0.979, 51, 0), (False, 0, 0.984, 12, 0), (False, 0, 0.989, 103, 0), (None, 154860, nan, None, None), (False, 0, 0.992, 30, 0), (False, 0, 0.992, 13, 0), (False, 0, 0.98, 17, 0)]
Sat Dec 12 06:47:48 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
grep -c "^- id:" claims/heiser-2025.yaml; cat entries/fouke-2025/README.md | head -60; python -c "import json;nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'));print(nb['metadata']);print([c.get('metadata') for c in nb['cells']][:12])"; ls tools/runner; sed -n 1,60p docs/design.md | head -5
```

```
45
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
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/heiser-2025 && cat >> heiser2025.py <<'EOF'


# Imaged neurons per session (Supplementary Table S2), in session order, for the data check.
TABLE_S2_NEURONS = {
    33: [407, 385, 426, 382, 347, 312, 379, 352, 359, 307],
    41: [1313, 1116, 1048, 1321, 1282, 948, 880, 1298, 776, 873, 905, 952],
    63: [89, 115, 105, 96, 113, 56, 54, 40, 36, 88, 160, 210, 168, 199],
    69: [812, 880, 1220, 679, 936, 1092, 945, 1092, 759, 1065, 1251, 1586, 1323, 1230, 901],
    83: [564, 585, 545, 547, 577, 655, 543, 490, 532, 485, 661, 534, 570, 781, 702, 628, 609, 654, 636],
    85: [537, 687, 653, 423, 524, 443, 424, 653, 688, 728, 615, 618, 491, 699, 754, 444],
    86: [682, 773, 795, 804, 717, 809, 726, 785, 708, 689, 708, 733, 708, 713, 727, 783],
    89: [163, 170, 167, 152, 150, 169, 116, 103, 88, 117, 155, 65, 96, 168, 160, 166, 176, 185, 199],
    90: [769, 711, 605, 767, 651, 706, 480, 845, 765, 753, 937, 573, 739, 663, 770, 747],
    91: [1197, 1224, 1143, 1183, 1298, 1113, 1082, 1176, 1252, 1204, 999, 1650, 1258, 1620, 1278],
    93: [1372, 1264, 1272, 1520, 1482, 1440, 1408, 1485, 1452, 1530, 1592, 1497, 1538, 1447, 1515],
    95: [550, 710, 678, 712, 624, 755, 860, 690, 596, 781, 884, 811, 991, 1098, 1028, 767, 951, 821],
    108: [941, 1241, 688, 958, 863, 1097, 848, 1251, 1264, 1403, 1249, 947, 1430, 1023, 1236],
    110: [407, 460, 486, 411, 443, 555, 544, 423, 491, 346, 620, 471, 534, 422, 483],
    111: [415, 508, 460, 512, 622, 659, 631, 663, 572, 779, 707, 849, 711, 569, 737],
    113: [1076, 1006, 994, 747, 738, 515, 719, 769, 788, 857, 900, 809, 609, 821, 640],
    114: [634, 825, 751, 601, 506, 561, 523, 627, 701, 805, 703, 703, 557, 591],
    115: [380, 415, 421, 338, 298, 331, 302, 443, 257, 393, 434, 464, 470, 432, 396],
    116: [947, 931, 860, 849, 894, 872, 734, 969, 969, 652, 1051, 978, 1006, 868, 928],
    122: [439, 413, 398, 434, 390, 401, 391, 451, 455, 486, 520, 476, 342, 414, 432],
}


def pearson_ci(x, y):
    """Pearson r, p and the 95% confidence interval from the Fisher z transform."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    ok = np.isfinite(x) & np.isfinite(y)
    x, y = x[ok], y[ok]
    r, p = stats.pearsonr(x, y)
    z, se = np.arctanh(r), 1 / np.sqrt(len(x) - 3)
    return dict(r=r, p=p, lo=np.tanh(z - 1.96 * se), hi=np.tanh(z + 1.96 * se), n=len(x))


def per_mouse_phase(df, cols, phase_col="phase"):
    """Session values averaged per mouse and phase (Methods, Data management and statistical
    analysis: analyses per session, averaged across days of each phase)."""
    g = df.groupby(["mouse", "group", phase_col])[cols].mean().reset_index()
    return g.rename(columns={phase_col: "phase"})
EOF
python -c "import ast;ast.parse(open('heiser2025.py').read())"; date -u
```

```
Sat Dec 12 06:48:57 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/build_nb.py",
 "content": "import nbformat as nbf\nimport sys\n\ncells = []\n\n\ndef md(text, tags=None):\n    c = nbf.v4.new_markdown_cell(text.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\ndef code(text, tags=None):\n    c = nbf.v4.new_code_cell(text.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\nmd(r\"\"\"\n# Heiser et al. (2025) on DANDI:001184\n\nPaper: Heiser, Kiessler, Roggenbach, Ibanez, Wieckhorst, Helmchen, Gjorgjieva and Wahl (2025),\n\"Brain-wide microstrokes affect the stability of memory circuits in the hippocampus\", Nature\nCommunications, [doi:10.1038/s41467-025-58688-4](https://doi.org/10.1038/s41467-025-58688-4).\n\nDataset: [DANDI:001184](https://dandiarchive.org/dandiset/001184/0.240829.1458), version\n0.240829.1458. The paper's Data availability cites this version\n(10.48324/dandi.001184/0.240829.1458), and it is the only published version, so it is pinned.\n\nClaims: `claims/heiser-2025.yaml`, written from the version of record (Europe PMC full text) with\nits Supplementary Information. Method details the claims file lacks are taken from the paper and\nfrom its code (github.com/Wahl-lab/Heiser_BrainwideMicrostrokes at commit 2bc9f98), cited in\n`heiser2025.py`.\n\nThe files hold, per imaging session, dF/F of all accepted ROIs, the ROI masks, VR position, speed,\nlicks, reward-zone epochs, trials and the session's SI task performance. They hold no matches of\ncells across sessions, no CASCADE spike probabilities, no histology and no sensorimotor tests, so\nthe claims that need these are blocked.\n\n| Claim | Status |\n|---|---|\n| fig1e-expert-licking | tested |\n| fig1g-performance-neural-correlations | tested (firing rate part blocked: no CASCADE output) |\n| figs2-no-licking-speed-change | tested |\n| fig3a-outcome-groups | tested |\n| fig3a-performance-time-course | tested |\n| fig3d-decoder-healthy-above-chance | tested |\n| fig3de-decoder-early-loss | tested |\n| fig3de-decoder-recovery-late | tested |\n| fig5b-mean-correlation-unchanged | tested |\n| fig5c-synchronous-pairs-place-cells | tested |\n| fig5d-synchronous-place-cell-pairs | tested |\n| figs5b-noncoding-synchronous-pairs | tested |\n| fig5e-spatial-synchrony-decline | tested |\n| fig5g-sham-reward-zones | tested |\n| fig5g-recovery-close-fields | tested |\n| figs5a-distance-synchrony | tested |\n| figs1-spheres-under-window, figs1e, figs1f, fig1f, figs1h, figs1g, figs1d, figs1c | blocked, data missing (histology, red channel) |\n| figs2-transient-motor-deficit, figs2c-open-field | blocked, data missing (sensorimotor tests) |\n| fig1j, fig1l, fig1k, fig2b, fig2c (2), fig2d (2), figs3, fig3b, fig3f, fig4a, figs4c, fig4b, fig4c, fig4g (2), figs6 | blocked, data missing (cells matched across sessions) |\n| figs8-no-sex-difference | blocked, data missing (sphere counts, tracked cells) |\n\"\"\")\n\ncode(r\"\"\"\nimport os\nos.environ.setdefault(\"OMP_NUM_THREADS\", \"1\")\nos.environ.setdefault(\"OPENBLAS_NUM_THREADS\", \"1\")\nimport time\nimport zlib\nimport warnings\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\nimport statsmodels.formula.api as smf\nfrom statsmodels.stats.multicomp import pairwise_tukeyhsd\nimport heiser2025 as h\n\nwarnings.filterwarnings(\"ignore\", category=RuntimeWarning)\nwarnings.filterwarnings(\"ignore\", category=FutureWarning)\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 30)\n\ndef seed_of(claim):\n    return zlib.crc32(f\"heiser-2025/{claim}\".encode())\n\"\"\")\n\nmd(r\"\"\"\n## Loading\n\nEvery session of the 20 mice of Table S2 is streamed and reduced to per-session measures by\n`h.process_session`: behaviour, place cells (1000 shuffles), within-session stability, the\nwithin-session decoder, pairwise correlations and ROI centres. Mouse 121 is in the dataset but not\nin the paper (Table S2), and is left out. This takes about 30 minutes with 4 processes.\n\"\"\")\n\ncode(r\"\"\"\nt0 = time.time()\nsessions = h.list_sessions()\nprint(\"assets\", len(sessions), \"mice\", sessions.mouse.nunique(), sorted(sessions.mouse.unique()))\nses = sessions[sessions.mouse.isin(h.GROUPS)].reset_index(drop=True)\nresults = h.process_all(list(ses.asset_id), seed_of(\"fig1g-performance-neural-correlations\"),\n                        seed_of(\"fig3d-decoder-healthy-above-chance\"), workers=4)\nprint(\"sessions processed\", len(results), \"errors\", sum(\"error\" in r for r in results),\n      \"minutes\", round((time.time() - t0) / 60, 1))\n\"\"\", tags=[\"process\"])\n\ncode(r\"\"\"\nfor r in results:\n    if \"error\" in r:\n        print(r[\"asset_id\"], r[\"error\"][-400:])\nscal = [{k: v for k, v in r.items() if not isinstance(v, np.ndarray)} for r in results]\nallses = ses[[\"mouse\", \"date\", \"asset_id\", \"path\"]].merge(pd.DataFrame(scal), on=\"asset_id\")\nallses[\"group\"] = allses.mouse.map(h.GROUPS)\nallses[\"phase\"] = allses.day.map(h.phase_methods)\nallses[\"phase_code5\"] = allses.day.map(h.phase_code_fig5)\narrays = {r[\"asset_id\"]: r for r in results}\ndf = allses[allses.nan_timestamps == 0].copy()\nprint(\"sessions with NaN timestamps, left out:\", allses[allses.nan_timestamps > 0][[\"mouse\", \"date\", \"day\"]].to_dict(\"records\"))\nprint(\"sessions used\", len(df))\n\"\"\")\n\nmd(r\"\"\"\n## Data check\n\"\"\")\n\ncode(r\"\"\"\nprint(\"subjects in the dataset:\", sessions.mouse.nunique(), \"; in Table S2:\", len(h.GROUPS),\n      \"; in the dataset but not in Table S2:\", sorted(set(sessions.mouse) - set(h.GROUPS)),\n      \"; in Table S2 but not in the dataset:\", sorted(set(h.GROUPS) - set(sessions.mouse)))\ncnt = allses.groupby([\"group\", \"mouse\"]).size().rename(\"sessions\").reset_index()\ncnt[\"table_s2_sessions\"] = cnt.mouse.map(lambda m: len(h.TABLE_S2_NEURONS[m]))\nprint(cnt.to_string(index=False))\nprint()\nprint(\"sessions per group and phase (Methods phases):\")\nprint(allses.groupby([\"group\", \"phase\"]).size().unstack())\nprint(\"mouse id in session_description equals the subject:\", bool((allses.desc_mouse == allses.mouse).all()))\nprint(\"phase in session_description equals the Methods phase of its day:\",\n      bool((allses.phase_label.str.split().str[0] == allses.phase).all()))\nprint(\"days after injection, range:\", allses.day.min(), \"to\", allses.day.max())\n\"\"\", tags=[\"sanity\"])\n\ncode(r\"\"\"\nd = df\nprint(\"imaging rate in the files (Hz):\", sorted(d.rate.unique()), \"; Methods: 30 Hz\")\nprint(\"frames per second from the frame timestamps: median %.2f, range %.2f to %.2f\" % (\n    d.frames_per_s.median(), d.frames_per_s.min(), d.frames_per_s.max()))\nprint(\"frame timestamps on the 125 Hz behaviour clock (fraction of frames):\", d.frame_on_grid.min())\nprint(\"frames outside trials (max over sessions):\", d.frames_outside_trials.max())\nprint(\"dF/F: min %.2f, median of session medians %.4f, max %.2f, NaN values %d\" % (\n    d.dff_min.min(), d.dff_median.median(), d.dff_max.max(), d.dff_nan.sum()))\nprint(\"ROIs per session: %d to %d\" % (d.n_cells.min(), d.n_cells.max()))\nprint(\"position (cm, after rescaling): %.1f to %.1f; raw maxima:\" % (d.pos_min.min(), d.pos_max.max()),\n      sorted(d.pos_max_raw.round(1).unique()))\nprint(\"speed (cm/s): %.1f to %.1f; mean speed per session %.1f to %.1f\" % (\n    d.speed_min.min(), d.speed_max.max(), d.mean_speed.min(), d.mean_speed.max()))\nprint(\"'running' epochs against speed > 5 cm/s, agreement over frames: min %.3f, median %.3f\" % (\n    d.run_epoch_agree.min(), d.run_epoch_agree.median()))\nprint(\"si_perf constant within each session:\", bool((d.si_perf_unique == 1).all()))\nprint(\"trials per session: %d to %d; licks per session: %d to %d\" % (\n    d.n_trials.min(), d.n_trials.max(), d.n_licks.min(), d.n_licks.max()))\nprint(\"sessions with a 5-cm bin without running frames:\", int((d.n_empty_bins > 0).sum()))\n\"\"\", tags=[\"sanity\"])\n\ncode(r\"\"\"\n# Reward zones in the files: position at each entry into and exit from a 'reward_zones' epoch,\n# in the sessions on the 4 m scale, against the Methods (40 cm zones centred at 30, 137, 243, 350 cm).\nent = np.concatenate([arrays[a][\"rz_entry\"] for a in df[~df.pos_rescaled.astype(bool)].asset_id])\next = np.concatenate([arrays[a][\"rz_exit\"] for a in df[~df.pos_rescaled.astype(bool)].asset_id])\nprint(\"Methods zone borders (cm):\", h.rz_borders_cm().tolist())\nfor (a, b) in h.rz_borders_cm():\n    e = ent[(ent > a - 15) & (ent < b)]\n    x = ext[(ext > a) & (ext < b + 15)]\n    print(\"zone %d-%d cm: entries median %.1f (n %d), exits median %.1f (n %d)\" % (a, b, np.median(e), len(e), np.median(x), len(x)))\n\"\"\", tags=[\"sanity\"])\n\ncode(r\"\"\"\n# SI performance: the file's si_perf against the Methods' formula recomputed from the licks\n# (120 bins, fraction of trials with a lick per bin, three occupancy readings).\nfor c in [\"si_mine\", \"si_mine_run\", \"si_mine_uniform\"]:\n    r = stats.pearsonr(d.si_perf, d[c])[0]\n    print(\"%-16s r = %.3f, median |difference| = %.3f bits\" % (c, r, (d.si_perf - d[c]).abs().median()))\n\"\"\", tags=[\"sanity\"])\n\nmd(r\"\"\"\nClock check. The dF/F traces, the position and the licks share the frame clock if spatial tuning\nand lick placement are stronger with the true alignment than with the behaviour shifted in time.\nFor the last healthy session of each mouse, the within-session stability of all cells and the\npercentage of licks in reward zones are computed with the true position and with the position\nshifted by 20 s (circularly, within the session).\n\"\"\")\n\ncode(r\"\"\"\ndef clock_check(asset_id, shift_s=20.0):\n    f = h.open_nwb(asset_id)\n    beh = h.rescale_position(h.load_behavior(f))\n    F = f[\"processing/ophys/DfOverF/RoiResponseSeries/data\"][:]\n    f.close()\n    fb = h.frame_behavior(beh)\n    out = {}\n    for lab, sh in [(\"true\", 0), (\"shifted\", int(round(shift_s * beh[\"rate\"])))]:\n        g = dict(fb)\n        for k in [\"pos\", \"bins\", \"speed\"]:\n            g[k] = np.roll(fb[k], sh)\n        g[\"running\"] = (g[\"speed\"] > h.RUN_THRESH_CM_S) & (g[\"trial\"] >= 0)\n        out[\"stab_\" + lab] = np.nanmean(h.within_session_stability(h.trial_maps(F, g)))\n        lp = np.interp(beh[\"lick_on\"] + (sh / beh[\"rate\"]), beh[\"pos_t\"], beh[\"pos_cm\"], period=None)\n        out[\"licks_rz_\" + lab] = 100 * np.mean(h.in_rz(lp))\n    return out\n\nlast_h = df[df.day <= 0].sort_values(\"day\").groupby(\"mouse\").tail(1)\ncc = pd.DataFrame([dict(mouse=m, **clock_check(a)) for m, a in zip(last_h.mouse, last_h.asset_id)])\nprint(cc.round(3).to_string(index=False))\nprint(\"mice with higher stability under the true alignment: %d of %d\" % ((cc.stab_true > cc.stab_shifted).sum(), len(cc)))\nprint(\"mice with more licks in reward zones under the true alignment: %d of %d\" % ((cc.licks_rz_true > cc.licks_rz_shifted).sum(), len(cc)))\n\"\"\", tags=[\"sanity\"])\n\nmd(r\"\"\"\n### Problems in the data\n\nEach cell below shows one problem found.\n\"\"\")\n\ncode(r\"\"\"\n# Table S2 lists one session more than the dataset holds for 9 mice; the missing one is the last.\nfor m in sorted(h.GROUPS):\n    ds = allses[allses.mouse == m].sort_values(\"day\").n_cells.tolist()\n    t = h.TABLE_S2_NEURONS[m]\n    if ds != t:\n        print(\"mouse %d: Table S2 %d sessions, dataset %d; Table S2 counts not in the dataset: %s; dataset equals Table S2 without its last entry: %s\"\n              % (m, len(t), len(ds), sorted(set(t) - set(ds)), ds == t[:-1]))\n\"\"\", tags=[\"finding-missing-sessions\"])\n\ncode(r\"\"\"\n# Position spans 0-170 cm in place of 0-400 cm in 18 sessions; the reward zones are entered at\n# the same fractions of that range.\nshort = allses[allses.pos_max_raw < 200]\nprint(short.groupby(\"mouse\").day.apply(list).to_string())\na = short.asset_id.iloc[0]\ne = arrays[a][\"rz_entry\"] / (400 / 170)        # back to the file's scale\nprint(\"first short session: raw position max %.1f cm; zone entries (cm, file scale):\" % short.pos_max_raw.iloc[0],\n      np.unique(np.round(e[:8])))\nprint(\"same entries times 400/170:\", np.unique(np.round(e[:8] * 400 / 170)))\n\"\"\", tags=[\"finding-short-position\"])\n\ncode(r\"\"\"\n# One session has NaN in place of every timestamp.\nbad = allses[allses.nan_timestamps > 0]\nprint(bad[[\"mouse\", \"date\", \"day\", \"nan_timestamps\"]].to_string(index=False))\nf = h.open_nwb(bad.asset_id.iloc[0])\nfor k in [\"processing/ophys/DfOverF/RoiResponseSeries/timestamps\", \"processing/behavior/Position/SpatialSeries/timestamps\",\n          \"intervals/trials/start_time\"]:\n    v = f[k][:]\n    print(k, \"values\", len(v), \"NaN\", int(np.isnan(v).sum()))\nf.close()\n\"\"\", tags=[\"finding-nan-timestamps\"])\n\ncode(r\"\"\"\n# Mouse 121 is in the dataset but not in the paper; no file names the outcome group of any mouse.\nm121 = sessions[sessions.mouse == 121]\nprint(\"mouse 121 sessions:\", len(m121))\nf = h.open_nwb(m121.asset_id.iloc[0])\nprint(\"session_description:\", f[\"session_description\"][()])\nprint(\"subject fields:\", list(f[\"general/subject\"].keys()))\nf.close()\n\"\"\", tags=[\"finding-mouse-121\"])\n\nmd(r\"\"\"\n## Groups and task performance\n\n### fig3a-outcome-groups\n\n> All stroke mice have a task deficit 3 days after stroke; four do not recover (No-Recovery, chronic\n> deficit) and five recover within 10 days (Recovery), while sham mice keep their performance.\n\nRelative performance is si_perf divided by the mean of the last three sessions up to day 0\n(code, hheise_grouping.py, pre_days=3). Early and late are the means over the Methods phases\n(main) or, for early, over days 2 to 7 (the code's early mean without day 1). Injected mice are\nall but the sham-operated 91, 111, 115 and 122.\n\"\"\")\n\ncode(r\"\"\"\ndef rel_perf(d):\n    d = d.sort_values(\"day\").copy()\n    base = d[d.day <= 0].tail(3).si_perf.mean()\n    d[\"rel\"] = d.si_perf / base\n    return d\n\nperf = pd.concat([rel_perf(g) for _, g in df.groupby(\"mouse\")])\nrows = []\nfor m, g in perf.groupby(\"mouse\"):\n    rows.append(dict(mouse=m, table_s2=h.GROUPS[m], injected=m not in h.SHAM_OPERATED,\n                     early=g[g.phase == \"early\"].rel.mean(), early_d2=g[(g.day >= 2) & (g.day <= 7)].rel.mean(),\n                     late=g[g.phase == \"late\"].rel.mean(),\n                     day3=g[g.day.isin([2, 3, 4])].rel.mean()))\ngrp = pd.DataFrame(rows)\n\ndef classify(e, l, injected):\n    if not injected:\n        return \"Sham\"\n    if e < 0.75 and l < 0.75:\n        return \"No Recovery\"\n    if e < 0.75:\n        return \"Recovery\"\n    return \"Sham\" if l >= 0.75 else \"late deficit only\"\n\ngrp[\"rule_methods\"] = [classify(e, l, i) for e, l, i in zip(grp.early, grp.late, grp.injected)]\ngrp[\"rule_code_early\"] = [classify(e, l, i) for e, l, i in zip(grp.early_d2, grp.late, grp.injected)]\n# per-mouse early and late relative performance printed by the paper's code (animal_groups.csv)\ncode_csv = {33: (0.975784, 0.773585), 41: (0.373764, 0.50911), 63: (0.260622, 0.0931684), 69: (0.363792, 0.255961),\n            83: (1.13472, 1.10589), 85: (0.608552, 1.05543), 86: (0.615888, 0.771102), 89: (0.375301, 0.815086),\n            90: (0.699366, 1.31038), 91: (1.15735, 1.22863), 93: (0.845183, 0.829724), 95: (0.952715, 1.03954),\n            108: (0.775332, 0.696792), 110: (0.406712, 0.507219), 111: (0.945589, 0.643735), 113: (0.696423, 1.23522),\n            114: (1.67937, 1.12166), 115: (1.63162, 1.02345), 116: (1.23803, 1.01954), 122: (0.953723, 0.931512)}\ngrp[\"code_early\"] = grp.mouse.map(lambda m: code_csv[m][0])\ngrp[\"code_late\"] = grp.mouse.map(lambda m: code_csv[m][1])\nprint(grp.round(3).to_string(index=False))\nfor c in [\"rule_methods\", \"rule_code_early\"]:\n    mism = grp[(grp[c] != grp.table_s2)]\n    print(c, \": counts\", grp[c].value_counts().to_dict(), \"; mice differing from Table S2:\", mism.mouse.tolist())\nprint(\"Pearson r with the code's values: early %.3f, late %.3f\" % (\n    stats.pearsonr(grp.early, grp.code_early)[0], stats.pearsonr(grp.late, grp.code_late)[0]))\nst = grp[grp.table_s2 != \"Sham\"]\nprint(\"stroke mice below 75%% on day 3 (sessions on days 2 to 4): %d of %d\" % ((st.day3 < 0.75).sum(), len(st)))\nprint(\"sham-operated mice, early and late:\", grp[~grp.injected][[\"mouse\", \"early\", \"late\"]].round(2).values.tolist())\n\"\"\", tags=[\"claim:fig3a-outcome-groups\"])\n\nmd(r\"\"\"\n**Result: ...**\n\"\"\")\n\nmd(r\"\"\"\n### fig3a-performance-time-course\n\n> Task performance relative to baseline falls after stroke depending on the outcome group, with a\n> significant group by time interaction.\n\nSessions aligned to the 3-day grid as the code does (place_cell_transitions.py, align_days), the\nlast three sessions up to day 0 and days 3 to 27 (12 time points; day 1 and off-grid days left\nout). A linear mixed model (REML) with a random intercept per mouse stands in for Prism's\nmixed-effects model with GG correction; the interaction is tested with a Wald F test. Day-3\ncomparisons with Tukey-Kramer across the three groups.\n\"\"\")\n\ncode(r\"\"\"\ntc = []\nfor m, g in perf.groupby(\"mouse\"):\n    g = g.sort_values(\"day\").copy()\n    g[\"aday\"] = h.align_day(g.day.values)\n    tc.append(g)\ntc = pd.concat(tc)\ngrid = [-2, -1, 0] + list(range(3, 28, 3))\ntc = tc[tc.aday.isin(grid)].groupby([\"mouse\", \"group\", \"aday\"]).rel.mean().reset_index()\nprint(\"time points:\", sorted(tc.aday.unique()), \"; mouse-time values:\", len(tc))\nmdl = smf.mixedlm(\"rel ~ C(group) * C(aday)\", tc, groups=tc[\"mouse\"]).fit(reml=True)\nnames = [n for n in mdl.params.index if \":\" in n]\nR = np.zeros((len(names), len(mdl.params)))\nfor i, n in enumerate(names):\n    R[i, list(mdl.params.index).index(n)] = 1\nw = mdl.wald_test(R, scalar=True, use_f=True)\nprint(\"group x time interaction: F(%d, %d) = %.3f, p = %.2e\" % (len(names), mdl.df_resid, float(w.statistic), float(w.pvalue)))\nd3 = tc[tc.aday == 3]\nprint(d3.groupby(\"group\").rel.agg([\"mean\", \"std\", \"count\"]).round(3))\ntk = pairwise_tukeyhsd(d3.rel, d3.group)\nprint(tk.summary())\nprint(tc.groupby([\"group\", \"aday\"]).rel.mean().unstack().round(2).to_string())\n\"\"\", tags=[\"claim:fig3a-performance-time-course\"])\n\nmd(r\"\"\"\n**Result: ...**\n\"\"\")\n\nmd(r\"\"\"\n### fig1e-expert-licking\n\n> Expert mice lick mainly in the reward zones, with more than 60% of licks inside them.\n\"\"\")\n\ncode(r\"\"\"\nhl = df[df.phase == \"healthy\"].groupby(\"mouse\").pct_licks_in_rz.mean()\nprint(hl.round(1).to_string())\nprint(\"mean over the 20 mice: %.1f%% (SD %.1f); mice above 60%%: %d of %d\" % (hl.mean(), hl.std(), (hl > 60).sum(), len(hl)))\na = hl[hl.index.isin(h.ANTICIPATORY)]\nprint(\"anticipatory lickers (33, 69, 91, 93, 110, 122): mean %.1f%%; others %.1f%%\" % (a.mean(), hl[~hl.index.isin(h.ANTICIPATORY)].mean()))\n\"\"\", tags=[\"claim:fig1e-expert-licking\"])\n\nmd(r\"\"\"\n**Result: ...**\n\"\"\")\n\nmd(r\"\"\"\n### figs2-no-licking-speed-change\n\n> Microstrokes do not change running speed or licks per trial in the VR; sham and stroke mice do\n> not differ before or after surgery.\n\nMean speed over all behaviour samples within trials. Two-way RM ANOVA (GG) and between-group\ncomparisons within each phase under Tukey (both readings of the family) and Bonferroni.\n\"\"\")\n\ncode(r\"\"\"\npm = h.per_mouse_phase(df, [\"mean_speed\", \"licks_per_trial\"])\npm[\"group2\"] = np.where(pm.group == \"Sham\", \"Sham\", \"Stroke\")\ndef between_table(pmx, dv, group_col, groups):\n    x = pmx.rename(columns={\"group\": \"group3\"}).rename(columns={group_col: \"group\"}) if group_col != \"group\" else pmx\n    ph = h.posthoc(x, dv)\n    out = []\n    for p_ in h.PHASE_ORDER:\n        for i, g1 in enumerate(groups):\n            for g2 in groups[i + 1:]:\n                out.append(dict(phase=p_, a=g1, b=g2,\n                                mean_a=x[(x.group == g1) & (x.phase == p_)][dv].mean(),\n                                mean_b=x[(x.group == g2) & (x.phase == p_)][dv].mean(),\n                                tukey_all=h.get_p(ph, f\"{g1}|{p_}\", f\"{g2}|{p_}\", \"tukey_all_cells\"),\n                                tukey_phase=h.get_p(ph, f\"{g1}|{p_}\", f\"{g2}|{p_}\", \"tukey_within_phase\"),\n                                bonferroni=h.get_p(ph, f\"{g1}|{p_}\", f\"{g2}|{p_}\", \"bonferroni_between\")))\n    return pd.DataFrame(out), ph\n\nx2 = pm.drop(columns=\"group\").rename(columns={\"group2\": \"group\"})\nprint(\"running speed, Sham (11) against Stroke (9):\")\nprint(h.rm_anova(x2, \"mean_speed\").round(4).to_string())\nt_sp, _ = between_table(x2, \"mean_speed\", \"group\", [\"Sham\", \"Stroke\"])\nprint(t_sp.round(4).to_string(index=False))\nprint(\"licks per trial, three groups:\")\nprint(h.rm_anova(pm, \"licks_per_trial\").round(4).to_string())\nt_lk, ph_lk = between_table(pm, \"licks_per_trial\", \"group\", h.GROUP_ORDER)\nprint(t_lk.round(4).to_string(index=False))\nprint(\"within-group phase comparisons of licks per trial (paired, Bonferroni over 3):\")\nprint(ph_lk[ph_lk.test == \"paired_bonferroni_within_group\"].round(4).to_string(index=False))\nsig = pd.concat([t_sp, t_lk])\nprint(\"between-group comparisons with p < 0.05: Tukey (all cells) %d, Tukey (within phase) %d, Bonferroni %d\" % (\n    (sig.tukey_all < 0.05).sum(), (sig.tukey_phase < 0.05).sum(), (sig.bonferroni < 0.05).sum()))\n\"\"\", tags=[\"claim:figs2-no-licking-speed-change\"])\n\nmd(r\"\"\"\n**Result: ...**\n\"\"\")\n\nmd(r\"\"\"\n## Place cells and neural coding\n\nPlace cells per session follow the Methods (5-cm bins over running frames, Gaussian smoothing of\n5 cm, fields above 25% of max minus baseline, at least 15 cm, 6 times the dF/F outside, transients\nof 3 sigma for 0.5 s during 20% of the time in the field, p_pf <= 0.05 from 1000 shuffles of\n50-frame pieces). The code's parameters (4 sigma, 7 times, boxcar smoothing, summed transient\ndF/F) are a variant.\n\"\"\")\n\ncode(r\"\"\"\nprint(\"place cells per session (Methods): median %.1f%% of cells, range %.1f to %.1f%%; sessions without any: %d\" % (\n    df.pc_ratio.median(), df.pc_ratio.min(), df.pc_ratio.max(), (df.n_pc == 0).sum()))\nprint(\"place cells per session (code parameters): median %.1f%%\" % df.pc_ratio_code.median())\nprint(\"cells passing the field criteria before the shuffles: median %d per session\" % df.n_candidates.median())\nprint(h.per_mouse_phase(df, [\"pc_ratio\", \"pc_ratio_code\", \"stab_all\", \"stab_pc\"]).groupby([\"group\", \"phase\"]).mean(numeric_only=True).drop(columns=\"mouse\").round(3).to_string())\n\"\"\", tags=[\"sanity\"])\n\nmd(r\"\"\"\n### Seed dependence of the place cells and the decoder chance\n\nThe shuffles are run under the claims' seeds for all sessions. For six sessions (the last healthy\nsession of mice 33, 41, 85, 89, 108 and 116) the place cell classification and the decoder chance\nare repeated with the seeds plus 1000, 2000, 3000 and 4000. A full re-run under each seed would\ntake about two hours, so the check is on this subset.\n\"\"\")\n\ncode(r\"\"\"\nsub = last_h[last_h.mouse.isin([33, 41, 85, 89, 108, 116])]\nrows = []\nfor m, a in zip(sub.mouse, sub.asset_id):\n    f = h.open_nwb(a)\n    beh = h.rescale_position(h.load_behavior(f))\n    F = f[\"processing/ophys/DfOverF/RoiResponseSeries/data\"][:].astype(np.float32)\n    f.close()\n    fb = h.frame_behavior(beh)\n    tm = h.trial_maps(F, fb)\n    stab = h.within_session_stability(tm)\n    for k in range(5):\n        sp = seed_of(\"fig1g-performance-neural-correlations\") + 1000 * k\n        sd = seed_of(\"fig3d-decoder-healthy-above-chance\") + 1000 * k\n        pc = h.classify_place_cells(F, fb, beh[\"rate\"], h.session_rng(sp, a), variants=(h.PC_MAIN,))\n        dec = h.within_session_decoder(F, fb, tm, stab, beh[\"rate\"], h.session_rng(sd, a))\n        rows.append(dict(mouse=m, seed_offset=1000 * k, n_pc=int(pc[\"methods\"][\"is_pc\"].sum()),\n                         chance_acc=100 * dec[\"dec_chance_acc\"], chance_sens=100 * dec[\"dec_chance_sens\"], acc=100 * dec[\"dec_acc\"]))\nseeds = pd.DataFrame(rows)\nprint(seeds.pivot(index=\"mouse\", columns=\"seed_offset\", values=\"n_pc\").to_string())\nprint(seeds.groupby(\"seed_offset\")[[\"chance_acc\", \"chance_sens\", \"acc\"]].mean().round(3).to_string())\n\"\"\")\n\nmd(r\"\"\"\n### fig1g-performance-neural-correlations\n\n> After microstrokes, mice with poor task performance have lower mean firing rates of CA1\n> neurons, a lower place cell ratio and lower within-session stability; task performance\n> correlates positively with these three metrics.\n\nPer mouse and phase, mean SI performance against the place cell ratio and the mean within-session\nstability (all cells, reading a; place cells, reading b). The firing rate needs CASCADE spike\nprobabilities, which the dataset does not hold.\n\"\"\")\n\ncode(r\"\"\"\npm1 = h.per_mouse_phase(df, [\"si_perf\", \"pc_ratio\", \"pc_ratio_code\", \"stab_all\", \"stab_pc\"])\nrows = []\nfor p_ in h.PHASE_ORDER:\n    x = pm1[pm1.phase == p_]\n    for v in [\"pc_ratio\", \"stab_all\", \"stab_pc\", \"pc_ratio_code\"]:\n        rows.append(dict(phase=p_, metric=v, **h.pearson_ci(x.si_perf, x[v])))\ng1 = pd.DataFrame(rows)\nprint(g1.round(3).to_string(index=False))\nfor p_ in [\"early\", \"late\"]:\n    x = g1[g1.phase == p_].set_index(\"metric\")\n    for rd, st in [(\"a\", \"stab_all\"), (\"b\", \"stab_pc\")]:\n        ok = (x.loc[[\"pc_ratio\", st], \"lo\"] > 0).sum()\n        print(\"%s, reading %s: metrics with r > 0 and interval above 0: %d of 2 testable\" % (p_, rd, ok))\n\"\"\", tags=[\"claim:fig1g-performance-neural-correlations\"])\n\nmd(r\"\"\"\n**Result: ...**\n\"\"\")\n\nmd(r\"\"\"\n## Decoder\n\nThe within-session Bayesian decoder (Methods; code hheise_decoder.py): top 100 cells by\nwithin-session stability, dF/F, running frames, leave one trial out. Chance from decoding with\nthe bins of the training maps permuted (10 per held-out trial).\n\"\"\")\n\ncode(r\"\"\"\ndm = h.per_mouse_phase(df, [\"dec_acc\", \"dec_sens\", \"dec_chance_acc\", \"dec_chance_sens\"])\nfor c in [\"dec_acc\", \"dec_sens\", \"dec_chance_acc\", \"dec_chance_sens\"]:\n    dm[c] = 100 * dm[c]\nprint(\"empirical chance, mean over all sessions: accuracy %.2f%% (paper 1.25%%), sensitivity %.2f%% (paper 43.75%%)\" % (\n    100 * df.dec_chance_acc.mean(), 100 * df.dec_chance_sens.mean()))\nprint(\"expected sensitivity of a uniform random guess with the widened zones: %.2f%%\" % (100 * h.rz_bins_widened().mean()))\nprint(\"sessions with fewer than 100 cells (all cells used):\", int((df.dec_n_cells < 100).sum()))\nprint(dm.groupby([\"group\", \"phase\"])[[\"dec_acc\", \"dec_sens\"]].agg([\"mean\", \"std\", \"count\"]).round(2).to_string())\n\"\"\", tags=[\"sanity\"])\n\nmd(r\"\"\"\n### fig3d-decoder-healthy-above-chance\n\n> In the healthy condition, the within-session decoder predicts position and detects reward zones\n> above chance in all groups.\n\"\"\")\n\ncode(r\"\"\"\nhd = dm[dm.phase == \"healthy\"]\nrows = []\nfor g in h.GROUP_ORDER:\n    x = hd[hd.group == g]\n    for v, ch in [(\"dec_acc\", 1.25), (\"dec_sens\", 43.75)]:\n        t = stats.ttest_1samp(x[v], ch)\n        rows.append(dict(group=g, metric=v, n=len(x), mean=x[v].mean(), chance=ch, t=t.statistic,\n                         p_bonf=min(1, t.pvalue * 3), above=(x[v].mean() > ch) and t.pvalue * 3 < 0.05))\n    t = stats.ttest_1samp(x.dec_sens, x.dec_chance_sens.mean())\n    rows.append(dict(group=g, metric=\"dec_sens vs own chance\", n=len(x), mean=x.dec_sens.mean(),\n                     chance=x.dec_chance_sens.mean(), t=t.statistic, p_bonf=min(1, t.pvalue * 3),\n                     above=(x.dec_sens.mean() > x.dec_chance_sens.mean()) and t.pvalue * 3 < 0.05))\nprint(pd.DataFrame(rows).round(4).to_string(index=False))\n# per mouse: healthy sessions against chance (one-sample t-test over sessions)\npmh = []\nfor m, x in df[df.phase == \"healthy\"].groupby(\"mouse\"):\n    t = stats.ttest_1samp(100 * x.dec_acc, 1.25)\n    pmh.append(dict(mouse=m, group=h.GROUPS[m], acc=100 * x.dec_acc.mean(), n_sessions=len(x), p=t.pvalue))\npmh = pd.DataFrame(pmh)\nprint(pmh.round(4).to_string(index=False))\nexcl = pmh[(pmh.group == \"Recovery\") & ~((pmh.p < 0.05) & (pmh.acc > 1.25))].mouse.tolist()\nprint(\"Recovery mice not above chance in the healthy sessions:\", excl)\nlowest_rec = int(pmh[pmh.group == \"Recovery\"].sort_values(\"acc\").mouse.iloc[0])\nprint(\"Recovery mouse with the lowest healthy accuracy (variant exclusion):\", lowest_rec)\n\"\"\", tags=[\"claim:fig3d-decoder-healthy-above-chance\"])\n\nmd(r\"\"\"\n**Result: ...**\n\"\"\")\n\nmd(r\"\"\"\n### fig3de-decoder-early-loss\n\n> Early after stroke, decoder accuracy is lower in both stroke groups than in sham (Sham 23.8%,\n> Recovery 11.8%, No-Recovery 9.3%), and reward-zone sensitivity is lower in No-Recovery mice\n> (72.1% against 85.2%).\n\"\"\")\n\ncode(r\"\"\"\ndef decoder_tables(dmx, label):\n    print(\"==\", label, \"; mice per group:\", dmx.groupby(\"group\").mouse.nunique().to_dict())\n    vals = dmx.groupby([\"group\", \"phase\"])[[\"dec_acc\", \"dec_sens\"]].agg([\"mean\", \"std\"]).round(2)\n    print(vals.to_string())\n    out = {}\n    for v in [\"dec_acc\", \"dec_sens\"]:\n        print(v, \"two-way RM ANOVA:\")\n        print(h.rm_anova(dmx, v).round(4)[[\"Source\", \"F\", \"p-unc\"] + ([\"p-GG-corr\"] if \"p-GG-corr\" in h.rm_anova(dmx, v) else [])].to_string(index=False))\n        out[v] = h.posthoc(dmx, v)\n    return out\n\ndef show(ph, pairs):\n    rows = []\n    for a, b in pairs:\n        rows.append(dict(a=a, b=b, **{t: h.get_p(ph, a, b, t) for t in [\"tukey_all_cells\", \"tukey_within_phase\", \"bonferroni_between\", \"paired_bonferroni_within_group\"]}))\n    print(pd.DataFrame(rows).round(4).to_string(index=False))\n\nfor lab, dmx in [(\"all mice\", dm), (\"without mouse %d (variant)\" % lowest_rec, dm[dm.mouse != lowest_rec])] + \\\n                ([(\"without %s (not above chance)\" % excl, dm[~dm.mouse.isin(excl)])] if excl else []):\n    ph = decoder_tables(dmx, lab)\n    print(\"accuracy:\")\n    show(ph[\"dec_acc\"], [(\"Sham|early\", \"Recovery|early\"), (\"Sham|early\", \"No Recovery|early\")])\n    print(\"sensitivity:\")\n    show(ph[\"dec_sens\"], [(\"Sham|early\", \"Recovery|early\"), (\"Sham|early\", \"No Recovery|early\")])\n    print(\"Recovery late against early:\")\n    show(ph[\"dec_acc\"], [(\"Recovery|early\", \"Recovery|late\")])\n    show(ph[\"dec_sens\"], [(\"Recovery|early\", \"Recovery|late\")])\n\"\"\", tags=[\"claim:fig3de-decoder-early-loss\", \"claim:fig3de-decoder-recovery-late\"])\n\nmd(r\"\"\"\n**Result: ...**\n\"\"\")\n\nmd(r\"\"\"\n### fig3de-decoder-recovery-late\n\n> In Recovery mice, decoder accuracy and reward-zone sensitivity improve from the early to the\n> late phase (accuracy 21.2%, sensitivity 83.5% late).\n\nThe numbers are in the cell above (the Recovery late values and the Recovery late against early\ncomparisons).\n\"\"\")\n\nmd(r\"\"\"\n**Result: ...**\n\"\"\")\n\nmd(r\"\"\"\n## Pairwise activity\n\n### fig5b-mean-correlation-unchanged\n\n> The mean pairwise dF/F correlation over all neuron pairs does not differ between groups after\n> stroke.\n\"\"\")\n\ncode(r\"\"\"\npw = h.per_mouse_phase(df, [\"mean_r\", \"q95\", \"q95_spatial\"])\nprint(pw.groupby([\"group\", \"phase\"]).mean_r.agg([\"mean\", \"std\", \"count\"]).round(4).to_string())\nprint(h.rm_anova(pw, \"mean_r\").round(4).to_string(index=False))\nph5b = h.posthoc(pw, \"mean_r\")\nrows = []\nfor p_ in [\"early\", \"late\"]:\n    for a, b in [(\"Sham\", \"Recovery\"), (\"Sham\", \"No Recovery\"), (\"Recovery\", \"No Recovery\")]:\n        rows.append(dict(phase=p_, a=a, b=b, **{t: h.get_p(ph5b, f\"{a}|{p_}\", f\"{b}|{p_}\", t) for t in [\"tukey_all_cells\", \"tukey_within_phase\", \"bonferroni_between\"]}))\nt5b = pd.DataFrame(rows)\nprint(t5b.round(4).to_string(index=False))\nprint(\"comparisons with p < 0.05: Tukey all cells %d, Tukey within phase %d\" % ((t5b.tukey_all_cells < 0.05).sum(), (t5b.tukey_within_phase < 0.05).sum()))\n\"\"\", tags=[\"claim:fig5b-mean-correlation-unchanged\"])\n\nmd(r\"\"\"\n**Result: ...**\n\"\"\")\n\nmd(r\"\"\"\n### fig5c-synchronous-pairs-place-cells\n\n> In the healthy condition, the most synchronously active cell pairs are mostly place cells, and\n> the cumulative distributions of pairwise correlation for place cell and noncoding cell pairs\n> differ most at the 95th percentile.\n\nThe last three healthy sessions of each mouse, pairs pooled over sessions and mice.\n\"\"\")\n\ncode(r\"\"\"\nl3 = df[df.day <= 0].sort_values(\"day\").groupby(\"mouse\").tail(3)\nhp = sum(arrays[a][\"hist_pcpc\"] for a in l3.asset_id).astype(float)\nhn = sum(arrays[a][\"hist_ncnc\"] for a in l3.asset_id).astype(float)\nha = sum(arrays[a][\"hist_all\"] for a in l3.asset_id).astype(float)\ncp, cn, ca = np.cumsum(hp) / hp.sum(), np.cumsum(hn) / hn.sum(), np.cumsum(ha) / ha.sum()\nk = np.argmax(np.abs(cn - cp))\nprint(\"pairs: place cell pairs %d, noncoding pairs %d, all %d\" % (hp.sum(), hn.sum(), ha.sum()))\nprint(\"largest CDF gap %.3f at r = %.3f, which is the %.1fth percentile of all pairs; place cell CDF below there: %s\" % (\n    abs(cn[k] - cp[k]), h.R_EDGES[k + 1], 100 * ca[k], cp[k] < cn[k]))\ni95 = np.searchsorted(ca, 0.95)\nprint(\"at the 95th percentile of all pairs (r = %.3f) the gap is %.3f\" % (h.R_EDGES[i95 + 1], cn[i95] - cp[i95]))\nx = l3\nprint(\"reading (a): share of place cell pairs among the pairs above the session's 95th percentile, mean over sessions %.1f%% (range %.1f to %.1f)\" % (\n    100 * x.share_pcpc_of_above.mean(), 100 * x.share_pcpc_of_above.min(), 100 * x.share_pcpc_of_above.max()))\nprint(\"  share of place cell pairs among all pairs, mean over sessions %.2f%%\" % (100 * (x.n_pcpc / x.n_pairs).mean()))\nprint(\"reading (b): fraction of place cell pairs above the percentile %.1f%%, of noncoding pairs %.2f%% (mean over sessions; chance 5%%)\" % (\n    100 * x.frac_pcpc_above.mean(), 100 * x.frac_ncnc_above.mean()))\nprint(\"  per mouse:\", x.groupby(\"mouse\")[[\"frac_pcpc_above\", \"frac_ncnc_above\"]].mean().mul(100).round(1).to_dict(\"index\"))\n\"\"\", tags=[\"claim:fig5c-synchronous-pairs-place-cells\"])\n\nmd(r\"\"\"\n**Result: ...**\n\"\"\")\n\nmd(r\"\"\"\n### fig5d-synchronous-place-cell-pairs\n\n> Early after stroke, No-Recovery mice have a smaller share of place cell pairs among the highly\n> correlated pairs than sham mice (8.3% against 18.4%), while Recovery mice increase it from early\n> to late (15.9% to 24.5%).\n\nPercentage of place cell pairs above the session's 95th percentile, per mouse and phase, healthy\nas the mean of the last three healthy sessions (figure-5cd.py). Phase cuts: the code's (early days\n1 to 6) and the Methods'. Variants: the share of place cell pairs among the pairs above the\npercentile; place cells with the code's parameters. Values are mean and SEM.\n\"\"\")\n\ncode(r\"\"\"\ndef fig5_table(col, phase_col, scale=100, drop=()):\n    d5 = df[~df.mouse.isin(drop)].copy()\n    d5[\"val\"] = scale * d5[col]\n    hh = d5[d5.day <= 0].sort_values(\"day\").groupby(\"mouse\").tail(3)\n    post = d5[d5.day > 0]\n    a = hh.groupby([\"mouse\", \"group\"]).val.mean().reset_index().assign(phase=\"healthy\")\n    b = post.groupby([\"mouse\", \"group\", phase_col]).val.mean().reset_index().rename(columns={phase_col: \"phase\"})\n    return pd.concat([a, b])\n\ndef fig5_report(t, pairs, label):\n    s = t.groupby([\"group\", \"phase\"]).val.agg([\"mean\", \"sem\", \"count\"])\n    ph = h.posthoc(t, \"val\")\n    rows = [dict(a=a, b=b, **{k: h.get_p(ph, a, b, k) for k in [\"tukey_all_cells\", \"tukey_within_phase\", \"bonferroni_between\", \"paired_bonferroni_within_group\"]}) for a, b in pairs]\n    print(\"==\", label)\n    print(s.round(2).unstack(0).to_string())\n    print(pd.DataFrame(rows).round(4).to_string(index=False))\n    return s, pd.DataFrame(rows)\n\npairs5d = [(\"Sham|early\", \"No Recovery|early\"), (\"Recovery|early\", \"Recovery|late\")]\nres5d = {}\nfor col, lab in [(\"frac_pcpc_above\", \"fraction of PC-PC pairs above\"), (\"share_pcpc_of_above\", \"share of PC-PC among pairs above\"),\n                 (\"code_frac_pcpc_above\", \"fraction above, code's place cells\")]:\n    for pc_ in [\"phase_code5\", \"phase\"]:\n        res5d[(col, pc_)] = fig5_report(fig5_table(col, pc_), pairs5d, f\"{lab}, phase cut {pc_}\")\n\"\"\", tags=[\"claim:fig5d-synchronous-place-cell-pairs\"])\n\nmd(r\"\"\"\n**Result: ...**\n\"\"\")\n\nmd(r\"\"\"\n### figs5b-noncoding-synchronous-pairs\n\n> Among highly correlated pairs, the share of noncoding pairs is higher in No-Recovery mice than in\n> sham mice both early (4.9% against 4.4%) and late (4.8% against 4.3%) after stroke.\n\"\"\")\n\ncode(r\"\"\"\npairs5b = [(\"Sham|early\", \"No Recovery|early\"), (\"Sham|late\", \"No Recovery|late\"), (\"Sham|early\", \"Recovery|early\")]\nres5b = {}\nfor drop in [(), (63,)]:\n    for pc_ in [\"phase_code5\", \"phase\"]:\n        res5b[(drop, pc_)] = fig5_report(fig5_table(\"frac_ncnc_above\", pc_, drop=drop), pairs5b,\n                                         f\"fraction of NC-NC pairs above, phase cut {pc_}, without {drop}\")\n\"\"\", tags=[\"claim:figs5b-noncoding-synchronous-pairs\"])\n\nmd(r\"\"\"\n**Result: ...**\n\"\"\")\n\nmd(r\"\"\"\n### fig5e-spatial-synchrony-decline\n\n> The spatial correlation among highly correlated neurons declines in No-Recovery mice early\n> after stroke.\n\nPer session, the 95th percentile of the correlations between the spatial maps of all pairs of\nimaged cells, averaged per mouse and Methods phase.\n\"\"\")\n\ncode(r\"\"\"\nprint(pw.groupby([\"group\", \"phase\"]).q95_spatial.agg([\"mean\", \"std\", \"count\"]).round(4).unstack(0).to_string())\nprint(h.rm_anova(pw, \"q95_spatial\").round(4).to_string(index=False))\nph5e = h.posthoc(pw, \"q95_spatial\")\nshow(ph5e, [(\"No Recovery|healthy\", \"No Recovery|early\"), (\"Sham|early\", \"No Recovery|early\"),\n            (\"Recovery|healthy\", \"Recovery|early\"), (\"Recovery|early\", \"Recovery|late\")])\nt = fig5_table(\"q95_spatial\", \"phase_code5\", scale=1)\nfig5_report(t, [(\"No Recovery|healthy\", \"No Recovery|early\"), (\"Sham|early\", \"No Recovery|early\")],\n            \"variant: healthy as the last three sessions, code phase cut\")\n\"\"\", tags=[\"claim:fig5e-spatial-synchrony-decline\"])\n\nmd(r\"\"\"\n**Result: ...**\n\"\"\")\n\nmd(r\"\"\"\n### fig5g-sham-reward-zones\n\n> In healthy sham mice, highly correlated place cells have more place fields in the reward zones\n> than far from them (44.5% against 24.6%).\n\nPlace fields (centre of mass) of the place cells in place cell pairs above the session's 95th\npercentile of dF/F correlation, as percent of those fields in, close to and far from a reward\nzone; readings of \"close\": (a) within 20 cm of a zone border, (b) within 40 cm, (c) the nearer\nhalf of the non-zone bins; variant: pairs of high spatial correlation (reading a). Per session,\nthen per mouse and Methods phase; sessions without such fields are left out. Comparisons of\nlocations within a group and phase: Tukey-Kramer over the three locations; mean and SEM.\n\"\"\")\n\ncode(r\"\"\"\ndef fields_table(prefix):\n    rows = []\n    for _, r in df.iterrows():\n        n = sum(r[f\"{prefix}_{k}\"] for k in [\"in\", \"close\", \"far\"])\n        if n == 0:\n            continue\n        for k in [\"in\", \"close\", \"far\"]:\n            rows.append(dict(mouse=r.mouse, group=r.group, phase=r.phase, loc=k, pct=100 * r[f\"{prefix}_{k}\"] / n))\n    t = pd.DataFrame(rows).groupby([\"mouse\", \"group\", \"phase\", \"loc\"]).pct.mean().reset_index()\n    return t\n\ndef loc_tests(t, g, p_):\n    x = t[(t.group == g) & (t.phase == p_)]\n    tk = pairwise_tukeyhsd(x.pct, x[\"loc\"])\n    tab = pd.DataFrame(tk._results_table.data[1:], columns=tk._results_table.data[0])\n    return x.groupby(\"loc\").pct.agg([\"mean\", \"sem\", \"count\"]), tab[[\"group1\", \"group2\", \"meandiff\", \"p-adj\"]]\n\nft = {}\nfor prefix, lab in [(\"fld_c20\", \"reading a, close within 20 cm\"), (\"fld_c40\", \"reading b, within 40 cm\"),\n                    (\"fld_half\", \"reading c, nearer half\"), (\"fldsp_c20\", \"variant: pairs of high spatial correlation, 20 cm\")]:\n    ft[prefix] = t = fields_table(prefix)\n    s, tab = loc_tests(t, \"Sham\", \"healthy\")\n    print(\"==\", lab, \": Sham healthy\")\n    print(s.round(2).to_string())\n    print(tab.round(4).to_string(index=False))\nprint(\"sessions without highly correlated place cell fields:\", int((df.n_fields_sync == 0).sum()), \"of\", len(df))\n\"\"\", tags=[\"claim:fig5g-sham-reward-zones\"])\n\nmd(r\"\"\"\n**Result: ...**\n\"\"\")\n\nmd(r\"\"\"\n### fig5g-recovery-close-fields\n\n> Late after stroke, highly correlated place cells of Recovery mice concentrate their place fields\n> close to reward zones (58.8% against 25.2% in and 16.1% far), unlike sham and No-Recovery mice.\n\"\"\")\n\ncode(r\"\"\"\nfor prefix in [\"fld_c20\", \"fld_c40\", \"fld_half\", \"fldsp_c20\"]:\n    t = ft[prefix]\n    print(\"=====\", prefix)\n    for g in h.GROUP_ORDER:\n        s, tab = loc_tests(t, g, \"late\")\n        print(\"--\", g, \"late\")\n        print(s.round(2).to_string())\n        print(tab.round(4).to_string(index=False))\n    x = t[(t.phase == \"late\") & (t[\"loc\"] == \"close\")]\n    tk = pairwise_tukeyhsd(x.pct, x.group)\n    tab = pd.DataFrame(tk._results_table.data[1:], columns=tk._results_table.data[0])\n    print(\"close fields late, between groups (Tukey):\")\n    print(tab[[\"group1\", \"group2\", \"meandiff\", \"p-adj\"]].round(4).to_string(index=False))\n\"\"\", tags=[\"claim:fig5g-recovery-close-fields\"])\n\nmd(r\"\"\"\n**Result: ...**\n\"\"\")\n\nmd(r\"\"\"\n### figs5a-distance-synchrony\n\n> Highly synchronous neurons are not located physically closer to each other; the correlation\n> between pairwise distance and dF/F correlation is near zero (r = -0.04).\n\nReading (b): each pair in each session one point, pooled over all sessions of the 20 mice\n(Pearson r from summed moments). Reading (a), r averaged over a pair's sessions, needs cells\nmatched across sessions, which the dataset lacks.\n\"\"\")\n\ncode(r\"\"\"\nS = df[[\"dist_n\", \"dist_sx\", \"dist_sy\", \"dist_sxx\", \"dist_syy\", \"dist_sxy\"]].sum()\nn = S.dist_n\ncov = S.dist_sxy / n - (S.dist_sx / n) * (S.dist_sy / n)\nr_pool = cov / np.sqrt((S.dist_sxx / n - (S.dist_sx / n) ** 2) * (S.dist_syy / n - (S.dist_sy / n) ** 2))\nprint(\"pairs (pair x session): %d; pooled Pearson r = %.4f\" % (n, r_pool))\nprint(\"mean pair distance %.1f um\" % (S.dist_sx / n))\npr = df.groupby(\"mouse\").dist_r.mean()\nprint(\"per mouse, mean of session r: %.3f to %.3f; median %.3f\" % (pr.min(), pr.max(), pr.median()))\nprint(\"per session r: %.3f to %.3f\" % (df.dist_r.min(), df.dist_r.max()))\n\"\"\", tags=[\"claim:figs5a-distance-synchrony\"])\n\nmd(r\"\"\"\n**Result: ...**\n\"\"\")\n\nmd(r\"\"\"\n## Summary\n\n...\n\"\"\")\n\nnb = nbf.v4.new_notebook()\nnb.cells = cells\nnb.metadata[\"kernelspec\"] = {\"display_name\": \"Python 3\", \"language\": \"python\", \"name\": \"python3\"}\nnbf.write(nb, sys.argv[1])\n"
}
```

```
File created successfully at: /tmp/claude-1001/build_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && pip list 2>/dev/null | grep -i -E "^nbformat|nbclient|ipykernel" ; uv pip install -q nbformat nbclient ipykernel 2>&1 | tail -1; python build_nb.py entries/heiser-2025/reproduce_heiser_2025.ipynb && cat > devrun.py <<'EOF'
import nbformat, pickle, sys, os, io, contextlib, traceback, time
os.chdir('entries/heiser-2025'); sys.path.insert(0, '.')
nb = nbformat.read('reproduce_heiser_2025.ipynb', 4)
g = {}
start = int(sys.argv[1]) if len(sys.argv) > 1 else 0
skip = sys.argv[2].split(',') if len(sys.argv) > 2 else []
state_file = '/tmp/claude-1001/devstate.pkl'
ci = 0
for i, c in enumerate(nb.cells):
    if c.cell_type != 'code': continue
    ci += 1
    src = c.source
    if 'process' in c.metadata.get('tags', []):
        src = """import pickle
sessions = h.list_sessions()
ses, results = pickle.load(open('/tmp/claude-1001/full2.pkl','rb'))
for r in results:
    r.setdefault('pos_max_raw', r.get('pos_max')); r.setdefault('nan_timestamps', 0); r.setdefault('pos_rescaled', False)
"""
    if any(s and s in src for s in skip):
        print(f'--- cell {ci} skipped'); continue
    print(f'--- cell {ci} tags={c.metadata.get("tags")}')
    t = time.time()
    try:
        exec(src, g)
    except Exception:
        traceback.print_exc(); break
    print(f'[{time.time()-t:.1f}s]')
EOF
python devrun.py 0 "def clock_check,sub = last_h" 2>&1 | tail -150
```

```
nbformat                  5.11.1
  phase    a      b  mean_a  mean_b  tukey_all  tukey_phase  bonferroni
healthy Sham Stroke  5.1752  7.8917     0.0471       0.0524         NaN
  early Sham Stroke  3.6719  3.8773     0.9999       0.6834         NaN
   late Sham Stroke  4.8110  5.4907     0.9752       0.3667         NaN
licks per trial, three groups:
        Source         SS  DF1  DF2         MS        F   p_unc  p_GG_corr     np2     eps sphericity  W_spher  p_spher
0        group    30.1864    2   17    15.0932   0.0147  0.9854        NaN  0.0017     NaN        NaN      NaN      NaN
1        phase  6817.7772    2   34  3408.8886  13.9395  0.0000     0.0001  0.4505  0.8732       True   0.8548    0.285
2  Interaction  1465.1276    4   34   366.2819   1.4978  0.2247     0.2319  0.1498  0.8732       True   0.8548    0.285
  phase        a           b  mean_a  mean_b  tukey_all  tukey_phase  bonferroni
healthy     Sham    Recovery 75.0935 65.5444     0.9968       0.6974         1.0
healthy     Sham No Recovery 75.0935 70.8195     1.0000       0.9391         1.0
healthy Recovery No Recovery 65.5444 70.8195     1.0000       0.9301         1.0
  early     Sham    Recovery 44.8950 42.6110     1.0000       0.9837         1.0
  early     Sham No Recovery 44.8950 52.1655     0.9997       0.8682         1.0
  early Recovery No Recovery 42.6110 52.1655     0.9993       0.8316         1.0
   late     Sham    Recovery 55.7456 71.9705     0.9149       0.3536         1.0
   late     Sham No Recovery 55.7456 56.8747     1.0000       0.9954         1.0
   late Recovery No Recovery 71.9705 56.8747     0.9842       0.5497         1.0
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
p='build_nb.py'; s=open(p).read()
old='''        print(h.rm_anova(dmx, v).round(4)[["Source", "F", "p-unc"] + (["p-GG-corr"] if "p-GG-corr" in h.rm_anova(dmx, v) else [])].to_string(index=False))'''
new='''        aov = h.rm_anova(dmx, v)
        print(aov[[c for c in ["Source", "DF1", "DF2", "F", "p_unc", "p_GG_corr", "eps"] if c in aov]].round(4).to_string(index=False))'''
assert old in s; s=s.replace(old,new); open(p,'w').write(s)
EOF
python build_nb.py entries/heiser-2025/reproduce_heiser_2025.ipynb && python devrun.py 0 "def clock_check,sub = last_h" 2>&1 | sed -n '/cell 22 /,$p' | head -400
```

```
--- cell 22 tags=['claim:fig3de-decoder-early-loss', 'claim:fig3de-decoder-recovery-late']
== all mice ; mice per group: {'No Recovery': 4, 'Recovery': 5, 'Sham': 11}
                    dec_acc        dec_sens      
                       mean    std     mean   std
group       phase                                
No Recovery early     11.38   4.98    75.94  7.27
            healthy   26.59   3.84    87.20  1.42
            late      14.99   6.56    77.74  6.49
Recovery    early     12.40   5.12    78.60  8.37
            healthy   16.42  10.25    80.00  9.21
            late      22.25   7.66    88.15  4.31
Sham        early     25.97   8.51    88.08  4.62
            healthy   27.53   9.80    89.06  3.57
            late      26.54   9.66    87.80  5.47
dec_acc two-way RM ANOVA:
     Source  DF1  DF2      F  p_unc  p_GG_corr    eps
      group    2   17 3.5954 0.0499        NaN    NaN
      phase    2   34 8.1726 0.0013     0.0029 0.8025
Interaction    4   34 8.1567 0.0001     0.0004 0.8025
dec_sens two-way RM ANOVA:
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . dev/bin/activate && python devrun.py 0 "def clock_check,sub = last_h" > dev_out.txt 2>&1; sed -n '1,/cell 17 /p' dev_out.txt | head -230; sed -n '/fldsp_c20$/,$p' dev_out.txt | tail -45
```

```
Sat Dec 12 06:52:13 UTC 2026
--- cell 1 tags=None
[0.9s]
--- cell 2 tags=['process']
[0.4s]
--- cell 3 tags=None
sessions with NaN timestamps, left out: [{'mouse': 115, 'date': '2022-08-21', 'day': 12}]
sessions used 294
[0.0s]
--- cell 4 tags=['sanity']
subjects in the dataset: 21 ; in Table S2: 20 ; in the dataset but not in Table S2: [121] ; in Table S2 but not in the dataset: []
      group  mouse  sessions  table_s2_sessions
No Recovery     41        12                 12
No Recovery     63        14                 14
No Recovery     69        14                 15
No Recovery    110        14                 15
   Recovery     85        16                 16
   Recovery     86        16                 16
   Recovery     89        19                 19
   Recovery     90        16                 16
[... 239 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' 2>&1 | grep -v Warn
import pickle, numpy as np, pandas as pd, sys
sys.path.insert(0, 'entries/heiser-2025')
import heiser2025 as h
s,r=pickle.load(open('full2.pkl','rb'))
df=pd.DataFrame([{k:v for k,v in x.items() if not isinstance(v,np.ndarray)} for x in r]); df=s[['mouse','date','asset_id']].merge(df,on='asset_id')
b=df[(df.dff_max>50)|(df.dff_min<-20)][['mouse','date','day','n_cells','dff_min','dff_max','n_pc','pc_ratio','mean_r']]
print(b.to_string()); print(df.dff_max.describe())
a=b.asset_id if 'asset_id' in b else df.loc[b.index,'asset_id']
f=h.open_nwb(df.loc[b.index[0],'asset_id']); F=f['processing/ophys/DfOverF/RoiResponseSeries/data'][:]
mx=np.abs(F).max(axis=0); print('cells with |dF/F|>50:', (mx>50).sum(), 'of', F.shape[1], np.sort(mx)[-5:])
EOF
```

```
mouse        date  day  n_cells        dff_min        dff_max  n_pc   pc_ratio    mean_r
21     41  2020-09-11   17    952.0   -1045.110596     356.622833   9.0   0.945378  0.007203
69     85  2021-07-08   -8    537.0 -548123.500000  156536.718750  23.0   4.283054  0.016879
71     85  2021-07-10   -6    653.0  -75581.546875  139782.812500  66.0  10.107198  0.006992
84     85  2021-08-11   26    444.0  -18344.630859     778.286255  58.0  13.063063  0.039857
count       294.000000
mean       1020.516876
std       12217.811323
min           0.145311
25%           7.581005
50%           9.159058
75%          10.401125
max      156536.718750
Name: dff_max, dtype: float64
cells with |dF/F|>50: 1 of 952 [   8.422923     8.609993     8.617455     9.0249405 1045.1106   ]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/heiser-2025 && python - <<'EOF'
p='heiser2025.py'; s=open(p).read()
old='''    if out["nan_timestamps"]:
        f.close()'''
new='''    if out["nan_timestamps"]:
        out["n_cells"] = f["processing/ophys/DfOverF/RoiResponseSeries/data"].shape[1]
        f.close()'''
assert old in s; s=s.replace(old,new)
old='''    groups = [g for g in GROUP_ORDER if g in set(d[between])]'''
new='''    groups = [g for g in GROUP_ORDER if g in set(d[between])] + sorted(set(d[between]) - set(GROUP_ORDER))'''
assert old in s; s=s.replace(old,new)
open(p,'w').write(s)
EOF
cd $TMPDIR && python - <<'EOF'
p='build_nb.py'; s=open(p).read()
old='''code(r"""
# Mouse 121 is in the dataset but not in the paper'''
new='''code(r"""
# A few ROIs have dF/F values of thousands to hundreds of thousands.
ext = allses[(allses.dff_max > 50) | (allses.dff_min < -50)]
print(ext[["mouse", "date", "day", "n_cells", "dff_min", "dff_max"]].round(1).to_string(index=False))
f = h.open_nwb(ext.asset_id.iloc[0])
F = f["processing/ophys/DfOverF/RoiResponseSeries/data"][:]
f.close()
mx = np.abs(F).max(axis=0)
print("first of these sessions: ROIs with |dF/F| > 50: %d of %d; largest |dF/F| per ROI: %s" % ((mx > 50).sum(), F.shape[1], np.sort(mx)[-3:].round(1)))
print("all sessions: median of the per-session maximum dF/F %.1f" % allses.dff_max.median())
""", tags=["finding-extreme-dff"])

code(r"""
# Mouse 121 is in the dataset but not in the paper'''
assert old in s; s=s.replace(old,new); open(p,'w').write(s)
EOF
cd $TMPDIR && . dev/bin/activate && python build_nb.py entries/heiser-2025/reproduce_heiser_2025.ipynb && date -u && python devrun.py 0 "" > dev_out2.txt 2>&1; date -u; grep -n -A30 "cell 8 \|cell 19 \|cell 17 " dev_out2.txt | head -90; grep -n "Traceback" -A12 dev_out2.txt | head -30
```

```
Sat Dec 12 06:53:05 UTC 2026
Sat Dec 12 06:59:49 UTC 2026
69:--- cell 8 tags=['sanity']
70- mouse  stab_true  licks_rz_true  stab_shifted  licks_rz_shifted
71-    33      0.473         84.931         0.165            69.702
72-    41      0.823         97.050         0.131            51.770
73-    69      0.498         65.342         0.148            56.623
74-    89      0.382         96.926         0.123            79.928
75-    83      0.630         87.580         0.238            63.653
76-    85      0.113         90.463        -0.012            75.316
77-    86      0.337         91.681         0.043            82.363
78-    63      1.202         97.322         0.313            57.213
79-    90      0.711         95.018         0.123            70.480
80-    91      0.805         90.666         0.025            80.121
81-    93      0.522         84.653         0.076            80.363
82-   108      1.142         97.885         0.215            40.937
83-    95      0.950         94.036         0.257            32.741
84-   110      0.411         92.271         0.013            69.887
85-   111      0.768         98.158         0.146            83.421
86-   113      0.920         99.607         0.229            63.127
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p='build_nb.py'; s=open(p).read()
old='''lowest_rec = int(pmh[pmh.group == "Recovery"].sort_values("acc").mouse.iloc[0])
print("Recovery mouse with the lowest healthy accuracy (variant exclusion):", lowest_rec)'''
new='''lowest_rec = int(pmh[pmh.group == "Recovery"].sort_values("acc").mouse.iloc[0])
print("Recovery mouse with the lowest healthy accuracy (variant exclusion):", lowest_rec)
x = hd[(hd.group == "Recovery") & (hd.mouse != lowest_rec)]
for v, ch in [("dec_acc", 1.25), ("dec_sens", 43.75)]:
    t = stats.ttest_1samp(x[v], ch)
    print("Recovery without mouse %d: %s mean %.2f, t = %.2f, p = %.4f uncorrected, %.4f Bonferroni over 3 groups" % (
        lowest_rec, v, x[v].mean(), t.statistic, t.pvalue, min(1, 3 * t.pvalue)))
x = hd[hd.group == "Recovery"]
t = stats.ttest_1samp(x.dec_acc, 1.25)
print("Recovery, all five mice: accuracy p = %.4f uncorrected" % t.pvalue)'''
assert old in s; s=s.replace(old,new); open(p,'w').write(s)
EOF
. dev/bin/activate && python build_nb.py entries/heiser-2025/reproduce_heiser_2025.ipynb && python devrun.py 0 "def clock_check,sub = last_h" > dev_out3.txt 2>&1; grep -A4 "variant exclusion" dev_out3.txt; grep Traceback dev_out3.txt; date -u
```

```
Recovery mouse with the lowest healthy accuracy (variant exclusion): 89
Recovery without mouse 89: dec_acc mean 19.28, t = 3.90, p = 0.0300 uncorrected, 0.0900 Bonferroni over 3 groups
Recovery without mouse 89: dec_sens mean 83.35, t = 12.78, p = 0.0010 uncorrected, 0.0031 Bonferroni over 3 groups
Recovery, all five mice: accuracy p = 0.0296 uncorrected
[0.0s]
Sat Dec 12 07:01:14 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > results_text.py <<'EOF'
RESULTS = [
# fig3a-outcome-groups
"""**Result: partially reproduced.** The 75% rule on the Methods phase means gives 4 No-Recovery
(41, 63, 69, 110) and 5 Recovery mice (85, 86, 89, 90, 113), the groups of Table S2, and the
code's early mean without day 1 gives the same. One mouse differs: mouse 108, an injected mouse
in the Sham group of Table S2, has 77.5% early and 69.7% late, a deficit in the late phase only,
which no group of the rule covers (the code's own values for it, 0.775 and 0.697, agree). All 9
stroke mice are below 75% around day 3. The relative performance computed here matches the
code's per-mouse values (r = 1.000 early, 0.999 late). The sphere-count condition for pooling
cannot be checked (figs1c-sphere-counts is blocked).""",
# fig3a-performance-time-course
"""**Result: reproduced.** The group by time interaction of relative performance over the 12
aligned time points is F(22, 183) = 6.16, p = 4e-13 (the paper: F(22, 180) = 5.38). On day 3 both
stroke groups are below Sham (Tukey p = 0.0001 for No-Recovery, 0.0003 for Recovery); Recovery
and No-Recovery do not differ then (p = 0.52).""",
# fig1e
"""**Result: reproduced.** In the healthy sessions 88.8% of licks fall in reward zones (mean of
the 20 mice), and all 20 mice are above 60% (lowest 69.1%, mouse 93). The six anticipatory lickers
average 84.3%.""",
# figs2
"""**Result: reproduced, resting on the choice of post-hoc test.** No between-group comparison of
licks per trial reaches p < 0.05 in any phase under any of the three tests (smallest p = 0.35).
For running speed, stroke mice ran faster than sham mice before surgery (7.9 against 5.2 cm/s);
this comparison has p = 0.047 under Tukey over all group and phase cells, 0.052 under Tukey within
the phase and 0.157 under Bonferroni. After surgery no comparison reaches p < 0.05 (smallest
0.37). The within-group drop of licks from healthy to early in Sham (p = 0.0005) and the rise
from early to late in Recovery (p = 0.002) that Table S1 lists are present; the Recovery healthy
to early drop is not significant here (p = 0.070).""",
# fig1g
"""**Result: partially reproduced.** Early after stroke, task performance correlates with the
place cell ratio (r = 0.71, 95% CI 0.40 to 0.88) and with within-session stability (all cells r =
0.82, CI 0.59 to 0.93; place cells r = 0.53, CI 0.11 to 0.79), across the 20 mice. Late after
stroke only the place cell ratio does (r = 0.57, CI 0.18 to 0.81; stability CI includes 0). The
third metric, the mean firing rate, needs CASCADE spike probabilities, which the dataset does not
hold, so two of the three correlations could be tested and both hold.""",
# fig3d
"""**Result: partially reproduced.** Healthy decoder accuracy is above the 1.25% chance in Sham
(27.5%, Bonferroni p < 0.001) and No-Recovery mice (26.6%, p = 0.003), and reward-zone
sensitivity is above 43.75% in all three groups (p <= 0.003). Recovery accuracy (16.4%) is not
significant after Bonferroni over the three groups (p = 0.089; uncorrected 0.030), as it varies
from 5.0% (mouse 89) to 32.4% (mouse 113). Every one of the 20 mice is above chance over its own
healthy sessions (largest p = 0.0035), so no mouse is excluded; leaving out mouse 89, the lowest,
gives Recovery accuracy 19.3%, p = 0.090 after Bonferroni. The empirical chance of this decoder is
1.25% for accuracy, as in the paper, and 53.0% for sensitivity, against the paper's 43.75%; with
reward zones widened by one bin, 52.5% of the bins count as a zone, so the sensitivity chance
follows from the zone definition, which the paper's chance value does not match.""",
# fig3de-early-loss
"""**Result: partially reproduced, resting on the Tukey family.** Early after stroke the
accuracy is 26.0% in Sham, 12.4% in Recovery and 11.4% in No-Recovery, and the sensitivity 88.1%,
78.6% and 75.9%; two of the six values are within tolerance (Sham and Recovery accuracy). With
Tukey comparisons between groups within the phase, all three comparisons hold (accuracy, Sham
against Recovery p = 0.008, against No-Recovery p = 0.009; sensitivity, Sham against No-Recovery p
= 0.010). With Tukey over all group and phase cells only the sensitivity comparison does (p =
0.015; accuracy p = 0.093 and 0.097). Leaving out mouse 89 gives the same pattern (within-phase
Tukey p = 0.036, 0.008 and 0.007).""",
# fig3de-recovery-late
"""**Result: partially reproduced, resting on the choice of comparison.** Late after stroke,
Recovery mice reach 22.3% accuracy (within tolerance) and 88.2% sensitivity (outside 83.5 +- 1.9).
Accuracy rises from early (12.4%) to late in a paired test with Bonferroni over three phase pairs
(p = 0.019), not under Tukey over all cells (p = 0.65). Sensitivity rises from 78.6% to 88.2% but
not significantly (paired p = 0.072, Tukey p = 0.18).""",
# fig5b
"""**Result: reproduced.** The mean pairwise dF/F correlation is 0.003 to 0.015 in all groups and
phases, and no between-group comparison in the early or late phase reaches p < 0.05 under either
Tukey reading (smallest p = 0.067, Recovery against No-Recovery late, within-phase Tukey).""",
# fig5c
"""**Result: partially reproduced.** Place cell pairs are overrepresented among the highly
correlated pairs: 21.3% of place cell pairs are above the session's 95th percentile against 4.4%
of noncoding pairs (reading b). Place cell pairs are only 3.5% of the pairs above the percentile
(reading a), as they are 0.9% of all pairs. The two CDFs differ most at r = 0.045, the 87.6th
percentile of all pairs, not at the 95th, where the gap is 0.166 against a maximum of 0.201; the
place cell CDF lies below.""",
# fig5d
"""**Result: not reproduced.** With the code's phase cut, the percentage of place cell pairs above
the 95th percentile is 19.7% in Sham and 12.0% in No-Recovery early, and 14.7% early and 25.5%
late in Recovery; three of four values are within tolerance (No-Recovery early is outside 8.3 +-
2.3). Neither comparison holds: Sham against No-Recovery early p = 0.29 (within-phase Tukey), and
Recovery early against late p = 0.054 (paired). The Methods phase cut gives the same. The share of
place cell pairs among the pairs above the percentile is below 5% in every group, far from the
paper's values. With the code's place cell parameters, Sham against No-Recovery early holds (17.5%
against 8.8%, within-phase Tukey p = 0.029) and Recovery early against late does not (p = 0.094).""",
# figs5b
"""**Result: partially reproduced, resting on the Tukey family.** The percentage of noncoding pairs
above the 95th percentile is 4.35% in Sham and 4.95% in No-Recovery early, and 4.22% and 4.86%
late, all four within tolerance. No-Recovery exceeds Sham early with within-phase Tukey (p = 0.038)
and narrowly misses it late (p = 0.054); with Tukey over all cells or Bonferroni neither holds (p
>= 0.27). Without mouse 63 neither comparison holds (p = 0.089 and 0.133). The Sham against
Recovery early comparison of Table S1 is p = 0.083 here.""",
# fig5e
"""**Result: partially reproduced.** Early after stroke, the 95th percentile of spatial map
correlations in No-Recovery mice (0.480) is below Sham (0.609; p = 0.0004 within-phase Tukey,
0.0006 Tukey over all cells). It is lower than the No-Recovery healthy value (0.562), but not
significantly (paired p = 0.071, Tukey over all cells p = 0.27), and the variant with the last
three healthy sessions gives p = 0.076.""",
# fig5g-sham
"""**Result: reproduced.** In healthy sham mice, 48.6% of the fields of highly correlated place
cells lie in reward zones. Under reading (c), the nearer half of the non-zone bins as close, 22.9%
lie far, both within tolerance, and in exceeds far (Tukey p < 0.001). Under reading (a), 20 cm,
far is 15.9%, outside 24.6 +- 3.1, with in > far at p < 0.001; under reading (b), 40 cm, no bin
is far, as reward zones are at most 67 cm apart. The pairs of high spatial correlation give 51.5%
in and 14.3% far.""",
# fig5g-recovery
"""**Result: partially reproduced.** Under reading (a), late after stroke 52.9% of the fields of
Recovery mice are close, 26.6% in and 20.5% far; close and in are within tolerance, far is outside
16.1 +- 2.9. Close exceeds in (p = 0.018) and far (p = 0.005), and Recovery exceeds Sham for close
fields (p = 0.004). Close is not the largest bin in Sham (36.7% close against 43.1% in), and in
No-Recovery it is the largest without significance (39.7%, p >= 0.39). Readings (b) and (c) do not
give the pattern (under c, close against in p = 0.17); the pairs of high spatial correlation give
54.4%, 25.1% and 20.5% with the same comparisons holding.""",
# figs5a
"""**Result: reproduced.** Over 93 million pairs (each pair in each session), the Pearson r
between ROI distance and dF/F correlation is -0.032, within -0.04 +- 0.1. Per mouse the mean of
session r ranges from -0.28 to -0.01 (median -0.03). Reading (a) needs cells matched across
sessions and was not run.""",
]
EOF
python - <<'EOF'
p='/tmp/claude-1001/build_nb.py'; s=open(p).read()
old='''nb = nbf.v4.new_notebook()'''
new='''sys.path.insert(0, "/tmp/claude-1001")
from results_text import RESULTS, SUMMARY
ph = [c for c in cells if c.cell_type == "markdown" and c.source.strip() == "**Result: ...**"]
assert len(ph) == len(RESULTS), (len(ph), len(RESULTS))
for c, t in zip(ph, RESULTS):
    c.source = t
    c.metadata["tags"] = ["conclusion"]
cells[-1].source = SUMMARY
cells[-1].metadata["tags"] = ["summary"]
nb = nbf.v4.new_notebook()'''
assert old in s; s=s.replace(old,new); open(p,'w').write(s)
EOF
date -u
```

```
Sat Dec 12 07:02:04 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
grep -n "Result\|summary\|conclusion" tools/entry.py | head -30
```

```
36:(docs/protocol.md): the executed notebooks with the conclusions removed (every
37:markdown cell that begins "**Result:" and everything from the "## Summary"
691:def strip_conclusions(nb):
692:    """The notebook without the author's conclusions, for a verifier's first round."""
698:        if cell.cell_type == "markdown" and text.startswith("**Result:"):
715:        nb = strip_conclusions(nbformat.read(executed, as_version=4))
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat >> results_text.py <<'EOF'

SUMMARY = """## Summary

| Claim | Outcome |
|---|---|
| fig3a-outcome-groups | partially reproduced (mouse 108 fits no group) |
| fig3a-performance-time-course | reproduced |
| fig1e-expert-licking | reproduced |
| figs2-no-licking-speed-change | reproduced (rests on the post-hoc test) |
| fig1g-performance-neural-correlations | partially reproduced (firing rate not testable) |
| fig3d-decoder-healthy-above-chance | partially reproduced |
| fig3de-decoder-early-loss | partially reproduced (rests on the Tukey family) |
| fig3de-decoder-recovery-late | partially reproduced (rests on the comparison) |
| fig5b-mean-correlation-unchanged | reproduced |
| fig5c-synchronous-pairs-place-cells | partially reproduced |
| fig5d-synchronous-place-cell-pairs | not reproduced |
| figs5b-noncoding-synchronous-pairs | partially reproduced (rests on the Tukey family) |
| fig5e-spatial-synchrony-decline | partially reproduced |
| fig5g-sham-reward-zones | reproduced |
| fig5g-recovery-close-fields | partially reproduced |
| figs5a-distance-synchrony | reproduced |
| 8 histology claims, 2 sensorimotor claims | blocked, data missing |
| 18 claims on cells matched across sessions | blocked, data missing |
| figs8-no-sex-difference | blocked, data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

How the analysis differs from the paper's:

- All imaged cells of a session are used; the paper's stable and unstable classes, transitions,
  population vector correlations, cross-session decoder and network similarity need cells matched
  across sessions, which the dataset does not hold.
- Place cells follow the Methods' parameters; the code's (4 sigma, 7 times, boxcar smoothing) are
  shown as a variant. In the shuffles the transient trace is not shuffled, as in the code. The
  noise level uses a binned approximation of the code's Gaussian KDE.
- Statistics: a two-way mixed ANOVA with GG correction (pingouin) drops mice missing a phase, and
  the Tukey tests treat group and phase cells as independent; Prism used RM ANOVA error terms and
  mixed-effects models. Which comparisons form the Tukey family is not stated, and two readings
  are shown.
- The time course uses a linear mixed model with a random intercept per mouse.
- Within-session stability, the decoder and Figure 5 use dF/F (the code's stability may use spike
  rates, which the dataset lacks).
- Positions in 18 sessions are rescaled from 0-170 cm to 0-400 cm; one session with NaN
  timestamps is left out; mouse 121, not in the paper, is left out.

What was found about the dataset:

- No cell matches across sessions, CASCADE spike probabilities, histology (microsphere counts,
  lesion volumes, the red channel) or sensorimotor tests are in the dataset, and no file names a
  mouse's outcome group (Table S2 gives them).
- 9 mice lack the last session that Table S2 lists.
- In 18 sessions of mice 63, 89 and 95 the position runs from 0 to 170 cm in place of 0 to 400 cm,
  with the reward zones at the same fractions of the range.
- One session (mouse 115, day 12) has NaN in place of every timestamp.
- A few ROIs in four sessions have dF/F values of thousands to hundreds of thousands.
- Mouse 121 is in the dataset but not in the paper.
- The file's si_perf cannot be recomputed exactly from the licks with the Methods' formula (r 0.44
  to 0.72 under three occupancy readings).
- Checks that passed: subject and phase in each file's description agree with its day; frame
  times lie on the behaviour clock; reward zones in the files match the Methods; the running
  epochs agree with speed above 5 cm/s; ROI counts match Table S2 session by session; spatial
  tuning and lick placement are lost when the behaviour is shifted by 20 s, for all 20 mice."""
EOF
. dev/bin/activate && python build_nb.py entries/heiser-2025/reproduce_heiser_2025.ipynb && echo ok; date -u
```

```
ok
Sat Dec 12 07:02:21 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/heiser-2025 && cat > requirements.in <<'EOF'
h5py
numpy
pandas
pingouin
remfile
requests
scipy
statsmodels
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: heiser-2025
type: reproduction
title: Microstrokes and hippocampal place cell stability (Heiser et al. 2025)
description: Tests the findings of Heiser et al. (2025) on dandiset 001184, which holds two-photon
  dF/F traces of CA1 neurons and VR behaviour of 21 mice before and after microsphere injection or
  sham surgery. It tests the outcome groups, task performance, place cell ratio and stability, the
  within-session position decoder and the pairwise correlation analyses of Figure 5. The claims on
  cells matched across sessions, on histology and on sensorimotor tests are blocked, as the
  dandiset does not hold these data.
license: Apache-2.0
notebooks:
- path: reproduce_heiser_2025.ipynb
  title: Reproducing Heiser et al. (2025) from dandiset 001184
  runtime_minutes: 40
helpers:
- heiser2025.py
related:
- id: dandi:001184/0.240829.1458
  relation: uses_data
- id: doi:10.1038/s41467-025-58688-4
  relation: reproduces
EOF
cd ../.. && date -u && python tools/entry.py lock entries/heiser-2025 2>&1 | tail -5 && python tools/entry.py check entries/heiser-2025 2>&1 | tail -15
```

```
Sat Dec 12 07:02:31 UTC 2026
wrote heiser-2025/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent calls Write**

```json
{
 "file_path": "entries/heiser-2025/README.md",
 "content": "# Heiser et al. (2025) from dandiset 001184\n\nTests the findings of [Heiser et al. (2025)](https://doi.org/10.1038/s41467-025-58688-4) that can\nbe tested on [DANDI:001184](https://dandiarchive.org/dandiset/001184/0.240829.1458), version\n0.240829.1458, the version the paper cites. The dandiset holds, per imaging session, the dF/F of\nall CA1 ROIs, their masks, and the VR position, speed, licks, reward zones, trials and SI task\nperformance of 20 mice of the paper and one more. It holds no matches of cells across sessions, no\nCASCADE spike rates, no histology and no sensorimotor tests.\n\n| Claim | Outcome |\n|---|---|\n| Outcome groups from the 75% rule (4 No-Recovery, 5 Recovery) | Partially reproduced |\n| Group by time interaction of task performance | Reproduced |\n| Expert mice lick mostly in reward zones | Reproduced |\n| No group difference in licks per trial or running speed | Reproduced (rests on the post-hoc test) |\n| Task performance correlates with place cell ratio, stability, firing rate | Partially reproduced |\n| Within-session decoder above chance in the healthy condition | Partially reproduced |\n| Decoder accuracy and sensitivity lower early after stroke | Partially reproduced |\n| Decoder recovers late in Recovery mice | Partially reproduced |\n| Mean pairwise correlation does not differ between groups | Reproduced |\n| Highly synchronous pairs are mostly place cells | Partially reproduced |\n| Fewer synchronous place cell pairs in No-Recovery mice early | Not reproduced |\n| More synchronous noncoding pairs in No-Recovery mice | Partially reproduced |\n| Spatial synchrony declines in No-Recovery mice early | Partially reproduced |\n| Synchronous place cells of sham mice in reward zones | Reproduced |\n| Synchronous place cells of Recovery mice close to reward zones late | Partially reproduced |\n| Pairwise distance does not predict synchrony | Reproduced |\n| Histology and sensorimotor claims (ten claims) | Blocked: data missing |\n| Claims on cells matched across sessions (18 claims) and the sex comparison | Blocked: data missing |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nChecks made on the data: subjects, sessions and ROI counts against Table S2; the phase and day in\neach file's description; frame times against the behaviour clock; imaging rate; dF/F, position and\nspeed ranges; reward-zone positions against the Methods; running epochs against speed; the file's\nSI performance against the Methods' formula; and a clock check (spatial tuning and lick placement\nwith the behaviour shifted by 20 s). Problems found: 9 mice lack their last session; 18 sessions\nhave position on a 0 to 170 cm scale; one session has NaN timestamps; a few ROIs have extreme\ndF/F; mouse 121 is not in the paper; no file names the outcome groups.\n\nThe attempt record, with the reasons and the differences from the paper's method, is\n[`attempts/heiser-2025-02.yaml`](../../attempts/heiser-2025-02.yaml).\n\n- `reproduce_heiser_2025.ipynb`: the analysis. It takes about 40 minutes with 4 processes, most of\n  it streaming the files and the place-field shuffles.\n- `heiser2025.py`: loading, place cells, within-session stability, the Bayesian decoder, pairwise\n  measures and statistics, with the source of each parameter. Other notebooks on this dandiset can\n  import it.\n"
}
```

```
File created successfully at: entries/heiser-2025/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/heiser-2025 2>&1 | tail -20; date -u
```

```
Sat Dec 12 07:14:30 UTC 2026
Installed kernelspec registry-heiser-2025 in executed/heiser-2025/.venv/share/jupyter/kernels/registry-heiser-2025
0 error(s)
pass  reproduce_heiser_2025.ipynb  (2168 s)
Sat Dec 12 08:02:37 UTC 2026
```

**Agent calls Bash**

```bash
ls executed/heiser-2025/; python - <<'EOF'
import json
nb=json.load(open('executed/heiser-2025/reproduce_heiser_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    tags=c['metadata'].get('tags',[])
    txt=''.join(''.join(o.get('text','')) if 'text' in o else ''.join(o.get('data',{}).get('text/plain','')) for o in c.get('outputs',[]))
    errs=[o for o in c.get('outputs',[]) if o.get('output_type')=='error']
    print('=== cell',i,tags, 'ERROR' if errs else '')
    print(txt[:1800])
EOF
```

```
<persisted-output>
Output too large (32.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/379c5a0c-07c0-4cdd-a53f-1052f0bd3c81/tool-results/bt9qnnrug.txt

Preview (first 2KB):
reproduce_heiser_2025.ipynb
result.json
=== cell 1 [] 

=== cell 3 ['process'] 
assets 309 mice 21 [np.int64(33), np.int64(41), np.int64(63), np.int64(69), np.int64(83), np.int64(85), np.int64(86), np.int64(89), np.int64(90), np.int64(91), np.int64(93), np.int64(95), np.int64(108), np.int64(110), np.int64(111), np.int64(113), np.int64(114), np.int64(115), np.int64(116), np.int64(121), np.int64(122)]
sessions processed 295 errors 0 minutes 29.3

=== cell 4 [] 
sessions with NaN timestamps, left out: [{'mouse': 115, 'date': '2022-08-21', 'day': 12}]
sessions used 294

=== cell 6 ['sanity'] 
subjects in the dataset: 21 ; in Table S2: 20 ; in the dataset but not in Table S2: [121] ; in Table S2 but not in the dataset: []
      group  mouse  sessions  table_s2_sessions
No Recovery     41        12                 12
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/379c5a0c-07c0-4cdd-a53f-1052f0bd3c81/tool-results/bt9qnnrug.txt; grep -n "ERROR" $F; grep -n -E "frames per second|dF/F: min|mouse 115|pooled Pearson|largest CDF|reading \(a\)|reading \(b\)|interaction|mean over the 20|rule_methods :|stroke mice below|comparisons with p|empirical chance|Recovery without|all five|Recovery mice not above|mice with higher|mice with more|seed_offset|r = " $F | head -40; diff <(sed -n '/cell 13 /,$p' $TMPDIR/dev_out3.txt | grep -v "^\[" | grep -v "^---" ) /dev/null | wc -l
```

```
49:frames per second from the frame timestamps: median 29.59, range 3.38 to 29.87
52:dF/F: min -548123.50, median of session medians 0.0105, max 156536.72, NaN values 0
69:si_mine          r = 0.436, median |difference| = 0.396 bits
70:si_mine_run      r = 0.718, median |difference| = 0.605 bits
71:si_mine_uniform  r = 0.715, median |difference| = 0.777 bits
95:mice with higher stability under the true alignment: 20 of 20
96:mice with more licks in reward zones under the true alignment: 20 of 20
105:mouse 115: Table S2 15 sessions, dataset 14; Table S2 counts not in the dataset: [396]; dataset equals Table S2 without its last entry: True
157:group x time interaction: F(22, 183) = 6.163, p = 4.28e-13
199:mean over the 20 mice: 88.8% (SD 8.9); mice above 60%: 20 of 20
241:seed_offset  0     1000  2000  3000  4000
250:seed_offset                                 
277:empirical chance, mean over all sessions: accuracy 1.25% (paper 1.25%), sensitivity 52.99% (paper 43.75%)
325:Recovery mice not above chance in the healthy sessions: []
382:comparisons with p < 0.05: Tukey all cells 0, Tukey within phase 0
386:largest CDF gap 0.201 at r = 0.045, which is the 87.6th percentile of all pairs; place cell CDF below there: True
387:at the 95th percentile of all pairs (r = 0.100) the gap is 0.166
388:reading (a): share of place cell pairs among the pairs above the session's 95th percentile, mean over sessions 3.5% (range 0.0 to 18.3)
390:reading (b): fraction of place cell pairs above the percentile 21.3%, of noncoding pairs 4.36% (mean over sessions; chance 5%)
565:pairs (pair x session): 93264037; pooled Pearson r = -0.0322
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import json,re
nb=json.load(open('executed/heiser-2025/reproduce_heiser_2025.ipynb'))
ex=[]
for c in nb['cells']:
    if c['cell_type']=='code':
        ex.append(''.join(''.join(o.get('text','')) for o in c.get('outputs',[]) if 'text' in o))
dev=open('dev_out3.txt').read()
blocks=re.split(r'--- cell \d+ [^\n]*\n', dev)[1:]
# dev skipped cells 8 (clock) and 19 (seeds); map by content
devb=[re.sub(r'\[\d+\.\d+s\]\n?','',b) for b in blocks]
n=0
for b in devb:
    if 'skipped' in b or not b.strip(): continue
    first=b.strip().splitlines()[0][:40]
    m=[e for e in ex if e.strip().startswith(first)]
    if not m: print('NO MATCH', first); continue
    if m[0].strip()!=b.strip():
        n+=1
        dl=[l for l in b.strip().splitlines() if l not in m[0]]
        print('DIFF in block starting', first, dl[:6])
print('blocks differing', n)
EOF
```

```
DIFF in block starting imaging rate in the files (Hz): [np.floa ["'running' epochs against speed > 5 cm/s, agreement over frames: min 0.970, median 0.988"]
DIFF in block starting mouse 69: Table S2 15 sessions, dataset  ['mouse 115: Table S2 15 sessions, dataset 14; Table S2 counts not in the dataset: [257, 396]; dataset equals Table S2 without its last entry: False']
DIFF in block starting mouse ['63          [1, 2, 3, 4, 5, 8, 12]', '89         [-13, -12, -10, -7, -6]', '95    [-13, -12, -11, -10, -7, -6]', 'first short session: raw position max 170.0 cm; zone entries (cm, file scale): [  6.  51.  96. 142.]', 'same entries times 400/170: [ 13.  14. 120. 227. 333.]']
DIFF in block starting mouse       date  day  n_cells   dff_min ['    41 2020-09-11   17    952.0   -1045.1    356.6', '    85 2021-07-08   -8    537.0 -548123.5 156536.7', '    85 2021-07-10   -6    653.0  -75581.5 139782.8', '    85 2021-08-11   26    444.0  -18344.6    778.3']
DIFF in block starting mouse ['33     91.8', '41     95.8', '63     92.8', '69     77.8', '83     87.3', '85     90.8']
blocks differing 5
Shell cwd was reset to
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/379c5a0c-07c0-4cdd-a53f-1052f0bd3c81/tool-results/bt9qnnrug.txt; grep -n "running' epochs\|anticipatory\|69.1\|93     \|n_cells   dff" $F; sed -n '/finding-short/,/finding-nan/p' $F | head -12; sed -n '/finding-extreme/,/=== cell/p' $F | head -12
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: This Bash command contains multiple operations. The following parts require approval: F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/379c5a0c-07c0-4cdd-a53f-1052f0bd3c81/tool-results/bt9qnnrug.txt; grep -n "running' epochs\|anticipatory\|69.1\|93     \|n_cells   dff" $F; sed -n '/finding-short/,/finding-nan/p' $F, head -12; sed -n '/finding-extreme/,/=== cell/p' $F
```

**Agent calls Grep**

```json
{
 "pattern": "running' epochs|anticipatory|mouse 93|n_cells   dff|same entries|first short",
 "path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/379c5a0c-07c0-4cdd-a53f-1052f0bd3c81/tool-results/bt9qnnrug.txt",
 "output_mode": "content",
 "-A": 5
}
```

```
56:'running' epochs against speed > 5 cm/s, agreement over frames: min 0.970, median 0.989
57-si_perf constant within each session: True
58-trials per session: 5 to 32; licks per session: 3 to 2571
59-sessions with a 5-cm bin without running frames: 0
60-
61-=== cell 8 ['sanity'] 
--
114:first short session: raw position max 170.0 cm; zone entries (cm, file scale): [  6.  51.  96. 142.]
115:same entries times 400/170: [ 13.  14. 120. 227. 333.]
116-
117-=== cell 15 ['finding-nan-timestamps'] 
118- mouse       date  day  nan_timestamps
119-   115 2022-08-21   12          154860
120-processing/ophys/DfOverF/RoiResponseSeries/timestamps values 29936 NaN 29936
--
125: mouse       date  day  n_cells   dff_min  dff_max
126-    41 2020-09-11   17      952   -1045.1    356.6
127-    85 2021-07-08   -8      537 -548123.5 156536.7
128-    85 2021-07-10   -6      653  -75581.5 139782.8
129-    85 2021-08-11   26      444  -18344.6    778.3
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p='build_nb.py'; s=open(p).read()
old='''code(r"""
# A few ROIs have dF/F values'''
new='''code(r"""
# What a file holds: no cell matches across sessions, no spike probabilities, no raw or red-channel
# imaging (the TwoPhotonSeries is an empty link to an external file), no histology, no
# sensorimotor scores and no outcome group.
f = h.open_nwb(df.asset_id.iloc[0])
def walk(g, depth=0):
    for k in g:
        if k in ("specifications",):
            continue
        o = g[k]
        if hasattr(o, "shape"):
            if depth <= 4:
                print("  " * depth + k, o.shape)
        else:
            print("  " * depth + k + "/")
            if depth < 4:
                walk(o, depth + 1)
walk(f)
tps = f["acquisition/TwoPhotonSeries"]
print("TwoPhotonSeries data shape:", tps["data"].shape, "; external_file:", tps["external_file"][:])
print("PlaneSegmentation columns:", f["processing/ophys/ImageSegmentation/PlaneSegmentation"].attrs["colnames"])
print("session_description:", f["session_description"][()])
f.close()
""", tags=["finding-missing-data"])

code(r"""
# The file's si_perf cannot be recomputed from the file's licks with the Methods' formula.
x = df[["mouse", "date", "si_perf", "si_mine", "si_mine_run", "si_mine_uniform"]]
print(x.head(5).round(3).to_string(index=False))
for c in ["si_mine", "si_mine_run", "si_mine_uniform"]:
    print("%-16s Pearson r with si_perf %.3f; sessions within 0.05 bits: %d of %d" % (
        c, stats.pearsonr(x.si_perf, x[c])[0], ((x.si_perf - x[c]).abs() < 0.05).sum(), len(x)))
""", tags=["finding-si-perf"])

code(r"""
# A few ROIs have dF/F values'''
assert old in s; s=s.replace(old,new); open(p,'w').write(s)
EOF
. dev/bin/activate && python build_nb.py entries/heiser-2025/reproduce_heiser_2025.ipynb && python devrun.py 0 "def clock_check,sub = last_h" > dev_out4.txt 2>&1; sed -n '/finding-missing-data/,/finding-extreme/p' dev_out4.txt | head -80; grep Traceback -A5 dev_out4.txt; date -u
```

```
--- cell 12 tags=['finding-missing-data']
acquisition/
  TwoPhotonSeries/
    data (0, 0, 0)
    dimension (2,)
    external_file (0,)
    field_of_view (2,)
    format ()
    imaging_plane/
      GCaMP6f/
        description ()
        emission_lambda ()
      description ()
      device/
      excitation_lambda ()
      grid_spacing (2,)
      imaging_rate ()
      indicator ()
      location ()
    starting_time ()
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/heiser-2025 2>&1 | tail -5; date -u
```

```
Sat Dec 12 08:04:00 UTC 2026
Installed kernelspec registry-heiser-2025 in executed/heiser-2025/.venv/share/jupyter/kernels/registry-heiser-2025
0 error(s)
pass  reproduce_heiser_2025.ipynb  (2168 s)
Sat Dec 12 08:52:06 UTC 2026
```

**Agent calls Grep**

```json
{
 "pattern": "finding-si-perf|sessions within 0.05 bits",
 "path": "executed/heiser-2025/reproduce_heiser_2025.ipynb",
 "output_mode": "content"
}
```

```
786:     "finding-si-perf"
800:      "si_mine          Pearson r with si_perf 0.436; sessions within 0.05 bits: 30 of 294\n",
801:      "si_mine_run      Pearson r with si_perf 0.718; sessions within 0.05 bits: 12 of 294\n",
802:      "si_mine_uniform  Pearson r with si_perf 0.715; sessions within 0.05 bits: 9 of 294\n"
811:    "    print(\"%-16s Pearson r with si_perf %.3f; sessions within 0.05 bits: %d of %d\" % (\n",
```

**Agent calls Bash**

```bash
sed -n '/^findings:/,$p' attempts/fouke-2025-01.yaml | head -40; grep -n "^[a-z_]*:" attempts/fouke-2025-01.yaml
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
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas; grep -n -o '"severity"\|"output"\|"notebook"\|"assumed"\|"seed_sensitive"\|"measured"\|"blocked_by"\|"versions"\|"fixed_in"\|"about"\|"data"' schemas/attempt*.json | sort | uniq -c | head -20; date -u
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
      1 261:"blocked_by"
      1 278:"notebook"
      1 282:"output"
      1 286:"measured"
      1 309:"assumed"
      1 313:"seed_sensitive"
      1 334:"blocked_by"
      1 365:"blocked_by"
      1 373:"assumed"
      1 378:"assumed"
      1 486:"severity"
      1 544:"about"
      1 547:"data"
      1 551:"severity"
      1 568:"versions"
[... 6 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "attempts/heiser-2025-02.yaml",
 "content": "schema_version: 3\nid: heiser-2025-02\ndatasets:\n- archive: dandi\n  id: \"001184\"\n  version: 0.240829.1458\n  doi: 10.48324/dandi.001184/0.240829.1458\n  relation: primary\npaper: doi:10.1038/s41467-025-58688-4\ndate: 2026-12-12\nentry: heiser-2025\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/48934782229\ninputs:\n- what: Method details and per-mouse reference values from the paper's code (place cell\n    classifier and parameters, transient detection, within-session stability, Bayesian decoder\n    and its error metrics, day alignment, grouping, Figure 5 scripts), and the per-mouse early and\n    late relative performance in experimental_groups/animal_groups.csv, used as reference values\n    in fig3a-outcome-groups.\n  source: https://github.com/Wahl-lab/Heiser_BrainwideMicrostrokes at commit\n    2bc9f982a7805f62087403634660c4a9a51cc74b\noutcomes:\n- claim: figs1-spheres-under-window\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the red-fluorescent channel or raw imaging, or a session record of visible spheres.\n    The files hold dF/F, ROI masks and mean and correlation images of the GCaMP channel; the\n    TwoPhotonSeries is an empty link to an external file (shape 0, 0, 0).\n- claim: figs1e-lesion-sphere-correlation\n  outcome: blocked\n  blocked_by: data_missing\n  notes: No histology (microsphere counts, lesion volumes) is in the dandiset.\n- claim: figs1f-region-distribution\n  outcome: blocked\n  blocked_by: data_missing\n  notes: No histology is in the dandiset.\n- claim: fig1f-spheres-performance\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs per-mouse sphere counts, which are not in the dandiset.\n- claim: fig1g-performance-neural-correlations\n  outcome: partially_reproduced\n  notebook: reproduce_heiser_2025.ipynb\n  output: claim:fig1g-performance-neural-correlations\n  notes: Early after stroke, SI performance correlates with the place cell ratio (r = 0.71, 95% CI\n    0.40 to 0.88) and with within-session stability (all cells r = 0.82, CI 0.59 to 0.93; place\n    cells r = 0.53, CI 0.11 to 0.79), 20 mice. Late, only the place cell ratio does (r = 0.57, CI\n    0.18 to 0.81). The mean firing rate needs CASCADE spike probabilities, which the dataset does\n    not hold, so two of the three metrics were tested and both hold; the criterion's partial\n    clause (two of three) applies, with the third untested and not failed. Seed check on six\n    sessions, place cells per session vary by at most 5 across the five seeds (e.g. 176 to 180);\n    not seed sensitive by that check.\n  deviations:\n  - Firing rate not tested (no CASCADE output in the dataset).\n  - The place cell shuffles keep the transient trace unshuffled, as the code does\n    (pc_classifier.perform_bootstrapping); the Methods do not say. The noise level uses a binned\n    approximation of the code's Gaussian KDE.\n- claim: figs1h-no-region-effect\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs sphere counts per region, not in the dandiset.\n- claim: figs1g-visual-areas\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs sphere counts per region, not in the dandiset.\n- claim: figs2-transient-motor-deficit\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Neurological deficit and grasping scores are not in the dandiset.\n- claim: figs2-no-licking-speed-change\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_heiser_2025.ipynb\n  output: claim:figs2-no-licking-speed-change\n  notes: No between-group comparison of licks per trial reaches p < 0.05 in any phase under any\n    test (smallest 0.35). For running speed, stroke mice ran faster than sham mice before surgery\n    (7.9 against 5.2 cm/s), p = 0.047 under Tukey over all group and phase cells, 0.052 under Tukey\n    within the phase and 0.157 under Bonferroni; after surgery the smallest p is 0.37. The\n    criterion's rule for disagreement applies; the outcome rests on Bonferroni (Table S1) or the\n    within-phase Tukey family. Table S1's within-group lick changes, Sham healthy to early p =\n    0.0005 here, Recovery early to late p = 0.002, Recovery healthy to early p = 0.070.\n  deviations:\n  - Assumption, the Tukey family is the groups within each phase (reading b of the claims header),\n    Prism's usual family for a two-way design; the healthy speed comparison is significant only\n    under Tukey over all cells.\n  - Mean speed over all behaviour samples within trials. Mixed ANOVA in pingouin drops mice\n    missing a phase; Tukey tests treat cells as independent.\n- claim: figs2c-open-field\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Open field data are not in the dandiset.\n- claim: fig1j-fewer-stable-place-cells\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Stable and unstable place cells need cells matched across sessions. ROI ids restart at 0\n    in every file and ROI counts differ between sessions; no match table is in the dandiset.\n- claim: fig1l-more-noncoding-cells\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig1j-fewer-stable-place-cells (cells matched across sessions).\n- claim: fig1k-unstable-unchanged\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig1j-fewer-stable-place-cells (cells matched across sessions).\n- claim: fig2b-healthy-transitions\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Transitions need cells matched across sessions, which the dandiset does not hold.\n- claim: fig2c-early-turnover\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs cells matched across sessions.\n- claim: fig2c-late-reconsolidation\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs cells matched across sessions.\n- claim: fig2d-sham-class-maintenance\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs cells matched across sessions.\n- claim: fig2d-stroke-class-loss\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs cells matched across sessions.\n- claim: figs3-late-partial-recovery\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs cells matched across sessions.\n- claim: fig3a-outcome-groups\n  outcome: partially_reproduced\n  notebook: reproduce_heiser_2025.ipynb\n  output: claim:fig3a-outcome-groups\n  measured:\n  - 4\n  - 5\n  notes: The 75% rule on Methods phase means gives No-Recovery 41, 63, 69, 110 and Recovery 85,\n    86, 89, 90, 113, as Table S2; the code's early mean without day 1 gives the same. Mouse 108,\n    injected and Sham in Table S2, has 77.5% early and 69.7% late, a late-only deficit no group of\n    the rule covers; the code's animal_groups.csv has the same values (0.775, 0.697). One mouse\n    differs, so the partial clause applies. All 9 stroke mice are below 75% around day 3. The\n    relative performance matches the code's values (r = 1.000 early, 0.999 late). Sham-operated\n    mouse 111 is at 64% late. The sphere-count pooling condition could not be checked.\n- claim: fig3a-performance-time-course\n  outcome: reproduced\n  notebook: reproduce_heiser_2025.ipynb\n  output: claim:fig3a-performance-time-course\n  notes: Group by time interaction F(22, 183) = 6.16, p = 4e-13 (paper F(22, 180) = 5.38). Day 3,\n    No-Recovery and Recovery below Sham (Tukey p = 0.0001 and 0.0003).\n  deviations:\n  - A linear mixed model (REML, random intercept per mouse) with a Wald F test of the interaction\n    stands in for Prism's mixed-effects model with GG correction. Days aligned with the code's\n    align_days; day 1 and off-grid days left out.\n- claim: figs1d-lesion-size-outcome\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Lesion volumes are not in the dandiset.\n- claim: figs1c-sphere-counts\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Sphere counts are not in the dandiset.\n- claim: fig3b-stable-place-cells-outcome\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig1j-fewer-stable-place-cells (cells matched across sessions).\n- claim: fig3d-decoder-healthy-above-chance\n  outcome: partially_reproduced\n  notebook: reproduce_heiser_2025.ipynb\n  output: claim:fig3d-decoder-healthy-above-chance\n  notes: Healthy accuracy is above 1.25% in Sham (27.5%, Bonferroni p < 0.001) and No-Recovery\n    (26.6%, p = 0.003); sensitivity is above 43.75% in all groups (p <= 0.003). Recovery accuracy\n    (16.4%) has p = 0.089 after Bonferroni over three groups (0.030 uncorrected); mice range from\n    5.0% (89) to 32.4% (113). Five of six tests hold. Each of the 20 mice is above chance over its\n    healthy sessions (largest p = 0.0035), so no mouse is excluded; without mouse 89 Recovery\n    accuracy is 19.3%, p = 0.090 Bonferroni. The paper's chance for accuracy (1.25%) matches the\n    empirical chance here (1.25%); for sensitivity the empirical chance is 53.0% against the\n    paper's 43.75%, as the widened zones cover 52.5% of bins. Chance under the five seeds, 1.255\n    to 1.303% and 52.9 to 54.0% on six sessions.\n  deviations:\n  - The Bonferroni family is taken as the three groups; the paper does not state it.\n  - The decoder chance uses 10 bin permutations per held-out trial, not 500.\n- claim: fig3de-decoder-early-loss\n  outcome: partially_reproduced\n  assumed: true\n  notebook: reproduce_heiser_2025.ipynb\n  output: claim:fig3de-decoder-early-loss\n  measured:\n  - 25.97\n  - 12.40\n  - 11.38\n  - 88.08\n  - 78.60\n  - 75.94\n  notes: Two of six values within tolerance (Sham and Recovery accuracy). Within-phase Tukey,\n    accuracy Sham against Recovery p = 0.008 and against No-Recovery p = 0.009, sensitivity Sham\n    against No-Recovery p = 0.010, all lower in stroke groups; Tukey over all cells gives only the\n    sensitivity comparison (p = 0.015; accuracy 0.093, 0.097). All 20 mice used (none excluded by\n    fig3d); without mouse 89 within-phase Tukey p = 0.036, 0.008, 0.007.\n  deviations:\n  - Assumption, Tukey family within phase (reading b); under reading a only one of three\n    comparisons holds and the outcome would be not reproduced.\n- claim: fig3de-decoder-recovery-late\n  outcome: partially_reproduced\n  assumed: true\n  notebook: reproduce_heiser_2025.ipynb\n  output: claim:fig3de-decoder-early-loss\n  measured:\n  - 22.25\n  - 88.15\n  notes: Recovery late accuracy 22.3% (within tolerance), sensitivity 88.2% (outside 83.5 +- 1.9).\n    Accuracy late against early, paired t-test Bonferroni over three phase pairs p = 0.019; Tukey\n    over all cells p = 0.65. Sensitivity 78.6 to 88.2%, p = 0.072 paired, 0.18 Tukey. One\n    comparison holds under the within-group reading.\n  deviations:\n  - Assumption, within-group phase comparisons as paired t-tests with Bonferroni over three\n    pairs; Tukey over all cells does not give the accuracy rise.\n- claim: fig3f-cross-session-decoder\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The cross-session decoder uses neurons present in both the training and test session,\n    which needs cells matched across sessions.\n- claim: fig4a-periodicity\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Population vector correlations are computed over cells matched on two sessions.\n- claim: figs4c-periodicity-not-licking\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig4a-periodicity.\n- claim: fig4b-yintercept-consolidation\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs cells matched across sessions (PVC).\n- claim: fig4c-precision-loss\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs cells matched across sessions (PVC).\n- claim: fig4g-similarity-loss\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Network similarity compares correlation matrices over cells present on both sessions,\n    which needs cells matched across sessions.\n- claim: fig4g-sham-drift\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig4g-similarity-loss.\n- claim: fig5b-mean-correlation-unchanged\n  outcome: reproduced\n  notebook: reproduce_heiser_2025.ipynb\n  output: claim:fig5b-mean-correlation-unchanged\n  notes: Mean pairwise dF/F r 0.003 to 0.015 across groups and phases; no early or late\n    between-group comparison has p < 0.05 under either Tukey reading (smallest 0.067, Recovery\n    against No-Recovery late, within-phase Tukey).\n- claim: fig5c-synchronous-pairs-place-cells\n  outcome: partially_reproduced\n  notebook: reproduce_heiser_2025.ipynb\n  output: claim:fig5c-synchronous-pairs-place-cells\n  notes: Part 2 holds under reading b, 21.3% of place cell pairs above the session's 95th\n    percentile against 4.4% of noncoding pairs; under reading a place cell pairs are 3.5% of the\n    pairs above it. Part 1 fails, the CDFs differ most at r = 0.045, the 87.6th percentile of all\n    pairs (gap 0.201; 0.166 at the 95th); the place cell CDF lies below.\n  deviations:\n  - All imaged cells of a session; the paper's Figure 5 code uses cells tracked over the\n    sessions, which the dataset lacks.\n- claim: fig5d-synchronous-place-cell-pairs\n  outcome: not_reproduced\n  notebook: reproduce_heiser_2025.ipynb\n  output: claim:fig5d-synchronous-place-cell-pairs\n  measured:\n  - 19.70\n  - 11.95\n  - 14.72\n  - 25.53\n  notes: Code phase cut, three of four values within tolerance (No-Recovery early 12.0 outside 8.3\n    +- 2.3). Sham against No-Recovery early p = 0.29 (within-phase Tukey; 0.90 over all cells);\n    Recovery early against late p = 0.054 paired, 0.69 Tukey. The Methods cut gives the same. The\n    share of place cell pairs among pairs above the percentile is below 5% in all groups. With the\n    code's place cell parameters (a variant), Sham against No-Recovery early holds (17.5 against\n    8.8%, p = 0.029) and Recovery early against late does not (p = 0.094).\n  deviations:\n  - All imaged cells per session, not cells tracked over sessions as figure-5cd.py.\n- claim: figs5b-noncoding-synchronous-pairs\n  outcome: partially_reproduced\n  assumed: true\n  notebook: reproduce_heiser_2025.ipynb\n  output: claim:figs5b-noncoding-synchronous-pairs\n  measured:\n  - 4.35\n  - 4.95\n  - 4.22\n  - 4.86\n  notes: All four values within tolerance (code phase cut). No-Recovery above Sham early, p =\n    0.038 within-phase Tukey; late p = 0.054; over all cells or Bonferroni p >= 0.27. Without mouse\n    63 p = 0.089 and 0.133. The criterion's clauses do not cover values within tolerance with one\n    of two comparisons; the claim holds in part.\n  deviations:\n  - Assumption, Tukey family within phase (reading b).\n- claim: fig5e-spatial-synchrony-decline\n  outcome: partially_reproduced\n  notebook: reproduce_heiser_2025.ipynb\n  output: claim:fig5e-spatial-synchrony-decline\n  notes: No-Recovery early 0.480 against Sham early 0.609, p = 0.0004 within-phase Tukey (0.0006\n    over all cells). No-Recovery healthy 0.562 to early 0.480, paired p = 0.071, Tukey over all\n    cells 0.27; with the last three healthy sessions p = 0.076.\n- claim: fig5g-sham-reward-zones\n  outcome: reproduced\n  notebook: reproduce_heiser_2025.ipynb\n  output: claim:fig5g-sham-reward-zones\n  measured:\n  - 22.85\n  - 48.59\n  notes: Under reading c (nearer half of non-zone bins as close) far 22.9% and in 48.6%, both\n    within tolerance, in above far (Tukey p < 0.001). Under reading a far is 15.9% (outside), in\n    above far p < 0.001. Reading b leaves no bin far (zones at most 67 cm apart).\n  deviations:\n  - The paper does not define close; three readings run, the claim holds under one.\n- claim: fig5g-recovery-close-fields\n  outcome: partially_reproduced\n  notebook: reproduce_heiser_2025.ipynb\n  output: claim:fig5g-recovery-close-fields\n  measured:\n  - 52.90\n  - 26.62\n  - 20.48\n  notes: Reading a, Recovery late close 52.9%, in 26.6%, far 20.5% (far outside 16.1 +- 2.9).\n    Close above in (p = 0.018) and far (p = 0.005), Recovery above Sham for close (p = 0.004);\n    close not the largest in Sham late (36.7 against 43.1% in) and not significantly largest in\n    No-Recovery (p >= 0.39). Readings b and c do not give the pattern.\n- claim: figs6-reward-distance-stability\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs stable and unstable place cells and cross-session stability, which need cells\n    matched across sessions.\n- claim: figs5a-distance-synchrony\n  outcome: reproduced\n  notebook: reproduce_heiser_2025.ipynb\n  output: claim:figs5a-distance-synchrony\n  measured:\n  - -0.032\n  notes: Reading b, 93 million pair-session points, r = -0.032. Per mouse mean of session r -0.28\n    to -0.01. Reading a needs cells matched across sessions and was not run.\n  deviations:\n  - ROI positions are the weighted centres of the image masks.\n- claim: figs8-no-sex-difference\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Four of the five measures (sphere counts, stable place cells, PVC slope, network\n    similarity) need histology or cells matched across sessions; only VR performance could be\n    tested, which was not run here.\nfindings:\n- kind: data_missing\n  about: data\n  severity: major\n  notebook: reproduce_heiser_2025.ipynb\n  output: finding-missing-data\n  statement: The files hold no matches of cells across sessions, no CASCADE spike probabilities,\n    no raw or red-channel imaging (the TwoPhotonSeries is an empty external link), no histology and\n    no sensorimotor tests, though the paper says raw and processed data are on DANDI. 29 of the 45\n    claims cannot be tested.\n- kind: metadata_error\n  about: data\n  severity: major\n  notebook: reproduce_heiser_2025.ipynb\n  output: finding-short-position\n  statement: In 18 sessions (mouse 63 days 1 to 12, mouse 89 days -13 to -6 except -11, mouse 95\n    days -13 to -6) the position runs from 0 to 1.70 m in place of 0 to 4 m, with the reward zones\n    entered at the same fractions of the range. Nothing in the files says the scale differs. This\n    attempt rescales them by 4/1.7.\n- kind: data_missing\n  about: data\n  severity: minor\n  notebook: reproduce_heiser_2025.ipynb\n  output: finding-missing-sessions\n  statement: Table S2 lists one session more than the dataset holds for 9 mice (69, 108, 110, 111,\n    113, 114, 115, 116, 122); in each the missing one is the last session listed.\n- kind: format_error\n  about: data\n  severity: minor\n  notebook: reproduce_heiser_2025.ipynb\n  output: finding-nan-timestamps\n  statement: The session of mouse 115 on 2022-08-21 (day 12) has NaN for every timestamp of the\n    dF/F, the behaviour and the trials, so it cannot be aligned; it is left out here.\n- kind: other\n  about: data\n  severity: minor\n  notebook: reproduce_heiser_2025.ipynb\n  output: finding-extreme-dff\n  statement: A few ROIs in four sessions (mice 41 and 85) have dF/F values from about -548000 to\n    157000, against a median per-session maximum of about 9.\n- kind: metadata_insufficient\n  about: data\n  severity: minor\n  notebook: reproduce_heiser_2025.ipynb\n  output: finding-mouse-121\n  statement: Mouse 121 (14 sessions) is in the dataset but not in the paper, and no file gives a\n    mouse's outcome group (Sham, Recovery, No Recovery); the groups come from Table S2.\n- kind: metadata_insufficient\n  about: data\n  severity: minor\n  notebook: reproduce_heiser_2025.ipynb\n  output: finding-si-perf\n  statement: The trials table's si_perf cannot be recomputed from the file's licks with the\n    Methods' formula (Pearson r 0.44 to 0.72 under three occupancy readings); its description does\n    not say how occupancy or licks are counted.\n- kind: paper_inconsistency\n  statement: Mouse 108 is injected and in the Sham group of Table S2, but its relative performance\n    (77.5% early, 69.7% late, also in the code's animal_groups.csv) is a late-only deficit, which\n    the Methods' grouping rule assigns to no group.\n- kind: code_mismatch\n  statement: The code's place cell classifier differs from the Methods beyond the parameters the\n    claims file names (transients 4 sigma, 7 times in-field). It smooths with a boxcar of six bins\n    in place of a Gaussian of 5 cm, and criterion 3 compares the summed transient dF/F, not the\n    time with transients, with 20% of the frames in the field.\n- kind: methods_unavailable\n  statement: Questions for the authors. (1) Which comparisons form the Tukey family in the two-way\n    RM ANOVAs; this attempt assumed groups within each phase and phases within each group, and\n    figs2-no-licking-speed-change, fig3de-decoder-early-loss, fig3de-decoder-recovery-late and\n    figs5b-noncoding-synchronous-pairs rest on it. (2) Which Bonferroni family the decoder tests\n    against chance use, and which Recovery mouse was excluded from Figure 3D to F by what test;\n    every mouse here is above chance. (3) How the sensitivity chance of 43.75% arises, when one-bin\n    widened reward zones cover 52.5% of the bins. (4) How close to a reward zone is defined in\n    Figure 5F, G.\n"
}
```

```
File created successfully at: attempts/heiser-2025-02.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py check entries/heiser-2025 2>&1 | tail -20
```

```
Sat Dec 12 08:53:33 UTC 2026
error: attempts/heiser-2025-02.yaml: claim 'fig1e-expert-licking' has no outcome; give every claim one, blocked included
1 error(s)
```

**Agent**

I left out fig1e. Adding it.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/heiser-2025-02.yaml",
 "old_string": "- claim: fig1f-spheres-performance",
 "new_string": "- claim: fig1e-expert-licking\n  outcome: reproduced\n  notebook: reproduce_heiser_2025.ipynb\n  output: claim:fig1e-expert-licking\n  measured:\n  - 88.8\n  notes: In healthy sessions 88.8% of licks fall in the Methods' reward zones (mean of 20 mice);\n    all 20 mice exceed 60% (lowest 69.1%, mouse 93), so both readings hold. The six anticipatory\n    lickers average 84.3%, the others 90.7%.\n- claim: fig1f-spheres-performance"
}
```

```
The file attempts/heiser-2025-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/heiser-2025 2>&1 | tail -20
```

```
0 error(s)
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='attempts/heiser-2025-02.yaml'; s=open(p).read()
old='''  assumed: true
  notebook: reproduce_heiser_2025.ipynb
  output: claim:fig3de-decoder-early-loss
  measured:
  - 22.25'''
new='''  assumed: true
  notebook: reproduce_heiser_2025.ipynb
  output: claim:fig3de-decoder-recovery-late
  measured:
  - 22.25'''
assert old in s; open(p,'w').write(s.replace(old,new))
EOF
date -u; python tools/entry.py all entries/heiser-2025 2>&1 | tail -4; python tools/entry.py handover entries/heiser-2025 2>&1 | tail -5; ls executed/heiser-2025/handover/; date -u
```

```
Sat Dec 12 09:17:16 UTC 2026
0 error(s)
pass  reproduce_heiser_2025.ipynb  (2168 s, reused)
reused the executed copies of 2026-12-12 08:52 UTC: nothing the run reads has changed since (hash 8738fd71a42d). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/heiser-2025/handover
heiser-2025.yaml
heiser2025.py
reproduce_heiser_2025.ipynb
Sat Dec 12 09:29:14 UTC 2026
```

**Agent**

I've done steps 1 to 5 of the Author section and built the handover with `python tools/entry.py handover entries/heiser-2025`. Of the 45 claims, 16 were tested and 29 are blocked because the data are not in the dandiset. `entry.py check` reports 0 errors, and `entry.py all` passes; the full notebook takes 36 minutes. The entry is at `entries/heiser-2025/` and the record at `attempts/heiser-2025-02.yaml`. I pinned version 0.240829.1458: the paper cites it and it is the only published version. I did not verify my own work, and I did not come across any earlier attempt.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| fig3a-outcome-groups | partially reproduced (mouse 108 fits no group under the rule) |
| fig3a-performance-time-course | reproduced (interaction F(22,183) = 6.16) |
| fig1e-expert-licking | reproduced (88.8% of licks in reward zones; all 20 mice above 60%) |
| figs2-no-licking-speed-change | reproduced, rests on an assumption (see below) |
| fig1g-performance-neural-correlations | partially reproduced (firing rate not testable) |
| fig3d-decoder-healthy-above-chance | partially reproduced (Recovery accuracy p = 0.089 after Bonferroni) |
| fig3de-decoder-early-loss | partially reproduced, rests on an assumption |
| fig3de-decoder-recovery-late | partially reproduced, rests on an assumption |
| fig5b-mean-correlation-unchanged | reproduced |
| fig5c-synchronous-pairs-place-cells | partially reproduced |
| fig5d-synchronous-place-cell-pairs | not reproduced |
| figs5b-noncoding-synchronous-pairs | partially reproduced, rests on an assumption |
| fig5e-spatial-synchrony-decline | partially reproduced |
| fig5g-sham-reward-zones | reproduced (under reading c of "close") |
| fig5g-recovery-close-fields | partially reproduced |
| figs5a-distance-synchrony | reproduced (r = -0.032) |
| 18 claims on cells tracked across sessions, 8 histology claims, 2 sensorimotor claims, figs8 | blocked, data_missing |

**2. The dataset, assumptions and questions**

What the dataset is missing or gets wrong:
- **Missing data (major):** no cross-session cell matches, no CASCADE spike rates, no raw or red-channel imaging, no histology and no sensorimotor tests.
- **Wrong position scale (major):** in 18 sessions (mice 63, 89 and 95) position runs 0 to 170 cm instead of 0 to 400 cm. The reward-zone layout is the same scaled down, so I rescaled those sessions by 4/1.7 and recorded that as a deviation.
- **Minor problems:**
  - 9 mice lack the last session that Table S2 lists.
  - One session (mouse 115, day 12) has NaN for every timestamp; I left it out.
  - A few ROIs in four sessions have dF/F values up to about ±5×10^5.
  - Mouse 121 is in the dataset but not in the paper; I left it out.
  - No file names a mouse's outcome group; the groups come from Table S2.
  - The files' `si_perf` cannot be recomputed from the licks with the Methods formula.

On the paper side, I recorded one inconsistency (mouse 108's grouping) and one place where the code differs from the Methods (the place-cell smoothing and transient criterion).

Assumptions (marked `assumed: true`):
- The Tukey family is "groups within each phase, phases within each group".
- Within-group comparisons across phases are paired t-tests with Bonferroni over three pairs.

Questions for the paper's authors (a `methods_unavailable` finding):
- Which comparisons form the Tukey family.
- Which Bonferroni family the decoder chance tests use, and which Recovery mouse was excluded from Fig. 3D to F, by what test. Every mouse here is above chance.
- Why the sensitivity chance is 43.75%, when one-bin-widened zones cover 52.5% of the bins.
- How "close" to a reward zone is defined.

I asked a reader no questions.

**3. Where the protocol was unclear or missing something**
1. **Claims that are only partly testable.** fig1g has one untestable metric out of three; I used the criterion's partial clause and said in the notes that the third was not tested, not that it failed. For figs8, four of its five measures cannot be tested, so I blocked it.
2. **Outcomes no criterion clause covers.** figs5b (values within tolerance, one of two comparisons holding) and fig3d (5 of 6 tests pass, and the criterion has no partial clause): I used the protocol's general definition of `partially_reproduced`.
3. **Chance levels that are not about a selection.** The rule on stated chance levels covers selections only. My decoder sensitivity chance (53%) is far from the paper's 43.75%; I reported this and did not block.
4. **Seed sensitivity was checked on a subset.** Re-running every session under five seeds would take about two hours, so I repeated six sessions under the five seeds. Place-cell counts changed by at most 5 per session and decoder chance stayed at 1.26 to 1.30%; I set `seed_sensitive` false on that basis.

**4. Runtime and what failed**
- **Notebook:** 36 minutes, 29 of them streaming all 295 sessions with 4 processes.
- **Lost work:** a first full processing run of about 28 minutes was lost to an empty-bin indexing bug, which I fixed before re-running.
- **Clock:** I finished the record and the handover at 09:29, three minutes past the 09:26 cutoff.
- **Blocked tool call:** one read-only grep of a saved output file was denied by the permission system (no approval surface). I used the dedicated Grep tool instead.

## End of run

84 turns, 253 minutes, $8.41 at API prices, result: success.
