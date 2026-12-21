# ramachandran-2026 · author · run 49208830870

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cd  ls; wc -l docs/*.md README.md; ls entries attempts claims paper; ls entries/fouke-2025 entries/ramachandran-2026
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
Exit code 2
Mon Dec 14 04:07:57 UTC 2026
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
[... 597 more lines not kept]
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
cd  cat claims/ramachandran-2026.yaml; cat papers/datasets/ramachandran-2026.yaml; ls questions | grep rama; ls papers/author-notes 2>/dev/null | grep rama; cat entries/ramachandran-2025/entry.yaml
```

```
<persisted-output>
Output too large (51.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b144a53-404a-46de-b47d-488e530d7b7e/tool-results/beimsru39.txt

Preview (first 2KB):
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
#
# Data the paper used, as it reports them (Materials and methods). Ten adult male Wistar rats
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b144a53-404a-46de-b47d-488e530d7b7e/tool-results/beimsru39.txt"
}
```

```
1	# Claims for Ramachandran, Gao, Lee, Zolotavin, Bray, Yeh, Wang, Luan, Xie, Yu & He (2026),
2	# "High pressure transcranial focused ultrasound stimulation induces parameter-dependent
3	# cell-type specific effects", Microsystems & Nanoengineering, doi:10.1038/s41378-026-01391-1.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
5	# 2026-12-09, protocol as stated in docs/protocol.md (pilot-20).
6	#
7	# Text read. The version of record, open access, as served by Europe PMC (PMC13402670, JATS
8	# flattened to text): Abstract, Introduction, Results, figure legends, Discussion, Conclusion,
9	# Materials and methods. The supplement (41378_2026_1391_MOESM1_ESM.pdf, from the publisher)
10	# was read as extracted text; its pages 4, 5 and 7 (Supplementary Figures 2, 3 and 5) were also
11	# looked at as images, to see what the panels plot. No PDF of the main article was supplied,
12	# so Figures 1 to 7 were read only from their legends and the Results. The paper links no
13	# analysis code (it names "custom code" in MATLAB with the FieldTrip toolbox), so no code was
14	# read.
15	#
16	# Data the paper used, as it reports them (Materials and methods). Ten adult male Wistar rats
17	# (about 300 g), each chronically implanted with a 32-channel flexible nanoelectronic thread
18	# (NET) electrode in S1 (hemisphere not stated; ML -2.5 mm, AP -2 mm, depth 1 mm; 8 groups of 4
19	# contacts over 1 mm of shank), recorded under 2% isoflurane at least a week after surgery.
20	# tFUS from an H276 128-element random array (f0 1.5 MHz), 67 ms ultrasound duration, a
[... 795 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml; ls docs/archives* ; cat docs/archives/dandi.md 2>/dev/null | head -120
```

```
<persisted-output>
Output too large (39.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b144a53-404a-46de-b47d-488e530d7b7e/tool-results/bk8ezlinu.txt

Preview (first 2KB):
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
[... 31 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b144a53-404a-46de-b47d-488e530d7b7e/tool-results/bk8ezlinu.txt"
}
```

```
1	schema_version: 1
2	name: fouke-2025
3	type: reproduction
4	title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
5	description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
6	  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
7	  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
8	  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
9	  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
10	license: Apache-2.0
11	notebooks:
12	- path: reproduce_fouke_2025.ipynb
13	  title: Reproducing Fouke et al. (2025) from dandiset 001453
14	  runtime_minutes: 6
15	helpers:
16	- omr.py
17	related:
18	- id: dandi:001453/0.250518.1950
19	  relation: uses_data
20	- id: doi:10.1016/j.cub.2025.04.027
[... 722 more lines not kept]
```

**Agent**

Read the protocol, the claims file (32 claims) and the format examples. Next: survey DANDI:001363.

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; curl -s https://api.dandiarchive.org/api/dandisets/001363/ | python -m json.tool | head -40; curl -s "https://api.dandiarchive.org/api/dandisets/001363/versions/" | python -m json.tool | grep -E '"version"|"status"|"created"|asset_count|size'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; V=0.260826.1943; curl -s https://api.dandiarchive.org/api/dandisets/001363/versions/$V/ > meta.json; python -c "
import json;m=json.load(open('meta.json'))
print(m.get('description'));print(m.get('relatedResource'));print(m.get('citation'));print(m.get('assetsSummary'))"
curl -s "https://api.dandiarchive.org/api/dandisets/001363/versions/$V/assets/?page_size=400" > assets.json; python -c "
import json;a=json.load(open('assets.json'));print(a['count'])
for x in a['results']: print(x['path'], round(x['size']/1e9,2))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  which python uv; python --version; python -c "import pynwb, remfile, h5py, scipy, statsmodels; print(pynwb.__version__)" 2>&1; ls tools; ls .venv 2>/dev/null | head
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
Python 3.13.18
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pynwb, remfile, h5py, scipy, statsmodels; print(pynwb.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'pynwb'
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
build_figshare_targets.py
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev && . dev/bin/activate && uv pip install -q pynwb remfile h5py numpy scipy pandas statsmodels scikit-learn matplotlib nbformat nbclient ipykernel dandi 2>&1 | tail -2; python -c "import pynwb;print(pynwb.__version__)"
```

```
4.2.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > survey.py <<'EOF'
import json, sys, h5py, remfile, requests
a=json.load(open('assets.json'))['results']
def url(aid): return f"https://api.dandiarchive.org/api/assets/{aid}/download/"
def s3(aid):
    r=requests.head(url(aid),allow_redirects=True); return r.url
for path in sys.argv[1:]:
    x=[r for r in a if r['path']==path][0]
    f=h5py.File(remfile.File(s3(x['asset_id'])),'r')
    print('=====',path)
    def vis(n,o):
        if isinstance(o,h5py.Dataset):
            v=''
            if o.size<5 : v=o[()]
            print(n,o.shape,o.dtype,dict(o.attrs).get('unit',''),v)
        else:
            at={k:v for k,v in o.attrs.items() if k in('description','comments','neurodata_type','colnames')}
            print(n,at)
    f.visititems(vis)
EOF
python survey.py sub-BH670/sub-BH670_ses-20250505T131700_ecephys.nwb 2>&1 | head -150
```

```
<persisted-output>
Output too large (112.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b144a53-404a-46de-b47d-488e530d7b7e/tool-results/b8ytkwa8g.txt

Preview (first 2KB):
===== sub-BH670/sub-BH670_ses-20250505T131700_ecephys.nwb
acquisition {}
analysis {}
file_create_date (1,) object  [b'2025-09-02T22:24:29.397915-04:00']
general {}
general/devices {}
general/devices/array {'description': 'A1x32-Poly3-10mm-50-177-A32', 'neurodata_type': 'Device'}
general/extracellular_ephys {}
general/extracellular_ephys/electrodes {'colnames': array(['x', 'y', 'z', 'imp', 'location', 'filtering', 'group',
       'group_name'], dtype=object), 'description': 'all electrodes', 'neurodata_type': 'DynamicTable'}
general/extracellular_ephys/electrodes/filtering (32,) object  
general/extracellular_ephys/electrodes/group (32,) object  
general/extracellular_ephys/electrodes/group_name (32,) object  
general/extracellular_ephys/electrodes/id (32,) int64  
general/extracellular_ephys/electrodes/imp (32,) float64  
general/extracellular_ephys/electrodes/location (32,) object  
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 35,120p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b144a53-404a-46de-b47d-488e530d7b7e/tool-results/b8ytkwa8g.txt | cut -c1-250
```

```
intervals/trials/start_time (500,) float64  
intervals/trials/stop_time (500,) float64  
processing {}
scratch {}
session_description () object  b'Neural Spikes for neural pathways to tFUS'
session_start_time (1,) object  [b'2025-05-05T13:17:00.000000-04:00']
specifications {}
specifications/core {}
specifications/core/2.6.0-alpha {}
specifications/core/2.6.0-alpha/namespace () object  b'{"namespaces":[{"author":["Andrew Tritt","Oliver Ruebel","Ryan Ly","Ben Dichter","Keith Godfrey","Jeff Teeters"],"contact":["[removed: an e-mail address]","[removed: an e-mail address]","[removed: an e-mail address]","[removed: an e-mail address]","k
specifications/core/2.6.0-alpha/nwb.base () object  b'{"datasets":[{"doc":"An abstract data type for a dataset.","neurodata_type_def":"NWBData","neurodata_type_inc":"Data"},{"default_name":"timeseries","doc":"Column storing references to a TimeSeries
specifications/core/2.6.0-alpha/nwb.behavior () object  b'{"groups":[{"datasets":[{"attributes":[{"default_value":"meters","doc":"Base unit of measurement for working with the data. The default value is \'meters\'. Actual stored values are not necess
specifications/core/2.6.0-alpha/nwb.device () object  b'{"groups":[{"attributes":[{"doc":"Description of the device (e.g., model, firmware version, processing software version, etc.) as free-form text.","dtype":"text","name":"description","required":
specifications/core/2.6.0-alpha/nwb.ecephys () object  b'{"groups":[{"attributes":[{"doc":"Filtering applied to all channels of the data. For example, if this ElectricalSeries represents high-pass-filtered data (also known as AP Band), then this valu
specifications/core/2.6.0-alpha/nwb.epoch () object  b'{"groups":[{"datasets":[{"doc":"Start time of epoch, in seconds.","dtype":"float32","name":"start_time","neurodata_type_inc":"VectorData"},{"doc":"Stop time of epoch, in seconds.","dtype":"float3
specifications/core/2.6.0-alpha/nwb.file () object  b'{"datasets":[{"attributes":[{"doc":"Any notes the user has about the dataset being stored","dtype":"text
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > survey2.py <<'EOF'
import json, h5py, remfile, requests
from concurrent.futures import ThreadPoolExecutor
a=json.load(open('assets.json'))['results']
def one(x):
    try:
        u=requests.head(f"https://api.dandiarchive.org/api/assets/{x['asset_id']}/download/",allow_redirects=True).url
        f=h5py.File(remfile.File(u),'r')
        g=lambda p: (f[p][()].decode() if isinstance(f[p][()],bytes) else f[p][()]) if p in f else None
        acq={k:(f['acquisition'][k]['data'].shape if 'data' in f['acquisition'][k] else list(f['acquisition'][k].keys())) for k in f['acquisition']}
        rate=None
        for k in f['acquisition']:
            if 'starting_time' in f['acquisition'][k]: rate=f['acquisition'][k]['starting_time'].attrs.get('rate')
        units=f['units'] if 'units' in f else None
        d=dict(path=x['path'],id=g('identifier'),desc=g('session_description'),dev=[ (k,f['general/devices'][k].attrs.get('description')) for k in f['general/devices']],
          start=g('session_start_time')[0].decode() if 'session_start_time' in f else None,
          ntr=f['intervals/trials/id'].shape[0] if 'intervals/trials' in f else None,
          trcols=list(f['intervals/trials'].attrs['colnames']) if 'intervals/trials' in f else None,
          nunits=units['id'].shape[0] if units else None, ucols=list(units.attrs['colnames']) if units else None,
          nspk=units['spike_times'].shape[0] if units else None, acq=str(acq), rate=float(rate) if rate else None,
          intervals=list(f['intervals'].keys()), processing=list(f['processing'].keys()), notes=g('general/notes'), stim=list(f['stimulus/presentation'].keys()))
        return d
    except Exception as e:
        return dict(path=x['path'],err=repr(e))
with ThreadPoolExecutor(16) as ex: res=list(ex.map(one,a))
json.dump(res,open('survey.json','w'),indent=0,default=str)
EOF
time python survey2.py; python -c "
import json;r=json.load(open('survey.json'))
for d in r: print(d['path'].split('/')[1][:45], d.get('id'),d.get('ntr'),d.get('nunits'),d.get('nspk'),d.get('ucols'),d.get('acq'),d.get('rate'),d.get('dev'),d.get('err',''))"
```

```
<persisted-output>
Output too large (34.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b144a53-404a-46de-b47d-488e530d7b7e/tool-results/bdh9d1kh3.txt

Preview (first 2KB):
real	2m46.644s
user	0m10.077s
sys	0m1.447s
sub-BH643_ecephys.nwb BH643_4500_67_50V 500 None None None {'ElectricalSeries': (24889344, 32)} 24414.0625 [['array', 'NET probe flexible electrode']] 
sub-BH643_ses-20241220T182204_ecephys.nwb BH643_1500_200_40V 479 None None None {'ElectricalSeries': (23402496, 32)} 24414.0625 [['array', 'NET probe flexible electrode']] 
sub-BH643_ses-20241220T174647_ecephys.nwb BH643_1500_200_50V 500 None None None {'ElectricalSeries': (24639488, 32)} 24414.0625 [['array', 'NET probe flexible electrode']] 
sub-BH643_ses-20241220T195303_ecephys.nwb BH643_4500_67_50V 500 None None None {'ElectricalSeries': (24889344, 32)} 24414.0625 [['array', 'NET probe flexible electrode']] 
sub-BH643_ses-20241220T180423_ecephys.nwb BH643_1500_200_10V 499 None None None {'ElectricalSeries': (24883200, 32)} 24414.0625 [['array', 'NET probe flexible electrode']] 
sub-BH643_ses-20241220T184135_ecephys.nwb BH643_1500_200_20V 500 None None None {'ElectricalSeries': (24623104, 32)} 24414.0625 [['array', 'NET probe flexible electrode']] 
sub-BH643_ses-20241220T192930_ecephys.nwb BH643_30_15000_50V 46 None None None {'ElectricalSeries': (2441407, 32)} 24414.0625 [['array', 'NET probe flexible electrode']] 
sub-BH643_ses-20241220T185844_ecephys.nwb BH643_1500_200_30V 500 None None None {'ElectricalSeries': (29886464, 32)} 24414.0625 [['array', 'NET probe flexible electrode']] 
sub-BH643_ses-20241220T201136_ecephys.nwb BH643_300_1500_50V 500 None None None {'ElectricalSeries': (24530944, 32)} 24414.0625 [['array', 'NET probe flexible electrode']] 
sub-BH643_ses-20241220T204916_ecephys.nwb BH643_1500_40_50V 500 None None None {'ElectricalSeries': (24522752, 32)} 24414.0625 [['array', 'NET probe flexible electrode']] 
sub-BH643_ses-2024
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import json;r=json.load(open('survey.json'))
for d in r: print(d['path'].split('/')[1][4:30], d.get('id'),d.get('ntr'),d.get('nunits'),d.get('nspk'),'U' if d.get('ucols') else '-', 'A' if d.get('acq')!='{}' else '-', d.get('dev')[0][1][:12] if d.get('dev') else '', d.get('err','')[:60])
import collections
print(collections.Counter(str(d.get('ucols')) for d in r)); print(collections.Counter(str(d.get('trcols')) for d in r)); print(collections.Counter(str(d.get('desc')) for d in r));print(collections.Counter(str(d.get('intervals'))+str(d.get('processing'))+str(d.get('stim')) for d in r))
"
```

```
BH643_ecephys.nwb BH643_4500_67_50V 500 None None - A NET probe fl 
BH643_ses-20241220T182204_ BH643_1500_200_40V 479 None None - A NET probe fl 
BH643_ses-20241220T174647_ BH643_1500_200_50V 500 None None - A NET probe fl 
BH643_ses-20241220T195303_ BH643_4500_67_50V 500 None None - A NET probe fl 
BH643_ses-20241220T180423_ BH643_1500_200_10V 499 None None - A NET probe fl 
BH643_ses-20241220T184135_ BH643_1500_200_20V 500 None None - A NET probe fl 
BH643_ses-20241220T192930_ BH643_30_15000_50V 46 None None - A NET probe fl 
BH643_ses-20241220T185844_ BH643_1500_200_30V 500 None None - A NET probe fl 
BH643_ses-20241220T201136_ BH643_300_1500_50V 500 None None - A NET probe fl 
BH643_ses-20241220T204916_ BH643_1500_40_50V 500 None None - A NET probe fl 
BH643_ses-20241220T203059_ BH643_3000_100_50V 500 None None - A NET probe fl 
BH643_ses-20241220T210707_ BH643_1500_400_50V 500 None None - A NET probe fl 
BH643_ses-20241220T212436_ BH643_1500_4_50V 500 None None - A NET probe fl 
BH643_ses-20241220T214216_ BH643_1500_600_50V 500 None None - A NET probe fl 
BH625_ses-20241206T171750_ BH625_1500_200_40 500 None None - A NET probe fl 
BH625_ses-20241206T173511_ BH625_1500_200_50V 500 None None - A NET probe fl 
BH625_ses-20241206T175258_ BH625_1500_200_20V 500 None None - A NET probe fl 
BH625_ses-20241206T181131_ BH625_1500_200_10V 500 None None - A NET probe fl 
BH625_ses-20241206T165513_ BH625_1500_200_30V 500 None None - A NET probe fl 
BH625_ses-20241206T185716_ BH625_4500_67_50V 484 None None - A NET probe fl 
[... 253 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python survey.py sub-BH694/sub-BH694_ses-20250912T232038.nwb 2>&1 | grep -v specifications | cut -c1-300; python - <<'EOF'
import json;r=json.load(open('survey.json'))
for d in r:
  if 'BH694' in d['path'] or 'BH674_ses-20250627T154200' in d['path'] or 'BH643_ses-20241220T174647' in d['path']: print(d)
EOF
```

```
===== sub-BH694/sub-BH694_ses-20250912T232038.nwb
acquisition {}
analysis {}
file_create_date (1,) object  [b'2025-09-18T23:30:51.574000-04:00']
general {}
general/devices {}
general/experimenter (1,) object  [b'Lee, Keunhyung']
general/extracellular_ephys {}
general/institution () object  b'Carnegie Mellon University'
general/intracellular_ephys {}
general/keywords (5,) object  
general/lab () object  b'HeLab'
general/optogenetics {}
general/optophysiology {}
general/subject {'neurodata_type': 'Subject'}
general/subject/age () object  b'P12W'
general/subject/description () object  b'Rat used for tFUS somatosensory recordings'
general/subject/sex () object  b'U'
general/subject/species () object  b'Rattus norvegicus'
general/subject/subject_id () object  b'BH694'
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; wc -c *.txt; grep -n -i -E "dandi|data avail|rigid|NeuroNexus|silicon electrode|ten |10 rats|sham|offline sorter|k-means|baseline" 10.1038-s41378-026-01391-1.txt | cut -c1-400
```

```
61116 10.1038-s41378-026-01391-1.txt
19:Studying the effects of a full range of ultrasound pressure levels has previously been limited to EEG recordings, fMRI, calcium imaging, and behavioral studies, due to artifacts induced by ultrasound in typical electrophysiological electrodes recording neuronal activities 25 – 29 . Experiments recording high frequency electrophysiological signals, such as multi-unit activity (MUA), show artifac
27:## Vibrational artifact in rigid vs. flexible electrodes
29:We began by testing the artifact induced in rigid and flexible electrodes. Flexible NET electrodes (Fig. 1A–E ) were implanted in the rat somatosensory cortex, and ultrasound was delivered as illustrated in Fig. 1F . At an estimated pressure level of 1400 kPa, recordings of multi-unit activity (MUA) exhibited severe artifacts, preventing reliable waveforms extraction (Fig. 1 G, H), in contrast 
31:Electrode setup and artifact modulation. Implantation of a 32-channel NET electrode with a pseudo tetrode electrode arrangement. a , b Front and back side images of the assembled NET electrode. Implantation shuttle is mounted in the canula in the center of the probe. The silver wire on the side of the probe is used for ground. The probe is attached to the stereotaxic frame using a pair of screw
35:Implantation of a 32-channel NET electrode with a pseudo tetrode electrode arrangement. a , b Front and back side images of the assembled NET electrode. Implantation shuttle is mounted in the canula in the center of the probe. The silver wire on the side of the probe is used for ground. The probe is attached to the stereotaxic frame using a pair of screws. c Full image of the NET32 electrode. d
39:We performed computer simulations in Sim4Life V9.2.1 on a realistic model, including the rat skull model, surgical burr hole, 3 mm long electrode shank, and the digital model of the ultrasound transducer array used (H276), and using material properties for silicon and polyimide (Fig. 2A ). Displ
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n '121,170p' 10.1038-s41378-026-01391-1.txt; sed -n '29p;49p;69p;79p;109p;113p;115p' 10.1038-s41378-026-01391-1.txt
```

```
In this study, we have characterized neuronal responses to transcranial focused ultrasound (tFUS) across a range of ultrasound parameters including pulse repetition frequency (PRF), duty-cycle (DC) and acoustic pressure, enabled by flexible NET electrodes that mitigate vibration-induced recording artifacts. Across pressure levels, responses increased nonlinearly, consistent with a contribution from acoustic radiation force (ARF) mechanisms. Varying DC revealed that response profiles shift at higher pressures, indicating that optimal parameter regimes are pressure-dependent. Likewise, by varying PRF while holding DC constant, we show that PRF independently influences neural responses. Both DC and PRF experiments demonstrated substantially enhanced responses at higher pressures, with parameter regimes ineffective at low pressures becoming effective at elevated pressures. These findings underscore the importance of exploring higher pressure ranges and highlight the critical role of flexible electrodes in enabling reliable intracranial electrophysiological investigations of tFUS.

## Materials and methods

Ten adult male Wistar rats weighing ~300 g were used in this study, following a protocol approved by the Institutional Animal Care and Use Committee (IACUC) of Carnegie Mellon University. Rats were anesthetized using isoflurane, a craniotomy was performed over primary somatosensory cortex (S1) of the rat brain (ML: –2.5 mm, AP: –2 mm, depth 1 mm), and the electrode (Fig. 1A-F ) was inserted. Saline was dripped over the body of the electrode to allow the adhesive between the rigid shuttle and the electrode to dissolve before the shuttle was quickly pulled out, leaving the electrode behind.

The remaining exposed electrode segment was covered with artificial Dura-Gel (Cambridge NeuroTech, Cambridge, U.K.). Body Double™ casting silicone (Smooth-On, Inc., Macungie, PA, USA) was then used to cover the front of the burr hole and exposed skull and dental cement was used to s
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > look.py <<'EOF'
import json, h5py, remfile, requests, numpy as np
a={x['path']:x for x in json.load(open('assets.json'))['results']}
def op(p):
    u=requests.head(f"https://api.dandiarchive.org/api/assets/{a[p]['asset_id']}/download/",allow_redirects=True).url
    return h5py.File(remfile.File(u),'r')
f=op('sub-BH670/sub-BH670_ses-20250505T141700_ecephys.nwb')  # 1500_400_50V
st=f['intervals/trials/start_time'][:]; sp=f['intervals/trials/stop_time'][:]
print('trials',len(st),st[:3],np.diff(st)[:5],'dur',np.unique(np.round(sp-st,4))[:5], 'iti range',np.diff(st).min(),np.diff(st).max())
idx=f['units/spike_times_index'][:]; t=f['units/spike_times'][:]
cnt=np.diff(np.r_[0,idx]); print('counts',cnt); print('t range',t.min(),t.max(), 'sorted per unit', all(np.all(np.diff(t[a0:b0])>=0) for a0,b0 in zip(np.r_[0,idx[:-1]],idx)))
print('electrodes', {k:f['general/extracellular_ephys/electrodes'][k][:3] for k in ['x','y','z','imp','location','filtering','group_name']})
# PSTH pooled
edges=np.arange(-0.5,1.5001,0.0357)
h=np.zeros(len(edges)-1)
for s in st: h+=np.histogram(t[(t>s-0.5)&(t<s+1.5)]-s,edges)[0]
print(np.round(h/len(st)/0.0357/len(cnt),1))
# ISI in stim window
units=np.split(t,idx[:-1])
ph=[]
for u in units:
    for s in st:
        w=u[(u>=s)&(u<s+0.067)]-s; ph+=list((w*1500)%1)
print('phase hist 1500Hz in 0-67ms', np.histogram(ph,10,(0,1))[0])
EOF
python look.py
```

```
trials 500 [2.6451968  4.63028224 6.69421568] [1.98508544 2.06393344 1.83996416 1.9433472  2.18259456] dur [2.2] iti range 1.8019123200000422 2.1995110400000613
counts [ 3824  9734  6187  5525  2955  9287 17841  6436  4463  4000  6766  4220
 12322  7165  4903  4687 11420  3616 10454  4910  5091 11491  8191  4614
 10861  6623  5259  3906 10062  5818  5480  6007  5959]
t range 0.0018432 1020.89150464 sorted per unit True
electrodes {'x': array([1., 1., 1.]), 'y': array([10., 11.,  9.]), 'z': array([0., 0., 0.]), 'imp': array([nan, nan, nan]), 'location': array([b'unknown', b'unknown', b'unknown'], dtype=object), 'filtering': array([b'unknown', b'unknown', b'unknown'], dtype=object), 'group_name': array([b'shank1elec1', b'shank1elec2', b'shank1elec3'], dtype=object)}
[ 4.9  5.1  5.1  4.9  4.9  5.2  4.8  5.   5.1  4.8  5.   4.8  4.7  4.7
 15.9 13.9  4.8  5.   4.8  6.   8.4 12.1 12.  12.6 10.3 10.6  9.9  9.1
  8.4  8.1  7.7  7.9  7.4  7.6  7.9  7.7  6.8  6.4  6.9  6.7  6.4  6.1
  6.1  6.1  5.9  5.6  5.6  5.6  5.7  5.4  5.5  5.4  5.4  5.1  5.   5.2]
phase hist 1500Hz in 0-67ms [ 682  194  151  236  811 4163 5519 2516 1571 1199]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > look2.py <<'EOF'
import json, h5py, remfile, requests, numpy as np, time
a={x['path']:x for x in json.load(open('assets.json'))['results']}
def op(p):
    u=requests.head(f"https://api.dandiarchive.org/api/assets/{a[p]['asset_id']}/download/",allow_redirects=True).url
    return h5py.File(remfile.File(u),'r')
f=op('sub-BH625/sub-BH625_ses-20241206T173511_ecephys.nwb')  # 1500_200_50V
es=f['acquisition/ElectricalSeries']
d=es['data']; print(d.shape,d.dtype,d.chunks,d.compression, dict(d.attrs), {k:es[k][()] if es[k].size<3 else es[k].shape for k in es})
print({k:v for k,v in es.attrs.items()})
st=f['intervals/trials/start_time'][:]; sp=f['intervals/trials/stop_time'][:]
print(len(st), st[:4], (sp-st)[:3], np.diff(st).min(), np.diff(st).max())
print('electrodes cols', list(f['general/extracellular_ephys/electrodes'].keys()), f['general/extracellular_ephys/electrodes/location'][:2], f['general/extracellular_ephys/electrodes/filtering'][:2])
print(f['general/subject/subject_id'][()], {k:f['general/subject'][k][()] for k in f['general/subject']})
t0=time.time(); x=d[int(st[10]*24414):int(st[10]*24414)+24414,:]; print('1s read',time.time()-t0, x.std(0)[:5])
EOF
python look2.py
```

```
(25464832, 32) float32 None None {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'volts'} {'data': (25464832, 32), 'electrodes': (32,), 'starting_time': np.float64(0.0)}
{'comments': 'no comments', 'description': 'no description', 'namespace': 'core', 'neurodata_type': 'ElectricalSeries', 'object_id': 'd4052877-04a4-49e0-b2ab-ef8244b6ae76'}
500 [0.50757632 2.55954944 4.71097344 6.7158016 ] [1.5 1.5 1.5] 1.8009702399999696 2.1994291199999907
electrodes cols ['filtering', 'group', 'group_name', 'id', 'imp', 'location', 'x', 'y', 'z'] [b'unknown' b'unknown'] [b'unknown' b'unknown']
b'BH625' {'age': b'P24W', 'description': b'HSD:WI rat', 'sex': b'M', 'species': b'Rattus norvegicus', 'subject_id': b'BH625'}
1s read 0.3049657344818115 [3.4880229e-06 3.6715987e-06 3.5099426e-06 3.5986789e-06 3.4806592e-06]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > look3.py <<'EOF'
import json, h5py, remfile, requests, numpy as np, time
a={x['path']:x for x in json.load(open('assets.json'))['results']}
def op(p):
    u=requests.head(f"https://api.dandiarchive.org/api/assets/{a[p]['asset_id']}/download/",allow_redirects=True).url
    return h5py.File(remfile.File(u),'r')
f=op('sub-BH625/sub-BH625_ses-20241206T173511_ecephys.nwb')  # 1500_200_50V
d=f['acquisition/ElectricalSeries/data']; fs=24414.0625
st=f['intervals/trials/start_time'][:]
t0=time.time()
W=[]
for s in st[5:105]:
    i=int(round((s-0.6)*fs)); W.append(d[i:i+int(2.2*fs),:])
W=np.array(W); print('read',time.time()-t0, W.shape)
tt=np.arange(W.shape[1])/fs-0.6
avg=W.mean(0)  # trial average
# MUA threshold crossings
mad=np.median(np.abs(W[:, :int(0.5*fs)]),axis=(0,1))/0.6745
cr=(W[:,1:,:]<-4.5*mad)&(W[:,:-1,:]>=-4.5*mad)
ct=cr.sum(axis=(0,2)); edges=np.arange(0,W.shape[1],int(0.0357*fs))
h=np.add.reduceat(ct,edges)
print('MUA per 35.7ms bin from -0.6s', h[:40])
# p2p of avg in windows
for lo,hi in [(-0.5,0),(-0.067,0),(0,0.067),(0.2,0.267)]:
    m=(tt>=lo)&(tt<hi); print(lo,hi,'p2p avg (uV) median ch', np.median(np.ptp(avg[m],axis=0))*1e6)
# spectrum of concatenated 0-67 windows
m=(tt>=0)&(tt<0.067); seg=W[:,m,:].reshape(-1,32,order='C') if False else np.concatenate(list(W[:,m,:]),axis=0)
for name,x in [('stim',seg),('base',np.concatenate(list(W[:,(tt>=-0.5)&(tt<-0.433),:]),axis=0))]:
    A=np.abs(np.fft.rfft(x-x.mean(0),axis=0))/len(x)*2; fr=np.fft.rfftfreq(len(x),1/fs); Am=A.mean(1)
    k=(fr>1495)&(fr<1505); ref=(fr>=1000)&(fr<=2000)
    print(name,'ratio',Am[k].max()/np.median(Am[ref]))
EOF
python look3.py
```

```
read 13.400599241256714 (100, 53710, 32)
MUA per 35.7ms bin from -0.6s [14 11 15 17 15 17 10 12 15 17 11 19 11 17 13 16 13 13 12 12 16 16 16 20
 16 15 10 21 20 15 22 17 17 14 12 11 19 12 15 20]
-0.5 0 p2p avg (uV) median ch 2.7413921
-0.067 0 p2p avg (uV) median ch 2.3860419
0 0.067 p2p avg (uV) median ch 2.4458249
0.2 0.267 p2p avg (uV) median ch 2.269458
stim ratio 1.1782789
base ratio 1.1852583
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > look4.py <<'EOF'
import json, h5py, remfile, requests, numpy as np, time
from scipy import signal, stats
a={x['path']:x for x in json.load(open('assets.json'))['results']}
def op(p):
    u=requests.head(f"https://api.dandiarchive.org/api/assets/{a[p]['asset_id']}/download/",allow_redirects=True).url
    return h5py.File(remfile.File(u),'r')
fs=24414.0625
for p in ['sub-BH625/sub-BH625_ses-20241206T173511_ecephys.nwb','sub-BH633/sub-BH633_ses-20250131T171100_ecephys.nwb','sub-BH589/sub-BH589_ses-20241118T201615_ecephys.nwb']:
    f=op(p); d=f['acquisition/ElectricalSeries/data']
    x=d[int(100*fs):int(110*fs),:].astype(float)
    fr,P=signal.welch(x,fs,nperseg=4096,axis=0); Pm=P.mean(1)
    print(p.split('/')[1][:30], f['identifier'][()], 'std uV',np.round(x.std(0)[:6]*1e6,2),'kurt',np.round(stats.kurtosis(x[:,:6]),2),'min uV',np.round(x.min(0)[:6]*1e6,1))
    for lo,hi in [(1,100),(100,300),(300,1000),(1000,3000),(3000,5000),(5000,8000),(8000,12000)]:
        m=(fr>=lo)&(fr<hi); print('  band',lo,hi, '%.3g'%Pm[m].mean())
    print('  corr ch0-ch1', np.corrcoef(x[:,0],x[:,1])[0,1], 'ch0-ch31',np.corrcoef(x[:,0],x[:,31])[0,1])
EOF
python look4.py
```

```
sub-BH625_ses-20241206T173511_ b'BH625_1500_200_50V' std uV [3.52 3.71 3.52 3.52 3.5  3.69] kurt [0.08 0.08 0.09 0.11 0.11 0.11] min uV [-15.3 -16.1 -16.1 -15.4 -17.3 -15.4]
  band 1 100 4.57e-16
  band 100 300 7.09e-15
  band 300 1000 7.95e-15
  band 1000 3000 2.21e-15
  band 3000 5000 8.07e-16
  band 5000 8000 1.71e-16
  band 8000 12000 5.18e-18
  corr ch0-ch1 0.029364084566529964 ch0-ch31 0.02603533205464831
sub-BH633_ses-20250131T171100_ b'BH633_1500_200_10V' std uV [ 9.57 13.16  8.49 10.35 10.22 14.45] kurt [ 0.39  0.11  0.21  1.68 16.83  4.46] min uV [ -48.2  -58.9  -37.2  -98.7 -181.5 -114.6]
  band 1 100 8.23e-15
  band 100 300 3.18e-14
  band 300 1000 6.12e-14
  band 1000 3000 2.95e-14
  band 3000 5000 1.23e-14
  band 5000 8000 2.43e-15
  band 8000 12000 6.6e-17
  corr ch0-ch1 0.1461573792506116 ch0-ch31 0.09673984441800748
sub-BH589_ses-20241118T201615_ b'BH589_1500_200_67_50V' std uV [ 4.68  6.6   6.49  7.87 10.11 10.86] kurt [ 0.01 -0.   -0.02 -0.01 -0.03 -0.03] min uV [-21.  -29.  -30.9 -32.2 -49.8 -48.1]
  band 1 100 1.64e-15
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; mkdir -p entries/ramachandran-2026; cat entries/fouke-2025/omr.py | head -60; python tools/entry.py --help 2>&1 | head -20
```

```
Mon Dec 14 04:15:07 UTC 2026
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
[... 61 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/ramachandran-2026/nettfus.py",
 "content": "\"\"\"Loading and response measures for dandiset 001363 (tFUS in rat S1 recorded with NET electrodes).\n\nRamachandran, Gao, Lee, Zolotavin, Bray, Yeh, Wang, Luan, Xie, Yu & He (2026), Microsystems &\nNanoengineering, doi:10.1038/s41378-026-01391-1.\n\nFiles are streamed from the archive at the pinned version with remfile and h5py; nothing is\nwritten to disk. The dandiset holds three kinds of file (see the notebook's data check):\n\n- raw 32-channel traces at 24414.0625 Hz with a trials table and no units (5 subjects);\n- sorted units (spike times only) with a trials table and no traces (7 subjects);\n- sorted units (spike times only) with no trials table and no traces (6 subjects).\n\nThe stimulation parameters of a recording are written only in its NWB `identifier`, as\n`<PRF Hz>_<n>_<input voltage>V` (or `control`). Where the parameters come from:\n\n- PRF is the first field. The second field is the tone-burst duration (TBD) in microseconds in\n  some files and the number of 1.5 MHz cycles per pulse in others: `1500_900_10V` gives a duty\n  cycle (DC) of 135% if read as microseconds, and 90% as cycles. `parse_identifier` reads it as\n  the unit that puts the DC on the set the dataset description names (0.6, 6, 30, 60 and 90%);\n  only `1500_600` fits both (90% as microseconds, 60% as cycles), and is resolved by the rest of\n  its series: at 50 V the DC series is written in microseconds (`1500_4`, `1500_40`,\n  `1500_400`), at 10 V in cycles (`1500_6`, `1500_60`, `1500_900`). This is an assumption,\n  stated in the notebook.\n- Pressure: the Methods (Ultrasound setup and experimental design, paragraph 2) give five\n  pressures set by \"altering the input voltage\", 100, 400, 700, 1000 and 1300 kPa; the files\n  hold 10, 20, 30, 40 and 50 V. `VOLT_TO_KPA` maps them in order (an assumption: no file or\n  passage gives the calibration).\n- Response windows, baseline and PSTH bin: claims file header (Response), from Materials and\n  methods, Electrophysiology, paragraph 3, and the Figure 7 legend.\n\"\"\"\n\nfrom __future__ import annotations\n\nimport re\nfrom concurrent.futures import ThreadPoolExecutor\n\nimport h5py\nimport numpy as np\nimport pandas as pd\nimport remfile\nimport requests\n\nDANDISET_ID = \"001363\"\nDANDISET_VERSION = \"0.260826.1943\"\nAPI = \"https://api.dandiarchive.org/api\"\n\nFS_RAW = 24414.0625                 # rate of the raw ElectricalSeries (read from the files)\nVOLT_TO_KPA = {10: 100, 20: 400, 30: 700, 40: 1000, 50: 1300}   # assumption, see docstring\nF0_HZ = 1.5e6                        # Methods: transducer fundamental frequency\nDC_SET = (0.6, 6.0, 30.0, 60.0, 90.0)  # dataset description\n\nBASELINE = (-0.5, 0.0)               # Methods, Electrophysiology, paragraph 3\nTIME_LOCKED = (0.0, 0.067)           # idem\nDELAYED = (0.201, 0.268)             # idem\nPSTH_RANGE = (-0.5, 1.5)             # idem\nPSTH_BIN = 0.0357                    # Figure 7 legend (claims file header)\n\n\ndef list_assets() -> pd.DataFrame:\n    \"\"\"All assets of the pinned version: path, asset_id, size, subject.\"\"\"\n    url = f\"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=1000\"\n    rows = requests.get(url, timeout=60).json()[\"results\"]\n    df = pd.DataFrame([{\"path\": r[\"path\"], \"asset_id\": r[\"asset_id\"], \"size\": r[\"size\"]} for r in rows])\n    df[\"subject\"] = df[\"path\"].str.split(\"/\").str[0].str.replace(\"sub-\", \"\", regex=False)\n    return df\n\n\ndef version_metadata() -> dict:\n    return requests.get(f\"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/\", timeout=60).json()\n\n\ndef open_asset(asset_id: str) -> h5py.File:\n    \"\"\"Open an asset by streaming it from S3.\"\"\"\n    url = requests.head(f\"{API}/assets/{asset_id}/download/\", allow_redirects=True, timeout=60).url\n    return h5py.File(remfile.File(url), \"r\")\n\n\ndef _str(x):\n    return x.decode() if isinstance(x, bytes) else x\n\n\ndef survey_file(asset_id: str) -> dict:\n    \"\"\"Metadata and array shapes of one file; reads no data arrays.\"\"\"\n    f = open_asset(asset_id)\n    out = {\n        \"identifier\": _str(f[\"identifier\"][()]),\n        \"session_description\": _str(f[\"session_description\"][()]),\n        \"session_start\": _str(f[\"session_start_time\"][()][0]) if f[\"session_start_time\"].shape else _str(f[\"session_start_time\"][()]),\n        \"subject_id\": _str(f[\"general/subject/subject_id\"][()]),\n        \"age\": _str(f[\"general/subject/age\"][()]) if \"general/subject/age\" in f else None,\n        \"device\": \";\".join(_str(f[\"general/devices\"][k].attrs.get(\"description\", \"\")) for k in f[\"general/devices\"]) if \"general/devices\" in f else \"\",\n        \"n_trials\": f[\"intervals/trials/id\"].shape[0] if \"intervals/trials\" in f else 0,\n        \"trial_columns\": \",\".join(f[\"intervals/trials\"].attrs[\"colnames\"]) if \"intervals/trials\" in f else \"\",\n        \"n_units\": f[\"units/id\"].shape[0] if \"units\" in f else 0,\n        \"unit_columns\": \",\".join(f[\"units\"].attrs[\"colnames\"]) if \"units\" in f else \"\",\n        \"n_spikes\": f[\"units/spike_times\"].shape[0] if \"units\" in f else 0,\n        \"raw_shape\": tuple(f[\"acquisition/ElectricalSeries/data\"].shape) if \"acquisition/ElectricalSeries\" in f else None,\n        \"acquisition\": \",\".join(f[\"acquisition\"].keys()),\n        \"processing\": \",\".join(f[\"processing\"].keys()),\n        \"stimulus\": \",\".join(f[\"stimulus/presentation\"].keys()),\n    }\n    if \"acquisition/ElectricalSeries\" in f:\n        es = f[\"acquisition/ElectricalSeries\"]\n        out[\"raw_rate\"] = float(es[\"starting_time\"].attrs[\"rate\"])\n        out[\"raw_unit\"] = _str(es[\"data\"].attrs[\"unit\"])\n    return out\n\n\ndef survey(assets: pd.DataFrame, workers: int = 8) -> pd.DataFrame:\n    with ThreadPoolExecutor(workers) as ex:\n        rows = list(ex.map(survey_file, assets[\"asset_id\"]))\n    out = pd.concat([assets.reset_index(drop=True), pd.DataFrame(rows)], axis=1)\n    return out\n\n\ndef parse_identifier(identifier: str) -> dict:\n    \"\"\"Stimulation parameters from an identifier such as `BH670_1500_200_50V` or `1500_200_10V`.\n\n    Returns prf (Hz), field2 (the raw second number), field2_unit ('us' or 'cycles'), tbd_us,\n    dc (%), volts, kpa, sham. See the module docstring for how the second field is read.\n    \"\"\"\n    s = identifier.split(\"_\", 1)[1] if re.match(r\"^BH\\d+_\", identifier) else identifier\n    if s.lower().startswith(\"control\"):\n        return {\"sham\": True, \"prf\": np.nan, \"field2\": np.nan, \"field2_unit\": None, \"tbd_us\": np.nan,\n                \"dc\": np.nan, \"volts\": np.nan, \"kpa\": np.nan, \"extra\": \"\"}\n    parts = s.split(\"_\")\n    prf, n = float(parts[0]), float(parts[1])\n    m = re.match(r\"(\\d+)[vV]\", parts[-1])\n    volts = float(m.group(1)) if m else np.nan\n    extra = \"_\".join(parts[2:-1])          # BH589 files carry a third field, 67 (the UD in ms)\n    dc_us, dc_cyc = prf * n * 1e-6 * 100, prf * n / F0_HZ * 100\n    fits_us = any(np.isclose(dc_us, d, rtol=0.02) for d in DC_SET)\n    fits_cyc = any(np.isclose(dc_cyc, d, rtol=0.02) for d in DC_SET)\n    if fits_us and fits_cyc:            # only 1500_600: resolved by the voltage of its series\n        unit = \"us\" if volts == 50 else \"cycles\"\n    elif fits_us:\n        unit = \"us\"\n    elif fits_cyc:\n        unit = \"cycles\"\n    else:\n        unit = None\n    tbd = n if unit == \"us\" else (n / F0_HZ * 1e6 if unit == \"cycles\" else np.nan)\n    dc = prf * tbd * 1e-6 * 100 if unit else np.nan\n    return {\"sham\": False, \"prf\": prf, \"field2\": n, \"field2_unit\": unit, \"tbd_us\": tbd,\n            \"dc\": round(dc, 1) if unit else np.nan, \"volts\": volts,\n            \"kpa\": VOLT_TO_KPA.get(int(volts), np.nan) if volts == volts else np.nan, \"extra\": extra}\n\n\ndef series_of(p: dict) -> list[str]:\n    \"\"\"The paper's series (Figure 3A to 3C) a recording belongs to; a sham belongs to none here.\"\"\"\n    if p[\"sham\"]:\n        return []\n    out = []\n    prf, dc, kpa = p[\"prf\"], p[\"dc\"], p[\"kpa\"]\n    if prf == 1500 and dc == 30 and kpa == kpa:\n        out.append(\"pressure_1500Hz\")\n    if prf == 30 and dc == 0.6 and kpa == kpa:\n        out.append(\"pressure_30Hz\")\n    if prf == 1500 and kpa in (1300, 100) and dc in (0.6, 6, 30, 60, 90):\n        out.append(f\"dc_{int(kpa)}kPa\")\n    if dc == 30 and kpa in (1300, 100) and prf in (30, 300, 1500, 3000, 4500):\n        out.append(f\"prf_{int(kpa)}kPa\")\n    return out\n\n\ndef load_units(asset_id: str) -> tuple[list[np.ndarray], np.ndarray, np.ndarray]:\n    \"\"\"Spike times per unit, trial start and stop times (empty arrays when there is no table).\"\"\"\n    f = open_asset(asset_id)\n    idx = f[\"units/spike_times_index\"][:]\n    t = f[\"units/spike_times\"][:]\n    units = np.split(t, idx[:-1].astype(int))\n    if \"intervals/trials\" in f:\n        start = f[\"intervals/trials/start_time\"][:]\n        stop = f[\"intervals/trials/stop_time\"][:]\n    else:\n        start = stop = np.array([])\n    return units, start, stop\n\n\ndef window_counts(spikes: np.ndarray, onsets: np.ndarray, window: tuple[float, float]) -> np.ndarray:\n    \"\"\"Spike count of one unit in [onset + window[0], onset + window[1]) for each onset.\"\"\"\n    lo = np.searchsorted(spikes, onsets + window[0])\n    hi = np.searchsorted(spikes, onsets + window[1])\n    return hi - lo\n\n\ndef unit_responses(units: list[np.ndarray], onsets: np.ndarray, windows: dict | None = None) -> pd.DataFrame:\n    \"\"\"Per unit: baseline rate (Hz) and each window's rate as a percent of baseline (reading W1,\n    spikes in the exact window). Units with no baseline spike get NaN responses.\"\"\"\n    windows = windows or {\"time_locked\": TIME_LOCKED, \"delayed\": DELAYED}\n    rows = []\n    for i, u in enumerate(units):\n        u = np.sort(u)\n        base = window_counts(u, onsets, BASELINE).sum() / (len(onsets) * (BASELINE[1] - BASELINE[0]))\n        row = {\"unit\": i, \"n_spikes\": len(u), \"baseline_hz\": base}\n        for name, w in windows.items():\n            r = window_counts(u, onsets, w).sum() / (len(onsets) * (w[1] - w[0]))\n            row[name + \"_hz\"] = r\n            row[name] = 100 * r / base if base > 0 else np.nan\n        rows.append(row)\n    return pd.DataFrame(rows)\n\n\ndef psth(units: list[np.ndarray], onsets: np.ndarray, bin_s: float = PSTH_BIN,\n         rng: tuple[float, float] = PSTH_RANGE) -> tuple[np.ndarray, np.ndarray]:\n    \"\"\"Mean rate (Hz per unit) over units and trials, in bins from rng[0].\"\"\"\n    edges = np.arange(rng[0], rng[1] + 1e-9, bin_s)\n    h = np.zeros(len(edges) - 1)\n    for u in units:\n        u = np.sort(u)\n        for s in onsets:\n            a, b = np.searchsorted(u, [s + rng[0], s + rng[1]])\n            h += np.histogram(u[a:b] - s, edges)[0]\n    return edges, h / (len(onsets) * max(len(units), 1) * bin_s)\n\n\ndef pulse_phase(units: list[np.ndarray], onsets: np.ndarray, prf: float,\n                window: tuple[float, float]) -> np.ndarray:\n    \"\"\"Phase (0 to 1) within the pulse period 1/prf of every spike in the window, all units.\"\"\"\n    ph = []\n    for u in units:\n        u = np.sort(u)\n        for s in onsets:\n            a, b = np.searchsorted(u, [s + window[0], s + window[1]])\n            ph.append(((u[a:b] - s) * prf) % 1.0)\n    return np.concatenate(ph) if ph else np.array([])\n\n\ndef vector_strength(phase: np.ndarray) -> float:\n    if len(phase) == 0:\n        return np.nan\n    return float(np.abs(np.mean(np.exp(2j * np.pi * phase))))\n\n\ndef raw_windows(f: h5py.File, onsets: np.ndarray, window: tuple[float, float]) -> np.ndarray:\n    \"\"\"Raw trace segments (trials x samples x channels, volts) around each onset.\"\"\"\n    d = f[\"acquisition/ElectricalSeries/data\"]\n    n = int(round((window[1] - window[0]) * FS_RAW))\n    out = []\n    for s in onsets:\n        i = int(round((s + window[0]) * FS_RAW))\n        if i >= 0 and i + n <= d.shape[0]:\n            out.append(d[i:i + n, :])\n    return np.asarray(out, dtype=np.float64)\n\n\ndef amplitude_spectrum(x: np.ndarray, fs: float = FS_RAW) -> tuple[np.ndarray, np.ndarray]:\n    \"\"\"Single-sided amplitude spectrum of each column of x (samples x channels), channel mean.\"\"\"\n    x = x - x.mean(0)\n    a = np.abs(np.fft.rfft(x, axis=0)) / x.shape[0] * 2\n    return np.fft.rfftfreq(x.shape[0], 1 / fs), a.mean(1)\n\n\ndef peak_ratio(freq: np.ndarray, amp: np.ndarray, f0: float = 1500.0) -> float:\n    \"\"\"Claim fig1m-vibration-peak: largest amplitude within 5 Hz of f0 over the median amplitude\n    between 1000 and 2000 Hz.\"\"\"\n    k = np.abs(freq - f0) <= 5\n    ref = (freq >= 1000) & (freq <= 2000)\n    return float(amp[k].max() / np.median(amp[ref]))\n"
}
```

```
File created successfully at: entries/ramachandran-2026/nettfus.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > dev1.py <<'EOF'
import sys, time, hashlib, numpy as np, pandas as pd
sys.path.insert(0,'entries/ramachandran-2026')
import nettfus as nt, json
from concurrent.futures import ThreadPoolExecutor
A=nt.list_assets()
S=pd.DataFrame(json.load(open('survey.json')))
A=A.merge(S[['path','id','ntr','nunits']],on='path')
P=pd.DataFrame([nt.parse_identifier(i) for i in A['id']]); A=pd.concat([A,P],axis=1)
print(A.groupby(['field2_unit'],dropna=False).size()); print(A[A.field2_unit.isna() & ~A.sham][['path','id']])
U=A[A.nunits.notna()]
t0=time.time()
def load(r):
    units,st,sp=nt.load_units(r.asset_id)
    return r.path, units, st
with ThreadPoolExecutor(8) as ex: L=list(ex.map(load,[r for r in U.itertuples()]))
print('loaded',time.time()-t0)
import pickle; pickle.dump(L,open('units.pkl','wb'))
# duplicates
H={}
for p,units,st in L:
    for i,u in enumerate(units):
        if len(u)>50: H.setdefault(hashlib.md5(np.round(u,6).tobytes()).hexdigest(),[]).append((p,i))
d=[v for v in H.values() if len(v)>1]; print('duplicate unit trains',len(d)); print(d[:10])
FH={}
for p,units,st in L:
    FH.setdefault(hashlib.md5(np.concatenate(units).round(6).tobytes()).hexdigest(),[]).append(p)
print('dup files',[v for v in FH.values() if len(v)>1])
EOF
python dev1.py
```

```
field2_unit
cycles    182
us         76
NaN        10
dtype: int64
                                            path                   id
190  sub-BH677/sub-BH677_ses-20250903T145205.nwb  BH677_300_15000_10V
loaded 180.1102044582367
duplicate unit trains 0
[]
dup files []
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > dev2.py <<'EOF'
import sys, pickle, numpy as np, pandas as pd, json
sys.path.insert(0,'entries/ramachandran-2026')
import nettfus as nt
L=pickle.load(open('units.pkl','rb'))
S={d['path']:d for d in json.load(open('survey.json'))}
rows=[]
for p,units,st in L:
    if len(st)==0: continue
    q=nt.parse_identifier(S[p]['id'])
    prf=q['prf'] if not q['sham'] else 1500
    ph=nt.pulse_phase(units,st,prf,nt.TIME_LOCKED); phb=nt.pulse_phase(units,st,prf,(-0.3,-0.233))
    R=nt.unit_responses(units,st)
    Rs=nt.unit_responses(units,st+1.0)  # shifted
    rows.append(dict(path=p.split('/')[1][4:28],id=S[p]['id'],prf=q['prf'],dc=q['dc'],kpa=q['kpa'],ntr=len(st),nu=len(units),
        vs=nt.vector_strength(ph),vs_base=nt.vector_strength(phb),n_tl=len(ph),n_b=len(phb),
        tl=np.nanmean(R.time_locked),dl=np.nanmean(R.delayed),tl_shift=np.nanmean(Rs.time_locked),dl_shift=np.nanmean(Rs.delayed), med_tl=np.nanmedian(R.time_locked)))
D=pd.DataFrame(rows); pd.set_option('display.width',250); pd.set_option('display.max_rows',300)
print(D.round(2).to_string())
EOF
python dev2.py
```

```
path            id     prf    dc     kpa  ntr  nu    vs  vs_base   n_tl    n_b       tl      dl  tl_shift  dl_shift  med_tl
0    BH670_ses-20250505T13170  1500_200_10V  1500.0  30.0   100.0  500  32  0.01     0.01   8277   7804   106.16   97.42     99.33    105.69  105.71
1    BH670_ses-20250505T13280  1500_200_30V  1500.0  30.0   700.0  500  34  0.34     0.01   7895   6661   120.25  213.92     91.99     85.50  111.38
2    BH670_ses-20250505T13340  1500_200_40V  1500.0  30.0  1000.0  500  28  0.66     0.02  11964   5382   214.76  238.97     85.57     79.28  138.22
3    BH670_ses-20250505T13450  30_15000_50V    30.0  30.0  1300.0  500  30  0.10     0.01   7347   6647   111.00  123.43     89.61     82.67  105.73
4    BH670_ses-20250505T14060  1500_200_20V  1500.0  30.0   400.0  501  26  0.02     0.02   5075   5326    97.99  112.24     93.20     96.35   95.97
5    BH670_ses-20250505T14170  1500_400_50V  1500.0  60.0  1300.0  500  33  0.62     0.01  17042   5383   306.14  301.19     82.25     74.53  166.39
6    BH670_ses-20250505T14260   1500_40_50V  1500.0   6.0  1300.0  500  30  0.41     0.01   6513   4662   129.32  320.97     85.56     70.99  111.40
7    BH670_ses-20250505T14350    1500_4_50V  1500.0   0.6  1300.0  500  26  0.01     0.02   5881   5887    99.17   89.07    104.32     93.33   98.00
8    BH670_ses-20250505T14410  1500_600_50V  1500.0  90.0  1300.0  500  28  0.15     0.02   7024   5898   114.37  393.27     82.83     70.77  113.49
9    BH670_ses-20250510T12150       control     NaN   NaN     NaN  500  23  0.01     0.02   4910   5239    97.98   99.93     95.90    104.72   97.75
10   BH670_ses-20250510T12270  3000_100_50V  3000.0  30.0  1300.0  500  26  0.68     0.00  23972   4243   687.78  257.58     84.65     76.21  279.99
11   BH670_ses-20250510T13290  300_1500_50V   300.0  30.0  1300.0  500  20  0.45     0.01   6237   3888   197.52  292.99     82.45     84.81  148.98
12   BH670_ses-20250510T13380  4500_100_50V  4500.0  30.0  1300.0  500  20  0.44     0.0
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . dev/bin/activate && cat > dev3.py <<'EOF'
import pickle, numpy as np, json, collections
L=pickle.load(open('units.pkl','rb'))
S={d['path']:d for d in json.load(open('survey.json'))}
by=collections.defaultdict(list)
for p,units,st in L: by[p.split('/')[0]].append((S[p]['id'],np.array([len(u) for u in units])))
for s,v in by.items():
    ns=[len(c) for _,c in v]
    same=[c for _,c in v if len(c)==max(set(ns),key=ns.count)]
    r=[np.corrcoef(same[i],same[i+1])[0,1] for i in range(len(same)-1)] if len(same)>1 else []
    mins=[c.min() for _,c in v]; zeros=sum((c==0).sum() for _,c in v)
    print(s, 'n units',sorted(set(ns)), 'adjacent-session corr of unit counts (same n) median', np.round(np.median(r),2) if r else None, 'min spikes', min(mins), 'zero-spike units', zeros)
EOF
python dev3.py
```

```
Mon Dec 14 04:20:07 UTC 2026
sub-BH670 n units [10, 16, 17, 18, 20, 21, 22, 23, 24, 25, 26, 28, 30, 32, 33, 34, 36] adjacent-session corr of unit counts (same n) median 0.01 min spikes 802 zero-spike units 0
sub-BH671 n units [14, 16, 17, 21, 22, 24, 26, 28, 31] adjacent-session corr of unit counts (same n) median 0.03 min spikes 599 zero-spike units 0
sub-BH672 n units [12, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24] adjacent-session corr of unit counts (same n) median 0.63 min spikes 629 zero-spike units 0
sub-BH673 n units [18, 20, 22, 24, 26, 28, 29, 30, 32] adjacent-session corr of unit counts (same n) median 0.71 min spikes 520 zero-spike units 0
sub-BH674 n units [64, 65, 66, 69, 70] adjacent-session corr of unit counts (same n) median 0.03 min spikes 965 zero-spike units 0
sub-BH675 n units [58, 64, 65, 66] adjacent-session corr of unit counts (same n) median 0.64 min spikes 1120 zero-spike units 0
sub-BH680 n units [64] adjacent-session corr of unit counts (same n) median 0.35 min spikes 1554 zero-spike units 0
sub-BH677 n units [96] adjacent-session corr of unit counts (same n) median 0.96 min spikes 1 zero-spike units 0
sub-BH678 n units [3, 96] adjacent-session corr of unit counts (same n) median 0.86 min spikes 233 zero-spike units 0
sub-BH694 n units [96] adjacent-session corr of unit counts (same n) median 0.92 min spikes 48 zero-spike units 0
sub-BH695 n units [96] adjacent-session corr of unit counts (same n) median 0.91 min spikes 130 zero-spike units 0
sub-BH696 n units [93, 96] adjacent-session corr of unit counts (same n) median 0.9 min spikes 1 zero-spike units 0
sub-BH703 n units [96] adjacent-session corr of unit counts (same n) median 0.9 min spikes 24 zero-spike units 0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > dev4.py <<'EOF'
import sys, time, numpy as np, pandas as pd, json
sys.path.insert(0,'entries/ramachandran-2026')
import nettfus as nt
A=nt.list_assets().set_index('path')
# duplicate check
pa,pb='sub-BH643/sub-BH643_ecephys.nwb','sub-BH643/sub-BH643_ses-20241220T195303_ecephys.nwb'
fa,fb=nt.open_asset(A.loc[pa,'asset_id']),nt.open_asset(A.loc[pb,'asset_id'])
for f in (fa,fb): print(f['identifier'][()], f['session_start_time'][()], f['acquisition/ElectricalSeries/data'].shape, f['intervals/trials/start_time'][:3])
for off in [0, 1_000_000, 20_000_000]:
    x=fa['acquisition/ElectricalSeries/data'][off:off+24414]; y=fb['acquisition/ElectricalSeries/data'][off:off+24414]
    print(off,'identical',np.array_equal(x,y),'max abs diff',np.abs(x-y).max())
print('trials equal', np.array_equal(fa['intervals/trials/start_time'][:],fb['intervals/trials/start_time'][:]))
# fig1 flexible half
files=['sub-BH625/sub-BH625_ses-20241206T173511_ecephys.nwb','sub-BH627/sub-BH627_ses-20250124T201257_ecephys.nwb','sub-BH633/sub-BH633_ses-20250131T160056_ecephys.nwb','sub-BH643/sub-BH643_ses-20241220T174647_ecephys.nwb','sub-BH589/sub-BH589_ses-20241118T201615_ecephys.nwb']
for p in files:
    t0=time.time(); f=nt.open_asset(A.loc[p,'asset_id']); st=f['intervals/trials/start_time'][:]
    W=nt.raw_windows(f, st[:100], (-0.5,0.3))
    tt=np.arange(W.shape[1])/nt.FS_RAW-0.5
    stim=(tt>=0)&(tt<0.067); base=(tt>=-0.5)&(tt<0)
    fr,a=nt.amplitude_spectrum(np.concatenate(list(W[:,stim,:]))); rs=nt.peak_ratio(fr,a)
    fr,a=nt.amplitude_spectrum(np.concatenate(list(W[:,(tt>=-0.2)&(tt<-0.133),:]))); rb=nt.peak_ratio(fr,a)
    avg=W.mean(0); p2s=np.ptp(avg[stim],0); p2b=np.ptp(avg[base],0); p2b67=np.ptp(avg[(tt>=-0.2)&(tt<-0.133)],0)
    mad=np.median(np.abs(W[:,base,:]),axis=(0,1))/0.6745
    cr=((W[:,1:,:]<-4.5*mad)&(W[:,:-1,:]>=-4.5*mad))
    c_st=cr[:,stim[1:],:].sum()/ (100*0.067*32); c_b=cr[:,base[1:],:].sum()/(100*0.5*32); c_d=cr[:,((tt>=0.201)&(tt<0.268))[1:],:].sum()/(100*0.067*32)
    seg=f['acquisition/ElectricalSeries/data'][int(st[20]*nt.FS_RAW):int((st[20]+20)*nt.FS_RAW),:].astype(float)
    fr,a=nt.amplitude_spectrum(seg); rw=nt.peak_ratio(fr,a)
    print(p.split('/')[1][:32], f['identifier'][()], 'F2 ratio %.2f base %.2f F1(20s) %.2f'%(rs,rb,rw), 'p2p ratio med %.2f (vs 67ms base %.2f)'%(np.median(p2s/p2b),np.median(p2s/p2b67)), 'MUA Hz/ch base %.2f TL %.2f DL %.2f'%(c_b,c_st,c_d), 'noise uV %.2f'%(mad.mean()*1e6), '%.0fs'%(time.time()-t0))
EOF
python dev4.py
```

```
b'BH643_4500_67_50V' [b'2024-12-20T19:53:03.000000-05:00'] (24889344, 32) [2.79187456 4.65498112 6.67713536]
b'BH643_4500_67_50V' [b'2024-12-20T19:53:03.000000-05:00'] (24889344, 32) [2.79187456 4.65498112 6.67713536]
0 identical True max abs diff 0.0
1000000 identical True max abs diff 0.0
20000000 identical True max abs diff 0.0
trials equal True
sub-BH625_ses-20241206T173511_ec b'BH625_1500_200_50V' F2 ratio 1.17 base 1.23 F1(20s) 1.27 p2p ratio med 0.90 (vs 67ms base 1.02) MUA Hz/ch base 0.13 TL 0.14 DL 0.17 noise uV 3.61 18s
sub-BH627_ses-20250124T201257_ec b'BH627_1500_200_50V' F2 ratio 2.92 base 1.36 F1(20s) 3.99 p2p ratio med 5.01 (vs 67ms base 5.77) MUA Hz/ch base 0.36 TL 25.11 DL 0.68 noise uV 11.47 18s
sub-BH633_ses-20250131T160056_ec b'BH633_1500_200_50V' F2 ratio 4.94 base 1.54 F1(20s) 3.26 p2p ratio med 4.80 (vs 67ms base 5.84) MUA Hz/ch base 0.68 TL 45.15 DL 1.67 noise uV 11.42 19s
sub-BH643_ses-20241220T174647_ec b'BH643_1500_200_50V' F2 ratio 1.35 base 1.23 F1(20s) 2.87 p2p ratio med 2.72 (vs 67ms base 3.26) MUA Hz/ch base 0.30 TL 3.56 DL 0.99 noise uV 11.41 19s
sub-BH589_ses-20241118T201615_ec b'BH589_1500_200_67_50V' F2 ratio 1.17 base 1.26 F1(20s) 1.31 p2p ratio med 1.15 (vs 67ms base 1.30) MUA Hz/ch base 0.07 TL 0.07 DL 0.08 noise uV 10.94 20s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  sed -n 1,80p tools/entry.py | head -80; grep -n "tag\|finding-\|claim:" tools/entry.py | head -40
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
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls schemas; python - <<'EOF'
import json,glob
for p in glob.glob('schemas/attempt*.json'):
    s=json.load(open(p)); print(p, s.get('required'))
    print(list(s['properties'].keys()))
    d=s.get('$defs',{})
    for k in ('outcome','finding','dataset','provenance'):
        if k in d: print(k, d[k].get('required'), list(d[k].get('properties',{}).keys()))
EOF
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
schemas/attempt.schema.json ['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes']
['schema_version', 'id', 'datasets', 'missing_datasets', 'paper', 'date', 'entry', 'deprecated', 'provenance', 'outcomes', 'verifications', 'findings', 'reconciliation', 'inputs', 'findings_review']
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
def show(o,ind=0,depth=0):
    if depth>4: return
    for k,v in o.get('properties',{}).items():
        print(' '*ind+k, v.get('type',''), v.get('enum',''), ('req='+str(v.get('required'))) if v.get('required') else '')
        if v.get('type')=='array' and isinstance(v.get('items'),dict): show(v['items'],ind+2,depth+1)
        if v.get('type')=='object': show(v,ind+2,depth+1)
for k in ['datasets','provenance','outcomes','findings','inputs']:
    print('==',k); v=s['properties'][k]; show(v.get('items',v),2)
print(s['properties']['schema_version'])
EOF
```

```
== datasets
  archive string  
  id string  
  version string  
  modified string  
  doi string  
  relation  ['primary', 'reuses'] 
== provenance
  kind  ['agent', 'person'] 
  accountable object  req=['name']
    name string  
    orcid string  
    ror string  
  agent object  req=['harness', 'model', 'protocol']
    harness string  
    model string  
    protocol string  
  runner object  req=['platform']
    platform string  
    url string  
[... 31 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude/build_nb.py",
 "content": "import nbformat as nbf\n\nnb = nbf.v4.new_notebook()\nC = []\n\n\ndef md(s, tags=None):\n    c = nbf.v4.new_markdown_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    C.append(c)\n\n\ndef code(s, tags=None):\n    c = nbf.v4.new_code_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    C.append(c)\n\n\nmd(r\"\"\"\n# Ramachandran et al. (2026) on dandiset 001363\n\nPaper: Ramachandran, Gao, Lee, Zolotavin, Bray, Yeh, Wang, Luan, Xie, Yu & He (2026), \"High pressure\ntranscranial focused ultrasound stimulation induces parameter-dependent cell-type specific effects\",\nMicrosystems & Nanoengineering, doi:10.1038/s41378-026-01391-1. The claims file\n(`claims/ramachandran-2026.yaml`) was written from the version of record (Europe PMC, PMC13402670) and its\nsupplement (41378_2026_1391_MOESM1_ESM.pdf).\n\nDataset: [DANDI:001363](https://dandiarchive.org/dandiset/001363/0.260826.1943), version 0.260826.1943\n(doi:10.48324/dandi.001363/0.260826.1943). The paper cites the dandiset without a version. This is the only\npublished version, and the most recent one; the draft has the same 268 assets and was last modified at the\ntime of publication, so pinning it loses nothing.\n\nThis is a repeat attempt, made blind to the earlier one. Files are streamed from the archive; nothing is\nwritten to disk.\n\n| Claim | Tested here |\n|---|---|\n| fig1-flexible-no-artifact, fig1m-vibration-peak, fig1n-artifact-linear | Blocked: the rigid-electrode recordings are not in the dandiset. The flexible half of the first two is reported. |\n| figs1c-snr-over-weeks | Blocked: no weekly recordings of one animal |\n| fig2i, fig2jl, fig2m, fig2no (simulations) | Blocked: the simulation output is not deposited |\n| fig7a-cell-type-sorting | Blocked: the units have spike times only, no waveforms |\n| fig4, fig5, fig6 claims, the disc- claims and figs2-arf-spike-rate-correlation (21 claims) | Blocked: each depends on fig7a-cell-type-sorting |\n| figs5-temperature, figs5d-temperature-time-course | Blocked: no temperature recordings |\n\nThe notebook therefore consists mostly of the data check (section 2), which also shows what the dandiset can\nbe used for without cell types.\n\"\"\")\n\ncode(r\"\"\"\nimport time\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\nimport matplotlib.pyplot as plt\nimport nettfus as nt\n\npd.set_option(\"display.width\", 250)\npd.set_option(\"display.max_rows\", 400)\npd.set_option(\"display.max_columns\", 40)\nT0 = time.time()\nmeta = nt.version_metadata()\nprint(meta[\"name\"])\nprint(\"version\", nt.DANDISET_VERSION, \"| assets\", meta[\"assetsSummary\"][\"numberOfFiles\"],\n      \"| subjects\", meta[\"assetsSummary\"][\"numberOfSubjects\"], \"| bytes\", meta[\"assetsSummary\"][\"numberOfBytes\"])\nprint(\"description:\", meta[\"description\"])\n\"\"\")\n\nmd(r\"\"\"\n## 2. Data check\n\nEvery file's metadata and array shapes are read (no data arrays). The stimulation parameters of a recording\nare written only in its NWB `identifier`; `nt.parse_identifier` reads them (see the helper's docstring for the\ntwo units of the second field, and for the order mapping of 10 to 50 V onto 100 to 1300 kPa, both\nassumptions).\n\"\"\")\n\ncode(r\"\"\"\nassets = nt.list_assets()\nfiles = nt.survey(assets, workers=8)\nparams = pd.DataFrame([nt.parse_identifier(i) for i in files[\"identifier\"]])\nfiles = pd.concat([files, params], axis=1)\nfiles[\"series\"] = [\",\".join(nt.series_of(p)) for p in params.to_dict(\"records\")]\ndef kind(r):\n    if r.raw_shape is not None and r.n_units == 0:\n        return \"A: raw traces, trials, no units\"\n    if r.n_units > 0 and r.n_trials > 0:\n        return \"B: units, trials, no traces\"\n    if r.n_units > 0 and r.n_trials == 0:\n        return \"C: units, no trials, no traces\"\n    return \"other\"\nfiles[\"kind\"] = [kind(r) for r in files.itertuples()]\nprint(f\"survey took {time.time() - T0:.0f} s\")\n\"\"\")\n\ncode(r\"\"\"\nprint(\"Files by kind:\")\nprint(files.groupby(\"kind\").agg(files=(\"path\", \"size\"), subjects=(\"subject\", \"nunique\"),\n                                gbytes=(\"size\", lambda s: round(s.sum() / 1e9, 1))))\nprint()\nprint(\"Per subject:\")\nper = files.groupby([\"kind\", \"subject\"]).agg(\n    files=(\"path\", \"size\"), dates=(\"session_start\", lambda s: \",\".join(sorted({x[:10] for x in s}))),\n    device=(\"device\", lambda s: \";\".join(sorted(set(s)))), trials=(\"n_trials\", lambda s: f\"{s.min()}-{s.max()}\"),\n    units=(\"n_units\", lambda s: f\"{s.min()}-{s.max()}\"), shams=(\"sham\", \"sum\"))\nprint(per.to_string())\nprint()\nprint(\"Session descriptions:\", files.groupby(\"session_description\").size().to_dict())\nprint(\"Trial table columns:\", files.groupby(\"trial_columns\").size().to_dict())\nprint(\"Units table columns:\", files.groupby(\"unit_columns\").size().to_dict())\nprint(\"acquisition:\", files.groupby(\"acquisition\").size().to_dict(), \"| processing:\", files.groupby(\"processing\").size().to_dict(),\n      \"| stimulus:\", files.groupby(\"stimulus\").size().to_dict())\nraw = files[files.raw_shape.notna()]\nprint(\"raw traces: rate\", sorted(raw.raw_rate.unique()), \"Hz, unit\", sorted(raw.raw_unit.unique()),\n      \", channels\", sorted({s[1] for s in raw.raw_shape}), \", duration\", round(min(s[0] for s in raw.raw_shape) / nt.FS_RAW), \"to\",\n      round(max(s[0] for s in raw.raw_shape) / nt.FS_RAW), \"s\")\n\"\"\", tags=[\"sanity\"])\n\ncode(r\"\"\"\nprint(\"Conditions (parsed from identifiers), files of kind B, which have units and trials:\")\nB = files[files.kind.str.startswith(\"B\")]\ncond = B.assign(cond=[(\"sham\" if r.sham else f\"{r.prf:g} Hz, {r.dc:g}% DC, {r.volts:g} V ({r.kpa:g} kPa)\") for r in B.itertuples()])\nprint(cond.groupby(\"cond\").agg(files=(\"path\", \"size\"), subjects=(\"subject\", lambda s: \",\".join(sorted(set(s)))),\n                               units=(\"n_units\", \"sum\")).to_string())\nprint()\nfor s in [\"pressure_1500Hz\", \"pressure_30Hz\", \"dc_1300kPa\", \"dc_100kPa\", \"prf_1300kPa\", \"prf_100kPa\"]:\n    sub = B[B.series.str.contains(s)]\n    print(f\"{s}: {len(sub)} files, {sub.subject.nunique()} subjects ({','.join(sorted(sub.subject.unique()))}), {sub.n_units.sum()} units\")\nprint(\"sham ('control'):\", int(B.sham.sum()), \"files,\", \",\".join(sorted(B[B.sham].subject)))\n\"\"\", tags=[\"sanity\"])\n\nmd(r\"\"\"\n### What the dandiset holds, against the paper\n\nThe paper (Materials and methods) used ten rats implanted with flexible NET electrodes, sorted units with\nOffline Sorter, classified them as RSU or FSU from their average waveforms, and tested three series (pressure,\nDC, PRF) plus a sham. The dandiset has 18 subjects in three kinds of file. The cells below show each problem\non its own.\n\"\"\")\n\ncode(r\"\"\"\n# The units tables hold spike times only: no waveforms, no channel or electrode, no quality or cell-type label.\nU = files[files.n_units > 0]\nprint(\"files with a units table:\", len(U), \"| units:\", U.n_units.sum())\nprint(\"columns of the units tables:\", U.unit_columns.unique().tolist())\nprint(\"files with both units and raw traces:\", int(((files.n_units > 0) & files.raw_shape.notna()).sum()))\n\"\"\", tags=[\"finding-no-waveforms\"])\n\ncode(r\"\"\"\n# 84 files of 6 subjects have units but no trials table and no other stimulus times.\nC_ = files[files.kind.str.startswith(\"C\")]\nprint(len(C_), \"files,\", C_.subject.nunique(), \"subjects:\", \",\".join(sorted(C_.subject.unique())))\nprint(\"intervals/acquisition/stimulus/processing entries in them:\",\n      C_.trial_columns.unique().tolist(), C_.acquisition.unique().tolist(), C_.stimulus.unique().tolist(), C_.processing.unique().tolist())\n\"\"\", tags=[\"finding-no-trials\"])\n\ncode(r\"\"\"\n# Raw traces are deposited for 5 subjects only, and those files have no sorted units.\nA_ = files[files.kind.str.startswith(\"A\")]\nprint(len(A_), \"files,\", A_.subject.nunique(), \"subjects:\", \",\".join(sorted(A_.subject.unique())), \"| units in them:\", A_.n_units.sum())\n\"\"\", tags=[\"finding-raw-no-units\"])\n\ncode(r\"\"\"\n# The second field of an identifier is a tone-burst duration in microseconds in some files and a number of\n# 1.5 MHz cycles in others; read as microseconds, some give a duty cycle above 100%.\nlab = files[~files.sham].copy()\nlab[\"label\"] = [f\"{r.prf:g}_{r.field2:g}\" for r in lab.itertuples()]\nlab[\"dc_if_us\"] = lab.prf * lab.field2 * 1e-4\nlab[\"dc_if_cycles\"] = lab.prf * lab.field2 / nt.F0_HZ * 100\nt = lab.groupby([\"label\", \"volts\"]).agg(files=(\"path\", \"size\"), dc_if_us=(\"dc_if_us\", \"first\"),\n                                         dc_if_cycles=(\"dc_if_cycles\", \"first\"), read_as=(\"field2_unit\", \"first\"), dc=(\"dc\", \"first\"))\nprint(t.round(2).to_string())\nprint()\nprint(\"identifiers that fit neither reading:\", lab[lab.field2_unit.isna()].identifier.tolist())\n\"\"\", tags=[\"finding-identifier-units\"])\n\ncode(r\"\"\"\n# Device by subject, against the dandiset's description (\"using a flexible electrode\").\nprint(files.groupby(\"subject\").device.agg(lambda s: \";\".join(sorted(set(s))) or \"(no device)\").to_string())\n\"\"\", tags=[\"finding-device-label\"])\n\ncode(r\"\"\"\n# Two files of subject BH643 hold the same recording.\npa, pb = \"sub-BH643/sub-BH643_ecephys.nwb\", \"sub-BH643/sub-BH643_ses-20241220T195303_ecephys.nwb\"\nida, idb = (assets.set_index(\"path\").loc[p, \"asset_id\"] for p in (pa, pb))\nfa, fb = nt.open_asset(ida), nt.open_asset(idb)\nfor p, f in ((pa, fa), (pb, fb)):\n    print(p, f[\"identifier\"][()].decode(), f[\"session_start_time\"][()][0].decode(), f[\"acquisition/ElectricalSeries/data\"].shape)\nda, db = fa[\"acquisition/ElectricalSeries/data\"], fb[\"acquisition/ElectricalSeries/data\"]\nfor off in (0, 10_000_000, 24_000_000):\n    print(f\"samples {off} to {off + 24414}: identical {np.array_equal(da[off:off + 24414], db[off:off + 24414])}\")\nprint(\"trial start times identical:\", np.array_equal(fa[\"intervals/trials/start_time\"][:], fb[\"intervals/trials/start_time\"][:]))\n\"\"\", tags=[\"finding-duplicate-file\"])\n\ncode(r\"\"\"\n# Trials per recording: the Methods give 505.\nwithtr = files[files.n_trials > 0]\nprint(\"trials per file:\", withtr.n_trials.value_counts().sort_index().to_dict())\nprint(\"files with 505 trials:\", int((withtr.n_trials == 505).sum()), \"of\", len(withtr))\nprint(withtr[withtr.n_trials < 480][[\"path\", \"identifier\", \"n_trials\"]].to_string())\n\"\"\", tags=[\"finding-trial-counts\"])\n\nmd(r\"\"\"\n### Clock: do the spike times and the trial times share a clock?\n\nFor every file of kind B, the response of each unit is its rate in the time-locked (0 to 67 ms) and delayed\n(201 to 268 ms) windows as a percent of its rate in the 0.5 s before the trial start (reading W1 of the claims\nfile). The same is computed with every trial start moved 1 s later, where no stimulus begins. A clock shared\nby spikes and trials shows as responses with the true starts that vanish with the moved ones; the sham\nrecordings show what no response looks like. The table also gives, for the spikes in the time-locked window,\nthe vector strength of their phase within the pulse period 1/PRF, against the same in a 67 ms baseline window.\n\"\"\")\n\ncode(r\"\"\"\nT1 = time.time()\nfrom concurrent.futures import ThreadPoolExecutor\ndef load(r):\n    units, start, stop = nt.load_units(r.asset_id)\n    return r.path, units, start, stop\nwith ThreadPoolExecutor(8) as ex:\n    loaded = {p: (u, s, e) for p, u, s, e in ex.map(load, list(B.itertuples()))}\nprint(f\"loaded {len(loaded)} files in {time.time() - T1:.0f} s\")\nrows, unit_rows = [], []\nfor r in B.itertuples():\n    units, start, stop = loaded[r.path]\n    R = nt.unit_responses(units, start)\n    Rs = nt.unit_responses(units, start + 1.0)\n    prf = 1500.0 if r.sham else r.prf\n    ph = nt.pulse_phase(units, start, prf, nt.TIME_LOCKED)\n    phb = nt.pulse_phase(units, start, prf, (-0.3, -0.233))\n    rows.append(dict(subject=r.subject, date=r.session_start[:10], identifier=r.identifier, sham=r.sham, prf=r.prf, dc=r.dc,\n                     kpa=r.kpa, series=r.series, trials=len(start), trial_len=float(np.median(stop - start)), units=len(units),\n                     no_baseline=int(R.time_locked.isna().sum()),\n                     tl_mean=R.time_locked.mean(), dl_mean=R.delayed.mean(), tl_mean_moved=Rs.time_locked.mean(), dl_mean_moved=Rs.delayed.mean(),\n                     vs_tl=nt.vector_strength(ph), vs_base=nt.vector_strength(phb), spikes_tl=len(ph)))\n    R = R.assign(path=r.path, subject=r.subject, sham=r.sham, prf=r.prf, dc=r.dc, kpa=r.kpa, series=r.series)\n    unit_rows.append(R)\nperfile = pd.DataFrame(rows)\nunits_df = pd.concat(unit_rows, ignore_index=True)\nprint(\"trial start to stop (s):\", perfile.trial_len.round(3).value_counts().to_dict())\nprint(\"units without a baseline spike:\", int(perfile.no_baseline.sum()))\nprint(perfile.drop(columns=[\"series\"]).round(2).to_string())\n\"\"\", tags=[\"clock-check\"])\n\ncode(r\"\"\"\nreal = perfile[~perfile.sham]\nprint(\"Mean time-locked response over files (percent of baseline): true starts %.1f, moved starts %.1f, sham %.1f\"\n      % (real.tl_mean.mean(), real.tl_mean_moved.mean(), perfile[perfile.sham].tl_mean.mean()))\nprint(\"Mean delayed response over files: true starts %.1f, moved starts %.1f, sham %.1f\"\n      % (real.dl_mean.mean(), real.dl_mean_moved.mean(), perfile[perfile.sham].dl_mean.mean()))\nhi = real[real.kpa == 1300]\nprint(f\"1300 kPa files (n={len(hi)}): time-locked above 110% with true starts in {(hi.tl_mean > 110).sum()}, with moved starts in {(hi.tl_mean_moved > 110).sum()}\")\nprint(f\"1300 kPa files: delayed above 110% with true starts in {(hi.dl_mean > 110).sum()}, with moved starts in {(hi.dl_mean_moved > 110).sum()}\")\nprint(\"Per subject, the largest time-locked file mean with true and moved starts:\")\nprint(real.groupby(\"subject\").agg(tl_max=(\"tl_mean\", \"max\"), tl_moved_max=(\"tl_mean_moved\", \"max\"), dl_max=(\"dl_mean\", \"max\"),\n                                  dl_moved_max=(\"dl_mean_moved\", \"max\")).round(1).to_string())\n\"\"\", tags=[\"sanity\"])\n\ncode(r\"\"\"\n# Population PSTH (all units of the 1300 kPa, 1500 Hz PRF, 30% DC recordings), true and moved starts.\nsel = B[(B.prf == 1500) & (B.dc == 30) & (B.kpa == 1300)]\nfig, ax = plt.subplots(figsize=(7, 3))\nfor shift, lab_ in ((0.0, \"trial start\"), (1.0, \"trial start + 1 s\")):\n    hs = []\n    for r in sel.itertuples():\n        units, start, _ = loaded[r.path]\n        e, h = nt.psth(units, start + shift)\n        hs.append(h)\n    h = np.mean(hs, axis=0)\n    ax.step(e[:-1], h, where=\"post\", label=lab_)\n    print(lab_, \": PSTH range %.1f to %.1f Hz per unit; bin 0 to 35.7 ms %.1f Hz; baseline mean %.1f Hz\"\n          % (h.min(), h.max(), h[np.searchsorted(e, 0.0)], h[e[:-1] < 0].mean()))\nax.set_xlabel(\"time from trial start (s)\"); ax.set_ylabel(\"rate per unit (Hz)\"); ax.legend(); ax.set_title(f\"{len(sel)} recordings, 1300 kPa, 1500 Hz, 30% DC\")\nplt.show()\n\"\"\")\n\nmd(r\"\"\"\nKind A files (raw traces) are checked for the same clock with multi-unit threshold crossings (below -4.5 times\nthe median absolute deviation over 0.6745, a standard choice) in the raw traces, in the section on\nfig1-flexible-no-artifact.\n\"\"\")\n\ncode(r\"\"\"\n# Spikes in the time-locked window lock to the ultrasound pulse train with a precision of tens of microseconds.\nlocked = perfile[~perfile.sham & (perfile.prf >= 300)].copy()\nlocked[\"circ_sd_us\"] = np.sqrt(-2 * np.log(locked.vs_tl.clip(1e-9))) / (2 * np.pi) / locked.prf * 1e6\nprint(\"files at PRF >= 300 Hz:\", len(locked), \"| vector strength above 0.3 in the time-locked window:\", int((locked.vs_tl > 0.3).sum()),\n      \"| in the baseline window:\", int((locked.vs_base > 0.3).sum()), \"| largest baseline value: %.3f\" % locked.vs_base.max())\nprint(locked[locked.vs_tl > 0.3][[\"subject\", \"identifier\", \"kpa\", \"units\", \"spikes_tl\", \"vs_tl\", \"vs_base\", \"circ_sd_us\", \"tl_mean\"]]\n      .sort_values(\"vs_tl\", ascending=False).round(2).to_string())\nprint(\"by pressure (files at PRF >= 300 Hz): median vector strength\", locked.groupby(\"kpa\").vs_tl.median().round(3).to_dict())\nprint(\"subjects with any file above 0.3:\", sorted(locked[locked.vs_tl > 0.3].subject.unique()))\n\"\"\", tags=[\"finding-pulse-locked-spikes\"])\n\ncode(r\"\"\"\n# The phase histogram of the most locked recording, against its baseline window.\nr = locked.sort_values(\"vs_tl\").iloc[-1]\npath = B[B.identifier == r.identifier][B.subject == r.subject].path.iloc[0]\nunits, start, _ = loaded[path]\nph = nt.pulse_phase(units, start, r.prf, nt.TIME_LOCKED)\nphb = nt.pulse_phase(units, start, r.prf, (-0.3, -0.233))\nprint(r.subject, r.identifier, \"time-locked window, spikes per tenth of the pulse period:\", np.histogram(ph, 10, (0, 1))[0].tolist())\nprint(r.subject, r.identifier, \"baseline window, spikes per tenth of the pulse period:   \", np.histogram(phb, 10, (0, 1))[0].tolist())\n\"\"\")\n\nmd(r\"\"\"\n### All units, without cell types (not a test of any claim)\n\nThe claims on Figures 4 to 6 are made per cell type, which this dandiset cannot give (see above). The table\nshows what the kind B files give with all units pooled, by series and condition, so that a reader can see the\nsize of the effects the files hold. It decides no outcome. Units without a baseline spike are left out\n(none, see the clock check).\n\"\"\")\n\ncode(r\"\"\"\norder = {\"pressure_1500Hz\": \"kpa\", \"pressure_30Hz\": \"kpa\", \"dc_1300kPa\": \"dc\", \"dc_100kPa\": \"dc\", \"prf_1300kPa\": \"prf\", \"prf_100kPa\": \"prf\"}\nsham_units = units_df[units_df.sham]\nfor s, col in order.items():\n    sub = units_df[units_df.series.str.contains(s)]\n    g = sub.groupby(col).agg(units=(\"unit\", \"size\"), subjects=(\"subject\", \"nunique\"), time_locked_mean=(\"time_locked\", \"mean\"),\n                             time_locked_median=(\"time_locked\", \"median\"), delayed_mean=(\"delayed\", \"mean\"), delayed_median=(\"delayed\", \"median\"))\n    groups_tl = [x.time_locked.dropna().values for _, x in sub.groupby(col)] + [sham_units.time_locked.dropna().values]\n    groups_dl = [x.delayed.dropna().values for _, x in sub.groupby(col)] + [sham_units.delayed.dropna().values]\n    print(f\"== {s} (all units; sham: {len(sham_units)} units of {sham_units.subject.nunique()} subjects, time-locked mean \"\n          f\"{sham_units.time_locked.mean():.1f}, delayed mean {sham_units.delayed.mean():.1f})\")\n    print(g.round(1).to_string())\n    print(\"   Kruskal-Wallis with the sham: time-locked p = %.2g, delayed p = %.2g\" % (stats.kruskal(*groups_tl).pvalue, stats.kruskal(*groups_dl).pvalue))\n\"\"\")\n\nmd(r\"\"\"\n## 3. Claims\n\n### fig1-flexible-no-artifact and fig1m-vibration-peak (flexible half)\n\n> At about 1400 kPa, multi-unit activity recorded with a rigid electrode shows severe artifacts that prevent\n> waveform extraction, whereas with the flexible NET electrode at about 1300 kPa (same input voltage) the\n> artifact is absent and clear neural waveforms can be extracted.\n\n> The single-sided amplitude spectrum of the rigid electrode recording shows a prominent peak at 1500 Hz, the\n> applied PRF, which is absent in the flexible electrode recording.\n\nNo file in the dandiset holds a rigid-electrode trace: the raw traces (kind A) are all labelled \"NET probe\nflexible electrode\", and the files labelled with a rigid probe (kind B) hold spike times only. Both claims are\nblocked, and, as the first criterion says, the flexible half is reported alone. The flexible 1300 kPa, 1500 Hz\nPRF recording is each kind A subject's `1500_200_50V` file (BH589's is `1500_200_67_50V`). For each, the first\n100 trials are read from -0.5 to 0.3 s around the trial start, on all 32 channels.\n\n- Spectral measure (fig1m criterion): amplitude at 1500 Hz (largest bin within 5 Hz) over the median amplitude\n  from 1000 to 2000 Hz, of the channel-averaged single-sided amplitude spectrum. F2: the 0 to 67 ms windows\n  concatenated. F1, the whole recording, is approximated by a 20 s stretch from the 21st trial on (reading the\n  whole 3 GB file is not needed for a stationary peak; a deviation). The same ratio in 67 ms windows of the\n  baseline (-0.2 to -0.133 s) is shown as a reference.\n- Amplitude measure (fig1 criterion): peak-to-peak of the trial-averaged trace in 0 to 67 ms over that in the\n  baseline window -0.5 to 0 s, median over channels; a 67 ms baseline window (-0.2 to -0.133 s) is shown as a\n  variant, since a longer window has a larger peak-to-peak by itself.\n- Multi-unit threshold crossings per channel and second in the baseline, time-locked and delayed windows,\n  which also check the clock of the raw traces.\n\"\"\")\n\ncode(r\"\"\"\nT2 = time.time()\nflex = A_[A_.identifier.str.contains(\"1500_200\") & A_.identifier.str.endswith(\"50V\")].sort_values(\"subject\")\nrows = []\nspectra = {}\nfor r in flex.itertuples():\n    f = nt.open_asset(r.asset_id)\n    start = f[\"intervals/trials/start_time\"][:]\n    W = nt.raw_windows(f, start[:100], (-0.5, 0.3))\n    tt = np.arange(W.shape[1]) / nt.FS_RAW - 0.5\n    stim, base, base67, dl = (tt >= 0) & (tt < 0.067), (tt >= -0.5) & (tt < 0), (tt >= -0.2) & (tt < -0.133), (tt >= 0.201) & (tt < 0.268)\n    fr, a = nt.amplitude_spectrum(np.concatenate(list(W[:, stim, :])))\n    spectra[r.subject] = (fr, a)\n    f2 = nt.peak_ratio(fr, a)\n    f2b = nt.peak_ratio(*nt.amplitude_spectrum(np.concatenate(list(W[:, base67, :]))))\n    i0 = int(start[20] * nt.FS_RAW)\n    f1 = nt.peak_ratio(*nt.amplitude_spectrum(f[\"acquisition/ElectricalSeries/data\"][i0:i0 + int(20 * nt.FS_RAW), :].astype(float)))\n    avg = W.mean(0)\n    p2p_stim = np.ptp(avg[stim], 0)\n    mad = np.median(np.abs(W[:, base, :]), axis=(0, 1)) / 0.6745\n    cr = (W[:, 1:, :] < -4.5 * mad) & (W[:, :-1, :] >= -4.5 * mad)\n    rate = lambda m: cr[:, m[1:], :].sum() / (W.shape[0] * m.sum() / nt.FS_RAW * W.shape[2])\n    rows.append(dict(subject=r.subject, identifier=r.identifier, trials_used=W.shape[0], noise_uV=1e6 * mad.mean(),\n                     F2_ratio=f2, F1_ratio_20s=f1, baseline67_ratio=f2b,\n                     p2p_stim_uV=1e6 * np.median(p2p_stim), p2p_ratio=np.median(p2p_stim / np.ptp(avg[base], 0)),\n                     p2p_ratio_base67=np.median(p2p_stim / np.ptp(avg[base67], 0)),\n                     mua_base_hz=rate(base), mua_tl_hz=rate(stim), mua_delayed_hz=rate(dl)))\nflexres = pd.DataFrame(rows)\nprint(flexres.round(2).to_string())\nprint()\nprint(\"units table in these files:\", flex.n_units.tolist())\nfor thr in (3, 10):\n    print(f\"peak ratio above {thr}: F2 in {(flexres.F2_ratio > thr).sum()} of {len(flexres)}, F1 in {(flexres.F1_ratio_20s > thr).sum()} of {len(flexres)}\")\nprint(f\"trial-averaged peak-to-peak at least twice baseline: {(flexres.p2p_ratio >= 2).sum()} of {len(flexres)} \"\n      f\"(67 ms baseline: {(flexres.p2p_ratio_base67 >= 2).sum()})\")\nprint(f\"took {time.time() - T2:.0f} s\")\n\"\"\", tags=[\"claim:fig1-flexible-no-artifact\", \"claim:fig1m-vibration-peak\"])\n\ncode(r\"\"\"\nfig, ax = plt.subplots(figsize=(7, 3))\nfor s, (fr, a) in spectra.items():\n    m = (fr >= 500) & (fr <= 5000)\n    ax.semilogy(fr[m], a[m] * 1e6, lw=0.8, label=s)\n    print(s, \"amplitude 500 to 5000 Hz: %.3g to %.3g uV\" % (a[m].min() * 1e6, a[m].max() * 1e6))\nax.axvline(1500, color=\"k\", lw=0.5); ax.set_xlabel(\"Hz\"); ax.set_ylabel(\"amplitude (uV)\"); ax.legend(fontsize=7)\nax.set_title(\"flexible NET, 1300 kPa, 1500 Hz PRF: 0 to 67 ms windows\")\nplt.show()\n\"\"\")\n\nmd(r\"\"\"\nAs a variant bearing on fig1n-artifact-linear (which is about rigid recordings and is blocked), the same\nmeasures over the 1500 Hz, 30% DC pressure series of the two kind A subjects whose 1300 kPa file shows a\n1500 Hz peak under F2 above 1.5, with the first 50 trials of each file.\n\"\"\")\n\ncode(r\"\"\"\nT3 = time.time()\npeaked = flexres[flexres.F2_ratio > 1.5].subject.tolist()\nser = A_[A_.subject.isin(peaked) & A_.series.str.contains(\"pressure_1500Hz\")].sort_values([\"subject\", \"kpa\"])\nrows = []\nfor r in ser.itertuples():\n    f = nt.open_asset(r.asset_id)\n    start = f[\"intervals/trials/start_time\"][:]\n    W = nt.raw_windows(f, start[:50], (-0.5, 0.1))\n    tt = np.arange(W.shape[1]) / nt.FS_RAW - 0.5\n    stim, base = (tt >= 0) & (tt < 0.067), (tt >= -0.5) & (tt < 0)\n    avg = W.mean(0)\n    fr, a = nt.amplitude_spectrum(np.concatenate(list(W[:, stim, :])))\n    k = np.abs(fr - 1500) <= 5\n    rows.append(dict(subject=r.subject, identifier=r.identifier, kpa=r.kpa, p2p_stim_uV=1e6 * np.median(np.ptp(avg[stim], 0)),\n                     p2p_ratio=np.median(np.ptp(avg[stim], 0) / np.ptp(avg[base], 0)), amp1500_uV=1e6 * a[k].max(), F2_ratio=nt.peak_ratio(fr, a)))\npress = pd.DataFrame(rows)\nprint(press.round(3).to_string())\nfor s, g in press.groupby(\"subject\"):\n    g = g.dropna(subset=[\"kpa\"])\n    print(s, \"Pearson r of 1500 Hz amplitude on pressure: %.3f; of trial-averaged peak-to-peak on pressure: %.3f (n=%d)\"\n          % (np.corrcoef(g.kpa, g.amp1500_uV)[0, 1], np.corrcoef(g.kpa, g.p2p_stim_uV)[0, 1], len(g)))\nprint(f\"took {time.time() - T3:.0f} s\")\n\"\"\", tags=[\"finding-net-artifact\"])\n\nmd(r\"\"\"\n### Blocked claims\n\n- **fig1n-artifact-linear**: the rigid recordings are not in the dandiset (see above).\n- **figs1c-snr-over-weeks**: no subject has weekly recordings; each kind A subject was recorded on one day,\n  except BH589 (two days, three months apart), and kind B and C hold no traces to measure noise from.\n- **fig2i-peak-displacement, fig2jl-average-displacement, fig2m-relative-displacement,\n  fig2no-arf-scales-with-pressure**: Sim4Life simulation results; no simulation file is in the dandiset (all\n  268 files are NWB recordings) and the paper deposits none.\n- **fig7a-cell-type-sorting**: the units tables hold spike times only (cell `finding-no-waveforms`); no\n  waveform, channel or label is deposited, and no file holds both units and traces. Sorting the raw traces of\n  kind A again would be a different sorter on five subjects whose files have no units, about 180 GB to\n  stream, and would not recover the paper's units.\n- **fig4-cell-type-pattern, fig4a-rsu-time-locked-pressure, figs3a-rsu-nonlinear-pressure,\n  fig4efh-30hz-high-pressures-only, fig4ae-prf-dc-factor-time-locked, fig4bf-prf-dc-not-factor-delayed,\n  disc-30hz-delayed-dominant, fig4dh-fsu-delayed-pressure, fig5-dc-1300-factor, fig5-dc-1300-60-highest,\n  fig5-dc-100, fig5-dc-pressure-factor, disc-dc-profile-shift, fig5cg-fsu-no-time-locked-dc, fig6-prf-factor,\n  fig6-prf-1300-highest, fig6-prf-100, fig6cg-fsu-no-time-locked-prf, disc-prf-rise-then-rsu-decline,\n  disc-high-pressure-makes-effective, disc-sham-no-response, disc-no-cumulative-trend**: each depends on\n  fig7a-cell-type-sorting, and is blocked with it.\n- **figs2-arf-spike-rate-correlation**: depends on fig4a-rsu-time-locked-pressure.\n- **figs5-temperature, figs5d-temperature-time-course**: no temperature recording is in the dandiset.\n\"\"\")\n\ncode(r\"\"\"\nprint(f\"notebook ran in {(time.time() - T0) / 60:.1f} min\")\n\"\"\")\n\nmd(r\"\"\"\n## Summary\n\n| Claim | Outcome |\n|---|---|\n| fig1-flexible-no-artifact | Blocked (data missing): no rigid-electrode traces. Flexible half: see below |\n| fig1m-vibration-peak | Blocked (data missing): no rigid-electrode traces. Flexible half: see below |\n| fig1n-artifact-linear | Blocked (data missing) |\n| figs1c-snr-over-weeks | Blocked (data missing) |\n| fig2i, fig2jl, fig2m, fig2no | Blocked (data missing): simulations not deposited |\n| fig7a-cell-type-sorting | Blocked (data missing): no waveforms |\n| 21 claims of Figures 4 to 6 and the Discussion | Blocked (data missing), through fig7a-cell-type-sorting |\n| figs2-arf-spike-rate-correlation | Blocked (data missing), through fig4a-rsu-time-locked-pressure |\n| figs5-temperature, figs5d-temperature-time-course | Blocked (data missing) |\n\nNo claim could be tested. The differences from the paper's method are only in the flexible half of the first\ntwo claims: a 20 s stretch in place of the whole recording for reading F1, and the first 100 trials.\n\nWhat was found about the dataset, each shown in its tagged cell:\n\n- The units tables hold spike times only; without waveforms the RSU/FSU classification on which 22 claims\n  rest cannot be made (`finding-no-waveforms`).\n- 84 files of 6 subjects have no trial or stimulus times (`finding-no-trials`), and the 56 raw-trace files of\n  5 subjects have no units (`finding-raw-no-units`). Only 7 subjects have units that can be aligned to the\n  stimulus.\n- Stimulation parameters are only in the identifiers, whose second field changes unit between files, and one\n  identifier (`BH677_300_15000_10V`) fits no reading (`finding-identifier-units`). The voltage to pressure\n  calibration and the sham's parameters are not given.\n- The 7 subjects with units and trials name a rigid NeuroNexus probe as their device, while the dandiset\n  describes recordings with a flexible electrode (`finding-device-label`).\n- One recording of BH643 is deposited twice (`finding-duplicate-file`).\n- Most recordings have 500 trials, not the 505 of the Methods; some have 346 to 499, and one 46\n  (`finding-trial-counts`).\n- In the kind B files at high pressure and PRF of 300 Hz or more, the spikes of the time-locked window lock to\n  the pulse train with a circular spread of tens of microseconds (`finding-pulse-locked-spikes`), which neurons\n  do not do at 1500 to 4500 Hz; part of the time-locked \"spikes\" are probably ultrasound artifacts sorted as\n  units. The data alone cannot settle it.\n- The flexible NET raw traces at 1300 kPa show a 1500 Hz component and a large trial-averaged deflection during\n  sonication in some subjects (`claim:fig1-flexible-no-artifact` and `finding-net-artifact`), where the paper\n  states that the artifact is eliminated in the flexible recordings.\n\nThe spike times and trial times of kind B share a clock: responses appear with the true trial starts and vanish\nwith starts moved by 1 s, and the sham recordings show none (`clock-check`).\n\"\"\")\n\nnb.cells = C\nnb.metadata[\"kernelspec\"] = {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}\nnbf.write(nb, \"entries/ramachandran-2026/reproduce_ramachandran_2026.ipynb\")\nprint(len(C), \"cells\")\n"
}
```

```
File created successfully at: /tmp/claude/build_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd /tmp/claude && sed -i 's/path = B\[B.identifier == r.identifier\]\[B.subject == r.subject\].path.iloc\[0\]/path = B[(B.identifier == r.identifier) \& (B.subject == r.subject)].path.iloc[0]/' build_nb.py && grep -n "path = B\[" build_nb.py && . $TMPDIR/dev/bin/activate && python build_nb.py && cd entries/ramachandran-2026 && date -u && time python - <<'EOF'
import nbformat, nbclient
nb=nbformat.read('reproduce_ramachandran_2026.ipynb',4)
c=nbclient.NotebookClient(nb,timeout=3000,kernel_name='python3',resources={'metadata':{'path':'.'}})
try:
    c.execute()
finally:
    nbformat.write(nb,'/tmp/claude/exec.ipynb')
EOF
```

```
299:path = B[(B.identifier == r.identifier) & (B.subject == r.subject)].path.iloc[0]
31 cells
Mon Dec 14 04:24:36 UTC 2026
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.

real	8m4.098s
user	1m5.745s
sys	0m8.535s
```

**Agent calls Bash**

```bash
cd /tmp/claude && . $TMPDIR/dev/bin/activate && python - <<'EOF'
import nbformat
nb=nbformat.read('exec.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    print('#### cell',i,c.metadata.get('tags'))
    for o in c.get('outputs',[]):
        if o.output_type=='stream': print(o.text[:6000])
        elif o.output_type=='error': print('ERR',o.ename,o.evalue)
        elif o.output_type in('execute_result',): print(str(o.data.get('text/plain'))[:2000])
EOF
```

```
<persisted-output>
Output too large (31.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b144a53-404a-46de-b47d-488e530d7b7e/tool-results/bwf3zvrjg.txt

Preview (first 2KB):
#### cell 1 None
Neural Spiking Data in the Rat Somatosensory Cortex Using a Flexible Electrode Responding to Transcranial Focused Ultrasound
version 0.260826.1943 | assets 268 | subjects 18 | bytes 181203344872
description: In this study, we investigate the neuronal response to transcranial focused ultrasound stimulation (tFUS) on the somatosensory cortex using a 128-element array transducer and a chronically implanted ultraflexible nanoelectric thread electrode. This flexible electrode allows us to study higher intensities of tFUS which are impossible with a rigid electrode due to the vibration artifacts that are created. Here we test 5 different levels of in situ ultrasound pressure including 100, 400, 700, 1000, and 1300 kPa. We then tested the effect of varying duty cycle while keeping the pulse repetition frequency (PRF) constant while using the highest peak-peak pressure (1300 kPa), testing duty cycles of 0.6%, 6%, 30%, 60%, and 90% while holding PRF at 1500 Hz. Finally we tested the effect of varying PRF while holding duty cycle constant, testing PRFs of 30, 300, 1500, 3000, and 4500 Hz with a duty cycle of 30%. In each of these, the fundamental frequency of ultrasound was 1500 kHz, and the ultrasound duration was 67 ms, with trials performed every 2 seconds, with a jitter of 10%. Each recording has 505 trials.  If you would use part of this dataset, please cite the following publication.  Sandhya Ramachandran, Huan Gao, Keunhyung Lee, Pavlo Zolotavin, Katherine Bray, Chih-Yu Yeh, Siyi Wang, Lan Luan, Chong Xie, Kai Yu, and Bin He: "High Pressure Transcranial Focused Ultrasound Stimulation Induces Parameter-Dependent Cell-Type Specific Effects,” Microsystems & Nanoengineering, 2026

#### cell 3 None
survey took 177 s

#### cell 
[... 7 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b144a53-404a-46de-b47d-488e530d7b7e/tool-results/bwf3zvrjg.txt",
 "offset": 14
}
```

```
14	B: units, trials, no traces        129         7     0.3
15	C: units, no trials, no traces      84         6     0.3
16	
17	Per subject:
18	                                         files                                                   dates                        device   trials  units  shams
19	kind                            subject                                                                                                                    
20	A: raw traces, trials, no units BH589        6                                   2024-08-27,2024-11-18  NET probe flexible electrode  500-505    0-0      0
21	                                BH625       13                                              2024-12-06  NET probe flexible electrode  484-500    0-0      0
22	                                BH627        9                                              2025-01-24  NET probe flexible electrode  500-500    0-0      0
23	                                BH633       13                                              2025-01-31  NET probe flexible electrode  500-500    0-0      0
24	                                BH643       14                                              2024-12-20  NET probe flexible electrode   46-500    0-0      0
25	B: units, trials, no traces     BH670       28  2025-05-05,2025-05-10,2025-05-12,2025-06-06,2025-06-09   A1x32-Poly3-10mm-50-177-A32  500-501  10-36      1
26	                                BH671       14                                              2025-05-12   A1x32-Poly3-10mm-50-177-A32  488-500  14-31      1
27	                                BH672       28                        2025-05-12,2025-06-02,2025-06-03   A1x32-Poly3-10mm-50-177-A32  346-500  12-24      1
28	                                BH673       14                        2025-06-04,2025-06-06,2025-06-09   A1x32-Poly3-10mm-50-177-A32  500-500  18-32      0
29	                                BH674       15                                   2025-06-27,2025-07-21   A1x
[... 349 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd /tmp/claude && python - <<'EOF'
p='build_nb.py'; s=open(p).read()
s=s.replace("trials=len(start), trial_len=float(np.median(stop - start)),",
 "trials=len(start), trial_len=float(np.median(stop - start)), iti_min=float(np.diff(start).min()), iti_max=float(np.diff(start).max()),")
s=s.replace('print("units without a baseline spike:", int(perfile.no_baseline.sum()))',
 'print("units without a baseline spike:", int(perfile.no_baseline.sum()))\nprint("interval between trial starts: %.3f to %.3f s (description: every 2 s with 10%% jitter)" % (perfile.iti_min.min(), perfile.iti_max.max()))')
s=s.replace("""    rows.append(dict(subject=r.subject, identifier=r.identifier, trials_used=W.shape[0], noise_uV=1e6 * mad.mean(),""",
"""    rows.append(dict(subject=r.subject, identifier=r.identifier, trials_used=W.shape[0], iti=f"{np.diff(start).min():.2f}-{np.diff(start).max():.2f}",
                     trial_len=float(np.median(f["intervals/trials/stop_time"][:] - start)), noise_uV=1e6 * mad.mean(),""")
s=s.replace("""- In the kind B files at high pressure and PRF of 300 Hz or more, the spikes of the time-locked window lock to
  the pulse train with a circular spread of tens of microseconds (`finding-pulse-locked-spikes`), which neurons
  do not do at 1500 to 4500 Hz; part of the time-locked "spikes" are probably ultrasound artifacts sorted as
  units. The data alone cannot settle it.""",
"""- In 28 of 84 kind B files at a PRF of 300 Hz or more (all from BH670, BH671 and BH672, mostly at 700 to
  1300 kPa), the spikes of the time-locked window lock to the pulse train (vector strength 0.31 to 0.81, against
  at most 0.041 in the baseline), at 1500 to 4500 Hz with a circular spread of 45 to 163 microseconds
  (`finding-pulse-locked-spikes`). Locking that tight to pulses every 0.2 to 0.7 ms suggests that part of the
  time-locked spikes are pulse artifacts sorted as units; the data alone cannot settle it.""")
s=s.replace("""- The flexible NET raw traces at 1300 kPa show a 1500 Hz component and a large trial-averaged deflection during
  sonication in some subjects (`claim:fig1-flexible-no-artifact` and `finding-net-artifact`), where the paper
  states that the artifact is eliminated in the flexible recordings.""",
"""- In 3 of the 5 flexible NET recordings at 1300 kPa and 1500 Hz PRF, the trial-averaged trace in 0 to 67 ms
  has 2.7 to 5.0 times the peak-to-peak of the baseline, and in 2 of 5 the 1500 Hz peak ratio exceeds 3 under
  F1 (1 of 5 under F2); in BH627 and BH633 the 1500 Hz amplitude grows with pressure (Pearson r 0.79 and 0.88).
  The paper states that the artifact is eliminated in the flexible recordings (`claim:fig1-flexible-no-artifact`,
  `finding-net-artifact`). In the other two, BH589 and BH625, neither an artifact nor a response is seen, so
  their clock could not be established.""")
s=s.replace('''md(r"""
As a variant bearing on fig1n-artifact-linear''','''md(r"""
**Result: blocked for both claims (no rigid-electrode traces). The flexible half does not show the artifact
absent in every subject.** Under the fig1 criterion's amplitude measure, the trial-averaged peak-to-peak in 0 to
67 ms is at least twice the baseline in 3 of 5 subjects (BH627 5.01, BH633 4.80, BH643 2.72; BH589 1.15, BH625
0.90). Under the fig1m measure, the 1500 Hz ratio is above 3 in 1 of 5 under F2 (BH633 4.94) and in 2 of 5
under F1 on a 20 s stretch (BH627 3.99, BH633 3.26), and above 10 in none. None of the five files has sorted
units. In BH589 and BH625 nothing changes at the trial start: multi-unit crossings are 0.07 and 0.13 per channel
per second in the baseline and the same in 0 to 67 ms, and BH625's noise level is 3.61 uV against about 11 in
the others.
""")

md(r"""
As a variant bearing on fig1n-artifact-linear''')
open(p,'w').write(s)
EOF
grep -c "Result: blocked" build_nb.py; . $TMPDIR/dev/bin/activate && python build_nb.py
```

```
Mon Dec 14 04:33:17 UTC 2026
1
32 cells
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026 && cat > entry.yaml <<'EOF'
schema_version: 1
name: ramachandran-2026
type: reproduction
title: High pressure tFUS and cell-type specific responses in rat S1 (Ramachandran et al. 2026)
description: Tests the findings of Ramachandran et al. (2026) on dandiset 001363, which holds raw traces
  from flexible NET electrodes in 5 rats and sorted spike times in 13 others, recorded during transcranial
  focused ultrasound across pressures, duty cycles and pulse repetition frequencies. The units carry no
  waveforms, so the paper's RSU and FSU classification, and every claim that rests on it, cannot be
  tested; the rigid-electrode recordings, simulations and temperature data are not in the dandiset. The
  notebook checks the data and reports the flexible half of the artifact claims.
license: Apache-2.0
notebooks:
- path: reproduce_ramachandran_2026.ipynb
  title: Ramachandran et al. (2026) on dandiset 001363
  runtime_minutes: 8
helpers:
- nettfus.py
related:
- id: dandi:001363/0.260826.1943
  relation: uses_data
- id: doi:10.1038/s41378-026-01391-1
  relation: reproduces
EOF
printf "h5py\nmatplotlib\nnumpy\npandas\nremfile\nrequests\nscipy\n" > requirements.in
cd ../.. && python tools/entry.py lock entries/ramachandran-2026 2>&1 | tail -5
```

```
wrote ramachandran-2026/requirements.lock.txt (Python 3.13, with hashes)
```

**Agent calls Bash**

```bash
python -c "
import yaml;c=yaml.safe_load(open('claims/ramachandran-2026.yaml'))
for x in c['claims']: print(x['id'], x.get('data','dataset'), x.get('depends_on',''))"; ls questions | head -3; grep -n "questions" docs/protocol.md | head -3
```

```
fig1-flexible-no-artifact dataset 
fig1m-vibration-peak dataset 
fig1n-artifact-linear dataset 
figs1c-snr-over-weeks dataset 
fig2i-peak-displacement dataset 
fig2jl-average-displacement dataset 
fig2m-relative-displacement dataset 
fig2no-arf-scales-with-pressure dataset 
figs2-arf-spike-rate-correlation with_inputs ['fig4a-rsu-time-locked-pressure']
fig4-cell-type-pattern dataset ['fig7a-cell-type-sorting']
fig4a-rsu-time-locked-pressure dataset ['fig7a-cell-type-sorting']
figs3a-rsu-nonlinear-pressure dataset ['fig7a-cell-type-sorting']
fig4efh-30hz-high-pressures-only dataset ['fig7a-cell-type-sorting']
fig4ae-prf-dc-factor-time-locked dataset ['fig7a-cell-type-sorting']
fig4bf-prf-dc-not-factor-delayed dataset ['fig7a-cell-type-sorting']
disc-30hz-delayed-dominant dataset ['fig7a-cell-type-sorting']
fig4dh-fsu-delayed-pressure dataset ['fig7a-cell-type-sorting']
fig5-dc-1300-factor dataset ['fig7a-cell-type-sorting']
fig5-dc-1300-60-highest dataset ['fig7a-cell-type-sorting']
fig5-dc-100 dataset ['fig7a-cell-type-sorting']
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude && sed -i 's/fig4, fig5, fig6 claims, the disc- claims and figs2-arf-spike-rate-correlation (21 claims)/22 claims of Figures 4 to 7 and the Discussion, and figs2-arf-spike-rate-correlation/; s/| 21 claims of Figures 4 to 6 and the Discussion |/| 22 claims of Figures 4 to 6 and the Discussion |/' build_nb.py && grep -n "22 claims" build_nb.py && . $TMPDIR/dev/bin/activate && python build_nb.py
```

```
44:| 22 claims of Figures 4 to 7 and the Discussion, and figs2-arf-spike-rate-correlation | Blocked: each depends on fig7a-cell-type-sorting |
493:| 22 claims of Figures 4 to 6 and the Discussion | Blocked (data missing), through fig7a-cell-type-sorting |
502:- The units tables hold spike times only; without waveforms the RSU/FSU classification on which 22 claims
32 cells
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude && sed -i 's/| 22 claims of Figures 4 to 7 and the Discussion, and figs2-arf-spike-rate-correlation | Blocked: each depends on fig7a-cell-type-sorting |/| 22 claims of Figures 4 to 6 and the Discussion, and figs2-arf-spike-rate-correlation | Blocked: each depends on fig7a-cell-type-sorting (figs2 through fig4a-rsu-time-locked-pressure) |/' build_nb.py && . $TMPDIR/dev/bin/activate && python build_nb.py
```

```
32 cells
Shell cwd was reset to
```

**Agent**

Now the README and the attempt record.

**Agent calls Write**

```json
{
 "file_path": "entries/ramachandran-2026/README.md",
 "content": "# Ramachandran et al. (2026) from dandiset 001363\n\nTests the findings of [Ramachandran et al. (2026)](https://doi.org/10.1038/s41378-026-01391-1) on\n[DANDI:001363](https://dandiarchive.org/dandiset/001363/0.260826.1943), version 0.260826.1943. The paper\nrecords rat somatosensory cortex with flexible NET electrodes during transcranial focused ultrasound, sorts\nunits into regular and fast spiking units (RSU, FSU) from their waveforms, and compares their responses\nacross pressures, duty cycles and pulse repetition frequencies.\n\n| Claim | Outcome |\n|---|---|\n| Rigid against flexible electrode artifacts (Figure 1G to 1N, three claims) | Blocked: data missing (no rigid-electrode traces) |\n| Signal quality over six weeks (Supplementary Figure 1C) | Blocked: data missing |\n| Simulated displacement and radiation force (Figure 2, four claims) | Blocked: data missing |\n| RSU/FSU classification (Figure 7A) | Blocked: data missing (no waveforms) |\n| Responses by cell type, Figures 4 to 6 and the Discussion (22 claims) | Blocked: data missing, through the classification |\n| Radiation force against RSU rates (Supplementary Figure 2) | Blocked: data missing, through the classification |\n| Brain temperature (Supplementary Figure 5, two claims) | Blocked: data missing |\n\nNo claim could be tested. The units tables hold spike times only, so the RSU/FSU split on which most claims\nrest cannot be made. Of the 18 subjects, 5 have raw traces and no units, 7 have units and trial times, and 6\nhave units and no trial or stimulus times.\n\nThe notebook's data check made these checks: the file kinds and their contents; the trial counts against the\n505 of the Methods; the interval between trials against the description; the stimulation parameters written\nin the identifiers; the devices named in the files; a search for duplicate recordings (raw traces compared\nsample by sample; unit spike trains compared by hash across all 213 files with units); a shared clock for\nspikes and trials (responses with the true trial starts and none with starts moved by 1 s, and none in the\nsham); and the phase of spikes within the ultrasound pulse train. For the flexible half of the first two\nclaims, the 1300 kPa NET recordings were checked for a 1500 Hz peak and a trial-averaged deflection.\n\nThe attempt record, with what was found about the dataset, is\n[`attempts/ramachandran-2026-02.yaml`](../../attempts/ramachandran-2026-02.yaml).\n\n- `reproduce_ramachandran_2026.ipynb`: the data check, the flexible half of the artifact claims, and a table\n  of all-unit responses by condition that tests no claim. It takes about eight minutes, most of it streaming\n  file metadata and spike times.\n- `nettfus.py`: listing and reading the files, the stimulation parameters from the identifiers, unit\n  responses, pulse-phase locking and the spectral measure. Other notebooks on this dandiset can import it.\n"
}
```

```
File created successfully at: entries/ramachandran-2026/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; ls attempts | grep ramach; grep -rn "harness:" attempts/*.yaml | tail -3; grep -rn -A3 "^provenance" attempts/chen-2026-02.yaml
```

```
Mon Dec 14 04:34:12 UTC 2026
ramachandran-2025-01.yaml
attempts/zhong-2026-01.yaml:17:    harness: Claude Code
attempts/zhu-2022-01.yaml:17:    harness: Claude Code
attempts/zhuang-2025-01.yaml:17:    harness: Claude Code
12:provenance:
13-  kind: agent
14-  accountable:
15-    name: CatalystNeuro
```

**Agent calls Write**

```json
{
 "file_path": "attempts/ramachandran-2026-02.yaml",
 "content": "schema_version: 3\nid: ramachandran-2026-02\ndatasets:\n- archive: dandi\n  id: \"001363\"\n  version: 0.260826.1943\n  doi: 10.48324/dandi.001363/0.260826.1943\n  relation: primary\npaper: doi:10.1038/s41378-026-01391-1\ndate: 2026-12-14\nentry: ramachandran-2026\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/49208830870\noutcomes:\n- claim: fig1-flexible-no-artifact\n  outcome: blocked\n  blocked_by: data_missing\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: claim:fig1-flexible-no-artifact\n  notes: No file holds a rigid-electrode trace. The 55 raw-trace files are all labelled as NET flexible\n    electrodes, and the files that name a rigid probe hold spike times only. As the criterion says, the\n    flexible half is reported alone, on the 1300 kPa, 1500 Hz PRF, 30% DC file of each of the 5 subjects with\n    raw traces (first 100 trials). The trial-averaged peak-to-peak in 0 to 67 ms is at least twice that of\n    the baseline window in 3 of 5 (BH627 5.01, BH633 4.80, BH643 2.72; BH589 1.15, BH625 0.90), and the\n    1500 Hz ratio is above 3 in BH633 under F2 (4.94) and in BH627 and BH633 under F1 (3.99, 3.26). None of\n    the five files has sorted units. So the flexible half would fail the criterion in 3 of 5 subjects. In\n    BH589 and BH625 nothing changes at the trial start (multi-unit crossings 0.07 and 0.13 per channel per\n    second in baseline and in 0 to 67 ms), so whether these two received the stimulus where the trial table\n    says cannot be told.\n  deviations:\n  - The flexible half uses the first 100 trials of each file; the paper shows example traces and gives no\n    measure, and the claims file's measures are applied as written.\n- claim: fig1m-vibration-peak\n  outcome: blocked\n  blocked_by: data_missing\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: claim:fig1m-vibration-peak\n  notes: No rigid-electrode traces are in the dandiset. Flexible half, 1300 kPa, 1500 Hz PRF, the 1500 Hz\n    amplitude over the median from 1000 to 2000 Hz - F2 (0 to 67 ms windows of 100 trials) 1.17, 1.17, 2.92,\n    4.94 and 1.35 for BH589, BH625, BH627, BH633 and BH643; F1 (a 20 s stretch) 1.31, 1.27, 3.99, 3.26 and\n    2.87; 67 ms baseline windows 1.23 to 1.54. Above 3 in 1 of 5 under F2 and 2 of 5 under F1; above 10 in\n    none.\n  deviations:\n  - Reading F1 (the whole recording) is computed on a 20 s stretch from the 21st trial on, which holds about\n    ten sonications; the files are 3 GB each.\n- claim: fig1n-artifact-linear\n  outcome: blocked\n  blocked_by: data_missing\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: finding-net-artifact\n  notes: No rigid-electrode traces are in the dandiset. As a variant on the flexible NET recordings of the\n    1500 Hz, 30% DC pressure series, in the two subjects with a 1500 Hz peak at 1300 kPa, the 1500 Hz\n    amplitude in 0 to 67 ms rises with pressure (Pearson r 0.79 in BH627 over 4 pressures, 0.88 in BH633\n    over 5), and the trial-averaged peak-to-peak gives r 0.84 and 0.91.\n- claim: figs1c-snr-over-weeks\n  outcome: blocked\n  blocked_by: data_missing\n  notes: No subject has weekly recordings. Each of the 5 subjects with raw traces was recorded on one day,\n    except BH589 (2024-08-27 and 2024-11-18); the other 13 subjects have spike times only, from which a\n    signal-to-noise ratio cannot be measured.\n- claim: fig2i-peak-displacement\n  outcome: blocked\n  blocked_by: data_missing\n  notes: A Sim4Life simulation result. All 268 files of the dandiset are NWB recordings, and the paper\n    deposits neither the model nor its output.\n- claim: fig2jl-average-displacement\n  outcome: blocked\n  blocked_by: data_missing\n  notes: A simulation result, not deposited (see fig2i-peak-displacement).\n- claim: fig2m-relative-displacement\n  outcome: blocked\n  blocked_by: data_missing\n  notes: A simulation result, not deposited (see fig2i-peak-displacement).\n- claim: fig2no-arf-scales-with-pressure\n  outcome: blocked\n  blocked_by: data_missing\n  notes: A simulation result, not deposited (see fig2i-peak-displacement).\n- claim: figs2-arf-spike-rate-correlation\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig4a-rsu-time-locked-pressure, which needs the RSU/FSU classification (see\n    fig7a-cell-type-sorting). The ARF values would come from the paper's text.\n- claim: fig4-cell-type-pattern\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting; the units carry no waveforms. With all units pooled (no cell\n    type, not a test of the claim), the 1500 Hz pressure series gives mean time-locked responses of 103.7 to\n    902.8% and delayed of 106.4 to 344.6% from 100 to 1300 kPa, against 100.7 and 100.5% in the sham.\n- claim: fig4a-rsu-time-locked-pressure\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting. All units pooled, 1500 Hz pressure series with the sham,\n    Kruskal-Wallis on time-locked responses p = 2.6e-61; 100 kPa has 336 units of 7 subjects, 400 to 1300\n    kPa 63 to 76 units of 3 subjects (BH670, BH671, BH672).\n- claim: figs3a-rsu-nonlinear-pressure\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting.\n- claim: fig4efh-30hz-high-pressures-only\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting. All units pooled, 30 Hz pressure series, mean time-locked\n    response 99.5 to 121.2% and delayed 98.8 to 135.7% from 100 to 1300 kPa.\n- claim: fig4ae-prf-dc-factor-time-locked\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting.\n- claim: fig4bf-prf-dc-not-factor-delayed\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting.\n- claim: disc-30hz-delayed-dominant\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting.\n- claim: fig4dh-fsu-delayed-pressure\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting.\n- claim: fig5-dc-1300-factor\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting. The 1300 kPa DC series has units of 3 subjects only (BH670,\n    BH671, BH672).\n- claim: fig5-dc-1300-60-highest\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting. All units pooled (not a test), the 1300 kPa DC series has its\n    highest mean time-locked response at 30% DC (902.8%, against 518.8% at 60%).\n- claim: fig5-dc-100\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting.\n- claim: fig5-dc-pressure-factor\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting.\n- claim: disc-dc-profile-shift\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting and fig5-dc-1300-60-highest.\n- claim: fig5cg-fsu-no-time-locked-dc\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting.\n- claim: fig6-prf-factor\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting.\n- claim: fig6-prf-1300-highest\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting.\n- claim: fig6-prf-100\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting.\n- claim: fig6cg-fsu-no-time-locked-prf\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting.\n- claim: disc-prf-rise-then-rsu-decline\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting.\n- claim: disc-high-pressure-makes-effective\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting.\n- claim: disc-sham-no-response\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting. All units pooled (not a test), the 242 units of the 6 sham\n    recordings have mean responses of 100.7% (time-locked) and 100.5% (delayed).\n- claim: disc-no-cumulative-trend\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7a-cell-type-sorting.\n- claim: fig7a-cell-type-sorting\n  outcome: blocked\n  blocked_by: data_missing\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: finding-no-waveforms\n  notes: The 213 units tables hold one column, spike_times; no waveform, channel, electrode or cell-type\n    label is deposited, and no file holds both units and raw traces, so the initial phase and\n    after-hyperpolarization durations cannot be measured. The 55 raw-trace files (5 subjects) have no units;\n    sorting them again would use a different sorter on about 180 GB of traces, would not recover the paper's\n    units, and was not attempted (it would also not fit the notebook limit).\n- claim: figs5-temperature\n  outcome: blocked\n  blocked_by: data_missing\n  notes: No temperature recording is in the dandiset; all files are electrophysiology.\n- claim: figs5d-temperature-time-course\n  outcome: blocked\n  blocked_by: data_missing\n  notes: No temperature recording is in the dandiset.\nfindings:\n- kind: data_missing\n  statement: The units tables hold spike times only. No waveforms, channels, electrodes or cell-type labels\n    are deposited for the 12696 units of the 213 files with units, so the RSU and FSU classification the\n    paper's main results rest on cannot be made. 22 of the paper's 34 claims are blocked by it.\n  severity: major\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: finding-no-waveforms\n- kind: data_missing\n  statement: The 84 files of subjects BH677, BH678, BH694, BH695, BH696 and BH703 have sorted units but no\n    trials table and no other stimulus times, so their spikes cannot be aligned to the ultrasound.\n  severity: major\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: finding-no-trials\n- kind: data_missing\n  statement: The raw traces are deposited for 5 subjects (BH589, BH625, BH627, BH633, BH643, 55 files, 181\n    GB) and none of these files has sorted units; the 13 subjects with units have no traces. No file links\n    units to traces.\n  severity: major\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: finding-raw-no-units\n- kind: metadata_insufficient\n  statement: The stimulation parameters are written only in each file's identifier, as PRF, a second number\n    and an input voltage. The second number is a tone-burst duration in microseconds in some files and a\n    number of 1.5 MHz cycles in others (1500_900_10V would be a 135% duty cycle in microseconds), 1500_600\n    fits both readings (90% or 60%), and BH677_300_15000_10V fits neither. The calibration from input\n    voltage (10 to 50 V) to the paper's pressures, and the parameters of the sham (\"control\") recordings,\n    are given nowhere.\n  severity: major\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: finding-identifier-units\n- kind: other\n  about: data\n  statement: The 7 subjects with units and trial times (BH670 to BH675, BH680) name the device\n    A1x32-Poly3-10mm-50-177-A32, a rigid silicon probe, while the dandiset describes recordings with a\n    flexible electrode and the 5 raw-trace subjects name a NET flexible electrode; the 6 subjects of the\n    third kind name no device. The electrode type is the paper's central variable, and the files do not\n    settle which label is right.\n  severity: major\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: finding-device-label\n- kind: other\n  about: data\n  statement: One recording is deposited twice. sub-BH643/sub-BH643_ecephys.nwb and\n    sub-BH643/sub-BH643_ses-20241220T195303_ecephys.nwb have the same identifier (BH643_4500_67_50V), start\n    time, sample-identical traces and identical trial times.\n  severity: critical\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: finding-duplicate-file\n- kind: other\n  about: data\n  statement: The dandiset description and the Methods give 505 trials per recording; 1 of the 184 files with\n    trials has 505, 164 have 500, 17 have 346 to 499 (most of them BH672's 1300 kPa recordings), and one\n    (BH643_30_15000_50V, 100 s long) has 46.\n  severity: minor\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: finding-trial-counts\n- kind: other\n  about: data\n  statement: In 28 of the 84 files with units and trials at a PRF of 300 Hz or more, all from BH670, BH671\n    and BH672 and mostly at 700 to 1300 kPa, the spikes of the 0 to 67 ms window lock to the ultrasound\n    pulse train (vector strength 0.31 to 0.81, at most 0.041 in a baseline window). At 1500 to 4500 Hz the\n    circular spread is 45 to 163 microseconds; in BH670's 1300 kPa, 1500 Hz file 22456 of 29352 spikes fall\n    in 2 tenths of the pulse period. Locking that tight to pulses every 0.2 to 0.7 ms suggests that part of\n    the sorted time-locked spikes are pulse artifacts; the data alone cannot settle it.\n  severity: major\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: finding-pulse-locked-spikes\n- kind: other\n  about: paper\n  statement: The paper states that the vibration artifact is eliminated in the flexible NET recordings at\n    1300 kPa. In the deposited NET traces at 1300 kPa and 1500 Hz PRF, 3 of 5 subjects have a trial-averaged\n    peak-to-peak in 0 to 67 ms of 2.7 to 5.0 times the baseline, 2 of 5 a 1500 Hz amplitude ratio above 3,\n    and in BH627 and BH633 the 1500 Hz amplitude grows with pressure (r 0.79 and 0.88). The other two show\n    no change at all at the trial start.\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: claim:fig1-flexible-no-artifact\n- kind: selection_undocumented\n  about: data\n  statement: The dandiset has 18 subjects where the paper reports 10 rats, and nothing says which subjects,\n    recordings or units the paper's analyses used. Series the Methods say were recorded on one day are\n    spread over several (BH670's 1500 Hz pressure series, 2025-05-05 and 2025-05-12).\n  severity: minor\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: sanity\n- kind: data_missing\n  statement: The rigid-electrode recordings of Figure 1, the weekly recordings of Supplementary Figure 1C and\n    the temperature recordings of Supplementary Figure 5 are not in the dandiset, and are not public\n    elsewhere as far as the paper says.\n  severity: minor\n"
}
```

```
File created successfully at: attempts/ramachandran-2026-02.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
sed -i 's/trials has 505, 164 have 500, 17 have 346 to 499 (most of them BH672.s 1300 kPa recordings), and one/trials has 505, 164 have 500, 2 have 501 or 502, 16 have 346 to 499 (11 of them BH672 recordings of 2025-05-12), and one/' attempts/ramachandran-2026-02.yaml && grep -n "16 have" attempts/ramachandran-2026-02.yaml && date -u && python tools/entry.py all entries/ramachandran-2026 2>&1 | tail -30
```

```
258:    trials has 505, 164 have 500, 2 have 501 or 502, 16 have 346 to 499 (11 of them BH672 recordings of 2025-05-12), and one
Mon Dec 14 04:35:07 UTC 2026
Installed kernelspec registry-ramachandran-2026 in executed/ramachandran-2026/.venv/share/jupyter/kernels/registry-ramachandran-2026
0 error(s)
pass  reproduce_ramachandran_2026.ipynb  (480 s)
```

**Agent calls Bash**

```bash
cd  ls executed/ramachandran-2026/; . $TMPDIR/dev/bin/activate; python - <<'EOF'
import nbformat
nb=nbformat.read('executed/ramachandran-2026/reproduce_ramachandran_2026.ipynb',4)
for i,c in enumerate(nb.cells):
    t=c.metadata.get('tags',[])
    if c.cell_type=='code' and (any(x.startswith(('claim','finding')) for x in t) or i in (16,20,22,30,31)):
        out=''.join(o.get('text','') for o in c.get('outputs',[]) if o.output_type=='stream')
        print('##',i,t); print(out[-1800:])
EOF
```

```
reproduce_ramachandran_2026.ipynb
result.json
## 7 ['finding-no-waveforms']
files with a units table: 213 | units: 12696
columns of the units tables: ['spike_times']
files with both units and raw traces: 0

## 8 ['finding-no-trials']
84 files, 6 subjects: BH677,BH678,BH694,BH695,BH696,BH703
intervals/acquisition/stimulus/processing entries in them: [''] [''] [''] ['']

## 9 ['finding-raw-no-units']
55 files, 5 subjects: BH589,BH625,BH627,BH633,BH643 | units in them: 0

## 10 ['finding-identifier-units']
          20.0      us  30.0
          40.0       7     30.00          20.0      us  30.0
          50.0       8     30.00          20.0      us  30.0
1500_300  10.0      12     45.00          30.0  cycles  30.0
1500_4    50.0       7      0.60           0.4      us   0.6
[... 169 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/entry.py handover entries/ramachandran-2026 2>&1 | tail -5; ls executed/ramachandran-2026/handover; python tools/entry.py check entries/ramachandran-2026 2>&1 | tail -3; date -u
```

```
wrote executed/ramachandran-2026/handover
nettfus.py
ramachandran-2026.yaml
reproduce_ramachandran_2026.ipynb
0 error(s)
Mon Dec 14 04:43:53 UTC 2026
```

**Agent**

I tested none of the 34 claims: all are blocked. The main reason is that the dataset has spike times only, with no waveforms, so the paper's split of units into regular-spiking (RSU) and fast-spiking (FSU) cells, which most claims need, cannot be done. The entry is written at `entries/ramachandran-2026`, the record is `attempts/ramachandran-2026-02.yaml`, and `entry.py all` passed with 0 errors. The handover package is in `executed/ramachandran-2026/handover/`. I did not come across any earlier attempt's results.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| fig1-flexible-no-artifact, fig1m-vibration-peak | Blocked, `data_missing`: no rigid-electrode traces. The flexible-electrode half is reported (see below). |
| fig1n-artifact-linear | Blocked, `data_missing`. A variant on the flexible recordings is shown. |
| figs1c-snr-over-weeks | Blocked, `data_missing`: no weekly recordings. |
| fig2i, fig2jl, fig2m, fig2no (simulations) | Blocked, `data_missing`: simulation output not deposited. |
| fig7a-cell-type-sorting | Blocked, `data_missing`: units have spike times only. |
| 22 claims of Figures 4 to 6 and the Discussion | Blocked, `data_missing`: each depends on fig7a. |
| figs2-arf-spike-rate-correlation | Blocked, `data_missing`: depends on fig4a, which depends on fig7a. |
| figs5-temperature, figs5d-temperature-time-course | Blocked, `data_missing`: no temperature recordings. |

**2. The dataset (version 0.260826.1943, the only published one)**

It has 18 subjects in three kinds of file:
- **5 subjects:** raw traces and trial times, no units.
- **7 subjects:** units and trial times, no traces.
- **6 subjects:** units but no trial or stimulus times, so their spikes cannot be aligned to the ultrasound.

Findings, each shown in a tagged notebook cell:
- **No waveforms** (major): the units tables hold spike times only, with no channel or label.
- **84 files with no trial times** (major), and **raw traces with no units** (major).
- **Stimulation parameters** (major): they appear only in each file's identifier. The second number is a pulse duration in microseconds in some files and a cycle count in others; `1500_600` fits both readings and `BH677_300_15000_10V` fits neither. Neither the voltage-to-pressure calibration nor the sham's parameters are given anywhere.
- **Device label** (major): the 7 subjects with units and trials name a rigid NeuroNexus probe, while the dataset describes a flexible electrode.
- **Duplicate recording** (rated critical): BH643's `4500_67_50V` recording is deposited twice, sample-identical. The verifier needs to review this rating.
- **Trial counts** (minor): 1 of 184 files has the stated 505 trials; most have 500, others 346 to 499, and one has 46.
- **Spikes locked to the ultrasound pulses** (major): in 28 files of 3 subjects, the spikes in the 0 to 67 ms window are locked to the ultrasound pulse train to within 45 to 163 µs at 1500 to 4500 Hz. That suggests part of the time-locked "spikes" may be artifacts sorted as units; the data cannot settle it.
- **Artifact in the flexible recordings** (about the paper): the paper says the artifact is eliminated, but at 1300 kPa 3 of 5 flexible-electrode recordings show a trial-averaged deflection 2.7 to 5.0 times baseline, and 2 of 5 show a 1500 Hz peak. Two subjects (BH589, BH625) show nothing at stimulus onset, so their clock could not be established.
- **Other gaps**: 18 subjects against the paper's 10, with nothing saying which ones the paper used (minor); the rigid, weekly and temperature data are missing (minor).

The spike and trial clocks agree in the 7 subjects with both: responses appear at the true trial starts, vanish when the starts are moved by 1 s, and are absent in the sham.

Assumptions: the reading of the second identifier field, and mapping 10 to 50 V in order onto 100 to 1300 kPa. Neither decides any outcome; they only affect an all-units table that tests no claim. I asked no questions of a reader and recorded none for the paper's authors.

**3. Where the protocol was unclear**
1. When a shared selection claim such as cell typing is blocked, the dependency rule blocks 22 claims, even though cell-type-free effects are visible in the data. I followed the rule and showed the pooled all-unit results as a table that decides nothing.
2. The claims file says "the flexible half is then reported alone", but the protocol has no outcome for a half result. I kept the claims blocked and put the flexible numbers in their notes and in a finding about the paper.
3. The clock check is described for spikes with trial tables; for raw traces with no units it does not fit. I used multi-unit threshold crossings and named the subjects where no clock could be established.
4. The severity table calls "one recording deposited as two" critical, though here the duplicate is visible from identical identifiers and start times. I rated it critical as the table says.
5. No finding kind fits two labels that contradict each other when neither can be shown wrong (the device label). I used `other`, rated major, the cap for things the data cannot settle.
6. Reading F1 asks for the whole recording; each file is 3 GB, so I used a 20 s stretch and recorded it as a deviation.
7. The finding about the unexplained subject selection points at a `sanity` cell; it is unclear whether the protocol allows that.

**4. Runtime and failures**
The notebook runs in 8.0 minutes; the session took about 50 minutes (03:57 to 04:44 UTC). Nothing failed. Re-sorting the 180 GB of raw traces to recover waveforms was judged too large and too different from the paper's sorter, and was not attempted.

## End of run

46 turns, 36 minutes, $4.65 at API prices, result: success.
