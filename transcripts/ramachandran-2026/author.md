# ramachandran-2026 · author · run 48366366504

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims paper
```

```
<persisted-output>
Output too large (61.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6b7e2db3-c05e-4ea3-b736-134ec029434c/tool-results/beh2ezhfr.txt

Preview (first 2KB):
Wed Dec  9 17:55:13 UTC 2026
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6b7e2db3-c05e-4ea3-b736-134ec029434c/tool-results/beh2ezhfr.txt"
}
```

```
1	Wed Dec  9 17:55:13 UTC 2026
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
[... 1374 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper; cat claims/ramachandran-2026.yaml; cat papers/datasets/ramachandran-2026.yaml; ls entries/ramachandran-2026 questions/ 2>&1 | head; ls attempts | grep ramach
```

```
<persisted-output>
Output too large (50.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6b7e2db3-c05e-4ea3-b736-134ec029434c/tool-results/b29498h3c.txt

Preview (first 2KB):
10.1038-s41378-026-01391-1.supp-41378_2026_1391_MOESM1_ESM.pdf
10.1038-s41378-026-01391-1.txt
# Claims for Ramachandran, Gao, Lee, Zolotavin, Bray, Yeh, Wang, Luan, Xie, Yu & He (2026),
# "High pressure transcranial focused ultrasound stimulation induces parameter-dependent
# cell-type specific effects", Microsystems & Nanoengineering, doi:10.1038/s41378-026-01391-1.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-09, protocol as stated in docs/protocol.md (pilot-20).
#
# Text read. The version of record, open access, as served by Europe PMC (PMC13402670, JATS
# flattened to text): Abstract, Introduction, Results, figure legends, Discussion, Conclusion,
# Materials and methods. The supplement (41378_2026_1391_MOESM1_ESM.pdf, from the publisher)
# was read as extracted text; its pages 4, 5 and 7 (Supplementary Figures 2, 3 and 5) were also
# looked at as images, to see what the panels plot. No PDF of the main article was supplied,
# so Figures 1 to 7 were read only from their legends and the Results. The paper links no
# analysis code (it names "custom code" in MATLAB with the FieldTrip toolbox), so no code was
# read.
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6b7e2db3-c05e-4ea3-b736-134ec029434c/tool-results/b29498h3c.txt"
}
```

```
1	10.1038-s41378-026-01391-1.supp-41378_2026_1391_MOESM1_ESM.pdf
2	10.1038-s41378-026-01391-1.txt
3	# Claims for Ramachandran, Gao, Lee, Zolotavin, Bray, Yeh, Wang, Luan, Xie, Yu & He (2026),
4	# "High pressure transcranial focused ultrasound stimulation induces parameter-dependent
5	# cell-type specific effects", Microsystems & Nanoengineering, doi:10.1038/s41378-026-01391-1.
6	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
7	# 2026-12-09, protocol as stated in docs/protocol.md (pilot-20).
8	#
9	# Text read. The version of record, open access, as served by Europe PMC (PMC13402670, JATS
10	# flattened to text): Abstract, Introduction, Results, figure legends, Discussion, Conclusion,
11	# Materials and methods. The supplement (41378_2026_1391_MOESM1_ESM.pdf, from the publisher)
12	# was read as extracted text; its pages 4, 5 and 7 (Supplementary Figures 2, 3 and 5) were also
13	# looked at as images, to see what the panels plot. No PDF of the main article was supplied,
14	# so Figures 1 to 7 were read only from their legends and the Results. The paper links no
15	# analysis code (it names "custom code" in MATLAB with the FieldTrip toolbox), so no code was
16	# read.
17	#
18	# Data the paper used, as it reports them (Materials and methods). Ten adult male Wistar rats
19	# (about 300 g), each chronically implanted with a 32-channel flexible nanoelectronic thread
20	# (NET) electrode in S1 (hemisphere not stated; ML -2.5 mm, AP -2 mm, depth 1 mm; 8 groups of 4
[... 786 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/dandi.md; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml | head -150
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
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^findings:/,$p' attempts/fouke-2025-01.yaml | head -60; grep -n "^[a-z_]*:" attempts/fouke-2025-01.yaml; head -40 entries/fouke-2025/README.md; python tools/entry.py --help 2>&1 | head -20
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
[... 106 more lines not kept]
```

**Agent**

Now the dataset survey.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://api.dandiarchive.org/api/dandisets/001363/ | python -m json.tool | head -40; curl -s "https://api.dandiarchive.org/api/dandisets/001363/versions/" | python -m json.tool | grep -E '"version"|"status"|"created"|asset_count|size'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; V=0.260826.1943; curl -s "https://api.dandiarchive.org/api/dandisets/001363/versions/$V/" > meta.json; python -c "
import json;m=json.load(open('meta.json'))
for k in ['description','citation','relatedResource','assetsSummary','keywords','protocol','wasGeneratedBy']: print(k, json.dumps(m.get(k),indent=0)[:2500])
"; curl -s "https://api.dandiarchive.org/api/dandisets/001363/versions/$V/assets/?page_size=1000" > assets.json; python -c "
import json;a=json.load(open('assets.json'));print(a['count'])
for x in a['results']: print(x['path'], round(x['size']/1e6))
" > assetlist.txt; head -80 assetlist.txt
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python -c "
import collections
L=[l.split() for l in open('assetlist.txt').read().splitlines()[1:]]
c=collections.defaultdict(list)
for p,s in L: c[p.split('/')[0]].append(int(s))
for k,v in c.items(): print(k,len(v),sum(v), min(v), max(v))
"; sed -n 80,300p assetlist.txt | grep -v BH670 | head -150
```

```
sub-BH643 14 41810 313 3826
sub-BH625 13 43417 3059 3924
sub-BH589 6 24383 3920 4430
sub-BH627 9 28495 3138 3192
sub-BH633 13 42515 3132 3636
sub-BH670 28 39 1 2
sub-BH671 14 18 1 2
sub-BH672 28 28 1 1
sub-BH673 14 20 1 2
sub-BH674 15 48 3 4
sub-BH675 15 54 3 4
sub-BH680 15 88 4 10
sub-BH677 14 45 3 4
sub-BH678 14 41 0 4
sub-BH694 14 46 2 4
sub-BH695 14 54 3 4
sub-BH696 13 42 3 4
sub-BH703 15 56 3 6
sub-BH671/sub-BH671_ses-20250512T100900_ecephys.nwb 2
sub-BH671/sub-BH671_ses-20250512T102600_ecephys.nwb 2
[... 149 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import pynwb, h5py, remfile, numpy, scipy; print(pynwb.__version__)"; which uv; python --version
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pynwb, h5py, remfile, numpy, scipy; print(pynwb.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'pynwb'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
Python 3.13.18
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q venv && . venv/bin/activate && uv pip install -q pynwb h5py remfile numpy scipy pandas statsmodels scikit-learn matplotlib requests nbformat nbclient ipykernel 2>&1 | tail -3; python -c "import pynwb;print(pynwb.__version__)"
```

```
4.2.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > survey.py <<'EOF'
import json, sys, h5py, remfile, pynwb, numpy as np
a=json.load(open('assets.json'))['results']
def url(p):
    x=[r for r in a if r['path']==p][0]
    return f"https://api.dandiarchive.org/api/assets/{x['asset_id']}/download/"
import requests
for p in sys.argv[1:]:
    u=requests.head(url(p),allow_redirects=True).url
    f=remfile.File(u); h=h5py.File(f,'r')
    io=pynwb.NWBHDF5IO(file=h,load_namespaces=True); n=io.read()
    print('=====',p)
    print('desc',n.session_description,'|',n.identifier,'|',n.session_start_time, '|exp', n.experiment_description)
    print('subj',n.subject)
    print('acq',{k:(type(v).__name__, getattr(v,'data',None).shape if hasattr(v,'data') else None, getattr(v,'rate',None)) for k,v in n.acquisition.items()})
    print('proc',{k:list(v.data_interfaces) for k,v in n.processing.items()})
    print('intervals',list(n.intervals) if n.intervals else None)
    if n.trials is not None: print(n.trials.to_dataframe().head()); print(len(n.trials), n.trials.colnames)
    for k,v in (n.intervals or {}).items(): 
        df=v.to_dataframe(); print(k,len(df), df.columns.tolist()); print(df.head(3))
    if n.units is not None:
        print('units',len(n.units), n.units.colnames)
        for c in n.units.colnames:
            if c not in ('spike_times','waveforms','waveform_mean'): print(' ',c, n.units[c].description, n.units[c][:5])
        print(n.units.to_dataframe().drop(columns=[c for c in ['spike_times','waveform_mean','waveforms'] if c in n.units.colnames]).head())
    print('electrodes', n.electrodes.to_dataframe().head(3) if n.electrodes is not None else None)
    print('stimulus', list(n.stimulus), 'devices', list(n.devices), {k:v.description for k,v in n.devices.items()})
    print('egroups',{k:(v.description,v.location) for k,v in n.electrode_groups.items()})
    print('notes',n.notes, n.lab_meta_data)
EOF
python survey.py sub-BH674/sub-BH674_ses-20250627T154200_ecephys.nwb 2>&1 | head -120
```

```
===== sub-BH674/sub-BH674_ses-20250627T154200_ecephys.nwb
desc Neural Spikes for neural pathways to tFUS | 30_300_50V | 2025-06-27 15:42:00-04:00 |exp None
subj subject pynwb.file.Subject at 0x124879547080320
Fields:
  age: P24W
  age__reference: birth
  description: HSD:WI rat
  sex: M
  species: Rattus norvegicus
  subject_id: BH674

acq {}
proc {}
intervals ['trials']
    start_time  stop_time
id                       
1     2.236785   4.436785
2     4.365926   6.565926
3     6.271959   8.471959
4     8.426619  10.626619
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && time python survey.py sub-BH643/sub-BH643_ses-20241220T182204_ecephys.nwb 2>&1 | head -80
```

```
===== sub-BH643/sub-BH643_ses-20241220T182204_ecephys.nwb
desc Rat Ultrasound Array Stimulation | BH643_1500_200_40V | 2024-12-20 18:22:04-05:00 |exp None
subj subject pynwb.file.Subject at 0x134009627061488
Fields:
  age: P24W
  age__reference: birth
  description: HSD:WI rat
  sex: M
  species: Rattus norvegicus
  subject_id: BH643

acq {'ElectricalSeries': ('ElectricalSeries', (23402496, 32), np.float64(24414.0625))}
proc {}
intervals ['trials']
    start_time  stop_time
id                       
1     0.693985   2.193985
2     2.640609   4.140609
3     4.832420   6.332420
4     6.727148   8.227148
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > survey_all.py <<'EOF'
import json, h5py, remfile, numpy as np, requests
from concurrent.futures import ThreadPoolExecutor
a=json.load(open('assets.json'))['results']
def one(x):
    try:
        u=f"https://api.dandiarchive.org/api/assets/{x['asset_id']}/download/"
        u=requests.head(u,allow_redirects=True).url
        h=h5py.File(remfile.File(u),'r')
        g=lambda k: h[k][()].decode() if k in h and isinstance(h[k][()],bytes) else (str(h[k][()]) if k in h else None)
        r=dict(path=x['path'],size=x['size'],ident=g('identifier'),desc=g('session_description'),start=g('session_start_time'))
        r['device']=[ (k, h['general/devices'][k].attrs.get('description')) for k in h['general/devices']] if 'general/devices' in h else None
        r['ntrials']=h['intervals/trials/id'].shape[0] if 'intervals/trials' in h else None
        if 'intervals/trials' in h:
            st=h['intervals/trials/start_time'][:]; sp=h['intervals/trials/stop_time'][:]
            r['t0']=float(st[0]); r['t1']=float(st[-1]); r['dur']=float(np.median(sp-st)); r['isi']=float(np.median(np.diff(st)))
            r['trialcols']=list(h['intervals/trials'].attrs.get('colnames'))
        r['nunits']=h['units/id'].shape[0] if 'units' in h else None
        if 'units' in h: r['unitcols']=list(h['units'].attrs.get('colnames'))
        r['acq']={k:list(h['acquisition'][k]['data'].shape) for k in h['acquisition']} if 'acquisition' in h else None
        r['elcols']=list(h['general/extracellular_ephys/electrodes'].attrs.get('colnames'))
        r['nel']=h['general/extracellular_ephys/electrodes/id'].shape[0]
        return r
    except Exception as e:
        return dict(path=x['path'],err=repr(e))
with ThreadPoolExecutor(12) as ex: R=list(ex.map(one,a))
json.dump(R,open('survey.json','w'),default=str,indent=0)
EOF
time python survey_all.py; python -c "
import json;R=json.load(open('$TMPDIR/survey.json'))
for r in R: print(r['path'].split('/')[-1][:40], r.get('ident'), r.get('ntrials'), r.get('nunits'), r.get('acq'), r.get('device'), r.get('err',''))
" | head -300
```

```
<persisted-output>
Output too large (33.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6b7e2db3-c05e-4ea3-b736-134ec029434c/tool-results/b5foe0cgb.txt

Preview (first 2KB):
real	1m23.682s
user	0m10.334s
sys	0m1.296s
sub-BH643_ecephys.nwb BH643_4500_67_50V 500 None {'ElectricalSeries': [24889344, 32]} [['array', 'NET probe flexible electrode']] 
sub-BH643_ses-20241220T182204_ecephys.nw BH643_1500_200_40V 479 None {'ElectricalSeries': [23402496, 32]} [['array', 'NET probe flexible electrode']] 
sub-BH643_ses-20241220T174647_ecephys.nw BH643_1500_200_50V 500 None {'ElectricalSeries': [24639488, 32]} [['array', 'NET probe flexible electrode']] 
sub-BH643_ses-20241220T195303_ecephys.nw BH643_4500_67_50V 500 None {'ElectricalSeries': [24889344, 32]} [['array', 'NET probe flexible electrode']] 
sub-BH643_ses-20241220T180423_ecephys.nw BH643_1500_200_10V 499 None {'ElectricalSeries': [24883200, 32]} [['array', 'NET probe flexible electrode']] 
sub-BH643_ses-20241220T184135_ecephys.nw BH643_1500_200_20V 500 None {'ElectricalSeries': [24623104, 32]} [['array', 'NET probe flexible electrode']] 
sub-BH643_ses-20241220T192930_ecephys.nw BH643_30_15000_50V 46 None {'ElectricalSeries': [2441407, 32]} [['array', 'NET probe flexible electrode']] 
sub-BH643_ses-20241220T185844_ecephys.nw BH643_1500_200_30V 500 None {'ElectricalSeries': [29886464, 32]} [['array', 'NET probe flexible electrode']] 
sub-BH643_ses-20241220T201136_ecephys.nw BH643_300_1500_50V 500 None {'ElectricalSeries': [24530944, 32]} [['array', 'NET probe flexible electrode']] 
sub-BH643_ses-20241220T204916_ecephys.nw BH643_1500_40_50V 500 None {'ElectricalSeries': [24522752, 32]} [['array', 'NET probe flexible electrode']] 
sub-BH643_ses-20241220T203059_ecephys.nw BH643_3000_100_50V 500 None {'ElectricalSeries': [24418304, 32]} [['array', 'NET probe flexible electrode']] 
sub-BH643_ses-20241220T210707_ecephys.nw BH643_1500_400_50V 500 None {'ElectricalSerie
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python -c "
import json;R=json.load(open('survey.json'))
for r in R: print(r['path'].split('/')[-1][:40], r.get('ident'), r.get('ntrials'), r.get('nunits'), 'RAW' if r.get('acq') else '', (r.get('device') or [['','']])[0][1][:14], round(r.get('isi') or 0,3), round(r.get('dur') or 0,3), r.get('err',''))
" | cut -c1-150 | sed -n 13,300p
```

```
sub-BH643_ses-20241220T212436_ecephys.nw BH643_1500_4_50V 500 None RAW NET probe flex 2.001 1.5 
sub-BH643_ses-20241220T214216_ecephys.nw BH643_1500_600_50V 500 None RAW NET probe flex 1.983 1.5 
sub-BH625_ses-20241206T171750_ecephys.nw BH625_1500_200_40 500 None RAW NET probe flex 2.005 1.5 
sub-BH625_ses-20241206T173511_ecephys.nw BH625_1500_200_50V 500 None RAW NET probe flex 1.991 1.5 
sub-BH625_ses-20241206T175258_ecephys.nw BH625_1500_200_20V 500 None RAW NET probe flex 2.006 1.5 
sub-BH625_ses-20241206T181131_ecephys.nw BH625_1500_200_10V 500 None RAW NET probe flex 1.998 1.5 
sub-BH625_ses-20241206T165513_ecephys.nw BH625_1500_200_30V 500 None RAW NET probe flex 2.488 1.5 
sub-BH625_ses-20241206T185716_ecephys.nw BH625_4500_67_50V 484 None RAW NET probe flex 2.017 1.5 
sub-BH625_ses-20241206T183243_ecephys.nw BH625_3000_100_50V 500 None RAW NET probe flex 2.002 1.5 
sub-BH625_ses-20241206T193900_ecephys.nw BH625_300_1500_50V 500 None RAW NET probe flex 1.99 1.5 
sub-BH625_ses-20241206T195713_ecephys.nw BH625_30_15000_50V 500 None RAW NET probe flex 1.999 1.5 
sub-BH625_ses-20241206T201624_ecephys.nw BH625_1500_400_50V 500 None RAW NET probe flex 2.006 1.5 
sub-BH625_ses-20241206T211421_ecephys.nw BH625_1500_4_50V 500 None RAW NET probe flex 2.011 1.5 
sub-BH625_ses-20241206T203504_ecephys.nw BH625_1500_40_50V 500 None RAW NET probe flex 1.994 1.5 
sub-BH625_ses-20241206T205339_ecephys.nw BH625_1500_600_50V 500 None RAW NET probe flex 1.991 1.5 
sub-BH589_ses-20240827T165537_ecephys.nw BH589_1500_200_67_40V 500 None RAW NET probe flex 2.511 1.5 
sub-BH589_ses-20240827T171808_ecephys.nw BH589_1500_200_67_15V 500 None RAW NET probe flex 2.504 1.5 
sub-BH589_ses-20240827T160457_ecephys.nw BH589_1500_200_67_25V 500 None RAW NET probe flex 2.49 1.5 
sub-BH589_ses-20240827T162730_ecephys.nw BH589_1500_200_67_30V 500 None RAW NET probe flex 2.494 1.5 
sub-BH589_ses-20240827T180306_ecephys.nw BH589_1500_400_67_40V 500 None RAW NET probe flex 2.509 1.5 
[... 237 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python survey.py sub-BH677/sub-BH677_ses-20250903T142007.nwb 2>&1 | head -60; wc -c paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41378-026-01391-1.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && pip list 2>/dev/null | grep -i pdf; python -c "import pypdf" 2>&1; which pdftotext
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . venv/bin/activate && cat > walk.py <<'EOF'
import json,sys,h5py,remfile,requests
a={r['path']:r for r in json.load(open('assets.json'))['results']}
for p in sys.argv[1:]:
    u=requests.head(f"https://api.dandiarchive.org/api/assets/{a[p]['asset_id']}/download/",allow_redirects=True).url
    h=h5py.File(remfile.File(u),'r'); print('=====',p)
    def v(n,o):
        if isinstance(o,h5py.Dataset):
            s=''
            if o.size<5: s=o[()]
            print(' ',n,o.shape,o.dtype,o.chunks,o.compression, s, dict(o.attrs).get('unit',''), dict(o.attrs).get('conversion',''), str(dict(o.attrs).get('description',''))[:80])
    h.visititems(v)
EOF
python walk.py sub-BH674/sub-BH674_ses-20250627T154200_ecephys.nwb sub-BH677/sub-BH677_ses-20250903T142007.nwb sub-BH643/sub-BH643_ses-20241220T174647_ecephys.nwb 2>&1 | grep -v "specifications"
```

```
Wed Dec  9 17:58:50 UTC 2026
===== sub-BH674/sub-BH674_ses-20250627T154200_ecephys.nwb
  file_create_date (1,) object (1,) None [b'2025-09-02T23:40:52.552204-04:00']   
  general/extracellular_ephys/electrodes/filtering (32,) object None None    my description
  general/extracellular_ephys/electrodes/group (32,) object None None    my description
  general/extracellular_ephys/electrodes/group_name (32,) object None None    my description
  general/extracellular_ephys/electrodes/id (32,) int64 None None    
  general/extracellular_ephys/electrodes/imp (32,) float64 None None    my description
  general/extracellular_ephys/electrodes/location (32,) object None None    my description
  general/extracellular_ephys/electrodes/x (32,) float64 None None    my description
  general/extracellular_ephys/electrodes/y (32,) float64 None None    my description
  general/extracellular_ephys/electrodes/z (32,) float64 None None    my description
  general/institution () object None None b'Carnegie Mellon University'   
  general/subject/age () object None None b'P24W'   
  general/subject/description () object None None b'HSD:WI rat'   
  general/subject/sex () object None None b'M'   
  general/subject/species () object None None b'Rattus norvegicus'   
  general/subject/subject_id () object None None b'BH674'   
  identifier () object None None b'30_300_50V'   
  intervals/trials/id (500,) int64 None None    
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import json,h5py,remfile,requests,numpy as np
a={r['path']:r for r in json.load(open('assets.json'))['results']}
def op(p):
    u=requests.head(f"https://api.dandiarchive.org/api/assets/{a[p]['asset_id']}/download/",allow_redirects=True).url
    return h5py.File(remfile.File(u),'r')
h=op('sub-BH677/sub-BH677_ses-20250903T142007.nwb'); print(h['general/keywords'][:])
st=h['units/spike_times'][:]; print(st.min(), st.max())
for p in ['sub-BH674/sub-BH674_ses-20250627T154200_ecephys.nwb','sub-BH643/sub-BH643_ses-20241220T174647_ecephys.nwb','sub-BH670/sub-BH670_ses-20250505T131700_ecephys.nwb']:
    h=op(p); e=h['general/extracellular_ephys/electrodes']
    print(p, 'x',e['x'][:], 'y',e['y'][:], 'z', e['z'][:5], e['location'][:2], e['filtering'][:2], e['imp'][:3])
    st=h['units/spike_times'][:] if 'units' in h else None
    if st is not None: print('spikes', st.min(), st.max(), 'trials', h['intervals/trials/start_time'][[0,-1]])
EOF
```

```
[b'NEX' b'spikes' b'units' b'ultrasound' b'somatosensory']
0.0017203244040304743 1108.6375440321128
sub-BH674/sub-BH674_ses-20250627T154200_ecephys.nwb x [1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 2. 2. 2. 2. 2. 2. 2. 2. 2. 2. 2. 2. 3. 3.
 3. 3. 3. 3. 3. 3. 3. 3.] y [10. 11.  9.  8.  7.  6.  5.  4.  3.  2.  1.  3.  5.  7.  9. 11. 12. 10.
  8.  6.  4.  2.  2.  3.  4.  5.  6.  7.  8.  9. 11. 10.] z [0. 0. 0. 0. 0.] [b'unknown' b'unknown'] [b'unknown' b'unknown'] [nan nan nan]
spikes 0.0049152 1008.05709824 trials [   2.23678464 1002.164224  ]
sub-BH643/sub-BH643_ses-20241220T174647_ecephys.nwb x [24.73  0.   24.73  0.   24.73  0.   24.73  0.   24.7   0.   24.73  0.
 24.73  0.   24.73  0.   24.73  0.   24.73  0.   24.73  0.   24.73  0.
 24.73  0.   24.73  0.   24.73  0.   24.73  0.  ] y [  0.  25.  50.  75. 100. 125. 150. 175. 200. 225. 250. 275. 300. 325.
 350. 375. 400. 425. 450. 475. 500. 525. 550. 575. 600. 625. 650. 675.
 700. 725. 750. 775.] z [0. 0. 0. 0. 0.] [b'unknown' b'unknown'] [b'unknown' b'unknown'] [nan nan nan]
sub-BH670/sub-BH670_ses-20250505T131700_ecephys.nwb x [1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 2. 2. 2. 2. 2. 2. 2. 2. 2. 2. 2. 2. 3. 3.
 3. 3. 3. 3. 3. 3. 3. 3.] y [10. 11.  9.  8.  7.  6.  5.  4.  3.  2.  1.  3.  5.  7.  9. 11. 12. 10.
  8.  6.  4.  2.  2.  3.  4.  5.  6.  7.  8.  9. 11. 10.] z [0. 0. 0. 0. 0.] [b'unknown' b'unknown'] [b'unknown' b'unknown'] [nan nan nan]
spikes 0.00155648 1096.55740416 trials [   1.585152   1002.05891584]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u; ls schemas; python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
print(json.dumps(s,indent=1)[:9000] if s else 'none')
EOF
```

```
Wed Dec  9 17:59:36 UTC 2026
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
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
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > dup.py <<'EOF'
import json,h5py,remfile,requests,numpy as np,hashlib,time
from concurrent.futures import ThreadPoolExecutor
A=json.load(open('assets.json'))['results']
def op(x):
    u=requests.head(f"https://api.dandiarchive.org/api/assets/{x['asset_id']}/download/",allow_redirects=True).url
    return h5py.File(remfile.File(u),'r')
def one(x):
    if x['size']>1e9: return None
    h=op(x); st=h['units/spike_times'][:]; ix=h['units/spike_times_index'][:]
    tr=h['intervals/trials/start_time'][:] if 'intervals/trials' in h else None
    units=np.split(st,ix[:-1])
    hs=[hashlib.md5(np.round(u,5).tobytes()).hexdigest() for u in units]
    return dict(path=x['path'],ident=h['identifier'][()].decode(),n=len(units),hashes=hs,ntr=None if tr is None else len(tr),
      trh=None if tr is None else hashlib.md5(np.round(tr,4).tobytes()).hexdigest(), tmax=float(st.max()), nspk=len(st))
t=time.time()
with ThreadPoolExecutor(12) as ex: R=[r for r in ex.map(one,A) if r]
print(time.time()-t)
json.dump(R,open('units_survey.json','w'))
from collections import defaultdict
d=defaultdict(list)
for r in R:
    for i,hh in enumerate(r['hashes']): d[hh].append((r['path'].split('/')[-1],i))
dups=[v for v in d.values() if len(v)>1]
print('dup units',len(dups)); 
files=defaultdict(int)
for v in dups:
    files[tuple(sorted(set(p for p,_ in v)))]+=1
for k,c in files.items(): print(c,k)
tr=defaultdict(list)
for r in R:
    if r['trh']: tr[r['trh']].append(r['path'])
print([v for v in tr.values() if len(v)>1])
for r in R:
    if r['ntr'] is None: print(r['path'].split('/')[-1], r['ident'], r['n'], round(r['tmax']))
EOF
python dup.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/dup.py", line 16, in <module>
    with ThreadPoolExecutor(12) as ex: R=[r for r in ex.map(one,A) if r]
                                                     ~~~~~~^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 625, in result_iterator
    yield _result_or_cancel(fs.pop())
          ~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 318, in _result_or_cancel
    return fut.result(timeout)
           ~~~~~~~~~~^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 460, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 402, in __get_result
    raise self._exception
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/thread.py", line 59, in run
    result = self.fn(*self.args, **self.kwargs)
  File "/tmp/claude-1001/dup.py", line 9, in one
    h=op(x); st=h['units/spike_times'][:]; ix=h['units/spike_times_index'][:]
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && sed -i "s/    h=op(x); st=/    h=op(x)\n    if 'units' not in h: return dict(path=x['path'],ident=h['identifier'][()].decode(),n=0,hashes=[],ntr=None,trh=None,tmax=0,nspk=0,keys=list(h.keys()))\n    st=/" dup.py && python dup.py
```

```
89.09620523452759
dup units 3
2 ('sub-BH677_ses-20250903T144329.nwb',)
1 ('sub-BH696_ses-20250915T200828.nwb',)
[['sub-BH670/sub-BH670_ses-20250606T163400_ecephys.nwb', 'sub-BH670/sub-BH670_ses-20250609T212700_ecephys.nwb'], ['sub-BH670/sub-BH670_ses-20250609T185800_ecephys.nwb', 'sub-BH673/sub-BH673_ses-20250609T190600_ecephys.nwb'], ['sub-BH670/sub-BH670_ses-20250609T204600_ecephys.nwb', 'sub-BH672/sub-BH672_ses-20250603T191100_ecephys.nwb'], ['sub-BH672/sub-BH672_ses-20250603T174600_ecephys.nwb', 'sub-BH673/sub-BH673_ses-20250609T201100_ecephys.nwb']]
sub-BH643_ses-20241220T192930_ecephys.nwb BH643_30_15000_50V 0 0
sub-BH677_ses-20250903T142007.nwb BH677_30_300_10v 96 1109
sub-BH677_ses-20250903T142439.nwb BH677_30_300_20v 96 1080
sub-BH677_ses-20250903T143030.nwb BH677_30_300_30v 96 1028
sub-BH677_ses-20250903T143728.nwb BH677_30_300_40v 96 1059
sub-BH677_ses-20250903T144329.nwb BH677_30_300_50v 96 1005
sub-BH677_ses-20250903T144757.nwb BH677_30_15000_10V 96 1007
sub-BH677_ses-20250903T145205.nwb BH677_300_15000_10V 96 1018
sub-BH677_ses-20250903T145629.nwb BH677_1500_6_10v 96 1012
sub-BH677_ses-20250903T150357.nwb BH677_1500_60_10v 96 1005
sub-BH677_ses-20250903T151109.nwb BH677_1500_300_10v 96 1015
sub-BH677_ses-20250903T151722.nwb BH677_1500_600_10v 96 1025
sub-BH677_ses-20250903T152412.nwb BH677_1500_900_10v 96 1078
sub-BH677_ses-20250911T230348.nwb BH677_3000_150_10v 96 1141
sub-BH677_ses-20250911T230737.nwb BH677_4500_100_10v 96 1028
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . venv/bin/activate && cat > psth.py <<'EOF'
import json,h5py,remfile,requests,numpy as np
from concurrent.futures import ThreadPoolExecutor
A={r['path']:r for r in json.load(open('assets.json'))['results']}
R=json.load(open('units_survey.json'))
def op(p):
    u=requests.head(f"https://api.dandiarchive.org/api/assets/{A[p]['asset_id']}/download/",allow_redirects=True).url
    return h5py.File(remfile.File(u),'r')
def psth(p):
    h=op(p); st=h['units/spike_times'][:]; tr=h['intervals/trials/start_time'][:]
    e=np.arange(-0.5,1.5001,0.01)
    c=np.zeros(len(e)-1)
    for t in tr: c+=np.histogram(st-t,e)[0]
    c=c/len(tr)/0.01
    return p,c
sel=[r['path'] for r in R if r['ntr'] and ('50V' in r['ident'] or 'control' in r['ident'] or '1500_600_10V' in r['ident'])]
with ThreadPoolExecutor(12) as ex: out=list(ex.map(psth,sel))
e=np.arange(-0.5,1.5,0.01)
for p,c in out:
    b=c[:50].mean(); 
    pk=np.argmax(c); z=(c-b)/ (c[:50].std()+1e-9)
    print(p.split('/')[-1][:32], [r['ident'] for r in R if r['path']==p][0].ljust(16), 'base %.0f'%b, 'peak at %.2f'%e[pk], 'ratio %.2f'%(c[pk]/b), ' 0-70ms %.2f'%(c[50:57].mean()/b), ' 200-270 %.2f'%(c[70:77].mean()/b), ' -.2-0 %.2f'%(c[30:50].mean()/b))
EOF
python psth.py
```

```
Wed Dec  9 18:01:43 UTC 2026
sub-BH670_ses-20250505T134500_ec 30_15000_50V     base 196 peak at 0.00 ratio 1.45  0-70ms 1.11  200-270 1.17  -.2-0 1.01
sub-BH670_ses-20250505T141700_ec 1500_400_50V     base 163 peak at 0.00 ratio 3.45  0-70ms 3.06  200-270 1.81  -.2-0 0.98
sub-BH670_ses-20250505T142600_ec 1500_40_50V      base 139 peak at 0.27 ratio 2.54  0-70ms 1.37  200-270 1.97  -.2-0 0.96
sub-BH670_ses-20250505T143500_ec 1500_4_50V       base 177 peak at -0.45 ratio 1.23  0-70ms 0.99  200-270 0.94  -.2-0 0.97
sub-BH670_ses-20250505T144100_ec 1500_600_50V     base 177 peak at 0.25 ratio 2.79  0-70ms 1.18  200-270 2.35  -.2-0 0.96
sub-BH670_ses-20250510T121500_ec control          base 146 peak at -0.46 ratio 1.18  0-70ms 1.00  200-270 0.99  -.2-0 0.93
sub-BH670_ses-20250510T122700_ec 3000_100_50V     base 129 peak at 0.00 ratio 5.67  0-70ms 5.35  200-270 1.80  -.2-0 0.98
sub-BH670_ses-20250510T132900_ec 300_1500_50V     base 112 peak at 0.23 ratio 2.06  0-70ms 1.63  200-270 1.90  -.2-0 0.99
sub-BH670_ses-20250510T133800_ec 4500_100_50V     base 105 peak at 0.02 ratio 3.16  0-70ms 2.92  200-270 2.23  -.2-0 1.01
sub-BH670_ses-20250512T234700_ec 1500_200_50V     base 99 peak at 0.01 ratio 9.00  0-70ms 8.59  200-270 2.10  -.2-0 0.98
sub-BH670_ses-20250606T174000_ec 1500_600_10V     base 75 peak at 0.00 ratio 1.60  0-70ms 1.45  200-270 0.99  -.2-0 0.99
sub-BH670_ses-20250609T212700_ec 30_300_50V       base 65 peak at 0.03 ratio 1.77  0-70ms 1.28  200-270 1.39  -.2-0 0.98
sub-BH671_ses-20250512T100900_ec 1500_40_50V      base 123 peak at 0.24 ratio 2.55  0-70ms 1.64  200-270 2.42  -.2-0 0.99
sub-BH671_ses-20250512T111700_ec 1500_200_50V     base 66 peak at 0.00 ratio 4.09  0-70ms 3.82  200-270 2.65  -.2-0 0.98
sub-BH671_ses-20250512T180800_ec 1500_600_50V     base 84 peak at 0.00 ratio 4.29  0-70ms 4.14  200-270 1.64  -.2-0 0.97
sub-BH671_ses-20250512T183100_ec 300_1500_50V     base 96 peak at 0.26 ratio 2.59  0-70ms 1.90  200-270 2.26  -.2-0 1.00
sub-BH671_ses-20250512T
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > rawtest.py <<'EOF'
import json,h5py,remfile,requests,numpy as np,time,resource
A={r['path']:r for r in json.load(open('assets.json'))['results']}
p='sub-BH643/sub-BH643_ses-20241220T174647_ecephys.nwb'
u=requests.head(f"https://api.dandiarchive.org/api/assets/{A[p]['asset_id']}/download/",allow_redirects=True).url
h=h5py.File(remfile.File(u),'r'); d=h['acquisition/ElectricalSeries/data']; fs=24414.0625
print(d.attrs.get('conversion'), d.attrs.get('unit'), h['acquisition/ElectricalSeries'].attrs.get('rate') if 'rate' in h['acquisition/ElectricalSeries'].attrs else h['acquisition/ElectricalSeries/starting_time'].attrs['rate'])
tr=h['intervals/trials/start_time'][:]
t=time.time(); X=[]
for s in tr[:50]:
    i=int(round((s-0.5)*fs)); X.append(d[i:i+int(1.0*fs)])
print('50 trials 1 s each',time.time()-t, X[0].shape, X[0].dtype, np.percentile(np.abs(X[0]),[50,99,100]))
X=np.array(X); print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e3,'MB')
pre=X[:,:int(0.5*fs)]; 
m=X.mean(0)  # trial average
for nm,a,b in [('base',0,int(0.067*fs)),('stim',int(0.5*fs),int(0.567*fs))]:
    seg=X[:,a:b]; print(nm,'rms',np.sqrt((seg**2).mean()), 'avg p2p',np.ptp(m[a:b],axis=0).mean())
EOF
python rawtest.py
```

```
1.0 volts 24414.0625
50 trials 1 s each 5.472742557525635 (24414, 32) float32 [7.61953402e-06 3.65525722e-05 3.93432478e-04]
532.684 MB
base rms 1.1760579e-05 avg p2p 1.0646859e-05
stim rms 1.5195493e-05 avg p2p 3.37841e-05
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/fouke-2025 && python -c "
import json;nb=json.load(open('reproduce_fouke_2025.ipynb'))
print(nb['metadata'])
for c in nb['cells'][:8]: print('---',c['cell_type'],c['metadata'].get('tags'),''.join(c['source'])[:700])
print(len(nb['cells']))
"; sed -n 1,60p omr.py
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
--- markdown None # Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data statement points to a GitLab repository
that holds code only). This is the only published version. 
--- code None import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
[... 123 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/ramachandran-2026/tfus.py",
 "content": "\"\"\"Loading and measures for dandiset 001363 (tFUS of rat S1 recorded with a flexible electrode).\n\nRamachandran et al. (2026), Microsystems & Nanoengineering, doi:10.1038/s41378-026-01391-1.\n\nThe dandiset holds three kinds of NWB file, read here by streaming from the archive at the pinned\nversion (nothing is written to disk):\n\n- raw: an ElectricalSeries of 32 channels at 24414.0625 Hz (float32, volts) and a trials table,\n  no units (subjects BH589, BH625, BH627, BH633, BH643);\n- units: spike times of sorted units and a trials table, no waveforms and no raw traces\n  (subjects BH670 to BH675 and BH680);\n- units_no_trials: spike times only (subjects BH677, BH678 and BH694 to BH703).\n\nWhere the parameters come from:\n\n- Response windows, time-locked 0 to 67 ms and delayed 201 to 268 ms after the ultrasound\n  trigger, and the baseline, the mean rate in the 0.5 s before it: the claims file header\n  (Response), from Materials and methods, Electrophysiology, paragraph 3. The response is the\n  window rate as a percent of the baseline rate. Spikes are counted in the exact window\n  (reading W1 of the claims file); this module computes W2 (PSTH bins of 35.7 ms from -0.5 s\n  that overlap the window, Figure 7 legend) too.\n- Trials: the first 500 (reading T1), and all (T2).\n- A unit with no baseline spike is left out (claims file header, Units; a standard choice).\n- That a trial's `start_time` is the ultrasound trigger is checked in the notebook (population\n  PSTH), not assumed.\n- Conditions are coded only in each file's `identifier` as PRF_N_VOLTAGE. N is the tone burst\n  duration in microseconds in some files and the number of 1.5 MHz cycles per pulse in others\n  (`parse_identifier`); the reading kept is the one that gives a duty cycle of the paper's\n  design (0.6, 6, 30, 60 or 90%, the last from the dandiset description). For `1500_600` both\n  readings do (90% as microseconds, 60% as cycles); it is read as microseconds at 50 V, where the\n  other files of the series are in microseconds (4, 40, 200, 400), and as cycles at 10 V, where\n  they are in cycles (6, 60, 300, 900). This is an assumption, stated in the notebook.\n- Voltage to pressure: 10, 20, 30, 40 and 50 V are taken as 100, 400, 700, 1000 and 1300 kPa,\n  in order (an assumption: Materials and methods say pressure was set by the input voltage and\n  give the five pressures, but not the voltages).\n\"\"\"\n\nfrom __future__ import annotations\n\nimport re\nfrom concurrent.futures import ThreadPoolExecutor\n\nimport h5py\nimport numpy as np\nimport pandas as pd\nimport remfile\nimport requests\n\nDANDISET_ID = \"001363\"\nDANDISET_VERSION = \"0.260826.1943\"\nAPI = \"https://api.dandiarchive.org/api\"\n\nF0_HZ = 1.5e6                       # fundamental frequency (Materials and methods)\nTIME_LOCKED = (0.0, 0.067)          # s, Electrophysiology paragraph 3\nDELAYED = (0.201, 0.268)            # s, Electrophysiology paragraph 3\nBASELINE = (-0.5, 0.0)              # s, Electrophysiology paragraph 3\nPSTH_BIN = 0.0357                   # s, Figure 7 legend\nN_TRIALS_T1 = 500                   # reading T1 of the claims file\nVOLT_TO_KPA = {10: 100, 20: 400, 30: 700, 40: 1000, 50: 1300}   # assumption, see docstring\nDESIGN_DC = (0.6, 6.0, 30.0, 60.0, 90.0)\n\n\ndef assets() -> pd.DataFrame:\n    \"\"\"Every asset of the pinned version: path, size in bytes, asset id, subject.\"\"\"\n    url = f\"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=1000\"\n    rows = []\n    while url:\n        page = requests.get(url, timeout=60).json()\n        rows += [{\"path\": a[\"path\"], \"size\": a[\"size\"], \"asset_id\": a[\"asset_id\"]} for a in page[\"results\"]]\n        url = page.get(\"next\")\n    df = pd.DataFrame(rows)\n    df[\"subject\"] = df.path.str.split(\"/\").str[0].str.replace(\"sub-\", \"\", regex=False)\n    return df\n\n\ndef version_metadata() -> dict:\n    return requests.get(f\"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/\", timeout=60).json()\n\n\ndef open_asset(asset_id: str) -> h5py.File:\n    url = requests.head(f\"{API}/assets/{asset_id}/download/\", allow_redirects=True, timeout=60).url\n    return h5py.File(remfile.File(url), \"r\")\n\n\ndef _str(h, key):\n    if key not in h:\n        return None\n    v = h[key][()]\n    if isinstance(v, np.ndarray):\n        v = v[0]\n    return v.decode() if isinstance(v, bytes) else str(v)\n\n\ndef parse_identifier(ident: str) -> dict:\n    \"\"\"PRF (Hz), duty cycle (%), voltage and pressure from an identifier such as BH670_1500_200_50V.\n\n    Returns kind 'sham' for 'control'. N is read as microseconds or as cycles of 1.5 MHz, whichever\n    gives a duty cycle of the design; `n_unit` says which. See the module docstring.\n    \"\"\"\n    s = ident.lower()\n    if s.endswith(\"control\"):\n        return {\"kind\": \"sham\", \"prf\": np.nan, \"n\": np.nan, \"volt\": np.nan, \"dc\": np.nan, \"n_unit\": None,\n                \"kpa\": np.nan}\n    parts = re.findall(r\"\\d+\", re.sub(r\"^bh\\d+_\", \"\", s))\n    m = re.search(r\"(\\d+)v$\", s)\n    volt = int(m.group(1))\n    prf, n = int(parts[0]), int(parts[1])\n    dc_us = round(100 * n * 1e-6 * prf, 1)\n    dc_cyc = round(100 * n / F0_HZ * prf, 1)\n    ok_us = any(abs(dc_us - d) < 0.05 * d for d in DESIGN_DC)\n    ok_cyc = any(abs(dc_cyc - d) < 0.05 * d for d in DESIGN_DC)\n    if ok_us and ok_cyc:          # 1500_600: microseconds at 50 V, cycles at 10 V (docstring)\n        unit = \"us\" if volt == 50 else \"cycles\"\n    elif ok_us:\n        unit = \"us\"\n    elif ok_cyc:\n        unit = \"cycles\"\n    else:\n        unit = None\n    dc = dc_us if unit == \"us\" else dc_cyc if unit == \"cycles\" else np.nan\n    return {\"kind\": \"us\", \"prf\": prf, \"n\": n, \"volt\": volt, \"n_unit\": unit, \"dc\": dc,\n            \"dc_if_us\": dc_us, \"dc_if_cycles\": dc_cyc, \"kpa\": VOLT_TO_KPA.get(volt, np.nan)}\n\n\ndef file_info(row) -> dict:\n    \"\"\"Metadata and shapes of one file, without reading its arrays.\"\"\"\n    h = open_asset(row.asset_id)\n    info = {\"path\": row.path, \"subject\": row.subject, \"size_mb\": row.size / 1e6,\n            \"identifier\": _str(h, \"identifier\"), \"session_start\": _str(h, \"session_start_time\"),\n            \"session_description\": _str(h, \"session_description\"),\n            \"device\": \"; \".join(str(h[\"general/devices\"][k].attrs.get(\"description\", k))\n                                for k in h[\"general/devices\"]) if \"general/devices\" in h else None,\n            \"n_trials\": h[\"intervals/trials/id\"].shape[0] if \"intervals/trials\" in h else None,\n            \"n_units\": h[\"units/id\"].shape[0] if \"units\" in h else None,\n            \"unit_columns\": \",\".join(h[\"units\"].attrs.get(\"colnames\", [])) if \"units\" in h else None,\n            \"raw_shape\": tuple(h[\"acquisition/ElectricalSeries/data\"].shape)\n            if \"acquisition/ElectricalSeries\" in h else None,\n            \"has_electrodes\": \"general/extracellular_ephys/electrodes\" in h}\n    if \"intervals/trials\" in h:\n        st = h[\"intervals/trials/start_time\"][:]\n        sp = h[\"intervals/trials/stop_time\"][:]\n        info.update(trial_len=float(np.median(sp - st)), iti_median=float(np.median(np.diff(st))),\n                    iti_min=float(np.diff(st).min()), iti_max=float(np.diff(st).max()))\n    if \"general/extracellular_ephys/electrodes\" in h:\n        e = h[\"general/extracellular_ephys/electrodes\"]\n        info[\"electrode_x_values\"] = len(np.unique(e[\"x\"][:]))\n    info[\"kind\"] = (\"raw\" if info[\"raw_shape\"] else \"units\" if info[\"n_trials\"] else \"units_no_trials\")\n    return info\n\n\ndef survey(df: pd.DataFrame, workers: int = 12) -> pd.DataFrame:\n    with ThreadPoolExecutor(workers) as ex:\n        rows = list(ex.map(file_info, df.itertuples()))\n    out = pd.DataFrame(rows)\n    cond = pd.DataFrame([parse_identifier(i) for i in out.identifier])\n    return pd.concat([out, cond], axis=1)\n\n\ndef load_units(row) -> dict:\n    \"\"\"Spike trains (list of arrays, s) and trial start times (s) of one units file.\"\"\"\n    h = open_asset(row.asset_id)\n    st = h[\"units/spike_times\"][:] if \"units\" in h else np.array([])\n    ix = h[\"units/spike_times_index\"][:] if \"units\" in h else np.array([], dtype=int)\n    trains = np.split(st, ix[:-1].astype(int)) if len(ix) else []\n    trials = h[\"intervals/trials/start_time\"][:] if \"intervals/trials\" in h else None\n    return {\"path\": row.path, \"subject\": row.subject, \"identifier\": _str(h, \"identifier\"),\n            \"trains\": trains, \"trials\": trials}\n\n\ndef load_all_units(df: pd.DataFrame, workers: int = 12) -> list[dict]:\n    with ThreadPoolExecutor(workers) as ex:\n        return list(ex.map(load_units, df.itertuples()))\n\n\ndef window_counts(train: np.ndarray, trials: np.ndarray, window: tuple[float, float]) -> np.ndarray:\n    \"\"\"Spikes of one unit in [t + a, t + b) for each trial start t.\"\"\"\n    a, b = window\n    lo = np.searchsorted(train, trials + a)\n    hi = np.searchsorted(train, trials + b)\n    return hi - lo\n\n\ndef _bins_window(window):\n    \"\"\"W2: the 35.7 ms PSTH bins from -0.5 s that overlap the window, as one interval.\"\"\"\n    edges = BASELINE[0] + PSTH_BIN * np.arange(0, int(2.0 / PSTH_BIN) + 2)\n    i0 = np.searchsorted(edges, window[0], side=\"right\") - 1\n    i1 = np.searchsorted(edges, window[1], side=\"left\")\n    return float(edges[i0]), float(edges[i1])\n\n\ndef responses(rec: dict, n_trials: int | None = N_TRIALS_T1, bins: bool = False) -> pd.DataFrame:\n    \"\"\"Per unit: baseline rate (Hz) and time-locked and delayed responses (% of baseline).\"\"\"\n    tr = rec[\"trials\"][:n_trials] if n_trials else rec[\"trials\"]\n    wl = _bins_window(TIME_LOCKED) if bins else TIME_LOCKED\n    wd = _bins_window(DELAYED) if bins else DELAYED\n    rows = []\n    for i, train in enumerate(rec[\"trains\"]):\n        base = window_counts(train, tr, BASELINE).sum() / (len(tr) * (BASELINE[1] - BASELINE[0]))\n        tl = window_counts(train, tr, wl).sum() / (len(tr) * (wl[1] - wl[0]))\n        dl = window_counts(train, tr, wd).sum() / (len(tr) * (wd[1] - wd[0]))\n        rows.append({\"unit\": i, \"n_spikes\": len(train), \"baseline_hz\": base,\n                     \"time_locked\": 100 * tl / base if base > 0 else np.nan,\n                     \"delayed\": 100 * dl / base if base > 0 else np.nan})\n    df = pd.DataFrame(rows)\n    df[\"path\"], df[\"subject\"], df[\"identifier\"] = rec[\"path\"], rec[\"subject\"], rec[\"identifier\"]\n    df[\"n_trials_used\"] = len(tr)\n    return df\n\n\ndef population_psth(rec: dict, edges: np.ndarray, shift: float = 0.0) -> np.ndarray:\n    \"\"\"Summed rate over the units of one file (Hz), aligned to trial start + shift.\"\"\"\n    tr = rec[\"trials\"] + shift\n    c = np.zeros(len(edges) - 1)\n    for train in rec[\"trains\"]:\n        for k in range(len(edges) - 1):\n            c[k] += (np.searchsorted(train, tr + edges[k + 1]) - np.searchsorted(train, tr + edges[k])).sum()\n    return c / (len(tr) * np.diff(edges))\n\n\ndef raw_windows(asset_id: str, window: tuple[float, float], n_trials: int | None = None,\n                shift: float = 0.0) -> tuple[np.ndarray, float, np.ndarray]:\n    \"\"\"Raw traces (trials x samples x 32, volts) in a window around each trial start + shift.\n\n    The data are stored contiguous (unchunked), so each window is one byte range.\n    \"\"\"\n    h = open_asset(asset_id)\n    es = h[\"acquisition/ElectricalSeries\"]\n    fs = float(es[\"starting_time\"].attrs[\"rate\"])\n    d = es[\"data\"]\n    tr = h[\"intervals/trials/start_time\"][:]\n    tr = tr[:n_trials] if n_trials else tr\n    n = int(round((window[1] - window[0]) * fs))\n    out = []\n    for t in tr + shift:\n        i = int(round((t + window[0]) * fs))\n        if i < 0 or i + n > d.shape[0]:\n            continue\n        out.append(d[i:i + n])\n    return np.asarray(out), fs, tr\n\n\ndef spectral_ratio(segments: np.ndarray, fs: float, f: float = 1500.0) -> float:\n    \"\"\"Amplitude at f (largest bin within 5 Hz) over the median amplitude from 1000 to 2000 Hz.\n\n    The segments (trials x samples, one channel) are concatenated before the single-sided\n    amplitude spectrum (reading F2 of claim fig1m-vibration-peak).\n    \"\"\"\n    x = segments.reshape(-1)\n    x = x - x.mean()\n    amp = 2 * np.abs(np.fft.rfft(x)) / len(x)\n    fr = np.fft.rfftfreq(len(x), 1 / fs)\n    peak = amp[(fr >= f - 5) & (fr <= f + 5)].max()\n    ref = np.median(amp[(fr >= 1000) & (fr <= 2000)])\n    return float(peak / ref)\n"
}
```

```
File created successfully at: entries/ramachandran-2026/tfus.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026 && . $TMPDIR/venv/bin/activate && python - <<'EOF'
import time, tfus, pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_rows',300)
t=time.time(); A=tfus.assets(); S=tfus.survey(A); print(time.time()-t)
S.to_pickle('/tmp/claude-1001/S.pkl')
print(S.groupby('kind').agg(files=('path','size'),subjects=('subject','nunique')))
print(S[['identifier','prf','n','volt','n_unit','dc','dc_if_us','dc_if_cycles']].drop_duplicates(subset=['prf','n','volt']).sort_values(['prf','n','volt']).to_string())
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
  File "entries/ramachandran-2026/tfus.py", line 155, in survey
    cond = pd.DataFrame([parse_identifier(i) for i in out.identifier])
                         ~~~~~~~~~~~~~~~~^^^
  File "entries/ramachandran-2026/tfus.py", line 106, in parse_identifier
    volt = int(m.group(1))
               ^^^^^^^
AttributeError: 'NoneType' object has no attribute 'group'
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/ramachandran-2026/tfus.py",
 "old_string": "    parts = re.findall(r\"\\d+\", re.sub(r\"^bh\\d+_\", \"\", s))\n    m = re.search(r\"(\\d+)v$\", s)\n    volt = int(m.group(1))\n    prf, n = int(parts[0]), int(parts[1])",
 "new_string": "    # PRF_N_VOLTAGE; the voltage is the last number, its \"V\" is missing in one file\n    # (BH625_1500_200_40), and BH589 files carry the 67 ms duration as a third number.\n    parts = re.findall(r\"\\d+\", re.sub(r\"^bh\\d+_\", \"\", s))\n    prf, n, volt = int(parts[0]), int(parts[1]), int(parts[-1])"
}
```

```
The file entries/ramachandran-2026/tfus.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026 && . $TMPDIR/venv/bin/activate && python - <<'EOF'
import time, tfus, pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_rows',300)
t=time.time(); A=tfus.assets(); S=tfus.survey(A); print(time.time()-t)
S.to_pickle('/tmp/claude-1001/S.pkl')
print(S.groupby('kind').agg(files=('path','size'),subjects=('subject','nunique')))
print(S[['identifier','prf','n','volt','n_unit','dc','dc_if_us','dc_if_cycles']].drop_duplicates(subset=['prf','n','volt']).sort_values(['prf','n','volt']).to_string())
EOF
```

```
Exit code 1
81.77200555801392
Traceback (most recent call last):
  File "<stdin>", line 5, in <module>
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/pandas/util/_decorators.py", line 335, in wrapper
    return func(*args, **kwargs)
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/pandas/core/frame.py", line 13788, in groupby
    return DataFrameGroupBy(
        obj=self,
    ...<6 lines>...
        dropna=dropna,
    )
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/pandas/core/groupby/groupby.py", line 849, in __init__
    grouper, exclusions, obj = get_grouper(
                               ~~~~~~~~~~~^
        obj,
        ^^^^
    ...<4 lines>...
        dropna=self.dropna,
        ^^^^^^^^^^^^^^^^^^^
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026 && sed -i 's/return {"kind": "sham"/return {"stim": "sham"/; s/return {"kind": "us"/return {"stim": "us"/' tfus.py && grep -n '"stim"' tfus.py && . $TMPDIR/venv/bin/activate && python - <<'EOF'
import time, tfus, pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_rows',300)
t=time.time(); A=tfus.assets(); S=tfus.survey(A); print(time.time()-t)
S.to_pickle('/tmp/claude-1001/S.pkl')
print(S.groupby('kind').agg(files=('path','size'),subjects=('subject','nunique')))
print(S[['identifier','prf','n','volt','n_unit','dc','dc_if_us','dc_if_cycles']].drop_duplicates(subset=['prf','n','volt']).sort_values(['prf','n','volt']).to_string())
EOF
```

```
102:        return {"stim": "sham", "prf": np.nan, "n": np.nan, "volt": np.nan, "dc": np.nan, "n_unit": None,
121:    return {"stim": "us", "prf": prf, "n": n, "volt": volt, "n_unit": unit, "dc": dc,
82.61804580688477
                 files  subjects
kind                            
raw                 55         5
units              129         7
units_no_trials     84         6
                identifier     prf        n  volt  n_unit    dc  dc_if_us  dc_if_cycles
72              30_300_10V    30.0    300.0  10.0  cycles   0.6       0.9           0.6
73              30_300_20V    30.0    300.0  20.0  cycles   0.6       0.9           0.6
74              30_300_30V    30.0    300.0  30.0  cycles   0.6       0.9           0.6
75              30_300_40V    30.0    300.0  40.0  cycles   0.6       0.9           0.6
82              30_300_50V    30.0    300.0  50.0  cycles   0.6       0.9           0.6
71            30_15000_10V    30.0  15000.0  10.0  cycles  30.0      45.0          30.0
6       BH643_30_15000_50V    30.0  15000.0  50.0  cycles  30.0      45.0          30.0
70            300_1500_10V   300.0   1500.0  10.0  cycles  30.0      45.0          30.0
8       BH643_300_1500_50V   300.0   1500.0  50.0  cycles  30.0      45.0          30.0
190    BH677_300_15000_10V   300.0  15000.0  10.0     NaN   NaN     450.0         300.0
12        BH643_1500_4_50V  1500.0      4.0  50.0      us   0.6       0.6           0.4
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && python - <<'EOF'
import time, tfus, pandas as pd, numpy as np, resource, pickle
pd.set_option('display.width',250); pd.set_option('display.max_rows',300)
S=pd.read_pickle('/tmp/claude-1001/S.pkl'); A=tfus.assets().set_index('path')
U=S[S.kind=='units'].copy(); U['asset_id']=A.loc[U.path,'asset_id'].values
t=time.time(); recs=tfus.load_all_units(U); print('load',time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e3)
pickle.dump(recs,open('/tmp/claude-1001/recs.pkl','wb'))
t=time.time(); R=pd.concat([tfus.responses(r) for r in recs]); print('resp',time.time()-t)
R.to_pickle('/tmp/claude-1001/R.pkl')
print(R.groupby('subject').agg(units=('unit','size'), zero_spk=('n_spikes',lambda x:(x==0).sum()), nobase=('time_locked',lambda x:x.isna().sum())))
print(R.groupby('path').n_spikes.apply(lambda x:(x<50).sum()).describe())
EOF
```

```
load 52.017526149749756 517.52
resp 0.8193159103393555
         units  zero_spk  nobase
subject                         
BH670      678         0       0
BH671      313         0       0
BH672      494         0       0
BH673      367         0       0
BH674      975         0       0
BH675      959         0       0
BH680      960         0       0
count    129.0
mean       0.0
std        0.0
min        0.0
25%        0.0
50%        0.0
75%        0.0
max        0.0
Name: n_spikes, dtype: float64
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && python - <<'EOF'
import tfus, pandas as pd, numpy as np, pickle
pd.set_option('display.width',250); pd.set_option('display.max_rows',300)
recs=pickle.load(open('/tmp/claude-1001/recs.pkl','rb'))
def ratio(rec, shift):
    tr=rec['trials']+shift
    b=sum(tfus.window_counts(x,tr,(-0.5,0)).sum() for x in rec['trains'])/0.5
    r=sum(tfus.window_counts(x,tr,(0,0.3)).sum() for x in rec['trains'])/0.3
    return r/b
rows=[]
for rec in recs:
    t=ratio(rec,0); sh=np.array([ratio(rec,s) for s in np.arange(0.8,1.46,0.05)])
    rows.append(dict(path=rec['path'].split('/')[-1][:30],ident=rec['identifier'],true=t,shift_mean=sh.mean(),z=(t-sh.mean())/sh.std()))
D=pd.DataFrame(rows); print(D.round(3).to_string())
EOF
```

```
path         ident   true  shift_mean       z
0    sub-BH670_ses-20250505T131700_  1500_200_10V  1.014       1.022  -0.580
1    sub-BH670_ses-20250505T132800_  1500_200_30V  1.397       0.893  11.420
2    sub-BH670_ses-20250505T133400_  1500_200_40V  1.544       0.858  20.019
3    sub-BH670_ses-20250505T134500_  30_15000_50V  1.119       0.921   3.825
4    sub-BH670_ses-20250505T140600_  1500_200_20V  1.033       0.989   3.519
5    sub-BH670_ses-20250505T141700_  1500_400_50V  1.824       0.811  19.154
6    sub-BH670_ses-20250505T142600_   1500_40_50V  1.485       0.798  19.753
7    sub-BH670_ses-20250505T143500_    1500_4_50V  0.956       1.013  -2.225
8    sub-BH670_ses-20250505T144100_  1500_600_50V  1.525       0.814  29.738
9    sub-BH670_ses-20250510T121500_       control  0.989       1.005  -1.452
10   sub-BH670_ses-20250510T122700_  3000_100_50V  2.336       0.832  23.142
11   sub-BH670_ses-20250510T132900_  300_1500_50V  1.430       0.882  47.931
12   sub-BH670_ses-20250510T133800_  4500_100_50V  1.890       0.808  39.433
13   sub-BH670_ses-20250512T234700_  1500_200_50V  3.292       0.772  26.093
14   sub-BH670_ses-20250606T142700_  1500_900_10V  1.041       0.976   2.706
15   sub-BH670_ses-20250606T144100_  300_1500_10V  1.141       1.016  11.723
16   sub-BH670_ses-20250606T151000_  30_15000_10V  1.019       1.008   0.308
17   sub-BH670_ses-20250606T153300_    30_300_10V  0.997       1.013  -0.346
18   sub-BH670_ses-20250606T155900_    30_300_20V  1.008       0.980   2.293
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && python - <<'EOF'
import pandas as pd, numpy as np, pickle
recs={r['path'].split('/')[-1][:30]:r for r in pickle.load(open('/tmp/claude-1001/recs.pkl','rb'))}
pairs=[('sub-BH670_ses-20250606T163400_','sub-BH670_ses-20250609T212700_'),('sub-BH670_ses-20250609T185800_','sub-BH673_ses-20250609T190600_'),('sub-BH670_ses-20250609T204600_','sub-BH672_ses-20250603T191100_'),('sub-BH672_ses-20250603T174600_','sub-BH673_ses-20250609T201100_')]
def pop(r):
    st=np.sort(np.concatenate(r['trains'])); return st
for a,b in pairs:
    A=pop(recs[a]); B=pop(recs[b])
    # fraction of A spikes with a B spike within 0.05 ms
    i=np.searchsorted(B,A); i=np.clip(i,1,len(B)-1); d=np.minimum(abs(B[i]-A),abs(B[i-1]-A))
    T=max(A.max(),B.max()); ea=np.histogram(A,np.arange(0,T,1))[0]; eb=np.histogram(B,np.arange(0,T,1))[0]
    print(a,b,len(A),len(B),'coinc',(d<5e-5).mean().round(3),'r1s',np.corrcoef(ea,eb)[0,1].round(3), len(recs[a]['trains']),len(recs[b]['trains']))
# baseline: random pair
A=pop(recs['sub-BH670_ses-20250606T163400_']);B=pop(recs['sub-BH672_ses-20250603T174600_'])
i=np.searchsorted(B,A); i=np.clip(i,1,len(B)-1); d=np.minimum(abs(B[i]-A),abs(B[i-1]-A)); print('ref',(d<5e-5).mean())
EOF
```

```
sub-BH670_ses-20250606T163400_ sub-BH670_ses-20250609T212700_ 92083 76650 coinc 0.592 r1s 0.98 16 10
sub-BH670_ses-20250609T185800_ sub-BH673_ses-20250609T190600_ 154737 122805 coinc 0.107 r1s 0.941 24 22
sub-BH670_ses-20250609T204600_ sub-BH672_ses-20250603T191100_ 105653 114249 coinc 0.688 r1s 0.926 18 20
sub-BH672_ses-20250603T174600_ sub-BH673_ses-20250609T201100_ 122522 115906 coinc 0.735 r1s 0.962 16 18
ref 0.012727647882888264
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && cd entries/ramachandran-2026 && python - <<'EOF'
import tfus, pandas as pd, numpy as np, pickle, time
S=pd.read_pickle('/tmp/claude-1001/S.pkl'); A=tfus.assets().set_index('path')
N=S[S.kind=='units_no_trials'].copy(); N['asset_id']=A.loc[N.path,'asset_id'].values
t=time.time(); recs2=tfus.load_all_units(N); print(time.time()-t)
recs=pickle.load(open('/tmp/claude-1001/recs.pkl','rb'))+recs2
pickle.dump(recs2,open('/tmp/claude-1001/recs2.pkl','wb'))
pops=[np.sort(np.concatenate(r['trains'])) if r['trains'] else np.array([]) for r in recs]
t=time.time(); out=[]
for i in range(len(recs)):
    for j in range(i+1,len(recs)):
        a,b=pops[i],pops[j]
        if len(a)<100 or len(b)<100: continue
        a2=a[::20]
        k=np.clip(np.searchsorted(b,a2),1,len(b)-1); d=np.minimum(abs(b[k]-a2),abs(b[k-1]-a2))
        c=(d<5e-5).mean()
        if c>0.05: out.append((recs[i]['path'],recs[i]['identifier'],recs[j]['path'],recs[j]['identifier'],round(c,3)))
print(time.time()-t)
for o in out: print(o)
EOF
```

```
<persisted-output>
Output too large (398.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6b7e2db3-c05e-4ea3-b736-134ec029434c/tool-results/bcpu67ogb.txt

Preview (first 2KB):
36.142839193344116
27.118674993515015
('sub-BH670/sub-BH670_ses-20250505T131700_ecephys.nwb', '1500_200_10V', 'sub-BH680/sub-BH680_ses-20250626T160900_ecephys.nwb', '1500_6_10V', np.float64(0.074))
('sub-BH670/sub-BH670_ses-20250505T131700_ecephys.nwb', '1500_200_10V', 'sub-BH680/sub-BH680_ses-20250626T161400_ecephys.nwb', '4500_100_10V', np.float64(0.069))
('sub-BH670/sub-BH670_ses-20250505T131700_ecephys.nwb', '1500_200_10V', 'sub-BH680/sub-BH680_ses-20250626T162400_ecephys.nwb', '30_300_50V', np.float64(0.069))
('sub-BH670/sub-BH670_ses-20250505T131700_ecephys.nwb', '1500_200_10V', 'sub-BH680/sub-BH680_ses-20250626T163500_ecephys.nwb', '30_300_40V', np.float64(0.07))
('sub-BH670/sub-BH670_ses-20250505T131700_ecephys.nwb', '1500_200_10V', 'sub-BH680/sub-BH680_ses-20250626T164400_ecephys.nwb', '30_300_30V', np.float64(0.067))
('sub-BH670/sub-BH670_ses-20250505T131700_ecephys.nwb', '1500_200_10V', 'sub-BH680/sub-BH680_ses-20250626T164800_ecephys.nwb', '30_300_20V', np.float64(0.075))
('sub-BH670/sub-BH670_ses-20250505T131700_ecephys.nwb', '1500_200_10V', 'sub-BH680/sub-BH680_ses-20250626T170200_ecephys.nwb', '30_300_10V', np.float64(0.071))
('sub-BH670/sub-BH670_ses-20250505T131700_ecephys.nwb', '1500_200_10V', 'sub-BH680/sub-BH680_ses-20250626T171100_ecephys.nwb', '30_15000_10V', np.float64(0.074))
('sub-BH670/sub-BH670_ses-20250505T131700_ecephys.nwb', '1500_200_10V', 'sub-BH680/sub-BH680_ses-20250626T171600_ecephys.nwb', '300_1500_10V', np.float64(0.075))
('sub-BH670/sub-BH670_ses-20250505T131700_ecephys.nwb', '1500_200_10V', 'sub-BH680/sub-BH680_ses-20250626T172600_ecephys.nwb', '3000_150_10V', np.float64(0.099))
('sub-BH670/sub-BH670_ses-20250505T131700_ecephys.nwb', '1500_200_10V', 'sub-BH680/sub-BH680_ses-20250626T173500_ecephys
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && cd entries/ramachandran-2026 && python - <<'EOF'
import pandas as pd, numpy as np, pickle, time
recs=pickle.load(open('/tmp/claude-1001/recs.pkl','rb'))+pickle.load(open('/tmp/claude-1001/recs2.pkl','rb'))
pops=[np.sort(np.concatenate(r['trains'])) if r['trains'] else np.array([]) for r in recs]
def co(a,b,s=0):
    a2=a[::20]+s
    k=np.clip(np.searchsorted(b,a2),1,len(b)-1); d=np.minimum(abs(b[k]-a2),abs(b[k-1]-a2)); return (d<5e-5).mean()
t=time.time(); out=[]
for i in range(len(recs)):
    for j in range(i+1,len(recs)):
        a,b=pops[i],pops[j]
        if len(a)<100 or len(b)<100: continue
        c=co(a,b)
        if c>0.03:
            ch=np.mean([co(a,b,s) for s in (0.01,0.023,-0.017)])
            if c-ch>0.03: out.append((recs[i]['path'].split('/')[-1][:31],recs[i]['identifier'],recs[j]['path'].split('/')[-1][:31],recs[j]['identifier'],round(c,3),round(ch,3)))
print(time.time()-t)
for o in out: print(o)
EOF
```

```
78.91094708442688
('sub-BH670_ses-20250606T163400_e', '30_300_40V', 'sub-BH670_ses-20250609T212700_e', '30_300_50V', np.float64(0.599), np.float64(0.015))
('sub-BH670_ses-20250609T185800_e', '3000_150_10V', 'sub-BH673_ses-20250609T190600_e', '3000_150_10V', np.float64(0.108), np.float64(0.019))
('sub-BH670_ses-20250609T204600_e', '4500_100_10V', 'sub-BH672_ses-20250603T191100_e', '4500_100_10V', np.float64(0.688), np.float64(0.014))
('sub-BH672_ses-20250603T174600_e', '30_300_30V', 'sub-BH673_ses-20250609T201100_e', '30_300_30V', np.float64(0.732), np.float64(0.015))
('sub-BH674_ses-20250627T154200_e', '30_300_50V', 'sub-BH678_ses-20250911T232747.n', 'BH678_30_300_50v', np.float64(0.089), np.float64(0.05))
('sub-BH674_ses-20250627T160600_e', '30_300_40V', 'sub-BH678_ses-20250911T232357.n', 'BH678_30_300_40v', np.float64(0.084), np.float64(0.051))
('sub-BH674_ses-20250627T171900_e', '30_300_30V', 'sub-BH678_ses-20250911T232052.n', 'BH678_30_300_30v', np.float64(0.088), np.float64(0.05))
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && python - <<'EOF'
import pandas as pd, numpy as np, pickle
recs=pickle.load(open('/tmp/claude-1001/recs.pkl','rb'))+pickle.load(open('/tmp/claude-1001/recs2.pkl','rb'))
P={r['path'].split('/')[-1][:31]:r for r in recs}
def pop(r): return np.sort(np.concatenate(r['trains']))
def co(a,b,s=0):
    a2=a[::5]+s; k=np.clip(np.searchsorted(b,a2),1,len(b)-1); d=np.minimum(abs(b[k]-a2),abs(b[k-1]-a2)); return (d<5e-5).mean()
A=[r for r in recs if r['subject']=='BH674']; B=[r for r in recs if r['subject'] in ('BH678','BH677','BH694','BH695','BH696','BH703')]
for a in A:
    pa=pop(a); best=[]
    for b in B:
        pb=pop(b); ex=co(pa,pb)-np.mean([co(pa,pb,s) for s in (0.01,-0.017)])
        T=min(pa.max(),pb.max()); r=np.corrcoef(np.histogram(pa,np.arange(0,T,1))[0],np.histogram(pb,np.arange(0,T,1))[0])[0,1]
        best.append((round(ex,3),round(r,2),b['identifier']))
    best.sort(reverse=True); print(a['identifier'], best[:3])
EOF
```

```
30_300_50V [(np.float64(0.036), np.float64(1.0), 'BH678_30_300_50v'), (np.float64(0.002), np.float64(0.05), 'BH703_30_15000_10v'), (np.float64(0.002), np.float64(0.05), 'BH695_4500_100_10v')]
30_300_40V [(np.float64(0.036), np.float64(1.0), 'BH678_30_300_40v'), (np.float64(0.002), np.float64(-0.0), 'BH694_1500_6_10V'), (np.float64(0.002), np.float64(-0.01), 'BH696_30_15000_10v')]
300_1500_10V [(np.float64(0.018), np.float64(1.0), 'BH678_300_1500_10v'), (np.float64(0.002), np.float64(0.05), 'BH695_30_300_10v'), (np.float64(0.002), np.float64(-0.0), 'BH694_1500_60_10V')]
1500_900_10V [(np.float64(0.026), np.float64(1.0), 'BH678_1500_900_10v'), (np.float64(0.002), np.float64(0.01), 'BH695_4500_100_10v'), (np.float64(0.002), np.float64(-0.01), 'BH695_300_1500_10v')]
1500_6_10V [(np.float64(0.023), np.float64(1.0), 'BH678_1500_6_10v'), (np.float64(0.001), np.float64(0.06), 'BH695_1500_60_10v'), (np.float64(0.001), np.float64(0.05), 'BH677_4500_100_10v')]
1500_60_10V [(np.float64(0.021), np.float64(1.0), 'BH678_1500_60_10v'), (np.float64(0.002), np.float64(0.05), 'BH696_4500_100_10v'), (np.float64(0.002), np.float64(-0.03), 'BH695_30_300_50v')]
1500_600_10V [(np.float64(0.024), np.float64(1.0), 'BH678_1500_600_10v'), (np.float64(0.002), np.float64(-0.06), 'BH695_300_1500_10v'), (np.float64(0.001), np.float64(0.06), 'BH694_1500_300_10V')]
1500_300_10V [(np.float64(0.002), np.float64(0.03), 'BH695_30_300_30v'), (np.float64(0.002), np.float64(0.01), 'BH703_30_300_50v'), (np.float64(0.002), np.float64(-0.03), 'BH694_1500_60_10V')]
4500_100_10V [(np.float64(0.024), np.float64(1.0), 'BH678_4500_100_10v'), (np.float64(0.002), np.float64(-0.04), 'BH703_1500_900_10v'), (np.float64(0.002), np.float64(-0.04), 'BH703_1500_6_10v')]
30_300_30V [(np.float64(0.035), np.float64(1.0), 'BH678_30_300_30v'), (np.float64(0.001), np.float64(0.04), 'BH677_30_300_50v'), (np.float64(0.001), np.float64(0.03), 'BH677_1500_900_10v')]
30_300_20V [(np.float64(0.031), np.float64(1.0), 'BH678_30_300_20v'
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && python - <<'EOF'
import pandas as pd, numpy as np, pickle
recs=pickle.load(open('/tmp/claude-1001/recs.pkl','rb'))+pickle.load(open('/tmp/claude-1001/recs2.pkl','rb'))
H=[]
for r in recs:
    p=np.concatenate(r['trains']) if r['trains'] else np.array([])
    h=np.histogram(p,np.arange(0,1000,1))[0].astype(float); H.append(h)
H=np.array(H); Z=(H-H.mean(1,keepdims=True))/(H.std(1,keepdims=True)+1e-9); C=Z@Z.T/H.shape[1]
iu=np.triu_indices(len(recs),1); idx=np.where(C[iu]>0.5)[0]
rows=[(recs[iu[0][k]]['subject'],recs[iu[0][k]]['identifier'],recs[iu[1][k]]['subject'],recs[iu[1][k]]['identifier'],round(C[iu][k],3)) for k in idx]
df=pd.DataFrame(rows,columns=['s1','id1','s2','id2','r']); pd.set_option('display.max_rows',300); pd.set_option('display.width',200)
print(df.to_string()); print(df.groupby(['s1','s2']).size())
EOF
```

```
s1                 id1     s2                  id2      r
0    BH670          30_300_40V  BH670           30_300_50V  0.980
1    BH670        3000_150_10V  BH673         3000_150_10V  0.942
2    BH670        4500_100_10V  BH672         4500_100_10V  0.926
3    BH671        1500_600_50V  BH680         3000_150_10V  0.550
4    BH671        1500_600_50V  BH703   BH703_1500_300_10v  0.596
5    BH671        1500_600_50V  BH703   BH703_1500_600_10v  0.584
6    BH672        1500_200_40V  BH672         1500_200_50V  0.550
7    BH672        1500_200_40V  BH672         1500_400_50V  0.634
8    BH672        1500_200_40V  BH672          1500_40_50V  0.657
9    BH672        1500_200_40V  BH672         3000_100_50V  0.612
10   BH672        1500_200_40V  BH672         300_1500_50V  0.514
11   BH672        1500_200_40V  BH672         4500_100_50V  0.581
12   BH672        1500_200_40V  BH694     BH694_30_300_30V  0.781
13   BH672        1500_200_40V  BH694     BH694_30_300_40V  0.763
14   BH672        1500_200_40V  BH694     BH694_30_300_50V  0.654
15   BH672        1500_200_40V  BH694   BH694_300_1500_10V  0.734
16   BH672        1500_200_40V  BH694     BH694_1500_6_10V  0.700
17   BH672        1500_200_40V  BH694   BH694_1500_600_10V  0.740
18   BH672        1500_200_40V  BH694   BH694_1500_900_10V  0.751
[... 260 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && python - <<'EOF'
import pandas as pd, numpy as np, pickle
recs=pickle.load(open('/tmp/claude-1001/recs.pkl','rb'))+pickle.load(open('/tmp/claude-1001/recs2.pkl','rb'))
pops=[np.concatenate(r['trains']) if r['trains'] else np.array([]) for r in recs]
H=np.array([np.histogram(p,np.arange(0,1000,1))[0] for p in pops],float)
Z=(H-H.mean(1,keepdims=True))/(H.std(1,keepdims=True)+1e-9); C=Z@Z.T/H.shape[1]
iu=np.triu_indices(len(recs),1)
def fine(a,b,w=0.005):
    T=min(a.max(),b.max()); e=np.arange(0,T,w); x=np.histogram(a,e)[0]; y=np.histogram(b,e)[0]; return np.corrcoef(x,y)[0,1]
rows=[]
for k in np.where(C[iu]>0.85)[0]:
    i,j=iu[0][k],iu[1][k]
    rows.append((recs[i]['subject'],recs[i]['identifier'],recs[j]['subject'],recs[j]['identifier'],round(C[i,j],3),round(fine(pops[i],pops[j]),3)))
pd.set_option('display.width',200);pd.set_option('display.max_rows',200)
print(pd.DataFrame(rows,columns=['s1','id1','s2','id2','r1s','r5ms']).sort_values('r5ms').to_string())
EOF
```

```
s1                 id1     s2                  id2    r1s   r5ms
43  BH694  BH694_1500_600_10V  BH694   BH694_3000_150_10V  0.923 -0.002
35  BH694    BH694_30_300_30V  BH694   BH694_1500_900_10V  0.877 -0.001
36  BH694    BH694_30_300_40V  BH694   BH694_1500_900_10V  0.909 -0.000
38  BH694  BH694_300_1500_10V  BH694     BH694_1500_6_10V  0.894  0.001
41  BH694    BH694_1500_6_10V  BH694   BH694_1500_600_10V  0.905  0.001
40  BH694  BH694_300_1500_10V  BH694   BH694_3000_150_10V  0.929  0.002
42  BH694    BH694_1500_6_10V  BH694   BH694_3000_150_10V  0.886  0.003
34  BH694    BH694_30_300_30V  BH694     BH694_30_300_40V  0.930  0.004
37  BH694    BH694_30_300_50V  BH694     BH694_1500_6_10V  0.877  0.004
39  BH694  BH694_300_1500_10V  BH694   BH694_1500_600_10V  0.933  0.006
46  BH703    BH703_30_300_10v  BH703   BH703_300_1500_10v  0.863  0.066
44  BH703    BH703_30_300_10v  BH703     BH703_30_300_20v  0.873  0.078
52  BH703    BH703_30_300_20v  BH703   BH703_1500_900_10v  0.891  0.080
48  BH703    BH703_30_300_10v  BH703   BH703_1500_900_10v  0.868  0.095
55  BH703  BH703_30_15000_10v  BH703   BH703_300_1500_10v  0.896  0.095
49  BH703    BH703_30_300_20v  BH703     BH703_30_300_30v  0.870  0.114
54  BH703    BH703_30_300_30v  BH703   BH703_1500_900_10v  0.857  0.115
51  BH703    BH703_30_300_20v  BH703     BH703_1500_6_10v  0.904  0.134
50  BH703    BH703_30_300_20v  BH703   BH703_30_15000_10v  0.918  0.138
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
date -u
```

```
Wed Dec  9 18:15:52 UTC 2026
```

**Agent calls Bash**

```bash
cat >> entries/ramachandran-2026/tfus.py <<'EOF'


def population_times(rec: dict) -> np.ndarray:
    return np.sort(np.concatenate(rec["trains"])) if rec["trains"] else np.array([])


def fine_correlation(a: np.ndarray, b: np.ndarray, width: float = 0.005) -> float:
    """Correlation of two files' population spike counts in bins of `width` s, from time 0.

    Two different recordings share at most the slow trend and the trial-locked responses; one
    recording deposited twice gives a high value even when it was sorted twice.
    The 5 ms bin is a standard choice.
    """
    if len(a) < 100 or len(b) < 100:
        return np.nan
    edges = np.arange(0, min(a.max(), b.max()), width)
    return float(np.corrcoef(np.histogram(a, edges)[0], np.histogram(b, edges)[0])[0, 1])


def coincidence(a: np.ndarray, b: np.ndarray, tol: float = 5e-5, shift: float = 0.0) -> float:
    """Fraction of spikes of `a` (+ shift) with a spike of `b` within `tol` s."""
    x = a + shift
    k = np.clip(np.searchsorted(b, x), 1, len(b) - 1)
    return float((np.minimum(np.abs(b[k] - x), np.abs(b[k - 1] - x)) < tol).mean())


def duplicate_scan(recs: list[dict], screen: float = 0.85, threshold: float = 0.4) -> pd.DataFrame:
    """Pairs of files that hold the same recording.

    Screen every pair on the correlation of population counts in 1 s bins (above `screen`), then
    keep the pairs whose 5 ms correlation exceeds `threshold`. The thresholds are a standard
    choice; the notebook prints the values of every screened pair, so the gap between the two
    groups can be seen. The 1 s screen misses a pair when one file holds only a few units (see
    the notebook).
    """
    pops = [population_times(r) for r in recs]
    edges = np.arange(0, 1000, 1.0)
    H = np.array([np.histogram(p, edges)[0] for p in pops], float)
    Z = (H - H.mean(1, keepdims=True)) / (H.std(1, keepdims=True) + 1e-9)
    C = Z @ Z.T / H.shape[1]
    rows = []
    for i in range(len(recs)):
        for j in range(i + 1, len(recs)):
            if C[i, j] > screen:
                rows.append({"file_1": recs[i]["path"], "id_1": recs[i]["identifier"],
                             "file_2": recs[j]["path"], "id_2": recs[j]["identifier"],
                             "r_1s": C[i, j], "r_5ms": fine_correlation(pops[i], pops[j])})
    df = pd.DataFrame(rows)
    df["same_recording"] = df.r_5ms > threshold
    return df


def raw_trial_segments(asset_id: str, window: tuple[float, float] = (-0.5, 0.3),
                       keep: dict | None = None) -> dict:
    """Stream one raw file trial by trial and keep only the named sub-windows (s from trigger).

    Returns, per sub-window, an array trials x samples x channels (float32, volts).
    """
    keep = keep or {"baseline": (-0.5, -0.433), "control": (-0.2, -0.133),
                    "time_locked": TIME_LOCKED, "delayed": DELAYED}
    h = open_asset(asset_id)
    es = h["acquisition/ElectricalSeries"]
    fs = float(es["starting_time"].attrs["rate"])
    d = es["data"]
    tr = h["intervals/trials/start_time"][:]
    n = int(round((window[1] - window[0]) * fs))
    out = {k: [] for k in keep}
    for t in tr:
        i = int(round((t + window[0]) * fs))
        if i < 0 or i + n > d.shape[0]:
            continue
        x = d[i:i + n]
        for k, (a, b) in keep.items():
            ia = int(round((a - window[0]) * fs))
            out[k].append(x[ia:ia + int(round((b - a) * fs))])
    res = {k: np.asarray(v) for k, v in out.items()}
    res["fs"], res["n_trials"] = fs, len(tr)
    return res
EOF
cd entries/ramachandran-2026 && . $TMPDIR/venv/bin/activate && python - <<'EOF'
import tfus, pandas as pd, numpy as np, time, resource
from concurrent.futures import ThreadPoolExecutor
S=pd.read_pickle('/tmp/claude-1001/S.pkl'); A=tfus.assets().set_index('path')
raw=S[(S.kind=='raw')&(S.prf==1500)&(S.n==200)&(S.volt==50)]
print(raw[['path','identifier','n_trials']])
t=time.time()
def f(p):
    seg=tfus.raw_trial_segments(A.loc[p,'asset_id'])
    fs=seg['fs']; r={}
    for ch in range(32):
        r.setdefault('spec_tl',[]).append(tfus.spectral_ratio(seg['time_locked'][:,:,ch],fs))
        r.setdefault('spec_base',[]).append(tfus.spectral_ratio(seg['baseline'][:,:,ch],fs))
    m={k:seg[k].mean(0) for k in ('baseline','time_locked','control','delayed')}
    p2p={k:np.ptp(v,axis=0) for k,v in m.items()}
    rms={k:np.sqrt((seg[k]**2).mean(axis=(0,1))) for k in ('baseline','time_locked','control','delayed')}
    return p, np.median(r['spec_tl']), np.max(r['spec_tl']), np.median(r['spec_base']), np.median(p2p['time_locked']/p2p['baseline']), np.median(p2p['control']/p2p['baseline']), np.median(rms['time_locked']/rms['baseline']),np.median(rms['delayed']/rms['baseline']), np.median(rms['control']/rms['baseline'])
with ThreadPoolExecutor(5) as ex: out=list(ex.map(f, raw.path))
for o in out: print([o[0].split('/')[-1][:32]]+[round(x,2) for x in o[1:]])
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e3)
EOF
```

```
path  ...  n_trials
2   sub-BH643/sub-BH643_ses-20241220T174647_ecephy...  ...     500.0
15  sub-BH625/sub-BH625_ses-20241206T173511_ecephy...  ...     500.0
32  sub-BH589/sub-BH589_ses-20241118T201615_ecephy...  ...     505.0
36  sub-BH627/sub-BH627_ses-20250124T201257_ecephy...  ...     500.0
43  sub-BH633/sub-BH633_ses-20250131T160056_ecephy...  ...     500.0

[5 rows x 3 columns]
['sub-BH643_ses-20241220T174647_ec', np.float64(3.16), np.float64(4.13), np.float64(2.93), np.float32(5.43), np.float32(0.99), np.float32(1.12), np.float32(1.02), np.float32(1.0)]
['sub-BH625_ses-20241206T173511_ec', np.float64(2.91), np.float64(3.86), np.float64(2.92), np.float32(1.18), np.float32(1.05), np.float32(1.0), np.float32(1.0), np.float32(1.0)]
['sub-BH589_ses-20241118T201615_ec', np.float64(2.99), np.float64(4.06), np.float64(2.92), np.float32(2.29), np.float32(1.02), np.float32(1.01), np.float32(1.0), np.float32(1.0)]
['sub-BH627_ses-20250124T201257_ec', np.float64(4.18), np.float64(5.04), np.float64(3.01), np.float32(7.31), np.float32(1.03), np.float32(1.86), np.float32(1.02), np.float32(1.0)]
['sub-BH633_ses-20250131T160056_ec', np.float64(4.14), np.float64(4.66), np.float64(2.89), np.float32(7.25), np.float32(1.0), np.float32(1.94), np.float32(1.01), np.float32(1.01)]
459.9903247356415 11508.168
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && python -c "import remfile,inspect; print(inspect.signature(remfile.File.__init__)); import remfile.RemFile as R; print([l for l in inspect.getsource(R).splitlines() if 'cache' in l.lower()][:30])"
```

```
(self, url: Union[str, Any], *, verbose: bool = False, disk_cache: Optional[remfile.DiskCache.DiskCache] = None, timeout: Union[float, Tuple[float, float], NoneType] = (30, 60), size: Optional[int] = None, max_threads: int = 1, _min_chunk_size: int = 102400, _max_cache_size: int = 1000000000.0, _chunk_increment_factor: int = 1.7, _bytes_per_thread: int = 4194304, _max_threads: Optional[int] = None, _max_chunk_size: int = 104857600, _impose_request_failures_for_testing: bool = False, _size: Optional[int] = None, _use_session: bool = True)
['from .DiskCache import DiskCache', 'default_max_cache_size = 1e9', '        disk_cache: Union[DiskCache, None] = None,', '        _max_cache_size: int = default_max_cache_size,', '            disk_cache (DiskCache, optional): A disk cache for storing the chunks of the file. Defaults to None.', '            _max_cache_size (int, optional): The maximum number of bytes to keep in the cache.', '        self._disk_cache = disk_cache', '        self._max_chunks_in_cache = int(_max_cache_size / _min_chunk_size)', '        )  # list of chunk indices in order of loading for purposes of cleaning up the cache', '        # clean up the cache', '        if len(self._chunk_indices) > self._max_chunks_in_cache:', '                print("Cleaning up cache")', '                : int(self._max_chunks_in_cache * 0.5)', '                int(self._max_chunks_in_cache * 0.5):', '        if self._disk_cache:', '            kk = _key_for_disk_cache(', '            cached_value = self._disk_cache.get(kk)', '            if cached_value:', '                self._chunks[chunk_index] = cached_value', '            if self._disk_cache:', '                self._disk_cache.set(', '                    _key_for_disk_cache(', '                if self._disk_cache:', '                    self._disk_cache.set(', '                        _key_for_disk_cache(', 'def _key_for_disk_cache(url: str, min_chunk_size: int, chunk_index: int):']
```

**Agent calls Bash**

```bash
python - <<'EOF'
import re
s=open('tfus.py').read()
s=s.replace('''def open_asset(asset_id: str) -> h5py.File:
    url = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True, timeout=60).url
    return h5py.File(remfile.File(url), "r")''','''def open_asset(asset_id: str, raw: bool = False) -> h5py.File:
    """Stream one asset. For raw traces, read fixed 1 MB chunks and keep at most 100 MB cached,
    so that reading windows trial by trial neither fetches the whole file nor fills the memory."""
    url = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True, timeout=60).url
    if raw:
        return h5py.File(remfile.File(url, _min_chunk_size=2**20, _chunk_increment_factor=1,
                                      _max_cache_size=10**8), "r")
    return h5py.File(remfile.File(url), "r")''')
s=s.replace('''    keep = keep or {"baseline": (-0.5, -0.433), "control": (-0.2, -0.133),
                    "time_locked": TIME_LOCKED, "delayed": DELAYED}
    h = open_asset(asset_id)''','''    keep = keep or {"baseline": (-0.5, -0.433), "control": (-0.2, -0.133),
                    "time_locked": TIME_LOCKED}
    h = open_asset(asset_id, raw=True)''')
s=s.replace('def raw_trial_segments(asset_id: str, window: tuple[float, float] = (-0.5, 0.3),','def raw_trial_segments(asset_id: str, window: tuple[float, float] = (-0.5, 0.067),')
open('tfus.py','w').write(s)
EOF
grep -n "raw=True\|window: tuple\[float, float\] = (-0.5" tfus.py; . $TMPDIR/venv/bin/activate && python - <<'EOF'
import tfus, pandas as pd, numpy as np, time, resource
S=pd.read_pickle('/tmp/claude-1001/S.pkl'); A=tfus.assets().set_index('path')
p='sub-BH627/sub-BH627_ses-20250124T201257_ecephys.nwb'
t=time.time(); seg=tfus.raw_trial_segments(A.loc[p,'asset_id']); print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e3, seg['time_locked'].shape)
EOF
```

```
312:def raw_trial_segments(asset_id: str, window: tuple[float, float] = (-0.5, 0.067),
320:    h = open_asset(asset_id, raw=True)
64.18059706687927 1499.932 (500, 1636, 32)
```

**Agent calls Bash**

```bash
cat >> tfus.py <<'EOF'


# The paper's three series (Materials and methods, Ultrasound setup and experimental design), as
# conditions of the files. Pressure series: 1500 Hz with 200 us bursts (30%) and 30 Hz with
# 300-cycle bursts (0.6%), at each voltage. DC series: 1500 Hz at 50 V (bursts named in us) and
# at 10 V (named in cycles). PRF series: 30% DC at 50 V and at 10 V (10 V: the files named in
# cycles, the series recorded on the same days as the 10 V DC series).
SERIES = {
    "pressure_1500Hz": ("kpa", lambda s: (s.prf == 1500) & (s.n == 200) & (s.n_unit == "us")),
    "pressure_30Hz": ("kpa", lambda s: (s.prf == 30) & (s.n == 300)),
    "dc_1300kPa": ("dc", lambda s: (s.prf == 1500) & (s.volt == 50) & (s.n_unit == "us") & s.dc.isin([0.6, 6, 30, 60])),
    "dc_100kPa": ("dc", lambda s: (s.prf == 1500) & (s.volt == 10) & (s.n_unit == "cycles") & s.dc.isin([0.6, 6, 30, 60])),
    "prf_1300kPa": ("prf", lambda s: (s.volt == 50) & (s.dc.round(0) == 30)),
    "prf_100kPa": ("prf", lambda s: (s.volt == 10) & (s.n_unit == "cycles") & (s.dc.round(0) == 30)),
}


def series_table(R: pd.DataFrame, name: str) -> pd.DataFrame:
    """Unit responses of one series, with the sham, labelled by `level` ('sham' or the value)."""
    key, sel = SERIES[name]
    d = R[sel(R)].copy()
    d["level"] = d[key].map(lambda v: f"{v:g}")
    sham = R[R.stim == "sham"].copy()
    sham["level"] = "sham"
    return pd.concat([sham, d])


def group_tests(d: pd.DataFrame, measure: str, order: list[str]) -> dict:
    """Kruskal-Wallis across the groups (with and without the sham), then two-sided rank-sum
    tests between every pair, Bonferroni-corrected (claims file header, Group tests; B1 is
    p < 0.05 / pairs, B2 is p < 0.005)."""
    from itertools import combinations
    from scipy import stats
    groups = {g: d.loc[d.level == g, measure].dropna().to_numpy() for g in order}
    groups = {g: v for g, v in groups.items() if len(v)}
    names = list(groups)
    kw = stats.kruskal(*groups.values()).pvalue if len(groups) > 1 else np.nan
    kw_ns = stats.kruskal(*[v for g, v in groups.items() if g != "sham"]).pvalue if len(groups) > 2 else np.nan
    pairs = list(combinations(names, 2))
    rows = []
    for a, b in pairs:
        p = stats.mannwhitneyu(groups[a], groups[b], alternative="two-sided").pvalue
        rows.append({"a": a, "b": b, "p": p, "mean_a": groups[a].mean(), "mean_b": groups[b].mean(),
                     "B1": p < 0.05 / len(pairs), "B2": p < 0.005})
    summary = pd.DataFrame([{"level": g, "n": len(v), "mean": v.mean(), "median": np.median(v)}
                            for g, v in groups.items()])
    return {"kw": kw, "kw_no_sham": kw_ns, "pairs": pd.DataFrame(rows), "summary": summary}
EOF
. $TMPDIR/venv/bin/activate && python - <<'EOF'
import tfus, pandas as pd, numpy as np, pickle
pd.set_option('display.width',200)
S=pd.read_pickle('/tmp/claude-1001/S.pkl'); R=pd.read_pickle('/tmp/claude-1001/R.pkl')
R=R.merge(S[['path','stim','prf','n','volt','n_unit','dc','kpa']],on='path')
for name in tfus.SERIES:
    d=tfus.series_table(R,name)
    print(name); print(pd.crosstab(d.subject,d.level).to_string())
EOF
```

```
pressure_1500Hz
level    100  1000  1300  400  700  sham
subject                                 
BH670     32    28    36   26   34    23
BH671     31    14    24   22   22    17
BH672     17    21    16   22   18    16
BH674      0     0     0    0    0    64
BH675      0     0     0    0    0    58
BH680      0     0     0    0    0    64
pressure_30Hz
level    100  1000  1300  400  700  sham
subject                                 
BH670     23    16    10   21   17    23
BH671      0     0     0    0    0    17
BH672     14    16    12   19   16    16
BH673     26    32    29   28   18     0
BH674     64    69    64   64   70    64
BH675     64    66    65   65   64    58
BH680     64    64    64   64   64    64
dc_1300kPa
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python - <<'EOF'
s=open('entries/ramachandran-2026/tfus.py').read()
s=s.replace('''def series_table(R: pd.DataFrame, name: str) -> pd.DataFrame:
    """Unit responses of one series, with the sham, labelled by `level` ('sham' or the value)."""
    key, sel = SERIES[name]
    d = R[sel(R)].copy()
    d["level"] = d[key].map(lambda v: f"{v:g}")
    sham = R[R.stim == "sham"].copy()''','''def series_table(R: pd.DataFrame, name: str, pooled_sham: bool = False) -> pd.DataFrame:
    """Unit responses of one series, with the sham, labelled by `level` ('sham' or the value).

    The sham is that of the animals in the series (reading S1 of the claims file), or every sham
    recording (S2) with `pooled_sham`.
    """
    key, sel = SERIES[name]
    d = R[sel(R)].copy()
    d["level"] = d[key].map(lambda v: f"{v:g}")
    sham = R[(R.stim == "sham") & (pooled_sham | R.subject.isin(d.subject.unique()))].copy()''')
open('entries/ramachandran-2026/tfus.py','w').write(s)
EOF
grep -n "pooled_sham" entries/ramachandran-2026/tfus.py
```

```
Wed Dec  9 18:26:12 UTC 2026
355:def series_table(R: pd.DataFrame, name: str, pooled_sham: bool = False) -> pd.DataFrame:
359:    recording (S2) with `pooled_sham`.
364:    sham = R[(R.stim == "sham") & (pooled_sham | R.subject.isin(d.subject.unique()))].copy()
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/make_nb.py",
 "content": "import nbformat as nbf\n\ncells = []\n\n\ndef md(s):\n    cells.append(nbf.v4.new_markdown_cell(s.strip(\"\\n\")))\n\n\ndef code(s, tags=None):\n    c = nbf.v4.new_code_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\nmd(r\"\"\"\n# Ramachandran et al. (2026) on dandiset 001363\n\n**Paper.** Ramachandran S, Gao H, Lee K, Zolotavin P, Bray K, Yeh C-Y, Wang S, Luan L, Xie C, Yu K,\nHe B (2026). High pressure transcranial focused ultrasound stimulation induces parameter-dependent\ncell-type specific effects. *Microsystems & Nanoengineering*.\n[doi:10.1038/s41378-026-01391-1](https://doi.org/10.1038/s41378-026-01391-1). The claims file\n(`claims/ramachandran-2026.yaml`) was written from the version of record as served by Europe PMC\n(PMC13402670) and the publisher's supplement.\n\n**Dandiset.** [DANDI:001363](https://dandiarchive.org/dandiset/001363/0.260826.1943), version\n0.260826.1943. The paper's data statement names the dandiset without a version. This is the only\npublished version; the draft has the same 268 assets and was last modified when this version was\npublished (both printed below), so there is no later content to compare.\n\n**Outcome in short.** None of the paper's claims can be tested on this dandiset. Every neural\nresult of the paper is split by cell type (RSU and FSU), assigned from each unit's average\nwaveform, and no file holds a waveform: the files with sorted units hold spike times only, and the\nfiles with raw traces hold no sorted units. The rigid-electrode recordings, the weekly\nsignal-quality recordings, the simulations and the temperature recordings are not in the\ndandiset. The notebook checks the data and reports, for the blocked claims, what the dataset shows\nwith all units pooled. These pooled analyses are not the paper's test and decide no outcome.\n\n| Claim | Outcome | Why |\n|---|---|---|\n| fig1-flexible-no-artifact | blocked (data_missing) | no rigid-electrode recording; the flexible half is reported |\n| fig1m-vibration-peak | blocked (data_missing) | no rigid-electrode recording |\n| fig1n-artifact-linear | blocked (data_missing) | no rigid-electrode recording |\n| figs1c-snr-over-weeks | blocked (data_missing) | no weekly recordings of one animal |\n| fig2i-peak-displacement, fig2jl-average-displacement, fig2m-relative-displacement, fig2no-arf-scales-with-pressure | blocked (data_missing) | simulation output not deposited |\n| fig7a-cell-type-sorting | blocked (data_missing) | no waveforms |\n| figs2-arf-spike-rate-correlation and the 21 claims on RSU and FSU responses (Figures 4 to 6, Supplementary Figure 3, Discussion) | blocked (data_missing) | depend on fig7a-cell-type-sorting |\n| figs5-temperature, figs5d-temperature-time-course | blocked (data_missing) | temperature recordings not deposited |\n\"\"\")\n\ncode(r\"\"\"\nimport time\nimport warnings\n\nimport matplotlib.pyplot as plt\nimport numpy as np\nimport pandas as pd\nimport statsmodels.api as sm\nfrom scipy import stats\nfrom statsmodels.formula.api import ols\n\nimport tfus\n\npd.set_option(\"display.width\", 220)\npd.set_option(\"display.max_columns\", 40)\npd.set_option(\"display.max_rows\", 300)\nwarnings.filterwarnings(\"ignore\", category=RuntimeWarning)\n\nstarted = time.time()\nmeta = tfus.version_metadata()\ndraft = tfus.requests.get(f\"{tfus.API}/dandisets/{tfus.DANDISET_ID}/\", timeout=60).json()\nprint(\"pinned version:\", meta[\"version\"] if \"version\" in meta else tfus.DANDISET_VERSION,\n      \"| most recent published:\", draft[\"most_recent_published_version\"][\"version\"],\n      \"| draft assets:\", draft[\"draft_version\"][\"asset_count\"],\n      \"modified\", draft[\"draft_version\"][\"modified\"],\n      \"| published version created\", draft[\"most_recent_published_version\"][\"created\"])\nprint(\"subjects in the archive's summary:\", meta[\"assetsSummary\"][\"numberOfSubjects\"],\n      \"| variables:\", meta[\"assetsSummary\"][\"variableMeasured\"])\nprint(\"description:\", meta[\"description\"][:900])\nassets = tfus.assets()\ninfo = tfus.survey(assets)\ninfo = info.merge(assets[[\"path\", \"asset_id\"]], on=\"path\")\nprint(f\"\\nsurveyed {len(info)} files in {time.time() - started:.0f} s\")\n\"\"\")\n\nmd(\"## Data check\")\n\ncode(r\"\"\"\nprint(\"Files and subjects by kind of file:\")\nprint(info.groupby(\"kind\").agg(files=(\"path\", \"size\"), subjects=(\"subject\", \"nunique\"),\n                               size_gb=(\"size_mb\", lambda x: x.sum() / 1e3)).round(1).to_string())\nprint(\"\\nSubjects of each kind:\")\nfor k, g in info.groupby(\"kind\"):\n    print(f\"  {k}: {sorted(g.subject.unique())}\")\nprint(\"\\nSession descriptions, devices and electrode tables by kind:\")\nprint(info.groupby([\"kind\", \"session_description\", \"device\", \"has_electrodes\", \"electrode_x_values\"],\n                   dropna=False).size().to_string())\nprint(\"\\nColumns of the units tables:\", info.unit_columns.dropna().unique())\nprint(\"Raw files with a units table:\", int(info[info.kind == \"raw\"].n_units.notna().sum()))\n\"\"\", [\"sanity\"])\n\nmd(r\"\"\"\nThe dandiset holds three kinds of file. Raw files (55, from 5 animals, BH589, BH625, BH627, BH633\nand BH643) hold 32 channels of extracellular voltage and a trials table, and no units. Units files\n(129, from 7 animals, BH670 to BH675 and BH680) hold spike times of sorted units and a trials\ntable. Units files without trials (84, from 6 animals, BH677, BH678 and BH694 to BH703) hold spike\ntimes only. No units table has a column other than `spike_times`: there are no waveforms, no\nchannel of origin and no cell-type label. The raw files name the device \"NET probe flexible\nelectrode\"; the units files with trials name it \"A1x32-Poly3-10mm-50-177-A32\", the name of a\nrigid silicon probe, and their electrode table has three columns of contacts, while the paper\nsays every recording used a NET electrode. The archive counts 18 subjects; the paper reports 10\nrats.\n\"\"\")\n\ncode(r\"\"\"\ncond_cols = [\"identifier\", \"stim\", \"prf\", \"n\", \"volt\", \"n_unit\", \"dc\", \"dc_if_us\", \"dc_if_cycles\", \"kpa\"]\ncodes = info[cond_cols].copy()\ncodes[\"code\"] = codes.identifier.str.lower().str.replace(r\"^bh\\d+_\", \"\", regex=True)\nprint(\"Distinct condition codes (identifier without the subject), with the two readings of N:\")\nprint(codes.drop_duplicates(\"code\").sort_values([\"prf\", \"n\", \"volt\"]).drop(columns=\"identifier\").to_string(index=False))\nprint(\"\\nVoltages found:\", sorted(info.volt.dropna().unique()))\nprint(\"Files per kind and voltage:\")\nprint(pd.crosstab(info.kind, info.volt.fillna(-1)).to_string())\n\"\"\", [\"sanity\"])\n\nmd(r\"\"\"\nConditions are coded only in each file's `identifier`, as PRF, N and voltage. The N of the 50 V\nduty cycle files is the tone burst duration in microseconds (4, 40, 200, 400 and 600 give 0.6, 6,\n30, 60 and 90% at 1500 Hz, as the Methods give for the first four), while in the 10 V files it is\nthe number of 1.5 MHz cycles per burst (6, 60, 300, 600 and 900 cycles give 0.6 to 90%; in\nmicroseconds 900 would be 135%). The same code `1500_600` is therefore 90% DC at 50 V and 60% DC at\n10 V. The PRF codes `30_15000`, `300_1500`, `3000_150` and `4500_100` give 30% only as cycles, and\n`3000_100` and `4500_67` only as microseconds. `30_300` is 0.6% as cycles (200 us), the duty\ncycle the paper gives, while the Methods print a TBD of 300 us (0.9%). One code, `300_15000`\n(BH677), gives no possible duty cycle either way. The helper takes for each file the reading that\ngives a duty cycle of the design (module docstring). Pressure is given only as voltage (10 to 50\nV, and 15 and 25 V in BH589); 10 to 50 V are taken as 100 to 1300 kPa in order, an assumption used\nonly in the pooled analyses below.\n\"\"\")\n\ncode(r\"\"\"\nprint(\"Trials per file, by kind:\")\nprint(info.groupby(\"kind\").n_trials.describe().to_string())\nprint(\"\\nUnits files with fewer than 500 trials:\")\nprint(info[(info.n_trials < 500)][[\"path\", \"identifier\", \"n_trials\"]].to_string(index=False))\nprint(\"\\nTrial length (stop - start, s) by kind:\", info.groupby(\"kind\").trial_len.agg([\"min\", \"max\"]).to_string())\nprint(\"Inter-trial interval (s): median of medians\", round(info.iti_median.median(), 3),\n      \"| min\", round(info.iti_min.min(), 3), \"| max\", round(info.iti_max.max(), 3))\nprint(\"\\nUnits per file by subject (min, median, max):\")\nprint(info[info.n_units.notna()].groupby(\"subject\").n_units.agg([\"size\", \"min\", \"median\", \"max\"]).to_string())\nprint(\"\\nSubject metadata:\")\nsub = []\nfor s, g in info.groupby(\"subject\"):\n    h = tfus.open_asset(g.asset_id.iloc[0])\n    sub.append({\"subject\": s, \"kind\": g.kind.iloc[0], \"sex\": tfus._str(h, \"general/subject/sex\"),\n                \"age\": tfus._str(h, \"general/subject/age\"),\n                \"first_session\": g.session_start.min()[:10], \"last_session\": g.session_start.max()[:10],\n                \"files\": len(g)})\nprint(pd.DataFrame(sub).to_string(index=False))\n\"\"\", [\"sanity\"])\n\nmd(r\"\"\"\nThe Methods give 505 trials per recording and the legends \"over 500 trials\". Units files hold 500\ntrials (BH672's recordings of 12 May 2025 hold 346 to 495), and the raw files 479 to 505, with one\nraw file (BH643, `30_15000_50V`) of 46 trials. Trials repeat every 2 s with jitter, as the\nMethods say. A trial lasts 2.2 s in the units files and 1.5 s in the raw files; what `stop_time`\nmarks is not described. All subjects with trials are male and aged \"P24W\", recordings a year\napart included; the subjects without trials have sex \"U\" and age \"P10W\", where the paper reports\nadult male rats.\n\"\"\")\n\nmd(r\"\"\"\n### Recordings deposited more than once\n\nEach pair of units files is compared on the correlation of their population spike counts in 1 s\nbins, and the pairs above 0.85 on the correlation in 5 ms bins. Two recordings of one animal share\nslow trends and, since the trigger sequence repeats, trial-locked responses; one recording\ndeposited twice, even sorted twice, also matches spike by spike.\n\"\"\")\n\ncode(r\"\"\"\nunits_files = info[info.kind != \"raw\"]\nt0 = time.time()\nrecs = tfus.load_all_units(units_files)\nprint(f\"loaded {len(recs)} units files ({sum(len(r['trains']) for r in recs)} units) in {time.time() - t0:.0f} s\")\ndups = tfus.duplicate_scan(recs)\npops = {r[\"path\"]: tfus.population_times(r) for r in recs}\ndups[\"coincident_50us\"] = [tfus.coincidence(pops[a][::5], pops[b]) for a, b in zip(dups.file_1, dups.file_2)]\ndups[\"coincident_shifted\"] = [np.mean([tfus.coincidence(pops[a][::5], pops[b], shift=s) for s in (0.01, -0.017)])\n                              for a, b in zip(dups.file_1, dups.file_2)]\nshow = dups.assign(file_1=dups.file_1.str.split(\"/\").str[-1].str[:31], file_2=dups.file_2.str.split(\"/\").str[-1].str[:31])\nprint(\"Pairs with r_1s above 0.85, sorted by r_5ms:\")\nprint(show.sort_values(\"r_5ms\").round(3).to_string(index=False))\nsame = dups[dups.same_recording]\nprint(f\"\\n{len(same)} pairs hold the same recording (r_5ms > 0.4); the others have r_5ms at most \"\n      f\"{dups[~dups.same_recording].r_5ms.max():.3f}\")\nprint(\"Subject pairs:\", same.groupby([same.file_1.str[4:9], same.file_2.str[4:9]]).size().to_dict())\nprint(\"Pairs whose condition codes differ:\")\nprint(same[same.id_1.str.lower().str.replace(r\"^bh\\d+_\", \"\", regex=True)\n           != same.id_2.str.lower().str.replace(r\"^bh\\d+_\", \"\", regex=True)][[\"file_1\", \"id_1\", \"file_2\", \"id_2\"]].to_string(index=False))\n\"\"\", [\"sanity\"])\n\ncode(r\"\"\"\n# finding-duplicate-recordings: units files that hold the same recording, under two subjects or two conditions\nimport numpy as np, tfus\npairs = [(\"sub-BH674/sub-BH674_ses-20250627T154200_ecephys.nwb\", \"sub-BH678/sub-BH678_ses-20250911T232747.nwb\"),\n         (\"sub-BH675/sub-BH675_ses-20250717T214400_ecephys.nwb\", \"sub-BH677/sub-BH677_ses-20250903T142007.nwb\"),\n         (\"sub-BH670/sub-BH670_ses-20250606T163400_ecephys.nwb\", \"sub-BH670/sub-BH670_ses-20250609T212700_ecephys.nwb\"),\n         (\"sub-BH672/sub-BH672_ses-20250603T174600_ecephys.nwb\", \"sub-BH673/sub-BH673_ses-20250609T201100_ecephys.nwb\"),\n         (\"sub-BH680/sub-BH680_ses-20250626T172600_ecephys.nwb\", \"sub-BH703/sub-BH703_ses-20250917T152858.nwb\")]\nids = tfus.assets().set_index(\"path\").asset_id\nfor a, b in pairs:\n    ra, rb = (tfus.load_units(ids.loc[[p]].reset_index().rename(columns={\"index\": \"path\"}).assign(subject=p[4:9]).iloc[0]) for p in (a, b))\n    pa, pb = tfus.population_times(ra), tfus.population_times(rb)\n    print(f\"{ra['identifier']:>18} ({a[4:9]}) vs {rb['identifier']:<20} ({b[4:9]}): \"\n          f\"r(5 ms bins) = {tfus.fine_correlation(pa, pb):.3f}, spikes within 50 us = {tfus.coincidence(pa, pb):.3f} \"\n          f\"(10 ms shifted: {tfus.coincidence(pa, pb, shift=0.01):.3f}), units {len(ra['trains'])} and {len(rb['trains'])}\")\n\"\"\", [\"finding-duplicate-recordings\"])\n\ncode(r\"\"\"\n# The 1 s screen misses BH678's 1500_300_10v file, which holds 3 units; its spikes against BH674's file of that code\na = info[(info.subject == \"BH674\") & (info.identifier == \"1500_300_10V\")].path.iloc[0]\nb = info[(info.subject == \"BH678\") & (info.identifier.str.lower() == \"bh678_1500_300_10v\")].path.iloc[0]\nprint(a, b, \"units\", len([r for r in recs if r[\"path\"] == b][0][\"trains\"]))\nprint(\"BH678 spikes with a BH674 spike within 50 us:\", round(tfus.coincidence(pops[b], pops[a]), 3),\n      \"| shifted 10 ms:\", round(tfus.coincidence(pops[b], pops[a], shift=0.01), 3),\n      \"| r 5 ms:\", round(tfus.fine_correlation(pops[a], pops[b]), 3))\n\"\"\", [\"sanity\"])\n\nmd(r\"\"\"\nFourteen of BH674's fifteen recordings are also deposited as BH678 (the fifteenth, `1500_300`,\nalso matches spike by spike; BH678's file holds 3 units), and fourteen of BH675's as BH677, sorted\nagain (96 units in place of 64) and without trials. BH674's sham is BH703's, BH675's is BH696's,\nand BH680's `3000_150_10V` is BH703's `1500_600_10v`, two different conditions. Among the files\nwith trials, BH670's `30_300_40V` (6 June) and `30_300_50V` (9 June) are one recording, as are\nBH670 and BH673 `3000_150_10V`, BH670 and BH672 `4500_100_10V`, and BH672 and BH673 `30_300_30V`;\neach of these pairs also has identical trial tables. Which label is right cannot be told from the\nfiles. In the pooled analyses below, every units file that is one of a pair is left out.\n\"\"\")\n\ncode(r\"\"\"\n# finding-duplicate-raw: two raw files with the same identifier\nimport numpy as np, tfus\nids = tfus.assets().set_index(\"path\").asset_id\npa, pb = \"sub-BH643/sub-BH643_ecephys.nwb\", \"sub-BH643/sub-BH643_ses-20241220T195303_ecephys.nwb\"\nha, hb = tfus.open_asset(ids[pa], raw=True), tfus.open_asset(ids[pb], raw=True)\nda, db = ha[\"acquisition/ElectricalSeries/data\"], hb[\"acquisition/ElectricalSeries/data\"]\nprint(tfus._str(ha, \"identifier\"), tfus._str(hb, \"identifier\"), da.shape, db.shape, tfus._str(ha, \"session_start_time\"), tfus._str(hb, \"session_start_time\"))\nfor start in (0, da.shape[0] // 2, da.shape[0] - 24414):\n    print(f\"samples {start} to {start + 24414}: identical = {np.array_equal(da[start:start + 24414], db[start:start + 24414])}\")\nprint(\"trial starts identical:\", np.array_equal(ha[\"intervals/trials/start_time\"][:], hb[\"intervals/trials/start_time\"][:]))\n\"\"\", [\"finding-duplicate-raw\"])\n\nmd(r\"\"\"\n### Clocks\n\nFor each units file, the population rate from 0 to 0.3 s after each trial start, over the rate in\nthe 0.5 s before, is compared with the same ratio around times shifted 0.8 to 1.45 s from the\ntrial starts (inside the interval between trials). A response at the true starts and none at the\nshifted ones shows that spikes and trials share a clock, and that `start_time` is the trigger.\n\"\"\")\n\ncode(r\"\"\"\ndef ratio(rec, shift):\n    tr = rec[\"trials\"] + shift\n    b = sum(tfus.window_counts(x, tr, (-0.5, 0)).sum() for x in rec[\"trains\"]) / 0.5\n    r = sum(tfus.window_counts(x, tr, (0, 0.3)).sum() for x in rec[\"trains\"]) / 0.3\n    return r / b\n\nrows = []\nfor rec in recs:\n    if rec[\"trials\"] is None:\n        continue\n    sh = np.array([ratio(rec, s) for s in np.arange(0.8, 1.46, 0.05)])\n    t = ratio(rec, 0)\n    rows.append({\"path\": rec[\"path\"], \"subject\": rec[\"subject\"], \"identifier\": rec[\"identifier\"],\n                 \"ratio_true\": t, \"ratio_shifted\": sh.mean(), \"z\": (t - sh.mean()) / sh.std()})\nclock = pd.DataFrame(rows).merge(info[[\"path\", \"volt\", \"stim\"]], on=\"path\")\nclock[\"group\"] = np.where(clock.stim == \"sham\", \"sham\", np.where(clock.volt == 50, \"50 V\", np.where(clock.volt == 10, \"10 V\", \"20-40 V\")))\nprint(\"z of the true trial starts against the shifted ones, by group (files):\")\nprint(clock.groupby(\"group\").z.describe().round(2).to_string())\nprint(\"\\nfiles at 50 V with z below 3:\")\nprint(clock[(clock.group == \"50 V\") & (clock.z < 3)][[\"subject\", \"identifier\", \"ratio_true\", \"z\"]].round(2).to_string(index=False))\nprint(\"\\nper subject, the largest z:\", clock.groupby(\"subject\").z.max().round(1).to_dict())\n\"\"\", [\"sanity\"])\n\ncode(r\"\"\"\nedges = np.arange(-0.5, 1.5001, 0.01)\nfig, ax = plt.subplots(1, 2, figsize=(11, 3.2), sharey=True)\nfor a, sel, title in [(ax[0], clock.identifier.str.endswith(\"1500_200_50V\"), \"1500 Hz, 30%, 50 V\"),\n                      (ax[1], clock.stim == \"sham\", \"sham (control)\")]:\n    for p in clock[sel].path:\n        rec = [r for r in recs if r[\"path\"] == p][0]\n        c = tfus.population_psth(rec, edges)\n        a.plot(edges[:-1] + 0.005, c / c[:50].mean(), lw=0.8, label=rec[\"subject\"])\n        print(title, rec[\"subject\"], \"peak / baseline\", round((c / c[:50].mean()).max(), 2),\n              \"at\", round(edges[np.argmax(c)], 3), \"s\")\n    a.axvline(0, color=\"r\", lw=0.6); a.set_title(title); a.set_xlabel(\"s from trial start\"); a.legend(fontsize=7)\nax[0].set_ylabel(\"population rate / baseline\")\nplt.tight_layout(); plt.show()\n\"\"\", [\"sanity\"])\n\nmd(r\"\"\"\nIn units files at 50 V and in most at 20 to 40 V the population responds at the trial starts and\nnot at the shifted times; shams do not respond. Every subject with trials has a file whose\nz is well above 3, so spikes and trials share a clock, and `start_time` is the ultrasound\ntrigger: the response starts in the first 10 ms bin after it, and a second peak follows near\n0.25 s, the paper's time-locked and delayed windows. Many 10 V files show no response, so their\nclock is consistent with the data but not shown. The 84 files without trials have no clock to\ncheck. The raw files are checked below, on their traces.\n\"\"\")\n\ncode(r\"\"\"\n# finding-no-waveforms: what the units tables hold\nimport tfus\nids = tfus.assets().set_index(\"path\").asset_id\nfor p in [\"sub-BH670/sub-BH670_ses-20250512T234700_ecephys.nwb\", \"sub-BH677/sub-BH677_ses-20250903T142007.nwb\",\n          \"sub-BH643/sub-BH643_ses-20241220T174647_ecephys.nwb\"]:\n    h = tfus.open_asset(ids[p])\n    print(p, \"| units:\", list(h[\"units\"].keys()) if \"units\" in h else None,\n          \"| acquisition:\", list(h[\"acquisition\"].keys()) if \"acquisition\" in h else None,\n          \"| processing:\", list(h[\"processing\"].keys()) if \"processing\" in h else None)\n\"\"\", [\"finding-no-waveforms\"])\n\ncode(r\"\"\"\n# finding-no-trials: files of six subjects have no trials table\nimport tfus\nids = tfus.assets()\nnoti = info[info.kind == \"units_no_trials\"]\nprint(noti.groupby(\"subject\").agg(files=(\"path\", \"size\"), units=(\"n_units\", \"median\")).to_string())\nh = tfus.open_asset(noti.asset_id.iloc[0])\nprint(noti.path.iloc[0], \"top-level groups:\", list(h.keys()), \"| intervals\" in h)\n\"\"\", [\"finding-no-trials\"])\n\ncode(r\"\"\"\n# finding-device: units files name a rigid silicon probe, raw files the NET electrode\nimport numpy as np, tfus\nids = tfus.assets().set_index(\"path\").asset_id\nfor p in [\"sub-BH670/sub-BH670_ses-20250512T234700_ecephys.nwb\", \"sub-BH643/sub-BH643_ses-20241220T174647_ecephys.nwb\"]:\n    h = tfus.open_asset(ids[p])\n    e = h[\"general/extracellular_ephys/electrodes\"]\n    print(p, \"| device:\", [h[\"general/devices\"][k].attrs[\"description\"] for k in h[\"general/devices\"]],\n          \"| contacts per x:\", dict(zip(*np.unique(e[\"x\"][:], return_counts=True))),\n          \"| y range:\", e[\"y\"][:].min(), e[\"y\"][:].max())\n\"\"\", [\"finding-device\"])\n\ncode(r\"\"\"\n# finding-condition-codes: the same code means two duty cycles; one code is impossible\nimport tfus\nfor ident in [\"BH643_1500_600_50V\", \"1500_600_10V\", \"BH643_1500_4_50V\", \"1500_6_10V\", \"BH643_3000_100_50V\",\n              \"3000_150_10V\", \"30_300_50V\", \"BH677_300_15000_10V\", \"BH625_1500_200_40\"]:\n    c = tfus.parse_identifier(ident)\n    print(f\"{ident:>20}: PRF {c['prf']}, N {c['n']}, {c['volt']} V | DC if N is us {c['dc_if_us']}%, \"\n          f\"if cycles {c['dc_if_cycles']}% | read as {c['n_unit']}\")\n\"\"\", [\"finding-condition-codes\"])\n\nmd(r\"\"\"\n## Claims on the electrodes (Figure 1, Supplementary Figure 1)\n\n`fig1-flexible-no-artifact`, `fig1m-vibration-peak` and `fig1n-artifact-linear` need recordings\nwith a rigid electrode at 150 to 1400 kPa. No file is a raw recording with a rigid electrode: the\nraw files all name the NET electrode, and the units files, which name a rigid probe, hold spike\ntimes only. The claims are blocked; the criterion of `fig1-flexible-no-artifact` asks for the\nflexible half to be reported, which is done here on the raw 50 V, 1500 Hz, 30% recording of each\nof the five raw animals (the paper's 1300 kPa flexible condition).\n\nMeasures, from the claims file: the single-sided amplitude spectrum of the 0 to 67 ms windows\nconcatenated (reading F2; F1, the whole recording, would stream 3 GB per file and is not run),\namplitude at 1500 Hz (largest bin within 5 Hz) over the median from 1000 to 2000 Hz, per channel;\nand the peak-to-peak amplitude of the trial-averaged trace in 0 to 67 ms over that in a 67 ms\nbaseline window (-0.5 to -0.433 s). The same measures on a second baseline window (-0.2 to -0.133\ns) are the reference: concatenating 67 ms windows puts harmonics of 14.9 Hz near 1500 Hz in any\nwindow. The ratio of the RMS of the trace in 0 to 67 ms to that of the baseline is shown as a\nclock check of the raw files.\n\"\"\")\n\ncode(r\"\"\"\nraw50 = info[(info.kind == \"raw\") & (info.prf == 1500) & (info.n == 200) & (info.volt == 50)]\nrows = []\nt0 = time.time()\nfor r in raw50.itertuples():\n    seg = tfus.raw_trial_segments(r.asset_id)\n    fs = seg[\"fs\"]\n    m = {k: seg[k].mean(0) for k in (\"baseline\", \"control\", \"time_locked\")}\n    for ch in range(seg[\"time_locked\"].shape[2]):\n        rows.append({\"subject\": r.subject, \"identifier\": r.identifier, \"channel\": ch, \"trials\": len(seg[\"time_locked\"]),\n                     \"spec_time_locked\": tfus.spectral_ratio(seg[\"time_locked\"][:, :, ch], fs),\n                     \"spec_baseline\": tfus.spectral_ratio(seg[\"baseline\"][:, :, ch], fs),\n                     \"spec_control\": tfus.spectral_ratio(seg[\"control\"][:, :, ch], fs),\n                     \"p2p_time_locked\": np.ptp(m[\"time_locked\"][:, ch]) / np.ptp(m[\"baseline\"][:, ch]),\n                     \"p2p_control\": np.ptp(m[\"control\"][:, ch]) / np.ptp(m[\"baseline\"][:, ch]),\n                     \"rms_time_locked\": np.sqrt((seg[\"time_locked\"][:, :, ch] ** 2).mean()) / np.sqrt((seg[\"baseline\"][:, :, ch] ** 2).mean()),\n                     \"rms_control\": np.sqrt((seg[\"control\"][:, :, ch] ** 2).mean()) / np.sqrt((seg[\"baseline\"][:, :, ch] ** 2).mean())})\n    del seg\nflex = pd.DataFrame(rows)\nprint(f\"{len(raw50)} files in {time.time() - t0:.0f} s\")\nprint(\"Median over the 32 channels (and the largest channel for the spectral ratio):\")\nsumm = flex.groupby([\"subject\", \"identifier\", \"trials\"]).agg(\n    spec_tl=(\"spec_time_locked\", \"median\"), spec_tl_max=(\"spec_time_locked\", \"max\"), spec_base=(\"spec_baseline\", \"median\"),\n    spec_ctrl=(\"spec_control\", \"median\"), p2p_tl=(\"p2p_time_locked\", \"median\"), p2p_ctrl=(\"p2p_control\", \"median\"),\n    rms_tl=(\"rms_time_locked\", \"median\"), rms_ctrl=(\"rms_control\", \"median\"))\nprint(summ.round(2).to_string())\nprint(\"\\nchannels with spectral ratio > 3 / > 10 in 0-67 ms:\", int((flex.spec_time_locked > 3).sum()), \"/\", int((flex.spec_time_locked > 10).sum()),\n      \"of\", len(flex), \"| in the baseline window:\", int((flex.spec_baseline > 3).sum()), \"/\", int((flex.spec_baseline > 10).sum()))\nprint(\"channels with trial-averaged peak-to-peak ratio >= 2 in 0-67 ms:\", int((flex.p2p_time_locked >= 2).sum()), \"of\", len(flex),\n      \"| in the control window:\", int((flex.p2p_control >= 2).sum()))\n\"\"\", [\"claim:fig1-flexible-no-artifact\"])\n\nmd(r\"\"\"\nThe rigid half of the comparison cannot be made, so the claim is blocked. On the flexible side,\nthe 1500 Hz ratio of the 0 to 67 ms windows is near that of the baseline windows in most files\n(both near 3, the level that concatenation itself gives) and never reaches 10 on any channel;\nin two animals (BH627, BH633) it is about 4 against 3. The trial-averaged trace of the 0 to 67 ms window\ndoes change at the trigger: its peak-to-peak amplitude is 1.2 to 7.3 times the baseline's\n(median over channels), against about 1 in the control window. Whether this is an evoked\npotential or a residual artifact cannot be told without the rigid recordings to compare. The RMS\nof the trace rises in the window in three animals (1.1 to 1.9), which shows the raw traces and\ntheir trials on one clock there; in BH625 and BH589 the RMS ratio is near 1, and the clock of\nthose raw files is consistent with the data but not shown.\n\"\"\")\n\nmd(r\"\"\"\n## What the dataset shows with all units pooled (not judged)\n\nEvery remaining neural claim depends on `fig7a-cell-type-sorting`, which needs each unit's average\nwaveform; none is deposited, so all are blocked. To show what the deposited spike times hold, the\npressure, DC and PRF series are analysed here with all units of a condition pooled, as the paper's\ntests would be if RSUs and FSUs were not split. This is not the paper's test (the cell type is the\nfirst factor of every panel), and no outcome rests on it. Units files with trials only; files that\nhold a recording deposited twice are left out; units with no spike in the baseline are left out\n(none here). Windows (W1, exact), first 500 trials (T1), the sham of the series' animals (S1), and\nthe post hoc level B1 are the claims file's first readings.\n\"\"\")\n\ncode(r\"\"\"\nbad = set(same.file_1) | set(same.file_2)\nuse = [r for r in recs if r[\"trials\"] is not None and r[\"path\"] not in bad]\nprint(\"units files with trials:\", sum(r[\"trials\"] is not None for r in recs), \"| left out as duplicates:\",\n      sum(r[\"trials\"] is not None and r[\"path\"] in bad for r in recs), \"| used:\", len(use))\nR = pd.concat([tfus.responses(r) for r in use]).merge(info[[\"path\", \"stim\", \"prf\", \"n\", \"volt\", \"n_unit\", \"dc\", \"kpa\"]], on=\"path\")\nprint(\"units:\", len(R), \"| without a baseline spike:\", int(R.time_locked.isna().sum()))\nRb = pd.concat([tfus.responses(r, n_trials=None, bins=True) for r in use]).merge(info[[\"path\", \"stim\", \"prf\", \"n\", \"volt\", \"n_unit\", \"dc\", \"kpa\"]], on=\"path\")\nprint(\"baseline rate (Hz): median\", round(R.baseline_hz.median(), 2), \"range\", round(R.baseline_hz.min(), 3), \"to\", round(R.baseline_hz.max(), 1))\nprint(\"time-locked (% of baseline): median\", round(R.time_locked.median(), 1), \"range\", round(R.time_locked.min(), 1), \"to\", round(R.time_locked.max(), 1))\nprint(\"delayed (% of baseline): median\", round(R.delayed.median(), 1), \"range\", round(R.delayed.min(), 1), \"to\", round(R.delayed.max(), 1))\n\norders = {\"pressure_1500Hz\": [\"sham\", \"100\", \"400\", \"700\", \"1000\", \"1300\"], \"pressure_30Hz\": [\"sham\", \"100\", \"400\", \"700\", \"1000\", \"1300\"],\n          \"dc_1300kPa\": [\"sham\", \"0.6\", \"6\", \"30\", \"60\"], \"dc_100kPa\": [\"sham\", \"0.6\", \"6\", \"30\", \"60\"],\n          \"prf_1300kPa\": [\"sham\", \"30\", \"300\", \"1500\", \"3000\", \"4500\"], \"prf_100kPa\": [\"sham\", \"30\", \"300\", \"1500\", \"3000\", \"4500\"]}\nresults = {}\nfor name, order in orders.items():\n    d = tfus.series_table(R, name)\n    print(f\"\\n=== {name}: units per animal and level\")\n    print(pd.crosstab(d.subject, d.level)[order].to_string())\n    for measure in (\"time_locked\", \"delayed\"):\n        g = tfus.group_tests(d, measure, order)\n        results[(name, measure)] = g\n        ps = g[\"pairs\"]\n        above = ps[(ps.a == \"sham\") & ps.B1 & (ps.mean_b > ps.mean_a)].b.tolist()\n        print(f\"{measure}: Kruskal-Wallis p = {g['kw']:.2g} (without sham {g['kw_no_sham']:.2g}); \"\n              f\"significant pairs (B1) {int(ps.B1.sum())} of {len(ps)}; above sham: {above}\")\n        print(\"   means:\", dict(zip(g[\"summary\"].level, g[\"summary\"][\"mean\"].round(1))),\n              \"| medians:\", dict(zip(g[\"summary\"].level, g[\"summary\"][\"median\"].round(1))))\n\"\"\", [\"sanity\"])\n\ncode(r\"\"\"\n# Readings that could change these numbers: pooled sham (S2), all trials with PSTH bins (T2, W2), post hoc level B2\nfor name, order in orders.items():\n    for measure in (\"time_locked\", \"delayed\"):\n        g2 = tfus.group_tests(tfus.series_table(R, name, pooled_sham=True), measure, order)\n        gb = tfus.group_tests(tfus.series_table(Rb, name), measure, order)\n        ab = lambda g, col: g[\"pairs\"][(g[\"pairs\"].a == \"sham\") & g[\"pairs\"][col] & (g[\"pairs\"].mean_b > g[\"pairs\"].mean_a)].b.tolist()\n        print(f\"{name:16} {measure:11} above sham: S1,B1 {ab(results[(name, measure)], 'B1')} | S1,B2 {ab(results[(name, measure)], 'B2')} \"\n              f\"| S2,B1 {ab(g2, 'B1')} | T2,W2 {ab(gb, 'B1')} | KW S2 {g2['kw']:.2g}, T2W2 {gb['kw']:.2g}\")\n\"\"\", [\"sanity\"])\n\ncode(r\"\"\"\n# Two-way ANOVA of the pressure series (PRF/DC condition x pressure), sham left out; A1 with interaction, A2 main effects\npp = pd.concat([tfus.series_table(R, \"pressure_1500Hz\").assign(cond=\"1500Hz\"),\n                tfus.series_table(R, \"pressure_30Hz\").assign(cond=\"30Hz\")])\npp = pp[pp.level != \"sham\"]\nfor measure in (\"time_locked\", \"delayed\"):\n    a1 = sm.stats.anova_lm(ols(f\"{measure} ~ C(cond) * C(level)\", data=pp).fit(), typ=2)\n    a2 = sm.stats.anova_lm(ols(f\"{measure} ~ C(cond) + C(level)\", data=pp).fit(), typ=2)\n    print(f\"{measure}: condition p A1 = {a1.loc['C(cond)', 'PR(>F)']:.2g}, A2 = {a2.loc['C(cond)', 'PR(>F)']:.2g}; \"\n          f\"pressure p A1 = {a1.loc['C(level)', 'PR(>F)']:.2g}; mean 1500 Hz {pp[pp.cond == '1500Hz'][measure].mean():.1f}, \"\n          f\"30 Hz {pp[pp.cond == '30Hz'][measure].mean():.1f}; median 1500 Hz {pp[pp.cond == '1500Hz'][measure].median():.1f}, \"\n          f\"30 Hz {pp[pp.cond == '30Hz'][measure].median():.1f}\")\nprint(\"animals: 1500 Hz\", sorted(pp[pp.cond == \"1500Hz\"].subject.unique()), \"| 30 Hz\", sorted(pp[pp.cond == \"30Hz\"].subject.unique()))\n\"\"\", [\"sanity\"])\n\ncode(r\"\"\"\n# Sham against baseline (reading Z1, signed-rank against 100%), per animal and pooled\nsham = R[R.stim == \"sham\"]\nfor measure in (\"time_locked\", \"delayed\"):\n    p = stats.wilcoxon(sham[measure] - 100).pvalue\n    print(f\"sham {measure}: n = {len(sham)}, mean {sham[measure].mean():.1f}%, median {sham[measure].median():.1f}%, signed-rank p = {p:.3g}\")\n    print(\"   per animal mean:\", sham.groupby(\"subject\")[measure].mean().round(1).to_dict())\n\"\"\", [\"sanity\"])\n\ncode(r\"\"\"\n# Trends over the trials of the 1500 Hz, 30%, 50 V recordings (readings Y1 and Y2), all units pooled\nfrom scipy.stats import spearmanr\nrows = []\nfor rec in use:\n    if not rec[\"identifier\"].endswith(\"1500_200_50V\"):\n        continue\n    tr = rec[\"trials\"][:tfus.N_TRIALS_T1]\n    for i, x in enumerate(rec[\"trains\"]):\n        for w, win in ((\"time_locked\", tfus.TIME_LOCKED), (\"delayed\", tfus.DELAYED)):\n            c = tfus.window_counts(x, tr, win)\n            rho = spearmanr(np.arange(len(c)), c).statistic if c.std() > 0 else np.nan\n            rows.append({\"subject\": rec[\"subject\"], \"unit\": i, \"window\": w, \"rho\": rho, \"diff\": c[-100:].mean() - c[:100].mean()})\ntr_df = pd.DataFrame(rows)\nfor w, g in tr_df.groupby(\"window\"):\n    g1 = g.dropna()\n    print(f\"{w}: units {len(g)} (no variance {g.rho.isna().sum()}), median rho {g1.rho.median():.3f}, signed-rank p {stats.wilcoxon(g1.rho).pvalue:.3g}; \"\n          f\"last 100 - first 100 trials median {g['diff'].median():.3f} spikes, p {stats.wilcoxon(g['diff']).pvalue:.3g}\")\n\"\"\", [\"sanity\"])\n\nmd(r\"\"\"\n## Summary\n\n| Claim | Outcome |\n|---|---|\n| fig1-flexible-no-artifact, fig1m-vibration-peak, fig1n-artifact-linear | blocked, data_missing: no rigid-electrode recording |\n| figs1c-snr-over-weeks | blocked, data_missing: no weekly recordings of one animal |\n| fig2i, fig2jl, fig2m, fig2no (simulations) | blocked, data_missing |\n| fig7a-cell-type-sorting | blocked, data_missing: no waveforms |\n| figs2-arf-spike-rate-correlation and the 21 response claims of Figures 4 to 6 and the Discussion | blocked, data_missing (depend on fig7a) |\n| figs5-temperature, figs5d-temperature-time-course | blocked, data_missing |\n\nHow the analysis differs from the paper's: no claim was tested. The pooled analyses above use all\nunits of a condition, with no cell type, and assume that 10 to 50 V are 100 to 1300 kPa.\n\nWhat was found about the dataset (printed above):\n\n- No units table holds waveforms, channels or cell types, and the raw files hold no units, so the\n  cell types on which every neural result of the paper rests cannot be derived.\n- 84 units files of six subject ids have no trials table, so no response can be computed from them.\n- Several recordings are deposited twice: BH678 repeats BH674 and BH677 repeats BH675, sorted\n  again; two sham files and one 10 V file appear under a second subject (one under another\n  condition); among the files with trials four pairs hold one recording under two subjects or\n  two voltages. One raw recording of BH643 is deposited twice.\n- Stimulation parameters are coded only in the identifier, with a burst length in microseconds in\n  some files and in cycles in others; the same code stands for 60% and 90% duty cycle. Pressure is\n  given only as voltage.\n- The units files name a rigid silicon probe and a three-column electrode layout; the paper used\n  NET electrodes for all recordings.\n- The units files hold 500 trials (346 to 495 in BH672's recordings of 12 May 2025), where the\n  Methods give 505.\n\"\"\")\n\nnb = nbf.v4.new_notebook()\nnb.cells = cells\nnb.metadata = {\"kernelspec\": {\"display_name\": \"Python 3\", \"language\": \"python\", \"name\": \"python3\"}}\nnbf.write(nb, \"entries/ramachandran-2026/reproduce_ramachandran_2026.ipynb\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/make_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cat >> tfus.py <<'EOF'


def load_units_path(path: str) -> dict:
    """`load_units` for one file named by its path in the dandiset."""
    a = assets().set_index("path").loc[path]
    return load_units(pd.Series({"asset_id": a.asset_id, "path": path, "subject": a.subject}))
EOF
python - <<'EOF'
p='/tmp/claude-1001/make_nb.py'; s=open(p).read()
s=s.replace('''ids = tfus.assets().set_index("path").asset_id
for a, b in pairs:
    ra, rb = (tfus.load_units(ids.loc[[p]].reset_index().rename(columns={"index": "path"}).assign(subject=p[4:9]).iloc[0]) for p in (a, b))''','''for a, b in pairs:
    ra, rb = tfus.load_units_path(a), tfus.load_units_path(b)''')
s=s.replace('''import tfus
ids = tfus.assets()
noti = info[info.kind == "units_no_trials"]
print(noti.groupby("subject").agg(files=("path", "size"), units=("n_units", "median")).to_string())
h = tfus.open_asset(noti.asset_id.iloc[0])
print(noti.path.iloc[0], "top-level groups:", list(h.keys()), "| intervals" in h)''','''import tfus
a = tfus.assets()
for s in ["BH677", "BH678", "BH694", "BH695", "BH696", "BH703"]:
    g = a[a.subject == s]
    h = tfus.open_asset(g.asset_id.iloc[0])
    print(s, len(g), "files |", g.path.iloc[0], "| groups:", sorted(h.keys()), "| trials:", "intervals/trials" in h)''')
open(p,'w').write(s)
EOF
. $TMPDIR/venv/bin/activate && python /tmp/claude-1001/make_nb.py && cd entries/ramachandran-2026 && date -u && time jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3000 --output /tmp/claude-1001/exec.ipynb reproduce_ramachandran_2026.ipynb 2>&1 | tail -20
```

```
Wed Dec  9 18:28:20 UTC 2026
Jupyter: Interactive Computing

positional arguments:
  subcommand     the subcommand to launch

options:
  -h, --help     show this help message and exit
  --version      show the versions of core jupyter packages and exit
  --config-dir   show Jupyter config dir
  --data-dir     show Jupyter data dir
  --runtime-dir  show Jupyter runtime dir
  --paths        show all Jupyter paths. Add --json for machine-readable
                 format.
  --json         output paths as machine-readable json
  --debug        output debug information about paths

Available subcommands: execute kernel kernelspec migrate run troubleshoot
trust

[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && cat > $TMPDIR/run.py <<'EOF'
import nbformat, sys, time
from nbclient import NotebookClient
nb=nbformat.read(sys.argv[1],4)
c=NotebookClient(nb,timeout=3000,kernel_name='python3',allow_errors=True,resources={'metadata':{'path':'.'}})
t=time.time(); c.execute(); print('time',time.time()-t)
nbformat.write(nb,sys.argv[2])
for i,cell in enumerate(nb.cells):
    if cell.cell_type!='code': continue
    for o in cell.outputs:
        if o.output_type=='error': print('ERROR cell',i,o.ename,o.evalue)
EOF
time python $TMPDIR/run.py reproduce_ramachandran_2026.ipynb $TMPDIR/exec.ipynb 2>&1 | tail
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
time 620.4306032657623

real	10m21.112s
user	1m36.884s
sys	0m22.933s
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && python - <<'EOF'
import nbformat
nb=nbformat.read('/tmp/claude-1001/exec.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    print(f'######## cell {i}', c.metadata.get('tags'))
    for o in c.outputs:
        if 'text' in o: print(o.text[:6000])
        elif o.output_type=='execute_result': print(o.data.get('text/plain','')[:3000])
EOF
```

```
<persisted-output>
Output too large (32.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6b7e2db3-c05e-4ea3-b736-134ec029434c/tool-results/b50hxhewl.txt

Preview (first 2KB):
######## cell 1 None
pinned version: 0.260826.1943 | most recent published: 0.260826.1943 | draft assets: 268 modified 2026-08-26T19:43:32.207921Z | published version created 2026-08-26T19:43:23.616581Z
subjects in the archive's summary: 18 | variables: ['ElectrodeGroup', 'ElectricalSeries', 'Units']
description: In this study, we investigate the neuronal response to transcranial focused ultrasound stimulation (tFUS) on the somatosensory cortex using a 128-element array transducer and a chronically implanted ultraflexible nanoelectric thread electrode. This flexible electrode allows us to study higher intensities of tFUS which are impossible with a rigid electrode due to the vibration artifacts that are created. Here we test 5 different levels of in situ ultrasound pressure including 100, 400, 700, 1000, and 1300 kPa. We then tested the effect of varying duty cycle while keeping the pulse repetition frequency (PRF) constant while using the highest peak-peak pressure (1300 kPa), testing duty cycles of 0.6%, 6%, 30%, 60%, and 90% while holding PRF at 1500 Hz. Finally we tested the effect of varying PRF while holding duty cycle constant, testing PRFs of 30, 300, 1500, 3000, and 4500 Hz with a duty c


surveyed 268 files in 82 s

######## cell 3 ['sanity']
Files and subjects by kind of file:
                 files  subjects  size_gb
kind                                     
raw                 55         5    180.6
units              129         7      0.3
units_no_trials     84         6      0.3

[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6b7e2db3-c05e-4ea3-b736-134ec029434c/tool-results/b50hxhewl.txt"
}
```

```
1	######## cell 1 None
2	pinned version: 0.260826.1943 | most recent published: 0.260826.1943 | draft assets: 268 modified 2026-08-26T19:43:32.207921Z | published version created 2026-08-26T19:43:23.616581Z
3	subjects in the archive's summary: 18 | variables: ['ElectrodeGroup', 'ElectricalSeries', 'Units']
4	description: In this study, we investigate the neuronal response to transcranial focused ultrasound stimulation (tFUS) on the somatosensory cortex using a 128-element array transducer and a chronically implanted ultraflexible nanoelectric thread electrode. This flexible electrode allows us to study higher intensities of tFUS which are impossible with a rigid electrode due to the vibration artifacts that are created. Here we test 5 different levels of in situ ultrasound pressure including 100, 400, 700, 1000, and 1300 kPa. We then tested the effect of varying duty cycle while keeping the pulse repetition frequency (PRF) constant while using the highest peak-peak pressure (1300 kPa), testing duty cycles of 0.6%, 6%, 30%, 60%, and 90% while holding PRF at 1500 Hz. Finally we tested the effect of varying PRF while holding duty cycle constant, testing PRFs of 30, 300, 1500, 3000, and 4500 Hz with a duty c
5	
6	
7	surveyed 268 files in 82 s
8	
9	######## cell 3 ['sanity']
10	Files and subjects by kind of file:
11	                 files  subjects  size_gb
12	kind                                     
13	raw                 55         5    180.6
14	units              129         7      0.3
15	units_no_trials     84         6      0.3
16	
17	Subjects of each kind:
18	  raw: ['BH589', 'BH625', 'BH627', 'BH633', 'BH643']
19	  units: ['BH670', 'BH671', 'BH672', 'BH673', 'BH674', 'BH675', 'BH680']
20	  units_no_trials: ['BH677', 'BH678', 'BH694', 'BH695', 'BH696', 'BH703']
[... 391 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python - <<'EOF'
p='/tmp/claude-1001/make_nb.py'; s=open(p).read()
old='''bad = set(same.file_1) | set(same.file_2)
use = [r for r in recs if r["trials"] is not None and r["path"] not in bad]'''
new='''# A recording deposited twice is counted once: when only one of the two files has trials and both
# carry the same condition code, that file is kept; when both have trials, or the codes differ,
# the label cannot be trusted and both are left out.
has_trials = {r["path"]: r["trials"] is not None for r in recs}
strip = lambda i: re.sub(r"^bh\\d+_", "", i.lower())
bad = set()
for row in same.itertuples():
    if (has_trials[row.file_1] and has_trials[row.file_2]) or strip(row.id_1) != strip(row.id_2):
        bad |= {row.file_1, row.file_2}
print("left out:", sorted(p.split("/")[-1][:31] for p in bad if has_trials[p]))
use = [r for r in recs if r["trials"] is not None and r["path"] not in bad]'''
assert old in s; s=s.replace(old,new)
s=s.replace('import time\nimport warnings\n','import re\nimport time\nimport warnings\n',1)
s=s.replace('''print("\\nUnits files with fewer than 500 trials:")''','''print("\\nFiles with fewer than 500 trials:")''')
old='''ids = tfus.assets().set_index("path").asset_id
for a, b in pairs:
    ra, rb = tfus.load_units_path(a), tfus.load_units_path(b)
    pa, pb = tfus.population_times(ra), tfus.population_times(rb)
    print(f"{ra['identifier']:>18} ({a[4:9]}) vs {rb['identifier']:<20} ({b[4:9]}): "
          f"r(5 ms bins) = {tfus.fine_correlation(pa, pb):.3f}, spikes within 50 us = {tfus.coincidence(pa, pb):.3f} "
          f"(10 ms shifted: {tfus.coincidence(pa, pb, shift=0.01):.3f}), units {len(ra['trains'])} and {len(rb['trains'])}")'''
new='''# reference: the first file of the second animal that is not its pair
a_all = tfus.assets()
for a, b in pairs:
    ra, rb = tfus.load_units_path(a), tfus.load_units_path(b)
    ref = a_all[(a_all.subject == b[4:9]) & (a_all.path != b)].path.iloc[0]
    pa, pb, pr = tfus.population_times(ra), tfus.population_times(rb), tfus.population_times(tfus.load_units_path(ref))
    print(f"{ra['identifier']:>18} ({a[4:9]}) vs {rb['identifier']:<20} ({b[4:9]}): "
          f"r(5 ms bins) = {tfus.fine_correlation(pa, pb):.3f} (against another {b[4:9]} file: {tfus.fine_correlation(pa, pr):.3f}), "
          f"spikes within 50 us = {tfus.coincidence(pa, pb):.3f} (10 ms shifted: {tfus.coincidence(pa, pb, shift=0.01):.3f}), "
          f"units {len(ra['trains'])} and {len(rb['trains'])}")'''
assert old in s; s=s.replace(old,new)
old='''Fourteen of BH674's fifteen recordings are also deposited as BH678 (the fifteenth, `1500_300`,
also matches spike by spike; BH678's file holds 3 units), and fourteen of BH675's as BH677, sorted
again (96 units in place of 64) and without trials.'''
new='''Fourteen of BH674's fifteen recordings are also deposited as BH678, and all fourteen of BH677's
are BH675's, sorted again (96 units in place of 64) and without trials. BH674's fifteenth file,
`1500_300_10V`, against BH678's file of that code (3 units) gives r = 0.25 in 5 ms bins, consistent
with one recording but not shown. Spike times of the re-sorted files agree only to a few
milliseconds, so the 5 ms correlation, not the 50 us coincidence, is the test.'''
assert old in s; s=s.replace(old,new)
s=s.replace('''files. In the pooled analyses below, every units file that is one of a pair is left out.''','''files. In the pooled analyses below a recording is counted once: the file with trials is kept
when its twin has none and the same code, and both files are left out when both have trials or
their codes differ.''')
old='''not at the shifted ones; shams do not respond. Every subject with trials has a file whose
z is well above 3, so spikes and trials share a clock, and `start_time` is the ultrasound
trigger:'''
new='''not at the shifted ones; shams do not respond (z at most 4.9). Every subject with trials has a
file with z above 3 (BH674 at most 3.7, the others 7.8 to 47.9), so spikes and trials share a
clock, and `start_time` is the ultrasound trigger:'''
assert old in s; s=s.replace(old,new)
old='''does change at the trigger: its peak-to-peak amplitude is 1.2 to 7.3 times the baseline's
(median over channels), against about 1 in the control window. Whether this is an evoked
potential or a residual artifact cannot be told without the rigid recordings to compare. The RMS
of the trace rises in the window in three animals (1.1 to 1.9), which shows the raw traces and
their trials on one clock there; in BH625 and BH589 the RMS ratio is near 1, and the clock of
those raw files is consistent with the data but not shown.'''
new='''does change at the trigger: its peak-to-peak amplitude is 1.2 to 7.3 times the baseline's
(median over channels), against 1.0 to 1.05 in the control window, and the ratio is 2 or more on
113 of 160 channels. By the claims file's criterion (a ratio of at least two counts as an
artifact) the flexible half would not pass in four of five animals. Whether this change is an
evoked potential or a residual artifact cannot be told without the rigid recordings. The change at
the trigger shows the raw traces and their trials on one clock in BH589, BH627, BH633 and BH643
(peak-to-peak ratio 2.3 to 7.3); in BH625 (1.18) the clock is consistent with the data but not
shown.'''
assert old in s; s=s.replace(old,new)
# add markdown after the pooled analyses (before Summary)
old='''md(r"""
## Summary'''
new='''md(r"""
With all units pooled and RSUs and FSUs not separated, the spike times hold strong responses at
1300 kPa that grow with pressure in the 1500 Hz, 30% series (mean time-locked response 105% at
100 kPa to 903% at 1300 kPa), much weaker responses in the 30 Hz, 0.6% series (128% at 1300 kPa),
and weak responses at 100 kPa in the DC and PRF series. Shams do not differ from baseline (signed-rank
p 0.95 and 0.90). In the 1500 Hz, 30%, 50 V recordings, spike counts drift over the trials
(time-locked median rho -0.065, p 0.003; delayed +0.044, p 1.4e-06). These numbers are given
in the notes of the blocked claims as context; they are not the paper's tests and decide nothing.
""")

md(r"""
## Summary'''
assert old in s; s=s.replace(old,new,1)
open(p,'w').write(s)
EOF
```

```
Exit code 1
Wed Dec  9 18:39:30 UTC 2026
Traceback (most recent call last):
  File "<stdin>", line 35, in <module>
AssertionError
```

**Agent calls Bash**

```bash
grep -n "Fourteen" -A3 /tmp/claude-1001/make_nb.py
```

```
231:Fourteen of BH674's fifteen recordings are also deposited as BH678 (the fifteenth, `1500_300`,
232-also matches spike by spike; BH678's file holds 3 units), and fourteen of BH675's as BH677, sorted
233-again (96 units in place of 64) and without trials. BH674's sham is BH703's, BH675's is BH696's,
234-and BH680's `3000_150_10V` is BH703's `1500_600_10v`, two different conditions. Among the files
```

**Agent calls Bash**

```bash
sed -n 231,233p /tmp/claude-1001/make_nb.py | cat -A | cut -c1-120
```

```
Fourteen of BH674's fifteen recordings are also deposited as BH678 (the fifteenth, `1500_300`,$
also matches spike by spike; BH678's file holds 3 units), and fourteen of BH675's as BH677, sorted$
again (96 units in place of 64) and without trials. BH674's sham is BH703's, BH675's is BH696's,$
```

**Agent calls Bash**

```bash
grep -n "for a, b in pairs" -B2 -A6 /tmp/claude-1001/make_nb.py | head -20
```

```
210-         ("sub-BH672/sub-BH672_ses-20250603T174600_ecephys.nwb", "sub-BH673/sub-BH673_ses-20250609T201100_ecephys.nwb"),
211-         ("sub-BH680/sub-BH680_ses-20250626T172600_ecephys.nwb", "sub-BH703/sub-BH703_ses-20250917T152858.nwb")]
212:for a, b in pairs:
213-    ra, rb = tfus.load_units_path(a), tfus.load_units_path(b)
214-    pa, pb = tfus.population_times(ra), tfus.population_times(rb)
215-    print(f"{ra['identifier']:>18} ({a[4:9]}) vs {rb['identifier']:<20} ({b[4:9]}): "
216-          f"r(5 ms bins) = {tfus.fine_correlation(pa, pb):.3f}, spikes within 50 us = {tfus.coincidence(pa, pb):.3f} "
217-          f"(10 ms shifted: {tfus.coincidence(pa, pb, shift=0.01):.3f}), units {len(ra['trains'])} and {len(rb['trains'])}")
218-""", ["finding-duplicate-recordings"])
```

**Agent**

I'll make these edits with the Edit tool directly.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "/tmp/claude-1001/make_nb.py",
 "old_string": "for a, b in pairs:\n    ra, rb = tfus.load_units_path(a), tfus.load_units_path(b)\n    pa, pb = tfus.population_times(ra), tfus.population_times(rb)\n    print(f\"{ra['identifier']:>18} ({a[4:9]}) vs {rb['identifier']:<20} ({b[4:9]}): \"\n          f\"r(5 ms bins) = {tfus.fine_correlation(pa, pb):.3f}, spikes within 50 us = {tfus.coincidence(pa, pb):.3f} \"\n          f\"(10 ms shifted: {tfus.coincidence(pa, pb, shift=0.01):.3f}), units {len(ra['trains'])} and {len(rb['trains'])}\")",
 "new_string": "# reference: the first file of the second animal that is not its pair\na_all = tfus.assets()\nfor a, b in pairs:\n    ra, rb = tfus.load_units_path(a), tfus.load_units_path(b)\n    ref = a_all[(a_all.subject == b[4:9]) & (a_all.path != b)].path.iloc[0]\n    pa, pb, pr = tfus.population_times(ra), tfus.population_times(rb), tfus.population_times(tfus.load_units_path(ref))\n    print(f\"{ra['identifier']:>18} ({a[4:9]}) vs {rb['identifier']:<20} ({b[4:9]}): \"\n          f\"r(5 ms bins) = {tfus.fine_correlation(pa, pb):.3f} (against another {b[4:9]} file: {tfus.fine_correlation(pa, pr):.3f}), \"\n          f\"spikes within 50 us = {tfus.coincidence(pa, pb):.3f} (10 ms shifted: {tfus.coincidence(pa, pb, shift=0.01):.3f}), \"\n          f\"units {len(ra['trains'])} and {len(rb['trains'])}\")"
}
```

```
The file /tmp/claude-1001/make_nb.py has been updated successfully.
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'PYEOF'
p='/tmp/claude-1001/make_nb.py'; s=open(p).read()
def rep(old,new):
    global s
    assert old in s, old[:60]
    s=s.replace(old,new,1)
rep('''bad = set(same.file_1) | set(same.file_2)
use = [r for r in recs if r["trials"] is not None and r["path"] not in bad]''','''# A recording deposited twice is counted once: when only one of the two files has trials and both
# carry the same condition code, that file is kept; when both have trials, or the codes differ,
# the label cannot be trusted and both are left out.
has_trials = {r["path"]: r["trials"] is not None for r in recs}
strip = lambda i: re.sub(r"^bh\\d+_", "", i.lower())
bad = set()
for row in same.itertuples():
    if (has_trials[row.file_1] and has_trials[row.file_2]) or strip(row.id_1) != strip(row.id_2):
        bad |= {row.file_1, row.file_2}
print("left out:", sorted(p.split("/")[-1][:31] for p in bad if has_trials[p]))
use = [r for r in recs if r["trials"] is not None and r["path"] not in bad]''')
rep('import time\nimport warnings\n','import re\nimport time\nimport warnings\n')
rep('''print("\\nUnits files with fewer than 500 trials:")''','''print("\\nFiles with fewer than 500 trials:")''')
rep('''Fourteen of BH674's fifteen recordings are also deposited as BH678 (the fifteenth, `1500_300`,
also matches spike by spike; BH678's file holds 3 units), and fourteen of BH675's as BH677, sorted
again (96 units in place of 64) and without trials.''','''Fourteen of BH674's fifteen recordings are also deposited as BH678, and all fourteen of BH677's
are BH675's, sorted again (96 units in place of 64) and without trials. BH674's fifteenth file,
`1500_300_10V`, against BH678's file of that code (3 units) gives r = 0.25 in 5 ms bins, consistent
with one recording but not shown. Spike times of the re-sorted files agree only to a few
milliseconds, so the 5 ms correlation, not the 50 us coincidence, is the test.''')
rep('''files. In the pooled analyses below, every units file that is one of a pair is left out.''','''files. In the pooled analyses below a recording is counted once: the file with trials is kept
when its twin has none and the same code, and both files are left out when both have trials or
their codes differ.''')
rep('''not at the shifted ones; shams do not respond. Every subject with trials has a file whose
z is well above 3, so spikes and trials share a clock, and `start_time` is the ultrasound
trigger:''','''not at the shifted ones; shams do not respond (z at most 4.9). Every subject with trials has a
file with z above 3 (BH674 at most 3.7, the others 7.8 to 47.9), so spikes and trials share a
clock, and `start_time` is the ultrasound trigger:''')
rep('''does change at the trigger: its peak-to-peak amplitude is 1.2 to 7.3 times the baseline's
(median over channels), against about 1 in the control window. Whether this is an evoked
potential or a residual artifact cannot be told without the rigid recordings to compare. The RMS
of the trace rises in the window in three animals (1.1 to 1.9), which shows the raw traces and
their trials on one clock there; in BH625 and BH589 the RMS ratio is near 1, and the clock of
those raw files is consistent with the data but not shown.''','''does change at the trigger: its peak-to-peak amplitude is 1.2 to 7.3 times the baseline's
(median over channels), against 1.0 to 1.05 in the control window, and the ratio is 2 or more on
113 of 160 channels. By the claims file's criterion (a ratio of at least two counts as an
artifact) the flexible half would not pass in four of five animals. Whether this change is an
evoked potential or a residual artifact cannot be told without the rigid recordings. The change at
the trigger shows the raw traces and their trials on one clock in BH589, BH627, BH633 and BH643
(peak-to-peak ratio 2.3 to 7.3); in BH625 (1.18) the clock is consistent with the data but not
shown.''')
rep('''md(r"""
## Summary''','''md(r"""
With all units pooled and RSUs and FSUs not separated, the spike times hold strong responses at
1300 kPa that grow with pressure in the 1500 Hz, 30% series (mean time-locked response 105% at
100 kPa to 903% at 1300 kPa), much weaker responses in the 30 Hz, 0.6% series (128% at 1300 kPa),
and weak responses at 100 kPa in the DC and PRF series. Shams do not differ from baseline (signed-rank
p 0.95 and 0.90). In the 1500 Hz, 30%, 50 V recordings, spike counts drift over the trials
(time-locked median rho -0.065, p 0.003; delayed +0.044, p 1.4e-06). These numbers are given
in the notes of the blocked claims as context; they are not the paper's tests and decide nothing.
""")

md(r"""
## Summary''')
open(p,'w').write(s)
PYEOF
python $TMPDIR/edit2.py && echo ok
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/edit2.py", line 30, in <module>
    rep('''not at the shifted ones; shams do not respond. Every subject with trials has a file whose
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    z is well above 3, so spikes and trials share a clock, and `start_time` is the ultrasound
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    trigger:''','''not at the shifted ones; shams do not respond (z at most 4.9). Every subject with trials has a
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    file with z above 3 (BH674 at most 3.7, the others 7.8 to 47.9), so spikes and trials share a
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    clock, and `start_time` is the ultrasound trigger:''')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/edit2.py", line 4, in rep
    assert old in s, old[:60]
           ^^^^^^^^
AssertionError: not at the shifted ones; shams do not respond. Every subject
```

**Agent calls Bash**

```bash
grep -n "shifted ones; shams" -A3 /tmp/claude-1001/make_nb.py
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
grep -n "In units files at 50 V" -A6 /tmp/claude-1001/make_nb.py
```

```
308:In units files at 50 V and in most at 20 to 40 V the population responds at the trial starts and
309-not at the shifted times; shams do not respond. Every subject with trials has a file whose
310-z is well above 3, so spikes and trials share a clock, and `start_time` is the ultrasound
311-trigger: the response starts in the first 10 ms bin after it, and a second peak follows near
312-0.25 s, the paper's time-locked and delayed windows. Many 10 V files show no response, so their
313-clock is consistent with the data but not shown. The 84 files without trials have no clock to
314-check. The raw files are checked below, on their traces.
```

**Agent calls Bash**

```bash
sed -i "s/^rep('''not at the shifted ones; shams do not respond. Every/rep('''not at the shifted times; shams do not respond. Every/; s/^file with z above 3 (BH674 at most 3.7/file with z above 3 (BH674 at most 3.7/" $TMPDIR/edit2.py && sed -i "s/'''not at the shifted ones; shams do not respond (z at most 4.9)/'''not at the shifted times; shams do not respond (z at most 4.9)/" $TMPDIR/edit2.py && python $TMPDIR/edit2.py && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd  && python -c "
import json;s=json.load(open('schemas/entry.schema.json'));print(json.dumps(s['properties'],indent=0)[:3000]); print(s.get('required'))"
```

```
{
"schema_version": {
"const": 1
},
"name": {
"description": "Unique across the registry, and the name of the entry's directory.",
"type": "string",
"pattern": "^[a-z0-9]+(-[a-z0-9]+)*$",
"maxLength": 100
},
"type": {
"enum": [
"orientation",
"reproduction",
"analysis"
]
},
"title": {
"type": "string",
"minLength": 1,
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026 && cat > entry.yaml <<'EOF'
schema_version: 1
name: ramachandran-2026
type: reproduction
title: High pressure tFUS of rat S1 recorded with flexible electrodes (Ramachandran et al. 2026)
description: Tests the claims of Ramachandran et al. (2026) on dandiset 001363, which holds raw
  recordings from flexible NET electrodes in 5 rats and sorted spike times from 13 further subject
  ids during transcranial focused ultrasound at several pressures, duty cycles and pulse repetition
  frequencies. No claim can be tested. The paper splits every neural result by cell type,
  assigned from unit waveforms, and no file holds a waveform. The rigid-electrode recordings,
  simulations and temperature recordings are not deposited. The notebook checks the data and finds
  recordings deposited under two subjects, files without trial times, and stimulation codes with
  two meanings. It reports the pooled-unit responses as context.
license: Apache-2.0
notebooks:
- path: reproduce_ramachandran_2026.ipynb
  title: Ramachandran et al. (2026) on dandiset 001363
  runtime_minutes: 11
helpers:
- tfus.py
related:
- id: dandi:001363/0.260826.1943
  relation: uses_data
- id: doi:10.1038/s41378-026-01391-1
  relation: reproduces
EOF
printf "h5py\nmatplotlib\nnumpy\npandas\nremfile\nrequests\nscipy\nstatsmodels\n" > requirements.in
python $TMPDIR/make_nb.py && cd ../.. && python tools/entry.py lock entries/ramachandran-2026 2>&1 | tail -5; cat entries/ramachandran-2026/entry.yaml | grep python
```

```
wrote ramachandran-2026/requirements.lock.txt (Python 3.13, with hashes)
python: "3.13"
```

**Agent**

Entry files are written and locked. Running the notebook from a clean environment now (about 11 minutes). After that I'll write the attempt record using the executed numbers.

**Agent calls Bash**

```bash
date -u && python tools/entry.py run entries/ramachandran-2026 2>&1 | tail -15; date -u
```

```
Wed Dec  9 18:40:21 UTC 2026
Installed kernelspec registry-ramachandran-2026 in executed/ramachandran-2026/.venv/share/jupyter/kernels/registry-ramachandran-2026
pass  reproduce_ramachandran_2026.ipynb  (567 s)
Wed Dec  9 18:49:54 UTC 2026
```

**Agent calls Bash**

```bash
ls executed/ramachandran-2026/; . $TMPDIR/venv/bin/activate && python - <<'EOF'
import nbformat
nb=nbformat.read('executed/ramachandran-2026/reproduce_ramachandran_2026.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    if i<9: continue
    print(f'######## cell {i}', c.metadata.get('tags'))
    for o in c.outputs:
        if o.output_type=='error': print('ERROR',o.ename,o.evalue)
        if 'text' in o: print(o.text[:5000] if i not in (10,) else o.text[-2500:])
EOF
```

```
reproduce_ramachandran_2026.ipynb
result.json
######## cell 10 ['sanity']
loaded 213 units files (12696 units) in 87 s

BH678_4500_100_10v 0.996  0.848            True            0.064               0.040
sub-BH674_ses-20250627T165200_e       1500_600_10V sub-BH678_ses-20250911T235118.n  BH678_1500_600_10v 0.997  0.851            True            0.066               0.042
sub-BH674_ses-20250627T173800_e         30_300_10V sub-BH678_ses-20250911T231202.n    BH678_30_300_10v 0.997  0.851            True            0.074               0.048
sub-BH674_ses-20250627T164000_e         1500_6_10V sub-BH678_ses-20250911T233812.n    BH678_1500_6_10v 0.997  0.852            True            0.063               0.040
sub-BH674_ses-20250627T163400_e       1500_900_10V sub-BH678_ses-20250911T235430.n  BH678_1500_900_10v 0.997  0.867            True            0.070               0.044
sub-BH680_ses-20250626T172600_e       3000_150_10V sub-BH703_ses-20250917T152858.n  BH703_1500_600_10v 0.972  0.875            True            0.148               0.147
sub-BH674_ses-20250627T172700_e         30_300_20V sub-BH678_ses-20250911T231629.n    BH678_30_300_20v 0.997  0.882            True            0.080               0.050
sub-BH674_ses-20250627T154200_e         30_300_50V sub-BH678_ses-20250911T232747.n    BH678_30_300_50v 0.997  0.893            True            0.086               0.051
sub-BH674_ses-20250627T171900_e         30_300_30V sub-BH678_ses-20250911T232052.n    BH678_30_300_30v 0.997  0.893            True            0.087               0.052
sub-BH674_ses-20250627T160600_e         30_300_40V sub-BH678_ses-20250911T232357.n    BH678_30_300_40v 0.997  0.893            True            0.089               0.053

34 pairs hold the same recording (r_5ms > 0.4); the others have r_5ms at most 0.240
Subject pairs: {('BH670', 'BH670'): 1, ('BH670', 'BH672'): 1, ('BH670', 'BH673'): 1, ('BH672', 'BH673'): 1, ('BH674', 'BH678'): 13, ('BH674', 'BH703'): 1, ('BH675', 'BH677'): 14, ('BH675', 
[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit3.py <<'PYEOF'
p='/tmp/claude-1001/make_nb.py'; s=open(p).read()
def rep(old,new):
    global s
    assert old in s, old[:60]
    s=s.replace(old,new,1)
rep('''Fourteen of BH674's fifteen recordings are also deposited as BH678, and all fourteen of BH677's
are BH675's, sorted again (96 units in place of 64) and without trials. BH674's fifteenth file,
`1500_300_10V`, against BH678's file of that code (3 units) gives r = 0.25 in 5 ms bins, consistent
with one recording but not shown.''','''Thirteen of BH674's fifteen recordings are deposited again as BH678, and all fourteen of BH677's
are BH675's, sorted again (96 units in place of 64) and without trials. BH674's `1500_300_10V`,
against BH678's file of that code (3 units), gives r = 0.25 in 5 ms bins, consistent with one
recording but not shown.''')
rep('''1300 kPa that grow with pressure in the 1500 Hz, 30% series (mean time-locked response 105% at
100 kPa to 903% at 1300 kPa), much weaker responses in the 30 Hz, 0.6% series (128% at 1300 kPa),
and weak responses at 100 kPa in the DC and PRF series. Shams do not differ from baseline (signed-rank
p 0.95 and 0.90).''','''1300 kPa that grow with pressure in the 1500 Hz, 30% series (mean time-locked response 105% at
100 kPa to 903% at 1300 kPa), much weaker responses in the 30 Hz, 0.6% series (121% at 1300 kPa),
and weak responses at 100 kPa in the DC and PRF series (means up to 116%). Shams do not differ from
baseline (signed-rank p 0.41 time-locked and 0.83 delayed).''')
open(p,'w').write(s)
PYEOF
python $TMPDIR/edit3.py && . $TMPDIR/venv/bin/activate && python $TMPDIR/make_nb.py && echo ok; date -u
```

```
ok
Wed Dec  9 18:50:10 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "attempts/ramachandran-2026-01.yaml",
 "content": "schema_version: 3\nid: ramachandran-2026-01\ndatasets:\n- archive: dandi\n  id: \"001363\"\n  version: 0.260826.1943\n  doi: 10.48324/dandi.001363/0.260826.1943\n  relation: primary\npaper: doi:10.1038/s41378-026-01391-1\ndate: 2026-12-09\nentry: ramachandran-2026\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/48366366504\noutcomes:\n- claim: fig1-flexible-no-artifact\n  outcome: blocked\n  blocked_by: data_missing\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: claim:fig1-flexible-no-artifact\n  notes: No file is a raw recording with a rigid electrode. The 55 raw files all name the NET\n    electrode; the units files, which name a rigid probe, hold spike times only. The flexible half,\n    as the criterion asks, on the 50 V, 1500 Hz, 30% raw recording of each of the five raw animals\n    (taken as the 1300 kPa condition). The 1500 Hz spectral ratio of the 0 to 67 ms windows\n    (reading F2) has a median over channels of 2.91 to 4.18, against 2.89 to 3.01 in a baseline\n    window, and no channel reaches 10. The trial-averaged peak-to-peak amplitude in 0 to 67 ms is\n    1.18 to 7.31 times that of the baseline window (median over channels; 1.0 to 1.05 in a control\n    window), and at least twice on 113 of 160 channels, so by the criterion's factor of two the\n    flexible recordings would show a stimulus-locked change in four of five animals. Whether it is\n    an evoked potential or an artifact cannot be told here. Sorted units exist for no raw file.\n  deviations:\n  - The whole-recording spectrum (reading F1) was not computed; it would stream 3 GB per file.\n- claim: fig1m-vibration-peak\n  outcome: blocked\n  blocked_by: data_missing\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: claim:fig1-flexible-no-artifact\n  notes: No rigid-electrode recording is in the dandiset (see fig1-flexible-no-artifact). On the\n    flexible 50 V recordings the 1500 Hz ratio of the concatenated stimulation windows is at most\n    5.04 on any channel (medians 2.91 to 4.18), above 3 on 115 of 160 channels and above 10 on\n    none; in baseline windows it is above 3 on 64 of 160, since concatenating 67 ms windows itself\n    puts harmonics of 14.9 Hz near 1500 Hz.\n- claim: fig1n-artifact-linear\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs raw recordings with a rigid electrode at several pressures; none is in the dandiset.\n- claim: figs1c-snr-over-weeks\n  outcome: blocked\n  blocked_by: data_missing\n  notes: No animal has weekly recordings. The raw files cover one day per animal except BH589 (27\n    August and 18 November 2024), and the units files hold no waveforms from which a unit's\n    amplitude could be taken.\n- claim: fig2i-peak-displacement\n  outcome: blocked\n  blocked_by: data_missing\n  notes: A Sim4Life simulation; neither the model nor its output is deposited, in the dandiset or\n    elsewhere named by the paper.\n- claim: fig2jl-average-displacement\n  outcome: blocked\n  blocked_by: data_missing\n  notes: A simulation result; the output is not deposited.\n- claim: fig2m-relative-displacement\n  outcome: blocked\n  blocked_by: data_missing\n  notes: A simulation result; the output is not deposited.\n- claim: fig2no-arf-scales-with-pressure\n  outcome: blocked\n  blocked_by: data_missing\n  notes: A simulation result; the output is not deposited.\n- claim: figs2-arf-spike-rate-correlation\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig4a-rsu-time-locked-pressure, which depends on fig7a-cell-type-sorting\n    (blocked, no waveforms). With all units pooled, the mean time-locked responses of the 1500 Hz\n    series are 105.2, 133.7, 259.6, 380.9 and 902.8% from 100 to 1300 kPa (assuming 10 to 50 V\n    are those pressures); not correlated with the ARF here, as the claim is about RSUs.\n- claim: fig4-cell-type-pattern\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting (no waveforms). Pooled over all units, both windows\n    respond at 1300 kPa in both conditions (1500 Hz time-locked mean 902.8%, delayed 344.6%; 30 Hz\n    121.3% and 135.3%), so the cell-type split the claim is about cannot be seen without types.\n- claim: fig4a-rsu-time-locked-pressure\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting (no waveforms). Pooled over all units of BH670 to BH672\n    at 1500 Hz, the Kruskal-Wallis of the time-locked response across sham and five pressures has\n    p = 1e-37, 12 of 15 post hoc pairs are significant (B1), and 100, 700, 1000 and 1300 kPa are\n    above sham.\n- claim: figs3a-rsu-nonlinear-pressure\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting. The pooled time-locked means rise with pressure (105.2\n    to 902.8%), more steeply at high pressure; no fit was made, as the claim is about RSUs.\n- claim: fig4efh-30hz-high-pressures-only\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting. Pooled over all units at 30 Hz, 1000 and 1300 kPa are\n    above sham for the time-locked response and 700, 1000 and 1300 kPa for the delayed response,\n    under every reading of trials, windows, sham and post hoc level printed. This matches the sets\n    the paper gives, but on all units, not RSU and FSU.\n- claim: fig4ae-prf-dc-factor-time-locked\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting. Pooled two-way ANOVA on the time-locked response, PRF/DC\n    condition p = 8.9e-24 (A1) and 4.5e-22 (A2); mean 357.0% at 1500 Hz against 106.1% at 30 Hz. The\n    two conditions come from different animals (BH670 to BH672 at 1500 Hz; BH670, BH672 to BH675\n    and BH680 at 30 Hz).\n- claim: fig4bf-prf-dc-not-factor-delayed\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting. Pooled two-way ANOVA on the delayed response, PRF/DC\n    condition p = 2.4e-50 (A1) and 7.6e-47 (A2); mean 216.7% at 1500 Hz against 113.0% at 30 Hz,\n    medians 146.6 and 105.4%. On all units the condition is a factor of the delayed response, with\n    1500 Hz larger, unlike the paper's RSU statement; this is not the paper's test.\n- claim: disc-30hz-delayed-dominant\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting. Pooled means at 30 Hz, 1300 kPa are 121.3% time-locked\n    and 135.3% delayed; at 1500 Hz, 1300 kPa 902.8% and 344.6%.\n- claim: fig4dh-fsu-delayed-pressure\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting; FSUs cannot be identified.\n- claim: fig5-dc-1300-factor\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting. Pooled over all units at 1300 kPa, the Kruskal-Wallis\n    across sham and four DCs has p = 6.6e-33 (time-locked) and 6.1e-30 (delayed); 6, 30 and 60% are\n    above sham for the time-locked response, all four DCs for the delayed response.\n- claim: fig5-dc-1300-60-highest\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting. Pooled time-locked means at 1300 kPa are 101.9, 176.0,\n    902.8 and 518.8% for 0.6, 6, 30 and 60% DC, the highest at 30%.\n- claim: fig5-dc-100\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting. Pooled at 100 kPa, the Kruskal-Wallis has p = 8.4e-05\n    (time-locked) and 1.4e-25 (delayed); no DC is above sham for the time-locked response, and 6,\n    30 and 60% are for the delayed response.\n- claim: fig5-dc-pressure-factor\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting, as the readings name RSU and FSU responses.\n- claim: disc-dc-profile-shift\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting. Pooled time-locked means at 100 kPa are 100.0, 103.5,\n    103.2 and 107.9% (0.6 to 60% DC) and at 1300 kPa 101.9, 176.0, 902.8 and 518.8%.\n- claim: fig5cg-fsu-no-time-locked-dc\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting; FSUs cannot be identified.\n- claim: fig6-prf-factor\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting. Pooled Kruskal-Wallis across sham and five PRFs, 1300\n    kPa p = 1.6e-25 (time-locked) and 8.4e-38 (delayed); 100 kPa p = 0.018 to 0.027 by reading\n    (time-locked) and below 1e-45 (delayed).\n- claim: fig6-prf-1300-highest\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting. Pooled time-locked means at 1300 kPa are 155.9, 262.5,\n    902.8, 528.4 and 264.8% for 30 to 4500 Hz; delayed 142.5, 262.2, 344.6, 329.4 and 403.3%.\n- claim: fig6-prf-100\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting. Pooled at 100 kPa, no PRF is above sham for the\n    time-locked response; 1500, 3000 and 4500 Hz are above sham for the delayed response.\n- claim: fig6cg-fsu-no-time-locked-prf\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting; FSUs cannot be identified.\n- claim: disc-prf-rise-then-rsu-decline\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting. The pooled time-locked means at 1300 kPa rise from 30\n    to 1500 Hz and fall at 3000 and 4500 Hz (155.9, 262.5, 902.8, 528.4, 264.8%).\n- claim: disc-high-pressure-makes-effective\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting. Pooled, 0.6% DC is above sham at 1300 kPa for the\n    delayed response and at 100 kPa for neither window; 30 Hz PRF is above sham at 1300 kPa in both\n    windows and at 100 kPa in neither.\n- claim: disc-sham-no-response\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting, as the criterion tests each cell type. Pooled over the\n    242 units of the six sham recordings with trials, the time-locked response has mean 100.7%\n    (signed-rank against 100%, p = 0.408) and the delayed 100.5% (p = 0.833). Three further sham\n    files have no trials, and two of these repeat recordings of BH674 and BH675.\n- claim: disc-no-cumulative-trend\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting. Pooled over the 76 units of the three 1500 Hz, 30%, 50 V\n    recordings, the Spearman correlation of spike count with trial number has median -0.065 in the\n    time-locked window (signed-rank p = 0.0027) and 0.044 in the delayed window (p = 1.4e-06); the\n    last 100 against the first 100 trials differ by medians of -0.085 and 0.070 spikes (p = 0.028\n    and 1.1e-05). On all units there are small trends over the trials.\n- claim: fig7a-cell-type-sorting\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The cell type is assigned from each unit's average waveform (Materials and methods,\n    Electrophysiology, paragraph 2). No units table holds a waveform, a channel or a cell-type label\n    (the only column is spike_times), and the raw files hold no sorted units. Sorting the raw files\n    again would not give the paper's units (Plexon Offline Sorter, a commercial program) and would\n    stream 181 GB.\n- claim: figs5-temperature\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The fiber-optic temperature recordings of four rats are not in the dandiset, and the paper\n    names no other deposit.\n- claim: figs5d-temperature-time-course\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The temperature recordings are not deposited.\nfindings:\n- kind: data_missing\n  severity: major\n  statement: No units table holds waveforms, channels or cell-type labels; the only column is\n    spike_times. The raw files, from five other animals, hold no sorted units. Every neural result\n    of the paper is split into RSUs and FSUs by the waveform's initial and after-hyperpolarization\n    durations, so none can be computed from the dandiset.\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: finding-no-waveforms\n- kind: data_missing\n  severity: major\n  statement: The 84 files of BH677, BH678, BH694, BH695, BH696 and BH703 have no trials table and\n    no other record of the ultrasound triggers, so no response can be computed from them.\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: finding-no-trials\n- kind: metadata_error\n  severity: critical\n  statement: Recordings are deposited more than once under different subjects or conditions,\n    matched by the correlation of population spike counts in 5 ms bins (0.45 to 0.89, against at\n    most 0.24 for other pairs). Thirteen of BH674's files are BH678's, re-sorted; all fourteen of\n    BH677's are BH675's; BH674's and BH675's shams are BH703's and BH696's; BH680's 3000_150_10V is\n    BH703's 1500_600_10v. Among files with trials, BH670's 30_300_40V (6 June 2025) and 30_300_50V\n    (9 June) are one recording, as are BH670 and BH673 3000_150_10V, BH670 and BH672 4500_100_10V,\n    and BH672 and BH673 30_300_30V, each pair also with identical trial tables. The files do not\n    say which label is right.\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: finding-duplicate-recordings\n- kind: metadata_error\n  severity: major\n  statement: The raw recording BH643_4500_67_50V is deposited twice, as sub-BH643_ecephys.nwb and\n    sub-BH643_ses-20241220T195303_ecephys.nwb, with identical traces and trial tables.\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: finding-duplicate-raw\n- kind: metadata_insufficient\n  severity: major\n  statement: Stimulation parameters are coded only in the identifier, as PRF, N and voltage. N is\n    the burst duration in microseconds in some files and the number of 1.5 MHz cycles in others,\n    so the code 1500_600 is 90% duty cycle at 50 V and 60% at 10 V; one code (BH677 300_15000)\n    gives no possible duty cycle; pressure is given only as voltage (10 to 50 V, and 15 and 25 V in\n    BH589), with no mapping to the paper's pressures; the sham is called control with no\n    description of where it was aimed.\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: finding-condition-codes\n- kind: metadata_error\n  severity: major\n  statement: The units files with trials name the device A1x32-Poly3-10mm-50-177-A32, a rigid silicon\n    probe, with a three-column contact layout (10, 12 and 10 contacts), while the paper says all\n    recordings used NET electrodes and the raw files name the NET electrode. The data cannot settle\n    which electrode recorded these units.\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: finding-device\n- kind: other\n  about: data\n  severity: minor\n  statement: Units files hold 500 trials and BH672's recordings of 12 May 2025 hold 346 to 495,\n    where the Methods give 505; one raw file (BH643 30_15000_50V) holds 46 trials. Trials last 2.2 s\n    in units files and 1.5 s in raw files, and what stop_time marks is not described.\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: sanity\n- kind: metadata_error\n  severity: minor\n  statement: The archive counts 18 subjects where the paper reports 10 rats, and two subject ids\n    (BH677, BH678) repeat other animals' recordings. Subjects with trials are all aged P24W, for\n    recordings a year apart; the subjects without trials have sex U, where the paper used male\n    rats.\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: sanity\n- kind: paper_inconsistency\n  statement: The Methods give the 30 Hz, 0.6% condition a TBD of 300 us, which at 30 Hz is 0.9% duty\n    cycle. 0.6% at 30 Hz is 200 us, 300 cycles of 1.5 MHz, which is what the files' code 30_300\n    gives when N is read as cycles.\n"
}
```

```
File created successfully at: attempts/ramachandran-2026-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && python - <<'EOF'
import nbformat
nb=nbformat.read('executed/ramachandran-2026/reproduce_ramachandran_2026.ipynb',4)
t=''.join(o.get('text','') for o in nb.cells[27].outputs); print(t[t.find('=== prf_100kPa'):])
EOF
```

```
=== prf_100kPa: units per animal and level
level    sham  30  300  1500  3000  4500
subject                                 
BH670      23  21   20    22     0     0
BH672      16  20   14    16    16     0
BH673       0  24   28    26     0    20
BH674      64  64   64    64    64    64
BH675      58  65    0    64    64    64
BH680      64  64   64    64     0    64
time_locked: Kruskal-Wallis p = 0.018 (without sham 0.009); significant pairs (B1) 1 of 15; above sham: []
   means: {'sham': 101.0, '30': 101.0, '300': 107.9, '1500': 103.2, '3000': 99.7, '4500': 98.3} | medians: {'sham': 100.2, '30': 100.6, '300': 101.1, '1500': 100.3, '3000': 98.7, '4500': 99.4}
delayed: Kruskal-Wallis p = 2.2e-45 (without sham 4.1e-38); significant pairs (B1) 12 of 15; above sham: ['1500', '3000', '4500']
   means: {'sham': 100.7, '30': 98.6, '300': 102.3, '1500': 109.0, '3000': 107.0, '4500': 117.1} | medians: {'sham': 100.1, '30': 98.8, '300': 101.8, '1500': 107.2, '3000': 106.3, '4500': 111.1}
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='attempts/ramachandran-2026-01.yaml'; s=open(p).read()
old='''kPa p = 1.6e-25 (time-locked) and 8.4e-38 (delayed); 100 kPa p = 0.018 to 0.027 by reading
    (time-locked) and below 1e-45 (delayed).'''
assert old in s
s=s.replace(old,'''kPa p = 1.6e-25 (time-locked) and 8.4e-38 (delayed); 100 kPa p = 0.018 (time-locked; 0.020
    with all trials and PSTH bins) and 2.2e-45 (delayed).''')
s=s.replace('1.18 to 7.31 times that of the baseline window (median over channels; 1.0 to 1.05 in a control','1.18 to 7.31 times that of the baseline window (median over channels; 0.99 to 1.05 in a control')
open(p,'w').write(s)
p='/tmp/claude-1001/make_nb.py'; s=open(p).read()
for a,b in [('(median over channels), against 1.0 to 1.05 in the control window','(median over channels), against 0.99 to 1.05 in the control window'),('series (means up to 116%)','series (means up to 117%)')]:
    assert a in s; s=s.replace(a,b)
open(p,'w').write(s)
EOF
. $TMPDIR/venv/bin/activate && python $TMPDIR/make_nb.py && echo ok
```

```
ok
```

**Agent calls Write**

```json
{
 "file_path": "entries/ramachandran-2026/README.md",
 "content": "# Ramachandran et al. (2026) on dandiset 001363\n\nTests the claims of [Ramachandran et al. (2026)](https://doi.org/10.1038/s41378-026-01391-1) on\n[DANDI:001363](https://dandiarchive.org/dandiset/001363/0.260826.1943), version 0.260826.1943. The\ndandiset holds raw recordings from flexible NET electrodes in 5 rats (55 files, no sorted units),\nsorted spike times with trial times from 7 subject ids (129 files), and sorted spike times without\ntrial times from 6 more (84 files).\n\n| Claim | Outcome |\n|---|---|\n| Flexible electrodes remove the vibration artifact of rigid ones (Figure 1, three claims) | Blocked: data missing (no rigid-electrode recording) |\n| Signal quality over six weeks (Supplementary Figure 1C) | Blocked: data missing |\n| Simulated displacement and radiation force (Figure 2, four claims) | Blocked: data missing |\n| RSU and FSU sorting by waveform (Figure 7A) | Blocked: data missing (no waveforms) |\n| RSU and FSU responses to pressure, duty cycle and PRF, sham and trends (Figures 4 to 6, Supplementary Figures 2 and 3, Discussion; 22 claims) | Blocked: data missing (depend on the cell types) |\n| Brain temperature (Supplementary Figure 5, two claims) | Blocked: data missing |\n\nNo claim could be tested. Every neural result of the paper is split by cell type, assigned from\neach unit's average waveform, and no file holds a waveform. For the blocked claims the notebook\nreports, as context, the responses with all units pooled; these are not the paper's tests.\n\nChecks made (in the notebook's data check): the file inventory and what each kind of file holds;\nthe stimulation codes against the paper's design; trial counts, trial lengths and intervals; unit\ncounts and subject metadata; a scan of every pair of units files for recordings deposited twice;\na byte comparison of two raw files with one identifier; that spikes and trials share a clock\n(response at the trial starts against shifted times, per file); and, on the raw 50 V recordings,\nthe change of the trace at the trigger.\n\nWhat was found about the dataset, with the cell that shows each, is in the attempt record,\n[`attempts/ramachandran-2026-01.yaml`](../../attempts/ramachandran-2026-01.yaml): no waveforms;\nno trial times in 84 files; recordings deposited under two subjects or two conditions; one raw\nrecording deposited twice; stimulation codes with two meanings and pressure given only as voltage;\na rigid probe named as the device of the units files.\n\n- `reproduce_ramachandran_2026.ipynb`: the data check, the flexible-electrode measures and the\n  pooled analyses. It takes about ten minutes, most of it streaming the raw windows.\n- `tfus.py`: listing and streaming the files, reading the condition codes, unit responses, the\n  duplicate scan and the raw-window reader. Other notebooks on this dandiset can import it.\n"
}
```

```
File created successfully at: entries/ramachandran-2026/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py check entries/ramachandran-2026 2>&1 | tail -30
```

```
Wed Dec  9 18:51:32 UTC 2026
0 error(s)
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='/tmp/claude-1001/make_nb.py'; s=open(p).read()
for a,b in [('figs2-arf-spike-rate-correlation and the 21 claims on RSU and FSU responses','figs2-arf-spike-rate-correlation and the 22 claims on RSU and FSU responses'),
            ('figs2-arf-spike-rate-correlation and the 21 response claims','figs2-arf-spike-rate-correlation and the 22 response claims')]:
    assert a in s; s=s.replace(a,b)
open(p,'w').write(s)
p='entries/ramachandran-2026/README.md'; s=open(p).read()
a='Supplementary Figures 2 and 3, Discussion; 22 claims)'; assert a in s; s=s.replace(a,'Supplementary Figures 2 and 3, Discussion; 23 claims)'); open(p,'w').write(s)
p='attempts/ramachandran-2026-01.yaml'; s=open(p).read()
a='''    in units files and 1.5 s in raw files, and what stop_time marks is not described.
  notebook: reproduce_ramachandran_2026.ipynb
  output: sanity
'''; assert a in s; s=s.replace(a,'''    in units files and 1.5 s in raw files, and what stop_time marks is not described.
''')
a='''    recordings a year apart; the subjects without trials have sex U, where the paper used male
    rats.
  notebook: reproduce_ramachandran_2026.ipynb
  output: sanity
'''; assert a in s; s=s.replace(a,'''    recordings a year apart; the subjects without trials have sex U, where the paper used male
    rats.
''')
open(p,'w').write(s)
EOF
. $TMPDIR/venv/bin/activate && python $TMPDIR/make_nb.py && grep -c "" entries/ramachandran-2026/reproduce_ramachandran_2026.ipynb && date -u && python tools/entry.py all entries/ramachandran-2026 2>&1 | tail -8; date -u
```

```
834
Wed Dec  9 18:51:51 UTC 2026
Traceback (most recent call last):
  File "tools/entry.py", line 59, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
Wed Dec  9 18:51:51 UTC 2026
```

**Agent calls Bash**

```bash
date -u && /opt/hostedtoolcache/Python/3.13.18/x64/bin/python tools/entry.py all entries/ramachandran-2026 2>&1 | tail -8; date -u
```

```
Wed Dec  9 18:51:53 UTC 2026
Installed kernelspec registry-ramachandran-2026 in executed/ramachandran-2026/.venv/share/jupyter/kernels/registry-ramachandran-2026
0 error(s)
pass  reproduce_ramachandran_2026.ipynb  (623 s)
Wed Dec  9 19:02:28 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate && python - <<'EOF'
import nbformat,re
nb=nbformat.read('executed/ramachandran-2026/reproduce_ramachandran_2026.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    t=''.join(o.get('text','') for o in c.outputs)
    if any(o.output_type=='error' for o in c.outputs): print('ERROR in',i)
    for l in t.splitlines():
        if re.search(r'(Kruskal|sham time|rho|A1 =|in \d+ s|pairs hold|largest z|channels with|left out as|BH6\d\d +BH6\d\d_1500_200)',l): print(i,l[:200])
EOF
```

```
1 surveyed 268 files in 81 s
10 loaded 213 units files (12696 units) in 89 s
10 34 pairs hold the same recording (r_5ms > 0.4); the others have r_5ms at most 0.240
16 per subject, the largest z: {'BH670': 47.9, 'BH671': 36.6, 'BH672': 39.7, 'BH673': 7.8, 'BH674': 3.7, 'BH675': 18.8, 'BH680': 18.4}
24 5 files in 384 s
24 BH625   BH625_1500_200_50V    500        2.91         3.86       2.92       2.92    1.18      1.05    1.00      1.00
24 BH627   BH627_1500_200_50V    500        4.18         5.04       3.01       3.03    7.31      1.03    1.86      1.00
24 BH633   BH633_1500_200_50V    500        4.14         4.66       2.89       2.98    7.25      1.00    1.94      1.01
24 BH643   BH643_1500_200_50V    500        3.16         4.13       2.93       2.97    5.43      0.99    1.12      1.00
24 channels with spectral ratio > 3 / > 10 in 0-67 ms: 115 / 0 of 160 | in the baseline window: 64 / 0
24 channels with trial-averaged peak-to-peak ratio >= 2 in 0-67 ms: 113 of 160 | in the control window: 0
27 units files with trials: 129 | left out as duplicates: 10 | used: 119
27 time_locked: Kruskal-Wallis p = 1e-37 (without sham 4.7e-30); significant pairs (B1) 12 of 15; above sham: ['100', '700', '1000', '1300']
27 delayed: Kruskal-Wallis p = 1.5e-53 (without sham 8.2e-42); significant pairs (B1) 12 of 15; above sham: ['400', '700', '1000', '1300']
27 time_locked: Kruskal-Wallis p = 8.3e-45 (without sham 7.4e-43); significant pairs (B1) 9 of 15; above sham: ['1000', '1300']
27 delayed: Kruskal-Wallis p = 3.3e-95 (without sham 1.2e-83); significant pairs (B1) 12 of 15; above sham: ['700', '1000', '1300']
27 time_locked: Kruskal-Wallis p = 6.6e-33 (without sham 5.7e-25); significant pairs (B1) 8 of 10; above sham: ['6', '30', '60']
27 delayed: Kruskal-Wallis p = 6.1e-30 (without sham 6.1e-10); significant pairs (B1) 7 of 10; above sham: ['0.6', '6', '30', '60']
27 time_locked: Kruskal-Wallis p = 8.4e-05 (without sham 3.9e-05); significant pairs (B1) 2 of 10; above sham: []
27 d
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python tools/entry.py handover entries/ramachandran-2026 2>&1 | tail -5; git status --short; date -u
```

```
wrote executed/ramachandran-2026/handover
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
?? attempts/ramachandran-2026-01.yaml
?? entries/ramachandran-2026/
?? scripts
Wed Dec  9 19:02:57 UTC 2026
```

**Agent calls Bash**

```bash
ls -la entries/ramachandran-2026/; ls -la scripts | head
```

```
total 196
drwxr-xr-x   4 runner runner  4096 Dec  9 18:51 .
drwxr-xr-x 401 runner runner 20480 Dec  9 18:04 ..
drwxr-xr-x   3 runner runner  4096 Dec  9 18:09 .claude
-rw-r--r--   1 runner runner  2813 Dec  9 18:51 README.md
drwxr-xr-x   2 runner runner  4096 Dec  9 18:28 __pycache__
-rw-r--r--   1 runner runner  1206 Dec  9 18:40 entry.yaml
-rw-r--r--   1 runner runner 44487 Dec  9 18:51 reproduce_ramachandran_2026.ipynb
-rw-r--r--   1 runner runner    64 Dec  9 18:40 requirements.in
-rw-r--r--   1 runner runner 86865 Dec  9 18:40 requirements.lock.txt
-rw-r--r--   1 runner runner 19331 Dec  9 18:28 tfus.py
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  9 17:49 scripts
```

**Agent calls Bash**

```bash
ls -la entries/ramachandran-2026/.claude; find entries/ramachandran-2026/.claude | head; rm -rf entries/ramachandran-2026/__pycache__
```

```
total 12
drwxr-xr-x 3 runner runner 4096 Dec  9 18:09 .
drwxr-xr-x 4 runner runner 4096 Dec  9 18:51 ..
drwx------ 2 runner runner 4096 Dec  9 18:09 .cc-writes
entries/ramachandran-2026/.claude
entries/ramachandran-2026/.claude/.cc-writes
```

**Agent**

All 34 claims are blocked. None of them can be tested on DANDI:001363 (version 0.260826.1943). The entry is written, locked, checked (0 errors) and run from a clean environment (pass, 623 s), and the verifier's package is built in `executed/ramachandran-2026/handover/`. Nothing is committed.

**1. Outcome per claim**

| Claims | Outcome |
|---|---|
| Rigid vs. flexible electrode artifact, 3 claims (fig1-flexible-no-artifact, fig1m, fig1n) | blocked, data_missing: there is no raw recording from a rigid electrode. For fig1-flexible-no-artifact the notebook reports the flexible half, as the criterion asks. |
| Signal quality over six weeks (figs1c-snr-over-weeks) | blocked, data_missing: no animal has weekly recordings |
| Simulations, 4 claims (fig2i, fig2jl, fig2m, fig2no) | blocked, data_missing: the simulation output is not deposited |
| RSU/FSU sorting (fig7a-cell-type-sorting) | blocked, data_missing: no file holds a waveform |
| figs2-arf-spike-rate-correlation and the 22 claims on RSU and FSU responses | blocked, data_missing: they all depend on fig7a |
| Temperature, 2 claims (figs5-temperature, figs5d) | blocked, data_missing |

The notes of the blocked claims give the responses with all units pooled. These are context only, not the paper's test, and decide no outcome.

**2. What was found about the dataset**
- **No waveforms anywhere.** The units tables hold only `spike_times`. The raw files (5 rats, 181 GB) hold no sorted units. Every neural result in the paper rests on waveform-based RSU/FSU typing. (major)
- **No trial times in 84 files** from 6 subject ids (BH677, BH678, BH694 to BH703). (major)
- **Recordings deposited more than once (critical).** Thirteen of BH674's files are BH678's, re-sorted, and all 14 of BH677's files are BH675's. Two sham files appear again under another subject. BH680's `3000_150_10V` is the same recording as BH703's `1500_600_10v`, two different conditions. Four pairs of files with trials each hold one recording under two subjects or two voltages. The files don't say which label is right.
- **One raw recording deposited twice** (BH643 `4500_67_50V`): traces and trial tables are byte-identical. (major)
- **Condition codes are ambiguous.** Stimulation parameters exist only in the identifier string. The middle number is a burst length in microseconds in some files and a count of 1.5 MHz cycles in others, so `1500_600` means 90% duty cycle at 50 V and 60% at 10 V. One code (BH677 `300_15000`) gives no possible duty cycle. Pressure is given only as voltage. (major)
- **Device mismatch.** The units files name a rigid NeuroNexus probe (A1x32-Poly3) with a three-column layout; the paper says every recording used a NET electrode. (major)
- **Minor:** 500 trials per file (346 to 495 in BH672's recordings of 12 May 2025) where the Methods give 505; 18 subject ids where the paper has 10 rats; subjects without trials have sex "U".
- **Paper inconsistency:** the Methods give a 300 µs burst for the 30 Hz, 0.6% condition, which is 0.9%. The files' `30_300` code reads as 300 cycles (200 µs = 0.6%).
- **Assumption, used only in the pooled context analyses:** 10 to 50 V correspond to 100 to 1300 kPa in order. No outcome rests on it, so there are no questions for the paper's authors. I asked a reader nothing; the claims file does not misread the paper.
- **Dataset to list:** none found beyond DANDI:001363.

**3. Where the protocol was unclear or missing something**
1. It doesn't say what to do with blocked claims when the data still allow related analyses. I kept every outcome blocked and put the pooled numbers, labelled as not judged, in the notes.
2. It doesn't say how to count a recording deposited twice when only one copy has trial times. I kept the copy with trials when the condition codes match, and dropped both copies when both have trials or the codes differ.
3. The `claim:<id>` tag is described only for tested claims. I tagged the flexible-half cell `claim:fig1-flexible-no-artifact` even though the claim is blocked.
4. The protocol asks for a seed sensitivity check but this attempt has no random draws, so it doesn't apply. No seeds were used.
5. The `finding-<name>` cells are to "load only what it needs", but the scan that finds duplicate recordings needs every units file. I kept the full scan in a sanity cell and wrote a short finding cell that loads only five example pairs.

**4. Runtime and failures**
- About 1 h 15 min of the 5 h run (17:50 to about 19:05 UTC).
- The notebook takes about 10 minutes; streaming the raw windows is about 6 of that.
- An early development run that read raw files in parallel reached 11.5 GB of memory. Fixed by capping remfile's cache and reading the files serially; peak is about 1.5 GB per file.
- `tools/entry.py` fails if run from the development venv (it has no `yaml`); I ran it with the system Python.
- Untracked files I didn't create (`.bashrc`, `.mcp.json`, `scripts`, and others at the repo root, plus `entries/ramachandran-2026/.claude/.cc-writes`) are left untouched.

## End of run

76 turns, 68 minutes, $7.15 at API prices, result: success.
